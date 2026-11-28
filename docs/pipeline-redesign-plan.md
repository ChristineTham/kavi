# The kavi pipeline redesign: the complete plan (version 3)

**Status: APPROVED. You wrote "approve - execute plan" on 2026-11-14 at 19:05, after phases A to E (the new code) were built; phases F to J are being executed.** Before that you had said "The plan is not approved unless I actually say "approve"", and "i didnt approve the plan, i am asking for redesign and reimplementation before executing the plan". The build is logged in `docs/pipeline-redesign-log.md`, and so is the execution; I run through to the Heart Sūtra delivery and stop there for you to read it, unless something blocks me or a decision is yours. Nothing is committed unless you say. Everything uncommitted is safe in `.claude/snapshots/pre-redesign-2026-11-14.tgz` (before the build) and `pre-F-2026-11-14.tgz` (before the execution).

**Done before the build (no code had changed).** The snapshot; this plan; the rewritten CLAUDE.md, README, GEMINI.md (with its link AGENTS.md), `.agents/skills/` and the skill set, written early as documents at your request (`kavi-working-rules`, `kavi-pipeline-redesign`, `kavi-reference`, `kavi-stage1-loop`, `kavi-stage2-loop`, `kavi-stage3-loop`, `kavi-calibrate-text`, `kavi-deliver-text`); reading of the pipeline code; the first measurements on gemma4:26b-mlx (section 2.2). No code had changed at that point; the build is logged in `docs/pipeline-redesign-log.md`. The files of the old design (the earlier calibration skill, now in `kavi-calibrate-text/archive-old-design/`, `docs/eval/Catuṣpariṣatsūtra-loops/calibration.json` and two scripts) are superseded.

## 1. The specification (your words, grouped)

- **Pipeline.** "the pipeline always creates a translation via interlinear. This is mandatory. Whether the interlinear translation is output is a user option."
- **Stage 1.**
  - "a free form translation of the entire text, not segments. The only reason to chunk it would be for context size limitations." "You can build it by chunks, but the end result has to be an entire translation." "Stage 1 must end with the complete translation."
  - "you are supposed to give it hints, glossary etc. The prompt must allow it to generate the best possible translation given our rules and approach. The caveat is the text is given whole not in blocks or chunks."
  - "Do not compromise the model's free flow - this is what creates a bad translation."
  - "The whole point of the improvement loop in stage 1 is to incrementally improve the prompt so that enough context is given for a good translation."
- **Stage 2.**
  - "solely to do grammatical analysis and word lookups based on original text." "Stage 2 does not output a sentence."
  - "Stage 2 must generate correct lines 2 and 3 … If these lines are not correct you are supposed to incrementally improve stage 2. That was what the loop is for."
- **Stage 3.**
  - "take free form translation in Stage 1, and then reword or restructure to take into account stage 2. Therefore the output has to be a comprehensible English sentence." It "is allowed to rephrase, change the sentence structure etc. as long as it results in a natural idiomatic English sentence that is accurate with respect to the grammar analysis and word meanings."
  - "also given the entire text (along with stage 2 output) and asked to output text. Again, rely on the model's internal thinking process as much as possible."
  - "It's the interlinear output of Stage 3 that is broken by sentence. Stage 3 itself runs on a much bigger context." If the model has problems outputting interlinear, "get stage 3 to output just the text, and Python deterministically constructs the interlinear".
  - "Consider implementing Stage 3 as an agentic loop - it is allowed to run multiple times until there is no further improvement."
  - "Stage 3 does not use the ref translation, since that is only available during evaluation. When running kavi in production, it needs to be self sufficient. However, you evaluate the output of Stage 3 against your reference translation."
- **Context.** "the context should always be as wide as possible. The only thing limiting the stage should be context size and output token limitations. Ideally for something short like the Heart Sutra, Stage 1, Stage 2 and Stage 3 are all single passes."
- **Evaluator.** It "must test for comprehensibility as well as accuracy"; the output "must be in natural idiomatic English"; it "cannot pass an output that is worse than stage 1"; Stage 3 "must be objectively better than Stage 1, otherwise it is rejected completely and you need to redesign the prompt"; it is "incrementally improved by your loop".
- **The reference.**
  - "The approach used for Stage 1 is also used to generate the reference translation, however, it is executed by a subagent rather than model. The reference translation also effectively executes a version of Stage 2 and Stage 3 but as subagents rather than in code."
  - "This means Stage 2 is created even before the reference translation."
  - "the reference translation is always created using Fable 5.2 at max (or whatever the current best model is)".
