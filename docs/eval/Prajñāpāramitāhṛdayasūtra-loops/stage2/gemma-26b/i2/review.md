# Stage 2 review: Prajñāpāramitāhṛdayasūtra, gemma4:26b-mlx, iteration 2 (thinking on; prompt, code and lexicon as in iteration 1)

Reviewed: `i2/run/report.md`, `i2/run/stage2.json`, `i2/run/calls.jsonl` (the reply and the 25,970 characters of thinking), `i2/prompt.txt` (identical to `i1/prompt.txt`), `i2/disagreements.md`, against the reference, the author's interlinear and iteration 1's review (`i1/review.md`). Counting is iteration 1's: the same 10 slot tokens set aside, the same classes and gloss criteria (a) to (g). Nothing was changed but this file; no model was run.

## 1. VERDICT

`VERDICT:` 139 model words (reference 140); 129 graded, 10 lexicon slots set aside. Model errors: **PARSE 16** (i1: 14), **GLOSS 10** (i1: 25), **CONV 1** (i1: 5); 23 distinct words (i1: 41). **LEXICON 17** (unchanged: nothing in the lexicon changed). **Reference errors found: 0** (the two queries of iteration 1 stand). Agreement with the reference on the 129 graded words: **symbols 106/129 = 82.2%** (i1: 83.7%); **meaning 118/129 = 91.5%** (i1: 76.7%); both right 101/129 = 78.3% (i1: 64.3%).

| | i1 (thinking off) | i2 (thinking on) |
| --- | --- | --- |
| graded words | 129 | 129 |
| PARSE | 14 (10.9%) | 16 (12.4%) |
| GLOSS | 25 (19.4%) | 10 (7.8%) |
| CONV | 5 (3.9%) | 1 (0.8%) |
| LEXICON (10 slots + 7) | 17 | 17 |
| symbols right, of the 122 with a right candidate | 108 (88.5%) | 106 (86.9%) |
| words unanswered | 2 | 0 |
| fusion glosses | 6 | 0 |
| calls / re-asks / seconds / output tokens | 3 / 7 units / 223 s / 8,415 | 1 / 0 / 645 s / 15,068 |
| model's `parse` = 1 | 138 of 139 | 137 of 139 in its reply (136 as recorded: the code changed one) |

## 2. DISAGREEMENTS

### 2a. Every word that had an error in iteration 1, and every new one

Verdict classes as before; "now" compares with iteration 1.

