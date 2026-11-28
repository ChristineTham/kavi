# Stage 2 review: Prajñāpāramitāhṛdayasūtra, gemma4:26b-mlx, iteration 8 (thinking off, strict `lexicon` policy; S6: N23, N24, N27, lexicon changes 17 and 18)

Reviewed: `i8/run/report.md`, `i8/run/stage2.json`, `i8/run/calls.jsonl` (the one reply as written), `i8/prompt.txt`, `i8/disagreements.md`, against the reference, the author's interlinear and the seven earlier reviews. Counting as before; a former slot token is graded where the lexicon now offers the right reading. Lexicon change 19 (made after this run) is not counted against the run; I say below whether it is needed. Nothing was changed but this file; no model was run.

## 1. VERDICT

`VERDICT:` 140 model words (reference 140); **137 graded**, 3 lexicon slot tokens set aside. Errors: **PARSE 1** (the lexicon's order; i7: 0, i6: 3, i4: 17), **GLOSS 6** (i7: 8, i6: 12, i4: 8), **CONV 0** (i7: 1, i6: 0, i4: 0); 7 distinct words (i7: 9, i6: 15, i4: 22). **LEXICON 11** (3 slots + 8 words; i7: 4 + 7). **Reference errors found: 0.** Agreement with the reference on the graded words: **symbols 129/137 = 94.2%** (i7: 94.8%, i6: 92.6%, i4: 83.2%); **meaning 131/137 = 95.6%** (i7: 93.3%, i6: 91.1%, i4: 93.9%); both right 125/137 = 91.2% (i7: 89.6%, i6: 85.2%, i4: 80.2%).

The slots:
- **Mended and graded now (2 words):** `satyam` and `amithyatvāt` (the former slot `satyamamithyatvāt`): the cut is the reference's.
- **Still slots (3 tokens):** `tadrūpam`; `cittāvaraṇana` and `astitvāt`.

| | i4 | i6 | i7 | i8 |
| --- | --- | --- | --- | --- |
| graded words | 131 | 135 | 135 | 137 |
| PARSE | 17 | 3 | 0 | 1 |
| GLOSS | 8 | 12 | 8 | 6 |
| CONV | 0 | 0 | 1 | 0 |
| LEXICON (slots + words) | 7 + 6 | 4 + 7 | 4 + 7 | 3 + 8 |
| symbols right | 83.2% | 92.6% | 94.8% | 94.2% |
| meaning right | 93.9% | 91.1% | 93.3% | 95.6% |
| both lines right | 80.2% | 85.2% | 89.6% | 91.2% |
| seconds | 246 | 236 | 247 | 228 |

The best line 3 of the eight runs, and line 2 one word short of iteration 7 only because a slot has become two graded words, one of them offered in the wrong gender first.

## 2. DISAGREEMENTS

### 2a. Line 2

**PARSE 1:**

| unit.word | surface | i8 (candidate 1) | reference | verdict | vs i4 / i6 / i7 | cause, and the change |
| --- | --- | --- | --- | --- | --- | --- |
| 9.1.9 | amithyatvāt | 🚹⨀⑤🆎(na+mithyatva) | 🚻⨀⑤🔽(tva)🆎(na+mithyā) | LEXICON'S ORDER WRONG (new word) | was a slot | candidate 2 is the neuter. An abstract in -tva is neuter, negated or not. Lexicon change 19 (made after the run) is the right general rule and is needed: with it the gender is right. What then still differs is the lexicon's analysis, not its order: -tva shown as part of a member (`mithyatva`) and not as the affix on the base (`🔽(tva)` … `mithyā`), the same gap as `prāptitvam` |

The other new word, 9.1.8 `satyam`: 🚻⨀①(satya), the reference's symbols: right.

Every other graded word is as in iteration 7 (SAME; BETTER than iteration 6 for `yat`, `sā`, `yā`; BETTER than iteration 4 for the 17 words listed in the iteration 6 review).

**The model's number named another candidate for 6 words; candidate 1 was kept for all 6:**

| unit.word | surface | the model's form and number | candidate 1 (kept) | the model against candidate 1 |
| --- | --- | --- | --- | --- |
| 3.1.1 | ārya | "masculine, vocative, singular" #2 | 🚹⨀① | wrong (the fifth run running) |
| 3.2.1 | pañca | "masculine, accusative, plural" #4 | 🚹⨂① | wrong (the fifth run running) |
| 4.3.1 | yat | "neuter, nominative, singular" #4 (a participle `yat`) | *️⃣🤟🚻⨀①(yad) | wrong (as in iteration 6) |
| 4.3.3 | sā | "feminine, nominative, singular" #7 (a dictionary's `sā`) | *️⃣🤟🚺⨀①(tad) | wrong |
| 4.3.6 | yā | "feminine, nominative, singular" #7 (`yā` "going; a car") | *️⃣🤟🚺⨀①(yad) | wrong |
| 9.1.8 | satyam | "indeclinable" #4 (`satyam` "truly") with the gloss “thus” | 🚻⨀①(satya) | wrong against the reference and the author's token; the adverb is a reading a grammarian could defend, the gloss “thus” is not. The record has “truth”, so the code did not keep a gloss written for another word |

None right. (`…sūtraṃ` in 10.1, an accusative in iterations 4 to 7, got number 1 this time.)

**LEXICON, words outside the slots (8):** the 7 of iteration 7, of which one has moved: `tryadhvavyavasthitāḥ` is now 🚹⨂①🔽(ta)🆎(tri+adhvan+vyavasthita), the reference's members (BETTER; only 🔽(ta) on a compound is left, the author's ruling); `paripūrṇāḥ`, `prāptitvam`, `viparyāsātikrānto`, `niṣṭhanirvāṇaḥ`, `abhisaṃbuddhāḥ`, `pārasaṃgate` SAME; and, new, `amithyatvāt` (the -tva analysis, once change 19 has mended its gender).

