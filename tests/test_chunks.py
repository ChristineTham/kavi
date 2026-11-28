"""Phase A3: the one planner for all three stages."""

import pytest

from kavi.chunks import (CannotHalve, TokenEstimator, halve, output_budget, pass_cost, plan, run_pass,
                         split_text)


def total(items):
    return sum(items)


def test_the_estimate_is_conservative_and_corrected_by_the_server():
    est = TokenEstimator()
    text = "a" * 1000
    assert est(text) == 400                         # 2.5 characters a token to start with
    est.observe(1000, 250)                          # the server counted four characters a token: less a tenth, 3.6
    assert est(text) == 278
    est.observe(50, 10)                             # a short prompt says little about a long one
    est.observe(1000, 0)                            # nor does a count of zero
    assert est(text) == 278


def test_a_text_that_fits_is_a_single_pass():
    assert plan([3, 4, 5], total, 12) == [[3, 4, 5]]
    assert plan([], total, 12) == []


def test_a_text_that_does_not_fit_is_cut_between_items_each_pass_as_large_as_fits():
    out = plan([5, 5, 5, 5, 5], total, 12)
    assert out == [[5, 5], [5, 5], [5]]
    assert [x for p in out for x in p] == [5] * 5   # nothing lost, nothing reordered
    assert plan([4, 4, 4, 9, 2], total, 12) == [[4, 4, 4], [9, 2]]     # the largest boundary that works


def test_an_item_that_alone_is_too_big_is_split_inside_and_only_then():
    split = lambda n: [n // 2, n - n // 2] if n > 1 else [n]
    assert plan([3, 20, 3], total, 12, split) == [[3], [10], [10], [3]]
    assert plan([3, 20, 3], total, 12) == [[3], [20], [3]]             # without a splitter it stays whole, alone
    assert plan([3, 4, 5], total, 12, split) == [[3, 4, 5]]            # nothing is split while it fits


def test_a_long_paragraph_is_split_at_the_sentence_nearest_its_middle():
    assert split_text("One two three. Four five six seven eight nine. Ten.") == \
        ["One two three.", "Four five six seven eight nine. Ten."]
    assert split_text("no boundary at all") == ["no boundary at all"]
    assert split_text("verse a\nverse b\nverse c") == ["verse a", "verse b\nverse c"]


def test_halving_balances_by_weight_and_a_single_item_cannot_be_halved():
    assert halve([1, 1, 1, 1]) == ([1, 1], [1, 1])
    assert halve([10, 1, 1, 1], weight=lambda x: x) == ([10], [1, 1, 1])
    assert halve(["a", "bb", "ccc"], weight=len) == (["a", "bb"], ["ccc"])
    with pytest.raises(CannotHalve):
        halve([1])


def test_a_pass_that_succeeds_is_not_halved():
    assert run_pass([1, 2, 3], lambda c: sum(c)) == [6]


def test_a_pass_that_fails_is_halved_and_each_half_redone_in_order():
    calls, halved = [], []

    def attempt(chunk):
        calls.append(list(chunk))
        return sum(chunk) if len(chunk) <= 2 else None      # a reply cut at its limit, or units missing

    out = run_pass([1, 2, 3, 4, 5], attempt, on_halve=lambda n, a, b: halved.append((n, a, b)))
    assert out == [3, 3, 9]
    assert calls == [[1, 2, 3, 4, 5], [1, 2], [3, 4, 5], [3], [4, 5]]
    assert halved == [(5, 2, 3), (3, 1, 2)]
    with pytest.raises(CannotHalve):
        run_pass([7], lambda c: None)


def test_the_reply_limit_is_what_the_work_needs_capped_by_the_context_left():
    assert output_budget(1000, 262144, 5000) == 1250 + 512
    assert output_budget(1000, 262144, 5000, thinking=True) == 1250 + 16384 + 512
    assert output_budget(1000, 4096, 3000, thinking=True) == 4096 - 3000 - 512      # the context left caps it
    assert output_budget(1000, 262144, 5000, thinking=True, max_output=2000) == 2000
    assert output_budget(10, 1000, 990) == 256                                      # never below 256
    assert pass_cost(5000, 1000, thinking=True) == 5000 + 1250 + 16384 + 512
