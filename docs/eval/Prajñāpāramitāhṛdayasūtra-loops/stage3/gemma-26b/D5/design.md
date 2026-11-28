# Stage 3, design D5 (2026-11-21): surgical edits, each grounded on Stage 2, at the author's word

## The author's words (2026-11-21, verbatim, in order)

1. **"Can you confirm the prompt for Stage 3 is not rewriting the translation but surgically editing based on identified faults"**
2. **"Please improve Stage 3 so edits are always surgical - it never rewrites the translation"**
3. Quoting two costs I had stated for my first version ("Stage 3 can no longer mend a sentence that is wrong as a whole, such as the Heart's 8.2. A fix that large is refused and the sentence stays Stage 1's." and
   "Unnatural English in Stage 1 is no longer Stage 3's to fix."): **"Those can still be in scope for surgical edits"**
4. **"Remember the translation can be large - up to the whole text. so surgical edits can be complete sentences"**
5. **"What I meant by surgical edit is that Stage 3 reads Stage 2 output, so a change must be grounded on a grammatical or word meaning issue specifically identified by Stage 2"**

Message 5 is the definition this design implements. My first version (kept as `design.strict-first-version.md`, code `stage3.py.D5.strict-first-version`) read "surgical" as "small": a closed list of accuracy faults and a cap of a
third of a sentence's words. That was wrong on both counts and is gone: the size of an edit is not what makes it surgical; its ground in Stage 2 is.

What was true of D4 (the design that passed, iteration 1): its refine and baseline prompts changed only what a named problem required, but its first step was a draft that wrote every sentence anew with Stage 1 as "your base",
so nothing but the prompt tied a change to Stage 2. Two runs of nearly the same prompt differed in eleven of 21 lines, and D4 iteration 2 was rejected for a sentence the draft had rewritten wrongly (8.2).

## What D5 is

1. **The text of Stage 3 is Stage 1's own text.** One short call without thinking copies, for each numbered sentence (titles too), the words of the free translation that render it; the code takes those words from Stage 1's
   text itself, character for character (`own_words`), and refuses a copy that does not stand there. A division that fell a few words into the next sentence is moved to the sentence's start (`settle_divisions`). A sentence
   that gets no edit is therefore Stage 1's sentence, unchanged, by construction: there is no draft.
2. **Every change is grounded on a specific Stage 2 entry.** The edit call is given the whole text, Stage 1's whole translation and, for each sentence, its hinted source line, Stage 2's analysis (each word with its dictionary
   form, its grammar and its meaning), the Check lines the code draws from that analysis, the sentence of the translation (`Translation:`) and the problems the code's checks found in it. It answers in JSON with a list of edits,
   each with six parts: `n` (the sentence), **`word`** (the word of the original the edit rests on, as the analysis shows it), **`issue`** (`grammar` or `meaning`: which of Stage 2's two lines the edit rests on), `fault` (what the
   analysis shows for that word and what the sentence says instead), `find` (the words at fault, copied exactly) and `replace`.
3. **The code checks the ground and applies the edit** (`grounds`, `issue_of`, `apply_edit`):
   - `word` must name a word of *that sentence's* Stage 2 analysis (as the text writes it, by its dictionary form, or a member of its compound). An edit that names none is refused: "it names no word of this sentence's
     analysis, so it has no ground in Stage 2".
   - `issue` must be `grammar` or `meaning` (the JSON schema allows nothing else on a host with structured output; elsewhere the code refuses any other).
   - `find` must stand in the sentence exactly once; that span is replaced and nothing else changes.
   - A refused edit is recorded with its reason and told to the model once in the next pass; the code never applies it in another form.
   - The Stage 2 entry an edit rests on is recorded with it (`ground` in `stage3.edits.json`: the word, its dictionary form and grammar, its meaning) and shown to the judge.
4. **The size of an edit follows its fault** (the author's messages 3 and 4): a word, a phrase, or a complete sentence. To replace a complete sentence the edit leaves `find` empty and gives the whole sentence; it still has
   to name its Stage 2 word and issue. There is no cap. The report says how many sentences are Stage 1's unchanged, how many were edited, how many of those were replaced as complete sentences, and what share of the
   translation's words Stage 3 replaced.
5. **A sentence that is wrong as a whole and unnatural English are in scope** (message 3), *as Stage 2 issues* (message 5). The prompt names them as faults the analysis can show: "a sentence that as a whole says something
   else than its words say in the analysis", and "English that is not natural because of such a disagreement (the members of a compound strung together as a row of nouns, words left in the order of the Sanskrit, a fragment
   where the analysis shows a sentence)". **My reading, marked as such:** English that is merely not how the model would have put it has no ground in Stage 2 and is left alone ("English that is sound but that you would have
   put differently is left alone, and a different English word with the same sense as the analysis's meaning is no disagreement").
6. **A sentence the free translation left out** (`Translation: (none)`) is written from its analysis; it needs no `word` (the whole analysis is its ground). It is counted and reported (`written`).
7. **The judge and the loop are D4 iteration 1's**, on edited sentences instead of drafts: for every sentence that an edit changed, the judge is asked which is better, A (the sentence before) or B (the sentence with the
   edits, each shown with the Stage 2 entry it rests on and its fault), with the problems the code found in each. B is kept if the judge says B and it has no more problems, or the judge says SAME and it has fewer; a B with
   more problems is never kept. Then the code's checks run on the accepted text and only the sentences that still have a problem are given to the edit call again, up to `stage3_passes` (3) more passes; the loop stops when no
   sentence has a problem or no edit was kept. `--no-refine` (or `--stage3-passes 0`) applies the first edit pass alone, unjudged.
