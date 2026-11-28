# Stage 3, design D6 (2026-11-21): surgical edits grounded on Stage 2; the mended sentence from the model, the account of the change from the code

## The author's words (2026-11-21, verbatim, in order), which this design implements

1. **"Can you confirm the prompt for Stage 3 is not rewriting the translation but surgically editing based on identified faults"**
2. **"Please improve Stage 3 so edits are always surgical - it never rewrites the translation"**
3. Of a sentence that is wrong as a whole and of unnatural English: **"Those can still be in scope for surgical edits"**
4. **"Remember the translation can be large - up to the whole text. so surgical edits can be complete sentences"**
5. **"What I meant by surgical edit is that Stage 3 reads Stage 2 output, so a change must be grounded on a grammatical or word meaning issue specifically identified by Stage 2"**

Message 5 is the definition. D5 (`../D5/design.md`) implemented it with edits given as words to find and words to replace, and a judge that was shown each edit's reasons; its one complete run kept two edits that made a sentence worse than
Stage 1's, so I rejected it. D6 keeps the definition and changes the mechanics that failed.

## What D6 is

1. **The text of Stage 3 is Stage 1's own text** (as in D5). One short call without thinking copies, for each numbered sentence, the words of the free translation that render it; the code takes those words from Stage 1's text itself,
   character for character (`own_words`, `settle_divisions`). A sentence that gets no edit is Stage 1's sentence, unchanged: there is no draft.
2. **Every change is grounded on a specific Stage 2 entry** (as in D5). An edit names its sentence (`n`), the word of the original it rests on (`word`), whether the issue is that word's grammar or its meaning (`issue`), and the fault (what
   the analysis shows for that word and what the sentence says instead). The code refuses an edit whose `word` is no word of that sentence's Stage 2 analysis (`grounds`) or whose `issue` is neither `grammar` nor `meaning` (`issue_of`; the
   JSON schema allows only the two). The Stage 2 entry is recorded with the edit (`ground`).
3. **New: the model gives the sentence with the mend made, and the code works out what changed.** The fifth part of an edit is `sentence`: the words after `Translation:` copied exactly, with only the words the fault requires changed.
   The code compares it with the sentence before and records the change itself (`changed_span`: the words that are gone and the words that stand in their place; `words_replaced`). So a model can no longer name too few words to find
   (D5's "he saw and saw them") or words that stand twice (D5's 9.2). Two edits of one sentence in one pass both stand (`merged`: the later one either carries the earlier mend or is made in the current sentence).
   The size of an edit still follows its fault: a word, a phrase, a complete sentence. There is no cap; the report says how many sentences were edited, in how many more than half the words changed, and what share of the translation's words
   Stage 3 replaced.
