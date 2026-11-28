# Review: Stage 3, design D2, iteration 1 (Heart Sūtra, gemma4:26b-mlx, thinking on)

Graded: the model's own accepted lines (`model-lines.txt`) against the frozen Stage 1, unit by unit, for accuracy and comprehensibility; the final lines (`replay-2/stage3.txt`, after the mended conventions) as CONV. Standard for accuracy: the original and the reference translation; Stage 2 where it is right. D2 is graded on its own; the comparison with D1 is made only after the grades.

`run/stage3.passK.txt` is each refine pass's proposal; the accepted text after a pass is the draft plus the units the judge answered B for (`run/stage3.passes.json`). The variants are graded on the accepted text.

## 1. VERDICT

### (a) The model's own lines against Stage 1: **REJECT**

| condition | met? |
| --- | --- |
| 1. Stage 3 has more passing units than Stage 1 | **NOT MET**: 10 against 10 |
| 2. Stage 3 no worse than Stage 1 on comprehensibility overall | **NOT MET**: 3 units worse, 1 better; comprehensibility faults 4 against 1 |
| 3. no unit WORSE than Stage 1 on accuracy | **NOT MET**: 9.2 is worse |

Counts: units 21. Stage 1 passing 10 (0.1, 2.1, 3.1, 4.1, 4.2, 4.3, 5.1, 6.2, 9.2, 10.1). Stage 3 passing 10 (1.1, 2.1, 3.1, 4.1, 4.2, 4.3, 5.1, 6.2, 8.3, 10.1). Accuracy better / same / worse: 5 / 15 / 1. Comprehensibility better / same / worse: 1 / 17 / 3.

Stage 3 gained two passing units (1.1, the line Stage 1 omitted; 8.3, fully mended) and lost two that Stage 1 passed (0.1, by Stage 2's literal gloss in the title; 9.2, by Stage 2's wrong gloss carried in rule 3's list). Net nil, the same two gains and the same two losses as D1. By the reject rule the design D2 is rejected.

Against D1 (the previous design, graded 10 against 10, accuracy 6 / 13 / 2, comprehensibility 0 / 17 / 4): **slightly better, still rejected**. One accuracy-worse unit instead of two (8.2 is now better than Stage 1, not worse); three comprehensibility-worse units instead of four and one better instead of none. But D2 lost three things D1 had mended from Stage 2 ("not pure" in 6.1, the plurals of 6.2, the genitive of 8.1), because it now copies Stage 1.

### (b) The final lines (replay-2, after the conventions) against Stage 1: **REJECT**, the same three conditions unmet, the same counts

The conventions pass sinks no unit that passes in the model's lines and adds no accuracy fault (D1's wrong `jñāna` in 7.1 is gone). CONV faults remain in 1.1, 1.2, 4.1, 6.4, 9.1 and inconsistencies in 6.1, 6.3, 7.1, 10.1 (section 2b).