8. **Everything is kept**: `stage3.baselines.txt` (Stage 1's words for each sentence), `stage3.edits.json` (every edit of every pass: its sentence, its Stage 2 word and issue, the entry it rests on, its fault, whether it was
   applied or why it was refused, what the judge decided), `stage3.pass<k>.txt` (the text with pass k's edits) and `stage3.pass<k>b.txt` (after the judge), `stage3.passes.json`.

## What the code guarantees, and what it does not

- Guaranteed: a sentence with no applied edit is Stage 1's characters. Every applied edit names a real entry of its own sentence's Stage 2 analysis and says whether it rests on that word's grammar or its meaning. Only the
  words an edit names change (or the complete sentence, when the edit says so).
- Not guaranteed by the code: that the fault the model states is what that Stage 2 entry really shows. That is the judge's question ("an edit … that the analysis of its word does not call for … loses") and the reviewer's.
- **Stage 2's own errors can ground a wrong edit.** The frozen Stage 2 has seven flagged meanings of 137 words (`frozen/README.md`). Three guards remain from the earlier designs, each of them evidence from a rejected run: the
  prompt's paragraph on a disagreement ("if the analysis cuts the word at the wrong place or gives it a neighbour's meaning, the translation's reading stays"); the judge's ("a sense that follows a dictionary meaning into
  nonsense loses"); and the check that counts as a problem a meaning of two words or more pasted word for word where Stage 1 has other words (D3's 4.3, D4 iteration 2's 8.2). The last one means a `meaning` edit that pastes
  a long gloss verbatim is not kept unless it also removes a problem; the same meaning in the edit's own words is. If the author wants a `meaning` edit to be able to paste Stage 2's wording as it stands, that guard is the
  line to remove (`copied_glosses` in `problems_of`), and the right fix for a wrong gloss is the Stage 2 loop.

## What does not change

The hinted source lines, the Check lines and `problems_of` (D3, D4), the titles (a heading and a line that repeats it take the free translation's title and are never edited), the two-question judge, the conventions pass after
Stage 3 (the author's house form: first-use `term` (gloss), bare names, the title as the source writes it), the warnings. Stage 1 and Stage 2 are not touched.

## Found and fixed while building it

- The copy step put the first words of the next sentence at the end of 3.1 (attempt 1): the copy instruction prefers whole sentences and `settle_divisions` moves such a division.
- In the edit loop a variable for "sentences replaced whole in this pass" had the same name as the whole source text, so a second edit pass would have been sent a set of numbers as its "Original text". Renamed; a test now
  compares the original text of the first and second edit prompts (it fails with the bug put back).

## The rule still applies

D5 is a new design: its first iteration on the frozen Stage 1 and Stage 2 is reviewed under the author's rule (Stage 3 must be objectively better than Stage 1, or it is rejected). D4 iteration 1 stays archived as the last
design that passed (`../D4/stage3.py.D4`); the pages in `meobtis-en` are still D4 iteration 1's.

## Files

`stage3.py.D5`, `pipeline.py.at-D5`, `config.py.at-D5`, `cli.py.at-D5`, `test_stages.py.at-D5` (the code as run in iteration 1); `tests/` (the suite's output: 219 pass); `i1/` (the prompts, the run, the stopped attempts of the
first version, the scores, the review).

## Outcome (2026-11-21 18:10): rejected by me on its face, without a reviewer

The one complete run of this design (`i1/run`, 771 s, `gemma4:26b-mlx`; `i1/scores.md`) kept four edits. Two are right (6.3, the list of six; 6.4, "and so forth up to"). Two made a sentence worse than Stage 1's:

- **7.1**: "There is no knowledge, and so forth up to no end of ignorance; There is no ageing and death …". The formula was written in place of four items that stand before it, and two of them ("no ignorance", "no end of knowledge") are gone.
  Stage 1's sentence had all four. Under the author's rule (no sentence worse than Stage 1 on accuracy) this alone rejects the run.
- **3.2**: "There are the five collections, and he saw and saw them as empty of intrinsic nature." The model named too few words to find ("He saw the five collections"), so the join repeats "saw".

Both were kept by the judge, whose thinking shows why: it had been shown each edit's ground and fault, and followed them ("Even with the weird 'saw and saw', B follows the case correction mandated by the analysis"; "the 'B' version is usually the
one that follows the specific rules of the analysis"). Two more edits (9.2, twice) were refused because their words to find stood in the sentence twice. So: of six edits, the find-and-replace form failed mechanically in three, and showing the
judge the reasons made it a rubber stamp. I did not spend a reviewer on a run with a sentence plainly worse than Stage 1's; it counts as one rejected design. What the author defined (every change grounded on a Stage 2 grammar or meaning issue) is
kept unchanged in the next design, `../D6/design.md`, which changes the mechanics.

Also found in this run: the model's reasoning came back inside the reply text, before a `<channel|>` mark and the JSON (the server did not put it in the thinking field when the reply was held to a JSON shape). The edits were read
correctly, but reasoning that quoted a draft edit would have been read as an edit. `models._split_thought` now takes the answer after the last such mark (a test covers it).