| unit.word | surface | i1 | i2 model | reference | verdict (i2) | kind | now | cause / note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.1.1 | Prajñāpāramitāhṛdayasūtram | “the Prajñāpāramitāhṛdayasūtra” | “Perfection of wisdom heart sutra” | “Perfection of Wisdom Heart Sūtra” | BOTH ACCEPTABLE | - | BETTER | thinking walked through rule 5 for the members; "sutra" without the macron is the English word |
| 0.1.2 | saṃkṣiptamātṛkā | “the saṃkṣiptamātṛkā” | “condensed matrix” | “short recension” | BOTH ACCEPTABLE | - | BETTER | literal and right |
| 1.1.1 | prajñāpāramitāhṛdayasūtram | untranslated | as 0.1.1 | | BOTH ACCEPTABLE | - | BETTER | |
| 1.2.1 | saṃkṣiptamātṛkā | untranslated | “condensed matrix” | | BOTH ACCEPTABLE | - | BETTER | |
| 2.1.2 | sarvajñāya | “the All Knowing” | “to the All Knowing” | same | agree | - | BETTER | and `namaḥ` is now “Salutations”, without the "to" |
| 3.1.6 | caryāṃ | “in the course” | “in practice” | “practice” | MODEL WRONG | GLOSS (c) | SAME | the thinking says "Feminine, accusative, singular. Gloss: "in practice"": the form is named and the gloss contradicts it |
| 3.2.1 | pañca | 🚻⨂①(pañcan), cand. 1 | 🚹⨀①(pañca), cand. 5 | 🚹⨂①(pañcan), cand. 3 | MODEL WRONG | PARSE | SAME (wrong in another way) | the thinking: "an adjective for skandhāḥ … masculine nominative plural … should be masculine/neuter nominative plural?"; the reply took a masculine candidate, but the wrong one: the nominative singular of pañca "spread out" |
| 3.2.4 | tān | “and them” | “them” | same | agree | - | BETTER | no fusion |
| 3.2.6 | svabhāvaśūnyān | “empty of inherent existent” | “empty of existent” | “empty of intrinsic nature” | MODEL WRONG | CONV | SAME | the thinking: "Rule 5: svabhāva = existent … Let's use the rule-based gloss": the model applied bhāva's line of rule 5 to svabhāva, wrote “empty of existence”, and the checker made it "existent". Confirms iteration 1's cause (change 4) |
| 4.1.2 | śāriputra | 🚹⨀① | 🚹⨀①, cand. 1 | 🚹⨀⓪, cand. 2 | MODEL WRONG | PARSE | SAME | the thinking says "Vocative. (Rule 3/4). It's a name", and again at the end "This is a vocative"; the reply says `"parse": 1`, the nominative |
| 4.1.4 | śūnyatā | “is emptiness” | “emptiness” | same | agree | - | BETTER | |
| 4.1.6 | śūnyatā | “emptiness indeed” | “emptiness” | same | agree | - | BETTER | |
| 4.2.6 | śūnyatāyā | 🚺⨀⑤ “from emptiness” (right) | 🚺⨀⑥ “of emptiness” | 🚺⨀⑤ “from emptiness” | MODEL WRONG | PARSE + GLOSS (c) | WORSE (new) | the thinking: "genitive/ablative? … Let's assume ablative. … Gloss: "of emptiness""; the reply's parse was 1 (ablative, right); `reconcile_case` (`interlinear.py`, called from `_apply_tokens`) then moved the parse to candidate 2, the genitive, to fit the gloss's "of". The gloss is the model's error; the parse error is the code's |
| 4.3.1 | yat | “what form” | “which” | “what” | BOTH ACCEPTABLE | - | BETTER | |
| 5.1.1 | evam | “thus indeed” | “thus” | same | agree | - | BETTER | the thinking: "It's one word. But … The list shows 1. evam, 2. eva." |
| 5.1.2 | eva | unanswered | “indeed” | “just” | BOTH ACCEPTABLE | - | BETTER | |
| 6.1.2 | śāriputra | 🚹⨀① | 🚹⨀① | 🚹⨀⓪ | MODEL WRONG | PARSE | SAME | thinking: "(Name)", no case considered |
| 6.1.4 | śūnyatālakṣaṇā | 🚺⨀① | 🚺⨀① | 🚹⨂① | MODEL WRONG | PARSE | SAME | from 6.1 on the thinking names no form at all, only glosses |
| 6.1.5 | anutpannā | 🚺⨀① | 🚺⨀① | 🚹⨂① | MODEL WRONG | PARSE | SAME | |
| 6.1.6 | aniruddhā | 🚺⨀① “unobstructed” | 🚺⨀① “unobstructed” | 🚹⨂① “unceased” | MODEL WRONG | PARSE + GLOSS (b) | SAME | gloss copied from the meaning shown |
| 6.1.7 | amalā | 🚺⨀① “spotless” | 🚺⨀① “pure” | 🚹⨂① “stainless” | MODEL WRONG | PARSE | SAME | gloss acceptable, but now identical to `vimalā`'s (“pure … not pure”): noted, not counted |
| 6.1.9 | vimalā | 🚺⨀① | 🚺⨀① | 🚹⨂① | MODEL WRONG | PARSE | SAME | |
| 6.1.11 | ūnā | 🚺⨀① | 🚺⨀① | 🚹⨂① | MODEL WRONG | PARSE | SAME | |
| 6.2.1 | tasmāt | “therefore, Śāriputra” | “therefore” | same | agree | - | BETTER | |
| 6.2.2 | śāriputra | 🚹⨀⓪ (cand. 2, right) | 🚹⨀① (cand. 1) | 🚹⨀⓪ | MODEL WRONG | PARSE | WORSE (new) | iteration 1's one real choice is gone; thinking: "(Name)" |
| 6.3.6 | rūpaśabdagandharasaspraṣṭavyadharmāḥ | “forms, sounds, smells, tastes, and touches” | the same | “… tangibles and mental phenomena” | MODEL WRONG | GLOSS (d) | SAME | the thinking lists "dharma = phenomena", wonders whether `rasa` is in the word, and still drops the last member |
| 6.4.3 | manodhātuḥ | “the mind” | “mind” | 🆎(manas+dhātu) “mind component” | lexicon + MODEL WRONG | LEXICON + GLOSS (d) | SAME | thinking: "(Rule 5: mind)" |
| 7.1.6 | vidyākṣayo | “knowledge-exhaustion” | “knowledge's destruction” | “exhaustion of knowledge” | BOTH ACCEPTABLE | - | BETTER | the relation is said; "destruction" for kṣaya is within the sense (author: "extinction") |
| 7.1.8 | avidyākṣayo | “ignorance-exhaustion” | “ignorance's destruction” | “exhaustion of ignorance” | BOTH ACCEPTABLE | - | BETTER | |
| 7.1.9 | yāvat | “as long as” | “as long as” | “up to” | MODEL WRONG | GLOSS (b) | SAME | |
| 7.1.15 | duḥkhasamudayanirodhamārgā | 🚹⨀① “dissatisfaction-origin-cessation-path” | 🚹⨀① “dissatisfaction's origin and cessation's path” | 🚹⨂① “dissatisfaction, origin, cessation and path” | MODEL WRONG | PARSE + GLOSS (b) | SAME | the hyphen string is gone, but four listed things became two possessives |
| 8.1.6 | cittāvaraṇaḥ | “mind-covered” | “mind-obscured” | “having obstruction of mind” | MODEL WRONG | GLOSS (f) | SAME | same formation |
| 8.3.1 | tryadhvavyavasthitāḥ | “established in the three realms” | “established in three worlds” | “abiding in three times” | lexicon + MODEL WRONG | LEXICON + GLOSS (b) | SAME | thinking: "Rule 5: tryadhva = three worlds/paths" (rule 5 has no such line) |
| 9.1.3 | prajñāpāramitāmahāmantro | “the Prajñāpāramitā-mahā-mantra” | “the great perfection of wisdom incantation” | “great incantation of the perfection of wisdom” | BOTH ACCEPTABLE | - | BETTER | every member, with the glossary's words; the English order is a noun stack but clear |
| 9.1.4 | mahāvidyāmantro | “the mahā-vidyā-mantra” | “the great knowledge incantation” | “incantation of great knowledge” | BOTH ACCEPTABLE | - | BETTER | |
| 9.1.5 | anuttaramantro | “… mantra” | “the unsurpassed incantation” | same | agree | - | BETTER | |
| 9.1.6 | asamasamamantraḥ | “… mantra” | “the incomparable incantation” | “incantation equal to the unequalled” | BOTH ACCEPTABLE | - | BETTER | |
| 9.1.7 | sarvaduḥkhapraśamanaḥ | “the all-dissatisfaction-pacifier” | “pacifying all dissatisfaction” | “allaying all dissatisfaction” | BOTH ACCEPTABLE | - | BETTER | |
| 9.2.2, 9.2.3 | gate | 🚹⨀⑦ | 🚹⨀⑦ | 🚺⨀⓪ | MODEL WRONG | PARSE ×2 | SAME | thinking: "(Gone). Gloss: "gone"": no case considered |
| 9.2.4 | pāragate | 🚹⨀⑦ | 🚹⨀⑦ “gone to the far side” | 🚺⨀⓪ | MODEL WRONG | PARSE | SAME | |
| 9.2.5 | pārasaṃgate | 🚹⨀⑦ “gone to the far shore” | 🚹⨀⑦ “gone to the far side” | 🚺⨀⓪ “one gone completely beyond” | MODEL WRONG | PARSE + GLOSS (d) | SAME | thinking, last line: "Both mean "gone to the far side"" |
| 10.1.2 | prajñāpāramitāhṛdayasūtraṃ | untranslated | “the Perfection of Wisdom Heart Sutra” | | BOTH ACCEPTABLE | - | BETTER | |

