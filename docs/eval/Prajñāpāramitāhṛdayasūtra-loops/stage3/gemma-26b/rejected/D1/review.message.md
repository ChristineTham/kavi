[The final message of the Stage 3 review of design D1, iteration 1 (a new reviewer for the Stage 3 loop: fable, effort default, one reviewer per design, resumed by message for later iterations), saved as delivered. It is model output, not the author's word; it arrived as a hand-back of the subagent. The full report is `review.md` in this folder.]

Report written to /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-loops/stage3/gemma-26b/D1/i1/review.md (nothing else edited, no model run).

## VERDICT

**(a) The model's own lines against Stage 1: REJECT** (so design D1 is rejected)
1. More passing units than Stage 1: **NOT MET**, 10 against 10.
2. No worse on comprehensibility overall: **NOT MET**, 4 units worse, 0 better; comprehensibility faults 4 against 1.
3. No unit worse on accuracy: **NOT MET**, 8.2 and 9.2 are worse.

Counts: 21 units. Stage 1 passing 10 (0.1, 2.1, 3.1, 4.1, 4.2, 4.3, 5.1, 6.2, 9.2, 10.1). Stage 3 passing 10 (1.1, 2.1, 3.1, 4.1, 4.2, 4.3, 5.1, 6.2, 8.3, 10.1). Accuracy better / same / worse: 6 / 13 / 2. Comprehensibility better / same / worse: 0 / 17 / 4 (worse: 0.1, 5.1, 8.1, 9.1). No previous iteration.

Stage 3 gained 1.1 (a line Stage 1 omitted) and 8.3 (fully mended), and lost 0.1 ("the condensed matrix" copied from the gloss over Stage 1's "Shortened Version") and 9.2 (`pārasaṃgate` lost "completely"). Two judgement calls go in Stage 3's favour: 3.1 passes despite "profound" on the wrong noun, and 3.2's fragment line is let through on comprehensibility.

**(b) The final lines (after the conventions) against Stage 1: REJECT**, the same three conditions unmet. Passing 10 against 10; accuracy 6 / 12 / 3; comprehensibility 0 / 16 / 5. Taking the first-use convention as intended, it sinks no unit that passes in the model's lines. It does three things to units that already fail:
- 7.1: it writes `jñāna` on the "knowledge" of `vidyākṣaya` (matched by the English word, not the source word), which makes the final 7.1 worse than Stage 1 on accuracy.
- 9.2: broken. "Namely:" is inside the parenthesis after the mantra, the second `gate` (gone) is cut to a bare "gate", the parentheses nest, and the mantra is written twice.
- 0.1: broken. Parentheses nest inside the title's parenthesis and the source's square brackets are stripped ("sutra the condensed matrix").

Other CONV faults: 4.1, 6.2 (a list half Sanskrit, half English), 6.4, 9.1 and 1.2. "Bare after first use" is applied to some terms and not to others.

## Counts by origin (12 faults in the 11 failing units)

- **STAGE 3: 7**: 0.1 and 1.2 comp (gloss copied into the title), 3.2 acc (nominative made an object), 6.4 and 7.1 acc (`yāvat` dropped), 8.1 comp (calque), 8.2 comp (fragment with no verb). Three further worsenings do not fail their unit (5.1 plurals, 9.1 noun stack and "is truth, from the lack of falsehood", 3.1 "profound").
- **STAGE 2: 4**: 6.1 "unobstructed", 6.3 the sixth object missing, 8.2 acc "not afraid of the reality of mind-obscuration" (the opposite of the text), 9.2 `pārasaṃgate`. All four are words the frozen README flags; 8.2 and 9.2 overrode a correct Stage 1 and are the two accuracy-worse units.
- **INHERITED: 1**: 9.1 "incomparable".

Prompt causes of the STAGE 3 faults:
1. "reword or restructure it wherever it conflicts with the analysis or the word meanings" and "accurate to the analysis and the word meanings: every word and particle accounted for" make the model treat any different wording as a conflict and paste the gloss in.
2. Nothing says the analysis can be wrong or what to do when it disagrees with Stage 1; rule 3's "exactly as listed" makes Stage 2's glosses mandatory for the words of address.
3. The judge is asked for "accuracy to the analysis and the word meanings" and sees neither Stage 1 nor the neighbouring units.
4. "Where a sentence runs over several numbered verse lines, divide your English sentence across those lines" is applied to prose units; the parser also kept lines with inline unit numbers.
5. The refine is told to check against the free translation and fix what is "not natural", with no rule that an omission loses.

## CHANGES (for the redesign; exact wording is in the report)

1. **Grammar from the analysis, wording from the free translation.** The analysis decides case, number, tense, negation and completeness; its meanings are dictionary glosses that check the sense, not the wording. Stage 1's words are kept wherever the sense agrees; never a gloss in place of natural English, never Sanskrit word order.
   - Targets: 0.1, 1.2, 8.1, the worsenings of 5.1 and 9.1, and the draft's 4.3, 6.1, 6.4, 7.1.
   - Evidence: the draft's thinking builds every line as "Words: … Sentence: …" from the glosses.
   - Risk: a Stage 1 error of sense, not grammar, is kept (watch 8.3 and 6.1).
2. **A rule for disagreement, and a judge that measures against the original.**
   - Draft and refine: the analysis can be wrong for a word (a wrong cut, a neighbour's meaning, an unfitting dictionary sense); where it makes the sentence say the opposite of Stage 1 or nonsense, look at the original word again and keep Stage 1's reading if it fits.
   - Rule 3 loses "exactly as listed".
   - The judge asks which is the better translation of the original, with the analysis as a help; sense beats gloss-led nonsense and an omission loses. It is given Stage 1's passage and the neighbouring lines.
   - Targets: 8.2, 9.2, 6.4, 7.1, 6.3.
   - Risk: this lets Stage 3 overrule a line-3 meaning, which is the author's decision; the other road is the Stage 2 loop (the wrong cut of the long compound is a lexicon matter).
3. **One complete sentence for each prose unit; a number only at the start of its line.** Only verse lines may share a sentence. In code, a reply line containing another unit's number is cut there or asked again, never kept.
   - Targets: 3.1/3.2, the chain 8.1 to 8.3, the draft's inline numbers and its re-ask.
   - Risk: a prose sentence the segmenter cut in two; a wrongly supplied subject.
4. **The conventions pass.**
   - (a) Wrap an English word only when the unit's own source has that term's stem, and use that stem.
   - (b) After first use be consistent across the page; the author must say which way for plurals and compound members.
   - (c) Wrap nothing inside the title's parenthesis and keep the source's square brackets.
   - (d) Leave alone a unit already in the `word` (English) form of address, do not also print the bare formula, and keep the English of a word outside the formula outside the parenthesis.
   - Targets: the CONV faults of 0.1, 1.2, 4.1, 6.2, 6.4, 7.1, 9.1, 9.2.
   - Evidence: chrF falls from 65.2 to 56.1 at this step.
   - Risk: (d) touches the author's earlier ruling on how a mantra is shown.

No changes preceded this iteration.

## VARIANTS (graded on the accepted text after each pass)

`stage3.passK.txt` is the refine's raw proposal, not the accepted text.

- Draft alone: 8 passing; accuracy 6 / 11 / 4; comprehensibility 0 / 12 / 9; REJECT.
- Draft + pass 1: 10 passing; 6 / 13 / 2; 0 / 15 / 6; REJECT.
- Draft + passes 1 and 2: the same; REJECT.
- Draft + passes 1 to 3 (the result; pass 4 changed nothing): 10 passing; 6 / 13 / 2; 0 / 17 / 4; REJECT.

No variant passes, so none is kept as a design. The refine step with a judge is worth carrying into the next design: it lifts passing units from 8 to 10 and halves both kinds of worsening, nearly all in pass 1. The draft and its re-ask took 589 s; the passes and judges took 1,839 s of 2,433 s. Two passes is a sensible cap for a text this size.

- **Kept by the judge (11):** 2.1, 3.1, 4.3, 6.1, 7.1, 8.1 in pass 1; 6.3 in pass 2; 6.1, 6.4, 7.1, 9.2 in pass 3.
- **Discarded rightly (4):** 4.2, 9.1, 8.2 in pass 2, and 6.2 in pass 2 (the proposal had lost "no feeling": real damage, stopped).
- **Discarded wrongly (2):** 8.2 in passes 1 and 3, the two proposals with the correct "non-existence".
- **Damage:** no accepted change damaged a correct unit. 6.4 and 7.1 in pass 3 traded a misrendered `yāvat` for an omitted one (failing before and after). 3.1 lost the correct "looked closely at" for Stage 1's "was observing" in pass 1.

## MODEL NOTES

- The draft is built from Stage 2's glosses in source order; Stage 1 is consulted only when the result puzzles it. The refine does the opposite and pulls back to Stage 1's wording.
- So the draft imports Stage 2's errors and gloss-English, and pass 1 restores Stage 1's sentences with Stage 1's errors (`yāvat`, "was observing"). Neither step joins Stage 2's grammar to Stage 1's English.
- Where Stage 2 is right and its gloss is plain English, the correction lands and stays ("three spheres of time", "unrivalled", "spotless, not pure", the plurals of 6.2, the genitive of 8.1).
- Where Stage 2 is wrong it beats a correct Stage 1 (8.2, 9.2), and the judge defends it knowingly: "Even if 'non-existence' makes more sense philosophically, A follows the provided analysis."
- It notices trouble in its thinking and does not act on it (4.3 "thus shaped"; the judge on 6.4 calls A "more faithful" and answers B).
- Format: the first draft put runs of units on one line with the numbers inside (3.1, 8.1), costing a re-ask; it writes "[one]" in brackets though no rule offers them.
- Possessive compounds and nominal sentences are its weakest point (`cittāvaraṇaḥ`, `niṣṭhanirvāṇaḥ` as bare nouns, `pañca skandhāḥ` as an object).
- Thinking is long (263,000 characters for 21 units) and mostly restates rules and glosses; the fourth refine pass spent 204 s to change nothing.

## STOP?

**No.** REJECT under all three conditions, for the model's lines and for the final lines. Seven of the twelve faults are Stage 3's own, each with a general cause in the prompt or the judge; the two accuracy-worse units come from Stage 2's flagged glosses, which this design makes binding.
