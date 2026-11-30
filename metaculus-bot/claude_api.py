"""
Main-tournament forecasts on the Claude API, paid from the owner's monthly
Claude API credit, with OpenRouter as the fallback.

ClaudeApiLlm calls Claude through litellm's own Anthropic provider (the
Messages API, with the ANTHROPIC_API_KEY secret). Any forecast it cannot make
is redone on the same model through OpenRouter, so the Claude API never costs
a question:

- a rate limit, an overload or a server error is tried again after a pause,
  then handed to OpenRouter;
- a timeout, a refusal by Claude's safety classifiers or an empty answer goes
  to OpenRouter at once;
- a problem with the account (key missing or rejected, credit used up, spend
  limit reached, model not available), or timeouts in a row with no answer
  since those calls started (the Claude API hangs), also stops the Claude API
  for the rest of the run, so later forecasts go straight to OpenRouter.

At the end of the run ClaudeApiStatus.annotation() says, in one GitHub
annotation line, what went to OpenRouter and why.

The 5 forecasts of a question send Claude the same prompt, so every request
asks for Claude's prompt cache and the first forecast of a prompt goes a
little ahead of the others (see CACHE_HEAD_START_SECONDS).
"""
from __future__ import annotations

import asyncio
import contextlib
import hashlib
import logging
import random
import time
from collections import Counter

import litellm
from forecasting_tools import GeneralLlm

from budget import BudgetedLlm, RunBudgetExceeded

logger = logging.getLogger(__name__)

# Tries on the Claude API when it is busy (429, 529, server errors) before the
# forecast goes to OpenRouter. A burst of 25 calls at the start of a run can
# meet the Claude API's ramp limit, which clears within seconds.
CLAUDE_API_TRIES = 3
LONGEST_PAUSE_SECONDS = 60
# The run stops using the Claude API after this many timeouts in a row when
# no answer has come back since those calls started. A timed-out forecast
# waits 300 s before its OpenRouter tries, so a Claude API that hangs must not
# do that to every batch: the 40-minute job would run out of time. A batch's
# calls run side by side, so its slowest calls finish last: a few timeouts at
# the end of a batch that was otherwise answered come one after another, but
# answers came while they were waiting, so they do not mean it hangs.
TIMEOUTS_BEFORE_DOWN = 3
TIMED_OUT = "timed out"

DOWN, BUSY, FAILED = "down", "busy", "failed"

# Claude's prompt cache. The 5 forecasts of a question send Claude the same
# prompt (the question, the news and the instructions: about 8,500 tokens), and
# each used to pay for all of it. Every request now asks the Claude API to
# cache its prompt (automatic caching: a top-level cache_control field, which
# needs no beta header): the first forecast pays 1.25 times the input price to
# write it, and the other 4 read it back at a fortieth of the price on Claude
# Fable 5.2 ($0.20 per million tokens instead of $8), which cuts a question
# from about $0.78 to about $0.53. Claude gets the same prompt with the same
# settings, so the forecasts do not change. Cache entries last 5 minutes.
#
# Marking the prompt's own text instead would make litellm add the retired
# prompt-caching-2024-07-31 beta header, and the Claude API refuses beta
# values it does not know (see classify).
CACHE_CONTROL = {"type": "ephemeral"}

# A call cannot read what another call is still writing, so if all 5 started
# together, all 5 would pay in full. The first call for a prompt goes alone;
# the others wait until it ends or for CACHE_HEAD_START_SECONDS, whichever
# comes first. Claude has written the prompt to the cache once it starts to
# answer, a few seconds after the call starts, and a Fable forecast takes a
# minute or more, so the head start keeps the wait short.
CACHE_HEAD_START_SECONDS = 30


class ClaudeDeclined(RuntimeError):
    """Claude's safety classifiers declined: HTTP 200 with stop reason "refusal"."""


