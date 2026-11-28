"""One planner for all three stages: how a text is cut into passes, and nothing else.

Each stage is given as much context as the model can hold. Only the context window and the output limit ever split a text:
a pass that fits is a single pass, and a short text such as the Heart Sūtra is three of them. There are no fixed word or
segment batches anywhere.

A pass costs its prompt, plus the reply and the thinking it will need, plus a margin (``pass_cost``). The prompt's size is
estimated from its text (``TokenEstimator``: conservative, because IAST takes many tokens a word) and corrected by the
tokens the server reports after each call. ``plan`` cuts an ordered list of items (paragraphs, units) into the fewest passes
that fit, each as large as fits, cut only between items; an item that alone is too big is split inside, and only then.
At run time a reply cut at its limit, or one with units missing, makes the pass halve and redo (``run_pass``).
"""

from __future__ import annotations

import math
import re
from typing import Callable, Sequence, TypeVar

T = TypeVar("T")
R = TypeVar("R")

CHARS_PER_TOKEN = 2.5      # a conservative start: English runs at about four characters a token, IAST at three or fewer
SAFETY = 0.9               # the ratio the server reported, less a tenth: a prompt that does not fit is cut without a word
MARGIN_TOKENS = 512        # kept free beyond the prompt, the reply and the thinking
REPLY_SPARE = 1.25         # a reply is expected a quarter longer than its estimate


class CannotHalve(Exception):
    """A pass of one item failed, and one item cannot be halved."""


class TokenEstimator:
    """Tokens of a text, from its length, corrected by what the server reports."""

    def __init__(self, chars_per_token: float = CHARS_PER_TOKEN):
        self.chars_per_token = chars_per_token

    def __call__(self, text: str) -> int:
        return math.ceil(len(text) / self.chars_per_token)

    def observe(self, chars: int, tokens: int) -> None:
        """Correct the estimate with a prompt of ``chars`` characters that the server counted as ``tokens`` (a short
        prompt says little about a long one and is ignored)."""
        if tokens > 0 and chars >= 200:
            self.chars_per_token = max(1.0, chars / tokens * SAFETY)


def estimate_tokens(text: str, chars_per_token: float = CHARS_PER_TOKEN) -> int:
    """A conservative estimate of the tokens in ``text``."""
    return math.ceil(len(text) / chars_per_token)


def pass_cost(prompt_tokens: int, reply_tokens: int, thinking: bool | str = False,
              thinking_headroom: int = 16384, margin: int = MARGIN_TOKENS) -> int:
    """What one pass takes of the context: its prompt, its reply (with a quarter to spare), the room thinking needs when
    it is on, and a margin."""
    return prompt_tokens + math.ceil(reply_tokens * REPLY_SPARE) + (thinking_headroom if thinking else 0) + margin


def output_budget(reply_tokens: int, context: int, prompt_tokens: int, thinking: bool | str = False,
                  thinking_headroom: int = 16384, max_output: int = 0, margin: int = MARGIN_TOKENS) -> int:
    """``num_predict`` for one call: the reply expected plus the room thinking needs plus a margin, capped by the context
    left after the prompt and by ``max_output`` when that is set (0: no cap). Never below 256."""
    want = math.ceil(reply_tokens * REPLY_SPARE) + (thinking_headroom if thinking else 0) + margin
    room = context - prompt_tokens - margin
    n = min(want, room)
    if max_output > 0:
        n = min(n, max_output)
    return max(n, 256)


def plan(items: Sequence[T], cost: Callable[[Sequence[T]], int], limit: int,
         split_item: Callable[[T], Sequence[T]] | None = None) -> list[list[T]]:
    """Cut ordered ``items`` into passes. One pass when ``cost(all items)`` fits ``limit``; otherwise the fewest, each as
    large as fits, cut only between items. An item that alone does not fit is split with ``split_item`` (when given) and
    its parts planned in its place; one that cannot be split stays whole in a pass of its own, which the caller sees
    costs more than ``limit``."""
    pending = list(items)
    if not pending:
        return []
    if cost(pending) <= limit:
        return [pending]
    passes: list[list[T]] = []
    current: list[T] = []
    while pending:
        item = pending.pop(0)
        if cost(current + [item]) <= limit:
            current.append(item)
            continue
        if current:                              # the largest boundary that works: close the pass before this item
            passes.append(current)
            current = []
            pending.insert(0, item)
            continue
        parts = list(split_item(item)) if split_item else []
        if len(parts) > 1:                       # one item alone is too big: split it, and only then
            pending = parts + pending
        else:
            passes.append([item])
    if current:
        passes.append(current)
    return passes


def halve(chunk: Sequence[T], weight: Callable[[T], int] | None = None) -> tuple[list[T], list[T]]:
    """A pass cut in two at the item boundary that best balances the weights (by default the item counts)."""
    items = list(chunk)
    if len(items) < 2:
        raise CannotHalve(f"a pass of {len(items)} item cannot be halved")
    weights = [max(1, weight(i)) if weight else 1 for i in items]
    half, running, best, best_gap = sum(weights) / 2, 0, 1, float("inf")
    for k in range(1, len(items)):
        running += weights[k - 1]
        if abs(running - half) < best_gap:
            best, best_gap = k, abs(running - half)
    return items[:best], items[best:]


def run_pass(chunk: Sequence[T], attempt: Callable[[list[T]], R | None],
             halve_fn: Callable[[Sequence[T]], tuple[list[T], list[T]]] = halve,
             on_halve: Callable[[int, int, int], None] | None = None) -> list[R]:
    """Run ``attempt(chunk)``, which returns its result, or None when the pass failed (the reply was cut at its limit, or
    units are missing). A failed pass is halved and each half redone, recursively; a pass of one item that fails raises
    ``CannotHalve``. The results come back in order."""
    result = attempt(list(chunk))
    if result is not None:
        return [result]
    first, second = halve_fn(chunk)
    if on_halve:
        on_halve(len(chunk), len(first), len(second))
    return run_pass(first, attempt, halve_fn, on_halve) + run_pass(second, attempt, halve_fn, on_halve)


_BOUNDARY = re.compile(r"(?<=[.!?।॥])\s+|\n+")


def split_text(text: str) -> list[str]:
    """A text cut in two at the sentence or line boundary nearest its middle (``[text]`` when it has none): for a single
    paragraph that alone is too big for a pass."""
    cuts = [m.end() for m in _BOUNDARY.finditer(text.strip("\n"))]
    body = text.strip("\n")
    cuts = [c for c in cuts if 0 < c < len(body)]
    if not cuts:
        return [text]
    mid = len(body) / 2
    cut = min(cuts, key=lambda c: abs(c - mid))
    return [body[:cut].rstrip(), body[cut:].lstrip()]
