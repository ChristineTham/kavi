# Stage 2 review: Prajñāpāramitāhṛdayasūtra, gemma4:26b-mlx, iteration 10 (thinking off, strict `lexicon` policy; S8: lexicon change 19, a numeral's English number, a second example in rule 2). The candidate for the frozen Stage 2 file

Reviewed: `i10/run/report.md`, `i10/run/stage2.json`, `i10/run/calls.jsonl` (the one reply as written), `i10/prompt.txt`, `i10/disagreements.md`, `i8/changes.md`, against the reference, the author's interlinear and the eight earlier reviews (iteration 9 was not reviewed; I did not need its files). Counting as in iteration 8: 137 words graded, 3 slot tokens set aside (`tadrūpam`; `cittāvaraṇana` + `astitvāt`). Nothing was changed but this file; no model was run.

## 1. VERDICT

`VERDICT:` 140 model words (reference 140); 137 graded, 3 lexicon slot tokens set aside. Errors: **PARSE 0** (i8: 1, i7: 0, i4: 17), **GLOSS 9** (i8: 6, i7: 8, i4: 8), **CONV 0** (i8: 0, i7: 1, i4: 0); 9 distinct words (i8: 7, i7: 9, i4: 22). **LEXICON 11** (3 slots + 8 words, as in iteration 8). **Reference errors found: 0.** Agreement with the reference on the graded words: **symbols 129/137 = 94.2%** (i8: 94.2%, i7: 94.8%, i4: 83.2%); **meaning 128/137 = 93.4%** (i8: 95.6%, i7: 93.3%, i4: 93.9%); both right 121/137 = 88.3% (i8: 91.2%, i7: 89.6%, i4: 80.2%).

| | i4 | i7 | i8 | i10 |
| --- | --- | --- | --- | --- |
| graded words | 131 | 135 | 137 | 137 |
| PARSE | 17 | 0 | 1 | 0 |
| GLOSS | 8 | 8 | 6 | 9 |
| CONV | 0 | 1 | 0 | 0 |
| LEXICON (slots + words) | 7 + 6 | 4 + 7 | 3 + 8 | 3 + 8 |
| symbols right | 83.2% | 94.8% | 94.2% | 94.2% |
| symbols right, of the words with a right candidate | 109/125 | 128/128 | 129/130 | 129/129 |
| meaning right | 93.9% | 93.3% | 95.6% | 93.4% |
| both lines right | 80.2% | 89.6% | 91.2% | 88.3% |

Line 2 is as good as the lexicon can make it today: every symbol that differs is a gap in its analysis. Line 3 is three words worse than iteration 8: five compounds are back in the Sanskrit order and two errors of long standing are gone.

## 2. DISAGREEMENTS

### 2a. Line 2

**PARSE 0.** `amithyatvāt` is 🚻⨀⑤🆎(na+mithyatva): change 19 mended its gender (BETTER than iteration 8; a slot in iteration 7). Every other graded word is the SAME as in iterations 7 and 8 (right).

**LEXICON, the 8 words whose symbols no candidate has** (all SAME as iteration 8):

