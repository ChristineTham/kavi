"""The interlinear mode: tokens, candidate parses from the DPD, symbol rendering, the model answer, and the
document assembly with a fake model."""
import json

import pytest
from kavi.config import Settings
from kavi.dpd import DPD
from kavi.interlinear import Parse, analyse_tokens, is_source, load_segments, match_segments, tokenise
from kavi.models import Reply
from kavi.pipeline import Translator

s = Settings()
needs_dpd = pytest.mark.skipif(not s.dpd_db.exists(), reason="dpd.db not available")


@pytest.fixture(scope="module")
def dpd():
    return DPD(s.dpd_db, s.decon_db, s.decon_json)


def test_symbols_follow_the_textbook_order():
    assert Parse("noun", "bhagavant", gender="masc", case="nom", number="sg").symbols() == "🚹⨀①(bhagavant)"
    assert Parse("verb", "viharati", number="sg", person="3rd", tense="pr").symbols() == "🟢⨀🤟▶️(viharati)"
    assert Parse("verb", "vadati", number="pl", person="2nd", tense="opt", voice="reflx").symbols() == "🔵⨂🤘⏯(vadati)"
    assert Parse("pron", "ahaṁ", person="1st", case="instr", number="sg").symbols() == "*️⃣👆⚧⨀③(ahaṁ)"
    assert Parse("pron", "ta", person="3rd", gender="masc", case="gen", number="sg").symbols() == "*️⃣🤟🚹⨀⑥(ta)"
    assert Parse("noun", "nisinna", gender="masc", case="nom", number="sg", affix="na").symbols() == "🚹⨀①🔽(na)(nisinna)"
    assert Parse("noun", "bodhirukkhamūla", gender="nt", case="loc", number="sg", members=["bodhirukkha", "mūla"]).symbols() == "🚻⨀⑦🆎(bodhirukkha+mūla)"
    assert Parse("affix", "vuṭṭhahati", affix="tvā").symbols() == "🔽(tvā)(vuṭṭhahati)"
    assert Parse("ind", "evaṁ").symbols() == "⏏️(evaṁ)"
    assert Parse("noun", "dvi", gender="x", case="nom", number="pl").symbols() == "⚧⨂①(dvi)"


def test_tokenise_drops_quotes_and_restores_the_niggahita_before_ti():
    toks = tokenise("“Yato pajānāti sahetudhamman”ti.")
    assert [t[0] for t in toks] == ["Yato", "pajānāti", "sahetudhamman", "ti"]
    assert toks[2][1] == "sahetudhammaṃ"
    toks = tokenise("Evaṁ me sutaṁ— ekaṁ samayaṁ, bhagavā viharati:")
    assert [t[0] for t in toks] == ["Evaṁ", "me", "sutaṁ", "ekaṁ", "samayaṁ", ",", "bhagavā", "viharati"]
    assert toks[5][2] is True


def test_segments_match_a_paragraph(tmp_path):
    f = tmp_path / "ud.json"
    f.write_text(json.dumps({"root_text": {"ud1.1:0.1": "Udāna 1.1 ", "ud1.1:1.1": "Evaṁ me sutaṁ—", "ud1.1:1.2": "ekaṁ samayaṁ bhagavā viharati. ", "ud1.1:2.1": "Atha kho. "}}), encoding="utf-8")
    segs = load_segments(f)
    assert segs[0] == ("1.1", "Evaṁ me sutaṁ—")
    m = match_segments("Evaṁ me sutaṁ— ekaṁ samayaṁ bhagavā viharati.", segs, 0)
    assert m is not None and [n for n, _ in m[0]] == ["1.1", "1.2"] and m[1] == 2
    assert match_segments("Something else entirely.", segs, 0) is None