def classify(error: Exception) -> tuple[str, str]:
    """
    (DOWN, why) for a failure every later call this run would repeat (key,
    credit, spend limit, access); (BUSY, why) for one worth trying again after
    a pause; (FAILED, why) for anything else. A DOWN reason names the fix.
    """
    if isinstance(error, ClaudeDeclined):
        return FAILED, "declined by Claude's safety classifiers"
    if isinstance(error, (AssertionError, RuntimeError)):
        # GeneralLlm's own checks of the answer (their messages quote the
        # prompt, so the text checks below must not see them).
        return FAILED, "no usable answer"
    # The Claude API names its error type in the body, which litellm copies
    # into the message. litellm turns 402 and 403 into a generic connection
    # error, so the text is checked before the exception's type.
    text = str(error).lower()
    if "missing anthropic api key" in text:
        return DOWN, (
            "ANTHROPIC_API_KEY is not set; using OpenRouter. Save the key as a repository secret, "
            "or set TOURNAMENT_FORECAST_MODEL back to an OpenRouter model"
        )
    if "credit balance is too low" in text:
        return DOWN, "Claude API credit used up for this month; using OpenRouter until it renews"
    if "usage limits" in text or "enforced_spend_limit_reached" in text:
        return DOWN, (
            "Claude API spend limit reached; using OpenRouter until it resets. "
            "See platform.claude.com/settings/spend-limits"
        )
    if "authentication_error" in text or isinstance(error, litellm.AuthenticationError):
        return DOWN, (
            "ANTHROPIC_API_KEY rejected by the Claude API (HTTP 401); using OpenRouter. "
            "Create a new key at platform.claude.com and save it again as the ANTHROPIC_API_KEY secret"
        )
    if "permission_error" in text or isinstance(error, litellm.exceptions.PermissionDeniedError):
        return DOWN, (
            "ANTHROPIC_API_KEY may not use this model (HTTP 403); using OpenRouter. "
            "Check the key's workspace at platform.claude.com"
        )
    if "billing_error" in text:
        return DOWN, "Claude API billing problem (HTTP 402); using OpenRouter. Check billing at platform.claude.com"
    if "anthropic-beta" in text:
        return DOWN, (
            "The Claude API refused a beta header that litellm adds for this model (HTTP 400); "
            "using OpenRouter. Delete the TOURNAMENT_FORECAST_MODEL variable to use the default model"
        )
    if "not_found_error" in text or isinstance(error, litellm.NotFoundError):
        return DOWN, (
            "The Claude API does not offer this model to this key (HTTP 404); using OpenRouter. "
            "Check TOURNAMENT_FORECAST_MODEL"
        )
    # litellm's Timeout is a kind of APIConnectionError, so it comes first.
    if isinstance(error, litellm.Timeout):
        return FAILED, TIMED_OUT
    if isinstance(error, litellm.RateLimitError):
        return BUSY, "rate limited (HTTP 429)"
    if "overloaded" in text:
        return BUSY, "overloaded (HTTP 529)"
    if isinstance(
        error,
        (
            litellm.InternalServerError,
            litellm.ServiceUnavailableError,
            litellm.BadGatewayError,
            litellm.APIConnectionError,
        ),
    ):
        return BUSY, "server or connection error"
    if isinstance(error, litellm.BadRequestError):
        return FAILED, "request refused (HTTP 400)"
    return FAILED, type(error).__name__


def _seconds_to_wait(error: Exception, attempt: int) -> float:
    """The Claude API's retry-after when it sent one, else 10 s, 20 s; plus a
    few random seconds so a burst of calls does not come back all at once."""
    headers = getattr(error, "litellm_response_headers", None) or {}
    try:
        asked = float(headers.get("retry-after"))
    except (TypeError, ValueError):
        asked = 10.0 * attempt
    return min(max(asked, 1.0), LONGEST_PAUSE_SECONDS) + random.uniform(0, 3)


async def _pause(seconds: float) -> None:
    await asyncio.sleep(seconds)


