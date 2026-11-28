"""Phase B1: Stage 2's prompt, schema and parser, and the record of a run (E2's RunLog)."""

import json

from kavi.interlinear import (ANALYSIS_SCHEMA, Parse, Token, analysis_prompt, analysis_system_prompt, analysis_unit_lines,
                              parse_analysis)
from kavi.models import Reply
from kavi.runlog import RunLog


def _tokens():
    return [
        Token("evaṁ", "evaṃ", candidates=[Parse("ind", "evaṁ", meaning="thus; so")]),
        Token("me", "me", candidates=[Parse("pron", "ahaṁ", person="1st", case="instr", number="sg", meaning="I"),
                                      Parse("pron", "ahaṁ", person="1st", case="gen", number="sg", meaning="I")]),
        Token(",", ",", punct=True),
        Token("sutaṁ", "sutaṃ", candidates=[Parse("noun", "suta", gender="nt", case="nom", number="sg", affix="ta", meaning="heard")]),
    ]


def test_the_prompt_lists_every_word_with_its_candidates_and_asks_for_json_without_a_sentence():
    prompt = analysis_prompt([("1.1", "Evaṁ me sutaṁ,", _tokens())], {}, whole_source="Evaṁ me sutaṁ, ekaṁ samayaṁ.")
    assert "The whole text, for context:\nEvaṁ me sutaṁ, ekaṁ samayaṁ." in prompt
    assert "[1.1] evaṁ me, sutaṁ" in prompt                      # the heading is the listed words, not the sentence's spelling
    assert "  1. evaṁ" in prompt and "     1. evaṁ (indeclinable) — thus; so" in prompt
    assert "  2. me" in prompt and "     2. ahaṁ (pronoun, 1st person, genitive, singular) — 〃" in prompt   # the meaning once, then 〃
    assert "  3. sutaṁ" in prompt and "  4. " not in prompt          # the words are numbered 1, 2, 3 …: punctuation is no word and leaves no gap
    assert "last word of a sentence included" in prompt and '"word": "evaṃ"' in prompt       # the answer echoes each word
    assert '"units"' in prompt and "translation" not in prompt.split("Rules:")[1].lower().replace("untranslated", "")
    assert "grammarian" in analysis_system_prompt() and "do not translate" in analysis_system_prompt()


def test_the_schema_has_no_sentence_field():
    assert "translation" not in json.dumps(ANALYSIS_SCHEMA)
    words = ANALYSIS_SCHEMA["properties"]["units"]["items"]["properties"]["words"]["items"]
    assert set(words["required"]) == {"n", "word", "form", "parse", "gloss"}
    assert list(words["properties"]).index("form") < list(words["properties"]).index("parse")      # the form is written before the number


def test_the_glossary_terms_present_in_the_pass_are_listed_and_no_others():
    from kavi.dpd import Headword
    head = Headword(1, "khandha 1", "khandha", "masc", "masc", "mass", "", "", "", "", "", "", "")
    tokens = [Token("khandho", "khandho", candidates=[Parse("noun", "khandha", gender="masc", case="nom", number="sg",
                                                              meaning="mass", headword=head)])]
    tokens[0].analysis = type("A", (), {"headwords": [head]})()
    prompt = analysis_prompt([("1.1", "khandho", tokens)], {"khandha": "collection", "sati": "awareness"})
    assert "khandha = collection" in prompt and "sati = awareness" not in prompt


def test_a_complete_answer_gives_each_units_choices_and_glosses():
    tokens = _tokens()
    text = json.dumps({"units": [{"n": "1.1", "words": [{"n": 1, "parse": 1, "gloss": "thus"},
                                                         {"n": 2, "parse": 1, "gloss": "by me"},
                                                         {"n": 3, "parse": 1, "gloss": "heard"}]}]})     # words numbered 1, 2, 3: the comma is not counted
    found = parse_analysis(text, [("1.1", tokens)])
    assert found == {"1.1": ({1: 1, 2: 1, 4: 1}, {1: "thus", 2: "by me", 4: "heard"})}                  # token numbers: sutaṁ is the fourth token
    recorded = json.dumps({"units": [{"n": "1.1", "words": [{"n": 1, "parse": 1, "gloss": "thus"}, {"n": 4, "parse": 1, "gloss": "heard"}]}]})
    assert parse_analysis(recorded, [("1.1", tokens)], by_word=False) == {"1.1": ({1: 1, 4: 1}, {1: "thus", 4: "heard"})}     # a recorded answer carries token numbers


