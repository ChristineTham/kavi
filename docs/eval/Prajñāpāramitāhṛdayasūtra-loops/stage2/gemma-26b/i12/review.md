# Stage 2 review: Prajñāpāramitāhṛdayasūtra, gemma4:26b-mlx, iteration 12 (thinking off, strict `lexicon` policy; S10: the compound call). The file to be frozen as Stage 3's input

Reviewed: `i12/run/report.md`, `i12/run/stage2.json`, `i12/run/calls.jsonl` (both calls as written), `i12/prompt.txt` (byte for byte `i10/prompt.txt`), `i12/disagreements.md`, against the reference, the author's interlinear and the nine earlier reviews (iterations 9 and 11 were not reviewed). Counting as in iterations 8 and 10: 137 words graded, 3 slot tokens set aside (`tadrūpam`; `cittāvaraṇana` + `astitvāt`). Nothing was changed but this file; no model was run.

## 1. VERDICT

`VERDICT:` 140 model words (reference 140); 137 graded, 3 lexicon slot tokens set aside. Errors: **PARSE 0** (i10: 0, i8: 1), **GLOSS 7** (i10: 9, i8: 6), **CONV 0** (i10: 0, i8: 0); 7 distinct words (i10: 9, i8: 7). **LEXICON 11** (3 slots + 8 words, as in iterations 8 and 10). **Reference errors found: 0.** Agreement with the reference on the graded words: **symbols 129/137 = 94.2%** (i10: 94.2%, i8: 94.2%); **meaning 130/137 = 94.9%** (i10: 93.4%, i8: 95.6%); both right 123/137 = 89.8% (i10: 88.3%, i8: 91.2%).

| | i8 | i10 | i12 |
| --- | --- | --- | --- |
| PARSE | 1 | 0 | 0 |
| GLOSS | 6 | 9 | 7 |
| CONV | 0 | 0 | 0 |
| LEXICON (slots + words) | 3 + 8 | 3 + 8 | 3 + 8 |
| symbols right | 94.2% | 94.2% | 94.2% |
| symbols right, of the words with a right candidate | 129/130 | 129/129 | 129/129 |
| meaning right | 95.6% | 93.4% | 94.9% |
| both lines right | 91.2% | 88.3% | 89.8% |
| calls / seconds | 1 / 228 | 1 / 244 | 2 / 289 |

**A finding that bears on the freeze:** the main call's prompt is byte for byte iteration 10's, and its reply is not iteration 10's. Apart from the three glosses the compound call changed, thirteen glosses of the main call differ (among them `sarvaduḥkhapraśamanaḥ`, right here and in Sanskrit order in iteration 10; `…mārgā`, acceptable there and garbled here; `atrasto`), and the model's number differs from candidate 1 for 7 words where it was 14. So a call at temperature 0 is not reproducible on this host: the same prompt gave two answers. The file frozen must be this run's file itself, not a re-run of its command.

## 2. DISAGREEMENTS

### 2a. Line 2

**PARSE 0.** Every graded word is the SAME as in iteration 10 (right); against iteration 8, `amithyatvāt` is BETTER (the neuter).

