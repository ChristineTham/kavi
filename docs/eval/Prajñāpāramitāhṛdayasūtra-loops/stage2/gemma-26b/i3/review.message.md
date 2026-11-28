[The final message of the Stage 2 iteration 3 review (the same reviewer as iterations 1 and 2, fable, effort default, resumed by message), saved as delivered. It is model output, not the author's word. The full report is `review.md` in this folder.]

Iteration 3 review written to /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-loops/stage2/gemma-26b/i3/review.md (nothing else changed, no model run).

`VERDICT:` 139 model words (reference 140); 129 graded, the same 10 lexicon slots set aside. Model errors: PARSE 18 (i1: 14, i2: 16), GLOSS 13 (i1: 25, i2: 10), CONV 4 (i1: 5, i2: 1); 32 distinct words (i1: 41, i2: 23). LEXICON 17 (unchanged). Reference errors found: 0. Agreement with the reference: symbols 105/129 = 81.4% (i1: 83.7%, i2: 82.2%); meaning 112/129 = 86.8% (i1: 76.7%, i2: 91.5%).

**Word rates**
- PARSE 18/129 = 14.0%.
  - Mended since i2 (4): `śāriputra` three times (lexicon change 1) and `śūnyatāyā` (`reconcile_case`).
  - Kept (12): `pañca`; the six predicates of 6.1, now feminine plural (number right, gender wrong) where they were feminine singular; `duḥkhasamudayanirodhamārgā`; the four words of the mantra.
  - New (6), all right in i1 and i2: `ārya`, `avalokiteśvara`, `paripūrṇāḥ`, `jñānaṃ`, `ukto`, `prajñāpāramitāhṛdayasūtraṃ` in 10.1.
- GLOSS 13/129 = 10.1%:
  - two fused glosses kept: `yat` "the form which", `tasmāt` "therefore, Śāriputra";
  - `yā` "the" (new);
  - wrong senses: `aniruddhā`, `yāvat`, `tryadhva…`;
  - a member or prefix dropped: `…dharmāḥ`, `pārasaṃgate`;
  - hyphen strings: `vidyākṣayo`, `avidyākṣayo`, `…mārgā`, `cittāvaraṇaḥ`, `sarvaduḥkhapraśamanaḥ`.
- CONV 4/129 = 3.1%: "mantra" in the four mantra compounds.
- Now right in line 3 that were wrong in i1: the five titles, `sarvajñāya`, `caryāṃ` (better than in both earlier runs), `svabhāvaśūnyān`, the "is", `manodhātuḥ` "mind-sphere".
- Symbols right where a right candidate existed: 105/122 = 86.1%. Both lines right: 92/129 = 71.3% (i1: 64.3%, i2: 78.3%).
- Unanswered 0; 9 fused entries written in call 1 (i1: 8, i2: 0); 7 units asked again.

**1. Did the `form` field make the model choose? Partly, and for the worse.**
- It writes a form for every word, nearly always one that exists in that word's list. The exceptions are fused entries, e.g. "masculine, ablative, singular" for `tasmācchāriputra`.
- For about 120 of 133 entries the form is candidate 1's description. It departed in 11 (`ārya`, `pañca`, seven adjectives of 6.1, `jñānaṃ`, `…sūtraṃ`): none right, six half right.
- The number is still 1 for 129 of 133. All eight mappings were needed because the model wrote a form and then "1".
- Of the 13 recorded parses that are not 1: 1 right (`cakṣuḥ`, a slot token), 12 wrong.
  - `ārya` (its own number 2): vocative, but no one is addressed; it is the first member of the subject of `vyavalokayati`.
  - `pañca` (its own 5): singular, and the homonym "spread out".
  - The six of 6.1 (mapped 1 → 3): the plural is right, the feminine wrong. It takes -ā for feminine, not knowing -āḥ loses its visarga before a voiced sound.
  - `paripūrṇāḥ` (mapped 1 → 2): the feminine carried along the series onto a right masculine.
  - `jñānaṃ` (mapped 1 → 2): accusative in a verbless list of nominatives. In call 2 it wrote nominative, but the first answer was kept.
  - `ukto` (its own 2): the same form, but the candidate without the participle mark, whose meaning reads plainly.
  - `…sūtraṃ` in 10.1 (its own 2): accusative for the subject of `samāptam`.
- `avalokiteśvara` is a fourteenth changed word. Its parse is 1, but candidate 1 is now the vocative through lexicon change 1, although the name is a member of a written compound. Wrong.
- Against the lexicon's own first candidate it is worse: candidate 1 everywhere, with this run's lists, gives 13 PARSE errors; the model with the mapping gives 18. It mended none of the 13 and added 5.
- Cause: without thinking the form is written from the look of the word (-ā feminine, -aṃ accusative, a name vocative), and the mapping gives those guesses force.

**2. Glosses.** GLOSS 25 → 10 → 13; CONV 5 → 1 → 4. Without thinking, the new prompt and code recover about two thirds of what thinking gave.
- Worked:
  - rule 3: all five titles translated;
  - rule 2's preposition sentences and "add nothing";
  - glossary terms across members (`svabhāva`);
  - Australian spelling in one of two places ("practising" yes, "characterized" still).
- Did not work:
  - rule 2's "every member … never as a string of hyphenated words": four hyphen strings, and `dharma` is still dropped from 6.3.6;
  - "words that differ only in a prefix" (`pārasaṃgate`);
  - rule 5's "also where the term is a member of a compound" for `mantra`. It writes "mantra" in the four compounds and "the incantation" for the simple word.
- Not the prompt's:
  - two fused glosses were kept by the aligner, and `yā` "the" is a slip. All three were answered rightly in call 2 and not used.
  - three wrong senses come from the meanings shown.

**3. The aligner.**
- Refused as joined echoes: 3 (`śūnyatāiva`, `evameva`, `cakṣuḥśrotraghrāṇajihvākāyamanāṃsi`), leaving 5 words unanswered.
- Not refused: 6. Where the junction changes the listed word's last letter (`tāṃśca`, `rūpānna`, `yadrūpaṃ`, `tasmācchāriputra`, `yāvanna`), the "echo begins with the listed word" test fails, the entry is taken by its number and its gloss stands for the first word.
- `cittāvaraṇanāstitvādatrasto` was also kept. By the code as I read it, it should have been refused, and I did not find why.
- The 7 units were asked again for 9 words: the 5 refused, and 4 second parts left without an entry by an accepted fused entry (4.2 `na`, 4.3 `rūpaṃ`, 6.2 `śāriputra`, 7.1 the tenth word `na`).
- All 9 were answered on their own in call 2 in the listed spelling, and call 2 has no fused entry: naming the missing words works.
- Still wrong: only the missing words are taken from call 2, so fused first parts keep their call-1 gloss. Taking all of call 2 is not the remedy (`vidyākṣayo` "knowledge and exhaustion" there is worse); taking call 2 for a word whose first entry was fused is.

**CHANGES (new only)**
- **N5, aligner.** Recognise a joined echo by the written word the listed parts came from (or equality up to the last letter), not by first letters. For a word whose first entry was refused or fused, record the asking-again answer. Targets `yat`, `tasmāt`, the slot `cittāvaraṇana`, and 4 of the 9 words asked again. Risk small: a junction spelling of one word (`tasmāc`) must still pass.
- **N6, prompt.** Print each unit's heading as its listed words (the split spelling); the original spelling stays in the whole text above. Evidence: 9 fused entries with the new header, none in call 2 or with thinking. Risk: a wrong lexicon cut is shown as the text, so keep the original line where a word could not be analysed.
- **N7, form mapping.** It added 5 PARSE errors and mended none. In my order of preference:
  - (a) keep the field but map only when thinking is on; with thinking off, record the form and keep the number;
  - (b) or map only where the form agrees with another word of the unit, which is change 3(b) done in code;
  - (c) at the least, never map to another lemma, and of two candidates with the same form the one carrying the participle or compound analysis stands.
- **N8, lexicon change 1 amended.** A name that is a non-final member of a written compound has no "next word"; the vocative is not moved in front of it. Targets `avalokiteśvara`; the scans could not see it because the author's page has the other edition's single token. No risk to the six recorded improvements.
- **N9, lexicon.** One candidate for one form of one word: `ukto` is offered twice with the same form, `abhisaṃbuddhāḥ` under two spellings. Keep the participle analysis and show the plain sense as its meaning. Merge only when stem and form are identical and one entry is the root's.
- **N10, checker.** Where a glossary stem is left in a gloss as an English word ("mantra"), replace it by the rendering. Targets the 4 CONV. Skip where stem and rendering are the same (`bodhisattva`), and names and honorifics.

**Earlier changes after this run**
- The `form` field (i1 change 2, N2): made and measured; without thinking it makes line 2 worse. Its value depends on N7, and it has not been run with thinking on.
- 3(a): made; 3 words mended, 1 broken (N8).
- 3(b) and 3(c): not made and now first. They cover 8 of the 18 PARSE errors that neither thinking nor the form field has touched in three runs.
- Change 1: half works; N5 and N6 complete it.
- Change 4 and N3: the code half works; the prompt half does not without thinking (N10).
- Change 5 and N4: half works. I propose no new wording; the compound sentences are the model's limit without thinking.
- N1: made, and right in its one case.
- Change 6: not made, unchanged in value; N9 joins it.
- Order I would take: 3(b) and 3(c); N7(a) and N8; N5 and N6; N10; one run of the same code with thinking on; then change 6 with N9.

**MODEL NOTES**
- JSON valid in both calls, `finish: stop`; every entry has `form` before `parse` in the list's vocabulary.
- The form is candidate 1's description about nine times in ten; where it departs it is a guess from the ending, right in none of eleven.
- The number is still 1 for 129 of 133: writing the form first did not make the number follow it.
- Without thinking it copies the sentence's spelling at every junction; told which words lacked an entry, it answers each alone.
- Its answers are not stable between calls (`jñānaṃ` accusative then nominative, `yā` "the" then "which", `na` "no" then "not").
- Rules naming a simple act are obeyed (translate titles, preposition with its word, no "is"); rules about compounds are not.
- With two candidates of the same form it picks the one whose meaning reads as plain English (`ukto`).
- Names and honorifics are bare, with no parenthetical glosses.

**STOP?** No. 8 PARSE errors wait on lexicon changes 3(b) and 3(c); 6 were added by this run's own changes and have remedies (N7, N8, N9); the fused glosses and mantra compounds have code remedies (N5, N6, N10); the 17 LEXICON words and three wrong senses wait on change 6; and S2 has not yet been run with thinking on.
