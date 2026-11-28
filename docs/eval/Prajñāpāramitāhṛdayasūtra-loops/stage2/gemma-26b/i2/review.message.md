[The final message of the Stage 2 iteration 2 review (the same reviewer as iteration 1, fable, effort default, resumed by message), saved as delivered. It is model output, not the author's word. The full report is `review.md` in this folder.]

Iteration 2 review written to /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-loops/stage2/gemma-26b/i2/review.md (nothing else changed, no model run). The i1 review is at /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-loops/stage2/gemma-26b/i1/review.md.

`VERDICT:` 139 model words (reference 140); 129 graded, the same 10 lexicon slots set aside. Model errors: PARSE 16 (i1: 14), GLOSS 10 (i1: 25), CONV 1 (i1: 5); 23 distinct words (i1: 41). LEXICON 17 (unchanged). Reference errors found: 0 (the two i1 queries stand). Agreement with the reference: symbols 106/129 = 82.2% (i1: 83.7%); meaning 118/129 = 91.5% (i1: 76.7%).

**Word rates**
- PARSE 16/129 = 12.4%. The 14 of i1 are all still wrong; `pañca` is wrong in a new way (candidate 5, the nominative singular of pañca "spread out"). Two are new:
  - `śāriputra` in 6.2 is back to candidate 1 (i1 had chosen the vocative).
  - `śūnyatāyā` in 4.2 is now genitive. The model's reply had parse 1, the right ablative; `reconcile_case` moved it to fit the gloss "of emptiness".
- GLOSS 10/129 = 7.8%:
  - same as i1: `caryāṃ` "in practice", `aniruddhā`, `…dharmāḥ` (last member dropped), `manodhātuḥ`, `yāvat`, `duḥkhasamudayanirodhamārgā` (now two possessives), `cittāvaraṇaḥ` "mind-obscured", `tryadhva…` "three worlds", `pārasaṃgate`;
  - new: `śūnyatāyā` "of emptiness".
- CONV 1/129 = 0.8%: `svabhāvaśūnyān` "empty of existent".
- LEXICON 17: the same 10 slots and 7 words.
- Symbols right where a right candidate existed: 106/122 = 86.9% (i1: 88.5%). Both lines right: 101/129 = 78.3% (i1: 64.3%).
- Movement: 19 words better (15 GLOSS and 4 CONV errors gone), 2 worse, the rest the same.
- Unanswered 0 (i1: 2); fusion glosses 0 (i1: 6); re-asks 0 (i1: 7 units).

**1. What thinking changed in the choice of parse: nothing for the better.**
- The reply says `"parse": 1` for 137 of 139 words; the recorded 136 is because the code changed one. The two others are `pañca` (5, wrong) and the slot token `cakṣuḥ` (2, right).
- The thinking never works with the candidates. "Candidate" occurs once in 25,970 characters and no candidate number is written. It names a form for about 30 words, all in units 0.1 to 4.3; from 6.1 on it writes only glosses.
- Right form named but wrong number given: 2 of the 16.
  - `śāriputra` in 4.1: "Vocative. (Rule 3/4). It's a name", repeated in its closing notes, and the JSON says 1, the nominative.
  - `pañca`: it sees the agreement with `skandhāḥ` ("masculine … nominative plural") and answers 5, a masculine singular of another word.
  - A near case: `śūnyatāyā`, "let's assume ablative", with the gloss "of emptiness".
- Form never considered: the other 14 (the six predicates of 6.1, `śāriputra` in 6.1 and 6.2, the plural of 7.1.15, the four words of the mantra; the 4.2 error is the code's).
- Cause as I read it:
  - The answer has no place for the form. The number is written when the JSON is produced, far from the reasoning and with no mapping step, so the default 1 comes out.
  - Four of the five rules are about glosses, and the thinking follows that weight: it is a gloss list written three times (draft, "Refine", final list).
  - The one mapping attempt (`pañca`) matched a single feature among ten candidates.

**2. What thinking changed in the glosses: a great deal.** GLOSS 25 → 10, CONV 5 → 1, unanswered 2 → 0.
- Gone: all 6 fusion glosses and the unanswered `eva` (it read the list: "The list shows 1. evam, 2. eva"); the 5 untranslated titles; the 4 mantra compounds (glossary words now used inside compounds); 3 of the 5 hyphen strings; the supplied "is"; the moved "to".
- Left: wrong senses from the meaning shown or its own guess, dropped members or prefixes, two case words, one calque.
- The CONV error left shows the cause in the thinking: "Rule 5: svabhāva = existent". It applies bhāva's line to svabhāva; the checker then turns "existence" into "existent".
- It also cites "Rule 5" for glosses the rule does not contain ("tryadhva = three worlds").
- New harm: one gloss ("of emptiness"), which cost a parse through `reconcile_case`.

**3. Is thinking worth three times the time, with the prompt and code as they are?** For line 3 yes, for line 2 no; on balance yes for a text this size, with a reservation.
- It removed 19 of the 30 gloss and convention errors and every re-ask, for seven more minutes (4.6 s a word against 1.6).
- It did nothing for the parses and cost two.
- The reservation: at least 15 of the 19 gains are what i1's changes 1, 4 and 5 aim at without thinking, and about two thirds of the thinking is the same gloss list three times over.
- So this run does not show thinking is needed once those changes are in; it shows thinking alone cannot mend line 2. The deciding measurements are the changed prompt and aligner with thinking off, then on.

**CHANGES (new only)**
- **N1, code: `reconcile_case`** (`interlinear.py`, used in `_apply_tokens`). When the gloss's preposition and the chosen case disagree, keep the model's parse and warn or re-ask that word. Change the parse from the gloss only when the model gave no valid number; with a `form` field, the stated form decides.
  - Evidence: its one change in two runs was wrong.
  - Risk: it loses cases where the gloss is right and the default 1 is wrong, so count both kinds on a whole text.
- **N2, prompt: direct the thinking once per word.** Add: "Work through each listed word once, in order: (1) the form the sentence requires and what the word agrees with or depends on; (2) the number of the candidate that has that form, read from the word's list; (3) the gloss. Do not draft the list of glosses more than once."
  - Evidence: no candidate number in the thinking, forms named only for the first third, the list written three times.
- **N3, prompt rule 5.** Add: "A term's gloss applies to that term and to no other word that contains or resembles it; a word that is not in this list is glossed from its candidates."
  - Evidence: "Rule 5: svabhāva = existent", "Rule 5: tryadhva = three worlds".
  - This is the prompt half of i1's change 4; the code half still mends `svabhāva`.
- **N4, prompt rule 2.** Add "in Australian spelling" ("practicing", "characterized"). Not counted as an error.

**Iteration 1's changes after this run**
- Change 2: "thinking on" is now measured and does nothing for parses by itself. The `form` field before `parse`, checked by the code, becomes the first model-side change for line 2, with N2.
- Change 3 (lexicon candidate order): unchanged and now the surest gain for line 2. It would mend 11 of the 16 PARSE errors whatever the model answers. Add to its (c): a rare homonym of a numeral or function word (pañca "spread out") ranks last or is not offered.
- Change 1 (listed word, aligner): no fusion at all with thinking on. Its value depends on whether thinking stays on; still needed as a guard and for runs without thinking.
- Change 4: thinking did the prompt's part (titles and mantra compounds). The code part is untouched and carries the one CONV error and `manodhātuḥ`.
- Change 5: partly achieved. Still needed for `caryāṃ`, the dropped members, the dvandva of 7.1.15 and `pārasaṃgate`.
- Change 6 (lexicon tokens and meanings): unchanged and now the largest block of errors. The remaining wrong senses come from the meanings shown.
- Order I would take: 3, then 2 (the `form` field) with N2, N1, 6, 1, 4 with N3, 5 with N4.

**MODEL NOTES**
- JSON valid, one call, `finish: stop`, 15,068 of 25,840 tokens; every listed word answered once in the list's spelling.
- The `parse` number is not chosen: 1 for 137 of 139 words, thinking or not.
- The thinking is a gloss worksheet: rule 5 on nearly every line, forms only in the first third, no candidate numbers, the gloss list written three times.
- Where it names a form it is usually right, and then the gloss or the number contradicts it (`śāriputra`, `caryāṃ`, `pañca`).
- Glosses are much better: no fusion, glossary words inside compounds, titles translated, articles dropped.
- It treats rule 5 as covering words not in it and calls its own guesses "Rule 5".
- Where the lexicon's cut is wrong it follows the dictionary headword against the context (`tadrūpam` "so formed", `astitvāt` "from existence").
- American spelling.

**STOP?** No. The 16 PARSE errors, 9 of the 10 GLOSS errors, the CONV error and the 17 LEXICON words all have a general change waiting.