LEXICON words outside the slots, all SAME (no candidate offers the right symbols): 6.1.13 `paripūrṇāḥ`, 6.4.3 `manodhātuḥ`, 7.1.19 `prāptitvam`, 8.2.4 `viparyāsātikrānto`, 8.2.5 `niṣṭhanirvāṇaḥ`, 8.3.1 `tryadhvavyavasthitāḥ`, 8.3.7 `abhisaṃbuddhāḥ`.

Summary of movement on the 129 graded words: **19 words better** (15 GLOSS and 4 CONV errors gone), **2 words worse** (4.2.6, 6.2.2), every other error the same; no word that was right in iteration 1 other than those two is wrong now.

### 2b. Other words whose gloss changed, all BOTH ACCEPTABLE in both iterations (SAME)

3.1.1 `ārya` (the model wrote “liberated”, from rule 5; the code restored “ārya”); 3.1.3 “bodhisattva”; 3.1.4 `gambhīrāyāṃ` “in deep”; 3.1.7 “practicing” (American spelling: the docs and glosses are in Australian spelling, "practising"); 3.1.8 “looks closely at”; 3.2.2 “collections”; the articles gone from `rūpaṃ`, `rūpam`, `rūpāt`, `mantraḥ`, `anuttarāṃ`, `niṣṭhanirvāṇaḥ` (closer to the reference); 7.1.10 `na` “no”; 8.1.4 and 8.3.4 “having relied upon”; 8.2.3 “unafraid”; 8.2.4 “having surpassed distortions”; 9.2.1 `tadyathā` “thus” (better than "thusly"); 10.1.3 “finished”.

