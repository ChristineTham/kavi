[The final message of the Stage 2 iteration 7 review (the same reviewer as iterations 1 to 6, fable, effort default, resumed by message), saved as delivered. It is model output, not the author's word. The full report is `review.md` in this folder.]

Iteration 7 review written to /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-loops/stage2/gemma-26b/i7/review.md (nothing else changed, no model run).

`VERDICT:` 139 model words (reference 140); 135 graded, 4 lexicon slot tokens set aside. Model errors: PARSE 0 (i6: 3; i4, i5: 17), GLOSS 8 (i6: 12; i4, i5: 8), CONV 1 (i4 to i6: 0); 9 distinct words (i6: 15; i4: 22; i5: 23). LEXICON 11 = 4 slots + 7 words, as in i6. Reference errors found: 0. Agreement with the reference: symbols 128/135 = 94.8% (i6: 92.6%; i4, i5: 83.2%); meaning 126/135 = 93.3% (i6: 91.1%; i4, i5: 93.9%).

**Word rates**
- PARSE 0/135. `yat`, `sā`, `yā` are right again; every word mended in i6 stays right.
- Symbols right where a right candidate exists: 128/128.
- GLOSS 8/135 = 5.9%: `eva` "is" (4.1) and "are" (5.1), `aniruddhā`, `…dharmāḥ` (last member dropped), `…mārgā` ("dissatisfaction's origin, cessation, and path"), `cittāvaraṇaḥ`, `tryadhva…`, `pārasaṃgate`.
- CONV 1/135: "appreceptions" inside the gloss of `vedanāsaṃjñāsaṃskāravijñānāni` (new).
- Mended against i6: `vidyākṣayo`, `avidyākṣayo`, `jarāmaraṇakṣayo`, `sarvaduḥkhapraśamanaḥ`, `yāvat` twice.
- Worse against i6: `eva` twice (as in i4), and the misspelling.
- LEXICON words outside the slots (7), unchanged: `paripūrṇāḥ`, `prāptitvam`, `viparyāsātikrānto`, `niṣṭhanirvāṇaḥ`, `tryadhvavyavasthitāḥ`, `abhisaṃbuddhāḥ`, `pārasaṃgate`.
- Both lines right: 121/135 = 89.6% (i6: 85.2%; i4: 80.2%).
- One call, 247 s, nothing asked again.

**1. Line 2.** PARSE 0.
- The lexicon's first candidate is right for all 128 graded words whose right reading it offers.
- The 7 words whose symbols still differ are gaps in the lexicon's analysis, not its order:
  - the participle mark on `paripūrṇa` and `abhisaṃbuddha`;
  - 🔽(ta) on three compounds ending in a participle;
  - `tryadhva` unexpanded;
  - the stems `prāptitva`, `abhisambuddha`, `niṣṭha`.
- The model's number named another candidate for 3 words: `ārya` vocative, `pañca` accusative, `…sūtraṃ` accusative. It was wrong against candidate 1 in all three, the same three guesses as in every run since i4.
- Over the seven runs its own choice was right twice in about sixty departures.

**2. Glosses.** GLOSS 8, CONV 1 (i4: 8, 0; i5: 8, 0; i6: 12, 0).
- N20 mended the four compounds; two are now the reference's own glosses. `…mārgā` is back to i4's near miss.
- N21 mended `yāvat` in both places ("as far as").
- `eva` is not "indeed": it is "is" and "are" again, and the slot `tadrūpam` has its copula back. The prompt for these words is the same as in i6, where they were right, so i6's "indeed" was chance, not the rule working.
- Instability is not the whole of what remains, but nothing is left for the prompt's wording. What a general change would still mend is in code:
  - `eva`: a checker rule (N23), and showing a table particle's own sense alone (N24);
  - "appreceptions": the checker's spelling correction should reach inside a compound's gloss (N27);
  - the dropped member and the repeated gloss: both can be detected and asked again once (N25, N26), with no promise the model then answers rightly.
- The model's own, unmoved in seven runs: `cittāvaraṇaḥ`, and the relation in `…mārgā`.
- The lexicon's: `aniruddhā`, `tryadhva…` (the meanings shown).
- The script's 66 differing glosses are wording (about twenty "not" for "no", "gone" for "gone one", articles).

**3. Slots, and what is left of change 6.**
- Graded and right: `ihaṃ`, `cakṣurdhātuḥ`, `yāvat`, `na`, `cakṣuḥśrotra…`, `jarāmaraṇakṣayo`.
- Still slots (4 tokens): `tadrūpam`; `cittāvaraṇana` + `astitvāt`; `satyamamithyatvāt`. Nothing moved in this run.
- Left, most valuable first, with the general change for each:
  1. `cittāvaraṇa` + `nāstitva` (line 3 says "from the reality of", the opposite of the text). A cut that keeps the written word one compound of dictionary headwords joined by a regular vowel junction should outrank one that ends a word inside it and leaves rare lexicographers' words. A word ending in -tvāt is first tried as one abstract of the whole compound.
  2. `tadrūpam`. Offer pronoun + word beside a dictionary compound whose first member is a pronoun stem. Put it first when a relative pronoun precedes in the unit or the second part also stands free there.
  3. `satyam` + `amithyatvāt`. A cut at final -m before a vowel, both sides headwords, should outrank a three-member cut through a common word (`sat` + `yama`).
  4. The meanings shown (2 GLOSS errors, wrong in all seven runs). For na + participle, show "not" + the participle's own sense. Expand a numeral-first compound the dictionary enters whole (tri + adhvan), or start a member's meaning after its leading variants and brackets.
  5. 🔽(ta) where vidyut derives an adjective as prefix + root + kta (`paripūrṇa`, `abhisaṃbuddha`). Symbols only.
  6. Stems shown: an abstract in -tva shows its base (`prāpti`); a stem takes the text's nasal spelling. Symbols only.
  7. For the author's ruling, not a change: 🔽(ta) on a compound ending in a participle (the Heart's tab says no, the Diamond's yes); `niṣṭha` or `niṣṭhā`.

**CHANGES (new only)**
- **N23, checker (2 GLOSS).** A particle of the language's table whose gloss is a form of "to be" takes the table's first sense. No risk for a particle; it does not touch `asti`.
- **N24, lexicon display.** A table particle shows its own sense only ("eva — indeed, just, only"), without the dictionary's paragraph after it. This shortens the prompt for the commonest words. Risk: a BHS-special sense is no longer shown unless added to the table.
- **N25, code (1 GLOSS, six runs of seven).** A compound whose gloss is a list with fewer items than its members is asked again once, naming the count. Apply only where the gloss is itself a list and there are three or more members.
- **N26, code (1 GLOSS, all seven runs).** Two different words of one unit with the same gloss are asked again once. It is a question to the model, never a correction, since true synonyms exist.
- **N27, checker (1 CONV).** A misspelt glossary rendering is corrected inside a longer gloss too. Require the same first letter and six or more letters.
- **N28, prompt and schema.** Under the strict policy `form` and `parse` decide nothing and are a third of the output. Drop them under `lexicon`; keep them under `model` and `words` and for a measuring run. This needs its own run to see whether line 3 moves, and is a further step in the design change already reported to the author.

**Earlier changes after this run**
- N18 and N19 are overtaken by the strict policy.
- N20, N21 and N22 are made, and their targets are right.
- N16 is now strict, and its evidence is complete for this model.
- Change 6 is unchanged; it is now 11 of the 20 words that differ in either line.
- Thinking stays off.
- Order I would take: N23 with N24 and N27; change 6 items 1 to 4, then 5 and 6; N25 and N26; N28 last, with its own run.

**MODEL NOTES**
- JSON valid, one call, `finish: stop`, 8,390 output tokens; every entry echoes its listed word.
- Its number differs from candidate 1 for the same three words in four runs running, wrongly each time.
- The compound sentence with its example was obeyed at once: an example in the rule moves this model more than the rule's words.
- A particle's gloss is not stable: `eva` was "is"/"are" in two runs and "indeed" in one, on the same prompt for that word.
- It misspells a glossary word the same way twice in one reply ("appreception").
- It still writes "mantra" inside compounds; the checker mends it.
- Wrong in all seven runs: `aniruddhā`, `cittāvaraṇaḥ`, `tryadhva…`, `pārasaṃgate`. Wrong in six of seven: the sixth member of 6.3.5.

**STOP?** No, but the end is near.
- Still fixable in code: `eva` twice (N23) and "appreceptions" (N27) for certain; `…dharmāḥ` (N25) and `pārasaṃgate` (N26) perhaps.
- Still fixable in the lexicon: `aniruddhā` and `tryadhva…` (meanings shown); the three wrong cuts (4 slot tokens); 🔽(ta) on two words; two stems.
- In the prompt: nothing I can name.

What no general change reaches:
- The model's limit with thinking off: `cittāvaraṇaḥ`, the relation in `…mārgā`, and run-to-run instability of a gloss.
- The author's rulings: the strict parse policy; 🔽(ta) on a compound ending in a participle; `niṣṭha` or `niṣṭhā`; `ārya` and `avalokiteśvara` as 🚹⨀①.
- The reference: no error in seven iterations; only the wording "gone one" against "gone".

Before the Stage 2 output is frozen as Stage 3's input, I would want measured:
1. The same code and prompt run twice more with other seeds, to learn which glosses are stable and which move. Freeze a run whose errors are the stable ones.
2. The three places where line 3 is wrong because the cut is wrong (8.2, 4.3, 9.1): either mended first or marked unreliable in the frozen file, since they are the likeliest to pull Stage 3 away from Stage 1.
3. The default model once with its numbers recorded (plan J1), before the strict policy is fixed for the final run.
