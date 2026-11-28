# The reviewer's final message (D6 iteration 5), as sent

Report written (the only file written; no model and no kavi command run): /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-loops/stage3/gemma-26b/D6/i5/review.md

**VERDICT: PASS, and this run keeps the author's definition of a surgical edit.**
1. More passing units than Stage 1: met, 17 against 12 of 21.
2. No worse on comprehensibility overall: met. One comprehensibility fault in each (8.2, the same sentence); no unit better, none worse. One slight blemish recorded, not counted: 8.1's "The mind-obscured one" (iteration 4 had three, iteration 1 one).
3. No unit worse on accuracy: met, none.

Counts: units 21; Stage 1 passing 12; Stage 3 passing 17 (Stage 1's twelve and 3.2, 6.3, 6.4, 7.1, 8.1); accuracy better / same / worse 6 / 15 / 0 (those five and 8.3); comprehensibility 0 / 21 / 0. No unit Stage 1 passes is lost. Four still fail: 6.1, 8.2, 8.3, 9.1. (With the once-written title counted as two omitted units: Stage 1 10, accuracy 8 / 13 / 0, same verdict.) chrF 67.3 after the passes and the judge (iteration 4: 66.9; iteration 1: 66.5), 57.6 after the conventions.

**FAULTS BY ORIGIN:** INHERITED 1 (6.1 "unhindered"). STAGE 2: 0 kept. STAGE 3, left standing though Stage 2 shows the right reading: 6 (6.1 "not impure"; 8.2's two accuracy faults and its broken sentence; 8.3 "three realms"; 9.1). Causes:
- 8.3's "three realms": the model mended it in the first pass ("spheres of time", grounded and right). `copied_glosses` put the mend back unjudged as a pasted meaning. The note then said "keep the sentence's own words for that word", and for a `meaning` edit those words are the fault. The model gave the mend up: "if 'the three realms' is an acceptable rendering of `tryadhva`, I should leave it." That clause of the note is my wording, from iteration 1's change 4.
- 6.1's "not impure" and 9.1: the model's own reading ("Match: Yes."; "This is okay."). The same prompt brought 6.1's mend in iterations 2 and 3; it comes and goes with the sample.
- 8.2: Stage 2. The first attempt followed the flagged "not afraid of" into "not afraid of the non-existence"; the second followed the Check line built on the wrong cut into "He has a covering of the mind". Both put back, rightly.

**EDITS:** 9 proposed in two passes, 9 applied, 0 refused. 6 kept (the judge said sound=yes, says=more for all six it was shown, rightly each time). 3 put back, all by the pasted-meaning check before the judge: two rightly (8.2 twice), one wrongly (8.3's "spheres of time"). Of the six kept: GROUNDED 6, NOT GROUNDED 0, STAGE 2 WRONG 0; accuracy better in six, the English the same in six. 15 sentences untouched; 14 of 308 words replaced. Changes with no ground in the final text: none. Missed: five faults Stage 2 shows, in four sentences, beside seven mended.
Does the run keep the author's definition of a surgical edit? **Yes.** Each of the six kept changes rests on a grammar or word-meaning issue that Stage 2 shows for a word of its own sentence, and none goes beyond its fault. No kept change fails the test; the nearest thing to an exception is 8.1's verb, moved in front of "relying on …" without need (order only, no word replaced). Two notes: the `issue` label is still wrong for 6.3 (meaning, for a compound's members), and the one edit that was the definition's plainest case, a meaning Stage 2 has right and the sentence has wrong (8.3), was made by the model and removed by the code.

**CHANGES, what each did in this run:**
- Check lines shown only where the code cannot see the sentence shows it (my change 1): helped. 9 lines sent, not 14; 6.1 left alone; 7.1 mended with two words gone.
- A mend that only adds takes almost nothing out; the short note; told again per kind of reason (my change 2): the size rule and the second telling were not called on. The note's ending, "Start again from the sentence after `Translation:`", helped (8.3's second edit adds one word); its clause "keep the sentence's own words" hurt (8.3's right mend given up).
- One word in its forms for the counts: not called on.
- The judge's `says` (my change 3): helped in the measurement (`same` for a rewording and two synonym swaps, where `faithful` was B 34 times of 34); in this run `more` six of six, rightly, with nothing to stop. It is no guard against a wrong Stage 2 meaning (`more` for "thus shaped" in the measurement and for "of emptiness characteristic" in attempt 3).
- The alignment call (my change 4): off here, so nothing; in attempt 3 it hurt.
- Replies that cannot be used asked for again (points 6 and 7): not called on.
- A pasted meaning always puts an edit back: the three put-backs were under the older rule; right twice, wrong once.

The decision to switch the alignment call off is sound, as a holding position. In attempt 3 its problem lines brought 3.1 "practising the profound course of conduct in the perfection of wisdom" (a passing unit made wrong) and 6.1 "all things are of emptiness characteristic" (Stage 2's flagged wording for sound English), both kept by the judge; that run would have failed the rule on accuracy. The measurement I asked for showed the call finds the words; it could not show what the edit call does with a problem line. The two mends made since would have stopped both edits, but no run has shown it, and on this text the call adds one word that this run found without it. Keep it off for the Heart; before another text, one reviewed run with the mends in.

**CHANGES proposed (two; I have no third the evidence supports):**
1. The note after a pasted meaning tells a `meaning` mend to be said in other words, not undone. Where the pasted meaning is the meaning of the word the edit itself rests on, and its issue is `meaning`: "for `<word>` it writes the analysis's wording '<the pasted words>' word for word. If the sentence's own words for that word say another thing than the original word, give the mend again and say the word's meaning in words of your own, as few as are right; if they say the same thing, give no edit." Targets 8.3's "three realms" (the unit would pass). Risk: the same door lets a flagged meaning in, reworded. The larger question is the author's: `copied_glosses` put back two wrong sentences and one right mend here, and the right mend is the kind of change their definition names.
2. The code records `issue` from the kind of problem an edit answers; the model's label is kept only for the others. Targets the report's count of grammar and meaning edits. No risk.

**Comparisons.** Against iteration 4: better. The same 17 passing units; 3.2 loses its stray "the"; 6.1 is Stage 1's again (no ungrounded rewording); 6.3 is sound English ("no forms, sounds, smells, tastes, touches, or things"); 7.1 is the two-word mend, not the flat rewrite; 8.1 reads a little better; 8.3 gains "unrivalled"; worse in none; the audit turns from no to yes; 14 words replaced against 25. Against iteration 1: better. 17 passing against 15 (3.2 and 8.1 gained); 6.3 smoother; 8.3 improved; worse in none. Against D4 iteration 1: better by one passing unit, 17 against 16 (8.1).

**VARIANTS:** none given. The judge kept six of six; the check discarded three before it; no pass damaged a correct unit.

**MODEL NOTES:**
- Five Problem lines, five right edits at the first attempt, none larger than its fault: the best first pass of the three runs I have graded.
- With the satisfied Check lines out of the prompt it left sound sentences alone.
- It found one wrong meaning by itself ("three realms": "This is a mismatch") and passed two others by.
- Told to keep the sentence's own words, it reasons its right mend away, then finds the word the sentence lacked.
- 8.2: two more new sentences, each built on a wrong entry of Stage 2; it sees the cut is odd and obeys it ("but I must use what's there").
- The judge takes what the analysis says for what the original says.
- 1,056 s: edit passes 528 s and 371 s, judges 112 s and 15 s.

**STOP? No, by the rule, and nearly yes.** One STAGE 3 fault remains that a general change can reach: 8.3's "three realms" (change 1). After that I would stop on this model: 6.1's "not impure" and 9.1 come and go with the sample, and 8.2 waits for Stage 2. For the author: whether `copied_glosses` stays as it is, and the form of a term after its first use.
