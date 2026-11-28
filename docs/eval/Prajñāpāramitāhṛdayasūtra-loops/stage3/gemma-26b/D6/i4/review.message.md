# The reviewer's final message (D6 iteration 4), as sent

Report written (the only file written; no model and no kavi command run): /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-loops/stage3/gemma-26b/D6/i4/review.md

**VERDICT: PASS by the rule's three conditions. The run does not keep the author's definition of a surgical edit: two of its six kept changes break it.** The rule does not count that; the audit does.
1. More passing units than Stage 1: met, 17 against 12 of 21.
2. No worse on comprehensibility overall: met at the level the rule counts (one comprehensibility fault in each, 8.2, the same sentence; no unit better, none worse). Three blemishes below that level are recorded, not counted (iteration 1 had one): 6.3 "there are no form, sound, smell, taste, touch, or things"; 7.1, one flat list of twelve items where Stage 1 has three groups; 8.1 "The one with mind-obscuration". Each is understood at once, reads a little less smoothly than Stage 1's sentence, and is right where Stage 1's is wrong. Counted as WORSE they would fail the condition, as iteration 1's one would have.
3. No unit worse on accuracy: met, none.

Counts: units 21; Stage 1 passing 12; Stage 3 passing 17 (Stage 1's twelve and 3.2, 6.3, 6.4, 7.1, 8.1); accuracy better / same / worse 5 / 16 / 0; comprehensibility 0 / 21 / 0. No unit Stage 1 passes is lost. Four still fail: 6.1, 8.2, 8.3, 9.1. (With the once-written title counted as two omitted units: Stage 1 10, accuracy 7 / 14 / 0, same verdict.) The conventions pass's forms are counted neither way, as your brief says: 25 first-use forms, the bare Sanskrit term in the same 19 places; chrF 66.9 before them, 57.3 after.

**FAULTS BY ORIGIN:** INHERITED 1 (6.1 "unhindered"). STAGE 2: 0 kept. STAGE 3 left standing though Stage 2 shows the right reading: 7 (6.1 "not impure"; 8.2's two accuracy faults and its broken sentence; 8.3's two; 9.1). STAGE 3 introduced, not counted: the 3 blemishes. STAGE 3 against the definition: 2 kept edits. Causes:
- 8.3, 9.1, 6.1's "not impure": the word-by-word instruction is not followed. The thinking gives each sentence one line ("No issues."), and `left_out` is empty in every pass of three runs.
- 8.2: two attempts, each a new sentence with a new error ("… is final extinguishment"; "… is not afraid of the non-existence of mind-obscuration"), each put back by a check. The second error comes from Stage 2's flagged "not afraid of". Largely Stage 2's to mend.
- 6.1's rewording: a Check line the sentence already satisfied, read as an order ("I'll leave it unless strictly required. But let's be safe.").
- 7.1's rewrite: after a garbled first attempt and a nine-problem note, the second pass says "Let's reconstruct sentence 7.1 based on rules and analysis" and builds it from the word list. D6 has no measure of an edit against the size of its fault.

**EDITS:** 9 proposed in two passes, 9 applied by the code, 0 refused. 6 kept (the judge said sound=yes, faithful=B for all six it was shown); 3 put back, all by the code's checks before the judge. Of the six kept: grounded and no more than the fault asks, 4 (3.2, 6.3, 6.4, 8.1); grounded for one phrase and a rewrite beyond it, 1 (7.1: the recorded span covers 44 of the sentence's 48 words, 16 gone, where iterations 1 and 3 mended the same fault with 2); NOT GROUNDED, 1 (6.1: "are characterised by emptiness" → "have emptiness as their characteristic", one sound wording for another). Of the three put back: 7.1's first attempt (grounded, broke off into the Sanskrit); 8.2's first (hung on Stage 2's wrong-cut entry); 8.2's second (a grounded entry, with the flagged "not afraid of" written in). 25 of 308 words replaced (iteration 1: 5); 15 sentences untouched. Changes with no ground in the final text: 6.1's rewording; in 7.1 everything beyond the formula. Missed: six faults Stage 2 shows, in four sentences.
Does the run keep the author's definition of a surgical edit? **No.** Four of the six kept changes do. 6.1 changes sound words with no fault behind them, and 7.1 rewrites a sentence whose fault was one missing phrase. Both passed the grounding test and the judge. The checks stopped the three edits that would have made a sentence wrong; nothing in the design stops an edit that makes a sentence different without need.

**CHANGES since iteration 1, in this run:**
- My change 1 (Problem lines for the nominative and genitive Checks): helped. 3.2 and 8.1 mended at once, two passing units. Your addition of the noun and its English is what the model copied; as I wrote it, iteration 2 got a sentence with the genitive hung on nothing.
- My change 2 (the judge's two answers, "kept only when neither is A"): hurt. Iteration 2 kept nothing. The change was wrong: I took the judge's "A is much more natural" for a judgement it makes pair by pair; it says it of every pair. Its prompt sentence helped once (6.3 keeps the list's pattern) and was not followed once (7.1).
- Your reworking of change 2 (`sound` of the edited sentence alone): helped against iteration 2, did nothing as a guard. Six of six kept, 6.1's rewording and 7.1's rewrite among them. `faithful` is now B in 34 pairs of 34.
- My change 3 (`left_out`): did nothing for its targets; the list has stayed empty. Possible cost, not shown by one run each: with "most sentences get none" gone, 6.1 was reworded where iteration 1 left it alone.
- My change 4 (asked again after a pasted meaning): did nothing here; the case arose only when 8.2 had already been told once.
- Iteration 3's mends: the genitive Check naming its noun, helped; a name with its case word no pasted meaning, helped (8.1 kept); the Unicode form, `added_renderings`, the runaway stop: not called on in this run.
- Iteration 4's change (a problem line for the describing-compound Check): helped. It put back 8.2's "… is final extinguishment" before the judge. Its limit: the retry wrote another wrong sentence, so 8.2 ends as Stage 1's.
- D6's own `lost_renderings`, tested by a run for the first time: helped (7.1's garbled first attempt put back).

**CHANGES proposed (most valuable first; the first two need no model):**
1. A Check line is shown only where the code cannot see that the sentence already shows it: not the formula's when the sentence has the formula, not a list's when it has a list of that size, not the nominative's or genitive's when their tests find nothing, not a describing compound's when the sentence has the English of every member outside a "there is …" clause and not as "is" with the bare noun. Targets 6.1's rewording and the satisfied four-item Check that fed 7.1's rewrite. Risk: the test can hide a hint the model needed.
2. A mend that only adds takes almost nothing out, and a retry starts from the sentence as it stands. For a missing formula or a left-out word, an edit that takes more than three words out gets the problem "the fault is a word left out: put its English at its place and change nothing else (this edit takes N words out of the sentence)". The put-back note gives at most two problems and ends "Start again from the sentence after `Translation:`: copy it and change only what the fault requires." A second note is allowed when the reason is new; without that, 7.1 would have fallen back to Stage 1's and the unit been lost.
3. Replace the judge's `faithful` question, after measuring the replacement alone: "`says`: does B say something that A does not say? `more` / `same` / `less`", with `same` (for a sentence with no problem) and `less` put back. Measure on this run's 6.1 pair, iteration 2's plural pair and a synonym pair against the sound mends; if it answers `more` for all, drop the question.
4. Measure `left_out` alone, then make it Problem lines or take it out: one call asking, for every word of the analysis, the sentence's words that render it or `none`, an entry required per word. If the three words with no English come back `none`, each becomes a Problem line (without quoting the analysis's meaning); if not, remove the instruction. Evidence: all five Problem lines of this run got an edit; the instruction got none in three runs.

**Comparison with iteration 1:** better by the rule's counts, 17 passing against 15, nothing lost; worse in the audit and in smoothness. Unit by unit: 3.2 better (now passes); 8.1 better (now passes; the wording is Stage 2's where iteration 1 had Stage 1's own); 6.3 a little better (the list's pattern kept); 7.1 worse (the same accuracy, a flat rewrite where iteration 1 changed two words); 6.1 the same sentence in other words, worse as an edit (no ground); 8.2 the same.
**Against D4 iteration 1:** better by one passing unit, 17 against 16 (8.1's genitive now stands with its noun).

**VARIANTS:** none given. The judge kept six of six; the checks discarded three before it; no pass damaged a correct unit.

**MODEL NOTES:**
- It acts where the code points: five Problem lines, five edits, four right at once. The only edits with no Problem behind them were 6.1's rewording and 8.2's two attempts.
- It does not read word by word when told to.
- It reads a Check line as an order, also where the sentence already agrees.
- Copying a long sentence it can lose the thread; told so at length, it rebuilds the sentence instead of mending Stage 1's.
- Where it rebuilds it writes Stage 2's wording ("mind-obscuration", "surpassing distortion", "not afraid of"). It kept Stage 1's "non-existence" against the wrong cut both times.
- `issue` follows no rule: the same missing formula is "grammar" on the first attempt and "meaning" on the second.
- The judge takes B for the corrected version ("the prompt implies B is the improved version") and checks compliance with the Check lines, not what the two versions say.
- 2,240 s on a heavily loaded host (iteration 1: 361 s).

**STOP? No.** The verdict is PASS, but STAGE 3 faults remain that a general change could reach: the two kept edits against the definition (changes 1 and 2), rewordings no check sees (3), and 8.3, 9.1 and 6.1's "not impure" (4, if the measurement bears it out). 8.2 waits for Stage 2; the form of a term after its first use waits for the author's ruling.