def test_a_reply_cut_off_still_gives_the_units_it_completed():
    tokens = _tokens()
    cut = ('{"units": [{"n": "1.1", "words": [{"n": 1, "parse": 1, "gloss": "thus"}, {"n": 2, "parse": 2, "gloss": "of me"}]}, '
           '{"n": "1.2", "words": [{"n": 1, "parse": 1, "gl')
    found = parse_analysis(cut, [("1.1", tokens), ("1.2", tokens)])
    assert list(found) == ["1.1"] and found["1.1"][1] == {1: "thus", 2: "of me"}


def test_unit_numbers_are_matched_loosely_and_the_first_answer_for_a_unit_stands():
    tokens = _tokens()
    text = ('[{"n": "[1.1]", "words": [{"n": 1, "parse": 1, "gloss": "thus"}]}, '
            '{"n": "1.1", "words": [{"n": 1, "parse": 1, "gloss": "so"}]}, {"n": "9.9", "words": []}]')
    found = parse_analysis(text, [("1.1", tokens)])
    assert found == {"1.1": ({1: 1}, {1: "thus"})}
    assert parse_analysis("not json at all", [("1.1", tokens)]) == {}


def test_an_echoed_word_aligns_a_gloss_that_has_the_wrong_number():
    tokens = _tokens()
    text = json.dumps({"units": [{"n": "1.1", "words": [{"n": 1, "word": "evaṁ", "parse": 1, "gloss": "thus"},
                                                         {"n": 3, "word": "sutaṁ", "parse": 1, "gloss": "heard"}]}]})
    choice, gloss = parse_analysis(text, [("1.1", tokens)])["1.1"]
    assert gloss == {1: "thus", 4: "heard"}                         # sutaṁ is word 4, whatever number the model gave


def test_prose_around_the_json_is_tolerated_and_diacritics_survive():
    tokens = _tokens()
    text = ('Here is the analysis:\n{"units": [{"n": "1.1", "words": [{"n": 1, "parse": 1, "gloss": "thus"}, '
            '{"n": 3, "parse": "x", "gloss": "Bhagavān said \\u201cŚāriputra\\u201d"}]}]}\nI hope that helps.')
    choice, gloss = parse_analysis(text, [("1.1", tokens)])["1.1"]
    assert choice == {1: 1} and gloss == {1: "thus", 4: "Bhagavān said “Śāriputra”"}


def test_the_unit_lines_are_what_the_prompt_is_made_of():
    lines = analysis_unit_lines("1.1", "Evaṁ me sutaṁ,", _tokens())
    assert lines[0] == "\n[1.1] evaṁ me, sutaṁ" and len(lines) == 1 + (1 + 1) + (1 + 2) + (1 + 1)


def test_the_run_log_records_calls_and_writes_the_files_as_they_appear(tmp_path):
    log = RunLog(tmp_path / "run")
    reply = Reply("{}", "stop", 5, 1.5, "thinking text", 100, 262144, 4096)
    log.call("stage2", [{"role": "user", "content": "x"}], reply, model="gemma4:26b-mlx", unit="1.1")
    log.call("stage2", [], Reply("", "length", 7, 0.5, "", 50, 262144, 64), model="gemma4:26b-mlx")
    log.keep("stage2.json", '{"units": []}')
    log.stage("stage2", passes=1, unanswered=0)
    info = log.finish({"model": "gemma4:26b-mlx"})
    lines = (tmp_path / "run" / "calls.jsonl").read_text(encoding="utf-8").splitlines()
    assert len(lines) == 2 and json.loads(lines[0])["thinking"] == "thinking text" and json.loads(lines[0])["unit"] == "1.1"
    assert (tmp_path / "run" / "stage2.json").read_text(encoding="utf-8") == '{"units": []}'
    run = json.loads((tmp_path / "run" / "run.json").read_text(encoding="utf-8"))
    assert run["stages"]["stage2"] == {"passes": 1, "unanswered": 0, "calls": 2, "prompt_tokens": 150, "tokens": 12,
                                       "seconds": 2.0, "thinking_chars": 13, "finish": {"stop": 1, "length": 1}}
    assert run["total"]["calls"] == 2 and run["settings"] == {"model": "gemma4:26b-mlx"} and info == run