- **Calibration.** "test on Heart Sutra (should be single pass), write the final outputs after executing the plan to meobtis-en, let me read before proceeding." "move back to the fastest model (gemma4-26b) since we have wasted so much time. We will switch back to default model for the final run."
- **Process.** The improvement loops use a runner subagent and a reviewer subagent, are cumulative, have no cap, and keep every stage's output: "remember all intermediate steps must be saved so we can access them later. Also all steps should be timed." Nothing is implemented before you approve the plan.

## 2. The design

### 2.1 Flow

```
original text
  |-- Stage 1: whole text + hints, glossary, rules ---------> free English (plain text)
  |-- Stage 2: whole text + lexicon data (nothing else) ----> lines 2 and 3 for every unit
  '-- Stage 3: whole text + Stage 1 + Stage 2 --------------> English, one numbered line per unit
Python: interlinear page, plain-English page, Stage 1 page
```

Stages 1 and 2 are independent of each other. Stage 3 needs both. The pipeline always runs all three stages and always builds all three pages. `--interlinear` only chooses which page `-o` writes.

### 2.2 Limits, thinking and chunking (every stage)

- **Context window:** the largest the model holds. The default is the model's reported context length, read from `/api/show` (`<architecture>.context_length`). gemma4:26b-mlx and qwen3.8:27b-mlx both report 262,144. Measured on gemma4:26b-mlx at that window: it loads in 2.6 s and holds 16 GB on the GPU, so the full window costs nothing extra there. qwen3.8:27b-mlx is measured the same way before the final run. `KAVI_OLLAMA_NUM_CTX` overrides. It is one value for the whole run, because changing it makes Ollama reload the model.
- **Output limit:** each call's `num_predict` is its expected reply, plus the room the model's thinking needs, plus a margin, capped by the context left after the prompt. The fixed 8,192 ceiling I set earlier is removed.
- **Thinking:** on for all three stages, because you want the model's own thinking relied on as much as possible. gemma4:26b-mlx has thinking on or off; qwen3.8:27b-mlx has low, medium and xhigh. Measured on gemma: thinking works, with and without a JSON schema, and the thinking text arrives in its own field. The level is tuned by the loops. The thinking text is kept in the call log, so a reviewer can see why the model wrote what it wrote.
- **One chunk planner for all three stages.**
  - A chunk's cost is prompt tokens, plus expected reply and thinking tokens, plus a margin. It is estimated from the real prompt text and corrected by the server's reported prompt tokens after each call.
  - If everything fits, there is one chunk: a single pass.
  - If not, the split falls at the largest boundary that works (between paragraphs; inside a paragraph only when one paragraph alone is too big).
  - At run time, a reply cut at its limit, or one with units missing, makes the chunk halve and redo.
  - No fixed word or segment batches anywhere.
- **Context carried across passes, only when a pass is forced:**
  - Stage 1: each later pass is given the earlier source and its translation as plain text, then the next part. The passes continue until the whole text is translated.
  - Stage 2: the whole source text, for disambiguation.
  - Stage 3: all of Stage 1's English, and the earlier passes' final English.
- **For the Heart Sūtra** each stage must come out as one chunk. If it does not, that is reported.

### 2.3 Stage 1: the free translation

- **Input:** the whole text in one piece, in the work's own paragraphs and verse lines, with markup stripped. No numbering, no labels, no blocks, no chunks.
- **Prompt:** an instruction to translate the whole text into natural idiomatic English, not line by line, merging, splitting and restructuring sentences as English requires. Then everything our rules and approach give the model to translate as well as possible, built from the lexicon's analysis of the text (Stage 2's choices are not used):
  1. the rules: honorifics and names untranslated, "Thus heard by me", the form `word` (English) for describing words of address, no commentary, Australian spelling;
  2. the glossary's renderings for the terms in this text;
  3. the names, titles and honorifics in this text;
  4. the words of address and the rule for writing them;
  5. the particles and pronouns with their English;
  6. fused words shown split;
  7. word meanings for unusual words;
  8. grammar notes for constructions the text uses.