| unit.word | surface | i10 | reference | what is missing |
| --- | --- | --- | --- | --- |
| 6.1.13 | paripūrṇāḥ | 🚹⨂①(paripūrṇa) | 🚹⨂①🔽(ta)(paripūrṇa) | the participle mark |
| 7.1.19 | prāptitvam | 🚻⨀①🔽(tva)(prāptitva) | 🚻⨀①🔽(tva)(prāpti) | the base as the stem |
| 8.2.4 | viparyāsātikrānto | 🔽(ta)🆎(viparyāsa+atikrānta) | 🆎(viparyāsa+atikrānta) | 🔽(ta) on a compound (the author's ruling) |
| 8.2.5 | niṣṭhanirvāṇaḥ | 🆎(niṣṭha+nirvāṇa) | 🆎(niṣṭhā+nirvāṇa) | the first member's stem (the author's ruling) |
| 8.3.1 | tryadhvavyavasthitāḥ | 🔽(ta)🆎(tri+adhvan+vyavasthita) | 🆎(tri+adhvan+vyavasthita) | 🔽(ta) on a compound |
| 8.3.7 | abhisaṃbuddhāḥ | 🚹⨂①(abhisambuddha) | 🚹⨂①🔽(ta)(abhisaṃbuddha) | the participle mark; the text's spelling |
| 9.1.9 | amithyatvāt | 🚻⨀⑤🆎(na+mithyatva) | 🚻⨀⑤🔽(tva)🆎(na+mithyā) | -tva as the affix (the author's own token writes 🔽(tva)🆎(na+mithyātva): a ruling on how it is written) |
| 9.2.5 | pārasaṃgate | 🚺⨀⓪🔽(ta)🆎(pāra+saṃgata) | 🚺⨀⓪🆎(pāra+saṃgata) | 🔽(ta) on a compound |

**The model's number named another candidate for 14 words; all 14 were kept at candidate 1, and the model was wrong against candidate 1 in all 14:**

- `ārya` (vocative, #2), `pañca` (accusative, #4), `…sūtraṃ` in 10.1 (accusative, #2): the standing guesses;
- `yat` (#4), `sā` (#7), `yā` (#7): the rare homonyms whose description matches the form it wrote, as in iterations 6 and 8;
- the six predicates of 6.1 and `paripūrṇāḥ` (feminine nominative plural, #3, #3, #3, #8, #3, #3, #2), as in iterations 3 to 5; for `amalā` its number 8 is another word altogether (`amalā`, "the umbilical cord");
- `satyam` (#4, the adverb, with the gloss “thus”; the record has “truth”).

### 2b. Line 3: every word with a GLOSS or CONV error in iterations 4, 7, 8 or 10

| unit.word | surface | i4 | i7 | i8 | i10 | reference | verdict (i10) | kind | vs i7 / i8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4.1.7, 5.1.2 | eva | “is”, “are” | “is”, “are” | “indeed” ×2 | “indeed” ×2 | “itself”, “just” | BOTH ACCEPTABLE | - | BETTER / SAME |
| 5.1.3 | vedanāsaṃjñāsaṃskāravijñānāni | right | “appreceptions” | right | “feelings, apperceptions, mental constructions and consciousnesses” | | BOTH ACCEPTABLE | - | BETTER / SAME |
| 6.1.4 | śūnyatālakṣaṇā | “characterized by emptiness” | the same | the same | “of emptiness characteristic” | “having emptiness as characteristic” | MODEL WRONG (new) | GLOSS (f) | WORSE / WORSE (right in every earlier run I reviewed) |
| 6.1.6 | aniruddhā | “unobstructed” | the same | the same | the same | “unceased” | MODEL WRONG | GLOSS (b) | SAME / SAME (every run) |
| 6.3.5 | rūpaśabdagandharasaspraṣṭavyadharmāḥ | five of six | five of six | five of six | “forms, sounds, smells, tastes and touches” | six | MODEL WRONG | GLOSS (d) | SAME / SAME |
| 6.4.3, 7.1.9 | yāvat | “until” | “as far as” | “as far as” | “as far as” ×2 | “up to” | BOTH ACCEPTABLE | - | SAME / SAME |
| 7.1.6 | vidyākṣayo | “exhaustion of knowledge” | the same | the same | “knowledge exhaustion” | “exhaustion of knowledge” | MODEL WRONG | GLOSS (f) | WORSE / WORSE |
| 7.1.8 | avidyākṣayo | “exhaustion of ignorance” | the same | the same | “ignorance exhaustion” | “exhaustion of ignorance” | MODEL WRONG | GLOSS (f) | WORSE / WORSE |
| 7.1.13 | jarāmaraṇakṣayo | “cessation of ageing and death” | the same | the same | “ageing and death exhaustion” | “exhaustion of ageing and death” | MODEL WRONG | GLOSS (f) | WORSE / WORSE |
| 7.1.15 | duḥkhasamudayanirodhamārgā | three things “of dissatisfaction” | “dissatisfaction's origin, cessation, and path” | “the origin, the cessation, and the path of dissatisfaction” | “dissatisfaction origin cessation and path” | “dissatisfaction, origin, cessation and path” | BOTH ACCEPTABLE (the reference's four things in its order; the commas are missing) | - | BETTER / BETTER |
| 8.1.5 | cittāvaraṇaḥ | “mind-covered” | “mind-obscured” | the same | the same | “having obstruction of mind” | MODEL WRONG | GLOSS (f) | SAME / SAME (every run) |
| 8.3.1 | tryadhvavyavasthitāḥ | “… three realms” | the same | “… three spheres” | “established in the three times” | “abiding in three times” | agree in sense | - | BETTER / BETTER (wrong in every earlier run I reviewed) |
| 9.1.7 | sarvaduḥkhapraśamanaḥ | “the pacifier of all dissatisfaction” | the same | the same | “the all-dissatisfaction pacifier” | “allaying all dissatisfaction” | MODEL WRONG | GLOSS (f) | WORSE / WORSE |
| 9.1.8 | satyam | (slot) | (slot) | “truth” | “truth” | “true” | BOTH ACCEPTABLE | - | SAME |
| 9.1.9 | amithyatvāt | (slot) | (slot) | “from the absence of falsehood” | “from the lack of falsehood” | “because of non-falsity” | BOTH ACCEPTABLE | - | SAME |
| 9.2.5 | pārasaṃgate | = `pāragate`'s | the same | the same | “gone to the far shore”, = `pāragate`'s | “one gone completely beyond” | MODEL WRONG | GLOSS (d) | SAME / SAME (every run) |

GLOSS 9: `śūnyatālakṣaṇā`, `aniruddhā`, `…dharmāḥ`, `vidyākṣayo`, `avidyākṣayo`, `jarāmaraṇakṣayo`, `cittāvaraṇaḥ`, `sarvaduḥkhapraśamanaḥ`, `pārasaṃgate`. CONV 0 (the checker has “incantation” for the model's "mantra" five times).

Other glosses that moved and are BOTH ACCEPTABLE in both runs: `vyavalokayati` “looks closely at”; `pṛthak`, `pṛthag` “separate”; `amalā` “stainless”; `atrasto` “fearless”; `viparyāsātikrānto` “surpassing distortion”; `samyaksaṃbodhim` “the perfect awakening”; `svāhā` “hail”; the serial comma gone from three lists. The American spelling “characterized” is gone only because 6.1.4's gloss changed.

### 2c. The 3 slot tokens (not counted)

`tadrūpam` “thus shaped” (no copula this time; still not "that [is] form"); `cittāvaraṇana` “mind-obscuration”; `astitvāt` “from the existence” (the opposite of the text again: “from the non-existence” in iteration 8, “from the reality of” in 7).

## 3. REFERENCE ERRORS

None found in nine reviewed iterations. One question of wording stands (“gone one”, “one gone beyond” against the author's and the model's “gone”, “gone to the far shore”), and one of notation (`amithyatvāt`: the reference's 🔽(tva)🆎(na+mithyā) against the author's own 🔽(tva)🆎(na+mithyātva) for the other edition).

## 4. ANSWERS TO THE COORDINATOR'S QUESTIONS

**1. Line 2.** PARSE 0. Change 19 mended `amithyatvāt` (neuter first). The 8 words whose symbols differ are all the lexicon's analysis (table in 2a), five of them waiting on the author's ruling about 🔽(ta) on a compound, `niṣṭhā` and the writing of -tva. The model's number named another candidate for 14 words and was wrong against candidate 1 in all 14. Since iteration 4, with the lexicon's order as it now is, the model's number has not once been right against the first candidate.

**2. Glosses.** GLOSS 9, CONV 0 (i4: 8, 0; i7: 8, 1; i8: 6, 0).

- **The second example did not hold the compounds.** `vidyākṣayo`, `avidyākṣayo`, `jarāmaraṇakṣayo` and `sarvaduḥkhapraśamanaḥ` are in the Sanskrit order (“knowledge exhaustion”, “the all-dissatisfaction pacifier”), with "enemy destruction" named in the rule as the thing not to write; and a fifth compound that had been right in every run, `śūnyatālakṣaṇā`, joined them (“of emptiness characteristic”). Only `…mārgā` came out well (the reference's four things, without commas). The same four were right in iterations 4, 7 and 8 and wrong in 5, 6, 9 and 10, across four wordings of the rule: the wording does not decide it.
- **Errors that moved in between iterations 8 and 10 (5):** the four compounds above and `śūnyatālakṣaṇā`, all of one kind (f): members in Sanskrit order with nothing to relate them. None changes the sense; all are un-English.
- **Errors that moved out (2):** `tryadhvavyavasthitāḥ` (“the three times”: N29, a numeral shown as its number, did what eight runs of prompting had not) and `…mārgā`.
- **The stable errors (4):** `aniruddhā` “unobstructed” (every run; the meaning shown), `cittāvaraṇaḥ` (a calque in every run), `pārasaṃgate` glossed as `pāragate` (every run), the sixth member of `…dharmāḥ` (every run without thinking but one).
- The script's 69 differing glosses are wording apart from these 9.

**3. Is this file acceptable to freeze as Stage 3's input? Yes, with the marks you name, and with one more mark.**

- Line 2 is right wherever the lexicon has the reading (129 of 129), and the 8 other words differ in notation, not in grammar: nothing in line 2 will mislead Stage 3.
- In line 3, what can mislead Stage 3 is small and known: `aniruddhā` (a wrong sense), `tadrūpam` and the `cittāvaraṇa` chain with `astitvāt` (wrong cuts; `astitvāt` says the opposite of the text in this file). Mark those unreliable, as you propose. **Add `pārasaṃgate`** to the marks (its gloss is its neighbour's; Stage 3 would lose "completely") and note that 6.3.5 lacks its last member ("and phenomena").
- The five compounds in Sanskrit order do not mislead: "knowledge exhaustion" can only be read one way. They are poor English in line 3, which the reader of the interlinear will see; they are not a reason to hold the freeze. For the delivered interlinear they matter more than for Stage 3.
- So: acceptable. If you prefer the cleanest file rather than the latest, note that iteration 8's line 3 is better by three words (its compounds are right) and iteration 10's line 2 by one (`amithyatvāt`) and `tryadhva` by sense; they are the same code but for change 19, N29 and one example.
- **If one general change were made first, it would be in the code (N31 below): ask again, once, for the compounds whose gloss has the members in Sanskrit order.** Neither the prompt (four wordings, two examples, no effect) nor the lexicon can carry it.

## 5. CHANGES

### New in this iteration

**N31. Code: a second, short call for compound glosses in Sanskrit order (5 GLOSS here; the largest unstable class).** After the first call, select the tokens that are compounds of two or more members (lists excepted) whose gloss contains no relating word at all (of, by, in, for, from, with, to, and) or whose English words follow the members' order with the last member's sense last. Ask for those words only, in one small call: the word, its members with their meanings, the first gloss, and rule 2's compound sentence with its examples; take the answer if it differs and contains a relating word, else keep the first. Why this and not more prompt wording: at temperature 0 the first call's choice turns on a few characters anywhere in a 20,000-token prompt; a call of a few hundred tokens about five words has nothing else to attend to, and the one focused second call this loop has made (iteration 3, the missing words named) was obeyed in every word. Cost: a few seconds. Risk: a compound whose natural English is the Sanskrit order ("mind component", "eye component", "perfect awakening": adjective or classifier first) must not be flagged, which is why the test is "no relating word and the head last" and why the first gloss stands unless the second has a relating word. Untested: say so until a run shows it.

**N32. The same second call can carry N25 and N26.** The words it asks about can include a list compound with fewer items than members (`…dharmāḥ`) and a pair of different words with one gloss (`pārasaṃgate` beside `pāragate`), each with its own one-line reason. One mechanism, three classes; all three are questions to the model, never corrections.

**N33. Mark, in the kept Stage 2 file, the words whose line 3 is known to be unreliable, by rule and not by hand.** The marks you will add by hand for this text can be produced by the code for any text: a token the lexicon could only cut into members with no dictionary headword of the whole (`cittāvaraṇana`), a dictionary compound whose first member is a pronoun stem (`tadrūpam`), a word whose gloss equals a neighbour's (N26), a list with fewer items than members (N25). Stage 3's prompt can then be told which glosses not to lean on. This is the general form of the freeze you are about to do by hand.

### Earlier changes after this run

- **Change 19, N29:** made; both did exactly what they were for (`amithyatvāt`, `tryadhva`). N29 is the clearest case in the loop of a meaning shown deciding a gloss that no rule moved.
- **N20 and its second example:** shown not to hold. I would stop changing the wording of rule 2's compound sentence: one example is enough to state the rule, and the outcome is not in the wording. N31 replaces further prompt work.
- **N25, N26:** fold into N32.
- **N28 (no `form` and `parse` under the strict policy):** its value has risen. The model wrote a wrong number for 14 words and a third of its output is these two fields; and a simpler answer may be a steadier one. It still needs its own measuring run, since at temperature 0 any change to the prompt moves glosses.
- **Change 6:** unchanged: the `nāstitva` chain and `tadrūpam` (two units' meaning), `aniruddha`'s meaning, then the symbols. `i8/changes.md` says the splitter never generates the chain's right cut and that `tadrūpam` needs a post-pass; both stay general changes worth making for the texts to come, and their words are marked in this one.
- **Thinking:** unchanged (off). Iteration 5 had the same four compounds in Sanskrit order with thinking on, so thinking is not the remedy for them.

Order I would take after the freeze: N31 with N32 (one mechanism), then N33; N28 with a measuring run; change 6 as the lexicon work of the next text.

## 6. MODEL NOTES

- JSON valid, one call, `finish: stop`, 8,417 output tokens, 244 s; every entry echoes its listed word; nothing asked again.
- Its number differed from candidate 1 for 14 words and was right for none; the strict policy is what keeps line 2 right.
- At temperature 0 the reply is a fixed function of the prompt, and a change of a few characters far from a word can turn that word's gloss: the order of a compound's members is the most sensitive thing (five words here), the choice among synonyms next.
- A meaning shown in plain English at the word decides its gloss (`tri` "three", `eva` "indeed", `yāvat` "up to, as far as"); a rule with examples does not decide a compound's order.
- It writes "mantra" inside compounds and, in this run, for the simple word too; the checker mends all five.
- Stable errors: `aniruddhā`, `cittāvaraṇaḥ`, `pārasaṃgate`, the sixth member of 6.3.5.

## 7. STOP?

**For this model's Stage 2 output on this text: yes, stop and freeze, with the marks.** What remains is listed; none of it is a reason to delay Stage 3.

**For the loop as a whole, plainly: words remain that a general change could fix, but none that the prompt can.**
- **By the code:** the five compounds in Sanskrit order, perhaps `…dharmāḥ` and `pārasaṃgate` (N31, N32: a second short call). Uncertain until run.
- **By the lexicon:** `aniruddhā` (the meaning of a negated participle); the 3 slot tokens (`tadrūpam`, the `cittāvaraṇa` + `nāstitva` chain); the symbols of 3 words (`paripūrṇāḥ`, `abhisaṃbuddhāḥ`, `prāptitvam`).
- **By no general change:** `cittāvaraṇaḥ` (the model's calque in every run); the author's rulings (the strict parse policy; 🔽(ta) on a compound ending in a participle, 3 words; `niṣṭha` or `niṣṭhā`; how -tva is written in a negated abstract; `ārya` and `avalokiteśvara` as 🚹⨀①); the reference (no error; the wording “gone one”).

**The compound order is the model's limit under a single long prompt.** What I would do about it: ask again (N31), not thinking and not nothing. Not thinking, because iteration 5 thought for 721 seconds and wrote the same four compounds in Sanskrit order. Not nothing, because compounds are most of the technical vocabulary of every text to come, and line 3 is a line the reader sees. Ask again, because a short call about a few named words is the one form of instruction this model has obeyed every time it was tried, and it costs seconds.