class ClaudeApiStatus:
    """What the Claude API did this run, shared by all its forecasts."""

    def __init__(self, clock=time.monotonic) -> None:
        self.down_reason: str | None = None
        self.answered = 0  # forecasts written on the Claude API
        self.redone = 0  # forecasts made on OpenRouter instead
        self.causes: Counter = Counter()
        self.timeouts_in_a_row = 0
        self._clock = clock
        self._last_answer_at: float | None = None
        # For the monthly count of Claude API credit (claude_month.py): the
        # price of every reply the Claude API sent, a refusal or an answer
        # cut off at max_tokens included (those are charged but raise, so the
        # run budget does not see them), and the most each timed-out call
        # could have been charged.
        self.billed_usd = 0.0
        self.timeouts_worst_usd = 0.0
        self._timed_out_while_down = False
        # Replies whose prompt was read from Claude's prompt cache, and all
        # replies, for the run's summary line.
        self.replies = 0
        self.replies_from_cache = 0

    def note_answer(self) -> None:
        self.answered += 1
        self.timeouts_in_a_row = 0
        self._last_answer_at = self._clock()

    def started(self) -> float:
        """When a call starts, for note_failure."""
        return self._clock()

    def _no_answer_since(self, started_at: float | None) -> bool:
        if self._last_answer_at is None:
            return True
        return started_at is not None and self._last_answer_at < started_at

    def note_failure(self, error: Exception, started_at: float | None = None) -> str:
        kind, why = classify(error)
        if why == TIMED_OUT:
            self.timeouts_in_a_row += 1
            if (
                self.timeouts_in_a_row >= TIMEOUTS_BEFORE_DOWN
                and self.down_reason is None
                and self._no_answer_since(started_at)
            ):
                self.down_reason = (
                    f"The Claude API timed out {self.timeouts_in_a_row} times in a row with no answer "
                    "in between; using OpenRouter for the rest of this run"
                )
                self._timed_out_while_down = True
        if kind == DOWN and self.down_reason is None:
            self.down_reason = why
        self.causes[why] += 1
        return why

    def credit_used_usd(self) -> float:
        """
        The Claude API credit this run used, as far as the bot can tell: every
        reply's price, plus the most each timed-out call could have cost,
        except when the timeouts stopped the Claude API for the run. Then it
        was not answering at all (an outage), so those calls are taken to have
        written nothing.
        """
        timeouts = 0.0 if self._timed_out_while_down else self.timeouts_worst_usd
        return self.billed_usd + timeouts

    def note_cache_use(self, read_tokens: int) -> None:
        self.replies += 1
        if read_tokens > 0:
            self.replies_from_cache += 1

    def cache_line(self) -> str | None:
        """One line for the run's log, or None when the Claude API sent no reply."""
        if not self.replies:
            return None
        return (
            f"Claude API prompt cache: {self.replies_from_cache} of {self.replies} "
            "replies read the prompt from the cache."
        )

    def annotation(self) -> str | None:
        """
        One GitHub annotation for the run's page, or None when the Claude API
        made every forecast (or was not used). A warning, not an error: the
        forecasts were made on OpenRouter, so the run did its job.
        """
        if self.down_reason and self.answered:
            return (
                f"::warning title=Claude API stopped partway through this run::{self.down_reason}. "
                f"It made {self.answered} forecast(s); {self.redone} were made on OpenRouter instead."
            )
        if self.down_reason:
            return (
                f"::warning title=Claude API not used::{self.down_reason}. "
                f"{self.redone} forecast(s) were made on OpenRouter instead."
            )
        if self.redone:
            causes = ", ".join(f"{why} x{n}" for why, n in self.causes.most_common())
            return (
                f"::warning title=Some forecasts used OpenRouter::The Claude API could not make "
                f"{self.redone} of {self.answered + self.redone} forecast(s) ({causes}); "
                "they were redone on OpenRouter."
            )
        return None


def _price_per_token(model: str, field: str) -> float:
    """A price from litellm's list: "input_cost_per_token" or another field."""
    entry = litellm.model_cost.get(model) or litellm.model_cost.get(model.split("/", 1)[-1]) or {}
    try:
        return float(entry.get(field) or 0.0)
    except (TypeError, ValueError):
        return 0.0