def test_a_run_log_without_a_folder_keeps_everything_in_memory():
    log = RunLog()
    log.call("stage1", [], Reply("x", "stop"), model="m")
    log.keep("stage1.txt", "text")
    assert log.files == {"stage1.txt": "text"} and log.totals("stage1")["calls"] == 1 and log.folder is None


def test_a_model_that_numbers_its_words_one_two_three_is_read_right_and_a_skipped_word_shifts_nothing():
    """The first real run: the prompt's numbers had gaps where punctuation stood, the model answered 1, 2, 3 …, and every answer after a comma
    went to the wrong word. Now the prompt has no gaps; and a word the model skips, because it echoes the words it answers, leaves that word
    unanswered and moves no other."""
    tokens = _tokens()
    skipped = json.dumps({"units": [{"n": "1.1", "words": [{"n": 1, "word": "evaṁ", "parse": 1, "gloss": "thus"},
                                                             {"n": 2, "word": "sutaṁ", "parse": 1, "gloss": "heard"}]}]})      # me is left out
    choice, gloss = parse_analysis(skipped, [("1.1", tokens)])["1.1"]
    assert gloss == {1: "thus", 4: "heard"}


def _fused_tokens():
    return [Token("evaṃ", "evaṃ", candidates=[Parse("ind", "evaṃ", meaning="thus")]),
            Token("eva", "eva", candidates=[Parse("ind", "eva", meaning="just")]),
            Token("vedanā", "vedanā", candidates=[Parse("noun", "vedanā", gender="fem", case="nom", number="sg", meaning="feeling")])]


def test_an_entry_that_echoes_two_listed_words_joined_answers_neither_and_shifts_nothing():
    """Iteration 1 of the Stage 2 loop: the model echoed the sentence's spelling (evameva) for evam and eva, glossed both in one entry, and
    the aligner gave the gloss to evam and left eva empty. A joined echo is no answer for either word; the next entry still lands on its word."""
    tokens = _fused_tokens()
    joined = json.dumps({"units": [{"n": "1.1", "words": [{"n": 1, "word": "evameva", "form": "indeclinable", "parse": 1, "gloss": "thus indeed"},
                                                            {"n": 2, "word": "vedanā", "form": "feminine, nominative, singular", "parse": 1, "gloss": "feeling"}]}]})
    choice, gloss = parse_analysis(joined, [("1.1", tokens)])["1.1"]
    assert gloss == {3: "feeling"} and choice == {3: 1}                  # neither evaṃ nor eva is answered
    apart = json.dumps({"units": [{"n": "1.1", "words": [{"n": 1, "word": "evaṃ", "form": "indeclinable", "parse": 1, "gloss": "thus"},
                                                          {"n": 2, "word": "eva", "form": "indeclinable", "parse": 1, "gloss": "just"}]}]})
    assert parse_analysis(apart, [("1.1", tokens)])["1.1"][1] == {1: "thus", 2: "just"}
    assert parse_analysis(joined, [("1.1", tokens)], by_word=False)["1.1"][1][1] == "thus indeed"    # a recorded answer is taken as it stands
    clipped = json.dumps({"units": [{"n": "1.1", "words": [{"n": 3, "word": "vedan", "parse": 1, "gloss": "feeling"}]}]})
    assert parse_analysis(clipped, [("1.1", tokens)])["1.1"][1] == {3: "feeling"}                    # a clipped echo is still the word


def _voc_tokens():
    return [Token("śāriputra", "śāriputra", candidates=[
        Parse("noun", "śāriputra", gender="masc", case="nom", number="sg", meaning="Śāriputra"),
        Parse("noun", "śāriputra", gender="masc", case="voc", number="sg", meaning="Śāriputra"),
        Parse("noun", "śāriputra", gender="nt", case="voc", number="sg", members=["śāri", "putra"], meaning="son of a bird")])]