@needs_dpd
def test_candidates_from_the_dictionary(dpd):
    toks = analyse_tokens(dpd, "Evaṁ me sutaṁ— ekaṁ samayaṁ bhagavā uruvelāyaṁ viharati.")
    by = {t.surface: t for t in toks}
    me = by["me"].candidates
    assert {(p.kind, p.person, p.case) for p in me} >= {("pron", "1st", "acc"), ("pron", "1st", "instr"), ("pron", "1st", "dat")}
    assert by["bhagavā"].candidates[0].symbols() == "🚹⨀①(bhagavant)"
    assert by["uruvelāyaṁ"].candidates[0].symbols() == "🚺⨀⑦(uruvelā)"
    assert by["viharati"].candidates[0].symbols() == "🟢⨀🤟▶️(viharati)"
    assert by["Evaṁ"].candidates[0].symbols() == "⏏️(evaṁ)"


@needs_dpd
def test_sandhi_and_compounds_are_isolated(dpd):
    toks = analyse_tokens(dpd, "imassuppādā idaṁ uppajjati bodhirukkhamūle vuṭṭhahitvā hotī”ti")
    surfaces = [t.surface for t in toks]
    assert surfaces[:2] == ["imassa", "uppādā"]
    by = {t.surface: t for t in toks}
    assert by["bodhirukkhamūle"].candidates[0].members == ["bodhirukkha", "mūla"]
    assert by["vuṭṭhahitvā"].candidates[0].symbols() == "🔽(tvā)(vuṭṭhahati)"
    assert by["hotī"].candidates and by["hotī"].candidates[0].lemma == "hoti"
    assert by["ti"].candidates[0].symbols() == "⏏️(iti)"


@needs_dpd
def test_is_source(dpd):
    assert is_source(dpd, "Evaṁ me sutaṁ— ekaṁ samayaṁ bhagavā uruvelāyaṁ viharati.")
    assert not is_source(dpd, 'Part of "A Beginner (Non-Linguist) Guide to Learning Pali"')


