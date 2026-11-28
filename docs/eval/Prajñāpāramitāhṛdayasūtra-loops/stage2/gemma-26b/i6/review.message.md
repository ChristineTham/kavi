[The final message of the Stage 2 iteration 6 review (the same reviewer as iterations 1 to 5, fable, effort default, resumed by message), saved as delivered. It is model output, not the author's word. The full report is `review.md` in this folder.]

Iteration 6 review written to /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-loops/stage2/gemma-26b/i6/review.md (nothing else changed, no model run).

`VERDICT:` 139 model words (reference 140); 135 graded, 4 lexicon slot tokens set aside. Model errors: PARSE 3 (i4: 17, i5: 17; i1 to i3: 14, 16, 18), GLOSS 12 (i4: 8, i5: 8; 25, 10, 13), CONV 0 (0, 0; 5, 1, 4); 15 distinct words (i4: 22, i5: 23). LEXICON 11 = 4 slots + 7 words (i4, i5: 7 + 6). Reference errors found: 0. Agreement with the reference: symbols 125/135 = 92.6% (i4, i5: 83.2%); meaning 123/135 = 91.1% (i4, i5: 93.9%).

**Word rates**
- PARSE 3/135 = 2.2%: `yat`, `sā`, `yā` in 4.3. All three are new, and were right in every earlier run.
- Every PARSE error of i4 and i5 is mended: `ārya`, `pañca`, the six predicates of 6.1 and `paripūrṇāḥ`, `…mārgā`, `ukto`, `samyaksaṃbodhim`, the four words of the mantra, `…sūtraṃ`, `samāptam`.
- GLOSS 12/135 = 8.9%:
  - a compound's members unrelated or misrelated (5): `vidyākṣayo`, `avidyākṣayo`, `jarāmaraṇakṣayo`, `sarvaduḥkhapraśamanaḥ`, `…mārgā`;
  - a wrong sense from the meaning shown (4): `aniruddhā`, `yāvat` twice, `tryadhva…`;
  - a member or prefix lost (2): `…dharmāḥ`, `pārasaṃgate`;
  - one calque: `cittāvaraṇaḥ`.
- Against i4: `eva` is mended in both places; the four compounds are worse; `yāvat` is worse ("as long as" for "until").
- CONV 0. The model wrote "mantra" five times; the checker mended all five.
- Symbols right where a right candidate exists: 125/128 = 97.7%. Both lines right: 115/135 = 85.2% (i4: 80.2%).
- LEXICON words outside the slots (7): `paripūrṇāḥ`, `abhisaṃbuddhāḥ`, `viparyāsātikrānto`, `tryadhvavyavasthitāḥ`, `pārasaṃgate`, `niṣṭhanirvāṇaḥ`, `prāptitvam`. `pārasaṃgate` is new to the list only because its reading is now right.
- One call, 236 s, nothing asked again.

**1. Line 2.** PARSE 3.
- The lexicon's first candidate is wrong for none. For every graded word whose right reading the lexicon offers (128 of 135), that reading is now candidate 1, as I counted in iteration 4 it would be.
- The model's number named another word 4 times and was honoured: 3 wrong, 1 without effect.
  - `yat`, `sā`, `yā` were exchanged for a rare homonym further down the list (a participle `yat`, a dictionary's `sā`, `yā` "going; a car").
  - `atrasto` #2 is the same word under another headword, a twin the merge missed.
- It named another form of the same word 3 times and the first was kept: `ārya` vocative, `pañca` accusative, `…sūtraṃ` accusative. All three were rightly kept.
- So the model's number was never right against candidate 1 in this run.
- Why the three pronouns: the model wrote "neuter, nominative, singular" without "pronoun, 3rd person", and rule 1 asks for "the candidate that has exactly that form". The first exact match is the homonym. It followed the rule to the letter.
- Nothing is left in the lexicon's order. What is left is the policy's edge (N18) and the wording of a pronoun's description (N19).

**2. Glosses.** GLOSS 8 → 8 → 12; CONV 0 throughout.
- `eva` is mended ("indeed" twice) and the slot `tadrūpam` has no copula. The particle's own meaning and the indeclinable sentence worked.
- The compounds went backwards by 4 words: Sanskrit order with nothing relating the members ("knowledge exhaustion", "the all-dissatisfaction pacifier"), where i4 had "exhaustion of knowledge". `…mārgā` is garbled in a new way ("dissatisfaction origin and cessation paths").
- Part of the cause is my own N15. I4's rule 2 commanded "with the word that relates them"; this run's only permits it ("are part of its gloss"). The hyphen ban is obeyed to the letter: the same strings appear without hyphens.
- The other part is the model's instability without thinking: i5 had the same four faults under i4's wording.
- `yāvat` is wrong twice ("as long as"): once newly graded, once a slip back. Its meaning shown is still Edgerton's exclamatory sense.
- The script's 71 against 48 is wording, not error: about twenty `na` are "not" where the reference has "no", and "gone" stands where the reference has "gone one". The errors are the 12.

**3. Slots, and what is left of change 6.**
- Now graded: `ihaṃ`; `cakṣurdhātuḥ`, `yāvat`, `na` (from `cakṣurdhāturyāvanna`). `śca` is gone. That is 6 of the original 10 slot tokens mended.
- Still slots: `tadrūpam`; `cittāvaraṇana` + `astitvāt`; `satyamamithyatvāt`.
- Left of change 6, most valuable first:
  1. The chain `cittāvaraṇa` + `nāstitva`. The record says "from the existence", the opposite of the text.
  2. `tadrūpam` offered both ways (`tat` + `rūpam`).
  3. `satyam` + `amithyatvāt`.
  4. The meanings shown: `yāvat`, `aniruddha` (the negated member's sense), `tryadhva` (expanded, or "the three times"), `abhisaṃbuddha`. These are 4 of the 12 GLOSS errors.
  5. 🔽(ta) added on participles of prefixed roots and not written on compounds ending in a participle. Symbols only, 5 words.
  6. Stems shown: `prāptitva` as `prāpti`, `abhisambuddha` in the text's spelling, `niṣṭha`/`niṣṭhā`.

**CHANGES (new only)**
- **N18, the policy's edge (3 PARSE).** Where candidate 1 is a pronoun or particle of the language's closed list, the model's number does not replace it by another word. Other texts: `te`, `sa`, `tat`, `ye`, `yaḥ`. Risk: a real homonym of a pronoun form, which is unlikely.
- **N19, a pronoun candidate's description begins with the words the model writes.** Use "yad (neuter, nominative, singular; relative pronoun)", so its exact match is candidate 1. Change the prompt's wording only, not what the symbol code reads.
- **N20, rule 2: give the compound sentence its command back (4 or 5 GLOSS).** Proposed: "A compound's gloss renders every member, in English order, joined by the word that relates them (of, by, in, and): "lord of men", never "men lord" or "men-lord"; these joining words are part of the gloss." It corrects my N15. One run will not settle it, given the model's instability.
- **N21, `yāvat` in the particle table (2 GLOSS).** Show "up to, as far as; as long as". The order matters: the model chose "as long as" unprompted in four runs.
- **N22, a twin the merge missed.** `atrasto` is offered under headwords `atrasto` and `atrasta`. Merge stems that differ only by a case ending left on one. No effect on this run's symbols.

**Earlier changes after this run**
- N16 (the policy) and the lexicon's order (3(c), N12, N9) are made and are the largest gain of the loop for line 2 (PARSE 17 to 3). N18 completes them.
- N13 worked. N15's compound sentence is withdrawn for N20.
- N14 no longer arises here.
- N17 is not needed under `lexicon`.
- Thinking stays off. Its one remaining advantage is keeping every member of the longest compounds.
- Order I would take: N18 with N19; N20 and N21; change 6 in the order above; N22.

**MODEL NOTES**
- JSON valid, one call, `finish: stop`, 8,388 output tokens; every entry echoes its listed word.
- Its number was other than 1 for 7 words and right against candidate 1 for none. With the order now right it mostly copies candidate 1's form.
- It obeys rule 1's "exactly that form" literally, which sent three pronouns to a homonym.
- It obeys a ban to the letter, not in spirit: no hyphens, the same strings.
- A particle is glossed rightly once its own meaning is shown first.
- Glossary words are not used inside compounds, nor this time for the simple word; the checker mends them.
- It is unstable between runs without thinking (compound order, `yāvat`).
- Wrong in all six runs: `aniruddhā`, `cittāvaraṇaḥ`, `tryadhva…`, `pārasaṃgate`.

**STOP?** No. Words remain that a general change could fix:
- Line 2: `yat`, `sā`, `yā` (N18, N19).
- Line 3, up to 9 of the 12: the four compounds and perhaps `…mārgā` (N20); `yāvat` twice (N21); `aniruddhā` and `tryadhva…` (the meanings shown).
- The lexicon: the 4 slot tokens, 🔽(ta) on five words, two stems.

What no general change reaches:
- The model's limit with thinking off: `cittāvaraṇaḥ` (a calque in every run); `pārasaṃgate` glossed as `pāragate`; the sixth member of `rūpaśabdagandharasaspraṣṭavyadharmāḥ` (kept only when thinking); run-to-run instability of compound glosses.
- The author's rulings: the parse policy itself, which changes "Stage 2's model chooses the parse"; `niṣṭha` or `niṣṭhā`; whether a compound ending in a participle carries 🔽(ta); `ārya` and `avalokiteśvara` shown as 🚹⨀①.
- The reference: nothing wrong found in six iterations. One question of wording remains ("gone one" against the author's "gone").
