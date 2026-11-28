# The kavi pipeline: design

The design Kavi is being brought into line with. `docs/pipeline-redesign-plan.md` has the plan that builds it (phases A to E are the code; F to J run the calibration on the Heart Sūtra); `docs/pipeline-redesign-log.md` records the build; `README.md` says what the code does until the build is finished.

## 1. The specification (the author's words, grouped)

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
  - (2026-11-21, after reading the Heart Sūtra's pages) "Can you confirm the prompt for Stage 3 is not rewriting the translation but surgically editing based on identified faults", and then: "Please improve Stage 3 so edits are always surgical - it never rewrites the translation". Then, of a sentence that is wrong as a whole and of unnatural English: "Those can still be in scope for surgical edits"; "Remember the translation can be large - up to the whole text. so surgical edits can be complete sentences"; and the definition: "What I meant by surgical edit is that Stage 3 reads Stage 2 output, so a change must be grounded on a grammatical or word meaning issue specifically identified by Stage 2". These later words govern the earlier "allowed to rephrase, change the sentence structure": Stage 3 changes Stage 1's translation only where a specific entry of Stage 2 (a word's grammar or its meaning) shows a fault, by an edit as small or as large as that fault (a word, a phrase, a complete sentence), and leaves everything else as Stage 1 wrote it.
- **Context.** "the context should always be as wide as possible. The only thing limiting the stage should be context size and output token limitations. Ideally for something short like the Heart Sutra, Stage 1, Stage 2 and Stage 3 are all single passes."
- **Evaluator.** It "must test for comprehensibility as well as accuracy"; the output "must be in natural idiomatic English"; it "cannot pass an output that is worse than stage 1"; Stage 3 "must be objectively better than Stage 1, otherwise it is rejected completely and you need to redesign the prompt"; it is "incrementally improved by your loop".
- **The reference.**
  - "The approach used for Stage 1 is also used to generate the reference translation, however, it is executed by a subagent rather than model. The reference translation also effectively executes a version of Stage 2 and Stage 3 but as subagents rather than in code."
  - "This means Stage 2 is created even before the reference translation."
  - "the reference translation is always created using Fable 5.2 at max (or whatever the current best model is)".
- **Process.** The improvement loops use a runner subagent and a reviewer subagent, are cumulative, have no cap, and keep every stage's output: "remember all intermediate steps must be saved so we can access them later. Also all steps should be timed."

## 2. The design

### 2.1 Flow

```
original text
  |-- Stage 1: whole text + hints, glossary, rules ---------> free English (plain text)
  |-- Stage 2: whole text + lexicon data (nothing else) ----> lines 2 and 3 for every unit
  '-- Stage 3: whole text + Stage 1 + Stage 2 --------------> English, one numbered line per unit
Python: interlinear page, plain-English page, Stage 1 page
```

Stages 1 and 2 are independent of each other; Stage 3 needs both. The pipeline always runs all three stages and always builds all three pages; `--interlinear` only chooses which page `-o` writes.

### 2.2 Limits, thinking and chunking (every stage)

- **Context window:** the largest the model holds, read from the server's `/api/show` (`<architecture>.context_length`; 262,144 for gemma4:26b-mlx and qwen3.8:27b-mlx). `Settings.context_tokens` or `$KAVI_OLLAMA_NUM_CTX` override. One value for a whole run, because a different one makes Ollama reload the model. Measured on gemma4:26b-mlx (`docs/pipeline-redesign-runs/A/measure_a2-gemma4_26b-mlx.json`): it loads in 2.7 s and holds 16 GB on the GPU at the full window.
- **Output limit:** each call's `num_predict` is its expected reply, plus the room the model's thinking needs, plus a margin, capped by the context left after the prompt (`chunks.output_budget`). There is no fixed ceiling.
- **Thinking:** on for all three stages, at a level the loops tune. gemma4:26b-mlx has thinking on or off; qwen3.8:27b-mlx has low, medium and xhigh. Thinking works with and without a JSON schema, and its text arrives in its own field; it is kept in the call log.
- **One chunk planner for all three stages** (`chunks.py`): a pass costs its prompt (estimated from the text, corrected by the server's reported tokens), plus its expected reply and thinking, plus a margin. If everything fits, there is one pass. If not, the cut falls at the largest boundary that works, between paragraphs, and inside a paragraph only when one alone is too big. A reply cut at its limit, or one with units missing, makes the pass halve and redo. No fixed word or segment batches anywhere.
- **Context carried across passes, only when a pass is forced:** Stage 1: the earlier source and its translation, as plain text; Stage 2: the whole source text; Stage 3: all of Stage 1's English and the earlier passes' final English.
- **For the Heart Sūtra** each stage must come out as one pass. If it does not, that is reported.

### 2.3 Stage 1: the free translation

- **Input:** the whole text in one piece, in the work's own paragraphs and verse lines, markup stripped. No numbering, labels, blocks or chunks.
- **Prompt:** an instruction to translate the whole text into natural idiomatic English, not line by line, merging, splitting and restructuring sentences as English requires; then everything the rules and approach give the model to translate well, built from the lexicon's analysis of the text, as separate, switchable sections: the rules; the glossary's renderings; the names, titles and honorifics; the words of address; the particles and pronouns with their English; fused words shown split; word meanings for unusual words; grammar notes for constructions. Where a hint is obeyed only when it stands on the word, it stands on the word, as an inline mark; the Stage 1 loop decides which marks stay.
- **Output:** plain text in free flow. Python removes the marks, dots and braces, checks completeness (a reply cut at its limit is continued; a translation with fewer paragraphs than the source that is also too short for it is read as truncated and its tail is translated in a further pass), and builds the Stage 1 page by matching paragraphs when the counts agree.
- **Saved:** `stage1.txt`, the prompt with its section list, tokens, thinking.

### 2.4 Stage 2: lines 2 and 3

- **Input:** each unit's words with the lexicon's candidate parses and dictionary meanings, the glossary's renderings, and the whole source text as context. No translation of any kind.
- **Task:** for every word, choose the one parse the sentence's grammar requires and give its dictionary meaning in that form, in one to four English words with the preposition the case needs. The model thinks first.
- **Output:** JSON `{"units": [{"n": "2.1", "words": [{"n": 1, "parse": 2, "gloss": "…"}]}]}`. No sentence field exists. Python maps the parse to the textbook's symbols (line 2), applies the line conventions to the gloss (line 3), re-asks a word the model skipped, then falls back to the lexicon's first reading and dictionary meaning (flagged `unanswered`).

### 2.5 Stage 3: line 4, by surgical edits grounded on Stage 2, as an agentic loop

(Design D6 as it stands after its fifth iteration, 2026-11-22. D1 to D3 were rejected under the author's rule; D4 passed it with a draft pass that rewrote every sentence from Stage 1 as its base; the author then asked that Stage 3 never rewrite the translation, and defined a surgical edit as a change "grounded on a grammatical or word meaning issue specifically identified by Stage 2". D5 implemented that with words to find and to replace and a judge shown each edit's reasons, and was rejected on its first run; D6 keeps the definition and changes those mechanics. The record of all six, with every iteration of D6, is in `docs/eval/Prajñāpāramitāhṛdayasūtra-loops/stage3/`.)

- **The text is Stage 1's own.** One short call without thinking copies, for each numbered sentence (titles too), the words of the free translation that render it; the code takes those words from Stage 1's text itself, character for character, and refuses a copy that does not stand there. A sentence that gets no edit is Stage 1's sentence, unchanged, by construction: there is no draft.
- **Input of the edit pass:** the whole source text; Stage 1's whole translation; and for every sentence its source line carrying Stage 1's in-place hints, Stage 2's analysis shown readably (each word with its dictionary form, its grammar and its meaning), the sentence's own words of the translation, the problems the code's checks found in them, and the `Check:` lines that the code makes from line 2 and the lexicon and that the sentence does not already satisfy as far as the code can see (a Check line the sentence satisfies is not shown: shown, a model takes it for an order and rewords a sound sentence); the rules and the glossary's renderings.
- **Output of the edit pass:** JSON, a list of edits, each with five parts: the sentence's number; `word`, the word of the original the edit rests on, as the analysis shows it; `issue`, `grammar` or `meaning` (which of Stage 2's two lines it rests on); `fault`, what the analysis shows for that word and what the sentence says instead; `sentence`, the sentence with the mend made (the words of the translation copied exactly, with only the words the fault requires changed). An edit is as large as its fault: a word, a phrase, or the complete sentence where the analysis shows that the sentence as a whole says something else. English that is sound but could be put differently is no fault. A sentence that agrees with its analysis gets no edit. The model thinks first.
- **The code checks the ground and works out the change:** `word` must name a word of that sentence's Stage 2 analysis (its form in the text, its dictionary form or a member of its compound) and `issue` must be `grammar` or `meaning`, or the edit is refused as having no ground in Stage 2. The code compares the edit's sentence with the sentence before and records what changed (the words that are gone, the words in their place). There is no limit on an edit's size as such.
- **The code's checks, on Stage 1's sentence and on every edited sentence** (each a `Problem:` line the model is shown and a count the decision uses): the formula that closes an abbreviated list is not said (the line says between which words it stands); a list compound's items are not all there; a nominative noun with no verb of its own is made an object (no 'there are …'); a genitive is written as the subject (the line names the noun it belongs to and gives the English); a describing compound is written as 'is' with the bare noun; a source word is left in; a negation is lost; a describing word of address is not in its form; and, against Stage 1's own sentence: a rendering is lost (an English word the sentence had as often as the analysis has words with that meaning, and now has less often), an item is said twice, a meaning of the analysis is pasted word for word where Stage 1 has other words.
- **What becomes of an edited sentence:** it is put back unjudged when it has more problems than the sentence before, when it pastes a meaning of the analysis (whatever else it mends), or when the only fault was a formula left out and the edit takes more than three words out of the sentence (the size of an edit follows its fault). Otherwise a judge call (the same model, thinking on, no reference; it sees the analysis, the two versions and their problems, never the edit's reasons) answers two questions: `sound`, is the edited sentence sound English that a reader understands at once; and `says`, does it say `more` of the original than the sentence before, the `same` in other words, or `less`. It is kept when it is sound and says more, or says the same with fewer problems.
- **The loop:** a sentence whose edit was put back is told to the model once for each kind of reason, in a short note that ends "Start again from the sentence after `Translation:`: copy it and change only what the fault requires", and asked again. Only the sentences that still have a problem or such a note go to the edit call again. The loop stops when no sentence has one or nothing was kept; a backstop on those further passes (default 3) is reported if hit. `--no-refine` applies the first edit pass alone, unjudged. An edit reply with no JSON is asked for once more as another draw; one cut at its limit is asked again for the sentences it did not reach; an answer of blank space is cut and asked again with thinking.
- **Off unless asked for (`--stage3-align`):** one more call that gives, for every word of every sentence's analysis, the words of the sentence that render it or `none`; each word with no English becomes a problem line until a kept edit names it. Measured on the Heart Sūtra it finds exactly the words Stage 1 leaves out; in the one run with it the mends it prompted were not all safe, so it is not part of the default flow.
- **Python afterwards:** the conventions (the checker's mends, first-use `term` (gloss) wrapping, mantra form, capital and full stop, placeholders), then the interlinear. Warnings go to the report.
- **Kept:** `stage3.baselines.txt` (Stage 1's words for each sentence), `stage3.edits.json` (every edit: its Stage 2 word and issue, the entry it rests on, its fault, the sentence it gave, what the code found it changed, whether it was applied or why it was refused, whether it was kept or put back), the text after each pass, `stage3.passes.json` (each pass's problems, the problems found in each edited sentence, the judge's two answers, the decision for each sentence). The run report says how many sentences are Stage 1's unchanged, edited (and in how many more than half the words changed) or written new, and what share of the translation's words Stage 3 replaced.

**Iteration 6 (2026-11-23, at the author's word).** A rerun of the Heart on another draw of Stage 1 showed two faults, now mended: the copy step takes, of the lines a reply gives for a sentence, the first that stands in the free translation (a model may argue on after its list); no word of the free translation is left out (words that no copy took go to a sentence by their place); and a sentence of the translation that is divided between two numbered sentences is decided as one (the model is told so, an edit that breaks it at the join is put back, the judge is given the parts together). Nothing else of the design changes, and a prompt differs from iteration 5's only where a sentence of the translation runs on into the next. Not yet graded by a reviewer.

### 2.6 Self-sufficiency

In production Kavi needs only the original text, the lexicon, the glossary, the rules and the model. Nothing under `docs/eval` is read by the code or placed in a prompt; a test enforces it. The reference is read only by evaluators.

### 2.7 Pages, kept files, commands

- **Pages:** the interlinear (per unit the source line, line 2, line 3 and line 4), the plain English (Stage 3's lines joined by block) and the Stage 1 text.
- **Kept for every run:** `run.json` (settings, models, limits, thinking levels, chunk plans, tokens, seconds, finish reasons), `stage1.txt`, `stage2.json`, every Stage 3 pass, `stage3.txt`, `stage3.json`, the three pages, `calls.jsonl` (every prompt, reply and thinking text) and `report.md`, in the folder `--keep DIR` names (default `~/.cache/kavi/runs/<time>-<name>/`). Every step of a calibration is also timed (`timing.jsonl`).
- **For the loops:** `--until 1|2|3`, `--stage1-from FILE`, `--stage2-from FILE` and `--stage3-from FILE` take a recorded stage file instead of running the stage; `kavi prompt --stage 1|2|3 FILE` prints the exact prompt a stage would send.
- **Cache:** Stage 1 is keyed by the whole text, Stage 2 by unit, Stage 3 by the whole input of its pass; all also by model, glossary, thinking level and prompt version. Only model answers are cached.

## 3. The reference

The reference of a text is the pipeline's own approach run by subagents instead of the local model and code, always by the best available model at maximum effort. The reference Stage 1 and Stage 2 are made from the exact prompts the model gets (`kavi prompt`), independently reviewed and frozen (Stage 2 before the translation); the reference Stage 3 follows, and its plain English is the reference translation. References are frozen before any loop; one found wrong is corrected openly.

## 4. Calibration (the Heart Sūtra)

The Heart Sūtra is the only calibration text for now, each stage one pass. Calibration runs and loops use gemma4:26b-mlx, the fastest; the default model, qwen3.8:27b-mlx, runs the final step, and the final pages are written to the delivery repository for the author to read.

## 5. Evaluator's rubric (Stage 3)

For every sentence or verse line the reviewer grades Stage 3's English and Stage 1's English against the source, the reference translation and Stage 2's analysis: accuracy (faithful, in agreement with the grammar analysis, nothing dropped or invented), comprehensibility (understood on first reading, natural idiomatic English, no calque, stacked glosses or stray source words) and the author's conventions. The whole-text verdict is PASS only if Stage 3 has more passing sentences than Stage 1, is no worse on comprehensibility overall, and has no sentence worse than Stage 1 on accuracy; otherwise REJECT, and a rejected prompt is archived and redesigned, not patched.
