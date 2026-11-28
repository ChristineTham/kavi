# Stage 3, design D4 (2026-11-15): D3 plus the reviewer's four changes, authorised by the author

The author's word, verbatim, to the stop report's question (whether to authorise a fourth design, D3 plus the reviewer's four changes): **"Yes, build D4"**. The reject rule applies afresh to D4: if it is rejected the work stops again and the decision is theirs.
D3 (`../D3/design.md`, `../D3/i1/review.md`) was rejected as the third design in a row, but was the first with more passing sentences than Stage 1 (12 against 10; final lines 15 against 10) and eight sentences more accurate. It fails the two other
conditions on 4.3 (Stage 2's flagged gloss "thus shaped" written into Stage 1's correct sentence), on the model's backticks around `ārya` and `Śāriputra` (caused by D3's own wording of rule 3), and on 6.1 (a compound's gloss copied as wording).
D4 keeps everything D3 does (the hinted source lines, the Check lines, titles not analysed, the check-driven refine) and applies the reviewer's four changes:

1. **Names are bare; rule 3 is a closed list.** Rule 1 adds "A name or a title stays bare in every case, also where the person is addressed by it: no backticks and no parentheses." Rule 3 now reads "Only the words in this list are written in backticks with their English
   in parentheses, set off by commas, and no other word of the text is ever written so: [list]. The English listed is a guide: use the word's meaning in the sentence." (D3's opening, "These words of address describe the one addressed", and its clause
   "where the free translation already writes a word so" sent the model to `ārya` (noble).) In the conventions, a backticked name or honorific that is not a describing word of address is put back as the bare word and its parenthesis dropped
   (`fold_source_words`; before, the word was dropped and the English kept: `ārya` became "noble").
2. **The free translation's own sentence is the baseline the draft must beat, and a copied gloss is a problem.** After the draft one short call without thinking copies, for each numbered sentence, the sentence of the free translation that renders it; the code keeps only
   copies that stand word for word in Stage 1's text (`verified_baselines`). For every sentence where the draft differs from its baseline the judge is asked (A the free translation's sentence, B the draft's, the problems the code found in each shown): A stays unless B is
   no worse than A on either question and better on one (B is kept if the judge says B and it has no more problems, or the judge says SAME and it has fewer problems). So Stage 3 cannot be worse than Stage 1 on a sentence unless the judge errs. `copied_glosses`
   is a new problem: a meaning of two words or more that the analysis gives a word (not a glossary rendering) written word for word in the sentence where the baseline has other words ("keep the free translation's words there unless they say something the
   original does not"); it counts as a problem for the refine and is shown to the judge. Evidence: D3's 4.3 and 6.1.
3. **The negation check counts a negative written in the word** (`NEGATIVE_WORD_RE`: non-existence, fearless, unafraid, without, free from, absence, lack, devoid) and no longer raises a false problem on 8.2.
4. **Three more Check lines from line 2 and the lexicon, for the model** (not problems for the refine): a nominative compound whose last member is a noun of another gender than the compound's ending describes a person or a thing (a bahuvrīhi: `cittāvaraṇaḥ`,
   `śūnyatālakṣaṇā`; the gender of the member comes from the lexicon's dictionaries, `member_genders`; a participle or an adjective alone does not count); a genitive beside a nominative is not the subject of the verb (`bodhisattvasya`); a nominative noun before an accusative
   pronoun, when no finite verb has its number, is no subject and no object: a sentence by itself, the pronoun after it the object (`skandhāḥ`, `tān`: 3.2). Evidence: the same content as prose rules went unapplied in three designs, and every Check line D3 showed was obeyed.

## What is the same, and what is not changed
The draft, the refine driven by the checks (only sentences with a problem, told what it is), the two-question judge, the verdicts matched by the full number, the titles, the conventions of D3 with the title and doubled-backtick mends. The refine stays: D3's review said it
was worth nothing because its only problem was false; with change 3 and the copied-gloss check it has real problems to work on, and a pass that finds none is skipped. `Settings.stage3_passes` stays 3; 0 runs the draft alone (no baseline either).
Not done: the disagreement rule's wording (D3's reviewer found that its test "divides it into the parts it really has" calls a right division with a wrong sense right) is left as it is: the judge against the free translation's sentence is the guard for 4.3, and the reviewer proposed no new wording.

## Risks
The baseline call is the model's copying (verified verbatim by the code, so a failure only means no baseline for that sentence); the judge is the same model (D3's reviewer: it reasons from the original word and overrules the analysis, and was right the one time it was asked);
a right mending in the analysis's wording (D3's 8.3) goes to the judge and could be undone; a Check line built from a wrong parse is obeyed too (the lexicon's slot token `cittāvaraṇana` in 8.2 gets a "describes" line it should not).
