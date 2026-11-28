[The final message of the Stage 2 iteration 12 review (the same reviewer as iterations 1 to 10, fable, effort default, resumed by message), saved as delivered. It is model output, not the author's word. The full report is `review.md` in this folder.]

Iteration 12 review written to /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-loops/stage2/gemma-26b/i12/review.md (nothing else changed, no model run; iterations 9 and 11 not reviewed).

`VERDICT:` 140 model words (reference 140); 137 graded, 3 lexicon slot tokens set aside (`tadrūpam`; `cittāvaraṇana` + `astitvāt`). Errors: PARSE 0 (i10: 0, i8: 1), GLOSS 7 (i10: 9, i8: 6), CONV 0 (i10: 0, i8: 0); 7 distinct words (i10: 9, i8: 7). LEXICON 11 = 3 slots + 8 words, as in i8 and i10. Reference errors found: 0. Agreement with the reference: symbols 129/137 = 94.2% (i10, i8: 94.2%); meaning 130/137 = 94.9% (i10: 93.4%, i8: 95.6%).

**A finding that bears on the freeze.** The main call's prompt is byte for byte iteration 10's, but its reply is not. Apart from the three glosses the compound call changed, thirteen main-call glosses differ, and the model's number differs from candidate 1 for 7 words where it was 14. So a temperature-0 call did not repeat on this host. Freeze this run's file itself, not a re-run of its command.

**Word rates**
- PARSE 0/137. Symbols are right for all 129 words whose reading the lexicon offers.
- GLOSS 7/137 = 5.1%:
  - members in Sanskrit order or misrelated (3): `śūnyatālakṣaṇā` ("of emptiness characteristic"), `…mārgā` ("dissatisfaction origin and cessation paths"), `cittāvaraṇaḥ` ("mind-obscured");
  - a member or prefix lost (2): `…dharmāḥ` (five of six), `pārasaṃgate` (same gloss as `pāragate`);
  - a wrong sense: `aniruddhā` "unobstructed";
  - a stray preposition: `atrasto` "not afraid of" (new).
- CONV 0. The checker has "incantation" for the model's "mantra".
- LEXICON words outside the slots (8), unchanged: `paripūrṇāḥ`, `abhisaṃbuddhāḥ`, `prāptitvam`, `amithyatvāt`, `viparyāsātikrānto`, `tryadhvavyavasthitāḥ`, `pārasaṃgate`, `niṣṭhanirvāṇaḥ`.
- Slot glosses: `tadrūpam` "thus shaped"; `astitvāt` "from the reality of", the opposite of the text.
- Both lines right: 123/137 = 89.8% (i10: 88.3%, i8: 91.2%).
- Two calls, 289 s.

**1. Counts and movement.** PARSE 0 (i8: 1, i10: 0); GLOSS 7 (6, 9); CONV 0 (0, 0).
- Moved out between i10 and i12 (4):
  - `vidyākṣayo`, `avidyākṣayo`, `jarāmaraṇakṣayo`, by the compound call. The third is the reference's own gloss for the first time.
  - `sarvaduḥkhapraśamanaḥ`, by the main call's own drift.
- Moved in (2): `…mārgā` (acceptable in i10, garbled here) and `atrasto`. Both came from the main call on an unchanged prompt.
- Stable (4), wrong in every run without thinking: `aniruddhā`, `cittāvaraṇaḥ`, `pārasaṃgate`, the sixth member of `…dharmāḥ`.
- `śūnyatālakṣaṇā` is wrong in both runs on this prompt and right in every run before.
- The model's number named another candidate for 7 words and was wrong against candidate 1 in all 7: `ārya`, `pañca`, `yat`, `sā`, `yā`, `satyam`, `…sūtraṃ`.

**2. The compound call.** It did what I meant and changed nothing it should not have.
- Asked 5, changed 3, all three to the reference's glosses.
- The two it left were rightly left:
  - `viparyāsātikrānto` "surpassing distortion": the last word is the object, and the model gave it again unchanged.
  - `mahāvidyāmantro`: the answer differed only by the article and had no relating word, so the first gloss stood.
- It took 3.0 s. The instruction was obeyed wherever it applied; iteration 11's permission to leave a gloss alone was taken nine times of nine. The short call is obeyed when it tells, not when it allows.
- It did not reach `śūnyatālakṣaṇā`, `…mārgā` or `cittāvaraṇaḥ`.
- `śūnyatālakṣaṇā` is within reach of a general change to the selection, not the prompt. A gloss that begins with a relating word has it before the wrong member. Add "or the gloss begins with of, by, in, for, from, with" for a token in the nominative, accusative or vocative, so a case's own preposition is not flagged.
- `…mārgā` is the other class: a compound of three or more members whose gloss has no comma, asked again as a list.

**3. Ready to freeze? Yes.** Mark `aniruddhā`, `tadrūpam`, the `cittāvaraṇa` chain with `astitvāt`, and `pārasaṃgate` as unreliable, and add three notes for Stage 3's reader:
- 8.2.3 `atrasto`: read "not afraid"; the "of" belongs to nothing.
- 7.1.15 `…mārgā`: four things in a list.
- 6.3.5: a sixth member, "phenomena", is missing.

Line 2 will not mislead Stage 3: it is right wherever the lexicon has the reading, and the 8 other words differ in notation only. Line 3 is right or acceptable for 130 of 137 words, and the seven others are named. Freeze `i12/run/stage2.json` as it stands.

**CHANGES (new only)**
- **N34: a non-thinking call did not repeat on this host.**
  - A frozen stage file is the kept file, never a command to re-run.
  - A `--no-cache` re-run is a new sample.
  - One run each cannot separate a prompt wording's effect from this noise. Some of what iterations 4 to 10 read as "sensitivity to a few characters" may be it, and I read it that way too. Use two runs each at the least.
  - Worth one check that the request really carries temperature 0 and a fixed seed.
- **N35: widen the compound call's selection (2 GLOSS).**
  - (a) A gloss that begins with a relating word, for a nominative, accusative or vocative token (`śūnyatālakṣaṇā`).
  - (b) A compound of three or more members whose gloss has no comma, asked as a list (`…mārgā`).
  - Both are questions; the first gloss stands unless the answer differs and passes the test.
- **N36: a nominal's gloss that ends in a preposition (1 GLOSS).** Strip it where the case does not call for it, or put the word in the short call. This covers `atrasto` "not afraid of" and iteration 1's `namaḥ` "salutation to". Leave verbs alone ("looks closely at").

**Earlier changes after this run**
- N31: made; 3 of 3 where it applied, nothing harmed. Keep, with N35.
- N32 (a list short of its members; two words with one gloss): not made. `…dharmāḥ` and `pārasaṃgate` are still the two stable errors a question could reach.
- N33 (unreliable words marked by rule): not made; still the general form of the hand-marking.
- N28: unchanged; its measuring run must now be two runs.
- Rule 2's wording: leave as it is. N34 weakens what iterations 6 to 10 seemed to show about it.
- Change 6 is the lexicon work of the next text.
- Thinking stays off.

**MODEL NOTES**
- Both calls valid JSON, `finish: stop`; every entry echoes its listed word.
- The same prompt gave a different reply from iteration 10's.
- Its number differed from candidate 1 for 7 words and was right for none.
- In the short call it did exactly what it was told for the three glosses the instruction fitted and left the two others alone.
- It still writes "mantra" for "incantation"; the checker mends it.
- Stable errors without thinking: `aniruddhā`, `cittāvaraṇaḥ`, `pārasaṃgate`, the sixth member of 6.3.5.

**STOP?** Yes for this file: freeze it.

What a general change could still fix:
- In the code: `śūnyatālakṣaṇā` and `…mārgā` (N35), `atrasto` (N36), perhaps `…dharmāḥ` and `pārasaṃgate` (N32).
- In the lexicon:
  - `aniruddhā` (the meaning of a negated participle);
  - the 3 slot tokens;
  - the symbols of `paripūrṇāḥ`, `abhisaṃbuddhāḥ`, `prāptitvam`, and `amithyatvāt` once -tva is ruled.
- In the prompt: nothing.

What no general change reaches:
- The model's limit: `cittāvaraṇaḥ`, a calque in every run.
- The host's noise: which acceptable wording a gloss takes, and now and then whether a compound comes out in order. The short call is the guard.
- The author's rulings:
  - the strict parse policy;
  - 🔽(ta) on a compound ending in a participle;
  - `niṣṭha` or `niṣṭhā`;
  - -tva in a negated abstract;
  - `ārya` and `avalokiteśvara` as 🚹⨀①.
- The reference: no error found in ten reviewed iterations; only the wording "gone one".