4. **New: a check for a rendering that an edit drops** (`lost_renderings`). Where the free translation's sentence has an English word as often as the analysis has words with that meaning, and the edited sentence has it less often, the
   English of a word of the original is gone: a problem, counted against the edited sentence, which is then put back unjudged (D5's 7.1: 'knowledge' twice where the analysis has three words for it, 'ignorance' once for two). Only a loss
   against Stage 1's own sentence counts, and only up to the number of words the analysis has for the meaning, so a wrong meaning in Stage 2 flags nothing.
5. **New: the check for the word that closes an abbreviated list says where it stands** (`formula_place`): "`yāvat` closes an abbreviated list. It stands between `avidyākṣayo` and `na jarāmaraṇaṃ`: write 'and so forth up to' at that
   place and nowhere else, keep every item that stands before it and after it …". D5's 7.1 took the pattern 'no A, and so forth up to no Z' for the whole sentence.
6. **New: the judge is not told why an edit was made.** It sees the analysis, the sentence before (A), the edited sentence (B) and the problems the code found in each, as D4's judge did (the judge that passed), and is told that a version
   which is harder to read, repeats a word by mistake or has lost something A has is worse, whatever else it mends. The ground of an edit is tested by the code (point 2) and audited by the reviewer, not by the judge.
7. **New: a sentence whose edit was put back is told to the model once, with the reason** (a check found a problem in it, or the judge did not prefer it), and asked again: the fault may be real and the mend of it wrong. Not told: an edit
   that changes nothing, and an edit put back only because it pastes the analysis's wording (told that, a model writes Stage 1's words back, which stand already: D4 iteration 2's lesson).
8. **Unchanged:** the hinted source lines, the other Check lines and `problems_of`, titles (never edited), a sentence the free translation left out (written from its analysis), the loop (only sentences with a problem or such a note go to a
   further pass; `stage3_passes` 3 is the backstop; `--no-refine` is the first edit pass alone, unjudged), the conventions pass after Stage 3, the warnings. Stage 1 and Stage 2 are not touched.
9. **Everything is kept**: `stage3.baselines.txt`, `stage3.edits.json` (every edit: its sentence, its Stage 2 word and issue, the entry it rests on, its fault, the sentence it gave, what the code found it changed, whether it was applied or
   why it was refused, whether it was kept or put back), `stage3.pass<k>.txt` and `stage3.pass<k>b.txt`, `stage3.passes.json`.

## What the code guarantees, and what it does not

- Guaranteed: a sentence with no kept edit is Stage 1's characters. Every applied edit names a real entry of its own sentence's Stage 2 analysis and one of its two lines. What each edit changed is computed, not claimed.
- Not guaranteed by the code: that the change is what the named entry calls for, or that the model changed no word beyond the fault. The record shows every changed word; the judge decides whether the edited sentence stays; the reviewer
  audits each kept edit against its Stage 2 entry (the brief asks for it).
- **My reading of the author's messages 3 and 5 together, marked as mine:** English that is merely not how the model would have put it has no ground in Stage 2 and is left alone; unnatural English is in scope where it comes from a
  disagreement with the analysis (a compound's members strung together, the source's word order, a fragment where the analysis shows a sentence).
- **Stage 2's own errors can ground a wrong edit** (seven flagged meanings of 137 words, `frozen/README.md`). Three guards remain, each from a rejected run: the prompt's paragraph on a disagreement; the judge's ("a sense that follows a
  dictionary meaning into nonsense loses"); and `copied_glosses`, which counts as a problem a meaning of two words or more pasted word for word where Stage 1 has other words. That last guard can stop a `meaning` edit that pastes Stage 2's
  wording as it stands (in a replay of D5's replies it stops "gone to the far shore" in 9.2). It is the author's to keep or remove; the right mend of a wrong meaning is the Stage 2 loop.

## Tried before the model run, with no model

`replay-of-D5-run/`: the replies the model gave in the D5 run, put through the D6 code (`.claude/skills/kavi-stage3-loop/scripts/replay_stage3.py`), with a judge that prefers every edited sentence (the worst case). 7.1's edit is put back
by the new check (1 problem against 2); 6.3 and 6.4 are kept; 9.2's is put back by `copied_glosses`. (3.2's "saw and saw" is an artefact of D5's find-and-replace form and cannot be replayed in the new form.)

## The rule still applies

D6 is a new design: its first iteration on the frozen Stage 1 and Stage 2 is reviewed by a new reviewer under the author's rule (Stage 3 must be objectively better than Stage 1, or it is rejected). D5 counts as one rejected design; a third
in a row stops the work for the author. D4 iteration 1 stays archived as the last design that passed (`../D4/stage3.py.D4`); the pages in `meobtis-en` are still D4 iteration 1's.

## Files

`stage3.py.D6`, `pipeline.py.at-D6`, `models.py.at-D6`, `test_stages.py.at-D6` (the code as run in iteration 1); `tests/` (the suite's output: 224 pass); `replay-of-D5-run/`; `i1/` (the prompts, the run, the scores, the brief, the review).

## The design as it stands after iteration 5 (2026-11-22)

The points above describe iteration 1. Four more iterations changed the mechanics again; the definition is untouched. Each has its own record: `i2/changes.md` and `i2/outcome.md`, `i3/changes.md` and `i3/outcome.md`, `i4/changes.md`, `i5/changes.md`;
the reviews are `i1/review.md`, `i4/review.md` and `i5/review.md`. What is different from the nine points above:

- **Point 2 (the edit prompt):** a Check line is shown only where the code cannot see that the sentence already satisfies it (`check_met`): shown, a satisfied line was read as an order and a sound phrase was reworded. The genitive's line names the noun the
  genitive belongs to and gives the English of the pair.
- **Points 4 and 5 (the checks):** every check the code can test has a `Problem:` line, not only the formula and the list: a nominative made an object, a genitive made the subject, a describing compound written as 'is' with the bare noun. Beside
  `lost_renderings` there is `added_renderings` (an item said twice). The counts take a word in any of its forms (`family`). A meaning of the analysis pasted word for word puts an edit back whatever else the edit mends. Where the only fault is a
  formula left out, an edit that takes more than three words out of the sentence is put back: the size of an edit follows its fault.
- **Point 6 (the judge):** two questions, each measured on the judge alone before it was built in. `sound`: is the edited sentence sound English that a reader understands at once (yes or no; "do not answer `no` because A reads more smoothly"). `says`: does
  it say more of the original than the sentence before, the same in other words, or less. Kept when sound and more, or the same with fewer problems. (Asked which version is the more faithful, this model answers the edited one every time.)
- **Point 7 (the notes):** a sentence is told once for each kind of reason; the note names at most two of the problems found and ends "Start again from the sentence after `Translation:`: copy it and change only what the fault requires".
- **New:** an edit reply with no JSON is asked again as another draw; a reply cut at its limit is asked again for the sentences it did not reach; an answer of blank space is cut and asked again with thinking (never without). A model's sentence is
  read in one Unicode form.
- **New, off by default (`--stage3-align`):** a call that gives, for every word of the analysis, the words of the sentence that render it or `none`, and a problem line for each word with no English. Measured: exact on the Heart. Tried in one run: one
  sound mend, two not to be trusted. Kept for the next round.

The runs, on the frozen inputs, `gemma4:26b-mlx`: iteration 1 PASS (15 passing sentences against 12; every kept edit grounded; 5 words replaced); iteration 2 nothing kept (rejected by me); iteration 3 not sent to review (8.2); iteration 4 PASS by the rule
(17 against 12) with two kept edits larger than their fault in the audit; iteration 5: `i5/review.md`.

## Iteration 6 (2026-11-23): two mends at the author's word

To "Mend the two Stage 3 faults and run Stage 3 again on this draw?" the author answered "Yes, mend them". The faults (a copy reply that ran on; a sentence of the translation divided between two numbered sentences) and the mends
(`copy_candidates`, `cover`, `joined_runs` with `seam_ok` and the `Joined:` line, the judge given the parts as one item) are in `i6/changes.md`; the code as run is `stage3.py.D6.i6`, the tests `test_stages.py.at-D6.i6` (238 pass). The
design above is unchanged otherwise. Checked with no model against iteration 5's reviewed run and the final run (the same lines: `i6/replay-of-i5/`, `i6/replay-of-final/`); run with a model on the rerun's draw
(`../../../rerun-2026-11-22/run-stage3-mended/`). No reviewer has graded it.