def test_the_form_the_model_writes_decides_the_candidate_and_its_number_stands_where_it_fits():
    """Iteration 2: the model's thinking said "vocative" and its JSON said 1 for 137 of 139 words. The form it writes decides."""
    tokens = _voc_tokens()

    def ask(form, parse):
        text = json.dumps({"units": [{"n": "1", "words": [{"n": 1, "word": "śāriputra", "form": form, "parse": parse, "gloss": "Śāriputra"}]}]})
        return parse_analysis(text, [("1", tokens)])["1"][0]

    assert ask("masculine, vocative, singular", 1) == {1: 2}              # the form names candidate 2
    assert ask("vocative singular masculine", 1) == {1: 2}                # in other words and another order
    assert ask("vocative, singular", 3) == {1: 3}                         # two candidates fit: the model's number stands where it is one
    assert ask("vocative, singular", 1) == {1: 2}                         # …else the first that fits
    assert ask("accusative, plural", 1) == {1: 1}                         # no candidate has that form: the number stands
    assert ask("", 2) == {1: 2}
    recorded = json.dumps({"units": [{"n": "1", "words": [{"n": 1, "word": "śāriputra", "form": "vocative", "parse": 1, "gloss": "x"}]}]})
    assert parse_analysis(recorded, [("1", tokens)], by_word=False)["1"][0] == {1: 1}      # a recorded answer's numbers are not read again


def test_an_asking_again_prompt_names_the_words_still_missing_and_the_header_says_to_answer_the_list():
    tokens = _tokens()
    prompt = analysis_prompt([("1.1", "Evaṁ me sutaṁ,", tokens)], {}, missing={"1.1": [(2, "me")]})
    assert "left these words without an entry of their own: [1.1] 2 me." in prompt
    assert "answer the list, not the sentence" in prompt and "copying the word exactly as the list spells it" in prompt
    assert "without an entry" not in analysis_prompt([("1.1", "Evaṁ me sutaṁ,", tokens)], {})
    assert '"form"' in prompt and "read from that word's own list" in prompt


def test_a_glossary_term_that_spans_adjacent_members_counts_as_one_and_its_parts_do_not():
    from kavi.interlinear import terms_of, token_terms
    t = Token("svabhāvaśūnyān", "svabhāvaśūnyān", candidates=[Parse("noun", "svabhāvaśūnya", members=["sva", "bhāva", "śūnya"])])
    t.chosen = t.candidates[0]
    keys = {"svabhāva": "intrinsic nature", "bhāva": "existent", "śūnya": "empty"}
    assert token_terms(t, keys) == {"svabhāva", "śūnya"}                 # bhāva is inside svabhāva
    assert {"sva", "bhāva", "śūnya"} <= token_terms(t)                   # without the glossary the members stand as before
    assert terms_of([t], keys) == {"svabhāva", "śūnya"}
    other = Token("bhāvaḥ", "bhāvaḥ", candidates=[Parse("noun", "bhāva", members=["bhāva"])])
    other.chosen = other.candidates[0]
    assert "bhāva" in token_terms(other, keys)                           # a word that is only bhāva keeps the term


def test_a_joined_echo_is_known_by_the_written_word_and_by_the_listed_word_less_its_last_letter():
    """Iteration 3: the echo tāṃśca for the listed tān, rūpānna for rūpāt, tasmācchāriputra for tasmāt: the junction changed the last letter of the listed
    word, so 'begins with the listed word' missed them and the gloss of both stood for the first. The written word the part was cut from is known."""
    def toks(*pairs):
        return [Token(s, s, candidates=[Parse("ind", s, meaning="m")], src=src) for s, src in pairs]
    tokens = toks(("tān", "tāṃśca"), ("ca", "tāṃśca"), ("svabhāvaśūnyān", ""))
    text = json.dumps({"units": [{"n": "1", "words": [
        {"n": 1, "word": "tāṃśca", "form": "x", "parse": 1, "gloss": "and them"}, {"n": 2, "word": "ca", "form": "x", "parse": 1, "gloss": "and"},
        {"n": 3, "word": "svabhāvaśūnyān", "form": "x", "parse": 1, "gloss": "empty of intrinsic nature"}]}]})
    choice, gloss = parse_analysis(text, [("1", tokens)])["1"]
    assert gloss == {2: "and", 3: "empty of intrinsic nature"}                 # the joined entry answers neither tān nor ca
    tokens2 = toks(("rūpāt", ""), ("na", ""), ("pṛthak", ""))                    # no written word known: the listed word less its last letter
    text2 = json.dumps({"units": [{"n": "1", "words": [{"n": 1, "word": "rūpānna", "form": "x", "parse": 1, "gloss": "from form, not"},
                                                         {"n": 2, "word": "pṛthak", "form": "x", "parse": 1, "gloss": "apart"}]}]})
    assert parse_analysis(text2, [("1", tokens2)])["1"][1] == {3: "apart"}
    text3 = json.dumps({"units": [{"n": "1", "words": [{"n": 1, "word": "rūpāt", "form": "x", "parse": 1, "gloss": "from form"}]}]})
    assert parse_analysis(text3, [("1", tokens2)])["1"][1] == {1: "from form"}    # the listed word itself is no fusion
    text4 = json.dumps({"units": [{"n": "1", "words": [{"n": 2, "word": "na", "form": "x", "parse": 1, "gloss": "not"}]}]})
    assert parse_analysis(text4, [("1", tokens2)])["1"][1] == {2: "not"}          # a two-letter word: only equality