- **The prompt builder keeps each of these as a separate, switchable section**, so the loop can add, remove or reword one at a time. Where the earlier Stage 1 loops found a hint obeyed only when it stands on the word, it stands on the word in the whole text, as an inline mark. The loop decides which marks stay.
- **Output:** plain text in free flow, not JSON.
- **Python afterwards:**
  - removes the marks, dots and braces from the reply (the current post-reply code, applied to the whole text);
  - checks completeness: a reply cut at its limit is continued from where it stopped, and a translation with fewer paragraphs than the source that is also too short for it is read as truncated, and the missing tail is translated in a further pass;
  - builds the Stage 1 page by matching Stage 1's paragraphs to the document's blocks when the counts agree, and gives the free text as it is when they don't.
- **Saved:** `stage1.txt`, the prompt with its section list and version, tokens, thinking.
- **The Stage 1 loop (H2)** improves this prompt's context, incrementally, until the context is enough for a good translation.

### 2.4 Stage 2: lines 2 and 3

- **Input:** each unit's words with the lexicon's candidate parses and dictionary meanings, the glossary's renderings, and the whole source text as context. No translation of any kind: not Stage 1's, not a draft.
- **Task:** for every word, choose the one parse the sentence's grammar requires (agreement, verb person and number, locative absolutes, compound members, sandhi parts) and give its dictionary meaning in that form, in one to four English words with the preposition the case needs. The model thinks first.
- **Output:** JSON `{"units": [{"n": "2.1", "words": [{"n": 1, "parse": 2, "gloss": "…"}]}]}`. No sentence field exists.
- **Python then:**
  - maps the parse to the textbook's symbols (line 2) and the gloss to line 3;
  - applies the line conventions: glossary renderings, names and honorifics bare, a describing vocative's gloss as its English alone, the case word reconciled with the case chosen;
  - re-asks a word the model skipped, then falls back to the lexicon's first reading and dictionary meaning (flagged `unanswered`).
- **Saved:** `stage2.json`.
- **The Stage 2 loop (H1)** improves the prompt, the code and the lexicon until lines 2 and 3 are correct.

### 2.5 Stage 3: line 4, as an agentic loop

- **Input:**
  - the whole source text;
  - Stage 1's whole translation;
  - Stage 2's output for every unit, shown readably (each word with its grammar and meaning, not the emoji symbols);
  - the rules and the glossary's renderings for the terms in the text;
  - the describing words of address as Stage 2 itself chose them.
- **Pass 0, the draft.** The instruction is short. From Stage 1's translation and Stage 2's analysis, write the final translation:
  - reword and restructure Stage 1's English so that it agrees with the grammar analysis and the word meanings, in natural idiomatic English;
  - give each source sentence or verse line its English on its own line, starting with that unit's number;
  - divide a sentence that spans verse lines across their lines, so that the lines read together as one sentence.

  The model thinks first. The output is text, one numbered line per unit (`2.1 …`).
- **Refine passes.**
  - The model gets the same inputs plus the current translation. It checks the translation against the source, the analysis and Stage 1, fixes errors of accuracy and unnatural English, changes only what needs changing, and returns the full numbered text. It thinks first.
  - A judge call (the same model, thinking on, no reference) looks at each unit that changed, with the source and the analysis, and says whether the old or the new version is better on accuracy and comprehensibility. Python keeps the better one for each unit.
  - The loop stops when no unit improved in a pass, or when a version recurs (an oscillation; the best-judged version is kept).
  - A backstop on the number of passes (default 6, the setting `stage3_passes`) guards against a runaway. It is reported if hit, and is not a design limit. `--no-refine` runs the draft alone.
  - Every pass's text and every verdict is kept in the run folder.
- **Python afterwards:**
  - reads the lines by their numbers; if a unit is missing, re-asks for the missing units once, with everything else as context;
  - then the deterministic conventions: the checker's mends (honorifics, glossary alternatives), the first-use `term` (gloss) wrapping (`--plain-terms` turns it off), mantra form, capital and full stop, placeholders;
  - then builds the interlinear.
- **Warnings, not gates.** Source words left in the English, negations, particles, copies of the source, grammatical tags, placeholders and duplicate lines are recorded in `report.md` as warnings for the loops. They never trigger a retry or a rewrite.
- **No reference is ever used,** at any pass or in the judge (2.6).
- **Chunks only if forced:** the whole text in one pass when it fits.
- **Saved:** every pass's `stage3.passN.txt`, the verdicts, the final `stage3.txt` and `stage3.json` (per unit, with the warnings).
- **Measured, not assumed.** In H3 the loops compare the draft alone with one, two and more passes, graded against the reference. The agentic loop stays only if it improves the output under the rubric of section 6. The reject rule applies to the final output.

