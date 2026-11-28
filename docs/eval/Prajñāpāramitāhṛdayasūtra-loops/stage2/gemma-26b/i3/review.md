# Stage 2 review: Prajñāpāramitāhṛdayasūtra, gemma4:26b-mlx, iteration 3 (thinking off; the `form` field, the new header and rules 1, 2, 3, 5, the joined-echo refusal, glossary terms across members, `reconcile_case`, lexicon change 1)

Reviewed: `i3/run/report.md`, `i3/run/stage2.json`, `i3/run/calls.jsonl` (both replies as the model wrote them, `form` and `parse` included), `i3/prompt.txt` (the candidate lists of this run), `i3/disagreements.md`, `i2/changes.md`, `lexicon/change-1.md`, against the reference, the author's interlinear and the two earlier reviews. Counting is that of iterations 1 and 2: the same 10 slot tokens set aside, the same classes, the same gloss criteria (a) to (g). Nothing was changed but this file; no model was run.

## 1. VERDICT

`VERDICT:` 139 model words (reference 140); 129 graded, 10 lexicon slots set aside. Model errors: **PARSE 18** (i1: 14, i2: 16), **GLOSS 13** (i1: 25, i2: 10), **CONV 4** (i1: 5, i2: 1); 32 distinct words (i1: 41, i2: 23). **LEXICON 17** (the same 10 slots + 7 words). **Reference errors found: 0** (the two queries stand; the first now matters, see 3). Agreement with the reference on the 129 graded words: **symbols 105/129 = 81.4%** (i1: 83.7%, i2: 82.2%); **meaning 112/129 = 86.8%** (i1: 76.7%, i2: 91.5%); both right 92/129 = 71.3% (i1: 64.3%, i2: 78.3%).

| | i1 (thinking off) | i2 (thinking on) | i3 (thinking off, S2) |
| --- | --- | --- | --- |
| PARSE | 14 (10.9%) | 16 (12.4%) | 18 (14.0%) |
| GLOSS | 25 (19.4%) | 10 (7.8%) | 13 (10.1%) |
| CONV | 5 (3.9%) | 1 (0.8%) | 4 (3.1%) |
| LEXICON (10 slots + 7) | 17 | 17 | 17 |
| symbols right, of the words with a right candidate | 108/122 (88.5%) | 106/122 (86.9%) | 105/122 (86.1%) |
| meaning right | 99 (76.7%) | 118 (91.5%) | 112 (86.8%) |
| words unanswered | 2 | 0 | 0 |
| fused entries written by the model | 8 | 0 | 9 |
| fused glosses left in the record | 6 | 0 | 2 graded (+1 slot) |
| calls / units asked again / output tokens | 3 / 7 / 8,415 | 1 / 0 / 15,068 | 2 / 7 / 11,717 |

The PARSE line hides two opposite movements: the three `śāriputra` and `śūnyatāyā` are now right (lexicon change 1 and `reconcile_case`), and **six words that were right in both earlier runs are now wrong**: five because the model's own form or number moved them off a right first candidate, one because lexicon change 1 put a vocative first where the name is a compound member.

## 2. DISAGREEMENTS

### 2a. Line 2: every word with a PARSE error in any iteration

"cand." numbers are those of `i3/prompt.txt`. "form" is what the model wrote in call 1 (call 2 where the unit was asked again and that answer was recorded).