### 2c. The 10 slot tokens (not counted; for the record)

- 6.3.2 `cakṣuḥ`: now candidate 2, 🚻⨀①(cakṣus) “eye” (i1: a perfect of kṣai): BETTER; the thinking: "Let's assume it's the first part of the compound".
- 6.3.3 `śrotraghrāṇajihvākāyamanāṃsi`: answered (“ears, noses, tongues, bodies, and minds”): BETTER.
- 7.1.13 `jarāmaraṇakṣayo` “ageing and death's destruction”: BETTER (the right meaning over the wrong cut).
- 4.3.8 `tadrūpam` “so formed” (i1 “that form”): WORSE: it now follows the dictionary's headword.
- 8.2.1 `cittāvaraṇana` “mind-obscuredness”, 8.2.2 `astitvāt` “from existence”: the fusion gloss is gone, but the pair now says the opposite of the text (nāstitva).
- 9.1.8 `satyamamithyatvāt` “from truth and falsehood”: WORSE (the negation lost).
- 6.4.2 `cakṣurdhāturyāvanna`: the model wrote “eyes and others” (a fair guess at "eye-component up to"); the code replaced it by the name “Cakṣurdhāturyāvannā”. SAME.
- 6.1.1 `ihaṃ`, 8.1.2 `śca`: SAME.

### 2d. Words unanswered

None. Thinking ended the fusion echo: the model read the list ("The list shows 1. evam, 2. eva") and gave each listed part its own entry in all eight places where iteration 1 fused them.

## 3. REFERENCE ERRORS