### 2.6 Self-sufficiency

In production, kavi needs only the original text, the lexicon, the glossary, the rules and the model. Nothing from `docs/eval` is ever read by the code or placed in a prompt. The reference is read only by the evaluators: the loop reviewers and my scoring. A test runs the pipeline with `docs/eval` absent and fails if any path under it is read. The reference-making step (section 3) uses the reference's own Stage 1 and Stage 2 as inputs, never a finished reference translation.

### 2.7 Pages, kept files, commands

- **Interlinear page:** per unit, the source line, line 2, line 3 and line 4. A verse has lines 1 to 3 per verse line, then the stanza's English lines.
- **Plain-English page:** Stage 3's lines joined by block. **Stage 1 page:** as in 2.3.
- **Kept for every run, with no flag needed:**
  - `run.json` (settings, models, limits, thinking levels, chunk plans, tokens, seconds, finish reasons);
  - `stage1.txt`, `stage2.json`, every Stage 3 pass, `stage3.txt`, `stage3.json`, the three pages;
  - `calls.jsonl` (every prompt, reply and thinking text);
  - `report.md`.
- **Where:** `--keep DIR` chooses the folder. The default is `~/.cache/kavi/runs/<time>-<name>/`.
- **Every step timed, every intermediate output kept** (your words: "remember all intermediate steps must be saved so we can access them later. Also all steps should be timed."):
  - `run.json` times every stage inside a run (seconds, tokens, thinking tokens);
  - around it, every step of a calibration (each kavi run, each subagent task, each scan, each test run, each delivery step) is timed into `docs/eval/<STEM>-loops/timing.jsonl` by `log_step.py` (in the `kavi-calibrate-text` skill), and the totals by stage and kind go in the write-up;
  - every subagent's brief as sent, full report and final message is saved with the other outputs, in the repo and never only in scratch;
  - the build's phases are logged the same way: `docs/pipeline-redesign-log.md`, the raw outputs in `docs/pipeline-redesign-runs/<phase>/` and the times in `docs/pipeline-redesign-timing.jsonl`.
- **For the loops:** `--until 1|2|3`, `--stage1-from FILE`, `--stage2-from FILE` and `--stage3-from FILE` take a recorded stage file instead of running the stage. `--stage3-from` takes a recorded Stage 3 (numbered lines) and builds the interlinear and plain-English pages from it with the same Python code: it is how a reference's Stage 3 becomes its interlinear.
- **`kavi prompt --stage 1|2|3 FILE`** prints the exact prompt a stage would send. Stage 3 takes `--stage1-from` and `--stage2-from`. It shares the prompt builders with the pipeline, so subagents get precisely the context the model gets.
- **Cache:**
  - Stage 1 is keyed by the whole text, Stage 2 by unit (independent of Stage 1), Stage 3 by the whole input of its pass.
  - All are also keyed by model, glossary, thinking level and prompt version.
  - Only model answers are cached.
- **Settings:** `context_tokens`, `max_output_tokens`, a model and a thinking level per stage (default: the one `--model`), `stage3_passes`, `plain_terms`, the Stage 1 section switches.

### 2.8 Retired and kept

- **Retired:**
  - Stage 1's numbered per-segment format (the `[i]` lines, one output line per segment, the per-line echo retry) and its 400-word chunks.
  - Stage 2's sentence, its baseline rule and its gate (`grounded_fault`).
  - The per-unit review loop, its overlap gate (`is_strictly_better`, `regression`), the review and revision prompts and parsers, and the second "review" model role.
  - JSON replies for Stages 1 and 3.
  - Settings `max_rounds`, `eval_batch_words`, `review_segments`, `model_review`, `context_segments`.
  - Flags `--rounds`, `--model-review`, `--batch-words`, `--review-model`, `--dual-resident`, `--release-translator`.
- **Kept:**
  - segmentation and placeholders;
  - the lexicons and token analysis;
  - the glossary and the checker (`lint`);
  - the token rules of `_apply`;
  - the hint builders (kept names, words of address, glossary rules, particles, fused words), adapted from per-segment to the whole text;
  - the post-reply cleaning (`clean_reply`, `settle_braces`, `unwrap_unlisted`);
  - the first-use pass, the rendering, the cache file;
  - the Pāḷi and Sanskrit paths.

