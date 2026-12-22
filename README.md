# Kavi

A literal Pāḷi and Sanskrit → English translator and word-by-word analyser that runs entirely on your Mac.

> **Status (2026-11-22).** `kavi translate` runs the three-stage pipeline of the redesign (plan:
> `docs/pipeline-redesign-plan.md`, phases A to E: the code, its tests and the retirement of the earlier pipeline). Its
> test suite uses fake models only. The author approved executing the plan on 2026-11-14, and it has been executed on one
> text, the Heart Sūtra (its reference, the improvement loops of each stage, the final run on the default model, the
> delivery of its pages): the results, with what is still wrong, are written up in
> `docs/eval/Prajñāpāramitāhṛdayasūtra-calibration.md`. No claim here about how well the stages translate goes beyond
> that one text.

---

## Neurosymbolic Architecture

Kavi is built on a **neurosymbolic** approach: combining deterministic classical grammar deconstruction and
exhaustive dictionary databases with neural translation and reasoning that the symbolic layer feeds and checks.

Classical languages like Pāḷi and Sanskrit possess rich synthetic morphology, pervasive sandhi, and complex
compounding (*samāsa*). Pure end-to-end LLM translation frequently suffers from hallucinated roots, missed particles,
invented etymologies, and lapses into standard Victorian/theological paraphrases. Conversely, pure rule-based parsers
struggle with semantic ambiguity, homonym selection, and fluent English sentence synthesis.

Kavi bridges both paradigms:

```mermaid
flowchart TD
    In["Source text (Pāḷi / Sanskrit)"] --> Seg["Deterministic segmenter<br/>(Markdown blocks, placeholders and paragraphing preserved)"]

    subgraph Symbolic ["Deterministic symbolic layer"]
        Seg --> Gram["Classical grammar engines<br/>• Kaccāyana's Kaccāyanabyākaraṇaṃ (§1–§673)<br/>• Pāṇini's Aṣṭādhyāyī & Edgerton's BHS (§1–§48)"]
        Gram --> Decon["Morphophonemic deconstruction<br/>Reverse sandhi · Samāsa splitting · Taddhita/kita affixes"]
        Decon --> Lex["Lexical lookups<br/>• Digital Pāḷi Dictionary (dpd.db, 860k+ forms)<br/>• Cologne Sanskrit SQLite (Edgerton, MW, Apte)"]
        Lex --> Tab["Candidate tables and hints<br/>(lemmas, parts of speech, roots, case roles, attested meanings)"]
    end

    subgraph S1 ["Stage 1: free translation"]
        Seg --> Free["The whole text in one pass<br/>• Hints, glossary and rules in the prompt<br/>• Plain text in, plain text out · thinking on"]
    end

    subgraph S2 ["Stage 2: lines 2 and 3"]
        Tab --> Parse["Parse choice and word meanings<br/>• Original text and lexicon only<br/>• No translation used, no sentence written"]
    end

    subgraph S3 ["Stage 3: line 4"]
        Free --> Final["Rewords Stage 1 to agree with Stage 2<br/>• Whole text, Stage 1 and Stage 2 in<br/>• Numbered lines out · agentic refine passes"]
        Parse --> Final
    end

    Final --> Out["Python builds the pages<br/>1. Four-line interlinear (--interlinear)<br/>2. Plain English (default)<br/>3. Stage 1 text"]
    Parse --> Out
```

1. **Symbolic Foundation (Deterministic Grammars & Lexicons)**:
   - **Codified Grammatical Engines**: Complete rule sets from Mahākaccāyana's *Kaccāyanabyākaraṇaṃ* (`kavi.kaccayana`)
     for Pāḷi and Pāṇini's *Aṣṭādhyāyī* (`kavi.panini`) for Sanskrit. These deterministically resolve euphonic sandhi,
     unbundle multi-word compounds (*samāsa*), undo secondary affixation with reverse *vuddhi* (*taddhita*), deconstruct
     verbal participles to root + affix (*kita/kṛdanta*), and map syntactic case government (*kāraka*).
   - **Exhaustive Lexical Lookups**: The Digital Pāḷi Dictionary (`dpd.db`) and Cologne Digital Sanskrit Dictionaries
     (Edgerton BHS, Monier-Williams, Apte) supply exact lemmata, inflection tags, and attested meanings for every token.
   - **Deterministic Checker**: A rule-based linter (`lint.py`) mechanically enforces mandatory technical terms,
     restores untranslated personal/place names in stem form, protects honorifics, avoids Victorian/archaic renderings
     (see [`docs/words-to-avoid.md`](docs/words-to-avoid.md)), and flags dropped particles.
