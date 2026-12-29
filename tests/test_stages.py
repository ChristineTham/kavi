"""The redesigned stages, tested offline with a fake model.

Stage 2 (B3): lines 2 and 3 from the original text and the lexicon alone, planned by the context window, halved after a pass
that fails, a unit asked again for the words it missed, a fallback for what stays unanswered.
"""
import json

import pytest
from kavi.config import Settings
from kavi.dpd import DPD
from kavi.interlinear import ANALYSIS_SCHEMA, analyse_tokens
from kavi.models import Reply
from kavi.pipeline import Translator
from kavi.segment import parse_markdown

s = Settings()
pytestmark = pytest.mark.skipif(not s.dpd_db.exists(), reason="dpd.db not available")

TEXTS = ["Evaṃ me sutaṃ.", "Ekaṃ samayaṃ bhagavā kurūsu viharati.", "Atha kho āyasmā ānando bhagavantaṃ etadavoca."]


class FakeModel:
    num_ctx = 262144

    def __init__(self, answer):
        self.answer, self.calls = answer, []

    def chat(self, messages, **kw):
        self.calls.append((messages, kw))
        result = self.answer(messages[-1]["content"], len(self.calls))
        text, finish = result if isinstance(result, tuple) else (result, "stop")      # (text, finish reason) for a cut reply
        return Reply(text, finish, 10, 0.1, "thinking", len(messages[-1]["content"]) // 3, self.num_ctx, kw.get("max_tokens", 0))


class FakePool:
    def __init__(self, model):
        self.model = model

    def get(self, role):
        return self.model

    def release(self, role):
        pass


@pytest.fixture(scope="module")
def dpd():
    return DPD(s.dpd_db, s.decon_db, s.decon_json)


def make(dpd, model, tmp_path, texts=TEXTS, use_cache=False, **settings):
    st = Settings()
    st.cache_dir = tmp_path
    for key, value in settings.items():
        setattr(st, key, value)
    tr = Translator(st, dpd, FakePool(model), progress=lambda m: None, use_cache=use_cache)
    blocks = parse_markdown("\n\n".join(texts))
    units = [tr._unit(b, t, f"{i}.1") for i, (b, t) in enumerate(zip(blocks, texts), 1)]
    for u in units:
        u.tokens = analyse_tokens(dpd, u.masked or u.source)
    return tr, units


def answer_for(units, words=None):
    """The JSON a model would give: parse 1 and the gloss g<n> for every word (only the numbers in ``words``)."""
    def one(u):
        return {"n": u.number, "words": [{"n": n, "parse": 1, "gloss": f"g{n}"} for n, t in enumerate(u.tokens, 1)
                                         if not t.punct and (words is None or n in words)]}
    return json.dumps({"units": [one(u) for u in units]})


def asked(units, prompt):
    return [u for u in units if f"[{u.number}]" in prompt]


def test_stage_two_shows_the_model_no_translation_and_asks_for_none(dpd, tmp_path):
    model = FakeModel(lambda prompt, n: "")
    tr, units = make(dpd, model, tmp_path)
    units[0].initial_draft = "XYZZY a planted Stage 1 draft"        # whatever Stage 1 wrote is nowhere in Stage 2's prompt
    model.answer = lambda prompt, n: answer_for(units)
    tr.stage2(units, whole_source="\n".join(TEXTS))
    prompts = [m["content"] for messages, kw in model.calls for m in messages]
    assert model.calls and all("XYZZY" not in p for p in prompts)
    _, kw = model.calls[0]
    assert kw["schema"] is ANALYSIS_SCHEMA and "translation" not in json.dumps(kw["schema"])
    assert kw["thinking"] is True and kw["max_tokens"] > 1000


def test_the_text_that_fits_is_one_pass_and_its_answers_become_lines_two_and_three(dpd, tmp_path):
    model = FakeModel(lambda prompt, n: "")
    tr, units = make(dpd, model, tmp_path)
    model.answer = lambda prompt, n: answer_for(units)
    stats = tr.stage2(units, whole_source="\n".join(TEXTS))
    assert len(model.calls) == 1 and stats["passes"] == 1 and stats["plan"] == [["1.1", "2.1", "3.1"]]
    assert stats["unanswered"] == 0 and stats["whole_source"] == "included" and stats["asked"] == 3
    assert all(u.answered and not u.unanswered for u in units)
    assert [t.gloss for t in units[0].tokens] == ["g1", "g2", "g3"]
    assert all(t.chosen is not None for t in units[0].tokens)
    assert tr.runlog.totals("stage2")["calls"] == 1 and tr.runlog.calls[0]["thinking"] == "thinking"
    assert tr.runlog.stages["stage2"]["passes"] == 1


def test_a_unit_missing_words_is_asked_again_and_what_stays_unanswered_falls_back(dpd, tmp_path):
    model = FakeModel(lambda prompt, n: "")
    tr, units = make(dpd, model, tmp_path, texts=TEXTS[:1])
    model.answer = lambda prompt, n: answer_for(units, words={1})            # only the first word, every time
    stats = tr.stage2(units)
    assert len(model.calls) == 3 and stats["reasks"] == 2                     # the first ask, two re-asks, then the fallback
    u = units[0]
    assert u.unanswered == {2, 3} and not u.answered and stats["unanswered"] == 2
    assert u.tokens[0].gloss == "g1" and u.tokens[1].gloss and u.tokens[2].gloss      # the others: the dictionary's meaning
    assert all(t.chosen is not None for t in u.tokens)                        # and the lexicon's first reading


def test_the_words_a_second_ask_supplies_complete_the_unit(dpd, tmp_path):
    model = FakeModel(lambda prompt, n: "")
    tr, units = make(dpd, model, tmp_path, texts=TEXTS[:1])
    model.answer = lambda prompt, n: answer_for(units, words={1} if n == 1 else {2, 3})
    stats = tr.stage2(units)
    assert len(model.calls) == 2 and stats["reasks"] == 1 and stats["unanswered"] == 0
    assert [t.gloss for t in units[0].tokens] == ["g1", "g2", "g3"] and units[0].answered


def test_a_pass_the_model_cannot_answer_is_halved(dpd, tmp_path):
    model = FakeModel(lambda prompt, n: "")
    tr, units = make(dpd, model, tmp_path)
    model.answer = lambda prompt, n: "" if len(asked(units, prompt)) > 1 else answer_for(asked(units, prompt))
    stats = tr.stage2(units)
    assert stats["halvings"] == 2 and len(model.calls) == 5 and all(u.answered for u in units)
    assert stats["plan"] == [["1.1", "2.1", "3.1"]]                           # planned as one pass; the failures halved it


def test_a_small_window_cuts_the_text_between_units_and_drops_a_whole_text_that_does_not_fit(dpd, tmp_path):
    model = FakeModel(lambda prompt, n: "")
    model.num_ctx = 1500
    tr, units = make(dpd, model, tmp_path, think2=False, context_tokens=1500)
    model.answer = lambda prompt, n: answer_for(asked(units, prompt))
    stats = tr.stage2(units, whole_source="word " * 2000)
    assert stats["plan"] == [["1.1"], ["2.1"], ["3.1"]] and len(model.calls) == 3
    assert stats["whole_source"].startswith("omitted") and all(u.answered for u in units)


def test_a_fully_answered_unit_is_cached_and_not_asked_again(dpd, tmp_path):
    model = FakeModel(lambda prompt, n: "")
    tr, units = make(dpd, model, tmp_path, use_cache=True)
    model.answer = lambda prompt, n: answer_for(units)
    tr.stage2(units)
    assert len(model.calls) == 1
    again = FakeModel(lambda prompt, n: "never asked")
    tr2, units2 = make(dpd, again, tmp_path, use_cache=True)
    stats = tr2.stage2(units2)
    assert not again.calls and stats["cached"] == 3 and all(u.s2_cached for u in units2)
    assert [t.gloss for t in units2[0].tokens] == ["g1", "g2", "g3"]


# ---------------------------------------------------------------------------------------------------------------------
# Stage 1 (C2): a free translation of the whole text
# ---------------------------------------------------------------------------------------------------------------------

from kavi import stage1
from kavi.stage1 import SECTIONS, clean_text, hints_for, match_paragraphs, paragraphs_of, plain_text, sections_text

FREE = "Thus heard by me.\n\nAt one time the Bhagavā was staying among the Kurus.\n\nThen indeed the Venerable Ananda said this to the Bhagavā."


def test_stage_one_gives_the_model_the_whole_text_in_one_pass_with_no_numbering_and_no_schema(dpd, tmp_path):
    model = FakeModel(lambda prompt, n: FREE)
    tr, units = make(dpd, model, tmp_path)
    result = stage1.run(tr, units)
    assert len(model.calls) == 1 and result.stats["passes"] == 1 and result.stats["plan"] == [["1.1", "2.1", "3.1"]]
    messages, kw = model.calls[0]
    prompt = messages[-1]["content"]
    assert prompt.index("Evaṁ me sutaṁ") < prompt.index("Ekaṁ samayaṁ") < prompt.index("Atha kho")   # the whole text, in order
    assert "[1]" not in prompt and "schema" not in kw and kw["thinking"] is True
    assert "Rules:" in prompt and "Thus heard by me" in prompt and "natural idiomatic English" in prompt
    assert result.text.count("\n\n") == 2 and result.matched is not None and len(result.matched) == 3
    assert result.stats["complete"] and tr.runlog.files["stage1.txt"].strip() == result.text
    assert tr.runlog.stages["stage1"]["passes"] == 1 and tr.runlog.totals("stage1")["calls"] == 1


def test_the_hints_stand_on_the_words_of_the_text(dpd, tmp_path):
    model = FakeModel(lambda prompt, n: FREE)
    tr, units = make(dpd, model, tmp_path)
    stage1.run(tr, units)
    prompt = model.calls[0][0][-1]["content"]
    assert "«bhagavā»" in prompt or "«bhagavantaṁ»" in prompt          # a name, title or kinship word is marked where it stands
    assert "kho{" in prompt                                           # a particle is followed by its English in braces
    assert "are not copied" in prompt


def test_each_section_can_be_switched_off(dpd, tmp_path):
    model = FakeModel(lambda prompt, n: FREE)
    tr, units = make(dpd, model, tmp_path)
    hints = hints_for(tr, units)
    full = sections_text(hints, set())
    assert full["rules"] and full["names"] and full["particles"]
    for name in SECTIONS:
        assert sections_text(hints, {name})[name] == ""
    off = ("rules", "names", "particles")
    tr2, units2 = make(dpd, FakeModel(lambda prompt, n: FREE), tmp_path, stage1_off=off)
    stage1.run(tr2, units2)
    prompt = tr2.models.get("stage1").calls[0][0][-1]["content"]
    assert "Rules:" not in prompt and "kho{" not in prompt and "«" not in prompt


def test_the_marks_of_the_hints_are_taken_out_of_the_reply(dpd, tmp_path):
    model = FakeModel(lambda prompt, n: "")
    tr, units = make(dpd, model, tmp_path)
    hints = hints_for(tr, units)
    text = clean_text("then{so} «Bhagavā» said na·āgacchasi to ‹kalyāṇi›\n\nhe went", hints, ["para", "para"])
    assert "{" not in text and "«" not in text and "‹" not in text and "·" not in text
    assert text.startswith("Then") and text.split("\n\n")[1] == "He went."              # a capital; a full stop on a paragraph


def test_a_reply_cut_at_its_limit_is_continued_from_where_it_stopped(dpd, tmp_path):
    parts = ["Thus heard by me.\n\nAt one time the Bhagavā was staying among the", " Kurus.\n\nThen indeed the Venerable Ānanda said this to the Bhagavā."]
    model = FakeModel(lambda prompt, n: (parts[0], "length") if n == 1 else parts[1])
    tr, units = make(dpd, model, tmp_path)
    result = stage1.run(tr, units)
    assert len(model.calls) == 2 and result.stats["continuations"] == 1
    assert "among the Kurus." in result.text and result.text.count("\n\n") == 2
    assert "Continue the translation exactly from where you stopped" in model.calls[1][0][-1]["content"]
    assert model.calls[1][0][-2]["content"] == parts[0]                                   # the partial reply is part of the conversation


def test_a_translation_that_stops_short_is_asked_for_its_tail_with_what_came_before(dpd, tmp_path):
    tail = "At one time the Bhagavā was staying among the Kurus.\n\nThen indeed the Venerable Ānanda said this to the Bhagavā."
    model = FakeModel(lambda prompt, n: "Thus heard by me." if n == 1 else tail)
    tr, units = make(dpd, model, tmp_path)
    result = stage1.run(tr, units)
    assert len(model.calls) == 2 and result.stats["tails"] == 1 and result.stats["complete"] and result.matched is not None
    second = model.calls[1][0][-1]["content"]
    assert "Evaṁ me sutaṁ" in second and "Thus heard by me." in second                   # the earlier source and its translation
    assert second.index("Ekaṁ samayaṁ") > second.index("Translate only the next part")      # then the next part
    assert "Atha kho" in second


def test_a_small_window_cuts_the_text_into_passes_each_given_what_came_before(dpd, tmp_path):
    answers = {"Evaṁ me": "Thus heard by me.", "Ekaṁ samayaṁ": "At one time the Bhagavā was staying among the Kurus.",
               "Atha kho": "Then indeed the Venerable Ānanda said this to the Bhagavā."}
    model = FakeModel(lambda prompt, n: next(v for k, v in answers.items() if k in prompt.split("text:\n")[-1]))
    model.num_ctx = 2000
    tr, units = make(dpd, model, tmp_path, think1=False, context_tokens=2000)
    result = stage1.run(tr, units)
    assert result.stats["passes"] == 3 and result.stats["plan"] == [["1.1"], ["2.1"], ["3.1"]]
    third = model.calls[2][0][-1]["content"]
    assert "Evaṁ me sutaṁ" in third and "Thus heard by me." in third and "among the Kurus." in third   # the passes before it
    assert result.text.count("\n\n") == 2 and result.matched is not None


def test_the_plain_text_keeps_paragraphs_and_verse_lines_and_drops_the_markup(dpd):
    blocks = [b for b in parse_markdown("A *marked* line, one.\nA line two.\n\nFirst sentence. Second sentence.") if b.kind == "para"]
    verse = [Translator._unit(blocks[0], "A *marked* line, one.", "1.1", verse=True), Translator._unit(blocks[0], "A line two.", "1.2", verse=True)]
    para = [Translator._unit(blocks[1], "First sentence.", "2.1"), Translator._unit(blocks[1], "Second sentence.", "2.2")]
    text = plain_text(verse + para)
    assert text == "A marked line, one.\nA line two.\n\nFirst sentence. Second sentence."          # the emphasis marks are gone
    assert match_paragraphs(2, text) == ["A marked line, one.\nA line two.", "First sentence. Second sentence."]
    assert match_paragraphs(3, text) is None and paragraphs_of("a\n\n\nb\n") == ["a", "b"]


# ---------------------------------------------------------------------------------------------------------------------
# Stage 3 (D2, D3): line 4 from Stage 1 and Stage 2, as an agentic loop
# ---------------------------------------------------------------------------------------------------------------------

from kavi import stage3
from kavi.stage3 import judge_messages, parse_lines, parse_verdicts, unit_block

def numbered(lines):
    return "\n".join(f"{n} {text}" for n, text in lines.items())


BASE = {"1.1": "Thus heard by me.", "2.1": "At one time the Bhagavā was staying among the Kurus.",
        "3.1": "Then indeed the Venerable Ananda said this to the Bhagavā."}                # the free translation's sentences, as it has them
PROBLEM_2 = "At one time the Bhagavā viharati among the Kurus."                            # a source word left in the English: a problem a check finds
FREE_2 = FREE.replace(BASE["2.1"], PROBLEM_2)                                                # a free translation with that problem in its second sentence


GROUND = {"1.1": "sutaṃ", "2.1": "viharati", "3.1": "etadavoca"}                             # a word of each sentence's analysis for an edit to rest on


def edit(n, sentence, fault="a fault", word=None, issue="grammar"):
    """An edit as the model gives it: the sentence, the word of the analysis it rests on, grammar or meaning, the fault, and the sentence with the mend made."""
    return {"n": n, "word": GROUND.get(n, "") if word is None else word, "issue": issue, "fault": fault, "sentence": sentence}


ALIGNING = "render that word"                                                               # how the alignment call's prompt is told from the others


def s3_model(copy=None, edits=None, judge=None, align=None):
    """A fake model for Stage 3: it answers the copy call (the free translation's own words for each sentence: by default the three sentences of FREE), the alignment call
    (by default every word has its English: nothing to report), an edit call (by its count; by default no edit) and a judge, each by what the prompt asks."""
    state = {"edits": 0}

    def answer(prompt, n):
        if "Answer two questions about each sentence" in prompt:
            return judge(prompt) if callable(judge) else (judge or "")
        if ALIGNING in prompt:
            return json.dumps({"units": align or []}, ensure_ascii=False)
        if "copy from the translation" in prompt:
            return copy(prompt) if callable(copy) else (copy if copy is not None else numbered(BASE))
        state["edits"] += 1
        got = edits(state["edits"]) if callable(edits) else (edits or [])
        return got if isinstance(got, (str, tuple)) else json.dumps({"edits": got}, ensure_ascii=False)       # a string as it is; (text, finish) for a cut reply

    return FakeModel(answer)


def prompts_of(model, mark):
    return [c[0][-1]["content"] for c in model.calls if mark in c[0][-1]["content"]]


def staged(dpd, tmp_path, model3, **settings):
    """Units that have been through Stage 2 (a fake model answered parse 1 and g<n>), and a Translator whose Stage 3 model is ``model3``."""
    s2 = FakeModel(lambda prompt, n: "")
    tr, units = make(dpd, s2, tmp_path, **settings)
    s2.answer = lambda prompt, n: answer_for(units)
    tr.stage2(units, whole_source="\n".join(TEXTS))
    tr.models = FakePool(model3)
    return tr, units


def test_numbered_lines_are_read_by_their_numbers_whatever_decorates_them():
    text = "Here is the translation:\n\n- **1.1** Thus heard by me.\n[2.1] At one time\nthe Bhagavā stayed.\n3.1: Then he said this.\n9.9 A line with no unit.\n"
    assert parse_lines(text, ["1.1", "2.1", "3.1"]) == {"1.1": "Thus heard by me.", "2.1": "At one time the Bhagavā stayed.", "3.1": "Then he said this."}
    assert parse_verdicts("1.1: B\n[2.1] a\n**3.1**: SAME\n7.7: B", ["1.1", "2.1", "3.1"]) == {"1.1": "B", "2.1": "A", "3.1": "SAME"}


def test_a_reply_line_that_carries_another_units_number_is_cut_where_that_unit_starts():
    """D1's draft put runs of units on one line with the numbers inside (3.1 ... 3.2 ...): each unit is a sentence of its own."""
    text = "2.1 At one time the Bhagavā was staying among the Kurus. 3.1 Then Ānanda spoke thus. 3.2 He said this.\n"
    assert parse_lines(text, ["2.1", "3.1", "3.2"]) == {"2.1": "At one time the Bhagavā was staying among the Kurus.", "3.1": "Then Ānanda spoke thus.",
                                                        "3.2": "He said this."}
    assert parse_lines("2.1 The count of 3.5 monks came.", ["2.1", "3.1"]) == {"2.1": "The count of 3.5 monks came."}      # a number that is no unit of the text stays in the sentence


def test_a_heading_and_a_verse_line_are_marked_in_the_analysis_and_the_judge_sees_stage_one_and_the_translation_so_far(dpd, tmp_path):
    tr, units = make(dpd, FakeModel(lambda p, n: ""), tmp_path, texts=["# Hṛdayasūtram", "Evaṃ me sutaṃ."])
    assert unit_block(tr, units[0]).startswith("[1.1] (heading) ")
    units[1].verse = True
    assert unit_block(tr, units[1]).startswith("[2.1] (verse line) ")
    assert unit_block(tr, make(dpd, FakeModel(lambda p, n: ""), tmp_path, texts=["Evaṃ me sutaṃ."])[1][0]).startswith("[1.1] Evaṃ")     # prose: no mark
    messages = judge_messages(tr, [(units[1], "Thus heard.", "Thus heard by me.")], FREE, {"2.1": "Thus heard."})
    prompt = messages[-1]["content"]
    assert "Free translation:\n" + FREE in prompt and "The translation so far:\n2.1 Thus heard." in prompt
    assert "A: Thus heard.\nB: Thus heard by me." in prompt and "ORIGINAL sentence" in prompt and "help, not the authority" in prompt


def test_a_gloss_copied_word_for_word_where_the_free_translation_has_other_words_is_a_problem(dpd, tmp_path):
    tr, units = make(dpd, FakeModel(lambda p, n: ""), tmp_path, texts=["Evaṃ me sutaṃ."])
    u = units[0]
    words = [t for t in u.tokens if not t.punct]
    words[0].gloss, words[1].gloss, words[2].gloss = "thus shaped", "form", "of emptiness characteristic"
    problems = stage3.copied_glosses(tr, u, "Whatever form there is, that rūpa is thus shaped; all things are of emptiness characteristic.", "Whatever form there is, that is form.")
    assert len(problems) == 2 and "'thus shaped' (for `" in problems[0] and "keep the free translation's words there" in problems[0]
    assert stage3.copied_glosses(tr, u, "that is thus shaped", "that is thus shaped too") == []             # the free translation has it too
    assert stage3.copied_glosses(tr, u, "that is thus shaped", None) == [] and stage3.copied_glosses(tr, u, "form", "other") == []     # no baseline, or a one-word gloss
    assert any("thus shaped" in p for p in stage3.problems_of(tr, u, "that is thus shaped", stage3.hints_for(tr, units), "that is form"))


def test_the_new_check_lines_come_from_line_two_and_the_lexicon(dpd, tmp_path):
    from kavi.interlinear import Parse, Token
    tr, units = make(dpd, FakeModel(lambda p, n: ""), tmp_path, texts=["Evaṃ me sutaṃ."])
    u = units[0]
    hints = _hints_for_checks(u)
    tok = lambda surface, **kw: Token(surface, surface, candidates=[Parse(**kw)], gloss="x")
    u.tokens = [tok("cittāvaraṇaḥ", kind="noun", lemma="cittāvaraṇa", gender="masc", case="nom", number="sg", members=["citta", "āvaraṇa"]),
                tok("bodhisattvasya", kind="noun", lemma="bodhisattva", gender="masc", case="gen", number="sg"),
                tok("skandhāḥ", kind="noun", lemma="skandha", gender="masc", case="nom", number="pl"),
                tok("tān", kind="pron", lemma="tad", gender="masc", case="acc", number="pl"),
                tok("paśyati", kind="verb", lemma="paśyati", number="sg", person="3rd", tense="pres")]
    tr.dpd = type("Lex", (), {"member_genders": staticmethod(lambda stem: {"nt"} if stem == "āvaraṇa" else {"masc"})})()
    checks = {c.kind: c for c in stage3.unit_checks(u, hints, tr)}
    assert set(checks) == {"describes", "genitive", "nominative"}
    assert "`cittāvaraṇaḥ` is a compound that describes a person or a thing" in checks["describes"].line and "never the members in the Pāli order" in checks["describes"].line
    assert checks["genitive"].line == "`bodhisattvasya` is in the genitive ('of …' or '…'s'): it is not the subject of the verb. It belongs to the noun next to it, `skandhāḥ`."
    assert "`skandhāḥ` is nominative and cannot be the object of the verb" in checks["nominative"].line and "`tān` after it is the object" in checks["nominative"].line
    u.tokens[1].gloss, u.tokens[4].gloss = "of the bodhisattva", "sees"                                # each of the two has a problem line, tested on the sentence
    u.tokens[2].gloss = "the collections"
    assert stage3.unit_checks(u, hints, tr)[1].line.endswith("It belongs to the noun next to it, `skandhāḥ`: 'the bodhisattva's collections'.")       # the English to write, from the two meanings
    found = stage3.problems_of(tr, u, "The bodhisattva saw the collections.", hints)
    assert any("`skandhāḥ` is nominative with no verb of its own" in x and "write 'there are …' for it, and keep `tān` as the object of the verb" in x for x in found)
    assert any("`bodhisattvasya` is genitive and the sentence writes it as the subject: write it as '…'s' or 'of …' with the noun it belongs to, `skandhāḥ` ('the bodhisattva's collections')" in x
               and "the one who sees is the nominative `cittāvaraṇaḥ`" in x for x in found)
    mended = stage3.problems_of(tr, u, "There are the collections, and by the bodhisattva's wisdom one whose mind is covered sees them.", hints)
    assert not any("is nominative with no verb" in x or "is genitive and the sentence" in x for x in mended)
    u.tokens[0].gloss = "mind-obscured"                                                                # the describing compound has one too: 'is' with the bare noun
    assert any("`cittāvaraṇaḥ` describes a person or a thing, and the sentence writes it as 'is' with the bare noun" in x for x in stage3.problems_of(tr, u, "He is mind-obscured.", hints))
    assert stage3.describes_as_noun("He, who has surpassed distortion, is the final extinguishment, from that.", "final extinguishment")
    assert not stage3.describes_as_noun("From that there is final extinguishment.", "final extinguishment") and not stage3.describes_as_noun("He has final extinguishment.", "the final extinguishment")
    assert not stage3.describes_as_noun("He is mind-obscured-like.", "mind-obscured") and not stage3.describes_as_noun("Anything.", "")
    assert stage3.genitive_as_subject("The bodhisattva, relying on wisdom, dwells.", "of the bodhisattva")
    assert not stage3.genitive_as_subject("Relying on the wisdom of the bodhisattvas, one dwells.", "of the bodhisattva")          # 'of' before it, and the plural
    assert not stage3.genitive_as_subject("Relying on the Bodhisattva's wisdom, one dwells.", "of the bodhisattva") and not stage3.genitive_as_subject("He dwells.", "of the bodhisattva")
    u.tokens[4].candidates[0].number = "pl"                                                           # a verb that agrees in number: the noun may be its subject
    assert "nominative" not in {c.kind for c in stage3.unit_checks(u, hints, tr)}
    tr.dpd = type("Lex", (), {"member_genders": staticmethod(lambda stem: {"masc"})})()                # the last member has the compound's own gender: no description
    assert "describes" not in {c.kind for c in stage3.unit_checks(u, hints, tr)}
    tr.dpd = type("Lex", (), {"member_genders": staticmethod(lambda stem: {"adj"})})()                 # a participle or an adjective alone does not describe
    assert "describes" not in {c.kind for c in stage3.unit_checks(u, hints, tr)}
    tr.dpd = type("Lex", (), {"member_genders": staticmethod(lambda stem: {"nt", "adj"})})()           # a noun of another gender (covering is also an adjective) does
    assert "describes" in {c.kind for c in stage3.unit_checks(u, hints, tr)}


def test_a_negative_written_in_the_word_is_a_negation(dpd, tmp_path):
    from kavi.pipeline import NEGATIVE_WORD_RE
    for text in ("Fearless from the non-existence of mind-obscuration", "he is unafraid", "without a covering", "free from fear", "the absence of doubt"):
        assert NEGATIVE_WORD_RE.search(text), text
    for text in ("he understood the union", "under the tree", "until now", "a unique unit"):
        assert not NEGATIVE_WORD_RE.search(text), text
    tr, units = make(dpd, FakeModel(lambda p, n: ""), tmp_path, texts=["Evaṃ me sutaṃ."])
    units[0].tokens[0].gloss = "not seen"
    assert any("negation" in w for w in stage3.warnings_for(tr, units[0], "Thus heard by me."))
    assert not any("negation" in w for w in stage3.warnings_for(tr, units[0], "Thus unseen by me."))


def test_a_name_or_an_honorific_in_backticks_is_put_back_as_the_bare_word(dpd, tmp_path):
    from kavi.pipeline import fold_source_words
    tr, units = make(dpd, FakeModel(lambda p, n: ""), tmp_path, texts=["Atha kho āyasmā ānando bhagavantaṃ etadavoca."])
    u = units[0]
    for tok in u.tokens:
        tok.gloss = tok.surface if tok.surface != "bhagavantaṃ" else "Blessed One"
    text = fold_source_words("Then the Venerable Ananda said this to the `bhagavantaṃ` (Blessed One).", u.tokens, u.allowed)
    assert "`" not in text and "(Blessed One)" not in text and text.startswith("Then the Venerable Ananda said this to the ") and "Bhagav" in text
    assert fold_source_words("To the `bhagavantaṃ` (Blessed One).", u.tokens, {"bhagavantaṃ"}) .count("`") == 2         # a describing word of address keeps its form


def _hints_for_checks(u, **kw):
    from kavi.stage1 import Hints
    h = Hints()
    h.glossed[id(u)], h.fused[id(u)] = kw.get("glossed", []), kw.get("fused", [])
    return h


def test_the_checks_of_a_unit_come_from_line_two_and_the_lexicon_and_are_tested_on_its_english(dpd, tmp_path):
    tr, units = make(dpd, FakeModel(lambda p, n: ""), tmp_path, texts=["# Title", "Evaṃ me sutaṃ."])
    heading, u = units
    stage3.mark_titles(units)
    hints = _hints_for_checks(u, glossed=[("yāvat", stage3.FORMULA_ENGLISH)], fused=[("rūpaśabdagandharasaspraṣṭavyadharmāḥ", ["rūpa+śabda+gandha+rasa+spraṣṭavya+dharma"])])
    kinds = [(c.kind, c.need) for c in stage3.unit_checks(u, hints)]
    assert kinds == [("formula", 0), ("list", 6)]
    problems = stage3.problems_of(tr, u, "There is no eye component, and no mind component.", hints)
    assert any("'and so forth up to' for `yāvat`" in p for p in problems) and any("list of 6 items and the sentence has no list of that many for it (its longest remaining list has 2)" in p for p in problems)
    ok = stage3.problems_of(tr, u, "No form, sound, smell, taste, touch, or phenomena, and so forth up to no mind.", hints)
    assert not any("so forth" in p or "list of 6" in p for p in ok)
    assert stage3.unit_checks(heading, hints) == [] and stage3.problems_of(tr, heading, "Anything.", hints) == []        # a title is not checked
    assert stage3.unit_block(tr, heading, hints) == "[1.1] (heading) # Title" or stage3.unit_block(tr, heading, hints).startswith("[1.1] (heading)")
    assert "\n" not in stage3.unit_block(tr, heading, hints)                                                          # and its words are not analysed
    assert "  Check: `yāvat` closes an abbreviated list" in stage3.unit_block(tr, u, hints) and "list of 6 items" in stage3.unit_block(tr, u, hints)
    assert stage3.longest_list("There is no eye, ear, nose, tongue, body, or mind; there is no form.") == 6
    two = _hints_for_checks(u, fused=[("a", ["a+b+c+d+e+f"]), ("b", ["g+h+i+j+k+l"])])                    # two lists of six: the sentence needs two lists of six
    five = "There are no eyes, ears, noses, tongues, bodies, or minds; there are no forms, sounds, smells, tastes, or touches."
    assert any("list of 6 items" in p and "has 5" in p for p in stage3.problems_of(tr, u, five, two))
    assert not any("list of 6" in p for p in stage3.problems_of(tr, u, five.replace("or touches", "touches, or phenomena"), two))


def test_a_line_that_only_repeats_the_heading_is_a_title_too_and_is_neither_analysed_nor_checked(dpd, tmp_path):
    tr, units = make(dpd, FakeModel(lambda p, n: ""), tmp_path, texts=["# Hṛdayasūtram [saṃkṣipta]", "Hṛdayasūtram", "[saṃkṣipta]", "Evaṃ me sutaṃ.", "Iti hṛdayasūtram samattam."])
    stage3.mark_titles(units)
    assert [u.title for u in units] == [True, True, True, False, False]            # the colophon contains the title but is not contained in it
    hints = stage3.hints_for(tr, units)
    assert stage3.unit_block(tr, units[1], hints) == "[2.1] (title) Hṛdayasūtram" and stage3.unit_block(tr, units[2], hints) == "[3.1] (title) [saṃkṣipta]"
    assert stage3.unit_block(tr, units[0], hints).startswith("[1.1] (heading) ") and "\n" not in stage3.unit_block(tr, units[0], hints)
    assert stage3.unit_block(tr, units[3], hints).startswith("[4.1] Evaṁ me sutaṁ") and "\n  " in stage3.unit_block(tr, units[3], hints)
    assert stage3.problems_of(tr, units[1], "Hṛdayasūtram viharati", hints) == []                      # a title is not checked


def test_a_title_keeps_the_free_translations_english_through_the_conventions(dpd, tmp_path):
    tr, units = make(dpd, FakeModel(lambda p, n: ""), tmp_path, texts=["# Paṭiccasamuppāda", "Paṭiccasamuppāda", "Evaṃ me sutaṃ."])
    stage3.mark_titles(units)
    assert [u.title for u in units] == [True, True, False]
    shown = tr._finish_line(units[1], "dependent origination of the Blessed One")
    assert shown == "Dependent origination of the Blessed One" and units[1].lint == []           # no checker mends (Blessed One stays), no wrapping, no full stop
    assert tr._finish_line(units[2], "thus heard by me") == "Thus heard by me."                  # a sentence is finished as before
    assert "`" not in tr._finish_line(units[2], "Here, ``Śāriputra` (Śāriputra), thus heard.")      # a doubled opening backtick is a slip: the name is bare


def test_two_different_words_the_analysis_gives_the_same_english_are_pointed_out(dpd, tmp_path):
    tr, units = make(dpd, FakeModel(lambda p, n: ""), tmp_path, texts=["Evaṃ me sutaṃ."])
    u = units[0]
    words = [t for t in u.tokens if not t.punct]
    words[0].gloss = words[1].gloss = "gone to the far shore"
    checks = stage3.unit_checks(u, _hints_for_checks(u))
    assert [c.kind for c in checks] == ["same"] and "the same English ('gone to the far shore')" in checks[0].line and "show how they differ" in checks[0].line
    words[1].gloss = "gone to the far shore"
    words[1].surface = words[0].surface                                          # the same word twice is no pair
    assert stage3.unit_checks(u, _hints_for_checks(u)) == []


def test_a_judges_shortened_number_is_read_as_the_one_asked_unit_it_begins_and_an_ambiguous_one_is_not():
    assert stage3.parse_verdicts("3: A\n8: B\n8.2: SAME", ["3.1", "8.1", "8.2"]) == {"3.1": "A", "8.2": "SAME"}




# ---------------------------------------------------------------------------------------------------------------------
# Stage 3, design D6: surgical edits grounded on Stage 2. The author: "edits are always surgical - it never rewrites the translation"; "a change must be
# grounded on a grammatical or word meaning issue specifically identified by Stage 2"; "surgical edits can be complete sentences"
# ---------------------------------------------------------------------------------------------------------------------

EDITING = "You do not rewrite the translation"                         # how the edit prompt is told from the others
JUDGING = "Answer two questions about each sentence"
STAYED = "At one time the Bhagavā stayed among the Kurus."              # the second sentence with one mend: "was staying" is "stayed"
SPOKE = "Then indeed the Venerable Ananda spoke thus to the Bhagavā."


def test_stage_three_starts_from_the_free_translations_own_words_and_a_sentence_with_no_edit_is_unchanged(dpd, tmp_path):
    model = s3_model()                                                     # the model finds no disagreement with the analysis: no edit
    tr, units = staged(dpd, tmp_path, model)
    result = stage3.run(tr, units, FREE, whole_source="\n".join(TEXTS))
    assert len(model.calls) == 2 and result.stats["copy_calls"] == 1 and result.stats["align_calls"] == 0 and result.stats["edit_calls"] == 1 and result.stats["judge_calls"] == 0
    (copy_messages, copy_kw), (edit_messages, edit_kw) = model.calls
    copy_prompt, edit_prompt = copy_messages[-1]["content"], edit_messages[-1]["content"]
    assert "1.1 Evaṁ me sutaṁ." in copy_prompt and "Free translation:\n" + FREE in copy_prompt and copy_kw["thinking"] is False      # a copy needs no thinking
    assert "Original text:\nEvaṃ me sutaṃ." in edit_prompt and "Atha kho āyasmā ānando" in edit_prompt and "Free translation:\n" + FREE in edit_prompt
    hints = stage3.hints_for(tr, units)
    assert all(unit_block(tr, u, hints, BASE) in edit_prompt for u in units) and "evaṁ (indeclinable) — g1" in edit_prompt           # every sentence: its analysis and its own words
    assert "  Translation: At one time the Bhagavā was staying among the Kurus." in edit_prompt
    assert "kho{indeed}" in edit_prompt and "In the source lines below, each particle" in edit_prompt                              # Stage 1's hints stand on the source lines
    assert EDITING in edit_prompt and "Every change must be grounded on the analysis" in edit_prompt
    assert "English that is sound but that you would have put differently is left alone" in edit_prompt
    assert "copying the words after `Translation:` exactly and changing only the words the fault requires" in edit_prompt
    required = stage3.EDIT_SCHEMA["properties"]["edits"]["items"]["required"]
    assert edit_kw["thinking"] is True and edit_kw["schema"] == stage3.EDIT_SCHEMA and required == ["n", "word", "issue", "fault", "sentence"]
    assert result.model_lines == BASE and result.lines["1.1"] == "Thus heard by me."                                               # no edit: the free translation's own words, unchanged
    assert result.stats["baselines"] == 3 and result.stats["unchanged"] == 3 and result.stats["sentences_edited"] == 0 and result.stats["edits_proposed"] == 0
    assert result.stats["converged"] and units[0].translation == result.lines["1.1"] and result.stats["words_replaced"] == 0 and result.stats["translation_words"] == 24
    assert set(tr.runlog.files) >= {"stage3.baselines.txt", "stage3.pass0.txt", "stage3.pass1.txt", "stage3.edits.json", "stage3.txt", "stage3.json", "stage3.passes.json"}
    assert tr.runlog.files["stage3.baselines.txt"].startswith("1.1 Thus heard by me.")


def test_an_edit_gives_the_mended_sentence_the_code_works_out_what_it_changed_and_the_judge_decides_whether_it_stays(dpd, tmp_path):
    for verdict, kept in (("2.1: B", True), ("2.1: A", False), ("2.1: SAME", False)):
        model = s3_model(edits=lambda k: [edit("2.1", STAYED, "viharati is a simple present")] if k == 1 else [], judge=verdict)
        tr, units = staged(dpd, tmp_path / verdict.replace(" ", "").replace(":", ""), model)
        result = stage3.run(tr, units, FREE)
        assert result.model_lines["2.1"] == (STAYED if kept else BASE["2.1"]), verdict
        assert result.model_lines["1.1"] == BASE["1.1"] and result.model_lines["3.1"] == BASE["3.1"]            # no other sentence is touched
        made = result.edits[0]
        assert made["status"] == "applied" and made["judged"] == ("kept" if kept else "reverted") and made["fault"] == "viharati is a simple present"
        assert (made["find"], made["replace"], made["words_replaced"]) == ("was staying", "stayed", 2)            # what the edit changed, worked out by the code
        assert made["ground"].startswith("`viharati` (viharati (") and made["ground"].endswith("— g5)")           # Stage 2's own entry for the word the edit rests on
        assert result.stats["edits_applied"] == 1 and result.stats["kept"] == (1 if kept else 0) and result.stats["sentences_edited"] == (1 if kept else 0)
        assert result.stats["words_replaced"] == (2 if kept else 0) and result.stats["sentences_replaced"] == 0
        judge_prompt = prompts_of(model, JUDGING)[0]
        assert "A: " + BASE["2.1"] in judge_prompt and "B: " + STAYED in judge_prompt and "A is the free translation's own sentence" in judge_prompt
        assert "viharati is a simple present" not in judge_prompt and "grounded" not in judge_prompt             # the judge is not told why B was made
        assert result.stats["judge_calls"] == 1 and result.stats["converged"] and "stayed" in tr.runlog.files["stage3.pass1.txt"]
        assert json.loads(tr.runlog.files["stage3.edits.json"])[0]["word"] == "viharati"
        asked = prompts_of(model, EDITING)
        if kept:
            assert len(asked) == 1 and result.stats["edit_passes"] == 1
        else:                                                                                                    # put back: told to the model once, and the sentence asked again
            assert len(asked) == 2 and result.stats["edit_passes"] == 2
            assert "Mend only these numbered sentences, each for the problem listed under it: 2.1." in asked[1]
            assert "Problem: an edit of yours gave '" + STAYED + "' and was put back (a judge found that it " in asked[1]
            assert "Start again from the sentence after `Translation:`: copy it and change only what the fault requires" in asked[1]


def test_an_edit_with_no_ground_in_stage_two_is_refused_and_a_complete_sentence_with_a_ground_is_taken(dpd, tmp_path):
    whole = "The Bhagavā once lived in the Kuru country."
    first = [edit("1.1", "Thus learnt by me.", word="nibbānaṃ"),                                         # no such word in this sentence's analysis: no ground
             edit("2.1", whole, "the sentence says something else")]                                     # a complete sentence: grounded on viharati, so it is taken
    model = s3_model(edits=lambda k: first if k == 1 else [], judge="2.1: B")
    tr, units = staged(dpd, tmp_path, model)
    result = stage3.run(tr, units, FREE)
    statuses = {e["n"]: e["status"] for e in result.edits}
    assert statuses["1.1"] == "refused: it names no word of this sentence's analysis ('nibbānaṃ'), so it has no ground in Stage 2" and statuses["2.1"] == "applied"
    assert result.model_lines == dict(BASE, **{"2.1": whole})                                             # the refused edit changed nothing; the grounded sentence was judged and kept
    assert result.edits[1]["find"] == BASE["2.1"] and result.edits[1]["words_replaced"] == 7             # the code's account of it: the whole sentence, seven of its ten words gone
    assert result.stats["ungrounded"] == 1 and result.stats["edits_refused"] == 1 and result.stats["edits_applied"] == 1 and result.stats["sentences_replaced"] == 1
    assert result.stats["grammar_edits"] == 1 and result.stats["meaning_edits"] == 0
    first_prompt, second = prompts_of(model, EDITING)[:2]                                                  # a refused edit is told to the model once, for that sentence alone
    whole_text = lambda prompt: prompt.split("Original text:\n", 1)[1].split("\n\nFree translation:", 1)[0]
    assert whole_text(second) == whole_text(first_prompt) and whole_text(second).startswith("Evaṁ me sutaṁ.")          # every pass is given the whole original text
    assert "Mend only these numbered sentences, each for the problem listed under it: 1.1." in second
    assert "Problem: an edit of yours was not applied (it names no word of this sentence's analysis ('nibbānaṃ'), so it has no ground in Stage 2): 'Thus learnt by me.'" in second
    assert result.stats["edit_passes"] == 2 and result.stats["converged"]


def test_an_edit_says_whether_it_rests_on_the_grammar_or_the_meaning_stage_two_gives_its_word(dpd, tmp_path):
    assert stage3.EDIT_SCHEMA["properties"]["edits"]["items"]["properties"]["issue"]["enum"] == ["grammar", "meaning"]       # a host with structured output allows no other
    assert [stage3.issue_of(x) for x in ("grammar", "Grammatical", " meaning ", "the meaning of the word", "style", "")] == ["grammar", "grammar", "meaning", "meaning", "", ""]
    first = [edit("2.1", STAYED, issue="style"), edit("3.1", SPOKE, issue="Meaning")]
    model = s3_model(edits=lambda k: first if k == 1 else [], judge="3.1: B")
    tr, units = staged(dpd, tmp_path, model)
    result = stage3.run(tr, units, FREE)
    statuses = {e["n"]: e["status"] for e in result.edits}
    assert statuses["2.1"] == "refused: it does not say whether it rests on the grammar or on the meaning that the analysis gives `viharati` (`issue` is 'style')"
    assert statuses["3.1"] == "applied" and result.edits[1]["issue"] == "meaning" and result.model_lines["2.1"] == BASE["2.1"] and result.model_lines["3.1"] == SPOKE
    assert result.stats["meaning_edits"] == 1 and result.stats["grammar_edits"] == 0 and result.stats["ungrounded"] == 1


def test_an_edit_names_the_word_of_the_analysis_it_rests_on_by_its_form_or_its_dictionary_form(dpd, tmp_path):
    tr, units = staged(dpd, tmp_path, s3_model())
    two = units[1]                                                                                       # Ekaṃ samayaṃ bhagavā kurūsu viharati.
    assert len(stage3.grounds(two, "viharati")) == 1 and stage3.grounds(two, "viharati")[0].startswith("`viharati` (viharati (")
    assert len(stage3.grounds(two, "kurūsu, viharati")) == 2 and stage3.grounds(two, "Kurūsu") == stage3.grounds(two, "kurūsu")       # several words; the text's capital
    assert stage3.grounds(two, "bhagavant") == stage3.grounds(two, "bhagavā") != []                                                   # by the dictionary form
    assert stage3.grounds(two, "etadavoca") == [] and stage3.grounds(two, "") == [] and stage3.grounds(two, "the verb") == []         # another sentence's word, none, a description


def test_the_code_works_out_what_an_edit_changed_and_keeps_an_earlier_edit_of_the_same_pass():
    base = BASE["2.1"]                                                                                   # At one time the Bhagavā was staying among the Kurus.
    assert stage3.changed_span(base, STAYED) == ("was staying", "stayed") and stage3.changed_span(base, base) == ("", "")
    assert stage3.changed_span(base, "At one time the Bhagavā was then staying among the Kurus.") == ("was", "was then")      # words only added take the word they follow
    assert stage3.changed_span(base, "Now At one time the Bhagavā was staying among the Kurus.") == ("At", "Now At")          # or, at the start, the word they precede
    assert stage3.changed_span(base, "At one time the Bhagavā was staying.") == ("staying among the Kurus.", "staying.")
    assert stage3.changed_span(base, "The Bhagavā once lived in the Kuru country.")[0] == base                                  # a complete sentence
    assert stage3.words_replaced(base, base) == 0 and stage3.words_replaced(base, STAYED) == 2                                  # "was staying" is gone
    assert stage3.words_replaced(base, "At one time, it is said, the Bhagavā was staying among the Kurus.") == 0                # words added replace none
    assert stage3.distance(base, base) == 0 and stage3.distance(base, STAYED) == 3
    assert stage3.merged(base, base, STAYED) == (STAYED, "applied") and stage3.merged(base, base, base) == (None, "it changes nothing")
    assert stage3.merged(base, base, "") == (None, "it gives no sentence") and stage3.merged("", "", "A new sentence.") == ("A new sentence.", "written")
    once, both = "Once the Bhagavā was staying among the Kurus.", "Once the Bhagavā stayed among the Kurus."                    # an earlier edit of the pass made the first
    assert stage3.merged(base, once, both) == (both, "applied")                                                                 # the later edit carries the earlier one
    assert stage3.merged(base, once, STAYED) == (both, "applied")                                                               # written from the sentence as shown: both mends stand
    assert stage3.merged(base, STAYED, "At one time the Bhagavā was dwelling among the Kurus.") == (None, "it changes words that another edit of this pass had already changed")
    assert stage3.apply_edit(base, "was staying", "stayed") == (STAYED, "applied") and stage3.apply_edit(base, "stay", "live")[0] is None      # whole words only
    assert stage3.apply_edit("form is emptiness, emptiness is form", "form", "matter") == (None, "the words to find stand in the sentence more than once")
    assert stage3.apply_edit(base, "among the Kurus", "") == ("At one time the Bhagavā was staying.", "applied") and stage3.apply_edit(base, "", "x")[0] is None


def test_two_edits_of_one_sentence_in_one_pass_both_stand(dpd, tmp_path):
    once, both = "Once the Bhagavā was staying among the Kurus.", "Once the Bhagavā stayed among the Kurus."
    for second in (both, STAYED):                                                                       # the second edit carries the first, or was written from the sentence as shown
        model = s3_model(edits=lambda k: [edit("2.1", once, word="samayaṃ"), edit("2.1", second)] if k == 1 else [], judge="2.1: B")
        tr, units = staged(dpd, tmp_path / str(len(second)), model)
        result = stage3.run(tr, units, FREE)
        assert result.model_lines["2.1"] == both and [e["status"] for e in result.edits] == ["applied", "applied"]
        assert (result.edits[0]["find"], result.edits[0]["replace"]) == ("At one time", "Once") and (result.edits[1]["find"], result.edits[1]["replace"]) == ("was staying", "stayed")


def test_the_words_of_a_copy_are_taken_from_the_free_translation_itself_and_a_reworded_copy_is_none():
    assert stage3.own_words("thus heard by me", FREE) == "Thus heard by me."                                # the translation's own capital and stop
    assert stage3.own_words("At one time  the Bhagavā was staying among the Kurus.", FREE) == BASE["2.1"]   # its own spacing
    assert stage3.own_words(STAYED, FREE) is None                                                           # reworded: no baseline
    assert stage3.own_words("none", FREE) is None and stage3.own_words("", FREE) is None
    assert stage3.own_words("(title) Thus heard by me", FREE) == "Thus heard by me."                        # a mark the model echoed is not part of the words
    assert stage3.own_words("gate (gone), hail", "Namely: `gate` (gone), hail!") == "`gate` (gone), hail!"  # its own backticks
    twice = "Those that come to be contingent on the attractive are not found intrinsically; so it is.\n\nThe attractive are not found intrinsically; contingent on which are they?"
    assert stage3.own_words("The attractive are not found intrinsically;", twice) == "the attractive are not found intrinsically;"        # the first place the words stand
    assert stage3.own_words("The attractive are not found intrinsically;", twice, twice.index("so it is.") + 9) == "The attractive are not found intrinsically;"   # its own place, after the sentence before
    assert stage3.own_words("Those that come to be contingent on the attractive are not found intrinsically;", twice, len(twice) - 5) is not None   # not after the place: anywhere


def test_a_copy_that_ends_with_the_first_words_of_the_next_sentence_is_divided_at_the_sentences_start():
    free = "The bodhisattva was observing. He saw the five collections and saw them as empty. Then he spoke."
    base = {"3.1": "The bodhisattva was observing. He saw", "3.2": "the five collections and saw them as empty.", "3.3": "Then he spoke."}
    assert stage3.settle_divisions(base, ["3.1", "3.2", "3.3"], free) == ["3.1"]
    assert base == {"3.1": "The bodhisattva was observing.", "3.2": "He saw the five collections and saw them as empty.", "3.3": "Then he spoke."}
    half = {"1.1": "He went to the town,", "1.2": "and there he stayed."}                              # one sentence that renders two numbered sentences: its division stands
    assert stage3.settle_divisions(half, ["1.1", "1.2"], "He went to the town, and there he stayed.") == [] and half["1.1"] == "He went to the town,"
    apart = {"1.1": "One. Two words", "1.2": "elsewhere in the text."}                                  # the next sentence's words do not follow: nothing moves
    assert stage3.settle_divisions(apart, ["1.1", "1.2"], "One. Two words here. And elsewhere in the text.") == []


def test_a_sentence_the_free_translation_left_out_is_written_and_one_never_written_keeps_its_glosses(dpd, tmp_path):
    free = BASE["1.1"] + "\n\n" + BASE["3.1"]                                                            # the free translation has no sentence for 2.1
    only_first = numbered({"1.1": BASE["1.1"], "2.1": "none", "3.1": "Then the Teacher was spoken to."})    # nothing for 2.1, as the copy call says; a reworded copy for 3.1
    for written in (True, False):
        model = s3_model(copy=only_first, edits=lambda k: [edit("2.1", BASE["2.1"], "left out", word="")] if k == 1 and written else [])
        tr, units = staged(dpd, tmp_path / str(written), model)
        result = stage3.run(tr, units, free)
        assert result.stats["copy_calls"] == 2 and result.stats["reasks"] == 1                               # asked once more for the two
        assert "Copy only these numbered sentences: 2.1, 3.1." in prompts_of(model, "copy from the translation")[1]
        # the words that were left at 3.1's place are its own (the copy call tried to copy it); 2.1, which it said the translation lacks, has none
        assert result.stats["baselines"] == 2 and result.stats["missing"] == 1 and result.passes[0]["placed"] == {"3.1": BASE["3.1"]}
        first = prompts_of(model, EDITING)[0]
        assert "  Translation: (none)\n  Problem: the free translation has no sentence for this one: write it from its analysis" in first
        assert result.model_lines["3.1"] == BASE["3.1"] and result.stats["judge_calls"] == 0
        if written:
            assert result.model_lines["2.1"] == BASE["2.1"] and result.edits[0]["status"] == "written" and result.stats["written"] == 1 and result.stats["fallback"] == 0
        else:                                                                                               # never written: its glosses stand, said so
            assert result.stats["fallback"] == 1 and "glosses stand" in units[1].rejected[0] and "g1" in result.model_lines["2.1"]


def test_a_problem_a_check_finds_is_shown_under_its_sentence_and_only_such_sentences_go_to_a_further_pass(dpd, tmp_path):
    passes = {1: [edit("3.1", SPOKE)], 2: [edit("2.1", BASE["2.1"], "the verb is left untranslated", issue="meaning")]}
    model = s3_model(copy=numbered(dict(BASE, **{"2.1": PROBLEM_2})), edits=lambda k: passes.get(k, []), judge="3.1: B\n2.1: SAME")
    tr, units = staged(dpd, tmp_path, model)
    result = stage3.run(tr, units, FREE_2)
    first, second = prompts_of(model, EDITING)[:2]
    assert "  Translation: " + PROBLEM_2 + "\n  Problem: source word left in the English: viharati" in first and "Mend only these" not in first
    assert "Mend only these numbered sentences, each for the problem listed under it: 2.1." in second
    assert result.model_lines["2.1"] == BASE["2.1"] and result.model_lines["3.1"] == SPOKE
    refine = [p for p in result.passes if p["kind"] == "edit"][1]
    assert refine["asked"] == ["2.1"] and refine["decisions"]["2.1"] == "B: the judge sound=yes, says=same, problems 1 against 0"       # the same in other words, and a problem fewer
    assert result.stats["problems_at_start"] == 1 and result.stats["problems_at_end"] == 0 and result.stats["edit_passes"] == 2 and result.stats["converged"]


def test_an_edit_that_makes_a_problem_is_put_back_unjudged_and_told_and_a_version_a_sentence_has_had_is_not_judged_again(dpd, tmp_path):
    model = s3_model(edits=lambda k: [edit("2.1", PROBLEM_2)] if k == 1 else [], judge="2.1: B")
    tr, units = staged(dpd, tmp_path / "a", model)
    result = stage3.run(tr, units, FREE)
    assert result.model_lines == BASE and result.stats["judge_calls"] == 0                                 # more problems than before: not even judged
    assert [p for p in result.passes if p["kind"] == "edit"][0]["decisions"]["2.1"].startswith("A: the check finds more problems in the edited sentence (0 against 1)")
    again = prompts_of(model, EDITING)[1]                                                                  # the model is told what the check found, once
    assert "Problem: an edit of yours gave '" + PROBLEM_2 + "' and was put back (a check found in it: source word left in the English: viharati)" in again
    back = {1: [edit("2.1", "Once the Bhagavā viharati among the Kurus.")], 2: [edit("2.1", PROBLEM_2)]}
    model2 = s3_model(copy=numbered(dict(BASE, **{"2.1": PROBLEM_2})), edits=lambda k: back.get(k, []), judge="2.1: B")
    tr2, units2 = staged(dpd, tmp_path / "b", model2)
    result2 = stage3.run(tr2, units2, FREE_2)
    assert result2.stats["judge_calls"] == 1 and result2.stats["oscillation"] == 1 and result2.stats["converged"]
    assert result2.model_lines["2.1"] == "Once the Bhagavā viharati among the Kurus."                     # the judged version stands; the return to the first was not judged


def test_an_edit_that_drops_the_english_of_a_word_of_the_original_is_a_problem_and_is_put_back(dpd, tmp_path):
    model = s3_model(edits=lambda k: [edit("2.1", "At one time the Bhagavā was staying.")] if k == 1 else [], judge="2.1: B")
    tr, units = staged(dpd, tmp_path, model)
    two = units[1]                                                                                       # Ekaṃ samayaṃ bhagavā kurūsu viharati.
    for token, gloss in zip([t for t in two.tokens if not t.punct], ["one", "time", "Bhagavā", "among the Kurus", "dwells"]):
        token.gloss = gloss
    base = BASE["2.1"]
    lost = stage3.lost_renderings(two, "At one time the Bhagavā was staying.", base)
    assert len(lost) == 2 and "'among' 0 time(s)" in lost[0] and "(`kurūsu`)" in lost[0] and "'kurus' 0 time(s)" in lost[1]        # the sentence's own word, counted by its family
    assert stage3.lost_renderings(two, STAYED, base) == []                                                # "staying" is no meaning the analysis has: a reworded verb loses nothing
    assert stage3.lost_renderings(two, "At one time the Bhagavā was staying among the Kuru people.", base) == []
    assert stage3.lost_renderings(two, base, base) == [] and stage3.lost_renderings(two, "Anything.", None) == []
    assert stage3.lost_renderings(two, "At one time the Bhagavā's stay was among the Kurus.", base) == []                       # a possessive is the word itself
    assert stage3.stem("touches") == "touch" and stage3.stem("tastes") == "taste" and stage3.stem("bodies") == "body" and stage3.stem("consciousness") == "consciousness"
    assert stage3.family("practising") == stage3.family("practice") and stage3.family("characterised") == stage3.family("characteristic") and stage3.family("kurus") == "kuru"
    assert stage3.lost_renderings(two, "At one time the Bhagavā was staying amongst the Kuru people.", base) == []                # one word in another of its forms is not lost
    result = stage3.run(tr, units, FREE)
    assert result.model_lines["2.1"] == base and result.stats["judge_calls"] == 0 and result.stats["reverted"] == 1               # two problems more than before: put back unjudged
    assert "and was put back (a check found in it: the sentence has 'among' 0 time(s)" in prompts_of(model, EDITING)[1]


def test_an_edit_that_changes_nothing_is_not_told_and_one_that_pastes_the_analysiss_wording_is_asked_once_more(dpd, tmp_path):
    model = s3_model(edits=lambda k: [edit("2.1", BASE["2.1"])] if k == 1 else [])                         # the sentence as it stands: the model's way of saying it stands
    tr, units = staged(dpd, tmp_path / "a", model)
    result = stage3.run(tr, units, FREE)
    assert result.edits[0]["status"] == "refused: it changes nothing" and result.stats["edit_passes"] == 1 and len(prompts_of(model, EDITING)) == 1 and result.stats["converged"]
    pasted = "At one time the Bhagavā was staying in the Kuru country."
    model2 = s3_model(edits=lambda k: [edit("2.1", pasted, word="kurūsu", issue="meaning")] if k == 1 else [], judge="2.1: B")
    tr2, units2 = staged(dpd, tmp_path / "b", model2)
    for token, gloss in zip([t for t in units2[1].tokens if not t.punct], ["one", "time", "Bhagavā", "in the Kuru country", "dwells"]):
        token.gloss = gloss
    result2 = stage3.run(tr2, units2, FREE)
    first = [p for p in result2.passes if p["kind"] == "edit"][0]
    assert result2.model_lines["2.1"] == BASE["2.1"] and first["decisions"]["2.1"].startswith("A: the check finds more problems in the edited sentence (0 against 1)")
    assert "word for word" in first["edited_problems"]["2.1"][0] and result2.stats["judge_calls"] == 0                 # the pass keeps what the check found in the edited sentence
    again = prompts_of(model2, EDITING)[1]                                                                             # put back, and asked once more, told what to keep
    assert ("Problem: an edit of yours gave '" + pasted + "' and was put back (for `kurūsu` it writes the analysis's wording 'in the kuru country' where the sentence has words "
            "of its own). If the fault you named is real, give the mend again and keep the sentence's own words for that word") in again
    assert result2.stats["edit_passes"] == 2 and result2.stats["converged"]


def test_the_judge_gives_two_answers_and_the_code_applies_the_rule(dpd, tmp_path):
    assert stage3.parse_judgements("2.1: sound=no, says=more\n**3.1**: sound=yes, says=same\n[1.1] B\n9.9: sound=yes, says=more", ["1.1", "2.1", "3.1"]) == {
        "2.1": ("no", "more"), "3.1": ("yes", "same"), "1.1": ("yes", "more")}                                # a line with one letter is that verdict; a number not asked is left out
    assert stage3.parse_judgements("3: Sound=Yes, Says=More\n8: sound=yes, says=more\n8.2 - says: less\n3.1: A", ["3.1", "8.1", "8.2"]) == {"3.1": ("yes", "less"), "8.2": ("yes", "less")}
    for k, (answers, kept) in enumerate((("sound=yes, says=more", True), ("sound=no, says=more", False), ("sound=yes, says=less", False), ("sound=yes, says=same", False),
                                         ("sound=no, says=same", False))):
        model = s3_model(edits=lambda n: [edit("2.1", STAYED)] if n == 1 else [], judge="2.1: " + answers)
        tr, units = staged(dpd, tmp_path / str(k), model)
        result = stage3.run(tr, units, FREE)
        first = [p for p in result.passes if p["kind"] == "edit"][0]
        assert result.model_lines["2.1"] == (STAYED if kept else BASE["2.1"]), answers                       # the edited sentence stays when it is sound and says more of the original
        assert first["decisions"]["2.1"] == ("B: " if kept else "A: ") + f"the judge {answers}, problems 0 against 0" and first["verdicts"] == {"2.1": answers}
        prompt = prompts_of(model, JUDGING)[0]
        assert "`number: sound=yes, says=more`" in prompt and "do not answer `no` because A reads more smoothly" in prompt and "`same` when B says what A says in other words" in prompt
        again = (prompts_of(model, EDITING) + [""])[1]
        if answers == "sound=no, says=more":                                                                 # it mends the fault and is not sound English: asked once more, told so
            assert "and was put back (it mends the fault but is not sound English: a reader stumbles on it). Give the mend again so that the whole sentence reads as natural English" in again
        if answers == "sound=yes, says=same":                                                                # a rewording with no fault behind it
            assert "and was put back (a judge found that it says what the sentence before says in other words: a sentence that says what its analysis says gets no edit)" in again
        if answers == "sound=yes, says=less":
            assert "and was put back (a judge found that it has lost something of the original that the sentence before has" in again


def test_a_models_sentence_is_read_in_one_unicode_form_and_a_name_with_its_case_word_is_no_pasted_meaning(dpd, tmp_path):
    composed, apart = "Then S\u0101riputta spoke.", "Then Sa\u0304riputta spoke."                          # ā as one character, and as a with a combining macron
    reply = json.dumps({"edits": [{"n": "3.1", "word": "w", "issue": "grammar", "fault": "f", "sentence": apart}]}, ensure_ascii=False)
    assert stage3.parse_edits(reply, ["3.1"])[0]["sentence"] == composed
    assert stage3.own_words("thus heard by me", FREE) == "Thus heard by me."
    tr, units = staged(dpd, tmp_path, s3_model())
    two = units[1]                                                                                       # Ekaṃ samayaṃ bhagavā kurūsu viharati.
    for token, gloss in zip([t for t in two.tokens if not t.punct], ["one", "time", "of the Bhagavā", "among the Kurus", "dwells in peace"]):
        token.gloss = gloss
    base = BASE["2.1"]
    assert stage3.copied_glosses(tr, two, "At one time the dwelling of the Bhagavā was among the Kurus.", base) == []          # the word itself with its case word: no meaning pasted
    pasted = stage3.copied_glosses(tr, two, "At one time the Bhagavā dwells in peace among the Kurus.", base)
    assert len(pasted) == 1 and "'dwells in peace' (for `viharati`)" in pasted[0]


def test_an_item_said_more_often_than_the_original_has_words_for_it_is_a_problem(dpd, tmp_path):
    tr, units = staged(dpd, tmp_path, s3_model())
    two = units[1]
    for token, gloss in zip([t for t in two.tokens if not t.punct], ["one", "time", "Bhagavā", "among the Kurus", "dwells"]):
        token.gloss = gloss
    base = BASE["2.1"]
    twice = stage3.added_renderings(two, "At one time the Bhagavā was staying among the Kurus, among the Kurus.", base)
    assert len(twice) == 2 and "'among' 2 time(s), where the analysis has 1 word(s) with that meaning" in twice[0] and "something is said twice" in twice[0]
    assert stage3.added_renderings(two, "At one time, and so forth, the Bhagavā was staying among the Kurus.", base) == []      # words the analysis has no meaning for flag nothing
    assert stage3.added_renderings(two, base, base) == [] and stage3.added_renderings(two, STAYED, base) == []
    assert any("something is said twice" in p for p in stage3.problems_of(tr, two, "At one time the Bhagavā was staying among the Kurus, among the Kurus.", stage3.hints_for(tr, units), base))


def test_the_words_with_no_english_are_found_by_a_call_of_their_own_and_are_problems_until_an_edit_names_them(dpd, tmp_path):
    assert stage3.EDIT_SCHEMA["required"] == ["edits"] and "Go through each sentence word by word" not in stage3.EDIT
    two_words = [{"word": "Ekaṃ", "english": "one"}, {"word": "samayaṃ", "english": "At one time"}, {"word": "bhagavā", "english": "the Bhagavā"},
                 {"word": "kurūsu", "english": "none"}, {"word": "viharati", "english": "was staying"}]
    three_words = [{"word": "Atha", "english": "Then"}, {"word": "kho", "english": "none"}, {"word": "āyasmā", "english": "the Honourable"},        # a particle: left out; words not in the sentence
                   {"word": "ānando", "english": "Ananda"}, {"word": "bhagavantaṃ", "english": "to the Bhagavā"}, {"word": "etadavoca", "english": ""}]   # an empty answer says nothing
    align = [{"n": "2.1", "words": two_words}, {"n": "3.1", "words": three_words}, {"n": "9.9", "words": []}]
    there = "At one time the Bhagavā was staying there among the Kurus."
    model = s3_model(align=align, edits=lambda k: [edit("2.1", there, "no word for the place", word="kurūsu", issue="meaning")] if k == 1 else [], judge="2.1: sound=yes, says=more")
    tr, units = staged(dpd, tmp_path, model, stage3_align=True)                                          # asked for: off by default
    assert stage3.parse_alignment(json.dumps({"units": align}, ensure_ascii=False), ["2.1", "3.1"])["2.1"][3] == ("kurūsu", "none")
    assert stage3.unrendered(tr, units[1], [("Ekaṃ", "one"), ("samayaṃ", "At one tyme"), ("bhagavā", "the Bhagava"), ("kurūsu", "among the Kuru"), ("viharati", "stayed")], BASE["2.1"]) == ["samayaṁ", "viharati"]       # another spelling of a word of the sentence is the word ("Bhagava", "Kuru"); "tyme" and "stayed" are not there
    assert stage3.unrendered(tr, units[1], [(w["word"], w["english"]) for w in two_words], BASE["2.1"]) == ["kurūsu"]
    assert stage3.unrendered(tr, units[2], [(w["word"], w["english"]) for w in three_words], BASE["3.1"]) == ["āyasmā"]              # given words that do not stand in the sentence
    assert stage3.unrendered(tr, units[1], [("kurūsu", "none")], BASE["2.1"]) == ["kurūsu"]                                          # entries missing: each word by its name
    assert stage3.named_words(units[1], "kurūsu, viharati") == {"kurūsu", "viharati"} and stage3.named_words(units[1], "nibbānaṃ") == set()
    result = stage3.run(tr, units, FREE)
    first, second = prompts_of(model, EDITING)[:2]
    assert "  Translation: " + BASE["2.1"] + "\n  Problem: the sentence has no English for `kurūsu`: add it at its place" in first
    assert "  Problem: the sentence has no English for `āyasmā`: add it at its place" in first
    assert result.model_lines["2.1"] == there and result.stats["no_english"] == 2 and result.stats["align_calls"] == 1              # the edit names the word: its problem is taken as mended
    (align_messages, align_kw) = next(c for c in model.calls if ALIGNING in c[0][-1]["content"])
    assert "  Translation: Thus heard by me." in align_messages[-1]["content"] and "  Check: " not in align_messages[-1]["content"]
    assert align_kw["thinking"] is False and align_kw["schema"] == stage3.ALIGN_SCHEMA                    # found word by word, without thinking
    assert "Mend only these numbered sentences, each for the problem listed under it: 3.1." in second and "`kurūsu`" not in second.split("Mend only these")[1]
    assert result.passes[0]["no_english"] == {"2.1": ["kurūsu"], "3.1": ["āyasmā"]} and result.stats["problems_at_start"] == 2 and result.stats["problems_at_end"] == 1


def test_a_check_line_the_sentence_already_satisfies_is_not_shown(dpd, tmp_path):
    from kavi.stage3 import Check, check_met
    formula, six = Check("formula", "yāvat", "the formula"), Check("list", "w", "six items", need=6)
    assert check_met(formula, "No eye component, and so forth up to no mind component.") and not check_met(formula, "No eye component, and no mind component.")
    assert check_met(six, "No eye, ear, nose, tongue, body, or mind.") and not check_met(six, "No form, sound, smell, taste, or touch.") and not check_met(six, "")
    assert not check_met(six, "No eye, ear, nose, tongue, body, or mind; no form or sound.", rank=1)                 # the second list of the sentence is the shorter one
    there = Check("nominative", "skandhāḥ", "a sentence by itself", other="tān")
    assert check_met(there, "There are five collections, and he saw them.") and not check_met(there, "He saw the five collections.")
    whose = Check("genitive", "bodhisattvasya", "not the subject", english="of the bodhisattva")
    assert check_met(whose, "Relying on the bodhisattva's wisdom, one dwells.") and not check_met(whose, "The bodhisattva dwells.") and not check_met(whose, "He dwells.")
    marked = Check("describes", "śūnyatālakṣaṇā", "a description", english="of emptiness characteristic")
    assert check_met(marked, "All things are characterised by emptiness.") and not check_met(marked, "All things are empty.")       # another form of the word is the word
    final = Check("describes", "niṣṭhanirvāṇaḥ", "a description", english="final extinguishment")
    assert check_met(final, "He has final extinguishment.") and not check_met(final, "He is the final extinguishment.")           # not as 'is' with the bare noun
    assert not check_met(final, "Distortion is transcended, there is final extinguishment.")                                      # nor in a 'there is …' clause
    assert not check_met(Check("same", "a", "two words, one English"), "Anything at all.")                                        # what the code cannot test is always shown
    tr, units = make(dpd, FakeModel(lambda p, n: ""), tmp_path, texts=["Evaṃ me sutaṃ."])
    u = units[0]
    hints = _hints_for_checks(u, glossed=[("yāvat", stage3.FORMULA_ENGLISH)], fused=[("x", ["a+b+c+d+e+f"])])
    shown = lambda **kw: stage3.unit_block(tr, u, hints, **kw)
    assert shown().count("  Check: ") == 2                                                                                         # with no sentence to test, every line is shown
    met = "No eye, ear, nose, tongue, body, or mind, and so forth up to no mind component."
    assert "  Check: " not in shown(current={u.number: met}) and "  Check: " not in shown(sentence=met)
    half = shown(current={u.number: "No eye, ear, nose, tongue, body, or mind."})
    assert half.count("  Check: ") == 1 and "closes an abbreviated list" in half                                                    # the list is there, the formula is not
    judged = stage3.judge_messages(tr, [(u, met, "Another sentence.")], "", None, hints)[-1]["content"]
    assert "  Check: " not in judged                                                                                               # the judge is shown no line that A satisfies


def test_a_mend_that_only_adds_may_take_almost_nothing_out_and_a_sentence_is_told_again_for_a_new_reason(dpd, tmp_path):
    from kavi.stage1 import Hints
    base2 = "At one time the Bhagavā was staying among the Kurus."
    rewrite = "Once, and so forth up to that time, the Teacher lived with the Kuru folk."                  # the formula, and the rest of the sentence written anew
    added = "At one time, and so forth up to the Bhagavā was staying among the Kurus."                    # the formula at a place, nothing else changed
    doubled = "At one time, and so forth up to the Bhagavā was staying staying among the Kurus."
    replies = {1: [edit("2.1", rewrite, word="samayaṃ")], 2: [edit("2.1", doubled, word="samayaṃ")], 3: [edit("2.1", added, word="samayaṃ")]}
    model = s3_model(edits=lambda k: replies.get(k, []), judge=lambda prompt: "2.1: sound=no, says=more" if "staying staying" in prompt else "2.1: sound=yes, says=more")
    tr, units = staged(dpd, tmp_path, model)
    hints = Hints()
    hints.glossed[id(units[1])] = [("samayaṃ", stage3.FORMULA_ENGLISH)]                                   # a formula the sentence does not say: a problem whose mend only adds
    real = stage3.hints_for
    stage3.hints_for = lambda tr_, active: hints
    try:
        result = stage3.run(tr, units, FREE)
    finally:
        stage3.hints_for = real
    first, second, third = [p for p in result.passes if p["kind"] == "edit"][:3]
    assert first["decisions"]["2.1"] == "A: the fault is a word left out, and the edit takes 7 words out of the sentence" and result.stats["judge_calls"] == 2       # put back unjudged
    asked = prompts_of(model, EDITING)
    assert ("was put back (the fault is a word left out: put its English at its place and change nothing else; this edit takes 7 words out of the sentence). If the analysis does "
            "show the fault, mend it again; if it does not, give no edit. Start again from the sentence after `Translation:`: copy it and change only what the fault requires") in asked[1]
    assert second["decisions"]["2.1"] == "A: the judge sound=no, says=more, problems 1 against 0"
    assert "was put back (it mends the fault but is not sound English: a reader stumbles on it)" in asked[2]                    # a new reason: told a second time
    assert third["decisions"]["2.1"] == "B: the judge sound=yes, says=more, problems 1 against 0" and result.model_lines["2.1"] == added
    assert result.stats["edit_passes"] == 3 and result.stats["problems_at_end"] == 0 and base2 == BASE["2.1"]


def test_the_check_for_the_word_that_closes_an_abbreviated_list_says_where_it_stands(dpd, tmp_path):
    tr, units = make(dpd, FakeModel(lambda p, n: ""), tmp_path, texts=["Atha kho āyasmā ānando bhagavantaṃ etadavoca.", "Yāva na jarāmaraṇaṃ hoti."])
    said, until = units
    assert stage3.formula_place(said, "kho") == "between `Atha` and `āyasmā`" and stage3.formula_place(said, "yāvat") == ""
    assert stage3.formula_place(said, "etadavoca") == "after `bhagavantaṁ`"
    assert stage3.formula_place(until, "yāva") == "before `na jarāmaraṇaṁ`"                    # with the negation that follows it
    hints = _hints_for_checks(said, glossed=[("kho", stage3.FORMULA_ENGLISH)])
    line = stage3.unit_checks(said, hints)[0].line
    assert line.startswith("`kho` closes an abbreviated list. It stands between `Atha` and `āyasmā`: write 'and so forth up to' at that place and nowhere else, keep every item")
    assert any("for `kho`, which stands between `Atha` and `āyasmā`: add it at that place" in p for p in stage3.problems_of(tr, said, "Then he spoke.", hints))


def test_a_reply_with_no_json_is_asked_again_and_a_reply_cut_at_its_limit_is_asked_for_the_sentences_it_did_not_reach(dpd, tmp_path):
    good = json.dumps({"edits": [edit("2.1", STAYED)]})
    replies = iter(["<p>Thus heard by me.</p> <p>At one time …</p>", good])                                # not thinking, the model wrote the page back; asked again, it answers
    model = s3_model(edits=lambda k: next(replies), judge="2.1: sound=yes, says=more")
    tr, units = staged(dpd, tmp_path / "a", model)
    seed = tr.s.seed
    result = stage3.run(tr, units, FREE)
    asked = [c for c in model.calls if EDITING in c[0][-1]["content"]]
    assert len(asked) == 2 and asked[0][0] == asked[1][0] and asked[1][1]["seed"] == asked[0][1]["seed"] + 1 and tr.s.seed == seed          # the same prompt, another draw
    assert result.model_lines["2.1"] == STAYED and result.stats["reasks"] == 1 and result.stats["halvings"] == 0
    assert all(c[1]["thinking"] is True for c in asked)                                                   # asked again with thinking, not without
    empty = iter([("", "length"), good])                                                                   # thinking, then blank space to the limit: the same
    model3 = s3_model(edits=lambda k: next(empty), judge="2.1: sound=yes, says=more")
    tr3, units3 = staged(dpd, tmp_path / "c", model3)
    result3 = stage3.run(tr3, units3, FREE)
    asked3 = [c for c in model3.calls if EDITING in c[0][-1]["content"]]
    assert len(asked3) == 2 and all(c[1]["thinking"] is True for c in asked3) and result3.model_lines["2.1"] == STAYED and tr3.overruns == 0
    cut = ('{"edits": [' + json.dumps(edit("1.1", "Thus was it heard by me.")) + ', {"n": "2.1", "word": "viharati", "iss', "length")           # cut in the second edit
    replies2 = iter([cut, json.dumps({"edits": [edit("3.1", SPOKE)]})])
    model2 = s3_model(edits=lambda k: next(replies2), judge="1.1: sound=yes, says=more\n3.1: sound=yes, says=more")
    tr2, units2 = staged(dpd, tmp_path / "b", model2)
    result2 = stage3.run(tr2, units2, FREE)
    second = prompts_of(model2, EDITING)[1]
    assert "Mend only these numbered sentences, each for the problem listed under it: 2.1, 3.1." in second                              # the sentences after the last finished edit
    assert result2.model_lines["1.1"] == "Thus was it heard by me." and result2.model_lines["3.1"] == SPOKE and result2.stats["reasks"] == 1


def test_the_backstop_is_reported_when_the_passes_run_out_with_a_problem_still_standing(dpd, tmp_path):
    words = ["among", "amid", "amongst", "with", "near", "beside"]
    model = s3_model(copy=numbered(dict(BASE, **{"2.1": PROBLEM_2})), edits=lambda k: [edit("2.1", f"At one time the Bhagavā viharati {words[k]} the Kurus.", word="kurūsu")], judge="2.1: B")
    tr, units = staged(dpd, tmp_path, model, stage3_passes=3)
    result = stage3.run(tr, units, FREE_2)
    assert result.stats["edit_passes"] == 4 and result.stats["backstop"] and not result.stats["converged"]            # the first pass and three more
    assert result.model_lines["2.1"] == "At one time the Bhagavā viharati near the Kurus." and result.stats["problems_at_end"] == 1


def test_no_refine_applies_the_first_edit_pass_alone_and_unjudged(dpd, tmp_path):
    for kw, settings in (({"refine": False}, {}), ({}, {"stage3_passes": 0})):
        model = s3_model(edits=[edit("2.1", STAYED)], judge="2.1: A")
        tr, units = staged(dpd, tmp_path / ("a" if kw else "b"), model, **settings)
        result = stage3.run(tr, units, FREE, **kw)
        assert len(model.calls) == 2 and result.stats["judge_calls"] == 0 and result.stats["edit_passes"] == 1
        assert result.model_lines["2.1"] == STAYED
        assert [p for p in result.passes if p["kind"] == "edit"][0]["decisions"]["2.1"] == "B: applied (the first edit pass alone, unjudged)"


def test_a_title_takes_the_free_translations_title_without_its_stop_and_is_never_edited(dpd, tmp_path):
    free = "The Discourse.\n\nThus heard by me."
    model = FakeModel(lambda p, n: "")
    tr, units = make(dpd, model, tmp_path, texts=["# Suttaṃ", "Evaṃ me sutaṃ."])
    for u in units:
        for t in u.tokens:
            t.gloss = t.gloss or "g"
    answers = {"copy": numbered({"1.1": "The Discourse.", "2.1": "Thus heard by me."}),
               "edit": json.dumps({"edits": [edit("1.1", "The Sermon", word="suttaṃ"), edit("2.1", "Thus learnt by me.", word="sutaṃ")]})}
    model.answer = lambda p, n: answers["copy"] if "copy from the translation" in p else ("2.1: B" if JUDGING in p else ('{"units": []}' if ALIGNING in p else answers["edit"]))
    result = stage3.run(tr, units, free)
    assert "1.1 (heading) " in prompts_of(model, "copy from the translation")[0]
    assert result.model_lines["1.1"] == "The Discourse" and result.model_lines["2.1"] == "Thus learnt by me."          # the title: no stop, and the edit of it refused
    assert next(e for e in result.edits if e["n"] == "1.1")["status"] == "refused: a title is never edited"


def test_the_edits_of_a_reply_are_read_in_order_and_a_reply_with_no_json_is_not_read():
    reply = ('```json\n{"edits": [{"n": "2.1", "word": "w", "issue": "Grammar", "fault": "f", "sentence": "A  mended\\n sentence."}, {"n": "[3.1]", "word": "v", "issue": "meaning", '
             '"fault": "g", "sentence": "Another."}, {"n": "9.9", "word": "", "issue": "", "fault": "", "sentence": "x"}]}\n```')
    assert stage3.parse_edits(reply, ["1.1", "2.1", "3.1"]) == [edit("2.1", "A mended sentence.", "f", word="w"), edit("3.1", "Another.", "g", word="v", issue="meaning")]      # a number not asked is left out
    assert stage3.parse_edits('{"edits": []}', ["1.1"]) == [] and stage3.parse_edits("I find no fault.", ["1.1"]) is None
    cut = '{"edits": [{"n": "2.1", "word": "w", "issue": "grammar", "fault": "f", "sentence": "A."}, {"n": "3.1", "fault": "g", "sen'
    assert stage3.parse_edits(cut, ["2.1", "3.1"]) == [edit("2.1", "A.", "f", word="w")]                                 # a reply cut off still gives the edits it completed


def test_the_warnings_are_for_the_report_and_ask_the_model_nothing(dpd, tmp_path):
    model = s3_model()
    tr, units = staged(dpd, tmp_path, model)
    result = stage3.run(tr, units, FREE)
    assert tr.runlog.stages["stage3"]["warnings"] == sum(len(v) for v in result.warnings.values())
    one, two, three = units
    warn = lambda u, text: stage3.warnings_for(tr, u, text)
    assert any("copies the source" in w for w in warn(three, three.source))
    assert any("grammatical tags" in w for w in warn(one, "A [nominative singular] line."))
    assert any("particle not rendered: kho" in w for w in warn(three, "The Venerable Ānanda said this to the Bhagavā."))
    assert warn(one, "") == ["no English line"]
    two.tokens[0].describing = True
    assert any("describing word of address not written" in w for w in warn(two, "A line."))
    one.tokens[0].gloss = "not seen"
    assert any("negation" in w for w in warn(one, "Thus heard by me."))


# ---------------------------------------------------------------------------------------------------------------------
# Stage 3, D6 iteration 6: a copy reply that runs on, no word of the free translation left out, and a sentence of the
# translation that is divided between two numbered sentences decided as one
# ---------------------------------------------------------------------------------------------------------------------

from types import SimpleNamespace


def test_a_copy_reply_that_runs_on_after_its_list_is_read_by_the_lines_that_stand_in_the_translation(dpd, tmp_path):
    # the model lists every sentence, then argues with itself and names the numbers again, to its limit (qwen did, twice): the list's lines are the copies
    run_on = (numbered(BASE) + "\n\nWait, I need to check 2.1. Sentence 2.1 starts with `Ekaṃ samayaṃ`.\n2.1 ends with `viharati`.\nLet's check 3.1.\n"
              "3.1 is `Atha kho āyasmā ānando`.\nSo 1.1 Thus heard")
    cands = stage3.copy_candidates(run_on, list(BASE))
    assert cands["2.1"][0] == BASE["2.1"] and cands["2.1"][-1].startswith("ends with") and cands["1.1"] == ["Thus heard by me.", "Thus heard"]
    model = s3_model(copy=(run_on, "length"))
    tr, units = staged(dpd, tmp_path, model)
    result = stage3.run(tr, units, FREE)
    assert result.stats["copy_calls"] == 1 and result.stats["baselines"] == 3 and result.stats["missing"] == 0 and result.stats["written"] == 0
    assert result.model_lines == BASE and "Joined:" not in prompts_of(model, EDITING)[0]                 # every sentence its own words; no sentence here runs on into the next
    # a line that goes on under its number is read with what stands under it; an empty line ends it
    wrapped = "1.1 Thus heard by me.\n2.1 At one time the Bhagavā\nwas staying among the Kurus.\n\nA remark of the model's.\n3.1 none"
    got = stage3.copy_candidates(wrapped, list(BASE))
    assert got["2.1"] == [BASE["2.1"], "At one time the Bhagavā"] and got["3.1"] == ["none"]


def test_words_of_the_free_translation_that_no_copy_took_are_given_to_a_sentence_by_their_place():
    free = "Homage. He looked and saw that the five are empty. It is thus. Gone, gone. Hail! The end."
    order = ["1.1", "2.1", "2.2", "3.1", "4.1"]
    early = {"1.1": "Homage.", "2.1": "He looked and saw that", "2.2": "the five are empty.", "3.1": "It is thus.", "4.1": "The end."}
    assert stage3.cover(early, order, set(), free) == {"3.1": "Gone, gone. Hail!"} and early["3.1"] == "It is thus. Gone, gone. Hail!"      # a copy that ended early
    few = {"1.1": "Homage.", "2.1": "He looked and saw that the five are empty.", "4.1": "The end."}        # one sentence left for two missing copies: not to the one declined
    assert stage3.cover(dict(few), ["1.1", "2.1", "2.2", "3.1", "4.1"], set(), "Homage. He looked and saw that the five are empty. Gone, gone. The end.", {"2.2"}) == {"3.1": "Gone, gone."}
    assert stage3.cover({}, order, set(), free) == {} and stage3.cover({"9.9": "Not there."}, ["9.9"], set(), free) == {}                    # no copy stands: no place to go by
    lacking = {"1.1": "Homage.", "4.1": "The end."}                                                    # three copies missing where three sentences were left: one each, the last the rest
    stage3.cover(lacking, order, set(), free)
    assert lacking["2.1"] == "He looked and saw that the five are empty." and lacking["2.2"] == "It is thus." and lacking["3.1"] == "Gone, gone. Hail!"
    over = {"1.1": "Homage.", "2.1": "He looked and saw that", "2.2": "that the five are empty.", "3.1": "It is thus. Gone, gone. Hail!", "4.1": "The end."}
    assert stage3.cover(over, order, set(), free) == {} and over["2.1"] == "He looked and saw"         # two copies that overlap: divided where the second begins
    twice = {"1.1": "Thus it is.", "1.2": "One.", "1.3": "Thus it is.", "1.4": "Two."}                  # a sentence said twice stands at both its places
    assert stage3.cover(twice, list(twice), set(), "Thus it is. One. Thus it is. Two.") == {} and twice["1.2"] == "One."
    titled = {"0.1": "The Title", "1.1": "Homage."}                                                     # the title, written twice by the translation, is nobody's orphan
    assert stage3.cover(titled, ["0.1", "1.1"], {"0.1"}, "The Title.\n\nThe Title.\n\nHomage.") == {} and titled["1.1"] == "Homage."
    late = {"1.1": "One sentence here.", "1.2": "saw the king."}                                        # a copy that began late: the words go to the sentence before,
    assert stage3.cover(late, ["1.1", "1.2"], set(), "One sentence here. Then he saw the king.") == {"1.1": "Then he"}
    assert stage3.settle_divisions(late, ["1.1", "1.2"], "One sentence here. Then he saw the king.") == ["1.1"]      # and the division is then moved to the sentence's start
    assert late == {"1.1": "One sentence here.", "1.2": "Then he saw the king."}


def test_a_sentence_that_runs_on_into_the_next_is_one_with_it_and_an_edit_must_fit_at_the_join():
    u = lambda n, title=False: SimpleNamespace(number=n, title=title)
    groups = [[u("1.1", True)], [u("2.1"), u("2.2"), u("2.3")], [u("3.1"), u("3.2")]]
    lines = {"1.1": "A Title", "2.1": "He looked and saw that", "2.2": "the five are empty;", "2.3": "they do not arise.", "3.1": "It ends here.", "3.2": "Nothing more."}
    assert stage3.joined_runs(lines, groups) == [["2.1", "2.2", "2.3"]]                                 # within a paragraph; a title and a sentence with its stop join nothing
    notes = stage3.join_notes([["2.1", "2.2", "2.3"]])
    assert "runs on into [2.2]" in notes["2.1"] and "continues [2.1] and runs on into [2.3]" in notes["2.2"] and "continues [2.2]" in notes["2.3"] and "3.1" not in notes
    assert stage3.seam_ok("He looked and examined.", "the five are empty.", "There are five, and he saw them empty.")       # two sentences now
    assert not stage3.seam_ok("He looked and examined.", "the five are empty.", "the five are empty.")                     # the first has its stop, the second is still a half
    assert not stage3.seam_ok("He looked and saw that", "the five are empty.", "There are five, and they are empty.")       # the first still runs on, into a new sentence
    assert stage3.seam_ok("He looked and examined that", "the five are empty.", "the five collections are empty.")          # the join as it was: the judge's to say
    assert stage3.seam_ok("He said:", "'Come here.'", "'Come hither.'")


PAIR_FREE = "At one time the Bhagavā was staying among the Kurus, and there the Venerable Ananda said this to him.\n\nThus heard by me."
PAIR = {"1.1": "At one time the Bhagavā was staying among the Kurus,", "1.2": "and there the Venerable Ananda said this to him.", "2.1": "Thus heard by me."}
CLOSED = "At one time the Bhagavā was staying among the Kurus."              # the first part made a sentence of its own
OWN = "Then the Venerable Ananda said this to him."                           # the second part made a sentence of its own


def staged_pair(dpd, tmp_path, model3):
    """Three sentences through Stage 2, the first two in one paragraph: the free translation renders them as one sentence."""
    s2 = FakeModel(lambda prompt, n: "")
    st = Settings()
    st.cache_dir = tmp_path
    tr = Translator(st, dpd, FakePool(s2), progress=lambda m: None, use_cache=False)
    blocks = parse_markdown(TEXTS[1] + " " + TEXTS[2] + "\n\n" + TEXTS[0])
    units = [tr._unit(blocks[0], TEXTS[1], "1.1"), tr._unit(blocks[0], TEXTS[2], "1.2"), tr._unit(blocks[1], TEXTS[0], "2.1")]
    for u in units:
        u.tokens = analyse_tokens(dpd, u.masked or u.source)
    s2.answer = lambda prompt, n: answer_for(units)
    tr.stage2(units, whole_source="\n".join(TEXTS))
    tr.models = FakePool(model3)
    return tr, units


def test_an_edit_of_one_part_of_a_divided_sentence_that_breaks_it_at_the_join_is_put_back_and_said(dpd, tmp_path):
    passes = {1: [edit("1.2", OWN, word="etadavoca")]}                        # the second part alone becomes a sentence; the first still ends with its comma
    model = s3_model(copy=numbered(PAIR), edits=lambda k: passes.get(k, []), judge="1.1: sound=yes, says=more")
    tr, units = staged_pair(dpd, tmp_path, model)
    result = stage3.run(tr, units, PAIR_FREE)
    first, second = prompts_of(model, EDITING)[:2]
    assert "  Translation: " + PAIR["1.1"] + "\n  Joined: in the translation this sentence runs on into [1.2] (one sentence there, divided between them)." in first
    assert "  Joined: in the translation this sentence continues [1.1]" in first and first.count("Joined:") == 2
    assert result.stats["joined"] == 1 and result.stats["seams"] == 1 and result.stats["judge_calls"] == 0 and result.stats["kept"] == 0      # put back by the code: no judge
    assert result.passes[1]["decisions"]["1.2"].startswith("A: it breaks the sentence that 1.1, 1.2 are in the translation")
    assert result.model_lines == PAIR and "are one sentence, divided between them, and with this edit the parts no longer fit where they join" in second
    assert "mend the parts in the same answer so that each is a sentence of its own" in second


def test_the_parts_of_a_divided_sentence_mended_together_are_judged_as_one_and_kept_or_put_back_together(dpd, tmp_path):
    for verdict, kept in (("1.1: sound=yes, says=more", True), ("1.1: sound=yes, says=less", False)):
        passes = {1: [edit("1.1", CLOSED, word="viharati"), edit("1.2", OWN, word="etadavoca")]}
        model = s3_model(copy=numbered(PAIR), edits=lambda k: passes.get(k, []), judge=verdict)
        tr, units = staged_pair(dpd, tmp_path / ("kept" if kept else "back"), model)
        result = stage3.run(tr, units, PAIR_FREE)
        judged = prompts_of(model, JUDGING)
        assert len(judged) == 1 and "(Sentences 1.1, 1.2 are one sentence of the translation, divided between them: A and B give them together. Answer once, for 1.1.)" in judged[0]
        assert "\nA: " + PAIR["1.1"] + " " + PAIR["1.2"] + "\nB: " + CLOSED + " " + OWN in judged[0] and judged[0].count("\nA: ") == 1       # one item for the two
        assert result.stats["teams"] == 1 and result.stats["seams"] == 0 and (result.stats["kept"], result.stats["reverted"]) == ((2, 0) if kept else (0, 2))
        assert result.model_lines["1.1"] == (CLOSED if kept else PAIR["1.1"]) and result.model_lines["1.2"] == (OWN if kept else PAIR["1.2"])
        assert "decided as one sentence with 1.1, 1.2" in result.passes[1]["decisions"]["1.2"]
        if kept:                                                                 # now two sentences: nothing runs on any more
            assert stage3.joined_runs(result.model_lines, stage3.block_groups(units)) == []


def test_a_copy_that_ends_early_takes_the_words_that_follow_it_and_nothing_is_written_anew(dpd, tmp_path):
    short = numbered(dict(BASE, **{"3.1": "Then indeed the Venerable Ananda"}))                  # the copy of the last sentence stops in the middle
    model = s3_model(copy=short)
    tr, units = staged(dpd, tmp_path, model)
    result = stage3.run(tr, units, FREE)
    assert result.stats["placed"] == 1 and result.passes[0]["placed"] == {"3.1": "said this to the Bhagavā."} and result.model_lines == BASE and result.stats["written"] == 0


def test_stage3_genitive_prepositions_emdash_and_same_lemma(dpd, tmp_path):
    # Prepositions beyond/within, 6-word clause lookback, and possessive 'has/have'
    assert not stage3.genitive_as_subject("It is beyond the reach of any ordinary person.", "of a person")
    assert not stage3.genitive_as_subject("He spoke about the very great and noble bodhisattva.", "of the bodhisattva")
    assert not stage3.genitive_as_subject("The bodhisattva has no perception of a self.", "of the bodhisattva")
    assert stage3.genitive_as_subject("The bodhisattva walked into the city.", "of the bodhisattva")
    # Em-dash at clause boundary in own_words
    stage1_text = "Then the Bhagavān spoke— and the assembly listened."
    assert stage3.own_words("Then the Bhagavān spoke", stage1_text) == "Then the Bhagavān spoke—"
    assert stage3.own_words("Then the Bhagavān spoke—", "Then the Bhagavān spoke.") == "Then the Bhagavān spoke."
    # Same lemma in two sandhi allomorphs is not flagged as two different words
    tr, units = make(dpd, FakeModel(lambda p, n: ""), tmp_path, texts=["Evaṃ me sutaṃ."])
    u = units[0]
    words = [t for t in u.tokens if not t.punct]
    words[0].gloss = words[1].gloss = "in this way"
    words[1].chosen = words[0].parse
    assert stage3.unit_checks(u, _hints_for_checks(u)) == []