The 8 LEXICON words (no candidate has the reference's symbols), SAME as iterations 8 and 10: `paripūrṇāḥ` and `abhisaṃbuddhāḥ` (no participle mark), `prāptitvam` and `amithyatvāt` (-tva not written as the affix on the base), `viparyāsātikrānto`, `tryadhvavyavasthitāḥ`, `pārasaṃgate` (🔽(ta) on a compound: the author's ruling), `niṣṭhanirvāṇaḥ` (niṣṭha for niṣṭhā: the author's ruling).

The model's number named another candidate for 7 words, all kept at candidate 1, and it was wrong against candidate 1 in all 7: `ārya` (vocative), `pañca` (#5, the singular of pañca "spread out"), `yat`, `sā`, `yā` (the homonyms), `satyam` (the adverb; its gloss “thus” replaced by “truth”), `…sūtraṃ` in 10.1 (accusative). The six predicates of 6.1, feminine in iteration 10, are number 1 here on the same prompt.

### 2b. Line 3: every word with a GLOSS or CONV error in iterations 8, 10 or 12

| unit.word | surface | i8 | i10 | i12 | reference | verdict (i12) | kind | vs i8 / i10 | how |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 6.1.4 | śūnyatālakṣaṇā | “characterized by emptiness” | “of emptiness characteristic” | “of emptiness characteristic” | “having emptiness as characteristic” | MODEL WRONG | GLOSS (f) | WORSE / SAME | main call; not asked again |
| 6.1.6 | aniruddhā | “unobstructed” | the same | the same | “unceased” | MODEL WRONG | GLOSS (b) | SAME / SAME (every run) | the meaning shown |
| 6.3.5 | rūpaśabdagandharasaspraṣṭavyadharmāḥ | five of six | five of six | “forms, sounds, smells, tastes, and touches” | six | MODEL WRONG | GLOSS (d) | SAME / SAME | |
| 7.1.6 | vidyākṣayo | right | “knowledge exhaustion” | “exhaustion of knowledge” | the same | agree | - | SAME / BETTER | the compound call |
| 7.1.8 | avidyākṣayo | right | “ignorance exhaustion” | “exhaustion of ignorance” | the same | agree | - | SAME / BETTER | the compound call |
| 7.1.13 | jarāmaraṇakṣayo | “cessation of ageing and death” | “ageing and death exhaustion” | “exhaustion of ageing and death” | the same | agree | - | BETTER (the reference's gloss, for the first time) / BETTER | the compound call |
| 7.1.15 | duḥkhasamudayanirodhamārgā | three things “of dissatisfaction” | “dissatisfaction origin cessation and path” | “dissatisfaction origin and cessation paths” | “dissatisfaction, origin, cessation and path” | MODEL WRONG | GLOSS (f) | SAME in count / WORSE | main call, on the same prompt as iteration 10; not asked again |
| 8.1.5 | cittāvaraṇaḥ | “mind-obscured” | the same | the same | “having obstruction of mind” | MODEL WRONG | GLOSS (f) | SAME / SAME (every run) | not asked again (a hyphenated word, not a noun of action) |
| 8.2.3 | atrasto | “unafraid” | “fearless” | “not afraid of” | “unafraid” | MODEL WRONG (new, slight) | GLOSS (c) | WORSE / WORSE | main call: a preposition that belongs to nothing; it invites "not afraid of distortion" in the next word |
| 8.3.1 | tryadhvavyavasthitāḥ | “… three spheres” | “… the three times” | “established in the three spheres of time” | “abiding in three times” | BOTH ACCEPTABLE | - | BETTER / SAME | |
| 9.1.7 | sarvaduḥkhapraśamanaḥ | right | “the all-dissatisfaction pacifier” | “the pacifier of all dissatisfaction” | “allaying all dissatisfaction” | BOTH ACCEPTABLE | - | SAME / BETTER | main call (it was not among the five asked) |
| 9.2.5 | pārasaṃgate | = `pāragate`'s | the same | “gone to the far shore”, = `pāragate`'s | “one gone completely beyond” | MODEL WRONG | GLOSS (d) | SAME / SAME (every run) | |

GLOSS 7: `śūnyatālakṣaṇā`, `aniruddhā`, `…dharmāḥ`, `…mārgā`, `cittāvaraṇaḥ`, `atrasto`, `pārasaṃgate`. CONV 0 (the checker has “incantation” for the model's "mantra").

Every other graded gloss is right or acceptable, as in iteration 10; those that moved in wording only: `pṛthak`, `pṛthag` “separately”; `amalā` “spotless”; `samyaksaṃbodhim` “perfect awakening”; `anuttaramantro` “the unrivalled incantation”; the serial comma back in three lists. `eva` “indeed” ×2, `yāvat` “as far as” ×2, `satyam` “truth”, `amithyatvāt` unchanged.

### 2c. The 3 slot tokens (not counted)

`tadrūpam` “thus shaped”; `cittāvaraṇana` “mind-obscuration”; `astitvāt` “from the reality of” (the opposite of the text, as in iterations 7 and 10; right once, in 8).

## 3. REFERENCE ERRORS

None found in ten reviewed iterations. The two open questions are of form, for the author: “gone one” against “gone” for the mantra's vocatives, and 🔽(tva)🆎(na+mithyā) against the author's own 🔽(tva)🆎(na+mithyātva).

## 4. ANSWERS TO THE COORDINATOR'S QUESTIONS

**1. Counts and movement.** PARSE 0 (i8: 1; i10: 0), GLOSS 7 (6; 9), CONV 0 (0; 0).

- Kinds now: members in Sanskrit order or misrelated (3: `śūnyatālakṣaṇā`, `…mārgā`, `cittāvaraṇaḥ`), a member or prefix lost (2: `…dharmāḥ`, `pārasaṃgate`), a wrong sense (1: `aniruddhā`), a stray preposition (1: `atrasto`).
- **Moved out between iterations 10 and 12 (4):** `vidyākṣayo`, `avidyākṣayo`, `jarāmaraṇakṣayo` by the compound call; `sarvaduḥkhapraśamanaḥ` by the main call's own drift.
- **Moved in (2):** `…mārgā` (acceptable in iteration 10, garbled here) and `atrasto` (“not afraid of”), both by the main call's drift on an unchanged prompt.
- **Stable (4), wrong in every run without thinking:** `aniruddhā`, `cittāvaraṇaḥ`, `pārasaṃgate`, the sixth member of `…dharmāḥ`. `śūnyatālakṣaṇā` has been wrong in the two runs on this prompt and right in every run before.

**2. The compound call.** It did what I meant, and it changed nothing it should not have.

- Asked 5, changed 3, all three to the reference's own glosses (“exhaustion of knowledge”, “exhaustion of ignorance”, “exhaustion of ageing and death”); the third had never been the reference's gloss before.
- The two it asked and did not change were rightly left: `viparyāsātikrānto` “surpassing distortion” (the last word is the object, and the model gave the gloss again unchanged); `mahāvidyāmantro` (the answer differed only by the article and carried no relating word, so the first gloss stood).
- 3.0 seconds; the instruction to put the last word first with "of" was obeyed in every case it applied to, where iteration 11's permission to leave a gloss alone was taken nine times of nine. The short call is obeyed when it tells, not when it allows.
- What it did not reach: `śūnyatālakṣaṇā`, `…mārgā`, `cittāvaraṇaḥ`.
- **`śūnyatālakṣaṇā` is within reach of a general change** to the selection, not to the prompt: a compound's gloss that *begins* with a relating word ("of emptiness characteristic", "by X Y") has its relating word, but before the wrong member: it is in Sanskrit order as surely as one with none. Add to the test "or the gloss begins with of, by, in, for, from, with"; and say in the short prompt "or where the gloss begins with the relating word". Risk: a gloss that rightly begins with a preposition because of the word's case (“in the perfection of wisdom”): exclude a token whose case is not nominative, accusative or vocative. `…mārgā` is the other class (N32): a compound of three or more members whose gloss has no comma, asked again as a list.

**3. Ready to freeze? Yes.** With `aniruddhā`, `tadrūpam`, the `cittāvaraṇa` chain with `astitvāt`, and `pārasaṃgate` marked unreliable, and three notes added for Stage 3's reader:

- 8.2.3 `atrasto`: the gloss should read "not afraid" (the "of" belongs to nothing);
- 7.1.15 `…mārgā`: four things in a list (the gloss runs them together);
- 6.3.5: the compound has a sixth member, "phenomena".

Line 2 will not mislead Stage 3 anywhere: it is right for every word whose reading the lexicon has, and the 8 others differ in notation. Line 3 is right or acceptable for 130 of 137 words, and the seven that are not are named above. Freeze `i12/run/stage2.json` as it stands (this run's file, since the main call does not repeat).

## 5. CHANGES

### New in this iteration

**N34. A non-thinking call is not reproducible on this host: record it and stop relying on it.** Two runs of one prompt (iterations 10 and 12) gave main-call replies that differ in thirteen glosses and seven numbers. Whatever the cause (the MLX build's arithmetic, the server's batching, a changed `num_predict`), the consequences are three: (a) a frozen stage file is the kept file, never a command to be re-run; (b) the cache key is right to store the answer, and a `--no-cache` re-run is a new sample; (c) the comparison of two prompts by one run each cannot separate the prompt's effect from this noise: iterations 4 to 10 read some of it as "sensitivity to a few characters", and I did too. For a change of prompt wording, two runs each are the least that shows anything. Worth one check that the request really carries temperature 0 and a fixed seed.

**N35. The compound call's selection, widened by one clause each way (2 GLOSS).** (a) A gloss that begins with a relating word, for a token in the nominative, accusative or vocative (`śūnyatālakṣaṇā`). (b) A compound of three or more members whose gloss has no comma (`…mārgā`), asked as a list: this is N32's first half. Both are questions; the first gloss stands unless the answer differs and passes the same test.

**N36. A gloss that ends in a preposition (1 GLOSS).** A gloss whose last word is of, to, by, from, in, with, for, on has taken a word from its neighbour or left one hanging: strip it where the token's case does not call for it, or put it in the short call. `atrasto` “not afraid of”; iteration 1's `namaḥ` “salutation to” was the same fault. Risk: none that I can see for a final "of"; a phrasal verb ("looks closely at") is a verb's gloss and should be left: apply to nominals only.

### Earlier changes after this run

- **N31:** made; 3 of 3 where it applied, nothing harmed. Keep, with N35.
- **N32 (a list short of its members; two words with one gloss):** not made; `…dharmāḥ` and `pārasaṃgate` are still the two stable errors a question could reach.
- **N33 (unreliable words marked by rule):** not made; you are marking by hand for this text. Still the general form.
- **N28 (no `form` and `parse` under the strict policy):** unchanged; N34 means its measuring run must be two runs.
- **Rule 2's wording:** N34 weakens what iterations 6 to 10 seemed to show about it (some of the back and forth was the host's noise, not the wording). I would leave the rule as it is, with its examples, and let the short call do the work.
- **Change 6** (the `nāstitva` chain, `tadrūpam`, `aniruddha`'s meaning; the participle marks and the writing of -tva): unchanged; the lexicon work of the next text.
- **Thinking:** unchanged (off).

## 6. MODEL NOTES

- Both calls valid JSON, `finish: stop`; every entry echoes its listed word; nothing asked again for a missing word.
- The same prompt gave a different reply from iteration 10's: the drift between runs is in the host or the model's sampling, not only in the prompt.
- Its number differed from candidate 1 for 7 words and was right for none.
- In the short call it did exactly what it was told for the three glosses the instruction fitted and left the two others alone.
- It still writes "mantra" for the glossary's "incantation"; the checker mends it.
- Stable errors without thinking: `aniruddhā`, `cittāvaraṇaḥ`, `pārasaṃgate`, the sixth member of 6.3.5.

## 7. STOP?

**Yes for this file: freeze it.**

What a general change could still fix:
- **In the code:** `śūnyatālakṣaṇā` and `…mārgā` (N35), `atrasto` (N36), perhaps `…dharmāḥ` and `pārasaṃgate` (N32): all by the short call or the checker.
- **In the lexicon:** `aniruddhā` (the meaning of a negated participle); the 3 slot tokens (`tadrūpam`; the `cittāvaraṇa` + `nāstitva` chain); the symbols of `paripūrṇāḥ`, `abhisaṃbuddhāḥ`, `prāptitvam`, `amithyatvāt` once the writing of -tva is ruled.
- **In the prompt:** nothing.

What no general change reaches:
- **The model's limit:** `cittāvaraṇaḥ` (a calque in every run).
- **The host's noise:** which acceptable wording a gloss takes, and now and then whether a compound comes out in order (N34); the short call is the guard.
- **The author's rulings:** the strict parse policy; 🔽(ta) on a compound ending in a participle (3 words); `niṣṭha` or `niṣṭhā`; the writing of -tva in a negated abstract; `ārya` and `avalokiteśvara` as 🚹⨀①.
- **The reference:** no error found; the wording “gone one”.