| unit.word | surface | i1 / i2 | i3: form written → recorded | reference | verdict | vs i1 / i2 | cause |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 3.1.1 | ārya | 🚹⨀① / 🚹⨀① | "masculine, vocative, singular", number 2 → 🚹⨀⓪ | 🚹⨀① | MODEL WRONG (new) | WORSE / WORSE | the model's own choice: nothing is addressed here; it is the first member of the subject of `vyavalokayati` |
| 3.1.2 | avalokiteśvara | 🚹⨀① / 🚹⨀① | "masculine, vocative, singular", number 1 → 🚹⨀⓪ | 🚹⨀① | MODEL WRONG (new) | WORSE / WORSE | lexicon change 1: candidate 1 is now the vocative (a name, no vowel after it), although the word is a member of one written compound; the model's form copies candidate 1 |
| 3.2.1 | pañca | cand. 1 🚻⨂① / cand. 5 | "masculine, nominative, singular", number 5 → 🚹⨀①(pañca) | 🚹⨂①(pañcan), cand. 3 | MODEL WRONG | SAME / SAME | the form is wrong in number (`skandhāḥ` is plural) and falls on the homonym "spread out" |
| 4.1.2 | śāriputra | 🚹⨀① / 🚹⨀① | "masculine, vocative, singular", 1 → 🚹⨀⓪ | 🚹⨀⓪ | agree | BETTER / BETTER | lexicon change 1; the form says vocative too |
| 4.2.6 | śūnyatāyā | right / 🚺⨀⑥ | "feminine, ablative, singular", 1 → 🚺⨀⑤ | 🚺⨀⑤ | agree | SAME / BETTER | form, gloss and `reconcile_case` all right now |
| 6.1.2 | śāriputra | 🚹⨀① / 🚹⨀① | vocative → 🚹⨀⓪ | 🚹⨀⓪ | agree | BETTER / BETTER | lexicon change 1 |
| 6.1.4 | śūnyatālakṣaṇā | 🚺⨀① / 🚺⨀① | "feminine, nominative, plural", 1 → cand. 3, 🚺⨂① | 🚹⨂①, cand. 2 | MODEL WRONG | SAME (the number is now right, the gender not) | the model sees the plural of `sarvadharmāḥ` and takes -ā for a feminine; it does not know that -āḥ loses its visarga before a voiced sound |
| 6.1.5 | anutpannā | 🚺⨀① / 🚺⨀① | the same → 🚺⨂① | 🚹⨂① | MODEL WRONG | SAME (half better) | same |
| 6.1.6 | aniruddhā | 🚺⨀① / 🚺⨀① | the same → 🚺⨂① | 🚹⨂① | MODEL WRONG | SAME (half better) | same |
| 6.1.7 | amalā | 🚺⨀① / 🚺⨀① | the same → 🚺⨂① | 🚹⨂① | MODEL WRONG | SAME (half better) | same |
| 6.1.9 | vimalā | 🚺⨀① / 🚺⨀① | the same → 🚺⨂① | 🚹⨂① | MODEL WRONG | SAME (half better) | same |
| 6.1.11 | ūnā | 🚺⨀① / 🚺⨀① | the same → 🚺⨂① | 🚹⨂① | MODEL WRONG | SAME (half better) | same |
| 6.1.13 | paripūrṇāḥ | 🚹⨂① / 🚹⨂① (the right choice; 🔽(ta) is the lexicon's) | "feminine, nominative, plural", 1 → cand. 2, 🚺⨂① | 🚹⨂①🔽(ta) | MODEL WRONG (new) + LEXICON | WORSE / WORSE | the model carried its feminine along the series onto the one word whose ending shows the masculine; the mapping obeyed |
| 6.2.2 | śāriputra | 🚹⨀⓪ / 🚹⨀① | vocative (call 2) → 🚹⨀⓪ | 🚹⨀⓪ | agree | SAME / BETTER | lexicon change 1 |
| 7.1.15 | duḥkhasamudayanirodhamārgā | 🚹⨀① / 🚹⨀① | "masculine, nominative, singular", 1 → 🚹⨀① | 🚹⨂①, cand. 2 | MODEL WRONG | SAME / SAME | the form copies candidate 1 |
| 7.1.17 | jñānaṃ | 🚻⨀① / 🚻⨀① | "neuter, accusative, singular", number 1 → cand. 2, 🚻⨀② | 🚻⨀① | MODEL WRONG (new) | WORSE / WORSE | there is no verb in the sentence: every member of the list `na …` is a nominative, and the model wrote nominative for the eighteen others. In call 2 it wrote "nominative" for this word; the first answer was kept |
| 9.1.10 | ukto | 🚹⨀①🔽(ta) / the same | "masculine, nominative, singular", number 2 → 🚹⨀①(ukta) | 🚹⨀①🔽(ta)(ukta) | MODEL WRONG (new) | WORSE / WORSE | two candidates with the same form: 1 the participle (its meaning shown is the entry of the root brū), 2 the adjective "uttered, said, spoken". The model took the one whose meaning it could read; the participle mark is lost |
| 9.2.2, 9.2.3 | gate | 🚹⨀⑦ | "masculine, locative, singular", 1 | 🚺⨀⓪, cand. 3 | MODEL WRONG ×2 | SAME / SAME | the form copies candidate 1, although the model writes "feminine, vocative, singular" for `bodhi` in the same line |
| 9.2.4 | pāragate | 🚹⨀⑦ | the same | 🚺⨀⓪ | MODEL WRONG | SAME / SAME | same |
| 9.2.5 | pārasaṃgate | 🚹⨀⑦ | the same | 🚺⨀⓪ | MODEL WRONG | SAME / SAME | same |
| 10.1.2 | prajñāpāramitāhṛdayasūtraṃ | 🚻⨀① / 🚻⨀① | "neuter, accusative, singular", number 2 → 🚻⨀② | 🚻⨀① | MODEL WRONG (new) | WORSE / WORSE | `iti … samāptam`: "the sūtra is completed"; the subject of the participle, for which the model itself wrote "neuter, nominative, singular". Rule 1's own sentence ("A word in the accusative is … never the subject") was not applied |

PARSE: 12 kept from iteration 2 (`pañca`, the six predicates, 7.1.15, the four of the mantra), 4 mended (`śāriputra` ×3, `śūnyatāyā`), 6 new (`ārya`, `avalokiteśvara`, `paripūrṇāḥ`, `jñānaṃ`, `ukto`, `…sūtraṃ`) = 18.

### 2b. Line 3: every word with a GLOSS or CONV error in any iteration

| unit.word | surface | i1 | i2 | i3 | reference | verdict (i3) | kind | vs i1 / i2 | cause |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.1.1, 1.1.1, 10.1.2 | prajñāpāramitāhṛdayasūtra- | untranslated | “Perfection of wisdom heart sutra” | “the heart of the perfection of wisdom sutra” | “Perfection of Wisdom Heart Sūtra” | BOTH ACCEPTABLE | - | BETTER / SAME | rule 3's new last sentence worked without thinking |
| 0.1.2, 1.2.1 | saṃkṣiptamātṛkā | untranslated | “condensed matrix” | “the condensed matrix” | “short recension” | BOTH ACCEPTABLE | - | BETTER / SAME | same |
| 2.1.2 | sarvajñāya | “the All Knowing” | “to the All Knowing” | “to the All Knowing” | same | agree | - | BETTER / SAME | rule 2 (the preposition with its word); `namaḥ` is “salutation” |
| 3.1.6 | caryāṃ | “in the course” | “in practice” | “the conduct” | “practice” | BOTH ACCEPTABLE | - | BETTER / BETTER | rule 2 ("an accusative takes none") |
| 3.2.4 | tān | “and them” | “them” | “them” | same | agree | - | BETTER / SAME | the entry was a fused echo (`tāṃśca`), taken by its number; its gloss happens to be of `tān` alone |
| 3.2.6 | svabhāvaśūnyān | “empty of inherent existent” | “empty of existent” | “of intrinsic nature empty” | “empty of intrinsic nature” | BOTH ACCEPTABLE (the order is not English: noted) | - | BETTER / BETTER | change 3 of S2: `svabhāva = intrinsic nature` is in rule 5 and `bhāva` is not |
| 4.1.4 | śūnyatā | “is emptiness” | “emptiness” | “emptiness” | same | agree | - | BETTER / SAME | rule 2 (nothing added) |
| 4.1.6 | śūnyatā | “emptiness indeed” | “emptiness” | “emptiness” | same | agree | - | BETTER / SAME | the fused `śūnyatāiva` was refused and the word answered alone in call 2 |
| 4.2.6 | śūnyatāyā | right | “of emptiness” | “from emptiness” | same | agree | - | SAME / BETTER | |
| 4.3.1 | yat | “what form” | “which” | “the form which” | “what” | MODEL WRONG | GLOSS (a) | SAME / WORSE | the fused `yadrūpaṃ` matches neither test of the aligner (it does not begin with `yat`), so it was taken by its number and its gloss kept; call 2 answered `yat` “which”, unused |
| 4.3.6 | yā | “which” | “which” | “the” | “what” | MODEL WRONG (new) | GLOSS (b) | WORSE / WORSE | the model's slip in call 1 (it was building a phrase across the fused words); call 2 answered “which”, unused |
| 5.1.1 | evam | “thus indeed” | “thus” | “thus” | same | agree | - | BETTER / SAME | `evameva` refused, both words answered in call 2 |
| 5.1.2 | eva | unanswered | “indeed” | “even” | “just” | BOTH ACCEPTABLE | - | BETTER / SAME | |
| 6.1.6 | aniruddhā | “unobstructed” | “unobstructed” | “unobstructed” | “unceased” | MODEL WRONG | GLOSS (b) | SAME / SAME | the meaning shown (lexicon, change 6d, not made) |
| 6.2.1 | tasmāt | “therefore, Śāriputra” | “therefore” | “therefore, Śāriputra” | “therefore” | MODEL WRONG | GLOSS (a) | SAME / WORSE | the fused `tasmācchāriputra` does not begin with `tasmāt` (the junction changes the last letter): taken by its number, gloss kept; call 2 answered “therefore”, unused |
| 6.3.6 | rūpaśabdagandharasaspraṣṭavyadharmāḥ | last member dropped | the same | the same (“… tastes, and touches”) | “… tangibles and mental phenomena” | MODEL WRONG | GLOSS (d) | SAME / SAME | rule 2's "renders every member" not obeyed (call 2: “… and touchables”, still five of six) |
| 6.4.3 | manodhātuḥ | “the mind” | “mind” | “mind-sphere” | “mind component” | BOTH ACCEPTABLE for the model; LEXICON stands | - | BETTER / BETTER | both members are rendered, from the dictionary's "sphere of the mind"; `dhātu = component` cannot reach rule 5 while the headword is unexpanded |
| 7.1.6 | vidyākṣayo | “knowledge-exhaustion” | “knowledge's destruction” | “knowledge-exhaustion” | “exhaustion of knowledge” | MODEL WRONG | GLOSS (f) | SAME / WORSE | rule 2's "never as a string of hyphenated words" not obeyed (call 2 wrote “knowledge and exhaustion”, worse) |
| 7.1.8 | avidyākṣayo | “ignorance-exhaustion” | “ignorance's destruction” | “ignorance-exhaustion” | “exhaustion of ignorance” | MODEL WRONG | GLOSS (f) | SAME / WORSE | same |
| 7.1.9 | yāvat | “as long as” | the same | the same | “up to” | MODEL WRONG | GLOSS (b) | SAME / SAME | the meaning shown (change 6d) |
| 7.1.15 | duḥkhasamudayanirodhamārgā | hyphen string | two possessives | “dissatisfaction-origin-cessation-path” | “dissatisfaction, origin, cessation and path” | MODEL WRONG | GLOSS (f) | SAME / SAME | rule 2 not obeyed |
| 8.1.6 | cittāvaraṇaḥ | “mind-covered” | “mind-obscured” | “mind-obscured” | “having obstruction of mind” | MODEL WRONG | GLOSS (f) | SAME / SAME | |
| 8.3.1 | tryadhvavyavasthitāḥ | “… three realms” | “… three worlds” | “… the three realms” | “abiding in three times” | MODEL WRONG | GLOSS (b) | SAME / SAME | the truncated meaning shown (change 6d) |
| 9.1.3 | prajñāpāramitāmahāmantro | untranslated | “the great perfection of wisdom incantation” | “the great mantra of the perfection of wisdom” | “great incantation of the perfection of wisdom” | MODEL WRONG | CONV | BETTER in wording, SAME in kind / WORSE | `mantra = incantation` is in rule 5, with "also where the term is a member of a compound"; the model writes "mantra" in the four compounds and "the incantation" for the simple word two lines on |
| 9.1.4 | mahāvidyāmantro | untranslated | “the great knowledge incantation” | “the great knowledge mantra” | “incantation of great knowledge” | MODEL WRONG | CONV | SAME / WORSE | same |
| 9.1.5 | anuttaramantro | “the unsurpassed mantra” | “… incantation” | “the unrivalled mantra” | “unsurpassed incantation” | MODEL WRONG | CONV | SAME / WORSE | same |
| 9.1.6 | asamasamamantraḥ | “the incomparable mantra” | “… incantation” | “the incomparable mantra” | “incantation equal to the unequalled” | MODEL WRONG | CONV | SAME / WORSE | same |
| 9.1.7 | sarvaduḥkhapraśamanaḥ | “the all-dissatisfaction-pacifier” | “pacifying all dissatisfaction” | “the all-dissatisfaction-pacifying” | “allaying all dissatisfaction” | MODEL WRONG | GLOSS (f) | SAME / WORSE | rule 2 not obeyed |
| 9.2.5 | pārasaṃgate | = `pāragate`'s gloss | the same fault | “gone to the far shore”, = `pāragate`'s | “one gone completely beyond” | MODEL WRONG | GLOSS (d) | SAME / SAME | rule 2's "Words that differ only in a prefix get different glosses" not obeyed |

GLOSS 13: `yat`, `yā`, `aniruddhā`, `tasmāt`, `…dharmāḥ`, `vidyākṣayo`, `avidyākṣayo`, `yāvat`, `…mārgā`, `cittāvaraṇaḥ`, `tryadhva…`, `sarvaduḥkhapraśamanaḥ`, `pārasaṃgate`. CONV 4: the four mantra compounds.

Other glosses that changed, all BOTH ACCEPTABLE: `gambhīrāyāṃ` “in the profound”; `caramāṇo` “practising” (Australian spelling now; `śūnyatālakṣaṇā` is still “characterized”); `anutpannā` “unproduced”; `amalā` “stainless” (no longer the same as `vimalā`'s); `paripūrṇāḥ` “full”; `atrasto` “not afraid”; `anuttarāṃ` “unrivalled”; `ukto` “said”; `tadyathā` “thusly”; articles back on several nouns.

LEXICON words outside the slots (7), unchanged: `paripūrṇāḥ`, `manodhātuḥ`, `prāptitvam`, `viparyāsātikrānto`, `niṣṭhanirvāṇaḥ`, `tryadhvavyavasthitāḥ`, `abhisaṃbuddhāḥ`.

### 2c. The 10 slot tokens (not counted)

`cakṣuḥ`: candidate 2, 🚻⨀①(cakṣus) “eye” (the whole compound was refused as a joined echo; in call 2 the model wrote "neuter, nominative, singular", number 2): as iteration 2, better than iteration 1. `śrotraghrāṇajihvākāyamanāṃsi` answered in call 2. `cittāvaraṇana` “from mind-obscuration non-existence”: the fused entry `cittāvaraṇanāstitvādatrasto` was taken and its gloss kept (the unit was not asked again), `astitvāt` “from non-existence”. `tadrūpam` “the form thus”, `satyamamithyatvāt` “from the truth of non-reality”, `cakṣurdhāturyāvanna`, `jarāmaraṇakṣayo` “ageing and death-cessation” (as iteration 1), `ihaṃ`, `śca`: as before.

## 3. REFERENCE ERRORS

None found. Query 1 of iteration 1 (`ārya` and `avalokiteśvara` marked 🚹⨀① though they are compound members) has become a practical matter: lexicon change 1 now puts the vocative first for `avalokiteśvara`, and the reference's 🚹⨀① is the only thing that calls it wrong. The ruling wanted: a member of a written compound is shown as its stem with the case of the whole (the reference's choice), or the compound is one token. Either way a prior member is never a vocative unless the whole word is.

## 4. ANSWERS TO THE COORDINATOR'S QUESTIONS

**1. Did the `form` field make the model choose? Partly, and for the worse.**

- The model now writes a form for every word, and the form is nearly always one that exists in that word's list (the exceptions are the fused entries, whose form is of the wrong word: "masculine, ablative, singular" for `tasmācchāriputra`). So the mapping has something to work on. But for about 120 of the 133 entries of call 1 the form is simply candidate 1's description.
- It departed from candidate 1's form in 11 entries of call 1: `ārya`, `pañca`, the seven adjectives of 6.1, `jñānaṃ`, `…sūtraṃ`. None of the eleven is right; six are half right (the plural of 6.1). Its number is 1 for 129 of 133 entries: the number still does not follow the form (all eight mappings were needed because the model wrote a form and then "1").
- The 13 recorded parses that are not 1: **1 right** (`cakṣuḥ`, a slot token), **12 wrong**.
  - `ārya` (model's number 2): wrong. No one is addressed; it is the first member of the subject.
  - `pañca` (model's number 5): wrong as in iteration 2: singular, and the wrong word.
  - The six of 6.1 (mapped, 1 → 3): feminine nominative plural. The plural is right (they agree with `sarvadharmāḥ`), the gender wrong: wrong, but nearer than the feminine singular of iterations 1 and 2.
  - `paripūrṇāḥ` (mapped, 1 → 2): wrong; candidate 1, the masculine plural, was right.
  - `jñānaṃ` (mapped, 1 → 2): wrong. A list of nominatives with `na` and no verb; in call 2 the model itself wrote nominative.
  - `ukto` (model's number 2): the same form, the candidate without the participle mark: wrong symbols.
  - `…sūtraṃ` in 10.1 (model's number 2): wrong. It is the subject of `samāptam`.
- `avalokiteśvara` is a fourteenth changed word that the count of "not 1" does not show: its parse is 1, but candidate 1 is now the vocative (lexicon change 1), and the model's form agrees with it. Wrong.
- **Better or worse than the lexicon's first candidate?** Worse. With this run's lists, candidate 1 everywhere would give 13 PARSE errors (`avalokiteśvara`, `pañca`, the six of 6.1, 7.1.15, the four of the mantra); the model with the form mapping gives 18. It mended none of the 13 and added five (`ārya`, `paripūrṇāḥ`, `jñānaṃ`, `ukto`, `…sūtraṃ`). The four words that are better than in iteration 2 are the lexicon's and `reconcile_case`'s doing, not the form's (though the model's forms for them are right too: "vocative" three times, "ablative" once).
- Why: without thinking, the form is written from the look of the word, not from the sentence: -ā is "feminine", -aṃ may be "accusative", a name may be "vocative". The mapping then gives these guesses force they did not have when the number was always 1. The field does what was asked of it (the form now decides); what it shows is that this model, unthinking, has no grammar to put in it.

**2. Glosses.** GLOSS 25 → 10 → 13; CONV 5 → 1 → 4. Without thinking, the new prompt and code recover about two thirds of what thinking gave.

- Worked: rule 3 (all five titles translated, as with thinking); rule 2's preposition sentences (`sarvajñāya`, `caryāṃ`: the latter better than in both earlier runs) and "add nothing" (no "is"); the glossary across members (`svabhāva`: the one CONV error of iteration 2 is gone); Australian spelling in one of two places.
- Did not work: rule 2's "every member … never as a string of hyphenated words" (four hyphen strings, as in iteration 1; the last member of 6.3.6 still dropped); "words that differ only in a prefix" (`pārasaṃgate`); rule 5's "also where the term is a member of a compound" for `mantra` (4 CONV, as in iteration 1; thinking had mended them).
- Not the prompt's: two fused glosses kept by the aligner (`yat`, `tasmāt`) and the slip “the” for `yā`, all three answered rightly in call 2 and not used; three wrong senses that come from the meanings shown (`aniruddhā`, `yāvat`, `tryadhva`).

**3. The aligner.**

- The model still wrote the sentence's spelling: 9 fused entries in call 1 (`tāṃśca`, `śūnyatāiva`, `rūpānna`, `yadrūpaṃ`, `evameva`, `tasmācchāriputra`, `cakṣuḥśrotra…`, `yāvanna`, `cittāvaraṇanāstitvādatrasto`). The new header did not change that.
- **Refused as joined echoes: 3** (`śūnyatāiva`, `evameva`, `cakṣuḥśrotraghrāṇajihvākāyamanāṃsi`), leaving 5 words without an answer. **Not refused: 6**, because the test is "the echo begins with the listed word": where the junction changes the listed word's last letter (`tān`/`tāṃ-`, `rūpāt`/`rūpān-`, `yat`/`yad-`, `tasmāt`/`tasmāc-`, `yāvat`/`yāvan-`) neither test matches, the entry is taken by its number, and its gloss stands for the first word. (`cittāvaraṇanāstitvādatrasto` was also kept, for `cittāvaraṇana`; by the code as I read it, it should have been refused: worth a look.)
- The 7 units were asked again for 9 words: the 5 refused ones (4.1 `śūnyatā`; 5.1 `evam`, `eva`; 6.3 `cakṣuḥ`, `śrotra…`) and 4 second parts that a fused entry accepted by number had left without an entry (4.2 `na`, 4.3 `rūpaṃ`, 6.2 `śāriputra`, 7.1 the tenth word `na`).
- Every one of the 9 was answered on its own in call 2, with the listed spelling: the sentence that names the missing words works. Call 2 contains no fused entry at all.
- What is still wrong: call 2 answers the whole unit again, and only the missing words are taken from it. So the fused first parts keep their call-1 gloss (`yat` “the form which”, `tasmāt` “therefore, Śāriputra”), and so do call-1 slips that call 2 corrected (`yā`, `jñānaṃ`). The second answers are not better everywhere (`vidyākṣayo` “knowledge and exhaustion”), so "take all of call 2" is not the remedy; "take call 2 for a word whose first entry was fused" is.

## 5. CHANGES

### New in this iteration

**N5. Aligner: recognise a joined echo by the source word, not by its first letters (2 GLOSS, 1 slot gloss; and it removes the cause of 4 of the 9 words asked again).** The tokeniser knows which written word of the sentence each listed part came from. An entry whose echo is the written word of two or more listed parts (or any echo longer than the listed word and equal to it up to its last letter, to allow for the junction) is a joined echo: refuse it for the first part as now, whatever the junction did to the last letter. And for a word whose first entry was refused or fused, the answer of the asking-again pass is the one recorded. Evidence: section 4, answer 3. Risk: small; a clipped or junction-spelt echo of one word (`tasmāc` for `tasmāt`) must still be accepted, which the "two or more parts" test keeps.

**N6. Prompt: show the sentence as its listed words (the 9 fused entries, and one call in two).** The model copies the spelling it sees in the unit's own line. Print each unit's heading as the listed words with spaces between them (the split spelling), and leave the original spelling to "The whole text, for context" above, which is there already. Evidence: 9 fused entries in call 1 with the header's new instruction; none in call 2, where the words were named one by one; none in iteration 2 with thinking. Risk: the model no longer sees the junctions in the unit line (it has them in the whole text); a wrong cut by the lexicon is then shown as if it were the text, so keep the original line where a word could not be analysed.

**N7. `form` mapping: do not let a guessed form override a first candidate unless the model's own number agrees (5 new PARSE errors against 0 gains).** Three ways, in my order of preference:
 (a) keep the field (it costs little and is the only place the grammar can go) but apply the mapping only when thinking is on for Stage 2, where iteration 2 showed the forms named are right; with thinking off, record the form and keep the number;
 (b) or apply the mapping only where the form differs from candidate 1 in a way the sentence supports by a check the code can make (the form's case, number and gender are those of another word of the unit that it would agree with), which is change 3(b) done in code;
 (c) at the least, never map to a candidate of another lemma or to one that differs only by lacking a mark (the `ukto` case is the model's number, not the mapping, but the same guard applies: of two candidates with the same form, the one carrying the participle or compound analysis stands).
 Evidence: answer 1. Risk of (a): none against iteration 1's baseline; it gives up the half gain of 6.1's plural.

**N8. Lexicon change 1, amended: not for a member of a written compound (1 PARSE).** A name that the lexicon has cut out of one written word and that is not its last part has no "next word": it is a compound member; the vocative is not moved in front of it (and it should not be offered as a nominative with a lost visarga either). Evidence: `avalokiteśvara` in 3.1, right in iterations 1 and 2, wrong now; the scans of `lexicon/change-1.md` could not see it because the author's page has the other edition's single token. Another text: any `ārya-X-bodhisattva` or `X-tathāgata` title compound. Risk: none for the six improvements recorded (all free-standing words).

**N9. Lexicon: one candidate for one form of one word (1 PARSE).** `ukto` is offered twice with the same form, once as the participle and once as an adjective without the mark; `abhisaṃbuddhāḥ` twice under two spellings of the stem. Merge readings that differ only in the dictionary entry they come from: keep the participle analysis and show the plain sense ("uttered, said, spoken") as its meaning. It belongs with change 6(c) and 6(d). Risk: a real homonym pair (a participle and a noun of another sense) must stay two; merge only when the stem and the form are identical and one entry is the root's.

**N10. Checker: a glossary stem left in the gloss as an English word (4 CONV).** Where a token's terms include a glossary stem and the gloss contains that stem itself as a word ("mantra"), replace it by the rendering ("incantation"). The checker already does this for the listed alternatives; the untranslated stem is the commonest alternative of all. Evidence: 9.1.3 to 9.1.6 in iterations 1 and 3; rule 5's new clause did not move the model. Risk: stems that are also the rendering or an accepted English word of the glossary's own (`bodhisattva = bodhisattva`, `Buddha`): skip where stem and rendering are the same; do not touch a name or honorific.

### Earlier changes: value and order after this run

- **i1 change 2 / N2 (the `form` field):** made, and measured: without thinking it makes line 2 worse (18 against the 13 of "always candidate 1"). Its value now depends on N7. It has not been run with thinking on, which is where iteration 2 says it should pay.
- **i1 change 3(a):** made; 3 words mended, 1 broken (N8).
- **i1 change 3(b) (agreement with a noun of fixed gender) and 3(c) (regular before irregular; the rare homonym of a numeral last):** not made, and now clearly the first thing to do: they cover `pañca`, the six of 6.1 and 7.1.15, 8 of the 18 PARSE errors, which neither thinking nor the form field has touched in three runs. The model's "feminine plural" for 6.1 shows why it must be the lexicon: the fact needed (a lost visarga before a voiced sound) is exactly what the model does not know.
- **i1 change 1 (the listed word):** made; half works (N5, N6 complete it).
- **i1 change 4 and N3 (glossary across members; rule 5):** the code half works (`svabhāva`); the prompt half does not without thinking (N10 does it in code).
- **i1 change 5 and N4 (rule 2):** half works (prepositions, nothing added, titles); the compound sentences are not obeyed without thinking. No further wording proposed: the same sentence was obeyed with thinking and without the rule in iteration 2, so this is the model's limit, not the wording's.
- **N1 (`reconcile_case`):** made; right in its one case.
- **i1 change 6 (lexicon tokens and meanings):** not made; unchanged in value: 17 LEXICON words and the three wrong senses. N9 joins it.
- **Thinking:** this run says more clearly than iteration 2 that Stage 2's quality on this model comes from thinking for line 3 and from the lexicon's order for line 2. The measurement still missing is S2 with thinking on.

Order I would take now: 3(b) and 3(c); N7(a) and N8 (both remove errors this run added); N5 and N6; N10; then one run of the same code with thinking on; then change 6 with N9.

## 6. MODEL NOTES

- JSON valid in both calls, `finish: stop`; every entry has `form` before `parse`, in the list's own vocabulary.
- The form is candidate 1's description for about nine entries in ten; where it departs it is a guess from the word's ending (-ā feminine, -aṃ accusative, a name vocative) and was right in none of eleven.
- The number is still 1 for 129 of 133 entries: writing the form first did not make the number follow it.
- Without thinking it again copies the sentence's spelling at every junction (9 entries); told which words lacked an entry, it answers each alone and correctly.
- It writes a different form or gloss for the same word in the two calls (`jñānaṃ` accusative then nominative; `yā` “the” then “which”; `na` “no” then “not”): its answers without thinking are not stable.
- Rules that name a simple act are obeyed (translate titles, keep the preposition with its word, add no "is"); rules about compounds are not (hyphen strings, a dropped member, "mantra" inside a compound).
- Names and honorifics bare, no parenthetical glosses, as before.
- With two candidates of the same form it picks the one whose meaning shown is plain English (`ukto`).

## 7. STOP?

**No.** 8 of the 18 PARSE errors wait on lexicon changes 3(b) and 3(c); 6 were added by this run's own changes and have named remedies (N7, N8, N9); the fused glosses and the mantra compounds have code remedies (N5, N6, N10); the 17 LEXICON words and three wrong senses wait on change 6; and S2 has not yet been run with thinking on.