None found in this iteration either. The two queries of iteration 1 stand (the compound members `ārya` and `avalokiteśvara` marked 🚹⨀①; “gone one” against the author's “gone”). The thinking touches the first: "ārya here is not in the vocative; it's in the nominative part of the compound".

## 4. ANSWERS TO THE COORDINATOR'S QUESTIONS

**1. What did thinking change in the choice of parse?** Nothing for the better. The reply says `"parse": 1` for 137 of 139 words; the two others are `pañca` (5, wrong) and the slot token `cakṣuḥ` (2, right). PARSE went from 14 to 16.

- The thinking never works with the candidates: the word "candidate" occurs once in 25,970 characters and no candidate number is ever written. It states a grammatical form for about 30 words, all in the first third of the text (0.1 to 4.3); from 6.1 on it writes only glosses ("(unborn). Gloss: "unborn"").
- Right form named, wrong number given: **2 of the 16 PARSE errors.** `śāriputra` in 4.1: "Vocative. (Rule 3/4). It's a name", confirmed in the closing notes ("This is a vocative"), and the JSON says 1, the nominative. `pañca`: agreement with `skandhāḥ` seen ("masculine … nominative plural"), JSON says 5, a masculine nominative singular of another word. A third near case: `śūnyatāyā`, "let's assume ablative", with the gloss "of emptiness".
- Form never considered: **the other 14** (the six predicates of 6.1, `śāriputra` in 6.1 and 6.2, the plural of 7.1.15, the four of the mantra; 4.2.6 is the code's).
- Cause, as I read it: (i) the answer's form has no place for the form, and the number is produced when the JSON is written, far from the reasoning and with no mapping step, so the default 1 comes out; (ii) four of the five rules and the whole of rule 5 are about glosses, and the thinking follows that weight: it is a gloss list, written three times over (draft, "Refine", a full final list), with rule 5 cited on almost every line; (iii) the one attempt to map a form to a number (`pañca`) picked by a single feature ("masculine") among ten candidates and missed the lemma and the number.

**2. What did thinking change in the glosses and in the words unanswered?** A great deal. GLOSS 25 → 10, CONV 5 → 1, unanswered 2 → 0, re-asks 7 → 0.

- Gone: all 6 fusion glosses and the unanswered `eva` (criterion a); all 5 untranslated titles (e); all 4 mantra compounds (CONV: the glossary's words are now used inside compounds); 3 of the 5 hyphen strings (f); the supplied "is" (g); the moved "to" of 2.1.2 (c).
- Left (10): wrong sense from the meaning shown or from its own guess (b: `aniruddhā`, `yāvat`, `tryadhva…`, and the dvandva of 7.1.15 turned into two possessives); a member or prefix dropped (d: `…dharmāḥ`, `manodhātuḥ`, `pārasaṃgate`); a case word (c: `caryāṃ` “in practice”, and new, `śūnyatāyā` “of emptiness”); one calque (f: “mind-obscured”).
- Left (CONV 1): `svabhāvaśūnyān`, where the thinking shows the model obeying the wrong line of rule 5.
- New harm: one (4.2.6), and through `reconcile_case` it cost a parse as well.
- A side effect to watch: the model cites "Rule 5" for glosses the rule does not contain ("Rule 5: tryadhva = three worlds", "Rule 5: manodhātuḥ → mind"): it treats its own guesses as rulings.

**3. Is thinking worth three times the time for Stage 2, with the prompt and code as they are?** For line 3, yes; for line 2, no; on balance yes for a text of this size, with a reservation.

- It removed 19 of the 30 gloss and convention errors and every re-ask and unanswered word, for seven more minutes on 139 words (4.6 s a word against 1.6).
- It did nothing for the parses, which are the lexicon's first candidate in both runs, and it cost two.
- The reservation: at least 15 of the 19 gains are the ones iteration 1's changes 1, 4 and 5 aim at without thinking (the 7 fusion words, the 5 titles, the 4 mantra compounds, the moved "to"), and about two thirds of the thinking is the same gloss list written three times. So this run does not show that thinking is needed once those changes are in; it shows that thinking alone, as prompted, cannot mend line 2. The two measurements that would decide it: the changed prompt and aligner with thinking off, then the same with thinking on.

## 5. CHANGES

### New in this iteration

**N1. Code: `reconcile_case` must not turn a right parse into a wrong one (1 PARSE here).** In 4.2.6 the model's parse was the ablative (right) and its gloss said "of"; `reconcile_case` (`interlinear.py`, used in `_apply_tokens`) moved the parse to the genitive. General rule: when the gloss's preposition and the chosen case disagree, keep the model's parse and record a warning (or re-ask that word); change the parse from the gloss only when the model gave no valid number. If the `form` field of iteration 1's change 2 is added, the stated form decides between them. Evidence: in the two runs this rule changed one parse, and wrongly. Risk: it loses the cases where the gloss is right and the default 1 is wrong; with `parse` = 1 as the model's habit that may be common in other texts, so count both kinds on a whole text before deciding which side to trust.

**N2. Prompt: tell the thinking what to do, once per word (time, and line 2).** Add before the rules: "Work through each listed word once, in order: (1) the form the sentence requires and what the word agrees with or depends on; (2) the number of the candidate that has that form, read from the word's list; (3) the gloss. Do not draft the list of glosses more than once." Evidence: no candidate number in 25,970 characters of thinking; the gloss list written three times; forms named only for the first third of the text. Risk: none to the output; the thinking may still drift on a long text, so check the last units of a run as well as the first.

**N3. Prompt, rule 5: a line of the list applies to that term only.** Add: "A term's gloss applies to that term and to no other word that contains or resembles it; a word that is not in this list is glossed from its candidates." Evidence: "Rule 5: svabhāva = existent", "Rule 5: tryadhva = three worlds/paths", "Rule 5: mind" for `manodhātuḥ`. It is the prompt-side half of iteration 1's change 4; the code-side half (joined members matched, the longest first) is still what mends `svabhāva`. Risk: small.

**N4. Prompt, rule 2: Australian spelling.** Add "in Australian spelling". Evidence: “practicing”, “characterized” (both iterations). Not counted as an error.

### Iteration 1's changes: value and order after this run

- **Change 2 (make the model choose).** Its first half, "thinking on", is now measured: by itself it does nothing for the parses. Its second half, the `form` field before `parse` (with the code checking the form against the candidate), becomes the first change for line 2 on the model's side; N2 goes with it. The thinking shows the model can name a vocative and an agreement when it looks; it lacks the step from the form to the number.
- **Change 3 (lexicon: the order of the candidates)** is unchanged and is now the surest gain for line 2: it would mend 11 of the 16 PARSE errors (`śāriputra` ×3, `pañca`, the six predicates of 6.1, the plural of 7.1.15) whatever the model answers. Add to its (c): a rare homonym of a numeral or function word (pañca "spread out", candidate 5) ranks last or is not offered. Order: first.
- **Change 1 (the listed word, not the sentence's spelling).** With thinking on there was no fusion at all, so its value depends on whether thinking stays on. It remains necessary for a run without thinking and as a guard (the aligner still accepts a fused echo). Order: after changes 3 and 2 if thinking stays on; first if it is turned off.
- **Change 4 (glossary terms in compounds, rules 3 and 5).** Thinking did the prompt's part by itself (titles and mantra compounds translated with the glossary's words). The code's part is untouched and now carries the one CONV error left and `manodhātuḥ`. Value lower with thinking on, unchanged with it off.
- **Change 5 (rule 2: what a gloss contains).** Partly achieved by thinking (no "is", the preposition with its word, 3 of 5 hyphen strings). Still needed for `caryāṃ` (an accusative takes no preposition), the dropped members, the dvandva of 7.1.15, `pārasaṃgate`. Value lower, still positive.
- **Change 6 (lexicon: tokens and meanings).** Unchanged: the 17 LEXICON words are the same, and the wrong senses left (`aniruddhā`, `yāvat`, `tryadhva`) all come from the meanings shown. With GLOSS down to 10, it is now the largest block of errors in the run.

Order I would now take them in: 3, 2 (the `form` field) with N2, N1, 6, 1, 4 with N3, 5 with N4.

## 6. MODEL NOTES

- JSON valid, one call, `finish: stop`, 15,068 output tokens of a 25,840 budget; every listed word answered once, with the list's own spelling.
- The `parse` number is not chosen: 1 for 137 of 139 words, thinking or not.
- The thinking is a gloss worksheet: rule 5 cited on nearly every line, forms named only in the first third of the text, no candidate numbers, the whole list of glosses written three times.
- Where it names a form it is usually right (vocative of the name, accusative of `caryāṃ`, the plural agreement of `pañca`), and then the gloss or the number contradicts it.
- Glosses are much better with thinking: no fusion, the glossary's words used inside compounds, titles translated, articles dropped.
- It treats rule 5 as covering words that are not in it and calls its own guesses "Rule 5".
- It follows the dictionary's headword against the context where the lexicon's cut is wrong (`tadrūpam` “so formed”, `astitvāt` “from existence”).
- American spelling (“practicing”, “characterized”).

## 7. STOP?

**No.** The 16 PARSE errors, 9 of the 10 GLOSS errors, the CONV error and the 17 LEXICON words all have a general change waiting (iteration 1's changes 1 to 6, N1 to N4).
