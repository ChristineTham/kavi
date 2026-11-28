# Stage 2 review: Prajñāpāramitāhṛdayasūtra, gemma4:26b-mlx, iteration 4 (thinking off; S3: the heading as the listed words, joined echoes known by the written word, the form not mapped without thinking, a term left in a gloss replaced, eight lexicon changes)

Reviewed: `i4/run/report.md`, `i4/run/stage2.json`, `i4/run/calls.jsonl` (the one reply as written, `form` and `parse`), `i4/prompt.txt` (this run's candidate lists and their order), `i4/disagreements.md`, `i3/changes.md`, against the reference, the author's interlinear and the three earlier reviews. Counting is that of iterations 1 to 3, with one adjustment the coordinator asked for: slots the lexicon has mended are graded. Nothing was changed but this file; no model was run.

## 1. VERDICT

`VERDICT:` 138 model words (reference 140); **131 graded**, 7 lexicon slots set aside (3 of the 10 slot tokens of iterations 1 to 3 are mended and now graded as 2 words). Model errors: **PARSE 17** (i1: 14, i2: 16, i3: 18), **GLOSS 8** (25, 10, 13), **CONV 0** (5, 1, 4); 22 distinct words (41, 23, 32). **LEXICON 13** (7 slots + 6 words; before: 10 + 7). **Reference errors found: 0.** Agreement with the reference on the graded words: **symbols 109/131 = 83.2%** (83.7%, 82.2%, 81.4%); **meaning 123/131 = 93.9%** (76.7%, 91.5%, 86.8%); both right 105/131 = 80.2% (64.3%, 78.3%, 71.3%).

The slots:
- **Mended and graded:** `cakṣuḥśrotraghrāṇajihvākāyamanāṃsi` (one word now, 🚻⨂①🆎(cakṣus+śrotra+ghrāṇa+jihvā+kāya+manas), the reference's token, gloss right: it replaces the two slot tokens `cakṣuḥ` and `śrotra…`), and `jarāmaraṇakṣayo` (🚹⨀①🆎(jarā+maraṇa+kṣaya), the reference's token).
- **Still slots (7 tokens):** `tadrūpam`, `ihaṃ`, `cakṣurdhāturyāvanna`, `śca`, `cittāvaraṇana`, `astitvāt`, `satyamamithyatvāt`.

| | i1 (off) | i2 (thinking) | i3 (off, S2) | i4 (off, S3) |
| --- | --- | --- | --- | --- |
| graded words | 129 | 129 | 129 | 131 |
| PARSE | 14 | 16 | 18 | 17 |
| of which: candidate 1 wrong | 14 | 15 | 13 | 5 |
| of which: the model (or the code) left a right candidate 1 | 0 | 1 (code) | 5 | 12 |
| GLOSS | 25 | 10 | 13 | 8 |
| CONV | 5 | 1 | 4 | 0 |
| LEXICON (slots + words) | 10 + 7 | 10 + 7 | 10 + 7 | 7 + 6 |
| symbols right, of the words with a right candidate | 108/122 | 106/122 | 105/122 | 109/125 (87.2%) |
| meaning right | 76.7% | 91.5% | 86.8% | 93.9% |
| the model's number is not 1 | 1 of 139 | 2 of 139 | 4 of 133 | 18 of 138 |
| fused entries written / fused glosses recorded | 8 / 6 | 0 / 0 | 9 / 2 | 0 / 0 |
| calls / units asked again / seconds | 3 / 7 / 223 | 1 / 0 / 645 | 2 / 7 / (not comparable) | 1 / 0 / 246 |

Line 3 is now better than with thinking in iteration 2, at a third of the time. Line 2 is where the run stands still, and for a new reason: the lexicon's first candidate would be wrong for only 5 graded words, and the model's own numbers add 12.

## 2. DISAGREEMENTS

### 2a. Line 2: every word with a PARSE error in any iteration

"cand." numbers are those of `i4/prompt.txt`. "form #n" is what the model wrote and the number it gave (the number alone is read in this run).

| unit.word | surface | i1 / i2 / i3 | i4: form #number → recorded | candidate 1 in i4 | reference | verdict | vs i1 / i2 / i3 | cause |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 3.1.1 | ārya | ① / ① / ⓪ | "masculine, vocative, singular" #2 → 🚹⨀⓪ | 🚹⨀① right | 🚹⨀① | MODEL WRONG | WORSE / WORSE / SAME | the model's own number; nothing is addressed |
| 3.1.2 | avalokiteśvara | ① / ① / ⓪ | "masculine, nominative, singular" #1 → 🚹⨀① | right | 🚹⨀① | agree | SAME / SAME / BETTER | lexicon (no vocative first for a name inside a written word) |
| 3.2.1 | pañca | 🚻⨂① / 🚹⨀①(pañca) / the same | "masculine, accusative, plural" #4 → 🚹⨂②(pañcan) | 🚹⨂①(pañcan) right | 🚹⨂① | MODEL WRONG | SAME / nearer (right word, wrong case) / nearer | the lexicon now offers the right reading first and the model left it: it took `pañca skandhāḥ` as the object of `paśyati`, though it wrote "masculine, nominative, plural" for `skandhāḥ` |
| 4.1.2, 6.1.2, 6.2.2 | śāriputra | (①,①,⓪) / ① / ⓪ | vocative #1 → 🚹⨀⓪ | right | 🚹⨀⓪ | agree | BETTER, BETTER, SAME / BETTER / SAME | lexicon |
| 4.2.6 | śūnyatāyā | ⑤ / ⑥ / ⑤ | ablative #1 → 🚺⨀⑤ | right | 🚺⨀⑤ | agree | SAME / BETTER / SAME | |
| 6.1.4 | śūnyatālakṣaṇā | 🚺⨀① / 🚺⨀① / 🚺⨂① | "feminine, nominative, plural" #2 → 🚺⨀① | 🚹⨂① right | 🚹⨂① | MODEL WRONG | SAME / SAME / WORSE (the number too is wrong again) | the model's number; and the number it gave is not the form it wrote (#2 is the feminine singular) |
| 6.1.5 | anutpannā | 🚺⨀① / 🚺⨀① / 🚺⨂① | "feminine, nominative, plural" #3 → 🚺⨂① | 🚹⨂① right | 🚹⨂① | MODEL WRONG | SAME (half better) / the same / SAME | the model's number: -ā read as a feminine |
| 6.1.6 | aniruddhā | as 6.1.5 | #3 → 🚺⨂① | right | 🚹⨂① | MODEL WRONG | as 6.1.5 | same |
| 6.1.7 | amalā | as 6.1.5 | #3 → 🚺⨂① | right | 🚹⨂① | MODEL WRONG | as 6.1.5 | same |
| 6.1.9 | vimalā | as 6.1.5 | #3 → 🚺⨂① | right | 🚹⨂① | MODEL WRONG | as 6.1.5 | same |
| 6.1.11 | ūnā | as 6.1.5 | #3 → 🚺⨂① | right | 🚹⨂① | MODEL WRONG | as 6.1.5 | same |
| 6.1.13 | paripūrṇāḥ | 🚹⨂① / 🚹⨂① / 🚺⨂① | "feminine, nominative, plural" #2 → 🚺⨂① | 🚹⨂① right (🔽(ta) is the lexicon's) | 🚹⨂①🔽(ta) | MODEL WRONG + LEXICON | WORSE / WORSE / SAME | the model's number |
| 7.1.15 | duḥkhasamudayanirodhamārgā | 🚹⨀① in all | "masculine, nominative, singular" #1 → 🚹⨀① | 🚹⨀① wrong (cand. 2 is the plural) | 🚹⨂① | MODEL WRONG | SAME ×3 | the lexicon's order (i1 change 3c, not made): a masculine nominative singular first for a form in -ā |
| 7.1.17 | jñānaṃ | ① / ① / ② | "neuter, accusative, singular" #1 → 🚻⨀① | right | 🚻⨀① | agree | SAME / SAME / BETTER | right only because the form is no longer mapped: the model still writes "accusative" |
| 8.3.6 | samyaksaṃbodhim | right in all | #2 → 🚺⨀②🆎(samyak+sambodhi) | 🆎(samyak+saṃbodhi) right | 🆎(samyak+saṃbodhi) | MODEL WRONG (new, slight) | WORSE ×3 | two candidates with the same form under two spellings of the stem (N9); the model took the second. The gloss is unaffected |
| 9.1.10 | ukto | 🔽(ta) / 🔽(ta) / none | #2 → 🚹⨀①(ukta) | 🚹⨀①🔽(ta) right | 🚹⨀①🔽(ta)(ukta) | MODEL WRONG | WORSE / WORSE / SAME | N9, not made: the candidate with the readable meaning is taken |
| 9.2.2, 9.2.3 | gate | 🚹⨀⑦ in all | "neuter, nominative, dual" #2 → 🚻⨀⑦ | 🚹⨀⑦ wrong (cand. 3 is 🚺⨀⓪) | 🚺⨀⓪ | MODEL WRONG ×2 | SAME ×3 (another wrong reading) | the lexicon's order and the model both; the number is not the form written |
| 9.2.4 | pāragate | 🚹⨀⑦ in all | "neuter, nominative, dual" #4 → 🚻⨁① | wrong | 🚺⨀⓪ | MODEL WRONG | SAME ×3 (further off) | same |
| 9.2.5 | pārasaṃgate | 🚹⨀⑦ in all | "neuter, nominative, dual" #2 → 🚻⨀⑦ | wrong | 🚺⨀⓪ | MODEL WRONG | SAME ×3 | same |
| 10.1.2 | prajñāpāramitāhṛdayasūtraṃ | ① / ① / ② | "neuter, accusative, singular" #2 → 🚻⨀② | 🚻⨀① right | 🚻⨀① | MODEL WRONG | WORSE / WORSE / SAME | the model's number: the subject of `samāptam` |

Two further numbers that are not 1 and do no harm: 8.2.3 `atrasto` #2 (the same symbols) and 8.3.7 `abhisaṃbuddhāḥ` #6 (the stem in the text's spelling; the participle mark is missing from every candidate, LEXICON as before).

PARSE 17 = `ārya`, `pañca`, the seven of 6.1, `…mārgā`, `samyaksaṃbodhim`, `ukto`, the four of the mantra, `…sūtraṃ`.

### 2b. Line 3: every word with a GLOSS or CONV error in any iteration, and the new ones

| unit.word | surface | i1 | i2 | i3 | i4 | verdict (i4) | kind | vs i1 / i2 / i3 | cause |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.1.1, 1.1.1, 10.1.2 | prajñāpāramitāhṛdayasūtra- | untranslated | translated | translated | “the heart of the perfection of wisdom sutra” | BOTH ACCEPTABLE | - | BETTER / SAME / SAME | |
| 0.1.2, 1.2.1 | saṃkṣiptamātṛkā | untranslated | “condensed matrix” | “the condensed matrix” | the same | BOTH ACCEPTABLE | - | BETTER / SAME / SAME | |
| 2.1.2 | sarvajñāya | “the All Knowing” | right | right | “to the All Knowing” | agree | - | BETTER / SAME / SAME | |
| 3.1.6 | caryāṃ | “in the course” | “in practice” | “the conduct” | “the conduct” | BOTH ACCEPTABLE | - | BETTER / BETTER / SAME | |
| 3.2.4 | tān | “and them” | “them” | “them” | “them” | agree | - | BETTER / SAME / SAME | no fused entry now |
| 3.2.6 | svabhāvaśūnyān | “… inherent existent” | “empty of existent” | “of intrinsic nature empty” | the same | BOTH ACCEPTABLE (order not English) | - | BETTER / BETTER / SAME | |
| 4.1.4 | śūnyatā | “is emptiness” | right | right | “emptiness” | agree | - | BETTER / SAME / SAME | |
| 4.1.6 | śūnyatā | “emptiness indeed” | right | right | “emptiness” | agree | - | BETTER / SAME / SAME | |
| 4.1.7 | eva | “indeed” | “indeed” | “indeed” | “is” | MODEL WRONG (new) | GLOSS (g) | WORSE ×3 | with `śūnyatā` and `eva` as two words in the heading the model reads a sentence "emptiness is form" and gives the copula to the particle; the meaning shown for `eva` is Edgerton's special sense, which tells it nothing (i1 change 6d) |
| 4.3.1 | yat | “what form” | “which” | “the form which” | “which” | BOTH ACCEPTABLE | - | BETTER / SAME / BETTER | |
| 4.3.6 | yā | “which” | “which” | “the” | “which” | BOTH ACCEPTABLE | - | SAME / SAME / BETTER | |
| 5.1.1 | evam | “thus indeed” | “thus” | “thus” | “thus” | agree | - | BETTER / SAME / SAME | |
| 5.1.2 | eva | unanswered | “indeed” | “even” | “are” | MODEL WRONG (new) | GLOSS (g) | SAME as i1 in count / WORSE / WORSE | as 4.1.7 |
| 6.1.6 | aniruddhā | “unobstructed” | the same | the same | the same | MODEL WRONG | GLOSS (b) | SAME ×3 | the meaning shown (6d) |
| 6.2.1 | tasmāt | “therefore, Śāriputra” | “therefore” | “therefore, Śāriputra” | “therefore” | agree | - | BETTER / SAME / BETTER | no fused entry |
| 6.3.2 | cakṣuḥśrotraghrāṇajihvākāyamanāṃsi | (slot) | (slot) | (slot) | “eyes, ears, noses, tongues, bodies, and minds” | BOTH ACCEPTABLE | - | newly graded: right | lexicon |
| 6.3.5 | rūpaśabdagandharasaspraṣṭavyadharmāḥ | last member dropped | the same | the same | the same (“… tastes, and touches”) | MODEL WRONG | GLOSS (d) | SAME ×3 | four runs running; rule 2 names the fault and is not obeyed. The six-member compound before it is rendered in full |
| 6.4.3 | manodhātuḥ | “the mind” | “mind” | “mind-sphere” | “mind component” | agree | - | BETTER ×3 | lexicon (the dictionary's marked members) and so `dhātu = component` in rule 5 |
| 7.1.6 | vidyākṣayo | hyphen string | “knowledge's destruction” | hyphen string | “exhaustion of knowledge” | agree | - | BETTER ×3 | |
| 7.1.8 | avidyākṣayo | hyphen string | “ignorance's destruction” | hyphen string | “exhaustion of ignorance” | agree | - | BETTER ×3 | |
| 7.1.9 | yāvat | “as long as” | the same | the same | “until” | BOTH ACCEPTABLE (marginal: "up to" is the sense; "until" is its temporal twin) | - | BETTER ×3 | |
| 7.1.13 | jarāmaraṇakṣayo | (slot) | (slot) | (slot) | “cessation of ageing and death” | BOTH ACCEPTABLE (noted: "cessation" is the glossary's word for nirodha, and kṣaya is "exhaustion" two words earlier) | - | newly graded: right | lexicon |
| 7.1.15 | duḥkhasamudayanirodhamārgā | hyphen string | two possessives | hyphen string | “the origin, cessation, and path of dissatisfaction” | MODEL WRONG (near) | GLOSS (d) | BETTER in wording, same in count ×3 | four things listed; the first has become a dependent of the other three |
| 8.1.6 | cittāvaraṇaḥ | “mind-covered” | “mind-obscured” | “mind-obscured” | “mind-covered” | MODEL WRONG | GLOSS (f) | SAME ×3 | |
| 8.3.1 | tryadhvavyavasthitāḥ | “… three realms” | “… three worlds” | “… three realms” | “situated in the three realms” | MODEL WRONG | GLOSS (b) | SAME ×3 | the truncated meaning shown (6d) |
| 8.3.7 | abhisaṃbuddhāḥ | “fully awakened” | the same | the same | “fully awakened” in the record; the model wrote “deeply versed” | agree | - | SAME ×3 | the model copied the meaning shown this time; the code's conventions restored the right gloss. Not counted; noted for 6d |
| 9.1.3 | prajñāpāramitāmahāmantro | untranslated | “… incantation” | “… mantra …” | “the great incantation of the perfection of wisdom” | BOTH ACCEPTABLE | - | BETTER / SAME / BETTER | the checker (N10): the model still wrote "mantra" in all four |
| 9.1.4 | mahāvidyāmantro | untranslated | “… incantation” | “… mantra” | “the great knowledge incantation” | BOTH ACCEPTABLE | - | BETTER / SAME / BETTER | same |
| 9.1.5 | anuttaramantro | “… mantra” | “… incantation” | “… mantra” | “the unrivalled incantation” | BOTH ACCEPTABLE | - | BETTER / SAME / BETTER | same |
| 9.1.6 | asamasamamantraḥ | “… mantra” | “… incantation” | “… mantra” | “the incomparable incantation” | BOTH ACCEPTABLE | - | BETTER / SAME / BETTER | same |
| 9.1.7 | sarvaduḥkhapraśamanaḥ | hyphen string | “pacifying all dissatisfaction” | hyphen string | “the pacifier of all dissatisfaction” | BOTH ACCEPTABLE | - | BETTER / SAME / BETTER | |
| 9.2.5 | pārasaṃgate | = `pāragate`'s | the same fault | the same fault | “gone to the far shore”, = `pāragate`'s | MODEL WRONG | GLOSS (d) | SAME ×3 | |

GLOSS 8: `eva` (4.1), `eva` (5.1), `aniruddhā`, `…dharmāḥ`, `…mārgā`, `cittāvaraṇaḥ`, `tryadhva…`, `pārasaṃgate`. CONV 0.

Other glosses that changed, all BOTH ACCEPTABLE: `pṛthak`, `pṛthag` “separate” (the reference's word); `paripūrṇāḥ` “complete”; `atrasto` “fearless”; `viparyāsātikrānto` “having overcome distortion”; `ukto` “spoken”; `na` after `yāvat` “no”. Still “characterized” (American spelling) and “thusly”.

LEXICON words outside the slots (6): `paripūrṇāḥ` and `abhisaṃbuddhāḥ` (no participle candidate), `viparyāsātikrānto` and `tryadhvavyavasthitāḥ` (🔽(ta) on a compound; `tryadhva` unexpanded), `niṣṭhanirvāṇaḥ` (niṣṭha for niṣṭhā), `prāptitvam` (now 🚻⨀①🔽(tva)(prāptitva): the member is gone, but the stem shown should be `prāpti`, as the reference and the author's `🔽(tva)🆎(na+prāpti)` have it). `manodhātuḥ` has left the list.

### 2c. The 7 slot tokens (not counted)

`tadrūpam` “is thus formed” (a copula again); `cakṣurdhāturyāvanna` 🆎(cakṣus+dha+turī+vannā) (the first member is now the noun; the model wrote “eye components until the superior”, and the code replaced it by “Cakṣurdhāturyāvannā”, taking the uncut chain for a name: that rule should not fire on a word the lexicon could only cut into scraps); `cittāvaraṇana` “mind-covering”, `astitvāt` “from the non-existence”; `satyamamithyatvāt` “from the truth of non-distorted reality”; `ihaṃ`; `śca`.

## 3. REFERENCE ERRORS

None found. Query 1 (the members `ārya`, `avalokiteśvara` as 🚹⨀①) is settled in practice by the lexicon's change: this run's `avalokiteśvara` agrees with the reference. Query 2 (“gone one” against the author's “gone”) stands.

## 4. ANSWERS TO THE COORDINATOR'S QUESTIONS

**1. Line 2.** PARSE 17.

- **Candidate 1 is wrong in 5:** `duḥkhasamudayanirodhamārgā` (the singular first) and the four words of the mantra (the masculine locative first, the feminine vocative third). In the four of the mantra the model also chose another number, and another wrong reading (neuter locative, neuter dual).
- **The model left a right candidate 1 in 12:** `ārya` (vocative), `pañca` (accusative), the six predicates of 6.1 and `paripūrṇāḥ` (feminine), `samyaksaṃbodhim` and `ukto` (the twin candidate), `…sūtraṃ` in 10.1 (accusative).
- **The lexicon's first candidate, taken everywhere, would now give 5 PARSE errors** on the 131 graded words, against 13 on iteration 3's lists and 14 on iteration 1's. The eight lexicon changes did what they were meant to: `śāriputra` ×3, `avalokiteśvara`, `pañca`, the six predicates, and the two mended slots are all right as candidate 1. With candidate 1 everywhere, symbols would be right for 120 of 131 words (91.6%; the other 6 are the LEXICON words); the run has 109.
- **The model now chooses, and chooses wrongly.** Its number is not 1 for 18 words (4 in iteration 3). Two are harmless; of the other 16, none is right. Over the four runs the model has left candidate 1 about 35 times and been right twice (`śāriputra` 6.2 in iteration 1; `cakṣuḥ`, a slot token, in iterations 2 and 3). In 5 of this run's 18 the number is not even the form it wrote (`śūnyatālakṣaṇā` "feminine, nominative, plural" #2 is the singular; `gate` "neuter, nominative, dual" #2 is a locative; `jñānaṃ` "accusative" #1 is the nominative).
- **What is left in the lexicon's order, and the general change:**
  - (a) i1 change 3(c), not yet made: a regular reading before an irregular one. A masculine nominative singular is not a regular reading of an a-stem form in -ā, so the plural comes first (`…mārgā`). The concord rule just made would also reach it if a list of nominatives under `na` counted as its subject's series, but 3(c) is the cleaner rule.
  - (b) New (N12 below): in a unit with no finite verb where one word can only be a vocative (`bodhi`), the readings in the vocative of the words in series with it come first. That is the mantra's four.
  - (c) N9, not made: one candidate for one form of one word (`ukto`, `samyaksaṃbodhim`, `abhisaṃbuddhāḥ`, `atrasto`): four words in this run had a twin to choose.
  - With (a), (b) and (c) the lexicon's first candidate would be wrong for none of the graded words of this text.

**2. Glosses.** GLOSS 25 → 10 → 13 → 8; CONV 5 → 1 → 4 → 0. The best of the four runs, without thinking.

- **The heading as the listed words stopped the joined echoes entirely:** every one of the 138 entries echoes its listed word; no fused entry, no fused gloss, nothing asked again (iteration 3: 9 fused entries, 7 units asked again). The model fused nowhere.
- **The checker's replacement works:** the model wrote "mantra" in all four compounds again, and the record has "incantation" in all four, in good English.
- Also gone since iteration 3: the hyphen strings of `vidyākṣayo`, `avidyākṣayo`, `sarvaduḥkhapraśamanaḥ` (and `…mārgā` is a phrase now), `yāvat` “as long as”, `yā` “the”; `manodhātuḥ` is “mind component” through the lexicon and rule 5.
- **The cost of the split heading: two new errors.** `eva` is glossed “is” (4.1) and “are” (5.1), and the slot `tadrūpam` “is thus formed”: seeing the words apart, the model reads the line as an English sentence and hands the copula to the particle. Rule 2's "no "is"" is not obeyed here, and the meaning shown for `eva` is useless to it.
- Kinds left: the copula on a particle (2), a wrong sense from the meaning shown (2: `aniruddhā`, `tryadhva`), a member or prefix lost (3: `…dharmāḥ`, `…mārgā`, `pārasaṃgate`), one calque (`cittāvaraṇaḥ`).

**3. The words asked again.** None: one call, no entry refused, no word unanswered. The new recognition of a joined echo had nothing to recognise in this run, so it is untested here by a real case (its tests are the unit tests); the one-call result comes from the heading.

## 5. CHANGES

### New in this iteration

**N11. With thinking off, the model's number is not evidence: decide what it may override (12 PARSE).** Three runs without thinking: about 25 departures from candidate 1, one right. Options, in my order:
 (a) run this same code once with thinking on before deciding anything (the measurement still missing since iteration 2: there the forms named in the thinking were right, and S3 now maps a thinking model's form among the forms of the word its number names);
 (b) for a model that does not think, read the number only where the candidates differ in the word (lemma or cut), and keep candidate 1 where they differ only in gender, case or number: the lexicon's concord and junction rules decide those better than the model does; record the model's number and form in `calls.jsonl` as now;
 (c) at the least, refuse a number whose candidate does not have the form the model itself wrote (5 of this run's 18), and keep candidate 1 there.
 Evidence: section 4, answer 1. Risk of (b): where candidate 1 is wrong in case or number and the model would have been right; in four runs that happened once. It changes what Stage 2 asks of an unthinking model (the gloss, and the word; not the form), so it is the author's kind of decision: I state it, I do not assume it.

**N12. Lexicon order: a series beside a word that can only be a vocative (4 PARSE).** In a unit with no finite verb, when one word has only vocative readings (here `bodhi`) and the words in series with it each have a vocative reading among their candidates, those vocative readings come first. Another text: the lines of address of a stotra or a dhāraṇī (`tāre tuttāre ture svāhā`; the hymn's `nirvikalpe … anindite`). Risk: a locative absolute beside an address (`gate bhagavati …`, `ānanda`), which is why the rule asks for a unit without a finite verb and for a word that is only a vocative; scan the hymn and the Diamond before and after.

**N13. Meaning shown for a particle, now urgent (2 GLOSS, 1 slot).** This is i1's change 6(d) for one class of word, moved up because the split heading has made it bite: `eva` shows Edgerton's "after kaścid, has extreme indefinitizing force…", and the model writes “is” and “are”. Show the language's own short sense for a particle (`PARTICLES` in `language.py`: "just, indeed, only") before any dictionary entry. And add to rule 2, after "no "is", no "and"": "an indeclinable is glossed by its own meaning, never by a verb". Risk: none seen.

**N14. Token rule: an uncut chain is not a name (1 slot gloss).** `cakṣurdhāturyāvanna` gets the gloss “Cakṣurdhāturyāvannā” from the code, over the model's attempt. A word the lexicon could only cut into members no dictionary knows as a compound should keep the model's gloss and be flagged, not be written as a proper name. It will stop mattering when the chain is cut (change 6a), but the rule will fire on other texts.

### Earlier changes: value and order after this run

- **3(a), 3(b), N8 and lexicon changes 2 to 8:** made; all eleven words they aimed at are right as candidate 1, and three slot tokens are mended. No regression seen in this text.
- **3(c) (regular before irregular):** not made; now one word here (`…mārgā`), and `pañca` "spread out" no longer matters since the numeral is first. Still wanted.
- **N9 (one candidate for one form):** not made; its value has risen: four words offered a twin in this run and two symbols were lost to it.
- **N5 (joined echo by the written word):** made; untested by a real case here because N6 removed the cause.
- **N6 (the heading as the listed words):** made; the largest single gain of the run (no fusion, one call, 246 s). Its side effect is N13.
- **N7 (form mapping only with thinking):** made; it turned `jñānaṃ` right again. The model's own numbers have taken the mapping's place as the source of error (N11).
- **N10 (a term left in a gloss):** made; 4 CONV gone.
- **Rule 2's compound sentences (i1 change 5):** better obeyed in this run (three hyphen strings gone) for no change in their wording; the fault that stays in every run is the dropped last member of 6.3.5.
- **i1 change 6 (lexicon tokens and meanings):** partly made (manodhātu, -tva, jarāmaraṇakṣayo, the visarga compound). Left: 6(a) the chains (`cakṣurdhātur yāvan na`, `satyam amithyatvāt`, `cittāvaraṇa+nāstitva`); 6(b) `tadrūpam` both ways, `tryadhva` expanded, the editor's `(śca ?)`; 6(c) 🔽(ta) on participles of prefixed roots and off compounds, `prāptitva` shown as `prāpti`; 6(d) the meanings shown (N13 is its first part; `aniruddha`, `tryadhva`, `abhisaṃbuddha` the rest).
- **Thinking:** the case for it has changed. In iteration 2 it bought the glosses; this run has better glosses without it. What thinking might still buy is line 2 (N11a), and that has never been measured with the form field.

Order I would take now: N11(a), the one run with thinking on, since it decides N11(b); N13; N9 with 3(c) and N12 (the lexicon's order, then complete for this text); then the rest of change 6 (the remaining 7 slots and 6 words); N14 with 6(a).

## 6. MODEL NOTES

- JSON valid, one call, `finish: stop`, 8,335 output tokens, 246 s; every entry echoes its listed word and has `form` before `parse`.
- With the words listed apart it fuses nothing; with them apart it also reads the line as English and gives a particle the copula.
- It now gives a number other than 1 for 18 words, and for none of them is the choice right where it matters; in 5 the number is not the form it wrote.
- Its forms are guesses from the ending (-ā feminine, -aṃ accusative, -e neuter dual), and they change from run to run (`gate` locative in three runs, dual in this one; `pañca` singular, then accusative plural).
- Glosses: every compound but one is rendered in full and in English order; glossary words are used for simple words and not inside compounds ("mantra" four times, mended by the checker).
- It copies the meaning shown when that is all it has (`aniruddhā` “unobstructed”, `abhisaṃbuddhāḥ` “deeply versed”, `tryadhva` “realms”).
- Of two candidates with the same form it takes the second when the first's meaning is a dictionary's root entry (`ukto`, `atrasto`, `samyaksaṃbodhim`).
- Names and honorifics bare; no parenthetical glosses.

## 7. STOP?

**No.** Twelve PARSE errors are the model's own departures from a right first candidate and wait on N11 (and on the one run with thinking on); five wait on the lexicon's order (3(c), N12) and two of the twelve on N9; two of the eight GLOSS errors wait on N13 and two more on the meanings shown; 7 slot tokens and 6 words are still the lexicon's. What a general change cannot reach, as far as four runs show, is small: the dropped member of 6.3.5, `cittāvaraṇaḥ`, `pārasaṃgate`.