## 3. The reference (how it is made)

The reference of a text is the pipeline's own approach run by subagents instead of the local model and code. It is always made by the best available model at maximum effort: today Fable 5.2 at max (`model: "fable"`, `effort: "max"`), and whatever is best when a reference is made. The reviewers that check it use the same.

1. **Prompts.** `kavi prompt --stage 1 FILE` and `--stage 2 FILE` print the exact prompts the model would get (hints, glossary, rules, text). A subagent gets its prompt as its whole task. The subagents never see any kavi model output for the text.
2. **Reference Stage 1 and reference Stage 2, in parallel.** Neither depends on the other. Outputs in `docs/eval/<STEM>-ref/`: `stage1.txt` (the free translation of the whole text) and `stage2.json` (lines 2 and 3 for every unit).
3. **Review of each,** by an independent reviewer subagent against the original text. Stage 1 is checked for accuracy and comprehensibility; Stage 2 word by word (PARSE, GLOSS, CONV). Corrections are made by the subagent that wrote it, resumed. Both are then frozen. Stage 2 is frozen before the translation is made, because it is an input to it.
4. **Reference Stage 3.** `kavi prompt --stage 3 FILE --stage1-from … --stage2-from …` prints its prompt: the whole text, the frozen reference Stage 1 and Stage 2, and the rules. The subagent writes the final translation as numbered lines. Python builds the reference interlinear and the plain English (`kavi translate … --stage3-from`). The plain English is **the reference translation**: `docs/eval/<STEM>-ref.md`, with `docs/eval/<STEM>-ref/interlinear.md`.
5. **Review of the reference translation** by an independent reviewer subagent against the original text. Corrections, then frozen.
6. **Texts that already have references:**
   - The Heart Sūtra's is yours. To test the method, I also make the Heart's reference by this process and compare it with yours. If the agreement is high, the method is trusted for the other texts.
   - The hymn keeps its translation reference and gets a reference Stage 2 from this process.
   - The Catuṣpariṣat gets all three.
7. **References are frozen before any model loop starts.** A reference found wrong during a loop is corrected openly (recorded), never silently.

## 4. The calibration set-up (the Heart Sūtra)

- **Text:** the Heart Sūtra only: `~/Repositories/Sanskrit/dsbc/texts/romanized/sūtrapiṭaka/prajñāpāramitā/Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md`. Each stage is expected to run as one single pass.
- **Model:** gemma4:26b-mlx, the fastest, for every calibration run and loop. The default stays qwen3.8:27b-mlx in the code and is used for the final run.
- **Your references:**
  - the translation is `data/reference_heart_sutra.md`;
  - your corrected interlinear is still to be located: the buddhavacana site has a built Heart folder (`~/Repositories/Pali/buddhavacana/dist/sanskrit-texts/heart`), and its source is in that repository. If it cannot be read into the shape of `stage2.json`, Stage 2 is graded by the reviewer against the reference Stage 2 instead.
- **Not treated as references:** the Heart pages already in `meobtis-en` (committed 9 and 10 November), `data/eval_heart/heart_sutra_base_translation.md` and `out/heart-sutra-interlinear.md` are earlier kavi output, unless you say otherwise.
- **Delivery.** The final run's interlinear and plain English replace the Heart pages in `meobtis-en` (`interlinear/` and `en/`, under `sūtrapiṭaka/prajñāpāramitā/`). The committed pages are first backed up in `docs/eval/Prajñāpāramitāhṛdayasūtra-loops/previous-meobtis/`, and git can restore them too. Then I stop, and you read them.
- **Later texts** (the hymn, the Catuṣpariṣat) only on your word, after you have read the Heart.

## 5. The steps

Each step lists what it does and when it is done. Tests are run with `uv run python -m pytest -q`, and I check the exit code. At the end of each phase I send a short progress note without stopping. One kavi run at a time. Every step is timed and every intermediate output is kept in the repo (section 2.7).

**Phase A: foundations (no change in behaviour yet)**
- **A1.** Write `docs/pipeline-design.md` from sections 1 to 4, and put a pointer and status in CLAUDE.md. Done when both exist.
- **A2.** Limits and thinking.
  - `ollama.py` reads the model's context length from `/api/show` and sets `num_ctx` to it.
  - `Reply` records `prompt_tokens`, `num_ctx` and `num_predict`.
  - `Settings` gains `context_tokens`, `max_output_tokens`, a model and a thinking level per stage, and `stage3_passes`.
  - The chat call accepts a thinking level (a boolean for gemma, low, medium or xhigh for qwen).
  - The measurements of 2.2 are recorded; qwen's are taken before the final run.
  - Done when the code is in, with tests.
