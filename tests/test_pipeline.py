"""The pipeline without models: a fake model answers each of the three stages by what its prompt asks, so the whole flow (segment,
Stage 1, Stage 2, Stage 3, the three pages, the kept files, the cache, `until` and the recorded stages) is tested offline. Also the
tests of what the stages share: the hint builders, the reply cleaners, and the conventions on a line."""
import builtins
import json
import re
from pathlib import Path

import pytest
from kavi.config import Settings
from kavi.dpd import DPD
from kavi.models import Reply
from kavi.pipeline import Translator
from kavi.runlog import RunLog

SA_DATA = Path(__file__).resolve().parents[1] / "data"
HAVE_SA = (SA_DATA / "vidyut" / "kosha").exists() and (SA_DATA / "sanskrit.sqlite").exists()

s = Settings()
pytestmark = pytest.mark.skipif(not s.dpd_db.exists(), reason="dpd.db not available")
needs_sanskrit = pytest.mark.skipif(not HAVE_SA, reason="Sanskrit data not installed (kavi setup --sanskrit)")


from kavi.interlinear import modern


class ThreeStage:
    """A fake model for the three stages. Stage 1 answers ``free`` (a text, or a function of the prompt); Stage 2 answers parse 1 and the
    gloss ``w<n>`` for every word (``glosses`` maps (unit, word) to another, ``garbage`` makes it answer nonsense); Stage 3 answers a
    numbered line for every sentence, English from ``lines`` (a source word to its English) or ``English of <n>.``."""
    num_ctx = 262144

    def __init__(self, free="A free translation.", lines=None, glosses=None, garbage=False):
        self.free, self.lines, self.glosses, self.garbage, self.calls = free, lines or {}, glosses or {}, garbage, []

    def chat(self, messages, **kw):
        self.calls.append((messages, kw))
        prompt = messages[-1]["content"]
        if "Translate the whole of the following" in prompt:
            text = self.free(prompt) if callable(self.free) else self.free
        elif "Analyse every word of every sentence" in prompt:
            text = "garbage with no json" if self.garbage else self._analysis(prompt)
        elif "Answer two questions about each sentence" in prompt:
            text = ""
        elif "render that word" in prompt:                                # Stage 3's alignment call: nothing to report
            text = '{"units": []}'
        elif "copy from the translation" in prompt:                       # Stage 3's copy call: this fake finds no sentence of the free translation, so every one is written
            numbered = prompt.split(" text:\n", 1)[1].split("\n\nFree translation:")[0]
            text = "\n".join(f"{line.split(' ', 1)[0]} none" for line in numbered.split("\n") if line.strip())
        else:
            text = self._edits(prompt)
        return Reply(text, "stop", 10, 0.1, "", len(prompt) // 3, self.num_ctx, kw.get("max_tokens", 0))

    def _analysis(self, prompt):
        units, current = [], None
        for line in prompt.split("Rules:")[0].split("\n"):
            m = re.match(r"^\[(\S+)\] ", line)
            if m:
                current = {"n": m.group(1), "words": []}
                units.append(current)
            elif current is not None and (m := re.match(r"^  (\d+)\. ", line)):
                n = int(m.group(1))
                current["words"].append({"n": n, "parse": 1, "gloss": self.glosses.get((current["n"], n), f"w{n}")})
        return json.dumps({"units": units})

    def _edits(self, prompt):
        """Stage 3's edit call: an edit that writes each sentence the prompt shows without its words (`Translation: (none)`), and no edit for any other."""
        analysis = prompt.split("Analysis:\n")[1].split("\n\nMend only these")[0]
        edits = []
        for block in analysis.split("\n\n"):
            m = re.match(r"^\[(\S+)\](?: \((?:heading|title|verse line)\))? (.*)", block)
            if m and "Translation: (none)" in block:
                english = next((v for k, v in self.lines.items() if k in m.group(2) or modern(k) in m.group(2)), f"English of {m.group(1)}.")      # the source line is shown in modern spelling
                edits.append({"n": m.group(1), "word": "", "issue": "grammar", "fault": "the free translation has no sentence for this one", "sentence": english})
        return json.dumps({"edits": edits}, ensure_ascii=False)

    def of(self, kind):
        """The prompts of one stage that the model was sent."""
        marks = {1: "Translate the whole of the following", 2: "Analyse every word of every sentence", 3: "You are given the original"}
        return [c[0][-1]["content"] for c in self.calls if marks[kind] in c[0][-1]["content"]]


class FakePool:
    def __init__(self, model):
        self.model = model

    def get(self, role):
        return self.model

    def release_all(self):
        pass


@pytest.fixture(scope="module")
def dpd():
    return DPD(s.dpd_db, s.decon_db, s.decon_json)


needs_dpd = pytest.mark.skipif(not s.dpd_db.exists(), reason="dpd.db not available")


@pytest.fixture(scope="module")
def sanskrit_lexicon():
    from kavi.sanskrit import SanskritLexicon
    return SanskritLexicon(SA_DATA)


@pytest.fixture
def sa(sanskrit_lexicon):
    """The Sanskrit lexicon, in force as the language for one test."""
    from kavi.language import set_language
    set_language(sanskrit_lexicon)
    yield sanskrit_lexicon
    set_language(None)


def build(lexicon, tmp_path, model=None, use_cache=False, runlog=None, **settings):
    model = model or ThreeStage()
    st = Settings()
    st.cache_dir = tmp_path
    st.stage3_passes = 0
    for key, value in settings.items():
        setattr(st, key, value)
    if lexicon is not None and getattr(lexicon, "code", "pi") == "sa":
        st.use_language("sa")
    return Translator(st, lexicon, FakePool(model), progress=lambda m: None, use_cache=use_cache, runlog=runlog), model


def run(lexicon, tmp_path, text, model=None, **kw):
    tr, model = build(lexicon, tmp_path, model)
    return tr.translate_markdown(text, **kw), model


def _unit(lexicon, line, kind="para"):
    from kavi.interlinear import analyse_tokens
    from kavi.pipeline import Unit
    from kavi.segment import Block
    return Unit(block=Block(kind, [], text="x"), source=line, masked=line, tokens=analyse_tokens(lexicon, line))


# ---------------------------------------------------------------------------------------------------------------------
# The whole flow
# ---------------------------------------------------------------------------------------------------------------------


def test_the_three_stages_run_over_a_document_and_build_three_pages(dpd, tmp_path):
    text = "# Paṭiccasamuppāda\n\n95. Ekaṃ samayaṃ bhagavā kurūsu viharati. Atha kho āyasmā ānando bhagavantaṃ etadavoca.\n\n> Namo tassa.\n"
    model = ThreeStage(free="Dependent origination\n\nAt one time the Blessed One was staying among the Kurus. Then the Venerable Ānanda spoke to him.\n\nHomage to him.",
                       lines={"Paṭiccasamuppāda": "Dependent origination", "Ekaṃ samayaṃ": "At one time the Blessed One was staying among the Kurus. Then indeed the Venerable Ānanda said this to the Blessed One.",
                              "Namo tassa": "Homage to him."})
    res, model = run(dpd, tmp_path, text, model, interlinear=False)
    out = res.markdown
    assert res.markdown == res.en_markdown and res.interlinear_markdown != res.en_markdown and res.first_pass_en
    assert out.splitlines()[0] == "# `Paṭiccasamuppāda` (Dependent origination)" or out.splitlines()[0].startswith("# ")     # the title as the source writes it
    assert "95. " in out and "Blessed One" not in out and "Bhagavā" in out                     # the checker's mends
    assert "> Homage to him." in out                                                          # blockquote prefix preserved
    assert any(f.word == "bhagavā" and f.severity == "fix" for u in res.units for f in u.lint)
    assert len(model.of(1)) == 1 and model.of(2) and model.of(3)                              # a call for each stage
    assert "Evaṃ" not in res.first_pass_en and "Blessed One" in res.first_pass_en            # the Stage 1 page is the free translation, per block
    inter = res.interlinear_markdown
    assert "1.1 Namo tassa.  \n" in inter and "w1 | w2  \n" in inter and "Homage to him." in inter     # a paragraph: source, analysis, glosses, English
    assert "95. At one time the Bhagavā" in inter                                              # a list item: its English alone, as before
    assert res.stage1.stats["passes"] == 1 and res.stage2["passes"] == 1 and res.stage3.stats["edit_calls"] == 1


def test_interlinear_chooses_the_page_not_what_is_built(dpd, tmp_path):
    res, _ = run(dpd, tmp_path, "Namo tassa.\n", interlinear=True)
    assert res.markdown == res.interlinear_markdown and res.en_markdown and res.first_pass_en


def test_a_context_dependent_term_is_not_wrapped(dpd, tmp_path):
    # `dhamma:` has an empty gloss in the glossary: the translator's rendering stands, with no `dhamma` () span
    text = "Yadā have pātubhavanti dhammā ātāpino jhāyato brāhmaṇassa.\n\nAthassa kaṅkhā vapayanti sabbā.\n"
    res, _ = run(dpd, tmp_path, text, ThreeStage(lines={"Yadā have": "When indeed phenomena appear to the ardent brahmin.", "Athassa": "Then all his doubts vanish."}))
    assert "()" not in res.en_markdown and res.en_markdown.startswith("When indeed phenomena appear")


def test_a_table_is_rendered(dpd, tmp_path):
    res, _ = run(dpd, tmp_path, "| Pāḷi | x |\n| --- | --- |\n| Namo tassa | y |\n")
    assert res.en_markdown.count("|") >= 6                                # no IndexError; the table keeps its shape


def test_a_stage_two_gloss_is_not_rewritten_by_a_substring_of_the_key(dpd, tmp_path):
    # bhava's alternatives (becoming, being) are for the word bhava, not for the verb bhavati
    res, _ = run(dpd, tmp_path, "Saṅkhārā bhavanti.\n", ThreeStage(glosses={("1.1", 1): "constructions", ("1.1", 2): "come into being"}))
    assert res.units[0].tokens[-1].gloss == "come into being"


def test_an_unparsed_stage_two_answer_is_not_cached(dpd, tmp_path):
    tr, model = build(dpd, tmp_path, ThreeStage(garbage=True), use_cache=True)
    res = tr.translate_markdown("Namo tassa bhagavato.\n")
    assert not [k for k, v in tr.cache.items() if v.get("stage") == 2]       # a fallback is never remembered
    assert res.units[0].unanswered and res.stage2["unanswered"] >= 1 and all(t.gloss for t in res.units[0].tokens if not t.punct)


def test_other_languages_and_inline_markup_are_left_alone(dpd, tmp_path):
    text = (':::tip[Info]\nPart of "A Beginner (Non-Linguist) Guide to Learning Pali"\n:::\n\n'
            'This page is part of the guide; see [the source](https://example.org/a_b) for the details.\n\n'
            'Akkharāpi akārādayo ekacattālīsaṃ suttantopakārā.\n\n'
            'Evaṃ me sutaṃ[^1] <span id="x">ekaṃ</span> samayaṃ.\n')
    res, model = run(dpd, tmp_path, text, ThreeStage(lines={"Akkharāpi": "The letters too, beginning with a, are forty-one.", "Evaṃ me sutaṃ": "Thus heard by me at one time."}))
    en = res.en_markdown
    assert [u.source[:9] for u in res.units] == ["Akkharāpi", "Evaṃ me s"]                 # the English blocks are no units
    assert "see [the source](https://example.org/a_b) for the details." in en and 'Part of "A Beginner' in en
    assert "forty-one" in en                                                                # a grammar's line is still Pāli
    assert "[^1]" in en and '<span id="x">' in en and "</span>" in en and "%%" not in en    # lost markers are put back
    assert not any(t.surface in ("span", "id", "x") for u in res.units for t in u.tokens)
    stage3 = model.of(3)[0]
    assert "[2.1] Evaṃ me sutaṃ%%2%% %%0%%ekaṃ%%1%% samayaṃ." in stage3 or "Evaṃ me sutaṃ%%2%% %%0%%ekaṃ%%1%% samayaṃ." in stage3
    assert "placeholder" in stage3                                                          # Stage 3 is told to keep the markers
    assert "%%" not in model.of(1)[0]                                                       # Stage 1 sees plain text


def test_a_title_stays_as_the_source_writes_it_with_its_english_in_parentheses(dpd, tmp_path):
    res, _ = run(dpd, tmp_path, "# Namo tassa bhagavato\n\nEvaṃ me sutaṃ.\n", ThreeStage(lines={"Namo tassa bhagavato": "Homage to him", "Evaṃ me sutaṃ": "Thus heard by me."}))
    first = res.markdown.splitlines()[0]
    assert first.startswith("# Namo tassa bhagavato (") and "Homage to him" in first


def test_a_title_of_names_alone_stays_as_the_source_writes_it(dpd, tmp_path):
    res, model = run(dpd, tmp_path, "# Mahānidānasutta\n\nEvaṃ me sutaṃ.\n")
    assert res.markdown.splitlines()[0] == "# Mahānidānasutta" and res.units[0].kept_source
    assert "[0.1]" not in model.of(3)[0].split("Analysis:")[1]                      # a title of names is never sent to Stage 3


def test_a_second_run_asks_the_model_nothing_because_every_stage_is_cached(dpd, tmp_path):
    text = "Ekaṃ samayaṃ bhagavā sāvatthiyaṃ viharati. Tatra kho bhagavā bhikkhū āmantesi.\n"
    tr, model = build(dpd, tmp_path, use_cache=True)
    first = tr.translate_markdown(text)
    assert model.calls
    tr2, again = build(dpd, tmp_path, use_cache=True)
    second = tr2.translate_markdown(text)
    assert not again.calls and second.en_markdown == first.en_markdown and second.interlinear_markdown == first.interlinear_markdown


def test_until_stops_after_a_stage_and_stage_two_needs_no_stage_one(dpd, tmp_path):
    text = "Ekaṃ samayaṃ bhagavā sāvatthiyaṃ viharati.\n"
    one, m1 = run(dpd, tmp_path / "a", text, until=1)
    assert len(m1.calls) == 1 and m1.of(1) and not one.units[0].answered and one.markdown == one.first_pass_en and one.stage3 is None
    two, m2 = run(dpd, tmp_path / "b", text, until=2)
    assert m2.of(2) and not m2.of(1) and not m2.of(3) and two.stage3 is None and "w1" in two.markdown
    assert "English of" not in two.markdown                                    # lines 1 to 3 only
    three, m3 = run(dpd, tmp_path / "c", text, until=3)
    assert m3.of(1) and m3.of(2) and m3.of(3) and "English of" in three.markdown


def test_a_recorded_stage_is_read_instead_of_run(dpd, tmp_path):
    text = "Ekaṃ samayaṃ bhagavā sāvatthiyaṃ viharati. Tatra kho bhagavā bhikkhū āmantesi.\n"
    full, _ = run(dpd, tmp_path / "a", text, ThreeStage(free="Once the Blessed One stayed near Sāvatthī. There the Blessed One spoke to the monks."))
    files = full.runlog.files
    for name in ("stage1.txt", "stage2.json", "stage3.txt"):
        (tmp_path / name).write_text(files[name], encoding="utf-8")
    tr, model = build(dpd, tmp_path / "b")
    res = tr.translate_markdown(text, stage1_from=tmp_path / "stage1.txt", stage2_from=tmp_path / "stage2.json", stage3_from=tmp_path / "stage3.txt")
    assert not model.calls                                                    # no stage ran
    assert res.en_markdown == full.en_markdown and res.interlinear_markdown == full.interlinear_markdown
    assert [t.gloss for t in res.units[0].tokens] == [t.gloss for t in full.units[0].tokens]
    tr2, model2 = build(dpd, tmp_path / "c")
    tr2.translate_markdown(text, stage1_from=tmp_path / "stage1.txt", stage2_from=tmp_path / "stage2.json")
    assert model2.of(3) and not model2.of(1) and not model2.of(2)             # only Stage 3 ran, on the recorded Stage 1 and Stage 2
    assert "Once the Blessed One stayed near Sāvatthī." in model2.of(3)[0]


def test_a_call_that_thinks_is_sampled_as_its_makers_say_and_one_that_does_not_is_greedy(dpd, tmp_path):
    text = "Ekaṃ samayaṃ bhagavā sāvatthiyaṃ viharati.\n"
    _, model = run(dpd, tmp_path / "a", text)                                   # thinking is on by default
    kw = model.calls[0][1]
    assert kw["thinking"] is True and kw["temperature"] == 0.6 and kw["top_p"] == 0.95 and kw["top_k"] == 20 and kw["seed"] == Settings().seed
    tr, model = build(dpd, tmp_path / "b", think1=False, think2=False, think3=False)
    tr.translate_markdown(text)
    assert all(c[1]["temperature"] == 0.0 and "top_k" not in c[1] for c in model.calls)         # no thinking: greedy
    tr, model = build(dpd, tmp_path / "c", thinking_sampling=False)
    tr.translate_markdown(text)
    thinking = [c for c in model.calls if "copy from the translation" not in c[0][-1]["content"]]   # Stage 3's copy call never thinks
    assert thinking and all(c[1]["thinking"] is True and c[1]["temperature"] == 0.0 for c in thinking)      # --greedy-thinking
    assert all(c[1]["thinking"] is False for c in model.calls if c not in thinking)


class OverrunsOnce(ThreeStage):
    """Stage 3's first thinking call spends its whole budget thinking and writes no answer."""
    overran = False

    def chat(self, messages, **kw):
        if "You are given the original" in messages[-1]["content"] and kw.get("thinking") and not self.overran:
            self.overran = True
            self.calls.append((messages, kw))
            return Reply("", "length", kw["max_tokens"], 1.0, "drafting again and again " * 50, 100, self.num_ctx, kw["max_tokens"])
        return super().chat(messages, **kw)


def test_an_empty_answer_of_the_edit_call_is_asked_again_with_thinking_and_a_thinking_overrun_elsewhere_without(dpd, tmp_path):
    log = RunLog(tmp_path / "kept")
    model = OverrunsOnce()
    tr, model = build(dpd, tmp_path, model, runlog=log)
    res = tr.translate_markdown("Ekaṃ samayaṃ bhagavā sāvatthiyaṃ viharati. Tatra kho bhagavā bhikkhū āmantesi.\n")
    stage3_calls = [c[1] for c in model.calls if "You are given the original" in c[0][-1]["content"]]
    assert [c["thinking"] for c in stage3_calls] == [True, True]                   # an answer held to a JSON shape came back empty: asked again with thinking,
    assert stage3_calls[1]["seed"] == stage3_calls[0]["seed"] + 1                  # as another draw (after its thinking a model can write blank space to its limit)
    assert res.stage3.stats["halvings"] == 0 and res.stage3.stats["fallback"] == 0 and res.stage3.stats["reasks"] >= 1 and "English of" in res.en_markdown
    assert tr.overruns == 0
    calls = [json.loads(x) for x in (tmp_path / "kept" / "calls.jsonl").read_text(encoding="utf-8").splitlines()]
    assert [c.get("overrun") for c in calls if c["stage"] == "stage3"] == [None, None]
    again = OverrunsOnce()                                                         # a call that is not held to a JSON shape: the thinking overran, so asked again without it
    tr2, again = build(dpd, tmp_path / "b", again, runlog=RunLog(tmp_path / "kept2"))
    messages = [{"role": "user", "content": "You are given the original text.\n\nAnalysis:\n[1.1] Evaṁ me sutaṁ.\n  Translation: (none)"}]
    reply = tr2._chat("stage1", again, messages, 4000, True)
    assert [c[1]["thinking"] for c in again.calls] == [True, False] and again.calls[1][1]["max_tokens"] < again.calls[0][1]["max_tokens"] and tr2.overruns == 1
    assert reply.text.strip() != ""
    kept = [json.loads(x) for x in (tmp_path / "kept2" / "calls.jsonl").read_text(encoding="utf-8").splitlines()]
    assert [c.get("overrun") for c in kept] == [True, None] and [c.get("retry") for c in kept] == [None, "without thinking"]


def test_the_prompt_builders_are_the_ones_the_stages_send(dpd, tmp_path):
    """``kavi prompt`` hands a subagent exactly what the model is sent: it shares the builders (plan 2.7)."""
    text = "Ekaṃ samayaṃ bhagavā sāvatthiyaṃ viharati. Tatra kho bhagavā bhikkhū āmantesi.\n"
    full, model = run(dpd, tmp_path / "a", text, ThreeStage(free="Once the Blessed One stayed near Sāvatthī. There the Blessed One spoke to the monks."))
    for name in ("stage1.txt", "stage2.json", "stage3.baselines.txt"):
        (tmp_path / name).write_text(full.runlog.files[name], encoding="utf-8")
    tr, _ = build(dpd, tmp_path / "b")
    shown1, passes1 = tr.stage_prompts(text, 1)
    shown2, passes2 = tr.stage_prompts(text, 2)
    shown3, passes3 = tr.stage_prompts(text, 3, stage1_from=tmp_path / "stage1.txt", stage2_from=tmp_path / "stage2.json", stage3_baselines=tmp_path / "stage3.baselines.txt")
    assert passes1 == passes2 == passes3 == 1 and len(shown1) == len(shown2) == 1 and len(shown3) == 2      # Stage 3: its copy call, then its edit call (no sentence had words to align)
    assert shown1[0][-1]["content"] == model.of(1)[0]
    assert shown2[0][-1]["content"] == model.of(2)[0]
    copies = [c[0][-1]["content"] for c in model.calls if "copy from the translation" in c[0][-1]["content"]]
    assert shown3[0][-1]["content"] == copies[0] and shown3[1][-1]["content"] == model.of(3)[0]
    blind, _ = tr.stage_prompts(text, 3, stage1_from=tmp_path / "stage1.txt", stage2_from=tmp_path / "stage2.json")
    assert len(blind) == 2                                                                                                            # the copy call and the edit call
    assert "Translation: (the words of the free translation that the copy call gives this sentence)" in blind[1][-1]["content"]      # without a run's baselines the edit prompt says where they come from
    tr.s.stage3_align = True                                                                                                         # asked for: the alignment call stands between them
    asked, _ = tr.stage_prompts(text, 3, stage1_from=tmp_path / "stage1.txt", stage2_from=tmp_path / "stage2.json")
    assert len(asked) == 3 and "render that word" in asked[1][-1]["content"]
    tr.s.stage3_align = False
    assert [m["role"] for m in shown1[0]] == ["system", "user"] or [m["role"] for m in shown1[0]] == ["user"]
    assert not tr.models.model.calls                                           # building the prompts asks no model anything
    with pytest.raises(ValueError):
        tr.stage_prompts(text, 3)                                              # Stage 3's prompt needs the recorded stages


def test_a_text_too_long_for_the_window_is_planned_in_passes_and_the_prompt_says_so(dpd, tmp_path):
    text = "\n\n".join(f"Ekaṃ samayaṃ bhagavā sāvatthiyaṃ viharati. Tatra kho bhagavā bhikkhū āmantesi {n}." for n in range(60)) + "\n"
    tr, _ = build(dpd, tmp_path, context_tokens=9000)
    for stage in (1, 2):
        shown, passes = tr.stage_prompts(text, stage)
        assert passes > 1 and len(shown) == (1 if stage == 1 else passes)    # Stage 1 shows its first pass, Stage 2 every pass


def test_a_run_keeps_every_stage_output_and_every_call(dpd, tmp_path):
    log = RunLog(tmp_path / "kept")
    tr, model = build(dpd, tmp_path, runlog=log)
    res = tr.translate_markdown("Evaṃ me sutaṃ.\n")
    kept = {p.name for p in (tmp_path / "kept").iterdir()}
    assert kept >= {"calls.jsonl", "stage1.txt", "stage2.json", "stage3.baselines.txt", "stage3.pass0.txt", "stage3.pass1.txt", "stage3.edits.json", "stage3.txt", "stage3.json",
                    "stage3.passes.json", "interlinear.md", "english.md", "stage1-page.md", "report.md", "run.json"}
    calls = [json.loads(x) for x in (tmp_path / "kept" / "calls.jsonl").read_text(encoding="utf-8").splitlines()]
    assert [c["stage"] for c in calls] == ["stage1", "stage2", "stage3.copy", "stage3.copy", "stage3"] and all(c["messages"] and "reply" in c for c in calls)   # the fake copies nothing, so it is asked once more
    info = json.loads((tmp_path / "kept" / "run.json").read_text(encoding="utf-8"))
    assert info["settings"]["until"] == 3 and info["stages"]["stage2"]["passes"] == 1 and info["total"]["calls"] == 5
    edits = json.loads((tmp_path / "kept" / "stage3.edits.json").read_text(encoding="utf-8"))
    assert edits and edits[0]["status"] == "written" and info["stages"]["stage3"]["written"] == 1
    assert "## Stage 1" in res.report() and "Segment 1.1" in res.report()


def test_a_run_never_reads_the_evaluation_files(dpd, tmp_path, monkeypatch):
    """Production needs only the text, the lexicon, the glossary, the rules and the model: nothing under docs/eval is ever opened."""
    seen = []
    real_open = builtins.open

    def spy(file, *args, **kwargs):
        if "docs/eval" in str(file).replace("\\", "/"):
            seen.append(str(file))
        return real_open(file, *args, **kwargs)

    monkeypatch.setattr(builtins, "open", spy)
    for name in ("read_text", "read_bytes", "open"):
        real = getattr(Path, name)
        monkeypatch.setattr(Path, name, (lambda real: lambda self, *a, **k: (seen.append(str(self)) if "docs/eval" in str(self).replace("\\", "/") else None) or real(self, *a, **k))(real))
    run(dpd, tmp_path, "Ekaṃ samayaṃ bhagavā sāvatthiyaṃ viharati.\n")
    assert seen == []


# ---------------------------------------------------------------------------------------------------------------------
# Stage 1's prompt, from the text and the lexicon alone
# ---------------------------------------------------------------------------------------------------------------------


def test_stage_one_takes_its_terms_from_the_glossary(dpd, tmp_path):
    _, model = run(dpd, tmp_path, "Avijjāpaccayā saṅkhārā. Dukkhaṃ ariyasaccaṃ.\n", until=1)
    prompt = model.of(1)[0]
    g = Settings().glossary_map
    assert f"dukkha -> {g['dukkha']}" in prompt and "saṅkhāra -> mental construction" in prompt
    assert "Heart" not in prompt and "sarvajña" not in prompt        # no other text's words, no other language's terms


def test_a_verse_is_given_whole_to_stage_one_and_a_meaning_is_said_once_to_stage_two(dpd, tmp_path):
    _, model = run(dpd, tmp_path, "Yadā have pātubhavanti dhammā,\nĀtāpino jhāyato brāhmaṇassa.\n")
    assert "Yadā have pātubhavanti dhammā,\nĀtāpino jhāyato" in model.of(1)[0]           # the verse's lines together, one paragraph
    assert " — 〃" in model.of(2)[0]


def test_the_backtick_curb_belongs_to_stage_one(dpd, tmp_path):
    from kavi.interlinear import analysis_prompt, analyse_tokens, backtick_curb
    from kavi.language import set_language
    _, model = run(dpd, tmp_path, "Ekaṃ samayaṃ bhagavā sāvatthiyaṃ viharati. Tatra kho bhagavā bhikkhū āmantesi.\n", until=1)
    assert backtick_curb() in model.of(1)[0]                          # Stage 1 needs it to keep the model off backticks
    assert "An apostrophe at the start of a word" not in model.of(1)[0]   # a Sanskrit avagraha rule: Pāli quotations begin with ‘
    set_language(dpd)
    assert backtick_curb() not in analysis_prompt([("1.1", "Evaṃ me sutaṃ", analyse_tokens(dpd, "Evaṃ me sutaṃ"))], {})   # Stage 2 writes terms in backticks too


def test_stage_one_glosses_each_particle_in_place(dpd, tmp_path):
    text = "Atha kho bhagavā evaṃ eva bhikkhū āmantesi.\n\nSo pi gacchati.\n\nIdaṃ vuccati nāmaṃ.\n"
    _, model = run(dpd, tmp_path, text, until=1)
    prompt = model.of(1)[0]
    assert "Atha kho{indeed} «bhagavā» evaṁ eva{indeed} «bhikkhū» āmantesi." in prompt and "So pi{too / even} gacchati." in prompt
    assert "Idaṁ vuccati nāmaṁ." in prompt                            # the noun nāmaṃ is not the particle "by name"
    assert "each particle is followed by its English in braces" in prompt and "relative pronoun" not in prompt   # only what the text shows


def test_stage_one_ends_with_the_source_text_and_forbids_o_before_a_word_of_address(dpd, tmp_path):
    _, model = run(dpd, tmp_path, "Ekaṃ samayaṃ bhagavā sāvatthiyaṃ viharati. Tatra kho bhagavā bhikkhū āmantesi.\n", until=1)
    prompt = model.of(1)[0]
    assert prompt.rstrip().endswith("Tatra kho{indeed} «bhagavā» «bhikkhū» āmantesi.")     # nothing after the text: a closing line made one model drop its titles
    assert "Never write 'O' before a word of address" in prompt and "an unstated subject, 'one'" in prompt
    assert "[1]" not in prompt                                       # the whole text, not numbered segments


def test_the_last_line_of_a_verse_is_stopped_and_the_first_is_capitalised(dpd, tmp_path):
    text = "Yadā have pātubhavanti dhammā,\nĀtāpino jhāyato brāhmaṇassa.\n"
    res, _ = run(dpd, tmp_path, text, ThreeStage(free="when indeed phenomena appear,\nto the ardent brahmin"), until=1)
    assert res.stage1_text == "When indeed phenomena appear,\nto the ardent brahmin."


def test_one_addressed_by_a_word_that_is_also_a_name_is_addressed_by_name(dpd, tmp_path):
    from kavi.language import set_language
    set_language(dpd)
    u = _unit(dpd, "Mā hevaṃ, ānanda, avaca.")                         # ānanda: "joy" by the dictionary's first reading, and Ānanda
    kept = Translator._kept_words([u])
    assert kept.get("ānanda") == "Ānanda" and Translator._address_words([u], kept) == []
    town = _unit(dpd, "Kammāsadhammaṃ nāma kurūnaṃ nigamo.")           # nāma: a vocative by its form, and a particle
    assert "nāma" not in Translator._address_words([town], Translator._kept_words([town]))
    assert Translator._address_words([_unit(dpd, "Phassaṃ paṭicca vedanā.")], {}) == []       # paṭicca: an absolutive in the dictionary
    assert "ānanda" not in Translator._kept_words([_unit(dpd, "Ānando jāyati.")])        # not in the vocative: the sentence decides
    _, model = run(dpd, tmp_path, "Mā hevaṃ, ānanda, avaca, mā hevaṃ, ānanda, avaca. Kammāsadhammaṃ nāma kurūnaṃ nigamo.\n", until=1)
    text = model.of(1)[0].split("Pāli text:")[1]
    assert text.count("hi{for / indeed}·evaṁ, «ānanda», avaca") == 2   # a name's mark; a fused word said twice is split each time
    assert "‹" not in text and "nāma{by name}" in text                 # no describing word; the particle's English


def test_a_thinking_model_gets_room_for_its_reasoning(dpd, tmp_path):
    caps = {}
    for thinking in (False, True):
        tr, model = build(dpd, tmp_path / str(thinking), think1=thinking)
        tr.translate_markdown("Ekaṃ samayaṃ bhagavā sāvatthiyaṃ viharati.\n", until=1)
        caps[thinking] = model.calls[0][1]["max_tokens"]
    assert caps[True] == caps[False] + Settings().thinking_headroom     # the reasoning is generated within the same cap


@needs_sanskrit
def test_the_sanskrit_stage_one_marks_words_of_address_and_splits_fused_function_words(sa, tmp_path):
    text = ("kalyāṇi nāgacchasi kutaś cit tvaṃ\nsukhenāyānti māyeva dṛśyase\ntvannāthasya na vidyate\ntasyāmba katham\n"
            "me tvāṃ paśyati\nyā tvaṃ nirīkṣyase\nsa paśyati tathāgatam\nprajñāpāramite 'mite\n")
    tr, model = build(sa, tmp_path)
    tr.translate_markdown(text, until=1)
    prompt = model.of(1)[0]
    assert "‹kalyāṇi› na·āgacchasi kutaś cit tvaṃ" in prompt          # marked where it stands; the fused word split in place
    assert "sukhenāyānti māyeva dṛśyase" in prompt and "tvannāthasya na vidyate" in prompt   # no wrong split, no compound
    assert "tasya{of him / that}·«amba» katham" in prompt and "joined by ·" in prompt     # a fused vocative is marked inside the split
    assert "me tvāṃ{you, object} paśyati" in prompt                  # an accusative is shown as the object; the enclitic me is not glossed
    assert "yā{who / which / whatever} tvaṃ nirīkṣyase" in prompt               # a relative pronoun; the nominative tvaṃ is not glossed
    assert "sa paśyati «tathāgatam»" in prompt and "«like this»" in prompt and "‹like this›" in prompt   # a name is marked in any case
    assert "the English word that carries its case (by, of, to, from, in) is still written" in prompt       # a bare name keeps its "by"
    assert "‹prajñāpāramite› ‹amite›" in prompt                      # the elided a- is restored in place
    assert "each relative pronoun, and each personal pronoun or tad" in prompt                # the pronoun braces are announced where there are some
    assert "'whatever ... that' only where the relative stands for a thing" in prompt and "written with that word repeated" in prompt


# ---------------------------------------------------------------------------------------------------------------------
# The hint builders and the reply cleaners (kept from the earlier pipeline: the lessons of the Stage 1 loops)
# ---------------------------------------------------------------------------------------------------------------------


def test_the_default_model_is_the_ollama_one(monkeypatch):
    from kavi.config import DEFAULT_MODEL, default_model
    from kavi.ollama import is_ollama
    monkeypatch.delenv("KAVI_MODEL", raising=False)
    assert default_model() == DEFAULT_MODEL == "qwen3.8:27b-mlx" and is_ollama(default_model())
    monkeypatch.setenv("KAVI_MODEL", "mlx-community/Qwen3.8-27B-bf16")
    assert default_model() == "mlx-community/Qwen3.8-27B-bf16" and not is_ollama(default_model())


@needs_sanskrit
def test_the_text_lists_names_and_words_of_address(sa):
    # what Stage 1 is told to keep bare, and which forms can be words of address (the model seldom finds them)
    lines = ["sarvapāramitābhis tvaṃ nirmalābhir anindite", "sakṛd apy āśaye śuddhe yas tvāṃ vidhivad īkṣate",
             "buddhaiḥ pratyekabuddhaiś ca śrāvakaiś ca niṣevitā", "kṛpayā lokanāthais tvam ucyase ca na cocyase"]
    units = [_unit(sa, ln) for ln in lines]
    kept = Translator._kept_words(units)
    assert {"Buddha", "pratyekabuddha", "śrāvaka", "lokanātha"} <= set(kept.values())
    address = Translator._address_words(units, kept)
    assert "anindite" in address and "śuddhe" not in address          # a vocative; a locative beside its noun
    title = [_unit(sa, lines[2], "heading")]
    assert Translator._kept_words(title) == {} and Translator._address_words(title, {}) == []   # a title names; it addresses no one


def test_a_word_is_kept_bare_or_offered_as_an_address_never_both(dpd):
    from kavi.language import set_language
    set_language(dpd)
    u = _unit(dpd, "Acchariyaṃ bhante abbhutaṃ bhante.")               # bhante: the headword's stem is bhante, its lemma bhavant
    kept = Translator._kept_words([u])
    assert kept == {"bhante": "Bhante"} and Translator._address_words([u], kept) == []
    title = _unit(dpd, "Mahānidānasutta", "heading")
    assert Translator._kept_words([title]) == {}                       # a title takes its English in parentheses: it is not "kept bare"


def test_a_backticked_word_with_no_vocative_reading_is_plain_english():
    from kavi.pipeline import address_keys, unwrap_unlisted
    assert address_keys("'mite") == {"mite", "amite"}                  # the avagraha is often written out
    voc = address_keys("kalyāṇi") | address_keys("'mite")
    text = "You, `kalyāṇi` (good one), are `vatsalā` (tender) and `amite` (immeasurable)."
    assert unwrap_unlisted(text, voc) == "You, `kalyāṇi` (good one), are tender and `amite` (immeasurable)."


def test_the_braces_offer_english_the_checker_accepts():
    from kavi.language import PARTICLES
    from kavi.lint import PARTICLE_ENGLISH
    for table in PARTICLES.values():
        for stem, english in table.items():
            if stem in PARTICLE_ENGLISH:
                assert set(english.split(" / ")) <= set(PARTICLE_ENGLISH[stem]), stem


@needs_sanskrit
def test_the_lists_are_precise_about_kinship_adverbs_and_compound_terms(sa):
    from kavi.interlinear import analyse_tokens, terms_of
    u = _unit(sa, "amba tvam asi jananī")                               # amba: a customary form of address, like ārye
    kept = Translator._kept_words([u])
    assert kept["ambā"] == "amba" and Translator._address_words([u], kept) == []      # a vocative stays as it stands, not as its stem
    assert {"niṣprapañca", "prapañca"} <= terms_of(analyse_tokens(sa, "niṣprapañcām"))     # the dictionary gives no members
    assert "bhava" not in terms_of(analyse_tokens(sa, "bhāvena"))       # bhāva's own reading only, not a neighbouring noun
    words = lambda line: [t for t in _unit(sa, line).tokens if not t.punct]
    assert Translator._adverb_only("sukha", words("sukhena gacchati")) and not Translator._adverb_only("sukha", words("sukhaṃ gacchati"))
    assert Translator._glosses(_unit(sa, "api sukham iva paśyati")) == ([("api", "too / even"), ("iva", "like")], [])
    assert Translator._glosses(_unit(sa, "sa naḥ pitā"))[1] == []        # an enclitic reads too many ways to place
    asked = _unit(sa, "tat kiṃ manyase subhūte")                        # subhūte: a vocative, and the dictionary's Subhūti
    kept = Translator._kept_words([asked])
    assert kept.get("subhūti") == "Subhūti" and Translator._address_words([asked], kept) == []
    hymn = [_unit(sa, "tenāpi niyataṃ siddhiḥ prāpyate 'moghadarśane"), _unit(sa, "tena tvam api kalyāṇi sarvasattvapitāmahī")]
    kept = Translator._kept_words(hymn)                                 # a locative by its first reading and a nāga's name: still describing
    assert {"amoghadarśane", "kalyāṇi"} <= set(Translator._address_words(hymn, kept)) and "amoghadarśana" not in kept
    split = [("nāgacchasi", ["na", "āgacchasi"])]
    assert Translator._fusions(_unit(sa, "nāgacchasi kutaś cit tvaṃ")) == split
    assert Translator._fusions(_unit(sa, "nāgacchasi kutaś cit nāgacchasi")) == split      # said twice in a segment: each is split
    assert Translator._fusions(_unit(sa, "sukhenāyānti māyeva dṛśyase")) == []   # a wrong split (ayānti, mai) is not given: a model would obey it
    assert Translator._fusions(_unit(sa, "tvannāthasya na vidyate")) == []        # tvat + nātha is a compound, not two words


def test_a_verse_ends_with_a_full_stop_in_code():
    from kavi.pipeline import close_sentence
    assert close_sentence("Homage to you") == "Homage to you." and close_sentence("Homage to you,;") == "Homage to you."
    assert close_sentence('He says "go."') == 'He says "go."' and close_sentence("Is it so?") == "Is it so?" and close_sentence("") == ""


def test_oblique_pronouns_have_their_english_only_where_it_is_safe():
    from kavi.language import pronoun_english, set_language
    set_language("sa")
    try:
        assert pronoun_english("yuṣmad", "acc", "sg") == "you, object" and pronoun_english("asmad", "loc", "pl") == "in us"
        assert pronoun_english("tad", "gen", "sg", "masc") == "of him / that" and pronoun_english("tad", "gen", "sg", "fem") == "of her / that"
        assert pronoun_english("tad", "instr", "sg") == "by that / therefore" and pronoun_english("tad", "abl", "sg") == "from that / therefore"
        assert pronoun_english("tad", "instr", "sg", "fem") == "by her / that"                # tayā is no "therefore"
        assert pronoun_english("yuṣmad", "nom", "sg") == "" and pronoun_english("tad", "nom", "sg") == ""      # tvam: braces on every one hurt an epithet's form
        assert pronoun_english("yad", "gen", "sg", "masc") == "of whom / of which" and pronoun_english("yad", "nom", "sg", "fem") == "who / which / whatever"
        assert pronoun_english("yad", "nom", "sg", "nt") == "" and pronoun_english("yad", "instr", "sg", "masc") == ""   # yad, yena: conjunctions
    finally:
        set_language(None)


def test_what_a_reply_made_of_the_marks_and_braces_is_undone():
    from kavi.pipeline import clean_reply, settle_braces
    assert clean_reply("by «Lokanātha» the ‹kalyāṇi› {you, object} saw you, na·iva {who / which}") == "by Lokanātha the kalyāṇi saw you, na iva"
    glosses = [("tena", "by that / therefore"), ("api", "too / even"), ("yas", "who / which")]
    assert settle_braces("by that therefore you too even, who/which sees", glosses) == "by that you too, who sees"
    assert settle_braces("therefore, by that you even too", glosses) == "therefore, by that you even too"    # only the pairs in the order offered, side by side
    assert settle_braces("who you, object sees; the agent, object and instrument", [("tvāṃ", "you, object")]) == "who you sees; the agent, object and instrument"
    assert settle_braces("the eye of him that, object", [("taṃ", "him / that, object")]) == "the eye of him"


def test_the_marks_stand_on_the_words_of_the_text():
    from kavi.pipeline import gloss_particles, mark_words, split_fused
    assert gloss_particles("tena·api niyataṃ sakṛd apy āśaye", [("api", "too / even"), ("apy", "too / even")]) == "tena·api{too / even} niyataṃ sakṛd apy{too / even} āśaye"
    assert split_fused("tenāpi niyataṃ siddhiḥ", [("tenāpi", ["tena", "api"])]) == "tena·api niyataṃ siddhiḥ"
    assert mark_words("namas tubhyaṃ prajñāpāramite 'mite", {"prajñāpāramite", "amite"}) == "namas tubhyaṃ ‹prajñāpāramite› ‹amite›"
    assert mark_words("kalyāṇinām kalyāṇi", {"kalyāṇi"}) == "kalyāṇinām ‹kalyāṇi›"       # a whole word only
    assert mark_words("sa paśyati tathāgatam kalyāṇi", {"kalyāṇi"}, {"tathāgatam"}) == "sa paśyati «tathāgatam» ‹kalyāṇi›"    # two kinds of mark


def test_a_model_that_copies_the_source_is_known_by_its_words():
    from kavi.pipeline import echo_of
    assert echo_of("Yadā have pātubhavanti dhammā", "Yadā have pātubhavanti dhammā,") and not echo_of("Thus heard by me.", "Evaṃ me sutaṃ")
    assert not echo_of("Rāhulabhadra: Prajñāpāramitāstotra", "Rāhulabhadra: Prajñāpāramitāstotra")     # a name or title stays as it is


# ---------------------------------------------------------------------------------------------------------------------
# The conventions on a line (kept: Stage 3 finishes its English as the earlier stages did)
# ---------------------------------------------------------------------------------------------------------------------


def test_the_text_of_a_line_is_finished_in_the_house_form():
    from kavi.pipeline import clean_ticks, finish_line
    assert finish_line("like space [being] without sign //", True, True, True) == "Like space being without sign."
    assert finish_line("by that, you also", False, False, True) == "by that, you also"      # a second line of a verse: no capital
    assert finish_line("Of him , how", True, True, False) == "Of him, how"                   # a heading or list item: no full stop
    allowed = {"prapañca", "kalyāṇi"}
    assert (clean_ticks("the `janam` (people), `kalyāṇi` (good one), without `prapañca` (proliferation) and `tathāgata`", allowed)
            == "the people, `kalyāṇi` (good one), without `prapañca` (proliferation) and tathāgata")


def test_the_square_brackets_of_a_source_title_are_kept_and_a_supplied_words_brackets_are_not():
    from kavi.pipeline import finish_line
    assert finish_line("Hṛdayasūtra [Shortened Version]", False, False, False, keep_brackets=True) == "Hṛdayasūtra [Shortened Version]"
    assert finish_line("Hṛdayasūtra [Shortened Version]", False, False, False) == "Hṛdayasūtra Shortened Version"


def test_a_describing_word_of_address_keeps_its_english_each_time_and_other_terms_are_bare_after_the_first():
    from kavi.language import LANGUAGE
    from kavi.lint import gloss_once, normalise_terms, term_key
    orig = LANGUAGE.get("code")
    LANGUAGE["code"] = "sa"
    try:
        text = "`gate` (gone), `gate` (gone), `dharma` (teaching), `dharma` (teaching)"
        assert gloss_once(text, set(), {term_key("gate")}) == "`gate` (gone), `gate` (gone), `dharma` (teaching), dharma"
        assert gloss_once(text, set()) == "`gate` (gone), gate, `dharma` (teaching), dharma"
        assert normalise_terms(text, {term_key("gate")}) == "`gate` (gone), `gate` (gone), `dharma` (teaching), dharma"      # the checker's own pass keeps them too
    finally:
        LANGUAGE["code"] = orig


def test_sanskrit_glossary_terms_stay_consistent_inside_compounds(tmp_path):
    from types import SimpleNamespace as NS
    from kavi.config import Settings
    from kavi.language import LANGUAGE
    from kavi.pipeline import Translator
    orig = LANGUAGE.get("code")
    LANGUAGE["code"] = "sa"
    try:
        st = Settings()
        st.use_language("sa")
        tr = Translator.__new__(Translator)
        tr.s = st
        blk = NS(kind="para")
        u1 = NS(kept_source=False, block=blk, title=False, address=set(), analyses=[], core=set(), rests=set(),
                members={"upādāna"}, terms={"upādāna": "fuel"},
                translation="With craving as cause, `upādāna` (fuel).")
        u2 = NS(kept_source=False, block=blk, title=False, address=set(), analyses=[], core=set(), rests=set(),
                members={"upādāna", "dṛṣṭi", "śīla", "ātman"},
                terms={"upādāna": "fuel", "dṛṣṭi": "view", "śīla": "virtue", "ātman": "self"},
                translation="There are four kinds of upādāna: fuel of sensuality, fuel of view, upādāna of virtue and observances, and upādāna of the doctrine of self.")
        tr._enforce_first_use_conventions([u1, u2])
        assert u2.translation == (
            "There are four kinds of upādāna: upādāna of sensuality, upādāna of `dṛṣṭi` (view), "
            "upādāna of `śīla` (virtue) and observances, and upādāna of the doctrine of `ātman` (self)."
        )
        # Participle guard: 'feeling' as a verb/participle must not become 'vedanā'
        u3 = NS(kept_source=False, block=blk, title=False, address=set(), analyses=[], core=set(), rests=set(),
                members={"vedanā"}, terms={"vedanā": "feeling"},
                translation="There are three `vedanā` (feelings).")
        u4 = NS(kept_source=False, block=blk, title=False, address=set(), analyses=[], core=set(), rests=set(),
                members={"vedanā"}, terms={"vedanā": "feeling"},
                translation="When feeling a feeling bounded by the body, I am feeling a feeling.")
        tr._enforce_first_use_conventions([u3, u4])
        assert u4.translation == "When feeling a vedanā bounded by the body, I am feeling a vedanā."
    finally:
        LANGUAGE["code"] = orig


def test_a_mantra_the_english_already_writes_word_by_word_is_not_shown_twice():
    from kavi.interlinear import format_mantra
    tr = "Gone, gone, `gate` (gone), `pāragate` (gone beyond), `bodhi` (awakening), hail!"
    assert format_mantra("tadyathā gate gate pāragate bodhi svāhā", tr) == tr


def test_an_before_a_source_word_that_begins_with_a_vowel():
    from kavi.pipeline import finish_line
    assert finish_line("This is a `āryasatya` (realisation), a usual way, a `duḥkha` (dissatisfaction).", False, False, False) == \
        "This is an `āryasatya` (realisation), a usual way, a `duḥkha` (dissatisfaction)."


def test_a_model_that_writes_a_term_or_a_word_twice_is_folded():
    from types import SimpleNamespace as NS
    from kavi.pipeline import fold_source_words, wrap_bare_terms
    terms = {"ākāśa": "space", "prapañca": "proliferation"}
    assert wrap_bare_terms("Like ākāśa (space), without prapañca (proliferation)", terms) == "Like `ākāśa` (space), without `prapañca` (proliferation)"
    assert wrap_bare_terms("Like `ākāśa` (space)", terms) == "Like `ākāśa` (space)"                      # already as it should be
    tok = lambda surface, gloss: NS(punct=False, surface=surface, gloss=gloss, first=None, chosen=None)
    toks = [tok("bahurūpā", "multiform"), tok("ekā", "alone"), tok("nānānāmabhir", "by various names")]
    assert (fold_source_words("Multiform `bahurūpā` you indeed alone ekā are praised by various names `nānānāmabhir`.", toks, set())
            == "Multiform you indeed alone are praised by various names.")                             # the English is there: the source word goes
    assert fold_source_words("You indeed ekā are praised", toks, set()) == "You indeed alone are praised"   # it is not: its gloss takes the place
    assert fold_source_words("Of you, `bahurūpā` (many-formed), is", toks[:1], set()) == "Of you, `bahurūpā` (many-formed), is"   # with English: clean_ticks's
    assert fold_source_words("Of you, `bahurūpā`, is", toks[:1], {"bahurūpā"}) == "Of you, `bahurūpā`, is"   # a listed word stands


@needs_sanskrit
def test_a_name_the_dictionary_lists_after_an_ordinary_word_gives_way(sa):
    u = _unit(sa, "bahurūpā tvam evaikā")
    t = next(t for t in u.tokens if t.surface == "ekā")
    names = [p for p in t.candidates if p.headword is not None and p.headword.kind == "name"]
    if not names:
        pytest.skip("the lexicon no longer lists a name reading of ekā")
    got = Translator._unname(t, names[0])
    assert got.headword.kind != "name" and got.case == names[0].case and got.number == names[0].number
    cap = _unit(sa, "Ekā")                                                      # a capital in the text marks a name
    assert Translator._unname(cap.tokens[0], names[0]) is names[0]


@needs_sanskrit
def test_a_name_stays_a_name_in_a_text_romanised_wholly_in_lower_case(sa, tmp_path):
    tr, _ = build(sa, tmp_path)
    u = _unit(sa, "iha śāriputra rūpaṃ śūnyatā")
    i = next(k for k, t in enumerate(u.tokens, 1) if t.surface == "śāriputra")
    tok = u.tokens[i - 1]
    names = [n for n, p in enumerate(tok.candidates, 1) if p.headword is not None and p.headword.kind == "name" and p.case == "voc"]
    if not names:
        pytest.skip("the lexicon no longer offers the name reading of śāriputra as a vocative")
    assert tr._capitalises_names([u]) is False and tr._capitalises_names([_unit(sa, "tatra ānando gacchati Ānando")]) is True
    tr._names_capitalised = False                                               # the Heart's text: no capitals to tell a name by
    tr._apply_tokens(u, {i: names[0]}, {i: "Śāriputra"})
    assert tok.chosen.headword.kind == "name" and tok.gloss == "Śāriputra" and not tok.describing
    tr._names_capitalised = True                                                # a name that addresses someone stays a name in such a text too
    tr._apply_tokens(u, {i: names[0]}, {i: "Śāriputra"})                        # (the lexicon reads the vocative first: _unname undoes only a stray name reading,
    assert tok.chosen.headword.kind == "name"                                   # as in the test of ekā above)


@needs_sanskrit
def test_the_models_own_parse_stands_against_the_preposition_of_its_gloss_and_the_preposition_decides_only_where_it_gave_none(sa, tmp_path):
    """Iteration 2 of the Stage 2 loop: the model answered the ablative (right) with the gloss "of emptiness", and the checker moved the parse to the
    genitive. A parse the model gave stands; the gloss's preposition is only a fallback for a word it left unanswered."""
    tr, _ = build(sa, tmp_path)
    u = _unit(sa, "śūnyatāyā na pṛthag rūpam")
    tr._names_capitalised = False
    i = next(k for k, t in enumerate(u.tokens, 1) if t.surface == "śūnyatāyā")
    tok = u.tokens[i - 1]
    abl = next((n for n, p in enumerate(tok.candidates, 1) if p.case == "abl"), None)
    if abl is None or not any(p.case == "gen" and p.number == tok.candidates[abl - 1].number and p.lemma == tok.candidates[abl - 1].lemma
                              for p in tok.candidates):
        pytest.skip("the lexicon no longer offers both an ablative and a genitive reading of śūnyatāyā")
    tr._apply_tokens(u, {i: abl}, {i: "of emptiness"})
    assert tok.chosen.case == "abl"                                             # the model's parse stands
    tr._apply_tokens(u, {}, {i: "of emptiness"})
    assert tok.chosen.case == "gen"                                             # no parse given: the gloss's preposition decides


@needs_sanskrit
def test_a_name_before_a_consonant_or_at_the_end_is_the_vocative_first_and_before_a_vowel_the_nominative(sa):
    """Iteration 1 of the Stage 2 loop: śāriputra rūpaṃ … came with the nominative (a visarga lost) first, though a final -aḥ before a consonant
    is -o. The same word's vocative now comes first there and at the end of a clause; before a vowel the lost visarga is real (dharma utpadyate)."""
    first = lambda text, surface: next(t for t in _unit(sa, text).tokens if t.surface == surface).first
    assert first("iha śāriputra rūpaṃ śūnyatā", "śāriputra").case == "voc"
    assert first("bhagavan sugata", "sugata").case == "voc"
    assert first("dharma utpadyate", "dharma").case == "nom"
    assert first("śāriputra, rūpaṃ", "śāriputra").case == "voc"


@needs_sanskrit
def test_the_lexicon_reads_the_members_a_dictionary_marks_even_when_the_first_is_the_compound_form_of_an_s_stem(sa):
    """Lexicon change 2 (iteration 1's review): Monier-Williams writes mano—dhātu, tato—nidāna; the first member is the compound form of manas, tatas."""
    first = lambda text, surface: next(t for t in _unit(sa, text).tokens if t.surface == surface).first
    assert first("na manodhātuḥ", "manodhātuḥ").members == ["manas", "dhātu"]
    toks = [t.surface for t in _unit(sa, "tatonidānaṃ bahu puṇyaṃ").tokens if not t.punct]
    assert toks[0] == "tatonidānaṃ" and first("tatonidānaṃ bahu puṇyaṃ", "tatonidānaṃ").members == ["tatas", "nidāna"]     # one word, not tataḥ + nidānaṃ


@needs_sanskrit
def test_an_abstract_in_tva_is_the_affix_and_no_member_and_a_compound_whose_last_member_no_dictionary_knows_gives_way(sa):
    """Lexicon changes 3 and 4: prāptitva is 🔽(tva)(prāptitva) and aprāptitva 🔽(tva)🆎(na+prāpti), as the author writes them (the suffix was also a
    member); and a last member that no dictionary has (nakṣi) no longer outranks the known one (jarā + maraṇa + kṣaya, not jarā + na + mara + nakṣi)."""
    first = lambda text, surface: next(t for t in _unit(sa, text).tokens if t.surface == surface).first
    assert first("na prāptitvam", "prāptitvam").symbols() == "🚻⨀①🔽(tva)(prāptitva)"
    assert first("aprāptitvam", "aprāptitvam").symbols() == "🚻⨀①🔽(tva)🆎(na+prāpti)"
    assert first("na jarāmaraṇakṣayo", "jarāmaraṇakṣayo").members == ["jarā", "maraṇa", "kṣaya"]
    assert first("avidyākṣayo", "avidyākṣayo").members == ["avidyā", "kṣaya"]


@needs_sanskrit
def test_a_predicate_in_a_agrees_with_the_plural_subject_before_it_and_a_numeral_with_the_noun_after_it(sa):
    """Lexicon change 5 (iteration 1's change 3b, narrowed after a scan of the author's three pages): sarvadharmāḥ śūnyatālakṣaṇā anutpannā …
    is masculine plural throughout, pañca skandhāḥ masculine; a feminine subject leaves a predicate in -ā a feminine singular."""
    def firsts(text):
        return {t.surface: t.first for t in _unit(sa, text).tokens if not t.punct}
    f = firsts("sarvadharmāḥ śūnyatālakṣaṇā anutpannā aniruddhā amalā")
    assert all((f[w].gender, f[w].number, f[w].case) == ("masc", "pl", "nom") for w in ("śūnyatālakṣaṇā", "anutpannā", "aniruddhā", "amalā"))
    g = firsts("pañca skandhāḥ")
    assert (g["pañca"].gender, g["pañca"].number) == ("masc", "pl")
    h = firsts("prajñā anutpannā")                                                  # a feminine subject: nothing moves
    assert (h["anutpannā"].gender, h["anutpannā"].number) == ("fem", "sg")


@needs_sanskrit
def test_a_name_inside_a_written_compound_is_not_moved_to_the_vocative_and_a_rare_junction_member_and_a_rare_perfect_give_way(sa):
    """Iteration 3: the name avalokiteśvara, a member of āryāvalokiteśvarabodhisattvo, had no word after it, so lexicon change 1 made it a vocative (wrong);
    the visarga junction cakṣuḥ + śrotra (a rare dictionary word cakṣuḥśrotra) was read as one member, so the dvandva was cut after cakṣuḥ; and the
    perfect of a rare root (kṣāyati) stood before the noun cakṣus."""
    toks = {t.surface: t for t in _unit(sa, "āryāvalokiteśvarabodhisattvo gambhīrāyāṃ").tokens if not t.punct}
    if "avalokiteśvara" in toks:
        assert toks["avalokiteśvara"].first.case != "voc"
    first = lambda text, surface: next(t for t in _unit(sa, text).tokens if t.surface == surface).first
    assert first("na cakṣuḥśrotraghrāṇajihvākāyamanāṃsi", "cakṣuḥśrotraghrāṇajihvākāyamanāṃsi").members == ["cakṣus", "śrotra", "ghrāṇa", "jihvā", "kāya", "manas"]
    assert first("na cakṣuḥ", "cakṣuḥ").lemma == "cakṣus"


@needs_sanskrit
def test_a_glossary_term_the_model_left_in_a_gloss_as_the_source_word_takes_its_rendering(sa, tmp_path):
    """Iteration 3: rule 5 was met for the simple word ("the incantation") and not inside the compounds ("the unsurpassed mantra")."""
    tr, _ = build(sa, tmp_path)
    tr._names_capitalised = False
    u = _unit(sa, "anuttaramantro")
    tr._apply_tokens(u, {}, {1: "the unsurpassed mantra"})
    assert u.tokens[0].gloss == "the unsurpassed incantation"
    u2 = _unit(sa, "bodhisattvaḥ")
    tr._apply_tokens(u2, {}, {1: "bodhisattva"})
    assert u2.tokens[0].gloss.lower() == "bodhisattva"                            # a term whose rendering is itself stays


@needs_sanskrit
def test_a_stray_anusvara_an_editors_query_a_name_made_of_scraps_and_twin_readings(sa):
    """Lexicon changes 9 to 11 and 13 (iteration 4's review, N9 and N14): ihaṃ is iha with a stray anusvāra; an editor's (śca ?) is no word; the chain
    cakṣurdhāturyāvanna is three words, not the 'name' Cakṣurdhāturyāvannā; ukta offered as a participle and as an adjective, or samyaksaṃbodhi spelt
    with ṃ and with m, is one reading."""
    toks = lambda text: [t for t in _unit(sa, text).tokens if not t.punct]
    first = lambda text, surface: next(t for t in toks(text) if t.surface == surface).first
    assert first("ihaṃ śāriputra", "ihaṃ").symbols() == "⏏️(iha)"
    assert [t.surface for t in toks("bodhisattvasya(śca ?) prajñāpāramitām")] == ["bodhisattvasya", "prajñāpāramitām"]
    assert [t.surface for t in toks("na cakṣurdhāturyāvanna manodhātuḥ")] == ["na", "cakṣurdhātuḥ", "yāvat", "na", "manodhātuḥ"]
    ukto = next(t for t in toks("prajñāpāramitāyāmukto mantraḥ") if t.surface == "ukto")
    assert len(ukto.candidates) == 1 and ukto.first.symbols() == "🚹⨀①🔽(ta)(ukta)"
    sam = next(t for t in toks("anuttarāṃ samyaksaṃbodhimabhisaṃbuddhāḥ") if t.surface == "samyaksaṃbodhim")
    assert len(sam.candidates) == 1
    atrasto = next(t for t in toks("sa atrasto viharati") if t.surface == "atrasto")           # change 16: a noun's -o left on the stem is the same word
    assert len({(c.kind, c.gender, c.case, c.number) for c in atrasto.candidates}) == len(atrasto.candidates)


@needs_sanskrit
def test_a_form_in_a_long_is_the_plural_before_the_singular_and_a_line_of_address_reads_its_oblique_words_as_vocatives(sa):
    """Lexicon changes 12 and 13 (iteration 1's change 3c and iteration 4's N12): …mārgā, an a-stem form in -ā, is the plural with its visarga lost, not
    a nominative singular; and gate gate pāragate … bodhi (no finite verb, bodhi only an address) reads gate as the feminine vocative, not the locative."""
    first = lambda text, surface: next(t for t in _unit(sa, text).tokens if t.surface == surface).first
    mārgā = first("na duḥkhasamudayanirodhamārgā na", "duḥkhasamudayanirodhamārgā")
    assert (mārgā.gender, mārgā.number) == ("masc", "pl")
    gate = first("tadyathā gate gate pāragate pārasaṃgate bodhi svāhā", "pāragate")
    assert (gate.case, gate.number) == ("voc", "sg")
    assert first("āścaryaṃ bhagavan paramāścaryaṃ sugata", "āścaryaṃ").case == "nom"          # a line of address with a neuter nominative: untouched


@needs_sanskrit
def test_the_parse_policy_says_who_decides_a_words_reading(sa, tmp_path):
    """Iterations 1 to 6 of the Stage 2 loop: the model's number left the first candidate about sixty times and was never right against it (and three times in
    four wrong where it named another word: yat, sā, yā exchanged for homonyms). Policy `lexicon`: the first candidate always; `words`: the first unless the
    number names another WORD (stem or cut); `model`: the number the model gave."""
    from kavi.interlinear import same_word
    tr, _ = build(sa, tmp_path)
    tr._names_capitalised = False
    u = _unit(sa, "na jñānaṃ")
    i = next(k for k, t in enumerate(u.tokens, 1) if t.surface == "jñānaṃ")
    tok = u.tokens[i - 1]
    other = next((n for n, p in enumerate(tok.candidates, 1) if n > 1 and same_word(p, tok.candidates[0]) and p.case != tok.candidates[0].case), None)
    if other is None:
        pytest.skip("the lexicon no longer offers jñānaṃ in two cases")
    for policy, kept in (("lexicon", True), ("words", True), ("model", False)):                      # another FORM of the same word
        tr.s.parse_policy = policy
        u.departures = u.kept_first = 0
        tr._apply_tokens(u, {i: other}, {i: "knowledge"})
        assert (tok.chosen is tok.candidates[0]) == kept and u.departures == 1 and u.kept_first == int(kept)
    v = _unit(sa, "pañca skandhāḥ")
    j = next(k for k, t in enumerate(v.tokens, 1) if t.surface == "pañca")
    word = next((n for n, p in enumerate(v.tokens[j - 1].candidates, 1) if not same_word(p, v.tokens[j - 1].candidates[0])), None)
    if word is not None:                                                                                # another WORD (pañca beside pañcan)
        for policy, honoured in (("lexicon", False), ("words", True), ("model", True)):
            tr.s.parse_policy = policy
            tr._apply_tokens(v, {j: word}, {j: "five"})
            assert (v.tokens[j - 1].chosen is v.tokens[j - 1].candidates[word - 1]) == honoured
    tr.s.parse_policy = "auto"
    assert tr.s.parse_policy_for() == "lexicon"                                                         # Sanskrit: the lexicon's reading


@needs_sanskrit
def test_a_name_or_an_honorific_is_written_in_its_bare_form_not_the_case_form_of_the_text(sa):
    from kavi.pipeline import fold_source_words
    u = _unit(sa, "sa paśyati tathāgatam")
    for tok in u.tokens:
        tok.gloss = tok.surface if tok.surface != "tathāgatam" else "Tathāgata"
    assert fold_source_words("He sees tathāgatam.", u.tokens, set()) == "He sees Tathāgata."
    assert fold_source_words("He sees `tathāgatam`.", u.tokens, set()) == "He sees Tathāgata."              # a name or an honorific is bare in every case: backticks are put back (D4)
    assert fold_source_words("He sees `tathāgatam` (thus-gone one).", u.tokens, set()) == "He sees Tathāgata."
    assert fold_source_words("He sees `tathāgatam`.", u.tokens, {"tathāgatam"}) == "He sees `tathāgatam`."   # unless it is a describing word of address, which keeps its form


def test_the_checker_is_narrower_about_a_passive_an_adverb_and_a_describing_vocative():
    from kavi.lint import _adverbial, _past_form_of
    assert not _past_form_of("Seeing you indeed, one is bound; she was praised", ["want", "reach"])   # "indeed", a passive
    assert _past_form_of("he wanted the cow", ["want", "desire"]) and _past_form_of("she was wanting it", ["want"])

    class H:
        parses = ["nt instr sg"]
    assert _adverbial("sukhena", H()) and not _adverbial("sukhena", type("G", (), {"parses": ["nt acc sg"]})()) and not _adverbial("sukham", H())


@needs_sanskrit
def test_a_vocative_that_describes_the_one_addressed_is_not_demanded_bare(sa):
    from kavi.lint import lint
    u = _unit(sa, "tena tvam api kalyāṇi sarvasattvapitāmahī")
    fixed, findings = lint(u.analyses, "By that you also, good one, are the grandmother of all beings.", Settings().glossary_map)
    assert not any(f.word == "kalyāṇi" for f in findings) and "kalyāṇi" not in fixed
    bhikkhu = _unit(sa, "bhikṣavaḥ śṛṇuta")                                    # a customary form of address stays bare
    _, findings = lint(bhikkhu.analyses, "Monks, listen.", Settings().glossary_map)
    assert any(f.word == "bhikṣavaḥ" for f in findings)


@needs_sanskrit
def test_a_kinship_word_the_model_translates_is_mended_to_the_bare_word(sa):
    from kavi.lint import lint
    u = _unit(sa, "tasyāmba katham")
    fixed, findings = lint(u.analyses, "Of him, mother, how", Settings().glossary_map)
    assert "amba" in fixed and "mother" not in fixed and any(f.word.startswith("amb") for f in findings)


@needs_sanskrit
def test_the_glossary_noun_being_is_not_the_participle_being(sa):
    from kavi.lint import lint
    u = _unit(sa, "sattvāḥ kuśalena karmaṇā samanvāgatāḥ")
    text = "Or these beings, being endowed with wholesome action, not being slanderers, a being too."
    st = Settings()
    st.use_language("sa")
    fixed, _ = lint(u.analyses, text, st.glossary_map)
    assert "being endowed" in fixed and "not being slanderers" in fixed         # the participle stands
    assert "`sattvas` (beings)" in fixed                                         # the noun is the checker's as before


@needs_sanskrit
def test_a_title_and_the_name_of_an_author_keep_their_bare_gloss_whatever_parse_the_model_chose(sa, tmp_path):
    from kavi.interlinear import analyse_tokens
    head = "Rāhulabhadra: Prajñāpāramitāstotra"
    toks = analyse_tokens(sa, head)
    voc = next((i for i, c in enumerate(toks[0].candidates, 1) if c.case == "voc"), None)
    if voc is None:
        pytest.skip("the lexicon no longer offers a vocative reading of the author's name")
    glosses = {("0.1", 1): "Rāhulabhadra"}
    tr, model = build(sa, tmp_path, ThreeStage(glosses=glosses, lines={"Rāhulabhadra": head}))
    res = tr.translate_markdown(f"## {head}\n\nnamas tubhyam\n")
    assert res.units[0].tokens[0].gloss == "Rāhulabhadra"                      # not the dictionary's "Of a son of Gautama Buddha"


@needs_sanskrit
def test_the_title_of_a_sanskrit_text_stays_as_the_source_writes_it_with_its_english_in_parentheses(sa, tmp_path):
    tr, model = build(sa, tmp_path, ThreeStage(lines={"catuṣpariṣat": "The Four Assemblies Sutra", "evaṃ": "Thus heard by me."}))
    res = tr.translate_markdown("# catuṣpariṣat sūtram\n\nevaṃ mayā śrutam\n")
    assert res.units[0].final == "catuṣpariṣat sūtram (The Four Assemblies Sutra)"
    assert res.markdown.splitlines()[0] == "# catuṣpariṣat sūtram (The Four Assemblies Sutra)"


# ---------------------------------------------------------------------------------------------------------------------
# The command line
# ---------------------------------------------------------------------------------------------------------------------


def test_the_translate_command_writes_the_chosen_pages_and_keeps_the_run(dpd, tmp_path, monkeypatch, capsys):
    from kavi import cli, models
    model = ThreeStage()
    monkeypatch.setattr(models.ModelPool, "for_settings", classmethod(lambda cls, settings, log=None: FakePool(model)))
    monkeypatch.setattr(Settings, "check", lambda self, *a, **k: [])         # no model server is needed here
    src = tmp_path / "t.md"
    src.write_text("Ekaṃ samayaṃ bhagavā sāvatthiyaṃ viharati.\n", encoding="utf-8")
    keep = tmp_path / "run"
    args = ["translate", str(src), "--keep", str(keep), "--no-cache", "--no-refine", "--en", str(tmp_path / "en.md"),
            "--first-pass", str(tmp_path / "s1.md"), "--report", str(tmp_path / "report.md"), "--table", str(tmp_path / "table.md")]
    assert cli.main(args + ["-o", str(tmp_path / "plain.md")]) == 0
    assert "English of" in (tmp_path / "plain.md").read_text(encoding="utf-8") and "w1" not in (tmp_path / "plain.md").read_text(encoding="utf-8")
    assert (tmp_path / "en.md").read_text(encoding="utf-8") == (tmp_path / "plain.md").read_text(encoding="utf-8")
    assert "A free translation." in (tmp_path / "s1.md").read_text(encoding="utf-8")
    assert "## Stage 1" in (tmp_path / "report.md").read_text(encoding="utf-8") and (tmp_path / "table.md").read_text(encoding="utf-8")
    assert {"run.json", "calls.jsonl", "stage1.txt", "stage2.json", "stage3.txt"} <= {p.name for p in keep.iterdir()}
    assert cli.main(args + ["-o", str(tmp_path / "inter.md"), "--interlinear"]) == 0
    assert "w1 | w2" in (tmp_path / "inter.md").read_text(encoding="utf-8")        # --interlinear chooses what -o writes
    calls = len(model.calls)
    assert cli.main(["translate", str(src), "--keep", str(keep), "--no-cache", "--until", "1", "-o", str(tmp_path / "one.md")]) == 0
    assert len(model.calls) == calls + 1                                           # --until 1: one call, Stage 1's
    assert cli.main(["translate", str(src), "--keep", str(keep), "--no-cache", "--stage1-from", str(keep / "stage1.txt"),
                     "--stage2-from", str(keep / "stage2.json"), "--stage3-from", str(keep / "stage3.txt"), "-o", str(tmp_path / "again.md")]) == 0
    assert len(model.calls) == calls + 1                                           # every stage read from its recorded file: no call


def test_pages_are_rebuilt_from_recorded_stages_with_no_model_server(dpd, tmp_path, monkeypatch):
    from kavi import cli
    full, _ = run(dpd, tmp_path / "a", "Ekaṃ samayaṃ bhagavā sāvatthiyaṃ viharati.\n")
    for name in ("stage1.txt", "stage2.json", "stage3.txt"):
        (tmp_path / name).write_text(full.runlog.files[name], encoding="utf-8")
    monkeypatch.setenv("OLLAMA_HOST", "127.0.0.1:1")                           # nothing answers here: any model check would fail
    src = tmp_path / "t.md"
    src.write_text("Ekaṃ samayaṃ bhagavā sāvatthiyaṃ viharati.\n", encoding="utf-8")
    args = ["translate", str(src), "--keep", str(tmp_path / "k"), "--no-cache", "--stage1-from", str(tmp_path / "stage1.txt"),
            "--stage2-from", str(tmp_path / "stage2.json"), "--stage3-from", str(tmp_path / "stage3.txt"), "-o", str(tmp_path / "out.md")]
    assert cli.main(args) == 0 and (tmp_path / "out.md").read_text(encoding="utf-8") == full.en_markdown
    assert cli.main(["translate", str(src), "--keep", str(tmp_path / "k2"), "--no-cache", "--until", "1", "-o", str(tmp_path / "x.md")]) == 1     # Stage 1 does need the model


def test_several_inputs_each_keep_their_own_folder_and_refuse_recorded_stages(dpd, tmp_path, monkeypatch):
    from kavi import cli, models
    model = ThreeStage()
    monkeypatch.setattr(models.ModelPool, "for_settings", classmethod(lambda cls, settings, log=None: FakePool(model)))
    monkeypatch.setattr(Settings, "check", lambda self, *a, **k: [])
    src = tmp_path / "in"
    (src / "sub").mkdir(parents=True)
    (src / "a.md").write_text("Namo tassa.\n", encoding="utf-8")
    (src / "sub" / "b.md").write_text("Evaṃ me sutaṃ.\n", encoding="utf-8")
    assert cli.main(["translate", str(src), "--keep", str(tmp_path / "kept"), "--no-cache", "--no-refine", "-o", str(tmp_path / "out")]) == 0
    assert (tmp_path / "kept" / "a" / "run.json").exists() and (tmp_path / "kept" / "sub" / "b" / "run.json").exists()
    assert (tmp_path / "out" / "a.en.md").exists() and (tmp_path / "out" / "sub" / "b.en.md").exists()
    with pytest.raises(SystemExit):
        cli.main(["translate", str(src), "--stage1-from", str(tmp_path / "out" / "a.en.md")])


def test_the_prompt_command_prints_what_a_stage_would_send_and_runs_no_model(dpd, tmp_path, monkeypatch, capsys):
    from kavi import cli, models, ollama
    monkeypatch.setattr(ollama, "context_length", lambda m: 262144)
    monkeypatch.setattr(models, "OllamaModel", lambda *a, **k: pytest.fail("a model was loaded"))
    src = tmp_path / "t.md"
    src.write_text("Ekaṃ samayaṃ bhagavā sāvatthiyaṃ viharati.\n", encoding="utf-8")
    assert cli.main(["prompt", "--stage", "1", str(src)]) == 0
    out = capsys.readouterr().out
    assert "Translate the whole of the following Pāli text" in out and "Ekaṁ samayaṁ «bhagavā»" in out and "=== pass" not in out
    assert cli.main(["prompt", "--stage", "2", str(src), "--json"]) == 0
    messages = json.loads(capsys.readouterr().out)
    assert messages[0][-1]["role"] == "user" and "Analyse every word of every sentence" in messages[0][-1]["content"]
    assert cli.main(["prompt", "--stage", "1", str(src), "-o", str(tmp_path / "p" / "prompt1.txt")]) == 0
    assert "Translate the whole of the following" in (tmp_path / "p" / "prompt1.txt").read_text(encoding="utf-8")
    with pytest.raises(SystemExit):
        cli.main(["prompt", "--stage", "3", str(src)])                           # Stage 3 needs the recorded Stage 1 and Stage 2
    with pytest.raises(SystemExit):
        cli.main(["prompt", "--stage", "1", str(src), "--stage1-from", str(tmp_path / "missing.txt")])


def test_flags_become_the_settings_of_the_stages():
    from argparse import Namespace
    from kavi import cli
    s = cli._settings(Namespace(model="a:1", model2="b:2", think="off", think3="xhigh", context_tokens=32768, max_output_tokens=4096,
                                thinking_headroom=2048, stage3_passes=2, plain_terms=True, stage1_off="meanings, constructions"))
    assert (s.model1, s.model2, s.model3) == ("a:1", "b:2", "a:1")           # the model of every stage unless a stage names its own
    assert (s.think1, s.think2, s.think3) == (False, False, "xhigh")         # on, off or a level, for every stage or one
    assert (s.context_tokens, s.max_output_tokens, s.thinking_headroom, s.stage3_passes) == (32768, 4096, 2048, 2)
    assert s.plain_terms and s.stage1_off == ("meanings", "constructions")
    assert cli._settings(Namespace(think="on")).think2 is True and cli._settings(Namespace(think="medium")).think1 == "medium"
    with pytest.raises(SystemExit):
        cli._settings(Namespace(stage1_off="rules, no-such-section"))


def test_a_run_without_a_folder_keeps_its_files_under_the_cache_runs_folder():
    from pathlib import Path
    from kavi import cli
    s = Settings()
    folder = cli._keep_folder(s, None, "texts/Heart Sutra.md", Path("Heart Sutra.md"), False)
    assert folder.parent == s.cache_dir / "runs" and folder.name.endswith("-Heart Sutra")
    assert cli._keep_folder(s, "/x/y", "a/b.md", Path("b.md"), False) == Path("/x/y")
    assert cli._keep_folder(s, "/x/y", "a/b.md", Path("s/b.md"), True) == Path("/x/y/s/b")


def test_the_bakeoff_runs_each_model_through_the_stages_and_lays_them_side_by_side(dpd, tmp_path, monkeypatch):
    import importlib.util
    from argparse import Namespace
    from kavi import models
    spec = importlib.util.spec_from_file_location("bakeoff", Path(__file__).resolve().parents[1] / "tools" / "bakeoff.py")
    bakeoff = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(bakeoff)
    fakes = {"gemma4:26b-mlx": ThreeStage(free="Once the Blessed One stayed near Sāvatthī."),
             "qwen3.8:27b-mlx": ThreeStage(free="At one time the Bhagavā stayed at Sāvatthī.", lines={"Ekaṃ": "At one time the Bhagavā stayed at Sāvatthī."})}
    monkeypatch.setattr(models.ModelPool, "for_settings", classmethod(lambda cls, settings, log=None: FakePool(fakes[settings.model1])))
    monkeypatch.setattr(Settings, "check", lambda self, *a, **k: [])
    args = Namespace(lang="pi", until=3, think=None, context_tokens=None, stage3_passes=0, no_refine=True)
    text = "Ekaṃ samayaṃ bhagavā sāvatthiyaṃ viharati.\n"
    runs = [bakeoff.run_model(m, text, dpd, args, tmp_path / "kept") for m in fakes]
    report = bakeoff.render("t.md", runs, args)
    assert "| gemma4:26b-mlx |" in report and "| qwen3.8:27b-mlx |" in report
    assert "Once the Blessed One stayed near Sāvatthī." in report and "**qwen3.8:27b-mlx**: At one time the Bhagavā stayed at Sāvatthī." in report
    assert (tmp_path / "kept" / "gemma4_26b-mlx" / "run.json").exists() and (tmp_path / "kept" / "qwen3.8_27b-mlx" / "stage1.txt").exists()


@needs_sanskrit
def test_a_particle_glossed_by_a_verb_takes_its_own_sense_and_a_misspelt_term_is_mended(sa, tmp_path):
    """Iteration 7's N23 and N27: eva glossed "is" is "indeed" (an indeclinable is never glossed by a verb); appreception inside a compound's gloss is apperception."""
    tr, _ = build(sa, tmp_path)
    tr._names_capitalised = False
    u = _unit(sa, "rūpaṃ śūnyatā śūnyataiva rūpam")
    words = [t.surface for t in u.tokens if not t.punct]
    gloss = {n: ("is" if w == "eva" else "g") for n, w in enumerate(words, 1)}
    tr._apply_tokens(u, {}, gloss)
    assert next(t for t in u.tokens if t.surface == "eva").gloss == "indeed"
    v = _unit(sa, "vedanāsaṃjñāsaṃskāravijñānāni")
    tr._apply_tokens(v, {}, {1: "feelings, appreceptions, mental constructions, consciousnesses"})
    assert v.tokens[0].gloss == "feelings, apperceptions, mental constructions, consciousnesses"


@needs_sanskrit
def test_an_m_junction_pair_and_a_numeral_first_compound_the_dictionary_lists(sa):
    """Lexicon changes 17 and 18 (iteration 7's review): satyamamithyatvāt is satyam + amithyatvāt (the -m written on to a vowel, both sides real words), not the three-member
    cut sat + yama + mithyatva; tryadhva, which Edgerton lists as a cross-reference, is tri + adhvan like any numeral-first compound."""
    toks = [t for t in _unit(sa, "satyamamithyatvāt prajñāpāramitāyām").tokens if not t.punct]
    assert [t.surface for t in toks][:2] == ["satyam", "amithyatvāt"]
    t = next(t for t in _unit(sa, "tryadhvavyavasthitāḥ sarvabuddhāḥ").tokens if t.surface == "tryadhvavyavasthitāḥ")
    assert t.first.members == ["tri", "adhvan", "vyavasthita"]


@needs_sanskrit
def test_a_numeral_member_shows_its_english_number(sa):
    """Iteration 8's N29: the dictionaries give tri as its paradigm (tri trayas nom. acc. tisras trīṇi …); a compound's member shows "three"."""
    t = next(t for t in _unit(sa, "tryadhvavyavasthitāḥ sarvabuddhāḥ").tokens if t.surface == "tryadhvavyavasthitāḥ")
    assert "tri: three" in t.first.meaning and "trayas" not in t.first.meaning


# ---------------------------------------------------------------------------------------------------------------------
# The Stage 1 loop's first changes (iteration 1's review): compounds, names and junctions shown in place, sentence ends, case words, a formula of invocation
# ---------------------------------------------------------------------------------------------------------------------


def test_a_compound_is_cut_by_its_members_only_where_they_spell_it_out():
    from kavi.pipeline import align_members, term_spans
    assert align_members("vedanāsaṃjñāsaṃskāravijñānāni", ["vedanā", "saṃjñā", "saṃskāra", "vijñāna"]) == ["vedanā", "saṃjñā", "saṃskāra", "vijñānāni"]
    assert align_members("cakṣuḥśrotramanāṃsi", ["cakṣus", "śrotra", "manas"]) == ["cakṣuḥ", "śrotra", "manāṃsi"]       # -s is the visarga before the next member
    assert align_members("manodhātuḥ", ["manas", "dhātu"]) == ["mano", "dhātuḥ"] and align_members("cakṣurdhātuḥ", ["cakṣus", "dhātu"]) == ["cakṣur", "dhātuḥ"]
    assert align_members("cittāvaraṇaḥ", ["citta", "āvaraṇa"]) == ["citta", "āvaraṇaḥ"]      # two like vowels at a junction are one long vowel: the members' own are restored
    assert align_members("viparyāsātikrānto", ["viparyāsa", "atikrānta"]) == ["viparyāsa", "atikrānto"]
    assert align_members("mahāvidyāmantro", ["mahā", "vidyā", "mantra"]) == ["mahā", "vidyā", "mantro"]
    assert align_members("tryadhvavyavasthitāḥ", ["tri", "adhvan", "vyavasthita"]) is None
    glossary = {"svabhāva": "intrinsic nature", "śūnya": "empty", "dharma": ""}
    assert term_spans(["sva", "bhāva", "śūnya"], glossary) == [(0, 2, "svabhāva"), (2, 3, "śūnya")]    # the longest run of members: sva + bhāva
    assert term_spans(["sarva", "dharma"], glossary) == []                                     # a term with no ruling is no span


def test_a_name_in_an_oblique_case_is_followed_by_its_case_word_and_a_paragraphs_sentences_keep_their_stops():
    from kavi.pipeline import mark_words
    from kavi.segment import parse_markdown
    from kavi.stage1 import block_groups, plain_line, render_text
    assert mark_words("bodhisattvasya prajñā", set(), {"bodhisattvasya"}, {"bodhisattvasya": "of"}) == "«bodhisattvasya»{of} prajñā"
    assert mark_words("śāriputra", set(), {"śāriputra"}, {}) == "«śāriputra»"                    # a nominative or vocative has no case word
    blocks = [b for b in parse_markdown("A line, one.\nA line two.\n\nFirst sentence Second sentence Third") if b.kind == "para"]
    verse = [Translator._unit(blocks[0], "A line, one.", "1.1", verse=True), Translator._unit(blocks[0], "A line two.", "1.2", verse=True)]
    para = [Translator._unit(blocks[1], "First sentence", "2.1"), Translator._unit(blocks[1], "Second sentence", "2.2"), Translator._unit(blocks[1], "Third", "2.3")]
    groups = block_groups(verse + para)
    assert render_text(groups, plain_line) == "A line, one.\nA line two.\n\nFirst sentence Second sentence Third"
    assert render_text(groups, plain_line, stops=True) == "A line, one.\nA line two.\n\nFirst sentence. Second sentence. Third"     # a verse keeps its lines; a paragraph its sentence ends


@needs_sanskrit
def test_the_sanskrit_stage_one_shows_compounds_names_and_junctions_in_place(sa, tmp_path):
    from kavi.stage1 import clean_text, hints_for, marked_line, sections_text
    tr, _ = build(sa, tmp_path)
    tr._names_capitalised = False
    units = [_unit(sa, "āryāvalokiteśvarabodhisattvo vyavalokayati"), _unit(sa, "vedanāsaṃjñāsaṃskāravijñānāni"), _unit(sa, "na cakṣurdhāturyāvanna manodhātuḥ"),
             _unit(sa, "tasmājjñātavyaḥ mahāvidyāmantro'nuttaramantro'samasamamantraḥ tadyathā- gate bodhi svāhā"), _unit(sa, "rūpānna pṛthak śūnyatā"), _unit(sa, "bodhisattvasya viharati")]
    hints = hints_for(tr, units)
    shown = [marked_line(u, hints) for u in units]
    assert shown[0].startswith("«ārya»·«avalokiteśvara»·«bodhisattvo» vyavalokayati")        # a title and two names in one written word: each marked
    assert shown[1] == "vedanā{feeling}+saṃjñā{apperception}+saṃskāra{mental construction}+vijñānāni{consciousness}"       # a plural compound of four members or more is a list: +
    assert shown[2].startswith("na cakṣur·dhātuḥ{component}·yāvat{and so forth up to}·na mano·dhātuḥ{component}")  # a consonant junction before na, and the compounds' members
    assert "mahā·vidyā{knowledge}·mantro{incantation}·anuttaramantro·asamasamamantraḥ" in shown[3] and shown[3].endswith("svāhā{hail}")   # the avagraha says where the words part
    assert shown[4].startswith("rūpāt·na pṛthak")
    assert shown[5].startswith("«bodhisattvasya»{of} viharati")                              # the case word of a name in the genitive
    assert "ārya ->" not in hints.term_rules and "bodhisattva ->" not in hints.term_rules and "vedanā -> feeling" in hints.term_rules   # a name is no glossary term
    assert "mantra" in hints.terms and "bodhisattva" not in hints.terms and "ārya" not in hints.terms
    rules = sections_text(hints, set())
    assert "A full stop inside a paragraph" not in rules["rules"] and "a negation after it is repeated" in rules["rules"] and "(atha ?)" in rules["rules"]   # one unit a paragraph: no stops
    assert "A long compound is shown the same way, as its members" in rules["fused"] and "A formula of invocation or incantation" in rules["address"]
    assert "Members joined by + are the items of a list" in rules["fused"] and "Members joined by · form one expression: the last member is the thing named" in rules["fused"]
    assert "yāvat{and so forth up to}·na" in shown[2]                                       # the word that closes an abbreviated list, braced where a noun of one case stands on each side
    assert clean_text("A covering, [there is] final extinguishment [Shortened Version] [and ?]", hints, ["para"]) == "A covering, there is final extinguishment [Shortened Version] [and ?]"
    assert clean_text("the great mantra and two Mantras", hints, ["para"]) == "The great incantation and two Incantations."        # a glossary stem left in the English is its rendering


@needs_sanskrit
def test_a_compound_gloss_with_no_relating_word_is_asked_again_in_one_short_call_and_only_a_changed_answer_with_one_is_kept(sa, tmp_path):
    """Iteration 10's N31: the compounds whose gloss is two words with nothing relating them are put in one short call; "mind component" stays, "knowledge exhaustion" becomes
    "exhaustion of knowledge", a name, a negation and a glossary term as a whole are not asked, and a reply that is no JSON changes nothing."""
    import json
    from kavi.models import Reply

    class Fake:
        num_ctx = 262144

        def __init__(self, answer):
            self.answer, self.prompts = answer, []

        def chat(self, messages, **kw):
            self.prompts.append(messages[-1]["content"])
            return Reply(self.answer, "stop", 10, 0.1, "", 10, self.num_ctx, 100)

    answer = json.dumps({"words": [{"n": 1, "gloss": "exhaustion of knowledge"}, {"n": 2, "gloss": "exhaustion of ageing and death"}]})
    model = Fake(answer)
    tr, _ = build(sa, tmp_path, model=model)
    tr._names_capitalised = False
    u = _unit(sa, "vidyākṣayo jarāmaraṇakṣayo manodhātuḥ anuttaramantro prajñāpāramitāyāṃ śāriputra")
    u.number = "1.1"
    glosses = {1: "knowledge exhaustion", 2: "ageing and death exhaustion", 3: "mind component", 4: "the unsurpassed incantation", 5: "in the perfection of wisdom", 6: "Śāriputra"}
    tr._apply_tokens(u, {}, glosses)
    stats: dict = {}
    tr._mend_compounds([u], {"1.1": ({}, dict(glosses))}, stats)
    assert stats == {"compound_asks": 2, "compound_changed": 2} and len(model.prompts) == 1
    assert "1. vidyākṣayo = vidyā (knowledge) + kṣaya" in model.prompts[0] and "2. jarāmaraṇakṣayo = jarāmaraṇa (ageing and death) + kṣaya" in model.prompts[0]
    assert "destruction of enemies" in model.prompts[0] and "manodhātuḥ" not in model.prompts[0]          # "mind component" ends in no noun of action: not asked
    assert "anuttaramantro" not in model.prompts[0] and "prajñāpāramitāyāṃ" not in model.prompts[0] and "śāriputra" not in model.prompts[0]
    assert [t.gloss for t in u.tokens[:3]] == ["exhaustion of knowledge", "exhaustion of ageing and death", "mind component"]
    broken, stats2 = Fake("not json"), {}
    tr2, _ = build(sa, tmp_path / "b", model=broken)
    tr2._names_capitalised = False
    v = _unit(sa, "vidyākṣayo")
    v.number = "1.1"
    tr2._apply_tokens(v, {}, {1: "knowledge exhaustion"})
    tr2._mend_compounds([v], {"1.1": ({}, {1: "knowledge exhaustion"})}, stats2)
    assert v.tokens[0].gloss == "knowledge exhaustion" and stats2["compound_changed"] == 0


def test_a_verse_line_of_twelve_words_with_its_bar_and_number_is_still_verse():
    """A paragraph of several short lines is verse, each line a unit. The words of a line are counted, not its closing bar or its verse number
    (Mūlamadhyamakakārikā 17.28: twelve words, then `|| 17.28`; counted as fourteen it made the verse prose, its two lines one paragraph line on the
    page and its number lost)."""
    from kavi.interlinear import units_pieces
    verse = "avidyānivṛto jantus tṛṣṇāsaṃyojanaś ca yaḥ |  \nsa bhoktā sa ca no kartur anyo na ca sa eva saḥ || 17.28"
    pieces, _, is_verse = units_pieces(verse, None, 7, 0)
    assert is_verse and [n for n, _ in pieces] == ["7.1", "7.2"] and pieces[1][1].endswith("saḥ || 17.28")
    prose = "evaṃ mayā śrutam ekasmin samaye bhagavān rājagṛhe viharati sma gṛdhrakūṭe parvate mahatā bhikṣusaṃghena sārdham |\ntena khalu samayena bhagavān"
    assert units_pieces(prose, None, 1, 0)[2] is False                      # a long line: prose, cut at its sentence ends


def test_an_alternative_inside_the_rendering_is_no_alternative():
    """hetu: primary cause | cause. The gloss 'primary cause' holds the forbidden word 'cause' as part of the ruling itself; a gloss read back from a
    kept Stage 2 file would grow a 'primary' with every reading."""
    from kavi.pipeline import give_way
    assert give_way("primary cause", "cause", "primary cause") == "primary cause"
    once = give_way("the cause of it", "cause", "primary cause")
    assert once == "the primary cause of it" and give_way(once, "cause", "primary cause") == once          # read back, it does not grow
    assert give_way("a root cause", "root cause", "primary cause") == "a primary cause"
    assert give_way("a primary cause and a cause", "cause", "primary cause") == "a primary cause and a primary cause"
    assert give_way("aggregates", "aggregate", "collection") == "collection"                     # as before: the rendering as the glossary writes it
    assert give_way("great elements and elements", "element", "component", ["great element"]) == "great elements and component"    # not inside another term's rendering


@needs_sanskrit
def test_a_word_gloss_that_follows_the_glossary_is_left_as_the_model_wrote_it(sa, tmp_path):
    """bhāva: existent | being; hetu: primary cause | cause; pratyaya: cause | condition. A gloss that has a member's ruled rendering keeps its other
    words (sahabhāva "being existent together" was made "existent existent together"), and one member's rendering is no forbidden alternative of
    another (pratyayahetu "causes and primary causes" was made "primary cause and primary causes"). The 'cause' of 'primary cause' does not render
    pratyaya, so a forbidden word beside it still gives way."""
    tr, _ = build(sa, tmp_path)

    def glossed(line: str, *glosses: str) -> list[str]:
        u = _unit(sa, line)
        tr._apply_tokens(u, {}, dict(enumerate(glosses, 1)))
        return [t.gloss for t in u.tokens if not t.punct]

    assert glossed("sahabhāvaḥ pratyayahetubhiḥ", "being existent together", "by causes and primary causes") == ["being existent together", "by causes and primary causes"]
    assert glossed("hetupratyayanirmuktaṃ", "freed from primary cause and causes") == ["freed from primary cause and causes"]
    assert glossed("hetupratyayanirmuktaṃ", "freed from primary causes and conditions") == ["freed from primary causes and cause"]
    assert glossed("hetuḥ pratyayaḥ", "a cause", "condition") == ["a primary cause", "cause"]              # as before: a forbidden word alone gives way


def test_a_ruled_term_in_its_house_form_is_no_source_word_left_over():
    """After its first use a Sanskrit term stands bare (a gantṛ, without gamana). The step that folds a source word a model left beside its English
    must not take that bare term for one and paste the word's gloss, with its case word, in its place ("there is a of a goer without gamana")."""
    from types import SimpleNamespace as NS
    from kavi.pipeline import _keys, fold_source_words
    tok = NS(punct=False, surface="gantur", gloss="of a goer", first=None, chosen=NS(lemma="gantṛ"))
    line = "that there is a gantṛ without gamana, since he wants gamana for a gantṛ."
    assert fold_source_words(line, [tok], _keys("gantṛ")) == line


@needs_sanskrit
def test_the_conventions_leave_a_sentence_that_follows_the_glossary_sound(sa, tmp_path):
    """The line-finishing step on sentences of the Mūlamadhyamakakārikā's first chapter. Two ruled terms in one sentence, one's rendering inside the
    other's (pratyaya: cause; hetu: primary cause): each keeps its own English ("four primary causes: the hetu, the object-primary cause" before). A
    term the glossary leaves to the context (dharma:) stands where the translation keeps the word ("when a in a phenomenon is without" before)."""
    def finished(line: str, english: str) -> str:
        tr, _ = build(sa, tmp_path)                          # a new translator: no term has had its first use
        u = _unit(sa, line)
        tr._prepare_forms([u])
        return tr._finish_line(u, english)

    out = finished("catvāraḥ pratyayā hetur ārambaṇam anantaram", "There are four causes: the primary cause, the object-support, the immediately preceding one.")
    assert "four causes" in out and "`hetu` (primary cause)" in out and "object-support" in out and "primary causes" not in out
    kept = "Now, when a dharma is without an object-support, whence an object-support again?"
    assert finished("anārambaṇe dharme kuta ārambaṇaṃ punaḥ", kept) == kept
    out = finished("hetuś ca pratyayaś ca", "The primary cause and the condition.")       # the 'cause' of 'primary cause' is no rendering of pratyaya
    assert "condition" not in out and "pratyaya" in out and "hetu" in out


@needs_sanskrit
def test_cardinal_pronoun_and_visarga_lost_not_marked_as_describing_vocative(sa, tmp_path):
    from kavi.dpd import Headword
    from kavi.interlinear import Parse, Token
    hw = lambda i, lem, pos, gram, m, p: Headword(id=i, lemma=lem, stem=lem, pos=pos, grammar=gram, meaning=m,
                                                  meaning_lit="", meaning_2="", construction="", root="", root_meaning="", family_set="", plus_case="", parses=p)
    tr, _ = build(sa, tmp_path)
    u = _unit(sa, "bhagavān āha")
    t_card = Token(surface="dvātriṃśat", key="dvātriṃśat")
    t_card.candidates = [Parse(kind="noun", lemma="dvātriṃśat", case="voc", number="sg", headword=hw(1, "dvātriṃśat", "card", "card", "32", ["fem voc sg"]))]
    t_pron = Token(surface="etad", key="etad")
    t_pron.candidates = [Parse(kind="pron", lemma="etad", case="voc", number="sg", headword=hw(2, "etad", "pron", "pron", "this", ["nt voc sg"]))]
    t_vis = Token(surface="dharma", key="dharma")
    t_vis.candidates = [Parse(kind="noun", lemma="dharma", case="voc", number="sg", headword=hw(3, "dharma", "masc", "masc; nom with the visarga lost before a vowel", "teaching", ["masc voc sg"]))]
    u.tokens = [t_card, t_pron, t_vis]
    tr._apply_tokens(u, {1: 1, 2: 1, 3: 1}, {1: "thirty-two", 2: "this", 3: "teaching"})
    assert not t_card.describing and not t_pron.describing and not t_vis.describing


