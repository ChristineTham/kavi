[The final message of the Stage 3 review of design D2, iteration 1 (a new reviewer for D2: fable, effort default, one reviewer per design, resumed by message for later iterations), saved as delivered. It is model output, not the author's word; it arrived as a hand-back of the subagent. The full report is `review.md` in this folder.]

The full report is written to /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-loops/stage3/gemma-26b/D2/i1/review.md. Nothing else was edited; no model or kavi command was run.

VERDICT

(a) The model's own lines against Stage 1: REJECT.
- Condition 1 (more passing units than Stage 1): NOT MET, 10 against 10.
- Condition 2 (no worse on comprehensibility overall): NOT MET, 3 units worse and 1 better; comprehensibility faults 4 against 1.
- Condition 3 (no unit worse on accuracy): NOT MET, 9.2 is worse.
- Counts: 21 units. Stage 1 passing 10 (0.1, 2.1, 3.1, 4.1, 4.2, 4.3, 5.1, 6.2, 9.2, 10.1). Stage 3 passing 10 (1.1, 2.1, 3.1, 4.1, 4.2, 4.3, 5.1, 6.2, 8.3, 10.1). Accuracy better / same / worse 5 / 15 / 1. Comprehensibility better / same / worse 1 / 17 / 3.
- Stage 3 gained 1.1 (Stage 1 omitted it) and 8.3 (fully mended). It lost 0.1 (Stage 2's gloss "the condensed matrix" in the title) and 9.2 (`pārasaṃgate` lost "completely"). These are the same two gains and two losses as D1.
- Against D1 (10 against 10; accuracy 6 / 13 / 2; comprehensibility 0 / 17 / 4): slightly better, still rejected. 8.2 is now better than Stage 1 instead of worse. But three things D1 had mended from Stage 2 are lost: "not pure" in 6.1, the plurals of 6.2, the genitive of 8.1.

(b) The final lines (replay-2) against Stage 1: REJECT, same conditions unmet, same counts.
- The conventions sink no passing unit and add no accuracy fault; D1's wrong `jñāna` in 7.1 is gone.
- CONV faults remain in 1.1 (first-use wrap inside the title's second writing), 1.2 (a stop added), 4.1 (second "emptiness" left in English between a wrapped and a bare term), 6.4 ("eye `dhātu` (component), and no mind component"), and 9.1 (the standalone `mantraḥ` not made bare).
- Inconsistencies of plurals and compound members in 6.1, 6.3, 7.1, 9.1, 10.1 are listed for the author's ruling, not ruled on.
- `vidyā` is no longer wrapped at its first use in 7.1; its wrap moves to 9.1.
- Objective scores, beside the grades: chrF 63.6 (Stage 1), 65.3 (model lines), 54.8 (final); word F1 71.9, 71.4, 62.6.

COUNTS BY ORIGIN (13 faults in the 11 failing units)
- STAGE 3: 9 (0.1 comp, 1.2 comp, 3.2 acc, 6.1 acc "not impure", 6.4 acc, 7.1 acc, 8.1 acc, 8.1 comp, 8.2 comp), plus one worsening that does not fail its unit (9.1 "the great knowledge incantation").
- STAGE 2: 3 (6.1 "unobstructed", 6.3 the sixth object, 9.2 `pārasaṃgate`). All three are words flagged in the frozen README.
- INHERITED: 1 (9.1 "incomparable", "not from falsehood").
- Prompt causes of the STAGE 3 faults:
  - "it is your base: keep its words wherever they are right. Change a sentence only where the analysis shows an error" makes the model copy Stage 1. Eleven of the 21 lines are Stage 1's sentence unchanged, and no word's case is checked against the English.
  - Rule 5's formulas sit in a list while the analysis line says `yāvat — as far as`. The rule was quoted three times in the thinking and never applied.
  - The disagreement rule gives the tie to the free translation, so a right analysis was overruled in 6.1.
  - A compound's phrase-gloss is still copied as wording, and rule 3's list hands over Stage 2's glosses.
  - Nothing says who the subject is when the original names none (8.1, 8.2).
  - The judge accepted a version of 8.1 that its own thinking had shown to be wrong.

CHANGES (for the next design, written from the specification; not patches)
1. The check of each word is made by the code and shown on the unit.
   - In the analysis block, a particle's house English (the `language.py` table: the list-closing particle as "and so forth up to" with the repeated negation) replaces the dictionary sense on the word's own line.
   - After each unit's words, `Check:` lines built from line 2 alone: "N members in this list compound: N things in the English"; "nominative, no verb of its own: a sentence by itself ('there are …')"; "genitive: 'of …' or '…'s', not the subject"; "plural"; "this particle must be rendered".
   - Prompt wording: "Under each sentence the lines marked Check name what its English must show. Before you keep the free translation's sentence, see that it shows each of them; if it does not, change it there and nowhere else."
   - Targets: 3.2, 6.4, 7.1, 8.1 acc, 6.3, the plurals of 6.2.
   - Evidence: rule 5 quoted and unused; the Stage 1 loop found hints on the words obeyed.
   - Risk: a check built from a wrong parse is obeyed too, so it must use line 2 only, never line 3's glosses.
2. The disagreement rule decides by the original word, in both directions, and words of address take their English from the free translation.
   - Prompt wording: "Where the analysis and the free translation disagree about a word, neither wins by default. Look at the original word: if the analysis divides it into the parts it really has and its negation, case and number are those of the word, the analysis is right and the free translation is changed; if the analysis cuts the word at the wrong place or gives it a neighbour's meaning, the free translation's reading stays."
   - Rule 3 lists the words only: "Write each as the word in backticks followed by its English in parentheses; where the free translation already writes a word so, keep its English."
   - Targets: 9.2 (the accuracy-worse unit in both D1 and D2), 6.1.
   - Evidence: in 8.2 the model re-cut the long word itself and got "non-existence"; in 6.1 the present wording sent a right analysis away; 9.2's thinking copies rule 3's list.
   - Risk: a wrong Stage 1 English for a word of address stays. Whether Stage 3 may overrule a line-3 meaning is still the author's decision.
3. A sentence about a person the original does not name gets that person as subject.
   - Prompt wording: "Where the original has no subject of its own, or its only nominative is a compound that describes a person ('one whose …', 'one who has …'), write the person as the subject ('he', 'one whose …') and the description as what is said of him. A describing phrase never opens a sentence that has no one for it to describe, and a description is never written as a bare noun after the verb."
   - Targets: 8.1 and 8.2 comp ("dwells, a mind-obscuration"; "Unafraid … and surpassing …, there is final extinguishment").
   - Risk: a wrongly supplied subject; a dependent compound read as possessive.
4. The judge answers two questions, and a version it cannot understand loses.
   - Prompt wording: "For each sentence answer first: which version would a reader who does not know the language understand at once? Then: which is the more faithful? B replaces A only if it is no worse on the first question and better on at least one. If neither version says what the original says, keep the one that is natural English."
   - In the code: a verdict is matched by the full unit number, and a reply naming another number is asked again. In pass 2 the judge replied `3: A` for 3.1 and it was read as no verdict (`"verdicts": {}`); a `3: B` would have been lost the same way.
   - Target: 8.1, damaged by an accepted change.
   - Risk: a fluent error is kept; an omission must still lose.

The changes of design.md in this run:
- (1) Grammar from the analysis, wording from the free translation:
  - the wording half helped: no calques in 4.3, 5.1, 6.1, 6.4, 7.1, and the draft is worse than Stage 1 in 2 units, not 9;
  - the grammar half hurt: Stage 1's sentence is kept in 3.2, 6.4, 7.1, 8.1, and D1's mends in 6.1, 6.2, 8.1 are lost;
  - it did nothing for compound phrase-glosses (0.1, 1.2, 9.1).
- (2) Disagreement rule: helped 8.2, did nothing for 9.2, hurt 6.1.
- (3) Judge against the original: nothing measurable in four judgments; it kept 8.3 and 3.1's stop and accepted the damage to 8.1.
- (4) One sentence per unit, number at the start: helped (no inline numbers, no re-ask, no semicolon chain).
- (5) "An omission loses": no pass dropped anything, but the existing omissions in 6.4 and 7.1 were not restored.
- (6) Formulas in the rules: did nothing.
- (7) Conventions pass: (a) to (d) all helped (7.1, 0.1, the brackets, 9.2 after the replay-2 mend). Left over: 1.1, 1.2, 4.1, 6.4, 9.1 and the plurals and compound members.
- (8) Backstop of 3: not reached.

VARIANTS (graded on the accepted text)
- Draft alone: 9 passing; accuracy 5 / 15 / 1; comprehensibility 1 / 18 / 2; REJECT.
- Draft + pass 1: 10 passing; 5 / 15 / 1; 1 / 17 / 3; REJECT.
- Draft + passes 1 and 2 (the result): identical to pass 1; REJECT.
- No variant passes, so none is kept.
- Pass 1 made one real gain (8.3 "unrivalled"), one cosmetic (3.1's stop) and one loss (8.1 "mind-obscured" became "a mind-obscuration").
- Pass 2 proposed only taking the article off 3.1 (a misreading of rule 1) and gained nothing.
- The refine and judge calls took 1,802 s for a net of one word. As built they are not worth their time on this design, because the draft is the free translation and a refine that checks against the free translation finds nothing. With the check lines of change 1, one pass would have something to check.
- The judge kept 3 (3.1, 8.1, 8.3) and discarded 1 (3.1 in pass 2, rightly, though only by the unparsed verdict).
- No passing unit was damaged; one failing unit (8.1) was made worse on comprehensibility.

MODEL NOTES
- D2's model copies Stage 1; its check is gloss list, free translation, "Result". D1 assembled from glosses and D2 swung to the other pole. Neither joins Stage 2's grammar to Stage 1's English.
- It reads the grammar and does not act on it: the plurals of 6.2, the genitive of 8.1, `caryāṃ`, and the `yāvat` rule are all noted and then the free translation is kept.
- Given leave to doubt the analysis, it re-cut the wrongly divided word of 8.2 itself and got "non-existence" right. This is the best thing in the run.
- The same leave made it keep Stage 1 against a correct analysis in 6.1, after reasoning correctly that `vimala` is "pure".
- A compound's gloss is still taken whole as wording (title, "the great knowledge incantation", five sense objects, rule 3's list).
- Possessive compounds and subjectless sentences remain its weakest point (8.1, 8.2).
- The thinking is long and circular: 40 lines on one negation, and 52,000 characters in refine pass 1 for three small changes.
- The refine misapplies rule 1 ("bare") to the English article.

STOP? No. REJECT under all three conditions, for the model's lines and for the final lines. Nine of the thirteen faults are Stage 3's own, each with a general cause. This is the second design rejected in a row; by the brief's rule a third stops the work for the author.