2. **Neural Translation (an LLM fed and checked by the symbolic layer)**:
   - **Stage 1, free translation**: The model is given the whole text with the hints, the glossary and the rules that the
     symbolic layer builds from its analysis, and writes the best natural translation it can. Nothing constrains its
     free flow.
   - **Stage 2, grounded analysis**: The model is never asked to analyse a word from unguided parametric memory. It is
     fed the exact candidate table the symbolic engines produce, and chooses for each word the parse the sentence's
     grammar requires and its meaning in that form. This gives lines 2 and 3 of the interlinear.
   - **Stage 3, the final line**: The model rewords and restructures Stage 1's free translation so that it agrees with
     Stage 2's analysis, as natural idiomatic English, and may refine it in an agentic loop until no sentence improves.
   - One model (`qwen3.8:27b-mlx` by default) runs all three stages; a model can be set for each stage.

---

## The pipeline

Kavi runs one three-stage pipeline whichever output is asked for. It always produces the interlinear analysis;
`--interlinear` only chooses which page `-o` writes (the plain English by default). Each stage is given as much context
as the model can hold: only the context window and the output limit ever split a text, and a short text such as the
Heart Sūtra is three single passes. Thinking is on for Stages 1 and 3 and off for Stage 2 on the calibration model
(`--think` sets it on, off, or a level the model knows); the improvement loops tune the level per model and stage.

1. **Stage 1: a free translation of the whole text.**
   - The model receives the whole text in one piece, in the work's own paragraphs and verse lines: no blocks, no
     numbering, no chunks. The prompt gives it everything the rules and approach offer for translating well: the
     conventions (honorifics and names untranslated, *Thus heard by me*), the glossary's renderings for the terms in the
     text, the names and honorifics, the words of address, and the hints, which stand ON the words of the text because a
     hint on the word is obeyed where a rule far from it is read by chance: each particle and oblique pronoun followed by
     its English in braces, fused words split with `·`, long compounds shown as their members (a member the glossary rules
     on followed by its ruled English; a plural list joined by `+`), the case word of a name in an oblique case, the
     sentence ends of a paragraph as full stops, and the word that closes an abbreviated list braced. (The compound and
     junction hints are Sanskrit only; Pāḷi is not yet measured. An edition that marks its vowel junctions with a
     circumflex, `nâpi`, has every marked word shown as its parts and cut there by the lexicon; its unmarked words are
     never cut: `docs/sanskrit-scope.md` §6.)
   - It answers in plain text, in free flow. Python then removes the hint marks, mends what the models do on every run
     (a glossary stem left as the source word, a name in backticks, a supplied word in square brackets, American
     spelling), checks that the translation is complete (a reply cut at its limit is continued), and keeps it as the
     Stage 1 text.
2. **Stage 2: lines 2 and 3 of the interlinear.**
   - The model is shown, for every word of every sentence, the lexicon's candidate readings with their meanings, and it
     writes the word's form and its gloss: the dictionary meaning in the reading the sentence requires, with the
     preposition its case needs, the glossary's renderings, names and honorifics bare. It sees the original text and the
     lexicon's data and nothing else: no translation, and it writes no sentence.
   - **Line 2, the parse, is the lexicon's first candidate for every word** (`--parse-policy`, default `auto`: `lexicon` for
     Sanskrit, `model` for Pāḷi, which is not measured). Measured on the Heart Sūtra over eight runs, the model's choice
     among the candidates was right for none of about seventy departures from the lexicon's order; the lexicon's rules
     (Pāṇini's junctions, Edgerton's hybrid forms, the dictionaries' weights) were improved until its first candidate was
     right for every word it has the reading for. The model's number is still asked for, kept in `calls.jsonl` and
     counted in the report; `--parse-policy model` restores the model's choice. Python turns the chosen readings into the
     textbook's symbols.
   - **Line 3, the glosses, is the model's work**, mended in code where a model does the same thing every run (a particle
     glossed "is" takes its own sense; a misspelt glossary rendering inside a longer gloss is mended; Australian spelling),
     and a second short call asks again, once, for the compound glosses that end in a noun of action in Sanskrit order
     ("knowledge exhaustion": "exhaustion of knowledge"; `--no-compound-check` switches it off).
   - Thinking is off for Stage 2 on the calibration model: the same errors at three times the time.
