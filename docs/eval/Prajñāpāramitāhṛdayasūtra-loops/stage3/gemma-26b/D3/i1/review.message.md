[The final message of the Stage 3 review of design D3, iteration 1 (a new reviewer for D3: fable, effort default, one reviewer per design), saved as delivered. It is model output, not the author's word; it arrived as a hand-back of the subagent. The full report is `review.md` in this folder.]

The full report is written to /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-loops/stage3/gemma-26b/D3/i1/review.md. Nothing else was edited; no model or kavi command was run.

VERDICT:

(a) The model's own lines (`model-lines.txt`) against Stage 1: REJECT.
- Condition 1 (more passing units): MET, 12 against 10.
- Condition 2 (no worse on comprehensibility overall): NOT MET, 5 units worse and 1 better; comprehensibility faults 6 against 1.
- Condition 3 (no unit worse on accuracy): NOT MET, 4.3 is worse.
- Units 21. Stage 1 passing 10 (0.1, 2.1, 3.1, 4.1, 4.2, 4.3, 5.1, 6.2, 9.2, 10.1). Stage 3 passing 12 (0.1, 1.1, 1.2, 2.1, 4.2, 5.1, 6.3, 6.4, 7.1, 8.3, 9.2, 10.1).
- Accuracy better / same / worse: 8 / 12 / 1. Comprehensibility better / same / worse: 1 / 15 / 5.
- Gained six passing units (1.1, 1.2, 6.3, 6.4, 7.1, 8.3). Lost four that Stage 1 passed: 4.3 ("that form is thus shaped", Stage 2's flagged gloss written into a correct sentence) and 3.1, 4.1, 6.2 (the model's doubled-backtick ``ārya` (noble) and ``Śāriputra` (Śāriputra)). 6.1 is better on accuracy ("spotless, not pure") and worse to read ("are of emptiness characteristic").

(b) The final lines (replay-1) against Stage 1: REJECT.
- Condition 1: MET, 15 against 10 (the twelve above plus 3.1, 4.1, 6.2, whose backticks the mended code cleans).
- Condition 2: NOT MET, 2 units worse (4.3, 6.1) and 1 better (8.2); faults 3 against 1.
- Condition 3: NOT MET, 4.3.
- Accuracy 8 / 12 / 1; comprehensibility 1 / 18 / 2.
- The conventions sink no unit that passes in the model's lines. CONV faults remain in 3.1 ("noble": the cleaning keeps the English and drops the honorific, which Stage 1 had bare), 4.1 (second "emptiness" left English), 6.1 ("of emptiness `lakṣaṇa` (characteristic)"), 6.4 ("eye `dhātu`" then "mind component"). `vidyā` is not wrapped at its first use in 7.1 and is wrapped in 9.1. On the open question, with no ruling made: after first use the simple word is bare, while plurals and compound members stay English, so one term is bare and English in the same paragraph, and once in the same line (6.4).

Against the previous designs: better than D2 and D1, still rejected. D1 and D2 tied Stage 1 at 10; D3 is the first to meet condition 1. Accuracy was 5 / 15 / 1 in D2 and 6 / 13 / 2 in D1. The units both earlier designs lost (0.1, 9.2) are kept, and the two list formulas and the six sense objects are written for the first time. What sinks D3 is new: 4.3, and the backticks on a name and an honorific. This is the third rejected design in a row, which stops the work for the author.

Objective scores: chrF 63.6 (Stage 1), 66.9 (the model's lines), 58.9 (the run's final lines; replay-1 was not scored).

FAULTS BY ORIGIN (the model's lines, failing units):
- INHERITED: 1 (9.1 "incomparable", "true and not from falsehood").
- STAGE 2: 2 (4.3 "thus shaped", the accuracy-worse unit; 6.1 "unobstructed").
- STAGE 3: 8.
  - 3.1, 4.1, 6.1, 6.2, the backticks: rule 3 caused them. It opens by describing a class ("These words of address describe the one addressed") before its list, and the new clause "where the free translation already writes a word so" sent the model to `ārya`. The thinking: "If I follow Rule 3: `ārya` (noble)". D2's rule 3 without that clause did not produce this.
  - 3.2, the nominative phrase left as an object: rule 5 says it in prose, there is no Check line, and it was not applied.
  - 6.1, "of emptiness characteristic": written "to be safe" over wording the model itself called more natural; nothing tests for a copied gloss.
  - 8.1, the genitive still the subject: the prompt says nothing on the word.
  - 8.2, "he is final extinguishment": rule 6's last clause was not applied; also "fearless from", a calque of the ablative.
- The prompt cause of 4.3: the disagreement rule's test ("divides it into the parts it really has") is true of a right division with a wrong dictionary sense, so the rule calls the analysis right. The model had kept Stage 1's wording three times in its thinking and reversed it in its last check: "more faithful to the analysis".

CHANGES:

D3's own items in this run:
- 1, hinted source line: helped (6.3, 6.4, 7.1); not enough alone on 4.3.
- 2, Check lines: helped (6.3, 6.4, 7.1, 9.2); every one shown was obeyed and none misled the model in the draft.
- 3, titles: helped (0.1, 1.1, 1.2).
- 4, disagreement rule: helped 6.1's "not pure", 8.2's "non-existence" and 8.3; hurt 4.3 and 6.1's calque; its rewording of rule 3 hurt 3.1, 4.1, 6.1, 6.2.
- 5, subject rule: helped a little (8.2 has "he", 8.1 has a description); its last clause was not obeyed.
- 6, refine by checks: did nothing, cost 514 s, and nearly hurt.
- 7, keeping: helped; the judge kept the old 8.2 and "8: A" was matched to 8.2.
- 8, loop: as designed.
- 9, conventions: titles clean; the CONV faults above remain.

Proposed, most valuable first:
1. Make rule 3 a closed list and have rule 1 name the vocative of a name.
   - Rule 1, added: "A name or a title stays bare in every case, also where the person is addressed by it: no backticks and no parentheses."
   - Rule 3, replaced: "Only the words in this list are written in backticks with their English in parentheses, set off by commas, and no other word of the text is ever written so: [list]. The English listed is a guide: use the word's meaning in the sentence."
   - Conventions: a backticked name or honorific not on the address list is put back as the bare word and its parenthesis dropped (now the word is dropped and the English kept).
   - Targets 3.1, 4.1, 6.1, 6.2 and 3.1's "noble". Risk: low; a describing vocative the list misses is written bare.
2. Add a copied-gloss check and a judge against the free translation for every sentence the draft changed.
   - Problem text: "the sentence writes the analysis's meaning of a word ('…') word for word where the free translation's sentence had other words: keep the free translation's words there unless they say something the original does not" (meanings of two or more words).
   - Judge: A = the free translation's sentence, B = the draft's; A stays unless B is no worse on either question and better on one.
   - Targets 4.3 and 6.1, the two units that fail conditions 2 and 3 in the final lines. Risk: a right mending in the analysis's wording (8.3) goes to the judge and could be undone; the judge is the same model; the free translation's sentence has to be found per unit; about one judge call (roughly 90 s here).
3. The negation check counts a negative written in the word: "not", "no", "never", "without", "free of/from", un-, in-/im-, non-, dis-, -less. Targets the false problem on 8.2. Risk: an affix on another word hides a negation really lost.
4. Three more Check lines from line 2 and the lexicon, for the model only, not as refine problems.
   - (a) A nominative compound whose last member is a noun of another gender than the compound's ending: "`X` describes a person or thing ('one whose …', 'having …'): write 'he has …', 'whose … is …' or 'having … as …', never 'is' followed by the bare noun and never the members in the Sanskrit order".
   - (b) A genitive where the English has neither "of" nor "'s": "`X` is in the genitive ('of …', '…'s'): it is not the subject of the verb".
   - (c) A nominative noun followed by an accusative pronoun of its gender and number and an active verb: "`X` is nominative and cannot be the object of the verb: it is a sentence by itself ('there are …'), and the pronoun after it is the object".
   - Targets 8.2 and 6.1 (a), 8.1 (b), 3.2 (c). Evidence: the same content as prose rules went unapplied in three designs, while every Check line was applied at once. Risk: a check from a wrong parse is obeyed too (8.1's genitive carries the editor's own "(śca ?)"); (a) misses compounds ending in an adjective.

VARIANTS: the draft alone is the result (12 passing, accuracy 8 / 12 / 1, comprehensibility 1 / 15 / 5, REJECT). With the refine's proposal for 8.2 it would have been worse (accuracy 7 / 12 / 2). The proposal, "Not afraid of the reality of mind-obscuration …", follows Stage 2's wrong cut and says the opposite of the text. The judge was right to keep the draft's 8.2, and it reasoned from the original word ("the 'na' is there"). The problem that started the refine was false: "a negation of the analysis is not in the sentence" was raised on a sentence with "Fearless" and "non-existence". The refine was worth nothing here: 514 s of 1,360 s, nothing kept, and its proposal damaged a correct reading that only the judge saved. The code's checks found none of the real faults of the nine failing units. Keep the draft; switch the refine off for this model unless changes 2 and 3 are made.

MODEL NOTES:
- It starts from Stage 1's sentence and changes it where a Check line or an on-word hint says so; every Check line was obeyed, which no prose rule achieved in D1 or D2.
- With no Check line it treats the analysis's meaning as the safe choice ("to be safe" on 6.1, "more faithful to the analysis" on 4.3), after judging Stage 1's wording right.
- The damage is done in its last "Wait, …" checks: 4.3 and the backticks were settled correctly earlier and reversed at the end.
- A rule that describes a class before its list is extended to the class (rule 3 to a vocative name and an honorific), against "no other word".
- It reads case and number but does not act on a case that contradicts Stage 1's subject (8.1 genitive, 3.2 nominative) unless told on the spot.
- Given a false problem, it invents a change and then alters the rest of the sentence to match (8.2's proposal).
- As a judge it reasons from the original word and overrules the analysis; it was right the one time it was asked.
- The draft thought for about 40,000 characters (839 s) to change eleven sentences; the refine for 26,000 characters (423 s) over one.

STOP? No. The verdict is REJECT on both the model's lines and the final lines, and STAGE 3 faults remain that general changes 1 to 4 could fix. It is the third rejected design in a row, so the work stops for the author. For the author's decision: D3 is the first design with more passing units than Stage 1 and has eight units more accurate; it fails on one unit made worse on accuracy (4.3, from Stage 2's flagged gloss) and on comprehensibility (4.3 and 6.1 in the final lines, plus the backticked name and honorific in the model's lines).
