# The final run on the default model, read (plan J2; step 3 of the delivery procedure)

Read by me on 2026-11-22. **No reviewer graded this run: every grade of the final run below is my own reading**, made with the standard its reviewer applied to the calibration model's page
(`stage3/gemma-26b/D6/i5/review.md`, section 2); the grades of the calibration model's page are that reviewer's.

What was read: `run/stage1.txt` (qwen's free translation), `run/stage3.txt`, `run/english.md`, `run/interlinear.md` and `run/report.md` (the final run), against the method's reference
(`docs/eval/Prajñāpāramitāhṛdayasūtra-ref/stage3.units21.txt` and `stage2.reference.md`), the author's reference translation (`data/reference_heart_sutra.md`) and the calibration model's page of the
frozen design (`stage3/gemma-26b/D6/i5/run`).

## 1. The question the plan asks, and the answer

Plan J2: "I read the result against the Heart references; if it is worse than gemma's, I report that." Plan section 8: "if qwen is worse, I report it and do not deliver silently."

**The final model's page is not worse than the calibration model's.** By the same count of passing sentences (accurate and comprehensible), of 21:

| | Stage 1 alone | after Stage 3 | sentences that fail |
| :--- | ---: | ---: | :--- |
| `gemma4:26b-mlx`, D6 iteration 5 (its reviewer's grades) | 12 | 17 | 6.1, 8.2, 8.3, 9.1 |
| `qwen3.8:27b-mlx`, the final run (my grades) | 18 | 19 | 8.1, 8.3 |

It is better than gemma's page in 6.1, 8.2 and 9.1, has the same kind of fault in 8.3, and is worse in one sentence, 8.1, where gemma's Stage 3 mended the genitive and qwen's did not. On qwen no sentence is worse after
Stage 3 than in Stage 1, and one is better (3.2).

## 2. Line 4, sentence by sentence

| unit | the final run (where Stage 3 changed Stage 1, both) | my grade (accuracy / comprehensibility) | gemma's page, by its reviewer | note |
| :--- | :--- | :--- | :--- | :--- |
| 0.1, 1.1, 1.2 | The Perfection of Wisdom Heart Sūtra / abbreviated summary | OK / OK, a blemish | OK / OK | "abbreviated summary" for `saṃkṣiptamātṛkā` (the reference: "The Short Recension"; the author's: "Concise Recension"); the source's square brackets are not kept in the English. |
| 2.1 | Homage to the All Knowing. | OK / OK | OK / OK | |
| 3.1 | The noble Avalokiteśvara bodhisattva, practising the profound perfection of wisdom, looked out. | OK / OK, two slips | OK / OK, slips not counted | "looked out" for `vyavalokayati sma` (the reference: "looked closely"; the author's: "looked down"; its own Stage 2: "examines"). "The noble" where the method's reference and gemma's page keep `ārya`; the author's own reference translation has "The noble". Stage 3 proposed `ārya` twice and its judge put it back (not sounder English, the same content). |
| 3.2 | Stage 1: He saw the five collections empty of intrinsic nature. **Stage 3: There are five collections, and he saw them empty of intrinsic nature.** | Stage 1 FAULT / OK; Stage 3 OK / OK | OK / OK (mended the same way) | The nominative `pañca skandhāḥ` with no verb of its own had been made the object; the mend is the reference's reading. |
| 4.1 | Here, Śāriputra, form is emptiness, and indeed emptiness is form. | OK / OK | OK / OK | |
| 4.2 | Emptiness is not separate from form, form is not separate from emptiness. | OK / OK | OK / OK | |
| 4.3 | Whatever form, that is emptiness; whatever emptiness, that is form. | OK / OK, a blemish | OK / OK | No verb in "Whatever form". |
| 5.1 | So too are feeling, apperception, mental construction, and consciousness. | OK / OK | OK / OK | |
| 6.1 | Here, Śāriputra, all dharmas are characterised by emptiness — not arisen, not ceasing, without stain, not pure, not diminished, not complete. | OK / OK | **FAULT** / OK ("unhindered", "pure, not impure") | All six right. Stage 3 proposed "not obstructed" from Stage 2's wrong meaning of `aniruddhā`; the judge refused it (`says=less`). |
| 6.2 | Therefore, Śāriputra, in emptiness there is no form, no feeling, no apperception, no mental construction, no consciousness. | OK / OK | OK / OK | |
| 6.3 | No eye, no ear, no nose, no tongue, no body, no mind; no form, no sound, no smell, no taste, no **tangibles** (Stage 1: no touch), no dharmas. | OK / OK | OK / OK | All twelve. A sentence without a verb, carrying on 6.2's "there is". |
| 6.4 | No eye-component, and so forth up to no mind-component. | OK / OK | OK / OK | |
| 7.1 | No knowledge, no ignorance, no exhaustion of knowledge, no exhaustion of ignorance, and so forth up to no ageing and death, no exhaustion of ageing and death, no dissatisfaction, no origin, no cessation, no path, no knowledge, no attainment. | OK / OK | OK / OK | Every item and the formula at its place. |
| 8.1 | For the bodhisattva, relying on the perfection of wisdom, one abides with no obstruction of mind. | **FAULT** / OK | OK / OK (mended by Stage 3) | The edition prints `cittāvaraṇaḥ` (one whose mind is obstructed) and the genitive `bodhisattvasya`; this sentence says "no obstruction", which is the reading of the other recensions and of the author's own reference translation ("the bodhisattva dwells without mental hindrances"). Graded a fault by the method's reference, which follows the edition's text. Stage 3 gave no edit for it on the frozen code (the genitive's Check line is not shown where a preposition stands before the word); on iteration 4's code it did (`run-attempt5-iteration4-code/`). |
| 8.2 | Because there is no obstruction of mind, he is not afraid, has gone beyond distortion, and attains final extinguishment. | OK / OK | **FAULT / FAULT** | Nearly the author's reference word for word. |
| 8.3 | All Buddhas established in the three vehicles, relying on the perfection of wisdom, have attained unsurpassed perfect awakening. | **FAULT** / OK | **FAULT** / OK ("three realms") | "three vehicles" for `tryadhva`, the three times. Its own Stage 2 has "established in three times"; Stage 3 gave no edit for it in any attempt. |
| 9.1 | Therefore, one should know: the great incantation of the perfection of wisdom, the great knowledge-incantation, the unsurpassed incantation, the incomparable incantation, that pacifies all dissatisfaction, true because it is not false — the incantation spoken in the perfection of wisdom. | OK / OK | **FAULT** / OK ("not from falsehood") | "incomparable" for `asamasama` (the reference: "equal to the unequalled"; the author's: "unequalled"). |
| 9.2 | Namely: `gate` (gone), `gate` (gone), `pāragate` (gone beyond), `pārasaṃgate` (gone completely beyond), `bodhi` (awakening). Hail! | OK / OK | OK / OK | Stage 3's edit pasted Stage 2's wording into the glosses and was put back. |
| 10.1 | Thus the Perfection of Wisdom Heart Sūtra is completed. | OK / OK | OK / OK | |

A stricter reader could fail 3.1 for "looked out" (then 18 of 21, still above gemma's 17) or the title for "abbreviated summary".

## 3. Lines 2 and 3 (the word analysis)

By the comparison script against the reference Stage 2 (`stage2-against-reference.md`; gemma's frozen Stage 2 the same way in `stage2-gemma-frozen-against-reference.md`): 137 of 140 words aligned in both.

| | symbols differ | glosses differ (any difference of wording) |
| :--- | ---: | ---: |
| `gemma4:26b-mlx`, the frozen Stage 2 (its reviewer: PARSE 0, GLOSS 7, CONV 0) | 8 | 68 |
| `qwen3.8:27b-mlx`, the final run | 8 | 59 |

- **Line 2** is the lexicon's first candidate for every word under the parse policy, so it is the same for both models: the eight differences are the same eight words (the participle mark on `paripūrṇāḥ`,
  `viparyāsātikrānto`, `tryadhvavyavasthitāḥ`, `abhisaṃbuddhāḥ`, `pārasaṃgate`; the stems `prāptitva`, `niṣṭha`, `mithyatva`), each one of the rulings still open for the author.
- **Line 3**, by my reading of the 59 rows: most are wording ("not" for "no", "relying on" for "having relied on", "dharmas" for "phenomena"). Wrong in sense: `aniruddhā` "unobstructed" (unceased), `…mārgā`
  "paths of dissatisfaction, origin, cessation" (four things, not paths of three), and the lexicon's wrong cut in 8.2 (`cittāvaraṇana` + `astitvāt` "from existence"): the same three places as in gemma's. Loose:
  `cittāvaraṇaḥ` "obstruction of mind" (a describing compound: "having …"), `satyam` "truth", `amithyatvāt` "from non-falsity", `asamasamamantraḥ` "unequalled incantation", `saṃkṣiptamātṛkā` "abbreviated outline".
  Right where gemma's are wrong or flagged: `tadrūpam` "that form", `atrasto` "fearless", `tryadhvavyavasthitāḥ` "established in three times", the six members of 6.3 with "tangibles".

Not worse than the calibration model's, and line 3 a little better.

## 4. The two pages as files

`run/interlinear.md` (8,878 characters) and `run/english.md` (3,175): the front matter is the source's, the same as on the pages now in `meobtis-en`; one heading; every unit present (21); no placeholder, brace,
mark or unit number left; 27 backtick spans, all closed.

The report's four warnings, none of them a fault of the page: the title's two source words stand in the heading (the title is kept as the source writes it, with the English after it); "particle not rendered: sma"
in 3.1 and 3.2 (both are in the past tense: "looked", "saw"); "particle not rendered: eva" in 5.1 ("So too" renders `evam eva`). The checker's two unresolved notes: `ārya` is not left untranslated in 3.1 (above);
`eva` in 5.1 (the same false alarm).

## 5. What I would check first

1. **8.1**: which reading the page should give: the edition's `cittāvaraṇaḥ` (the reference; gemma's mended sentence: "The mind-obscured one dwells, relying on the bodhisattva's perfection of wisdom") or the other
   recensions' "without obstruction of mind" (this page; the author's own translation).
2. **8.3**: "three vehicles" is wrong (the three times).
3. **3.1**: "looked out", and "The noble" against `ārya`.
4. The title's "abbreviated summary".
5. The form of a term after its first use: the bare Sanskrit word ("in śūnyatā there is no rūpa, no vedanā …"), which also starts a sentence without a capital in 4.2. It is the code's convention, the same as on the
   pages delivered on 2026-11-15; which form holds is the author's ruling.

## 6. Times and tokens of the final run

| stage | seconds | prompt tokens | output tokens (thinking included) | thinking, characters |
| :--- | ---: | ---: | ---: | ---: |
| Stage 1 (one call; attempt 3) | 1,311 | 3,362 | 26,131 | 80,338 |
| Stage 2 (the analysis and the compound call; attempt 4) | 715 | 22,769 | 8,932 | 0 |
| Stage 3, the copy call (attempt 6) | 23 | 1,656 | 583 | 0 |
| Stage 3, two edit calls | 1,907 | 19,529 | 22,919 | 78,991 |
| Stage 3, the judge | 346 | 3,245 | 3,931 | 14,742 |
| **all three stages** | **4,302** | **50,561** | **62,496** | **174,071** |

(On a host loaded by other tools; the three stages come from three attempts, as `commands.sh` and the write-up say.)

## 7. Conclusion

Not worse than the calibration model's page, so the pages are delivered as the plan's J3 says, and the two faults and the open points above are told to the author with them.