3. **Stage 3: line 4, by surgical edits grounded on Stage 2, as an agentic loop.** Stage 3 never rewrites the
   translation. It reads Stage 2's output, and every change it makes rests on a grammar or word-meaning issue that
   Stage 2 identifies for a specific word (the author's definition of a surgical edit); everything else stays as
   Stage 1 wrote it.
   - The text is Stage 1's own: one short call copies, for each numbered sentence, the words of the free translation
     that render it, and the code takes them from Stage 1's text character for character. There is no draft: a
     sentence that gets no edit is Stage 1's sentence, unchanged.
   - The model is given the whole text, Stage 1's translation and, for every sentence, its source line carrying the
     hints Stage 1 had, Stage 2's analysis, the sentence's own words, the problems the code's checks found in them,
     and the Check lines the code makes from line 2 and the lexicon that the sentence does not already satisfy. It
     answers with a list of edits. Each names its sentence, the word of the original it rests on, whether the issue
     is that word's grammar or its meaning, the fault (what the analysis shows and what the sentence says instead),
     and gives the sentence with the mend made.
   - The code refuses an edit that names no word of that sentence's Stage 2 analysis, or neither its grammar nor its
     meaning: a change with no ground in Stage 2 is not made. For the rest it works out what changed and keeps that
     with the edit. An edit is as large as its fault: a word, a phrase, or a complete sentence. English that is sound
     but could be put differently is no ground. A heading, and a line that only repeats it, is a title and is never
     edited; a sentence the free translation left out is written from its analysis.
   - The code's checks run on every edited sentence: the formula of an abbreviated list, a list's items, a
     nominative made an object, a genitive made the subject, a describing compound written as 'is' with the bare
     noun, a rendering lost, an item said twice, a meaning of the analysis pasted word for word, a source word left
     in. An edited sentence with more problems than before, with a pasted meaning, or with more words taken out than
     a left-out formula needs is put back. For the others a judge says whether the edited sentence is sound English
     and whether it says more of the original than the sentence before, the same in other words, or less; it stays
     when it is sound and says more (or the same with fewer problems). The judge never sees why an edit was made.
   - A sentence whose edit was put back is told to the model once for each kind of reason and asked again; then only
     the sentences that still have a problem go to the edit call again. The loop stops when no sentence has one or
     nothing was kept. Every edit, its ground, what it changed, every refusal and every verdict is kept
     (`stage3.edits.json`, `stage3.passes.json`).
   - No word of the free translation is left out: words that the copy call gave to no sentence go to one by their place. A sentence of the free translation that is divided
     between two numbered sentences is decided as one: the model is told so under each part, an edit that breaks it at the join is put back, and the judge is given the parts
     together (iteration 6).
   - Stage 3 never reads a reference translation. It must be objectively better than Stage 1, judged for comprehensibility
     as well as accuracy; if it is not, its design is rejected and redone. **Status (2026-11-22): this is the sixth
     design (D6), after five iterations. D1 to D3 were rejected under that rule on the Heart Sūtra; D4 passed it (16
     passing sentences against Stage 1's 10, none worse) but began with a draft that rewrote every sentence; D5
     grounded every edit on Stage 2 at the author's word but kept two edits that made a sentence worse; D6 keeps the
     grounding with other mechanics: its iterations 1, 4 and 5 passed the rule, iteration 4's audit found two edits
     larger than their fault, and iteration 5 mended that (17 passing sentences against Stage 1's 12, none worse; its
     audit: the run keeps the author's definition of a surgical edit). Stage 3 was frozen at D6 iteration 5; iteration 6 (2026-11-23, at the author's word) mends two faults that a later run on another draw of Stage 1 showed, and has not yet been graded by a reviewer. The
     running record is `docs/eval/Prajñāpāramitāhṛdayasūtra-loops/loop.md`.**
4. **The pages.**
   - **Interlinear** (`--interlinear`): the textbook's four-line form: source sentence, grammatical symbols, word glosses,
     and the English line.
   - **Plain English** (default): the same Stage 3 lines without the analysis, preserving the original layout,
     paragraphing, headings and verse breaks.
   - **Stage 1 text**: the free translation, as the model wrote it.
   - Every run keeps each stage's output, every model call (with the model's thinking) and the time of every stage and call (see [Kept files](#kept-files-of-a-run)).
5. **Self-sufficiency.** Kavi needs only the original text, the lexicon, the glossary, the rules and the model. A
   reference translation, used to evaluate Kavi, is made separately and Kavi never reads it.

---

## What the redesign retired

Until 2026-11-14 `kavi translate` ran an earlier three-stage pipeline that differed from the design above, and the code
for it has been removed:

1. **Stage 1** translated numbered segments in chunks of about 400 source words, one output line per segment.
2. **Stage 2** analysed each sentence and also wrote a sentence from the Stage 1 draft, which replaced the draft unless it
   was plainly wrong.
3. **Stage 3** was a review loop: a reviewer model (opt-in) listed issues for a verse or paragraph at a time, the
   translator revised a segment only for an issue listed, and a revision replaced the line only as a verified small edit
   (the overlap gate).

On the Prajñāpāramitāstotra that Stage 3 ended level with Stage 1 and never better
(`docs/eval/Prajñāpāramitāstotra-stage23-loops.md`): of 42 lines it left 22 right, 20 misleading and 0 against the
conventions at its best, against Stage 1's 23, 18 and 1, and 19 of its 20 misleading lines were Stage 1's errors left
standing. Under the rule that Stage 3 must beat Stage 1, it would have been rejected. The retired flags are `--rounds`,
`--model-review`, `--batch-words`, `--review-model`, `--translate-model`, `--dual-resident`, `--release-translator`,
`--stage1` and `--max-tokens`; the retired environment variables are `$KAVI_TRANSLATE_MODEL`, `$KAVI_EVAL_MODEL` and
`$KAVI_RELEASE_TRANSLATOR`.

---

## Roadmap: the redesign

The plan is `docs/pipeline-redesign-plan.md`; its progress is in `docs/pipeline-redesign-log.md`.

| Phase | What | State |
| :--- | :--- | :--- |
| A | Limits and thinking: the model's own context window, a per-call output limit, a thinking level per stage, and a chunk planner that splits a text only when the context or output limit forces it | built, tested with fake models |
| B | Stage 2: lines 2 and 3 from the original text and the lexicon only (no sentence, no translation) | built, tested |
| C | Stage 1: the free translation of the whole text, with each hint section separately switchable | built, tested |
| D | Stage 3: numbered lines from the whole text, Stage 1 and Stage 2, with the agentic loop (redesigned five times in its loop: the code is design D6 after its fifth iteration, surgical edits each grounded on a Stage 2 entry) | built, tested; D4 passed its reviewer's rule on the Heart; D5 rejected; D6 passed in its iterations 1, 4 and 5; iteration 6 (two mends, 2026-11-23) is not yet reviewed |
| E | Orchestration: stopping after a stage, kept run files, `kavi prompt`, the CLI and the app, with the retired settings and flags removed | built, tested |
| F–H | A first run on the Heart Sūtra, its reference translation, and the improvement loops for each stage | approved 2026-11-14; the reference, the Stage 2 loop (12 iterations) and the Stage 1 loop (4 iterations) are done and frozen; the Stage 3 loop had three designs rejected, stopped for the author's decision (`docs/eval/Prajñāpāramitāhṛdayasūtra-loops/stage3/STOP-REPORT.md`) and went on with a fourth on their word; D4 passed (iteration 1) and its pages were delivered and read; at the author's word Stage 3 was then made surgical (every edit grounded on a grammar or word-meaning issue of Stage 2: D5, rejected on its first run, then D6, five iterations, frozen at the fifth: 17 passing sentences against Stage 1's 12, and its reviewer's audit says the run keeps that definition) (`loop.md` is the running log; the write-up is `docs/eval/Prajñāpāramitāhṛdayasūtra-calibration.md`) |
| I | Documentation and skills | written; aligned to the code as frozen (2026-11-22) |
| J | The final run on the default model, and delivery of the Heart Sūtra's pages | done 2026-11-22: the final run on `qwen3.8:27b-mlx` with the frozen code (19 of 21 sentences pass in a reading no reviewer has checked, against the calibration model's 17 by its reviewer) and its two pages written to the delivery repository, uncommitted, for the author to read; replaced on 2026-11-23, at the author's word after reading them, by the pages of a rerun with six more glossary terms and one emended sentence, and later that day by the pages of the same three stages run with Claude answering the model's calls |

How the stages are improved: each stage is improved by loops against a reference translation made separately, by the best
available model at maximum effort (Kavi never reads a reference). Stage 2 is improved, lexicon included, until lines 2
and 3 are correct. Stage 1 is improved by enriching its prompt's context. Stage 3 must be objectively better than
Stage 1 on accuracy and comprehensibility, or it is rejected and its prompt redesigned. Every intermediate output is
saved and every step is timed.

---

## Why MITRA Models Were Abandoned

Previous versions of Kavi used Dharmamitra's `buddhist-nlp/mitra-qwen35-translate` (9B) paired with `mitra-qwen35-it`.
Through extensive evaluation across canonical Pāḷi suttas and Sanskrit texts, the two-model MITRA setup proved
unviable and was abandoned for the following reasons:

1. **Inability to Follow Strict Instructions & Negative Constraints**:
   - `mitra-translate` is a translation-completion model rather than a general instruction-following agent. Despite
     explicit prompts and negative constraints, it persistently lapsed into Victorian / Pali Text Society (PTS)
     conventions: translating *sambodhi* as "enlightenment" (strictly forbidden by author ruling; must be *full awakening*),
     *dukkha* as "suffering" (must be *dissatisfaction*), *evaṃ me sutaṃ* as "Thus have I heard" (must be *Thus heard by me*),
     and translating personal names or titles (rendering *bhagavā* as "the Lord" or "the Blessed One").
2. **Breakdown of the Agentic Self-Improving Loop**:
   - The intended design was for a review model to critique the draft and for the translator to incrementally revise its
     work. However, `mitra-translate` could not take structured review critique (e.g. "Do not translate *bhagavā*; use
     *dissatisfaction* for *dukkha*") and apply targeted corrections. It either ignored the critique completely or
     regenerated unrelated text with fresh hallucinations.
3. **Superiority of a Unified 27B Model in an Agent Harness**:
   - Modern 27B instruction models (specifically **Qwen 3.8 27B**) possess the reasoning capacity to simultaneously
     respect dictionary analysis tables, obey mandatory glossary constraints, output valid machine-readable JSON for
     interlinear tokens, and revise their own drafts in response to reviewer critique.
   - Replacing the fragile two-model pipeline with a single unified model running an agentic critique loop produced an
     immediate, dramatic improvement in translation literalness, accuracy, and glossary compliance.

### Evaluation of Alternative Models

We empirically benchmarked candidate architectures on Apple Silicon unified memory:

* **Qwen 3.8 27B** *(the default: as an MLX checkpoint until 2026-11-13, and as `qwen3.8:27b-mlx` on Ollama since 2026-11-14)*: Exceptional instruction adherence (100% compliance on tested glossary rulings),
  emits clean JSON without markdown wrappers, and sustains a steady 15–20 tokens/sec.
  In the comparison of five models on the Stage 1 draft of a Sanskrit hymn (`docs/eval/Prajñāpāramitāstotra-comparison.md`; made on the earlier, segment-aligned Stage 1, to be redone on the redesigned stages) it
  took half the time of the most accurate model for nearly as many lines right (22 of 42 against 23), with more lines that
  mislead (14 against 6): the author's choice of speed.
* **Gemma 3 27B** (*bf16*): In unquantised bf16 (~54 GB), memory bus bandwidth limits generation to **3–5 tokens/sec**
  (4x slower than Qwen). Furthermore, it suffers from conversational verbosity, appending unsolicited breakdown
  commentary that disrupts automated parsers.
* **Gemma 4 26B-A4B** (*MoE*; as `gemma4:26b-mlx` on Ollama the default on 2026-11-13 and still the fastest choice, `--model gemma4:26b-mlx`; the redesign's calibration runs and improvement loops use it for that speed, and the final run uses the default; the findings below are from the earlier MLX bake-off): Extremely fast (50–80 tokens/sec), but its 4B active parameter budget lacks the capacity
  for classical languages. It suffers from severe undertranslation (leaving strings of raw Pāḷi words untranslated),
  stem truncation (dropping compound affixes), and markup leakage.
* **Gemma 4 31B** *(`--model gemma4:31b-mlx`, the most accurate and most consistent in the comparison of 2026-11-14)*: Capable instruction following (12–14 tokens/sec in 4-bit), but defaults to internal reasoning
  channels (`<|channel>thought`) that require aggressive regex stripping, and in bf16 is memory-bound (~3 tokens/sec).
  Through Ollama with thinking off (kavi's setting) no reasoning channel appears. In that comparison it had the fewest lines
  that mislead and gave the same draft twice running, at about ten tokens a second: twice the default's time and five times
  that of `gemma4:26b-mlx`.

---

## Dual Grammatical Rule Engines

Kavi incorporates codified classical grammar engines for both Pāḷi and Sanskrit:

### 1. Pāḷi: Mahākaccāyana's *Kaccāyanabyākaraṇaṃ* (`src/kavi/kaccayana.py` & `src/kavi/sandhi.py`)
Codifies rules from the eight chapters of Kaccāyana (as published on [kaccayana.github.io](https://kaccayana.github.io)):
* **Sandhikappa (§1–§51)**: Elision of vowels (§12 *sarā sare lopaṃ*, §13 *vā paro asarūpā*), qualitative changes (§14),
  lengthening (§15), consonantalization (§17–§18), euphonic augments (§35 *y-v-m-d-n-t-r-l-ḷ*), and prefix assimilation
  (§44 *abbho abhi*, §45 *ajjho adhi*, §47 *atissa canatassa*).
* **Nāmakappa (§52–§270)**: Consonant declension and the *mano-gaṇa* class (§197–§205: *manas*, *cetas*, *tapas*, *yasas*,
  *tejas*, *vācas*, *āyus*) inflecting with nominative `-o`, instrumental `-asā`, genitive `-aso`, and compound stem `-o-`.
* **Kārakakappa (§271–§315)**: The six *kārakas* (*kattā* agent §281, *kamma* patient §280, *karaṇa* instrument §279,
  *sampadāna* recipient §276, *apādāna* source §271, *okāsa/ādhāra* location §278) and case government rules (§287 *saha*,
  §294 *namo*, §282 fear verbs, §298 continuous duration, §313 locative absolute).
* **Samāsakappa (§316–§343)**: Compound member inflection elision (§317), stem reversion (§318), *mahanta* $\rightarrow$
  *mahā* (§330), negative *na* $\rightarrow$ *a-/an-* (§333), and *samāsānta* final stem changes (§335: *rāja* $\rightarrow$
  *rājan*, *sakha* $\rightarrow$ *sakhi*, *akkha* $\rightarrow$ *akkhi*).
* **Taddhitakappa (§344–§405)**: Reverse *vuddhi* (§396, §400: `ā` $\rightarrow$ `a`, `e` $\rightarrow$ `i`, `o` $\rightarrow$ `u`),
  and secondary suffixes: `-ika` (§350), `-tta`/`-tā` (§361), `-vantu`/`-mantu` (§364), `-ī` (§367), `-maya` (§372),
  and adverbs `-to` (§393) and `-so` (§394).
* **Kibbidhānakappa (§524–§623)**: Primary verbal derivations: present participles in `-anta`/`-māna` (§527), gerundives in
  `-tabba`/`-anīya` (§528), agent nouns in `-aka`/`-tar` (§531–§532), past participles in `-ta`/`-na` (§555–§556),
  infinitives in `-tuṃ` (§561), and absolutives in `-tvā`/`-ya` (§563, §597).

### 2. Sanskrit & Buddhist Hybrid Sanskrit: Pāṇini & Edgerton (`src/kavi/panini.py`, `src/kavi/bhs.py`)
* **Pāṇini's *Aṣṭādhyāyī***: Ac-sandhi (6.1), hal-sandhi (8.2–8.4), visarga/rutva sandhi (6.1, 8.2–8.3), retroflexion (*ṇatva*
  8.4.1–2, *ṣatva* 8.3.59), *cvi* formations (5.4.50), *samāsānta* stem changes (5.4.68–154), initial *vṛddhi* in *taddhita*
  (7.2.117), and `-tṛ` agent nouns (3.1.133).
* **Edgerton's BHS Grammar**: 48 codified Buddhist Hybrid Sanskrit morphophonemic rules with section citations.
* **Cologne Dictionaries**: Integrated SQLite lookups across Edgerton's *BHS Dictionary*, Monier-Williams (1899), and Apte (1890).

---

## Models

The default model is **`qwen3.8:27b-mlx`**, served by a local [Ollama](https://ollama.com): `kavi setup --models` runs
`ollama pull qwen3.8:27b-mlx`, and `kavi doctor` says whether the server answers, has the model and what context window
it offers. The server is `$OLLAMA_HOST` (default `127.0.0.1:11434`).

- **Context.** Every request asks for the model's own maximum window, read from the server (262,144 tokens for the models
  tried), because Ollama's own default is small and cuts a longer prompt without a word. `--context-tokens N` (or
  `$KAVI_OLLAMA_NUM_CTX`) names another; it is one value for a whole run, because a different one makes Ollama reload the
  model. A window costs memory only where it is used.
- **Reply limit.** Each call asks for what its work needs: the reply, a quarter to spare, room for the model's thinking
  (`--thinking-headroom`, default 16,384 tokens) and a margin, within the window. `--max-output-tokens N` is a hard cap
  (none by default).
- **Thinking.** On for every stage. A model's setting is on or off (gemma) or a level (qwen3.8: low, medium, xhigh);
  `--think LEVEL` sets all three stages and `--think1`, `--think2`, `--think3` one. A call that thinks is sampled as its
  model's makers specify (gemma: temperature 1.0, top_p 0.95, top_k 64; qwen: 0.6, 0.95, 20) with a fixed seed (`--seed`,
  default 20261114: the same prompt and seed give the same answer), because greedy decoding makes a thinking model circle through
  its drafts until its token budget is gone (measured on gemma4:26b-mlx: three calls of the Heart Sūtra spent their whole budget
  thinking and wrote nothing); `--greedy-thinking` turns that off. A call that does think its whole budget away and writes no answer is
  asked again without thinking, and `run.json` counts it (`thinking_overruns`). A call that does not think is greedy.
- **A model per stage.** `--model` is the model of every stage (or `$KAVI_MODEL`); `--model1`, `--model2`, `--model3`
  (or `$KAVI_STAGE1_MODEL` and the others) name one stage's own. A model several stages name is loaded once.
- **Structure.** Stage 2 asks the server to hold its reply to a JSON schema, so a model cannot answer in prose or run on
  to the limit; Stages 1 and 3 answer in plain text.

The improvement loops of the plan use the fastest model, `gemma4:26b-mlx`; the default runs the final step.

A model is named in one of two ways:

| Name | Host | Example |
| :--- | :--- | :--- |
| an Ollama name with a tag (or `ollama:NAME`) | the Ollama server | `qwen3.8:27b-mlx`, `gemma4:31b-mlx`, `gemma4:26b-mlx` |
| a local folder or a Hugging Face `org/repo` | MLX, loaded in kavi's own process | `mlx-community/Qwen3.8-27B-bf16` |

`kavi setup --bits 8` (or `4`) fetches the MLX Qwen 3.8 27B checkpoint at that quantisation instead.

---

## Data

* **Pāḷi Data**: Place `dpd.db` (CC BY-NC-SA 4.0, Bodhirasa Bhikkhu) and `deconstructor_output.json` in `./data/`
  (or set `$KAVI_DATA_DIR`). Download from https://github.com/digitalpalidictionary/dpd-db/releases.
* **Sanskrit Data**: Run `uv run kavi setup --sanskrit` to download Vidyut's kosha and Cologne dictionary files
  into `./data/` and compile `./data/sanskrit.sqlite`.

---

## Install and Run

```bash
uv sync                                          # Python 3.12, mlx-lm, streamlit, vidyut
uv run kavi setup                                # download lexical data and pull the default model with Ollama
uv run kavi doctor                               # verify data and model status
uv run kavi translate sutta.md -o sutta.en.md    # the plain English of the whole pipeline
uv run kavi translate sutta.md --interlinear -o sutta.interlinear.md   # the 4-line textbook interlinear
uv run kavi translate --lang sa heart.md         # Sanskrit / Buddhist Hybrid Sanskrit
uv run kavi prompt --stage 1 sutta.md            # the exact prompt Stage 1 would send (no model is run)
uv run kavi app                                  # Streamlit interface
```

### Key CLI flags

`kavi translate [FILE...]` (files, a directory, `--text` or stdin):

| Flag | What |
| :--- | :--- |
| `-o FILE` | Write the plain English (or, with `--interlinear`, the four-line interlinear) here. The pipeline makes both either way. |
| `--en FILE`, `--first-pass FILE` | Also write the plain-English page, or the Stage 1 page (the free translation). |
| `--table FILE`, `--report FILE` | Also write the word-analysis table, or the run report (each stage's facts, every unit's analysis, the checker's findings and Stage 3's warnings). |
| `--until 1\|2\|3` | Stop after a stage: 1 the free translation, 2 the analysis (it does not depend on Stage 1), 3 everything (default). |
| `--keep DIR` | Where the run's files are kept (default `~/.cache/kavi/runs/<time>-<name>/`; one sub-folder per input for several). |
| `--stage1-from F`, `--stage2-from F`, `--stage3-from F` | Use a recorded stage (Stage 1's text, `stage2.json`, Stage 3's numbered lines) instead of running it. The pages are built from it by the same code. |
| `--no-refine`, `--stage3-passes N` | Stage 3's first edit pass alone, unjudged; or the backstop on its further edit passes (default 3, reported if reached; 0 is the first pass alone). |
| `--stage3-align` | Stage 3 also asks, word by word, which words of the analysis a sentence has no English for, and shows each as a problem to mend (off by default: it finds them; the mends it prompts are not yet safe). |
| `--model M`, `--model1 M`, `--model2 M`, `--model3 M` | The model of every stage, or of one. |
| `--think LEVEL`, `--think1 LEVEL`, `--think2 LEVEL`, `--think3 LEVEL` | Thinking: `on`, `off` or a level name the model knows. |
| `--greedy-thinking`, `--seed N` | Decode a thinking call greedily too (the default samples it as its makers say); the sampling seed. A call that does not think is at temperature 0, which on this host (Ollama, MLX) does not repeat exactly. |
| `--parse-policy auto\|lexicon\|words\|model` | Stage 2: who decides a word's reading: the lexicon's first candidate always (`lexicon`), the first unless the model's number names another word (`words`), or the number the model gave (`model`); `auto`: `lexicon` for Sanskrit, `model` for Pāḷi. |
| `--no-compound-check` | Stage 2 (Sanskrit): do not ask again, in a short second call, for compound glosses in Sanskrit order. |
| `--context-tokens N`, `--max-output-tokens N`, `--thinking-headroom N` | The window each request asks for, a hard cap on a reply, and the room a call has for thinking. |
| `--glossary FILE` | Technical terms glossary (default `src/kavi/glossaries/default.txt`; `none` to disable). |
| `--plain-terms` | No first-use `term` (gloss) wrapping in the English. |
| `--stage1-off NAMES` | Switch off sections of Stage 1's prompt (`rules`, `glossary`, `names`, `address`, `particles`, `fused`, `meanings`, `constructions`). |
| `--lang pi\|sa` | `pi` Pāḷi (default) or `sa` Sanskrit and Buddhist Hybrid Sanskrit. |
| `--segments FILE...` | SuttaCentral segment JSON: the sentences and their numbers follow it. |
| `--no-cache` | Ignore and do not write the translation cache. |

`kavi prompt --stage 1|2|3 FILE` prints the exact prompt a stage would send for the text, built by the code that sends it
(`-o FILE` writes it; `--json` gives the messages). Stage 1 shows its first pass (a later pass is given the earlier
passes' replies); Stage 2 shows every pass; Stage 3 shows its first draft and needs `--stage1-from` and `--stage2-from`.
It is how a reference translation is made by hand with the same context the model has.

### Kept files of a run

Every run keeps, with no flag needed, in its `--keep` folder: `calls.jsonl` (every prompt, reply and thinking text, with
tokens, seconds and finish reason), `stage1.txt`, `stage2.json`, `stage3.pass<N>.txt` for each pass, `stage3.txt`,
`stage3.json`, `stage3.passes.json`, the three pages (`english.md`, `interlinear.md`, `stage1-page.md`), `report.md` and
`run.json` (the settings, each stage's facts and totals, and the run's seconds). They are written as they are made, so an
interrupted run keeps what it did. Use a fresh folder for each run: a rerun into the same one overwrites the files it makes and starts `calls.jsonl`
afresh, but leaves other files (more Stage 3 passes of a longer earlier run, say) where they were.

The cache (`~/.cache/kavi/translations.json`) holds only answers a model gave in full: Stage 2 by unit (independent of
Stage 1), Stages 1 and 3 by the whole input of the call, each keyed by model, thinking level and glossary.

---

## Licence

Code: CC0. The Digital Pāḷi Dictionary (DPD) is CC BY-NC-SA 4.0 (consulted, not redistributed). Vidyut is MIT.
Cologne Digital Sanskrit Dictionaries are CC BY-NC-SA 3.0 (consulted, not redistributed).
GRETIL's Sanskrit editions are CC BY-NC-SA 4.0: the English translations of the Prajñāpāramitāstotra in `docs/eval/`
(the reference and the model's Stage 1 draft; they hold no Sanskrit text) keep the edition's front matter with its
attribution and licence, and are under that licence, not CC0.

## Running kavi on other texts

`docs/running-kavi-on-other-texts.md` says how to run kavi yourself with the gemma model on a text other than the Heart Sūtra (the preflight, one command, `tools/kavi-gemma.sh TEXT.md sa`, how long it takes, what the run folder holds, how to judge a result, and what is not calibrated).