### 2b. Line 3: every word with a GLOSS or CONV error in iterations 4, 6, 7 or 8

| unit.word | surface | i4 | i6 | i7 | i8 | reference | verdict (i8) | kind | vs i4 / i6 / i7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4.1.7 | eva | “is” | “indeed” | “is” | “indeed” | “itself” | BOTH ACCEPTABLE | - | BETTER / SAME / BETTER |
| 5.1.2 | eva | “are” | “indeed” | “are” | “indeed” | “just” | BOTH ACCEPTABLE | - | BETTER / SAME / BETTER |
| 5.1.3 | vedanāsaṃjñāsaṃskāravijñānāni | right | right | “… appreceptions …” | “feelings, apperceptions, mental constructions, and consciousnesses” | | BOTH ACCEPTABLE | - | SAME / SAME / BETTER |
| 6.1.6 | aniruddhā | “unobstructed” | the same | the same | the same | “unceased” | MODEL WRONG | GLOSS (b) | SAME ×3 (all eight runs) |
| 6.3.5 | rūpaśabdagandharasaspraṣṭavyadharmāḥ | five of six | five of six | five of six | “forms, sounds, smells, tastes, and touches” | six | MODEL WRONG | GLOSS (d) | SAME ×3 (seven runs of eight) |
| 6.4.3, 7.1.9 | yāvat | (slot), “until” | “as long as” ×2 | “as far as” ×2 | “as far as” ×2 | “up to” | BOTH ACCEPTABLE | - | BETTER / BETTER / SAME |
| 7.1.6, 7.1.8 | vidyākṣayo, avidyākṣayo | right | Sanskrit order | right | “exhaustion of knowledge”, “exhaustion of ignorance” | the same | agree | - | SAME / BETTER / SAME |
| 7.1.13 | jarāmaraṇakṣayo | “cessation of ageing and death” | Sanskrit order | “cessation of …” | the same | “exhaustion of ageing and death” | BOTH ACCEPTABLE (noted) | - | SAME / BETTER / SAME |
| 7.1.15 | duḥkhasamudayanirodhamārgā | three things “of dissatisfaction” | a garble | “dissatisfaction's origin, cessation, and path” | “the origin, the cessation, and the path of dissatisfaction” | “dissatisfaction, origin, cessation and path” | MODEL WRONG (near) | GLOSS (d) | SAME / BETTER in wording / SAME (seven runs of eight) |
| 8.1.5 | cittāvaraṇaḥ | “mind-covered” | “mind-obscured” | the same | the same | “having obstruction of mind” | MODEL WRONG | GLOSS (f) | SAME ×3 (all eight runs) |
| 8.3.1 | tryadhvavyavasthitāḥ | “… three realms” | the same | the same | “situated in the three spheres” | “abiding in three times” | MODEL WRONG | GLOSS (b) | SAME ×3 (all eight runs) |
| 9.1.7 | sarvaduḥkhapraśamanaḥ | right | Sanskrit order | right | “the pacifier of all dissatisfaction” | | BOTH ACCEPTABLE | - | SAME / BETTER / SAME |
| 9.1.8 | satyam (new) | (slot) | (slot) | (slot) | “truth” | “true” | BOTH ACCEPTABLE | - | newly graded: right |
| 9.1.9 | amithyatvāt (new) | (slot) | (slot) | (slot) | “from the absence of falsehood” | “because of non-falsity” | BOTH ACCEPTABLE | - | newly graded: right |
| 9.2.5 | pārasaṃgate | = `pāragate`'s | the same | the same | “gone to the far shore”, = `pāragate`'s | “one gone completely beyond” | MODEL WRONG | GLOSS (d) | SAME ×3 (all eight runs) |