- **A3.** `chunks.py`: the token estimator, the planner, the halving split. Tests: a single pass when it fits; splits at paragraph boundaries; a split inside a paragraph only when it alone is too big; halving after a cut reply.

**Phase B: Stage 2**
- **B1.** `interlinear.py`:
  - a new `analysis_prompt` (units, candidates, glossary, whole-source context), `ANALYSIS_SCHEMA` and `parse_analysis`;
  - the `translation` field, the baseline rule and the `initial_draft` and `context` arguments are deleted.
- **B2.** `pipeline.py`: `Translator.stage2(units)`. It plans the chunks, makes the calls, parses, re-asks missing words and falls back as in 2.4. It applies the token rules (`_apply_tokens`: the token half of `_apply`, with nothing read from Stage 1).
- **B3.** Tests: Stage 2's prompt contains no translation text (checked with a planted fake draft); the schema has no sentence field; missing words are re-asked; the fallback works. Done when green.

**Phase C: Stage 1**
- **C1.** New `stage1.py`:
  - the plain text builder (markup stripped; paragraphs and verse lines as the work has them);
  - `free_prompt`, with the sections of 2.3 separately switchable and the hint builders applied to the whole text;
  - the post-reply cleaning;
  - the completeness checks and continuation passes;
  - the paragraph matching for the Stage 1 page.
- **C2.** Tests: single pass when it fits; passes only by the limits; later passes carry the earlier source and translation; a cut reply is continued; a truncated translation is completed; each section can be switched off; the marks are cleaned from the reply.

**Phase D: Stage 3**
- **D1.** New `stage3.py`:
  - `final_prompt` (the whole text, Stage 1's translation, Stage 2's output in readable form, the rules);
  - the numbered-line parser;
  - the re-ask for missing units;
  - the conventions passes of 2.5;
  - the warnings.
- **D2.** Tests: the prompt carries the whole text, Stage 1's whole translation and every unit's Stage 2 data; numbered lines become the right units; a missing unit is re-asked; text-only output becomes the interlinear; each warning fires on a planted fault and none triggers a retry.
- **D3.** The agentic refinement: the refine and judge prompts, the convergence logic, the oscillation guard, the backstop. Tests: it converges; it guards against oscillation; the judge keeps the better unit; the backstop reports; `--no-refine` gives the draft alone.

**Phase E: orchestration**
- **E1.** `translate_markdown`: segmentation, then Stages 1, 2 and 3. It supports `--until` and the recorded stage inputs (`--stage1-from`, `--stage2-from`, `--stage3-from`), always builds the three pages, and returns the stage data in `Result`.
- **E2.** `runlog.py`: the call log (with thinking) and the kept files of 2.7.
- **E3.** Per-stage cache keys.
- **E4.** `kavi prompt`.
- **E5.** CLI and the Streamlit app updated. Retired code, settings and flags deleted. README usage updated. `tools/bakeoff.py` (a translator and reviewer bake-off built on MITRA paths) is reworked for the new stages or retired (decision 15).
- **E6.** Tests: `tests/test_pipeline.py` rewritten for the new flow; `tests/test_stage23.py` replaced by `tests/test_stages.py`; the self-sufficiency test of 2.6. Done when the suite exits 0.