def test_the_form_decides_only_for_a_thinking_model_and_only_among_the_forms_of_the_word_its_number_names():
    tokens = [Token("x", "x", candidates=[Parse("noun", "śāriputra", gender="masc", case="nom", number="sg"),
                                          Parse("noun", "śāriputra", gender="masc", case="voc", number="sg"),
                                          Parse("noun", "śāri", gender="masc", case="voc", number="sg")])]
    def ask(form, parse, use_form):
        text = json.dumps({"units": [{"n": "1", "words": [{"n": 1, "word": "x", "form": form, "parse": parse, "gloss": "g"}]}]})
        return parse_analysis(text, [("1", tokens)], use_form=use_form)["1"][0]
    assert ask("masculine, vocative, singular", 1, True) == {1: 2}              # thinking: the form picks the form of the word candidate 1 is
    assert ask("masculine, vocative, singular", 1, False) == {1: 1}             # not thinking: only the number is read
    assert ask("masculine, vocative, singular", 3, True) == {1: 3}              # the number names another word (śāri): its own forms only, and 3 is one


def test_a_particles_own_meaning_comes_first_and_rule_2_says_an_indeclinable_is_never_glossed_by_a_verb():
    from kavi.interlinear import analysis_rules
    tokens = [Token("eva", "eva", candidates=[Parse("ind", "eva", meaning="1 eva after kaścid, has extreme indefinitizing force")])]
    lines = analysis_unit_lines("1", "eva", tokens)
    assert lines[-1].endswith("— indeed") and "kaścid" not in lines[-1]            # the table's sense alone: the dictionary's special sense is no help to a sentence
    assert any("an indeclinable is glossed by its own meaning, never by a verb" in r for r in analysis_rules([]))


def test_the_small_words_senses_overlay_the_particles_and_yavat_is_up_to_before_as_long_as(monkeypatch):
    """Iteration 6's N21: a small word's own short sense stands before the dictionary's text (the model chose "as long as" for yāvat unprompted in four runs)."""
    from kavi.language import LANGUAGE, PARTICLES, senses
    monkeypatch.setitem(LANGUAGE, "code", "sa")
    assert senses()["eva"] == PARTICLES["sa"]["eva"] == "indeed"                  # a particle with no sense of its own keeps its particle meaning
    assert senses()["na"] == "not; no" and senses()["yāvat"].startswith("up to, as far as")
    tokens = [Token("yāvat", "yāvat", candidates=[Parse("ind", "yāvat", meaning="how")])]
    assert analysis_unit_lines("1", "yāvat", tokens)[-1].endswith("— up to, as far as; as long as")
    monkeypatch.setitem(LANGUAGE, "code", "pi")
    assert "yāvat" not in senses()                                                # no Pāli senses until a Pāli text is calibrated


def test_a_misspelt_rendering_is_mended_inside_a_longer_gloss_and_a_different_word_is_left():
    from kavi.interlinear import mend_spelling
    assert mend_spelling("feelings, appreceptions, mental constructions", "apperception") == "feelings, apperceptions, mental constructions"
    assert mend_spelling("the appreception", "apperception") == "the apperception"
    assert mend_spelling("the original source", "origin") == "the original source"             # too short a rendering to risk a guess
    assert mend_spelling("an extinguishing", "extinguishment") == "an extinguishing"            # another word, not a slip
    assert mend_spelling("final extinguishment", "extinguishment") == "final extinguishment"    # already right
    assert mend_spelling("a perception", "apperception") == "a perception"                      # another first letter: another word