class FakeModel:
    """A fake model for the three stages: Stage 1 answers a free text, Stage 2 the word choices it is given, Stage 3 its numbered lines."""
    num_ctx = 262144

    def __init__(self, analysis, lines):
        self.analysis, self.lines, self.calls = analysis, lines, []

    def chat(self, messages, **kw):
        self.calls.append(messages)
        prompt = messages[-1]["content"]
        if "Translate the whole of the following" in prompt:
            text = "Heading.\n\nFirst paragraph of the free translation.\n\nSecond paragraph of the free translation."
        elif "Analyse every word of every sentence" in prompt:
            text = json.dumps({"units": [{"n": n, "words": [{"n": i, "parse": parse, "gloss": gloss} for i, (gloss, parse) in enumerate(words, 1)]}
                                         for n, words in self.analysis.items() if f"[{n}]" in prompt]})
        elif "Answer two questions about each sentence" in prompt:
            text = ""
        elif "render that word" in prompt:                                # Stage 3's alignment call: nothing to report
            text = '{"units": []}'
        elif "copy from the translation" in prompt:                       # Stage 3's copy call: this fake finds no sentence of the free translation
            text = "\n".join(f"{n} none" for n in self.lines)
        else:                                                             # Stage 3's edit call: each sentence shown without its words is written
            text = json.dumps({"edits": [{"n": n, "word": "", "issue": "grammar", "fault": "missing", "sentence": english} for n, english in self.lines.items()
                                         if f"[{n}]" in prompt and "Translation: (none)" in prompt.split(f"[{n}]", 1)[1].split("\n\n")[0]]}, ensure_ascii=False)
        return Reply(text, "stop", 10, 0.1, "", len(prompt) // 3, self.num_ctx, 0)


class FakePool:
    def __init__(self, model):
        self.model = model

    def get(self, role):
        return self.model

    def release(self, role):
        pass


@needs_dpd
def test_document_with_a_fake_model(dpd, tmp_path):
    text = ('---\ntitle: x\n---\n\n:::tip[Info]\nPart of "A Beginner (Non-Linguist) Guide to Learning Pali"\n:::\n\n## Paṭhamabodhisutta\n\n'
            '>Evaṁ me sutaṁ— ekaṁ samayaṁ bhagavā uruvelāyaṁ viharati.\n\n>“Yadā have pātubhavanti dhammā,\nĀtāpino jhāyato brāhmaṇassa.\n')
    model = FakeModel(
        {"1.1": [("thus", 1), ("by me", 2), ("heard", 1)],
         "1.2": [("one", 1), ("time", 1), ("the Blessed One", 1), ("at Uruvelā", 1), ("dwells", 1)],
         "2.1": [("when", 1), ("indeed", 1), ("appear", 1), ("phenomena", 1)],
         "2.2": [("ardent", 1), ("meditating", 1), ("to the brahmin", 1)]},
        {"1.1": "Thus heard by me—", "1.2": "At one time the Blessed One dwells at Uruvelā.",
         "2.1": "When indeed phenomena appear,", "2.2": "to the ardent, meditating brahmin."})
    st = Settings()
    st.cache_dir = tmp_path
    st.stage3_passes = 0
    inter = Translator(st, dpd, FakePool(model), progress=lambda m: None, use_cache=False)
    segments = [("0.2", "Paṭhamabodhisutta"), ("1.1", "Evaṁ me sutaṁ—"), ("1.2", "ekaṁ samayaṁ bhagavā uruvelāyaṁ viharati. ")]
    res = inter.translate_markdown(text, segments, interlinear=True)
    out = res.markdown
    assert out.startswith("---\ntitle: x\n---")
    assert 'Part of "A Beginner' in out and "## Paṭhamabodhisutta" in out
    assert "1.1 Evaṁ me sutaṁ—  \n⏏️(evaṁ) *️⃣👆⚧⨀③(ahaṁ) " in out                      # parse 2 of "me": instrumental
    assert "thus | by me | heard  \n" in out
    assert "the Bhagavā" in out and "Blessed One" not in out                              # the checker's convention on line 4
    assert "the Bhagavā | at Uruvelā | dwells" in out                                      # the honorific on line 3 too
    assert "2.1 “Yadā have pātubhavanti dhammā,  " in out and "2.2 Ātāpino" in out      # the quotation mark stays
    assert out.rstrip().endswith("When indeed phenomena appear,  \nto the ardent, meditating brahmin.")
    assert ">" not in out.split("## Paṭhamabodhisutta")[1]                                # the blockquotes are replaced
    assert len(model.calls) == 5                                                          # Stage 1, Stage 2, and Stage 3's copy call (asked twice: this fake copies nothing) and edit call

    # The deterministic normal English markdown
    en = res.en_markdown
    assert en.startswith("---\ntitle: x\n---")
    assert "## Paṭhamabodhisutta" in en
    assert ">Thus heard by me— At one time the Bhagavā dwells at Uruvelā." in en
    assert ">When indeed phenomena appear,  \n>to the ardent, meditating brahmin." in en


def test_a_mantra_is_given_its_form():
    from kavi.interlinear import format_mantra
    assert not format_mantra("tadyathā gate gate pāragate pārasaṃgate bodhi svāhā", "gone, gone beyond, awakening, hail!").startswith("None")


def test_edition_markers_parse_policy_sma_and_heading_cover():
    from kavi.config import Settings
    from kavi.interlinear import tokenise
    from kavi.language import set_language
    from kavi.stage3 import cover

    set_language(type("L", (), {"language": "Sanskrit", "code": "sa", "pronouns": None})())
    try:
        toks = [s for s, _, p in tokenise("*(**Vaidya 119**)* Āryapratītyasamutpādo nāma mahāyānasūtram |")]
        assert "Vaidya" not in toks
        assert "Āryapratītyasamutpādo" in toks
    finally:
        set_language(type("L", (), {"language": "Pāli", "code": "pi", "pronouns": None})())

    s_local = Settings(lang="sa", model2="qwen3.8:27b-mlx", parse_policy="auto")
    assert s_local.parse_policy_for() == "lexicon"
    s_agent = Settings(lang="sa", model2="agent-neon", parse_policy="auto")
    assert s_agent.parse_policy_for() == "model"

    stage1 = "The Great Vehicle Sūtra.\n\n(Vaidya 119) The sūtra by name. Thus heard by me."
    base = {"1.1": "(Vaidya 119) The sūtra by name.", "1.2": "Thus heard by me."}
    placed = cover(base, ["1.1", "1.2"], set(), stage1, skip_leading_heading=True)
    assert not placed
    assert base["1.1"] == "(Vaidya 119) The sūtra by name."


def test_turfan_slash_dandas_inline_italics_and_colophon_svaha():
    from kavi.interlinear import format_mantra, tokenise
    from kavi.language import set_language
    from kavi.segment import split_sentences

    sents = split_sentences("1 śrāvastyāṃ nidānam / 2 ye kecid bhikṣavaḥ / 3 katameṣāṃ caturṇām //")
    assert len(sents) == 3
    assert sents[0].endswith("/") and sents[2].endswith("//")
    assert len(split_sentences("See https://example.com/a/b and/or 1/2 here.")) == 1

    set_language(type("L", (), {"language": "Sanskrit", "code": "sa", "pronouns": None})())
    try:
        toks = [s for s, _, p in tokenise("ā*rya*satyānāṃ duḥkha*n*i*r*odhagāminī tīvra*ccha*ndo *sa*tyasūtraṃ i*ti*")]
        assert toks == ["āryasatyānāṃ", "duḥkhanirodhagāminī", "tīvracchando", "satyasūtraṃ", "iti"]
    finally:
        set_language(type("L", (), {"language": "Pāli", "code": "pi", "pronouns": None})())

    tr = "May there be protection. ... Hail."
    assert format_mantra("9 rakṣaṃ bhavatu // + + + syasya svāhā //", tr) == tr


def test_punctuation_omitted_from_interlinear_and_sma_skipped():
    from kavi.dpd import Headword
    from kavi.interlinear import Token
    from kavi.language import set_language
    from kavi.pipeline import Unit, unrendered
    from kavi.segment import Block

    p_na = Parse("ind", "na")
    p_vij = Parse("noun", "vijñāna", gender="nt", case="nom", number="sg")
    p_cak = Parse("noun", "cakṣus", gender="nt", case="nom", number="sg")
    u = Unit(
        block=Block(kind="para", lines=["na vijñānaṃ, na cakṣuḥ"]),
        number="4.1",
        source="na vijñānaṃ, na cakṣuḥ",
        tokens=[
            Token(surface="na", key="na", candidates=[p_na], chosen=p_na, gloss="no"),
            Token(surface="vijñānaṃ", key="vijñāna", candidates=[p_vij], chosen=p_vij, gloss="consciousness"),
            Token(surface=",", key=",", punct=True),
            Token(surface="na", key="na", candidates=[p_na], chosen=p_na, gloss="no"),
            Token(surface="cakṣuḥ", key="cakṣus", candidates=[p_cak], chosen=p_cak, gloss="eye"),
        ],
    )
    assert u.analysis_line() == "⏏️(na) 🚻⨀①(vijñāna) ⏏️(na) 🚻⨀①(cakṣus)"
    assert u.gloss_line() == "no | consciousness | no | eye"

    set_language(type("L", (), {"language": "Sanskrit", "code": "sa", "pronouns": None})())
    try:
        h_sma = Headword(1, "sma", "sma", "ind", "", "past", "", "", "", "", "", "", "")
        p_sma = Parse("ind", "sma", headword=h_sma)
        sma_tok = Token(surface="sma", key="sma", candidates=[p_sma], chosen=p_sma, gloss="(past)")
        assert unrendered("beheld", [sma_tok]) == []
    finally:
        set_language(type("L", (), {"language": "Pāli", "code": "pi", "pronouns": None})())