GLOSS 6: `aniruddhā`, `…dharmāḥ`, `…mārgā`, `cittāvaraṇaḥ`, `tryadhva…`, `pārasaṃgate`. CONV 0 (the checker again has “incantation” for the model's "mantra" in the four compounds).

Glosses that changed and are BOTH ACCEPTABLE in both runs: `caryāṃ` “the course of conduct”; `vyavalokayati` “examines carefully”; `pṛthak`, `pṛthag` “separately”; `paripūrṇāḥ` “full”; `viparyāsātikrānto` “having overcome distortion”; `anuttarāṃ` “unrivalled”. Still “characterized”.

### 2c. The 3 slot tokens (not counted)

`tadrūpam` “is thus shaped” (the copula again: `tadrūpa` is no particle, so N23 does not reach it); `cittāvaraṇana` “mind-obscuration”, `astitvāt` “from the non-existence” (the right sense this time, by the model's reading of the sentence against the candidate `astitva`: it was “from the reality of” in iteration 7 on the same prompt).

## 3. REFERENCE ERRORS

None found. The question of wording stands (“gone one” against “gone”). For `amithyatvāt` the reference's 🔽(tva)🆎(na+mithyā) follows the author's convention for `aprāptitva`; the author's own token for the other edition's `amithyātvāt` is 🔽(tva)🆎(na+mithyātva), with the abstract as the member. The two are the same analysis written two ways; whichever the author rules, the lexicon should write -tva once.

## 4. ANSWERS TO THE COORDINATOR'S QUESTIONS

**1. Line 2.** PARSE 1: `amithyatvāt`, a new word, offered masculine first where the neuter is candidate 2. It is the lexicon's, and change 19 (a negated abstract in -tva or -tā takes the abstract's gender) is the right general rule: it is needed, and with it PARSE is 0 on this text. `satyam`, the other new word, is right. The model's number named another candidate for 6 words (`ārya`, `pañca`, `yat`, `sā`, `yā`, `satyam`) and was right against candidate 1 for none; one of the six (`satyam` as the adverb "truly") is a defensible reading that the author's token does not take. Eight runs: the model has bettered the lexicon's first candidate twice in about seventy departures.

**2. Glosses.** GLOSS 6, CONV 0 (i4: 8, 0; i6: 12, 0; i7: 8, 1).

- **`eva`:** “indeed” in both places. The model wrote it itself, so this run shows N24 (the particle's sense alone in the list) at work, or chance; N23 (the checker's replacement) had nothing to replace and is untested by a real case here.
- **`yāvat`:** “as far as” twice, as in iteration 7: N21 and N24 hold.
- **The misspelling:** the model wrote “apperceptions” correctly this time, so N27 is also untested by a real case in this run.
- **Change 18, `tryadhva`:** the members are now the reference's (line 2 better), but line 3 is still wrong (“the three spheres”). The meaning shown for `adhvan` now contains "time", and the model does not take it; the meaning shown for `tri` is the dictionary's paradigm ("tri trayas nom. acc. tisras trīṇi [trī"), not "three".
- **Change 17, `satyam` + `amithyatvāt`:** both glosses right (“truth”, “from the absence of falsehood”); the unit 9.1 now says what the text says.
- **What moved between iteration 7 and this run on the same prompt for the word (the unstable glosses):** `caryāṃ`, `vyavalokayati`, `pṛthak`/`pṛthag` (“separate”/“separately”, alternating in every run), `paripūrṇāḥ` (“complete”/“full”), `viparyāsātikrānto`, `anuttarāṃ`, the wording of `…mārgā`, the slot `astitvāt` (“from the reality of” against “from the non-existence”: opposite senses), the spelling of "apperception", and the model's numbers for `yat`, `sā`, `yā`, `…sūtraṃ`. All but `astitvāt` move between acceptable wordings; `astitvāt` moves between right and wrong, because the cut is wrong and the model is guessing against its candidate.
- **What has not moved in eight runs (the stable errors):** `aniruddhā` “unobstructed”; `cittāvaraṇaḥ` (a calque); `pārasaṃgate` glossed as `pāragate`; `tryadhva…` (never "times"); and, in seven runs of eight, the sixth member of `rūpaśabda…dharmāḥ` and the four-membered list of `…mārgā` (both right once, with thinking).

**3. The slots, and what is left of change 6.**

- Still slots (3 tokens): `tadrūpam`; `cittāvaraṇana` + `astitvāt`.
- Left, most valuable first, with the general change for each:
  1. **`cittāvaraṇa` + `nāstitva`** (line 3 of 8.2 flips between the text's sense and its opposite). Among the cuts of one written word, one that keeps it a single compound of dictionary headwords joined by a regular vowel junction outranks one that ends a word inside it and leaves members that are rare lexicographers' words (`avara` "a high number", `nanā`); and a written word ending in -tvāt or -tayā is first tried as one abstract of the whole compound.
  2. **`tadrūpam`** (line 3 of 4.3 hides "that is form" and draws a copula). Offer the pronoun + word reading beside a dictionary compound whose first member is a pronoun stem, and put it first when a relative pronoun precedes in the unit or the second part also stands free there.
  3. **`aniruddha`'s meaning** (wrong in all eight runs): for a reading analysed as na + participle, show "not" + the participle's own first sense, not the entry of a lexicalised adjective.
  4. **The meaning of a numeral member** (`tri`: show "three"), and for `adhvan` put the short sense first: with these `tryadhva…` has what it needs; if it is still "spheres", it is the model's.
  5. **-tva written once:** an abstract in -tva or -tā shows 🔽(tva) and its base as stem or member (`prāpti`; `na + mithyā` or `na + mithyātva` as the author rules), never -tva inside a member's stem as well. Two words now (`prāptitvam`, `amithyatvāt`). Symbols only.
  6. **🔽(ta) on a participle of a prefixed root** entered as an adjective (`paripūrṇa`, `abhisaṃbuddha`), and the stem in the text's nasal spelling. Symbols only.
  7. **For the author's ruling:** 🔽(ta) on a compound ending in a participle (now 4 words here: `viparyāsātikrānto`, `tryadhvavyavasthitāḥ`, `pārasaṃgate`, and by the same rule the reference's own tokens); `niṣṭha` or `niṣṭhā`.

## 5. CHANGES

### New in this iteration

**N29. A numeral member shows its number.** `tri` is shown as "tri trayas nom. acc. tisras trīṇi [trī"; a numeral stem (eka, dvi, tri, catur, pañcan … and their compound forms) should show the English numeral as its meaning. Other texts: `caturāryasatya`, `pañcaskandha`, `dvādaśāṅga`. Risk: none.

**N30. Under the strict policy, a gloss written for another word is not kept: confirm and record it.** `satyam`: the model's number named the adverb and its gloss was “thus”; the record has “truth”. That is the right outcome; the report should count such words (the model's number named another word, so its gloss was replaced by the first candidate's sense), since they are the places where line 3 is the lexicon's and not the model's. For `yat`, `sā`, `yā` the model's gloss fitted candidate 1 and was kept, rightly. I could not see from the files which rule replaced the one and kept the others; worth a test.

**Change 19 (already made): needed.** It mends this run's one PARSE error.

### Earlier changes after this run

- **N23, N27:** made; neither met a real case in this run (the model wrote “indeed” and “apperceptions” itself). Their tests stand in for evidence until a run needs them.
- **N24:** made; the prompt is 850 tokens shorter and `eva`, `yāvat`, `na` are all right. Keep.
- **Changes 17 and 18:** made; one slot mended into two right glosses, one word's members right.
- **N25 (a list with fewer items than members asked again) and N26 (two different words with one gloss asked again):** not made; they are now the only general changes aimed at two of the six GLOSS errors (`…dharmāḥ`, `pārasaṃgate`), both stable. Their gain is uncertain (the model must still answer rightly); N25 could also catch `…mārgā` only if "of dissatisfaction" is counted as an item, which it should not be.
- **N28 (drop `form` and `parse` under the strict policy):** not made; unchanged in value. This run adds one argument for it: three of the six numbers that differed were the same homonym mistake as in iteration 6, made because the model matches its own form string to the list.
- **Change 6:** items 1 to 4 above are what still touches meaning.
- **Thinking:** unchanged (off).

Order I would take: change 19 (done); change 6 items 1, 2, 3 and N29 (they touch what Stage 3 reads); then the two runs with other seeds; N25 and N26 only if those runs show the two errors are as stable as they look; items 5 and 6 (symbols) and N28 at leisure.

## 6. MODEL NOTES

- JSON valid, one call, `finish: stop`, 8,444 output tokens, 228 s; every entry echoes its listed word; nothing asked again.
- Its number differed from candidate 1 for 6 words and was right for none; the three pronouns went to the same homonyms as in iteration 6.
- With the particle's sense alone in the list it wrote “indeed” for `eva` both times.
- Wording drifts between runs on an unchanged prompt for about ten words, nearly always between acceptable glosses; the one drift between right and wrong is on a word the lexicon cut wrongly.
- It writes "mantra" inside compounds in every run; the checker mends it.
- The stable errors are four words in all eight runs and two more in seven of eight (answer 2).
- With the cut right (`satyam`, `amithyatvāt`, `cakṣurdhātuḥ`, `jarāmaraṇakṣayo`), its glosses for the new words have been right at the first asking.

## 7. STOP?

**No, by the rule you set (a word remains that a general change could fix), but only in the lexicon.**

- **Still within reach of a general change:** the PARSE error (change 19, made); `aniruddhā` (the meaning shown); `tryadhva…` (N29, perhaps); the 3 slot tokens (`cittāvaraṇa` + `nāstitva`, `tadrūpam`); the symbols of 6 words (-tva written once, 🔽(ta) on two participles, one stem's spelling). In the code, uncertainly: `…dharmāḥ` (N25), `pārasaṃgate` (N26). In the prompt: nothing.
- **Beyond a general change:** the model's limit (`cittāvaraṇaḥ`; the four-membered list of `…mārgā`; probably `pārasaṃgate` and the sixth member of 6.3.5; the drift of wording between runs); the author's rulings (the strict parse policy; 🔽(ta) on a compound ending in a participle; `niṣṭha`/`niṣṭhā`; how -tva is written for a negated abstract; `ārya` and `avalokiteśvara` as 🚹⨀①); the reference (no error found; “gone one” against “gone”).

**Is this output ready to be frozen as Stage 3's input?** Not this run, but the next one could be. I would freeze after:
1. change 19 and the two lexicon changes that alter what Stage 3 reads in units 4.3 and 8.2 (`tadrūpam`, `cittāvaraṇa` + `nāstitva`), and `aniruddha`'s meaning for 6.1: these are the only places where line 3 misleads rather than merely differs. If they are not made first, mark those three words in the frozen file as unreliable;
2. your two runs on the final code with other seeds: freeze the run whose only errors are the stable ones, and keep the list of words whose gloss moved, so that Stage 3's loop does not chase them.

Nothing else needs measuring for this model. For the final run's model (plan J1), one Stage 2 run with its numbers recorded will show whether the strict policy should stand for it too.