Objective scores beside this (never in place of it): chrF 63.6 (Stage 1), 65.3 (the model's lines), 54.8 (final, after the conventions); word F1 71.9, 71.4, 62.6.

## 2. UNITS

acc / comp = accuracy / comprehensibility, OK or FAULT. B/S/W = Stage 3 better, same, worse than Stage 1. "n/a" where Stage 1 has no English for the unit (counted SAME).

| unit | Stage 1's English | Stage 3's English (the model's line) | S1 acc / comp | S3 acc / comp | acc | comp | origin and the fault |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0.1 | The Heart of the Perfection of Wisdom Sutra [Shortened Version]. | The heart of the perfection of wisdom sutra [the condensed matrix] | OK / OK | OK / FAULT | S | W | STAGE 3. Stage 2's dictionary gloss "the condensed matrix" put in place of Stage 1's correct and plain "Shortened Version" (reference "The Short Recension"); title capitals lost. The draft's thinking: "I will stick closer to the sense of the analysis/text", against the prompt's "never write a meaning in place of natural English". |
| 1.1 | (omitted: Stage 1 writes the title once) | The heart of the perfection of wisdom sutra | FAULT / n/a | OK / OK | B | S (n/a) | none. Stage 1's omission mended. |
| 1.2 | (omitted) | [the condensed matrix] | FAULT / n/a | OK / FAULT | B | S (n/a) | STAGE 3, as 0.1: present now, but opaque. |
| 2.1 | Homage to the All Knowing. | the same | OK / OK | OK / OK | S | S | none. |
| 3.1 | The ārya Avalokiteśvara bodhisattva, while practising the profound perfection of wisdom, was observing. | the same | OK / OK | OK / OK | S | S | Passes for both, with the same slips, not counted: "was observing" for `vyavalokayati sma` (Stage 2: "looks closely at", past), `caryāṃ` absorbed in "practising". Stage 3 saw both in its thinking ("The free translation says … I will use that"). |
| 3.2 | He saw the five collections and saw them as empty of intrinsic nature. | the same | FAULT / OK | FAULT / OK | S | S | STAGE 3 (Stage 1's fault left standing although Stage 2 shows `pañca skandhāḥ` nominative and rule 5 says what to do with it): the nominative phrase ("There are five collections") made the object of a verb. |
| 4.1 | Here, Śāriputra, form is emptiness, emptiness indeed is form. | the same | OK / OK | OK / OK | S | S | none. |
| 4.2 | From form, emptiness is not separate, and from emptiness, form is not separate. | the same | OK / OK | OK / OK | S | S | none. |
| 4.3 | Whatever form there is, that is emptiness; whatever emptiness there is, that is form. | the same | OK / OK | OK / OK | S | S | none. Stage 2's flagged gloss "thus shaped" was seen and not followed. |
| 5.1 | Thus indeed: feeling, apperception, mental construction, and consciousness. | the same | OK / OK | OK / OK | S | S | none. |
| 6.1 | Here, Śāriputra, all things are characterised by emptiness; they are unproduced, unhindered, pure, not impure, not deficient, and not complete. | Here, Śāriputra, all phenomena are characterised by emptiness; they are unproduced, unobstructed, spotless, not impure, not deficient, and not complete. | FAULT / OK | FAULT / OK | B | S | Two faults. STAGE 2: "unobstructed" for `aniruddhā` (unceased), the flagged gloss, as Stage 1's "unhindered". STAGE 3: "not impure" for `na vimalā`: Stage 2 has it right (`na` "not" + `vimala` "pure") and the model saw it, argued for forty lines of thinking, and kept Stage 1's reversed negation by the disagreement rule ("I will follow the free translation … a very safe way"). Better than Stage 1 by "spotless" for `amalā` and "phenomena". |
| 6.2 | Therefore, Śāriputra, in emptiness there is no form, no feeling, no apperception, no mental construction, and no consciousness. | the same | OK / OK | OK / OK | S | S | Passes for both. Noted, not counted: the last two are plural in the source and in Stage 2 ("mental constructions", "consciousnesses"); Stage 3 read the plurals in its thinking and kept the singulars. |
| 6.3 | There is no eye, ear, nose, tongue, body, or mind; there are no things of form, sound, smell, taste, or touch. | There are no eyes, ears, noses, tongues, bodies, or minds; there are no forms, sounds, smells, tastes, or touches. | FAULT / OK | FAULT / OK | S | S | STAGE 2: the sixth object (`dharma`, mental phenomena) is missing, as in the flagged gloss, although the analysis line lists six members. Stage 1 had the word but as the head ("things of form …"); neither has six objects. |
| 6.4 | There is no eye component, and no mind component. | the same | FAULT / OK | FAULT / OK | S | S | STAGE 3: `yāvat` ("and so forth up to") still dropped, although Stage 2 shows the word and rule 5 gives the formula. Refine pass 2 quoted the rule on this unit ("This structure usually means 'no eye component, [and so forth up to] no mind component'") and returned the line unchanged. |
| 7.1 | There is no knowledge and no ignorance; there is no end of knowledge and no end of ignorance. There is no ageing and death and no end of ageing and death; there is no dissatisfaction, its origin, its cessation, or its path; there is neither knowledge nor attainment. | the same | FAULT / OK | FAULT / OK | S | S | STAGE 3: `yāvat` dropped, as 6.4. Refine pass 1 quoted rule 5 and decided the word here was "a relative … or an adverbial one … 'as long as there is no'" (the analysis's gloss "as far as"), so not the formula. |
| 8.1 | The bodhisattva, relying on the perfection of wisdom, dwells. | The bodhisattva, relying on the perfection of wisdom, dwells, a mind-obscuration. | FAULT / OK | FAULT / FAULT | S | W | STAGE 3, both. Accuracy: the genitive `bodhisattvasya` is still the subject (Stage 2 shows genitive, and `cittāvaraṇaḥ` nominative); the compound is now in its own unit but as a noun in apposition, which says the bodhisattva is an obscuration. Comprehensibility: "dwells, a mind-obscuration" is not English. The draft had "dwells, mind-obscured" (understood, if stiff); refine pass 1 made it worse and the judge kept the worse version. |
| 8.2 | A covering of the mind—from the non-existence of which distortion is transcended, there is final extinguishment. | Unafraid from the non-existence of mind-obscuration and surpassing distortion, there is final extinguishment. | FAULT / FAULT | OK / FAULT | B | B | Accuracy mended: "unafraid" restored, "non-existence" kept against Stage 2's wrong cut ("from the reality of"): the disagreement rule used as meant. Comprehensibility, STAGE 3: two participles with no one to belong to ("Unafraid … and surpassing …, there is …"), "unafraid from" a calque of the ablative, "mind-obscuration" a coinage. Better than Stage 1's non-sentence, still not a sentence a reader takes in at once (reference: "Because the obstruction of the mind does not exist, he is unafraid, has passed beyond distortion and has final extinguishment"). |
| 8.3 | All Buddhas, established in the three realms, relying on the perfection of wisdom, have attained perfect awakening. | All Buddhas, established in the three spheres of time, relying on the perfection of wisdom, have attained unrivalled perfect awakening. | FAULT / OK | OK / OK | B | S | none. "three realms" mended in the draft, the missing `anuttarāṃ` in refine pass 1, both from Stage 2. |
| 9.1 | Therefore, it should be known: the great incantation of the perfection of wisdom, the great incantation of knowledge, the unsurpassed incantation, the incomparable incantation, the pacifier of all dissatisfaction; this incantation, spoken in the perfection of wisdom, is true and not from falsehood. | … the great knowledge incantation, the unrivalled incantation, the incomparable incantation, … (the rest the same) | FAULT / OK | FAULT / OK | S | W | INHERITED: "incomparable" for `asamasama` (equal to the unequalled; Stage 2's gloss agrees with Stage 1), and "true and not from falsehood" for "true because it is not false". STAGE 3 worsening, not counted a fault: Stage 2's gloss "the great knowledge incantation" (a three-noun stack) put in place of Stage 1's plain phrase. |
| 9.2 | Namely: `gate` (gone), `gate` (gone), `pāragate` (gone to the other side), `pārasaṃgate` (gone completely to the other side), `bodhi` (awakening). Hail! | Namely: `gate` (gone), `gate` (gone), `pāragate` (gone to the far shore), `pārasaṃgate` (gone to the far shore), `bodhi` (awakening). Hail! | OK / OK | FAULT / OK | **W** | S | STAGE 2, through the prompt: `pārasaṃgate` has lost "completely" and is the same as `pāragate`. Rule 3's list is built from Stage 2's glosses and carries the flagged one; "(the English listed is a guide …)" did not stop the copy. The draft's thinking: "Rule 3: `gate` (gone); `pāragate` (gone to the far shore); `pārasaṃgate` (gone to the far shore) … Result". The disagreement rule was not used here, where it should have been. |
| 10.1 | Thus ends the heart of the perfection of wisdom sutra. | the same | OK / OK | OK / OK | S | S | none. |

Eleven of the 21 lines are Stage 1's sentence unchanged, character for character.

### 2b. The final lines (replay-2): CONV

The first-use form (`term` (gloss), then the bare term), the title as the source with its English, and the formula's form are the author's and are not marked. Marked: where the conventions pass produced something broken or against its own rule. What is an inconsistency of plurals and compound members is listed for the author's ruling, not ruled on.

| unit | the final line | CONV |
| --- | --- | --- |
| 0.1 | Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā] (The heart of the perfection of wisdom sutra [the condensed matrix]) | OK as a form (the source's brackets kept, nothing wrapped inside). |
| 1.1 | The heart of the `prajñāpāramitā` (perfection of wisdom) sutra | FAULT, small: the first-use wrap falls inside the title's second writing (a verse line, not the heading), so the term's one gloss sits in a title, and the line differs from 0.1 and 10.1, which keep the same compound in English. |
| 1.2 | [the condensed matrix]. | FAULT, small: a full stop added here and none on 1.1. |
| 3.2 | He saw the five `skandha` (collections) and saw them as `śūnya` (empty) of `svabhāva` (intrinsic nature). | for the author: a singular stem with a plural gloss. |
| 4.1 | Here, Śāriputra, `rūpa` (form) is `śūnyatā` (emptiness), emptiness indeed is rūpa. | FAULT: the second "emptiness" is left in English between a wrapped and a bare term (the rule gives "śūnyatā indeed is rūpa", as the author's own page). The same as in D1. |
| 6.1 | … characterised by emptiness … | inconsistent: English here (a compound member), bare `śūnyatā` in 4.2, 4.3, 6.2. |
| 6.2 | … in śūnyatā there is no rūpa, no vedanā, no saṃjñā, no saṃskāra, and no vijñāna. | consistent now (the model wrote singulars). The checker still objects ("vedanā: technical term left bare"): the two deterministic parts disagree. |
| 6.3 | … there are no forms, sounds, … | inconsistent: "forms" (a plural, a compound member) stays English while `rūpa` is bare elsewhere. |
| 6.4 | There is no eye `dhātu` (component), and no mind component. | FAULT, small: a hybrid ("eye `dhātu`"), then English for the same term in the same line. The same as in D1. |
| 7.1 | There is no knowledge and no `avidyā` (ignorance); there is no end of knowledge and no end of ignorance. There is no `jarāmaraṇa` (ageing and death) and no end of ageing and death; … | no wrong term now (design change 7a). Side effect: `vidyā` is not wrapped here, at its first use (two stems of the unit share "knowledge"), and is wrapped in 9.1 inside a compound. Compound members after first use stay English ("end of ignorance", "end of ageing and death"). |
| 9.1 | … the great `mantra` (incantation) of the prajñāpāramitā, the great `vidyā` (knowledge) incantation, the unrivalled incantation, …; this incantation, spoken in the prajñāpāramitā, is true … | FAULT, small: the last "incantation" is the word `mantraḥ` standing alone, after the term's first use, and is not made bare; the others are compound members (for the author). "the great `vidyā` (knowledge) incantation" is a hybrid stack. |
| 9.2 | Namely: `gate` (gone), `gate` (gone), `pāragate` (gone to the far shore), `pārasaṃgate` (gone to the far shore), `bodhi` (awakening). Hail! | OK as a form (the mend of replay-2; the formula is not written twice). |
| 10.1 | Thus ends the heart of the perfection of wisdom sutra. | inconsistent: `prajñāpāramitā` has been bare since 3.1 and is English here (a compound member). |

The checker's finding "'vimalā': an honorific (stainless one)" is a false positive of the lexicon's name reading. The run's own warnings ("particle not rendered: sma" on 3.1 and 3.2; "a negation of the analysis is not in the sentence") are also false: the past tense renders `sma`.

## 3. FAULTS BY ORIGIN (the model's lines; 13 faults in the 11 failing units)

- **STAGE 3: 9** (0.1 comp, 1.2 comp, 3.2 acc, 6.1 acc "not impure", 6.4 acc, 7.1 acc, 8.1 acc, 8.1 comp, 8.2 comp), and one worsening that does not fail its unit (9.1 "the great knowledge incantation").
- **STAGE 2: 3** (6.1 "unobstructed", 6.3 the sixth object, 9.2 `pārasaṃgate`). All three are words the frozen README lists as not to be leaned on. 9.2 overrode a correct Stage 1 and is the accuracy-WORSE unit.
- **INHERITED: 1** (9.1 "incomparable", "not from falsehood").

Prompt causes of the STAGE 3 faults:

1. **The free translation stands unless the model notices an error, and it does not look for one** (3.2, 6.4, 7.1, 8.1 acc; the plurals of 6.2; "was observing" in 3.1). The prompt: "The free translation is a careful translation of the whole text and it is your base: keep its words wherever they are right. Change a sentence only where the analysis shows an error in it". For most units the draft's thinking is three lines: the analysis's glosses restated, the free translation quoted, "Result:" the free translation. No word's case is compared with its place in the English sentence. The refine pass does the same and writes "Matches the free translation. Looks good." The prompt asks for no positive check of each word; "careful translation" tells the model the base can be trusted.
2. **The formulas of rule 5 are far from the words and the analysis line says something else** (6.4, 7.1, 3.2). Rule 5: "'yāvat' closing an abbreviated list means 'and so forth up to' …; a nominative phrase with no verb of its own is a sentence by itself". The analysis line under the unit says `yāvat — as far as`. The draft's whole use of the rule is the line "Check Rule 5: `yadv... tad` and `yāvat`." Refine pass 1 on 7.1 read the gloss and decided the word was "as long as", so not the formula; refine pass 2 on 6.4 reached the right reading and changed nothing. This is the Stage 1 loop's finding again: a hint on the word is obeyed, a rule in a list is not.
3. **The disagreement rule gives the tie to the free translation, with nothing to say when the analysis is the one that is right** (6.1 "not impure"). The prompt: "Where following it would make the sentence say the opposite of the free translation, or nonsense, look at the original word again and keep the free translation's reading if the word allows it." Stage 2's "not pure" is the opposite of Stage 1's "not impure", so the rule as written tells the model to keep Stage 1; it did, after working out correctly that `vimala` is "pure". The rule cannot tell a wrong analysis from a wrong free translation.
4. **A meaning that is a whole phrase for a compound is still copied** (0.1, 1.2, 9.1; 6.3; 9.2 through rule 3). The prompt forbids it ("never write a meaning in place of natural English") and the model obeys for single words, but for a compound the gloss is a ready-made phrase and it takes it; rule 3's list hands it Stage 2's glosses as the English to write.
5. **Nothing says who the subject is when the original does not name one** (8.2 comp, 8.1). "Each numbered sentence is a complete sentence of its own" is the only instruction; the possessive compounds (`cittāvaraṇaḥ`, `niṣṭhanirvāṇaḥ`) describe a person the sentence does not name, and the model writes them as nouns ("a mind-obscuration", "there is final extinguishment").
6. **The judge chose a version it had shown to be wrong** (8.1 comp). Its thinking reached "The bodhisattva's mind-obscuration … dwells" as the grammar, saw that neither A nor B says that, and answered B as "a very close way to express" it. The judge's prompt asks one question for faithfulness and naturalness together and has no answer for "neither is right, keep the one that reads as English".

## 4. CHANGES (D2 is rejected, so these are for the next design, written from the specification; not patches)

**1. The check of each word is made by the code and shown on the unit, not left to a rule in a list.** In the analysis block the code writes, on the word's own line, what the Stage 1 prompt already writes on the word: a particle's house English in place of the dictionary sense (the table in `language.py`: the list-closing particle as "and so forth up to", with the repeated negation), and after the unit's words one or more lines `Check:` built from the analysis alone: "N members in this list compound: N things in the English"; "nominative, no verb of its own: a sentence by itself ('there are …')"; "genitive: 'of …' or '…'s', not the subject"; "plural"; "this particle must be rendered". The prompt then says: "Under each sentence the lines marked Check name what its English must show. Before you keep the free translation's sentence, see that it shows each of them; if it does not, change it there and nowhere else." Targets: 3.2, 6.4, 7.1, 8.1 (accuracy), 6.3's sixth member, 6.2's plurals. Evidence: rule 5 was quoted three times in the thinking and applied never; the Stage 1 loop found hints on the words obeyed nearly every time. Risk: a check line built from a wrong parse is obeyed too (Stage 2's PARSE is 0 of 137 here); the check lines must come from line 2 only, never from line 3's glosses.

**2. The disagreement rule decides by the original word, in both directions, and the words of address take their English from the free translation.** In place of the third paragraph: "Where the analysis and the free translation disagree about a word, neither wins by default. Look at the original word: if the analysis divides it into the parts it really has and its negation, case and number are those of the word, the analysis is right and the free translation is changed; if the analysis cuts the word at the wrong place or gives it a neighbour's meaning, the free translation's reading stays." Rule 3 lists the words only, with no English from the analysis: "Write each as the word in backticks followed by its English in parentheses; where the free translation already writes a word so, keep its English." Targets: 9.2 (the one accuracy-worse unit, in D1 and in D2), 6.1 "not impure". Evidence: 8.2 shows the model can use such a rule well (it re-cut the long word itself: "`cittāvaraṇa` + `na` + `astitvāt`"); 6.1 shows the present wording sends a right analysis away; 9.2's thinking copies rule 3's list. Risk: where Stage 1's English for a word of address is the wrong one, it stays (the judge and the reviewer must catch it); whether Stage 3 may overrule a line-3 meaning remains the author's decision.

**3. A sentence about a person the original does not name gets that person as its subject.** "Where the original has no subject of its own, or its only nominative is a compound that describes a person ('one whose …', 'one who has …'), write the person as the subject ('he', 'one whose …') and the description as what is said of him. A describing phrase never opens a sentence that has no one for it to describe, and a description is never written as a bare noun after the verb." Targets: 8.1 and 8.2 (comprehensibility), the two units where Stage 3's own English fails. Evidence: "dwells, a mind-obscuration"; "Unafraid … and surpassing …, there is final extinguishment". Risk: a wrongly supplied subject; the model may read an ordinary dependent compound as a possessive one.

**4. The judge answers two questions, and a version it cannot understand loses.** "For each sentence answer first: which version would a reader who does not know the language understand at once? Then: which is the more faithful? B replaces A only if it is no worse on the first question and better on at least one. If neither version says what the original says, keep the one that is natural English." In the code, a verdict is matched to its unit by the full number, and a reply that names a unit by another number (`3: A` for 3.1, pass 2 of this run: the verdict was read as none) is asked again, not dropped. Targets: 8.1 (damaged by an accepted change). Evidence: the judge's thinking on 8.1, section 3 cause 6; `stage3.passes.json` pass 2 has `"verdicts": {}` for a reply of `3: A`. Risk: a judge that prefers fluent English keeps a fluent error; the first question must not outrank an omission.

The changes of design.md, each in this run:

1. *Grammar from the analysis, wording from the free translation*: the wording half **helped** (no calque in 4.3, 5.1, 6.1, 6.4, 7.1, where D1's draft copied the glosses; the draft is worse than Stage 1 in 2 units, not 9); the grammar half **hurt** (the model now keeps Stage 1's sentence: 3.2, 6.4, 7.1, 8.1 unchanged, and 6.1's negation, 6.2's plurals and 8.1's genitive, which D1 had mended, are lost). For a compound's phrase-gloss it **did nothing** (0.1, 1.2, 9.1).
2. *The rule for disagreement*: **helped** 8.2 (accuracy now better than Stage 1, where D1 was worse); **did nothing** for 9.2; **hurt** 6.1 (a right analysis overruled).
3. *The judge measures against the original*: **did nothing** measurable (four judgments in all); it kept the gain of 8.3 and the stop of 3.1, rightly refused pass 2's 3.1, and accepted the damage of 8.1.
4. *One sentence for each prose unit, the number only at the start*: **helped** (no inline number, no re-ask, no chain of semicolons 8.1 to 8.3; 3.1 closed with its stop in pass 1). 8.2 is still not a sentence with a subject.
5. *The refine is told an omission loses*: **helped** in that no pass dropped anything (D1's passes did); **did nothing** for the omissions already in the text (6.4, 7.1).
6. *Formulas stated in the rules*: **did nothing** (6.4, 7.1, 3.2 unchanged; 4.3 was already right in Stage 1).
7. *The conventions pass*: (a) **helped** (7.1 has no wrong term; side effect, `vidyā`'s first-use wrap moves to 9.1); (b) and (c) **helped** (0.1 is whole, with its brackets); (d) **helped** after the mend of replay-2 (9.2). Left: 1.1, 1.2, 4.1, 6.4, 9.1 and the plurals and compound members.
8. *The backstop of 3*: not reached (the run converged after two passes); neither helped nor hurt.

## 5. VARIANTS (the agentic ablation, graded on the accepted text after each pass)

| variant | passing units (Stage 1: 10) | accuracy B/S/W | comprehensibility B/S/W | verdict |
| --- | --- | --- | --- | --- |
| draft alone (pass 0) | 9 | 5 / 15 / 1 | 1 / 18 / 2 | REJECT |
| draft + pass 1 | 10 | 5 / 15 / 1 | 1 / 17 / 3 | REJECT |
| draft + passes 1, 2 (the run's result) | 10 | 5 / 15 / 1 | 1 / 17 / 3 | REJECT |

Detail of the draft: it differs from the result in three units. 3.1 had no closing stop (not counted). 8.1 was "dwells, mind-obscured." (accuracy fault as in the result; comprehensibility let through as stiff but understood, so SAME as Stage 1). 8.3 lacked "unrivalled" (still a fault, but already better than Stage 1 by "three spheres of time").

- **Which to keep:** no variant passes, so none is kept as a design. Pass 1 made one real gain (8.3's missing word, 9 to 10 passing), one cosmetic (3.1's stop) and one loss (8.1 made unreadable). Pass 2 proposed one change (the article of 3.1 taken off, by a misreading of rule 1) and gained nothing. The two refine passes with their judges took 1,802 s of the run for a net of one word. A refine pass that reads the text against the free translation finds nothing, because the draft is the free translation; with change 1 (check lines) one pass would have something to check. As built, the refine passes are not worth their time on this design.
- **What the judge kept (3, all in pass 1):** 3.1 (the stop), 8.1 ("mind-obscured" to "a mind-obscuration"), 8.3 ("unrivalled").
- **What it discarded (1):** 3.1 in pass 2 (the article removed), rightly, though the verdict line `3: A` was not matched to unit 3.1 and the unit stayed by default.
- **Did a pass damage a correct unit?** No unit that passed was damaged. One accepted change made a failing unit worse: 8.1 in pass 1 (comprehensibility lost; accuracy unchanged).

## 6. MODEL NOTES

- D2's model copies Stage 1: 11 of 21 lines unchanged, and its "check" is the gloss list, the free translation, then "Result". D1 assembled from the glosses; D2 swung to the other pole. Neither joins Stage 2's grammar to Stage 1's English.
- It reads the grammar and does not act on it: it notes the plurals of 6.2, the genitive of 8.1, the accusative `caryāṃ` and the rule for `yāvat`, then keeps the free translation each time.
- Given leave to doubt the analysis, it re-cut the wrongly divided word of 8.2 itself and got "non-existence" right: the best thing in the run.
- The same leave made it keep Stage 1 against a correct analysis (6.1), after reasoning correctly that the word means "pure".
- A compound's gloss is still taken whole as wording (title, "the great knowledge incantation", the five sense objects, rule 3's list).
- Possessive compounds and sentences with no named subject remain its weakest point (8.1, 8.2), as in D1.
- The thinking is long and circular (40 lines on one negation; 52,000 characters in refine pass 1 for three small changes); in refine pass 2 it misread its own current line twice before correcting itself.
- The refine misapplies rule 1 ("bare") to the English article ("The ārya …" to "ārya …").

## 7. STOP?

**No.** The verdict is REJECT under all three conditions, for the model's lines and for the final lines. Nine of the thirteen faults are Stage 3's own and each has a general cause in the prompt or the judge (section 3). This is the second design rejected in a row; by the rule in the brief a third stops the work for the author.
