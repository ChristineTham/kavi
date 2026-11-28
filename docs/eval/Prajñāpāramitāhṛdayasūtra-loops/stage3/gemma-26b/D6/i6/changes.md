# Stage 3, design D6, iteration 6 (2026-11-23): two mends at the author's word

**The author:** to "Mend the two Stage 3 faults and run Stage 3 again on this draw?" they answered **"Yes, mend them"**. The faults are those the rerun of 2026-11-22 showed (`../../../../rerun-2026-11-22/reading.md`): on that draw Stage 3
made 9.1 and the pair 3.1/3.2 worse than Stage 1's own text.

Nothing of the design changes: the text is Stage 1's, every edit is grounded on a Stage 2 entry, the code's checks and the judge decide. The edit prompt, the judge's instruction and every rule are as in iteration 5; a prompt differs from
iteration 5's only where a sentence of the translation runs on into the next.

## 1. The copy step reads a reply that runs on (`copy_candidates`)

The fault: qwen's copy reply listed all 21 sentences and then argued with itself to its limit ("Wait, I need to check 9.2. … 9.1 ends with …"). The reader took the LAST line that began with a sentence number, and put any unnumbered text
under the last numbered line; so lines of the argument replaced four good copies, were refused as not being Stage 1's words, and 3.2, 9.1, 9.2 and 10.1 were taken as missing and written anew from the analysis, unjudged.

The mend: every line a reply gives for a number is kept, in order, and the copy step takes the first that stands in the free translation. An empty line ends a sentence that ran over its line.

## 2. No word of the free translation is left out (`cover`)

The fault behind the fault: the model's own first copy of 9.2 was "It is thus—." and left the mantra's line with no sentence. Nothing checked that every word of Stage 1's text had been given to a sentence.

The mend: after the copies (and the one re-ask), the code finds where each sentence's words stand in the free translation, in the text's order, and gives the words that no copy took to a sentence by their place: to the sentences whose copy is
missing there (one sentence each, the last taking what is left; where there are fewer sentences than missing copies, first to those the copy call did not itself call absent), else to the sentence they follow (its copy ended early), else to the
one they stand before. Two copies that overlap are divided where the second begins. With no copy that stands at all there is no place to go by, and nothing is given (as before, every sentence is then written). Titles are as before. Recorded:
`placed` in the baseline pass of `stage3.passes.json`, and in the run's statistics.

## 3. A sentence of the translation divided between numbered sentences is decided as one (`joined_runs`, `seam_ok`, `join_notes`)

The fault: Stage 1 wrote 3.1 and 3.2 as one sentence ("…, looked back and saw that the five collections are empty of intrinsic nature."). Each numbered sentence was edited and judged by itself: the second half was replaced by a sentence of its
own while the first kept "… looked back and saw that", and the mend of the first half alone ("… examined.") was put back because, by itself, it "says less".

The mend, in three parts:
- **Recognised:** within a paragraph, a sentence whose words do not end with a stop runs on into the next; such a run is one sentence of the translation (worked out again in each pass from the text as it stands).
- **Said:** under the words of each such sentence the edit prompt has one line, `Joined: in the translation this sentence runs on into [n] / continues [n] (one sentence there, divided between them). An edit must leave them reading as one
  sentence, or make each a sentence of its own.` It is not a `Problem:` line and counts as none.
- **Decided together:** an edit that breaks the join (the first part now ends with a stop and the second still begins in the middle of a sentence, or the first still runs on into a part that now begins a new sentence) is put back by the code,
  with a note, once. Otherwise the judge is given the run as ONE item (the analyses of its sentences, A and B for them together, one answer under the first number), the problems of the parts are counted together, and the parts are kept or
  put back together; if a check puts one part back, the others go back with it.

## What was checked before the model run

- 238 tests pass (232 and six new: `tests/suite.txt`).
- Replays of recorded replies through the new code, no model (`replays.sh`): iteration 5's reviewed run on gemma and the final run on qwen come out the same in every kept line (`replay-of-i5/`, `replay-of-final/`): neither has a sentence that
  runs on or a word left out, so nothing changes for them. The rerun's copy reply now gives all 21 sentences their own words, 9.2 with the mantra's line (`replay-of-rerun/`), and its two runs of joined sentences are found (3.1 with 3.2;
  6.2 to 6.4).
- The edit prompt for this draw: `prompt-offline-rerun.txt`.

## Not done

No reviewer has graded iteration 6, and it has not been run on gemma's frozen inputs with a model (the replay says it would do there what iteration 5 did). Verse lines are joined by the same rule (a verse's lines are one sentence): not yet
run on a verse text.