**Phase F: the first Heart run (gemma4:26b-mlx; every stage's output kept in `docs/eval/`)**
- **F1.** The Heart Sūtra, three single passes. I record time, tokens, thinking tokens and context use, and confirm the planner made one chunk per stage.
- **F2.** I read Stage 1, lines 2 and 3, and Stage 3, and compare them with your reference translation and, once located, your corrected interlinear.

**Phase G: the Heart's references (section 3)**
- **G1.** Locate your corrected Heart interlinear and read it into the shape of `stage2.json`.
- **G2.** Make the reference Stage 1 and Stage 2 with Fable 5.2 at max, in parallel; review and freeze them; then the reference Stage 3; review and freeze it.
- **G3.** Compare the result with your reference translation and your interlinear. The agreement decides whether the method is trusted for the other texts.

**Phase H: the loops on the Heart (gemma4:26b-mlx)**
- **Every loop:**
  - a runner subagent runs the stage, with the earlier stages' recorded outputs as fixed input;
  - a reviewer subagent grades it against the references;
  - I make the general changes (the prompt, the code, the lexicon; never a special case for one text's words);
  - repeat with no cap, cumulative, never reset;
  - every iteration's outputs, reviewer report and changes are kept in `docs/eval/Prajñāpāramitāhṛdayasūtra-loops/`;
  - at the end I report whether the loop has stopped improving.
- **H1. Stage 2 loop.**
  - The model's lines 2 and 3 are compared word by word with the reference Stage 2 (your corrected interlinear where it can be read).
  - A reviewer settles each disagreement from the source and the dictionary: model wrong, reference wrong, or both acceptable.
  - Model errors are fixed by general changes, with whole-text scans of the lexicon before and after. Reference errors are corrected openly.
  - Repeat until lines 2 and 3 are correct.
- **H2. Stage 1 loop.**
  - A reviewer grades the model's free translation against the reference Stage 1, and against the reference translation as the standard for accuracy, for accuracy and comprehensibility.
  - For every error the reviewer says what context was missing and how to supply it in general terms.
  - I add it to the prompt as a section or a rewording, re-run, and compare; what helps stays and what hurts goes.
- **H3. Stage 3 loop.**
  - Stages 1 and 2 are frozen: the model's own outputs from the end of H1 and H2.
  - A reviewer grades Stage 3's interlinear by the rubric of section 6, against Stage 1, the reference translation and the reference Stage 2.
  - The ablation of 2.5: the draft alone against one, two and more passes.
  - I improve the prompt incrementally, under the reject rule.
- **Order:** H1 and H2 are independent and can alternate; H3 follows both.

**Phase I: documentation and the skill**
- **I1.** README, the pipeline bullets in CLAUDE.md, and the final `docs/pipeline-design.md`.
- **I2.** Rewrite the `kavi-calibrate-text` skill:
  - the three stages as you defined them, with thinking and the agentic Stage 3;
  - the reference process of section 3 (best model at max effort, Stage 2 before the translation, `kavi prompt`);
  - a loop for each stage and its purpose (Stage 1: enrich the context; Stage 2: until lines 2 and 3 are correct; Stage 3: improve under the reject rule);
  - the evaluator rubric of section 6;
  - the briefs updated;
  - the scripts reduced to thin wrappers over `--until`, `--keep`, `--stage1-from`, `--stage2-from` and `kavi prompt`.
- **I3.** Memory notes updated.
- **Done early, at your request (2026-11-14), as documents:** the CLAUDE.md rewrite and the skill set (`kavi-working-rules`, `kavi-pipeline-redesign`, `kavi-reference`, `kavi-stage1-loop`, `kavi-stage2-loop`, `kavi-stage3-loop`, `kavi-calibrate-text`, `kavi-deliver-text`), with the memory notes. They assume the redesigned CLI. Also aligned to the plan, at your word "everything in repo must be aligned to plan": the README (design, current behaviour, roadmap), `GEMINI.md` with its link `AGENTS.md`, the skills in `.agents/skills/`, the `pyproject.toml` description and a status note in `docs/sanskrit-scope.md`; `INTRO.md` and `README-HANDOFF.md` were deleted at your word (the pre-update originals are in `.claude/snapshots/agent-files-pre-update-2026-11-14/`). I1 and I2 are completed by checking all of them against the finished code. The code, its docstrings and the tests change only in the phases.

**Phase J: the final run and delivery**
- **J1.** Measure qwen3.8:27b-mlx at its full window, with thinking, as for gemma.
- **J2.** Run the Heart on the default model, three single passes, with the prompts as calibrated on gemma. I read the result against the Heart references; if it is worse than gemma's, I report that.
- **J3.** Back up the committed Heart pages in `meobtis-en`, then write the final interlinear and plain English there (section 4).
- ◆ **Stop:** you read them before anything else.

**After you have read the Heart, on your word only:** the hymn and the Catuṣpariṣat by the same procedure, the model comparison on the new stages, and the deliveries to `meobtis-en`.

## 6. The evaluator's rubric (Stage 3)

- For every sentence or verse line the reviewer grades Stage 3's English and Stage 1's English against the source, the reference translation and Stage 2's analysis:
  - **Accuracy:** faithful to the source, in agreement with the grammar analysis and the word meanings, nothing dropped or invented.
  - **Comprehensibility:** a reader who does not know the source understands it on first reading, in natural idiomatic English with no calque, stacked glosses, stray Sanskrit or broken syntax.
  - **Conventions:** your rules.
- A sentence passes when accuracy and comprehensibility are both fine. For each sentence the reviewer also says whether Stage 3 is better, the same or worse than Stage 1 on each of the first two.
- **Whole-text verdict:** PASS only if Stage 3 has more passing sentences than Stage 1, is no worse on comprehensibility overall, and has no sentence worse than Stage 1 on accuracy. Otherwise REJECT. The reviewer cannot pass an output worse than Stage 1.
- **A rejected Stage 3 prompt** is archived with the reviewer's report, and a new one is designed from the specification, not patched.
- **Objective numbers** sit beside the grades: chrF and word F1 against the reference translation, source words left in the English, brackets and backticks.
- **Stage 1's rubric** is the same two criteria against the reference. **Stage 2's** is PARSE, GLOSS and CONV per word.

## 7. Decisions I have made (change any)

1. Stage 3's reply is numbered plain-text lines (`2.1 …`), the minimum structure that lets Python build line 4.
2. Thinking is on for all three stages, at a level the loops tune.
3. The first-use `term` (gloss) wrapping and the `word` (English) form for describing vocatives stay as last, deterministic, switchable passes (your earlier rulings). Say whether they belong in the interlinear's English line.
4. Stage 3's describing vocatives come from Stage 2's own parse choices, not from a Stage 1 guess.
5. The context window defaults to the model's reported maximum.
6. No fixed chunk sizes, ever. If a big pass degrades, I report it with the evidence and ask, rather than shrinking chunks myself.
7. The default model stays qwen3.8:27b-mlx. The calibration runs use gemma4:26b-mlx, and the final run uses the default.
8. `kavi prompt` is new: the way subagents get the exact prompt the model gets.
9. Reference reviewers use the best model at max effort, like the reference itself. Loop reviewers use the best model too; say if you want a cheaper one there.
10. Inline hint marks in Stage 1 stay where the earlier loops found them necessary; the Stage 1 loop decides which remain.
11. Stage 3's checks are warnings in the report, not gates.
12. The agentic Stage 3: the judge is the same model; acceptance is per unit; the backstop defaults to 6 passes; it stays only if the ablation shows it helps.
13. The Heart pages in `meobtis-en` are replaced after a backup.
14. The Heart is the only calibration text for now; the hymn keeps its existing translation reference for later.
15. `tools/bakeoff.py` compares translator and reviewer pairs and cites the MITRA models, so it cannot survive the retirement of the two roles unchanged. At E5 I rework it as a bake-off of models on the new stages; say if you want it retired instead.

## 8. Risks and what I do about them

- **Very large passes may drop units or lose structure.** Units are numbered, missing units are re-asked, a failed chunk halves, and you get the evidence.
- **Long outputs take minutes, and thinking adds more.** I measure it in F and J and report it.
- **The numbered-line format may constrain Stage 3's free flow.** The loop and the reviewer will show it; the alternative is Python matching sentences by their boundaries.
- **The agentic loop may damage correct lines.** My earlier per-line review did. The judge, the per-unit acceptance and the ablation are the guard, and the loop is dropped if it does not help.
- **A subagent's reference may contain errors.** Each stage is reviewed before it is frozen, the method is tested against your Heart Sūtra reference first, and errors found later are corrected openly.
- **Prompts tuned on gemma may not suit qwen.** The final run is read against the references; if qwen is worse, I report it and do not deliver silently.
- **Your corrected Heart interlinear may be hard to read in machine form.** The fallback is the reviewer-graded reference Stage 2.
- **Stage 3 may not beat Stage 1.** That is what the reject rule and the redesign are for.
- **Wrong parses from the lexicon reach Stage 3 through Stage 2.** The Stage 2 loop includes lexicon fixes by general rules, with whole-text scans before and after.

## 9. Approval and stops

You said "i didnt approve the plan, i am asking for redesign and reimplementation before executing the plan": so I build phases A to E now, and I start F to J only when you actually say "approve". After that I run through the phases, sending a short progress note at the end of each, and I stop only (1) if something blocks me or a decision is yours, and (2) at J, after the Heart is delivered to `meobtis-en`. Tell me if you want more stops. **Update, 2026-11-14 at 19:05: you wrote "approve - execute plan"; phases F to J run as described here.**