class ClaudeApiLlm(BudgetedLlm):
    """
    Claude on the Claude API, under the run budget like every other model.
    A forecast it cannot make is redone on `fallback` (an OpenRouter model,
    see bot_config.openrouter_twin); without a fallback its errors are raised
    as usual.
    """

    def __init__(
        self,
        *args,
        status: ClaudeApiStatus,
        fallback: GeneralLlm | None = None,
        **kwargs,
    ) -> None:
        # Tries are counted here, not by GeneralLlm: an account problem must
        # not be tried again, and a busy API is tried after its retry-after.
        super().__init__(*args, allowed_tries=1, cache_control=dict(CACHE_CONTROL), **kwargs)
        self.status = status
        self.fallback = fallback
        # One per prompt this run: an event set when the first call for it
        # ends, and when its head start ends (event-loop time).
        self._first_calls: dict[str, tuple[asyncio.Event, float]] = {}

    async def invoke(self, prompt, system_prompt: str | None = None) -> str:
        if self.fallback is None:
            async with self._first_call_ahead(prompt, system_prompt):
                return await self._invoke_on_claude_api(prompt, system_prompt)
        if self.status.down_reason is None:
            async with self._first_call_ahead(prompt, system_prompt):
                # The Claude API may have been stopped for the run while
                # this call waited.
                if self.status.down_reason is None:
                    started_at = self.status.started()
                    try:
                        return await self._invoke_on_claude_api(prompt, system_prompt)
                    except RunBudgetExceeded:
                        raise
                    except Exception as e:
                        why = self.status.note_failure(e, started_at)
                        logger.warning(
                            f"The Claude API could not make this forecast ({why}); "
                            f"redoing it on {self.fallback.model}."
                        )
        self.status.redone += 1
        return await self.fallback.invoke(prompt, system_prompt)

    @contextlib.asynccontextmanager
    async def _first_call_ahead(self, prompt, system_prompt: str | None):
        """
        The first call for a prompt goes at once; a later call with the same
        prompt waits until the first one ends, or until CACHE_HEAD_START_SECONDS
        after the first one started, so that it reads the prompt from the cache
        the first one wrote. The first call's end includes a failure: the
        others then go ahead (and follow the usual rules) without waiting any
        longer. A call that comes along after the head start has passed (the
        second step of a conditional question, say) does not wait at all.
        """
        key = hashlib.sha256(repr((system_prompt, prompt)).encode()).hexdigest()
        loop = asyncio.get_running_loop()
        first_call = self._first_calls.get(key)
        if first_call is None:
            done = asyncio.Event()
            self._first_calls[key] = (done, loop.time() + CACHE_HEAD_START_SECONDS)
            try:
                yield
            finally:
                done.set()
        else:
            done, head_start_ends = first_call
            wait = head_start_ends - loop.time()
            if wait > 0 and not done.is_set():
                try:
                    await asyncio.wait_for(done.wait(), wait)
                except asyncio.TimeoutError:
                    pass
            yield

    async def _invoke_on_claude_api(self, prompt, system_prompt: str | None) -> str:
        attempt = 1
        while True:
            try:
                answer = await super().invoke(prompt, system_prompt)
                self.status.note_answer()
                return answer
            except RunBudgetExceeded:
                raise
            except Exception as e:
                kind, why = classify(e)
                if kind != BUSY or attempt == CLAUDE_API_TRIES or self.status.down_reason:
                    raise
                wait = _seconds_to_wait(e, attempt)
                logger.info(f"Claude API {why}; trying again in {wait:.0f} s.")
                await _pause(wait)
                attempt += 1

    def _most_a_call_can_cost(self, prompt) -> float:
        """
        A timed-out call's worst case: its prompt plus max_tokens written. The
        prompt is priced as a cache write (1.25 times the input price), since
        the first call for a prompt writes it to the cache.
        """
        max_tokens = int(self.litellm_kwargs.get("max_tokens") or 16000)
        prompt_tokens = len(str(prompt)) // 3  # about 4 characters a token; rounded up
        prompt_price = max(
            _price_per_token(self.model, "input_cost_per_token"),
            _price_per_token(self.model, "cache_creation_input_token_cost"),
        )
        return (
            prompt_tokens * prompt_price
            + max_tokens * _price_per_token(self.model, "output_cost_per_token")
        )

    def _counts_as_a_call(self, error: Exception) -> bool:
        # The Claude API does not bill a request it turns away as busy (429,
        # 529, server errors), and CLAUDE_API_TRIES bounds those tries, so
        # they do not use up the run's call limit, which the parser needs.
        return classify(error)[0] != BUSY

    async def _call_litellm(self, prompt):
        try:
            response = await super()._call_litellm(prompt)
        except litellm.Timeout:
            self.status.timeouts_worst_usd += self._most_a_call_can_cost(prompt)
            raise
        # Every reply is charged, whether or not it turns out to be a usable
        # forecast.
        cost = (getattr(response, "_hidden_params", None) or {}).get("response_cost")
        try:
            self.status.billed_usd += float(cost or 0.0)
        except (TypeError, ValueError):
            pass
        usage = getattr(response, "usage", None)
        read = int(getattr(usage, "cache_read_input_tokens", 0) or 0)
        written = int(getattr(usage, "cache_creation_input_tokens", 0) or 0)
        self.status.note_cache_use(read)
        logger.info(
            f"Claude API reply: {read} prompt tokens read from the cache, {written} written to it."
        )
        # A refusal is a normal answer whose stop reason is "refusal"; any
        # text in it is not a forecast.
        if response.choices and response.choices[0].finish_reason == "refusal":
            raise ClaudeDeclined("Claude declined to answer (stop reason: refusal)")
        return response
