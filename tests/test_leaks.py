"""Dictionary-entry text leaking into glosses and translations, and a glossary rendering said twice."""

from kavi.lint import dictionary_leak, trim_leak, undouble
from kavi.pipeline import give_way


def test_dictionary_marks_are_caught():
    for leaked in ("seed 〔Skt. bīja〕", "from √kṛ", "offering, PTSD s.v.", "See 2. kāya", "maker, q.v."):
        assert dictionary_leak(leaked), leaked
    for sound in ("coming into being", "see the seed", "he sees 2 things", "of the great elements"):
        assert not dictionary_leak(sound), sound
    assert not dictionary_leak("the root √gam", "√gam is a root")          # the source writes the mark itself
    assert dictionary_leak("seed " * 40, "bīja", gloss=True) and not dictionary_leak("seed " * 40, "bīja")


def test_a_leaked_gloss_is_cut_at_its_mark():
    assert trim_leak("seed 〔Skt. bīja; PTSD〕") == "seed"
    assert trim_leak("√kṛ, to do") == "?"
    assert trim_leak("seed") == "seed"


def test_a_rendering_is_not_said_twice():
    assert undouble("the primary primary primary cause", "the cause", ["primary cause"]) == "the primary cause"
    assert undouble("a world system system", "a world system", ["world system"]) == "a world system"
    assert undouble("trees trees", "trees", ["tree"]) == "trees"
    assert undouble("gate gate", "gate gate", ["gate"]) == "gate gate"       # doubled before: the text's own


def test_substitution_is_idempotent():
    once = give_way("from the cause", "cause", "primary cause")
    assert once == "from the primary cause" and give_way(once, "cause", "primary cause") == once
    for text in (once, "primary causes", "causes and primary causes"):
        again = undouble(give_way(text, "cause", "primary cause", ["cause"]), text, ["primary cause", "cause"])
        assert "primary primary" not in again
