# Stage 2 review: Prajñāpāramitāhṛdayasūtra, gemma4:26b-mlx, iteration 7 (thinking off; S5: strict `lexicon` policy, rule 2's compound sentence back, ten particles with their own senses, `atrasto` one candidate)

Reviewed: `i7/run/report.md`, `i7/run/stage2.json`, `i7/run/calls.jsonl` (the one reply as written), `i7/prompt.txt`, `i7/disagreements.md`, `i6/changes.md`, against the reference, the author's interlinear and the six earlier reviews. Counting as in iteration 6: 135 words graded, 4 slot tokens set aside. Nothing was changed but this file; no model was run.

## 1. VERDICT

`VERDICT:` 139 model words (reference 140); 135 graded, 4 lexicon slot tokens set aside. Model errors: **PARSE 0** (i6: 3; i4, i5: 17), **GLOSS 8** (i6: 12; i4, i5: 8), **CONV 1** (i6, i5, i4: 0); 9 distinct words (i6: 15; i4: 22; i5: 23). **LEXICON 11** (4 slots + 7 words, as in iteration 6). **Reference errors found: 0.** Agreement with the reference on the graded words: **symbols 128/135 = 94.8%** (i6: 92.6%; i4, i5: 83.2%); **meaning 126/135 = 93.3%** (i6: 91.1%; i4, i5: 93.9%); both right 121/135 = 89.6% (i6: 85.2%; i4: 80.2%).

| | i4 (off, S3) | i5 (thinking, S3) | i6 (off, S4) | i7 (off, S5) |
| --- | --- | --- | --- | --- |
| graded words | 131 | 131 | 135 | 135 |
| PARSE | 17 | 17 | 3 | 0 |
| GLOSS | 8 | 8 | 12 | 8 |
| CONV | 0 | 0 | 0 | 1 |
| LEXICON (slots + words) | 7 + 6 | 7 + 6 | 4 + 7 | 4 + 7 |
| symbols right | 83.2% | 83.2% | 92.6% | 94.8% |
| symbols right, of the words with a right candidate | 109/125 | 109/125 | 125/128 | 128/128 |
| meaning right | 93.9% | 93.9% | 91.1% | 93.3% |
| both lines right | 80.2% | 79.4% | 85.2% | 89.6% |
| seconds | 246 | 721 | 236 | 247 |

The best run of the seven. Line 2 has no error left that is not a gap in the lexicon; line 3 is at iteration 4's level by other words.

## 2. DISAGREEMENTS

### 2a. Line 2

Every graded word whose right reading the lexicon offers has the reference's symbols: **PARSE 0.** Against iteration 6: `yat`, `sā`, `yā` are right again (BETTER; as in iterations 4 and 5); every other word of 2a of the iteration 6 review is the SAME (right): `ārya`, `avalokiteśvara`, `pañca`, `śāriputra` ×3, `śūnyatāyā`, the six predicates of 6.1, `…mārgā`, `jñānaṃ`, `samyaksaṃbodhim`, `ukto`, the four words of the mantra, `…sūtraṃ`, `samāptam` (all BETTER than iterations 4 and 5 except the pronouns and `śāriputra`, `śūnyatāyā`, `avalokiteśvara`, which were right there too).

The model's number named another candidate for 3 words, and candidate 1 was kept for all three:

| unit.word | surface | the model's form and number | candidate 1 (kept) | reference | the model against candidate 1 |
| --- | --- | --- | --- | --- | --- |
| 3.1.1 | ārya | "masculine, vocative, singular" #2 | 🚹⨀① | 🚹⨀① | wrong |
| 3.2.1 | pañca | "masculine, accusative, plural" #4 | 🚹⨂① | 🚹⨂① | wrong |
| 10.1.2 | prajñāpāramitāhṛdayasūtraṃ | "neuter, accusative, singular" #2 | 🚻⨀① | 🚻⨀① | wrong |

The same three guesses as in iterations 4, 5 and 6. (The pronouns of 4.3 got number 1 this time: the model's numbers for them in iteration 6 were chance.)

The 7 words whose symbols differ are all LEXICON (no candidate has the reference's symbols), SAME as iteration 6:

| unit.word | surface | i7 | reference | what is missing |
| --- | --- | --- | --- | --- |
| 6.1.13 | paripūrṇāḥ | 🚹⨂①(paripūrṇa) | 🚹⨂①🔽(ta)(paripūrṇa) | the participle mark |
| 7.1.19 | prāptitvam | 🚻⨀①🔽(tva)(prāptitva) | 🚻⨀①🔽(tva)(prāpti) | the base as the stem shown |
| 8.2.4 | viparyāsātikrānto | 🚹⨀①🔽(ta)🆎(viparyāsa+atikrānta) | 🚹⨀①🆎(viparyāsa+atikrānta) | 🔽(ta) on a compound (the author's ruling) |
| 8.2.5 | niṣṭhanirvāṇaḥ | 🆎(niṣṭha+nirvāṇa) | 🆎(niṣṭhā+nirvāṇa) | the first member's stem (the author's ruling) |
| 8.3.1 | tryadhvavyavasthitāḥ | 🚹⨂①🔽(ta)🆎(tryadhva+vyavasthita) | 🚹⨂①🆎(tri+adhvan+vyavasthita) | `tryadhva` unexpanded; 🔽(ta) on a compound |
| 8.3.7 | abhisaṃbuddhāḥ | 🚹⨂①(abhisambuddha) | 🚹⨂①🔽(ta)(abhisaṃbuddha) | the participle mark; the text's spelling of the stem |
| 9.2.5 | pārasaṃgate | 🚺⨀⓪🔽(ta)🆎(pāra+saṃgata) | 🚺⨀⓪🆎(pāra+saṃgata) | 🔽(ta) on a compound |

### 2b. Line 3: every word with a GLOSS or CONV error in iterations 4 to 7

| unit.word | surface | i4 | i5 | i6 | i7 | reference | verdict (i7) | kind | vs i4 / i5 / i6 | cause |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4.1.7 | eva | “is” | “only” | “indeed” | “is” | “itself” | MODEL WRONG | GLOSS (g) | SAME / WORSE / WORSE | the meaning shown begins "indeed;" and rule 2 says "an indeclinable is glossed by its own meaning, never by a verb": both were there in iteration 6 too. The model reads the split heading as an English sentence |
| 5.1.2 | eva | “are” | “only” | “indeed” | “are” | “just” | MODEL WRONG | GLOSS (g) | SAME / WORSE / WORSE | same |
| 5.1.3 | vedanāsaṃjñāsaṃskāravijñānāni | right | right | right | “feelings, appreceptions, mental constructions, and consciousnesses” | “feeling, apperception, …” | MODEL WRONG (new) | CONV | WORSE ×3 | the glossary's word misspelt; the checker corrected the same misspelling in the simple word `saṃjñā` (6.2) and not inside the compound's gloss |
| 6.1.6 | aniruddhā | “unobstructed” | the same | the same | the same | “unceased” | MODEL WRONG | GLOSS (b) | SAME ×3 (all seven runs) | the meaning shown |
| 6.3.5 | rūpaśabdagandharasaspraṣṭavyadharmāḥ | five of six | all six | five of six | “forms, sounds, smells, tastes, and touches” | six | MODEL WRONG | GLOSS (d) | SAME / WORSE / SAME | the last member dropped (six runs of seven) |
| 6.4.3 | yāvat | (slot) | (slot) | “as long as” | “as far as” | “up to” | BOTH ACCEPTABLE | - | BETTER than i6 | N21 |
| 7.1.6 | vidyākṣayo | right | “knowledge exhaustion” | the same | “exhaustion of knowledge” | the same | agree | - | SAME / BETTER / BETTER | N20 |
| 7.1.8 | avidyākṣayo | right | “ignorance exhaustion” | the same | “exhaustion of ignorance” | the same | agree | - | SAME / BETTER / BETTER | N20 |
| 7.1.9 | yāvat | “until” | “until” | “as long as” | “as far as” | “up to” | BOTH ACCEPTABLE | - | BETTER ×3 | N21 |
| 7.1.13 | jarāmaraṇakṣayo | “cessation of ageing and death” | “ageing and death exhaustion” | the same | “cessation of ageing and death” | “exhaustion of ageing and death” | BOTH ACCEPTABLE (noted: "cessation" is the glossary's word for nirodha; kṣaya is "exhaustion" two words before) | - | SAME / BETTER / BETTER | N20 |
| 7.1.15 | duḥkhasamudayanirodhamārgā | three things “of dissatisfaction” | the reference's list | a garble | “dissatisfaction's origin, cessation, and path” | “dissatisfaction, origin, cessation and path” | MODEL WRONG (near) | GLOSS (d) | SAME / WORSE / BETTER in wording | four things; the first made the owner of the other three (as in iteration 4) |
| 8.1.5 | cittāvaraṇaḥ | “mind-covered” | “mind covering” | “mind-obscured” | “mind-obscured” | “having obstruction of mind” | MODEL WRONG | GLOSS (f) | SAME ×3 (all seven runs) | |
| 8.3.1 | tryadhvavyavasthitāḥ | “… three realms” | the same | the same | “established in the three realms” | “abiding in three times” | MODEL WRONG | GLOSS (b) | SAME ×3 (all seven runs) | the truncated meaning shown |
| 9.1.7 | sarvaduḥkhapraśamanaḥ | right | “all dissatisfaction pacifying” | “the all-dissatisfaction pacifier” | “the pacifier of all dissatisfaction” | “allaying all dissatisfaction” | BOTH ACCEPTABLE | - | SAME / BETTER / BETTER | N20 |
| 9.2.5 | pārasaṃgate | = `pāragate`'s | the same | the same | “gone to the far shore”, = `pāragate`'s | “one gone completely beyond” | MODEL WRONG | GLOSS (d) | SAME ×3 (all seven runs) | |

GLOSS 8: `eva` ×2, `aniruddhā`, `…dharmāḥ`, `…mārgā`, `cittāvaraṇaḥ`, `tryadhva…`, `pārasaṃgate`. CONV 1: “appreceptions”.

Glosses that changed and are BOTH ACCEPTABLE in both runs: `pṛthak`, `pṛthag` “separate”; `paripūrṇāḥ` “complete”; `atrasto` “unafraid”; `anuttarāṃ`, `anuttaramantro` “unsurpassed” (the reference's word); `tadyathā` “namely” (the reference's word). The checker again has “incantation” for the model's "mantra" in the four compounds, and “apperception” for its "appreception" in 6.2. `na` is “not” in the lists where the reference has “no” (the script's largest block of differing glosses; both are the senses now shown). Still “characterized”.

### 2c. The 4 slot tokens (not counted)

`tadrūpam` “is thus formed” (a copula again, as in iteration 4); `cittāvaraṇana` “mind-obscuration”, `astitvāt` “from the reality of” (still the opposite of nāstitva); `satyamamithyatvāt` “from the truth of non-falsehood”.

## 3. REFERENCE ERRORS

None found. The one question of wording stands (“gone one”, “one gone beyond” against the author's and the model's “gone”, “gone beyond”).

## 4. ANSWERS TO THE COORDINATOR'S QUESTIONS

**1. Line 2.** PARSE 0. No graded word has a wrong reading where the lexicon has the right one: its first candidate is right for all 128 such words. The 7 words that still differ in symbols are gaps in the lexicon's analysis, not in its order (table in 2a; the general change for each is in answer 3). The model's number named another candidate for 3 words (`ārya` vocative, `pañca` accusative, `…sūtraṃ` accusative) and was wrong against candidate 1 in all three, as in every run since iteration 4. Over the seven runs the model's own choice has been right against the lexicon's first candidate twice in some sixty departures.

**2. Glosses.** GLOSS 8, CONV 1 (i4: 8, 0; i5: 8, 0; i6: 12, 0).

- **N20 mended the four compounds:** `vidyākṣayo`, `avidyākṣayo` (the reference's glosses), `jarāmaraṇakṣayo`, `sarvaduḥkhapraśamanaḥ`. `…mārgā` is back to iteration 4's near miss (three things owned by the first).
- **N21 mended `yāvat`** in both places (“as far as”).
- **`eva` is not “indeed”: it is “is” (4.1) and “are” (5.1) again**, exactly as in iteration 4, and the slot `tadrūpam` has its copula back. The prompt for these words is the same as in iteration 6, where all three were right: the meaning shown begins with "indeed", and rule 2 forbids a verb for an indeclinable. So iteration 6's "indeed" was not the rule working; it was one outcome of an unstable choice.
- **Is the instability the whole of what remains? No.** Three things are left that a general change would mend, none of them in the prompt's wording (which the model has now been shown to obey or not from run to run):
  - `eva` (2 words, and the slot): a rule of the checker, not of the prompt (N23 below): a particle of the language's table whose gloss is a form of "to be" takes the table's own sense. And show a table particle's own sense alone, without the dictionary's paragraph after it (N24).
  - “appreceptions” (1): the checker's replacement of a misspelt glossary word should reach inside a compound's gloss (N27).
  - the dropped member (`…dharmāḥ`) and the repeated gloss (`pārasaṃgate`): both can be detected in code and asked again once (N25, N26); whether the model then answers rightly is not known.
- What is the model's own, and no rule has moved in seven runs: `cittāvaraṇaḥ` (a calque every time) and the relation in `…mārgā` (right once, with thinking).
- What is the lexicon's: `aniruddhā`, `tryadhva…` (the meanings shown).
- The script's 66 differing glosses are wording (about twenty "not" for "no", the vocatives' "gone" for "gone one", articles); the errors are the 9.

**3. The slots, and what is left of change 6.**

- Graded since iteration 6 and still right: `ihaṃ`, `cakṣurdhātuḥ`, `yāvat`, `na`; earlier `cakṣuḥśrotra…`, `jarāmaraṇakṣayo`. Still slots (4 tokens): `tadrūpam`; `cittāvaraṇana` + `astitvāt`; `satyamamithyatvāt`. Nothing moved in this run (the lexicon change was `atrasto` only).
- Left, most valuable first, with the general change for each:
  1. **`cittāvaraṇa` + `nāstitva`** (line 3 says the opposite of the text). The cut `citta + avara + nanā | astitvāt` wins over `citta + āvaraṇa + nāstitva`. General change: among the cuts of one written word, one that keeps it a single compound of dictionary headwords joined by a regular vowel junction (a + ā, a + a) outranks one that ends a word inside it and leaves members that are rare lexicographers' words (a number-word, a letter-name, an entry marked L.); and a word ending in an ablative -tvāt is first tried as one abstract of the whole compound. Scan the Diamond and the MMK (their -tva and -tā abstracts) before and after.
  2. **`tadrūpam`** (line 3 hides "that is form"). General change: offer the pronoun + word reading beside a dictionary compound whose first member is a pronoun stem (tad-, etad-, yad-, kim-), and put it first when the unit has a relative pronoun for it to answer (`yā … tad°`) or the second part also stands free in the same unit (`rūpaṃ`). Other texts: `yad … tad eva`, `yaḥ … tatsvabhāvaḥ`; risk: real tad-compounds (`tadanantaram`, `tadyathā`) where no relative precedes, which the condition keeps.
  3. **`satyam` + `amithyatvāt`.** The cut `sat + yama + mithyatva` wins. General change: a cut at a final -m before a vowel, both sides being headwords (one of them with the privative a-), outranks a cut into three members of which the middle one is a homonym of a common word's ending; the DCS frequency of `satya` against `sat + yama` should already say so. This is the "-m junction" already on the list in CLAUDE.md.
  4. **The meanings shown** (2 GLOSS errors, wrong in all seven runs). `aniruddha`: for a reading analysed as na + participle, show "not" + the participle's own first sense, not the entry of a lexicalised adjective or name. `tryadhva`: expand a numeral-first compound the dictionary enters whole (dvi-, tri-, catur- + noun) into its members, so that `adhvan` "time, road" is shown; or begin a member's meaning after its leading variants and brackets (the entry is cut off at "in comp., of").
  5. **🔽(ta) on a participle of a prefixed root** entered as an adjective (`paripūrṇa`, `abhisaṃbuddha`; other texts `saṃskṛta`, `pratipanna`, `samāpanna`): where vidyut derives the stem as prefix + root + kta, the reading is a past participle. Symbols only.
  6. **The stems shown:** an abstract in -tva or -tā shows its base (`prāpti`) with the affix; a stem is shown in the nasal spelling of the text (`abhisaṃbuddha`). Symbols only.
  7. **For the author's ruling, not a change:** 🔽(ta) on a compound whose last member is a participle (3 words here; the Heart's tab says no, the Diamond's yes); `niṣṭha` or `niṣṭhā` as the first member.

## 5. CHANGES

### New in this iteration

**N23. Checker: a table particle glossed by a verb takes its own sense (2 GLOSS, 1 slot gloss in part).** Where a token's reading is an indeclinable of the language's particle table and its gloss is a form of "to be" (is, are, was, were, be), the gloss is replaced by the table's first sense. Evidence: `eva` “is”/“are” in iterations 4 and 7 with the rule and the meaning in the prompt; right in 6 by chance. Risk: none for a particle; it does not touch a verb such as `asti`.

**N24. A table particle shows its own sense only.** `eva (indeclinable) — indeed; 1 eva after kaścid, has extreme indefinitizing force, some … or other (not only unnamed …` becomes `eva (indeclinable) — indeed, just, only`. The dictionary's paragraph adds 30 words of noise to the commonest words of a text (about twenty `na`, two `eva`, `ca`, `iti` here): a shorter prompt, and nothing for the model to wander in. Risk: a BHS-special sense of a particle is no longer shown; add it to the table where it matters.

**N25. Code: a compound whose gloss lists fewer things than it has members is asked again once (1 GLOSS, six runs of seven).** For a token analysed as n members whose gloss is a list (commas and "and"), count the items; if fewer than n, ask that word again, naming the number of members ("this compound has 6 members; gloss all 6"). Risk: a compound that is not a list (a determinative with an adjective) must not be counted: apply only where the gloss itself is a list and n ≥ 3. Whether the model then complies is unmeasured.

**N26. Code: two different words of one unit with the same gloss are asked again once (1 GLOSS, all seven runs).** Where two tokens of a unit have different stems or members and identical glosses, ask the pair again with rule 2's sentence. Risk: true synonyms in a list (`amalā`, `vimalā` came out identical once and that was acceptable); so it is a question to the model, never a correction.

**N27. Checker: a misspelt glossary rendering inside a longer gloss (1 CONV).** The correction that turned "appreception" into "apperception" for the simple word should apply to any word of a gloss within one or two letters of a rendering that the token's terms call for. Risk: an English word close to a rendering ("form"/"from"): require the same first letter and a length of six or more.

**N28. With the strict policy, the model no longer needs to be asked for `form` and `parse`.** They are a third of the output (two fields of four on 139 words) and decide nothing. Keep them under the `model` and `words` policies and for a measuring run (the default model, plan J1); under `lexicon` drop them from the answer's form and from rule 1, which then reads as a statement of what the form shown is. Expected: a shorter, faster call and a model with one job. Risk: the gloss may lean on the form the model wrote for itself (the preposition of a case); candidate 1's form is in the list beside the word, and a short measure (this text, once) will show whether line 3 moves. It is a further step in the design change already reported to the author.

### Earlier changes after this run

- **N18/N19 (closed-class words):** overtaken by the strict policy; the three pronouns are right. They matter again only under the `words` policy.
- **N20, N21, N22:** made; all their targets are right.
- **N16 (the policy):** now strict; PARSE 0. Its evidence is complete for this model.
- **Change 6:** unchanged; it is now 11 of the 20 words that differ from the reference in either line, and the only source of symbols that differ.
- **Thinking:** unchanged (off).

Order I would take: N23 with N24 and N27 (code, certain gains); change 6 items 1 to 4 (meaning), then 5 and 6 (symbols); N25 and N26 (uncertain gains, cheap); N28 after the others, with its own measuring run.

## 6. MODEL NOTES

- JSON valid, one call, `finish: stop`, 8,390 output tokens, 247 s; every entry echoes its listed word; nothing asked again.
- Its number differs from candidate 1 for the same three words in four runs running, wrongly each time; otherwise its form and number are candidate 1's.
- The compound sentence with its example was obeyed at once ("exhaustion of knowledge", "the pacifier of all dissatisfaction"): an example in the rule moves this model more than the rule's words.
- A particle's gloss is not stable: `eva` “is”/“are” in two runs, “indeed” in one, with the same prompt for that word.
- It misspells a glossary word the same way twice in one reply ("appreception").
- It still writes "mantra" inside compounds; the checker mends it.
- Wrong in all seven runs: `aniruddhā`, `cittāvaraṇaḥ`, `tryadhva…`, `pārasaṃgate`; in six of seven: the sixth member of 6.3.5.

## 7. STOP?

**No**, but the end is near: nothing is left for the prompt's wording, and line 2 has nothing left but the lexicon's gaps.

A general change could still fix:
- **In the code (4 words certain, 2 uncertain):** `eva` ×2 (N23), “appreceptions” (N27); perhaps `…dharmāḥ` (N25) and `pārasaṃgate` (N26).
- **In the lexicon (2 GLOSS, 4 slot tokens, 4 words of symbols):** `aniruddhā`, `tryadhva…` (the meanings shown); `cittāvaraṇa` + `nāstitva`, `tadrūpam`, `satyam` + `amithyatvāt`; 🔽(ta) on `paripūrṇa` and `abhisaṃbuddha`; the stems of `prāptitvam` and `abhisaṃbuddhāḥ`.
- **In the prompt:** nothing I can name. The remaining prompt-sensitive glosses vary from run to run under the same words.

What no general change reaches:
- **The model's limit (thinking off):** `cittāvaraṇaḥ`; the relation of the members in `…mārgā`; the instability of a gloss from run to run.
- **The author's rulings:** the strict parse policy (a change to "Stage 2's model chooses the parse", reported); 🔽(ta) on a compound ending in a participle (`viparyāsātikrānto`, `tryadhvavyavasthitāḥ`, `pārasaṃgate`); `niṣṭha` or `niṣṭhā`; the members `ārya` and `avalokiteśvara` as 🚹⨀①.
- **The reference:** no error in seven iterations; the wording “gone one” against “gone”.

**Before the Stage 2 output is frozen as Stage 3's input, I would want measured:**
1. **The same code and prompt run twice more with other seeds**, to know how much of line 3 is chance: which glosses are the same in all three runs and which move (`eva`, the compounds, `yāvat` have each flipped between runs on an unchanged prompt for that word). The frozen file should be a run whose errors are the stable ones, and Stage 3's loop should know which words are unstable.
2. **The slots' effect on Stage 3:** the three places where line 3 is wrong because the lexicon's cut is wrong (8.2 "from the reality of", 4.3 "is thus formed", 9.1) are the ones most likely to pull Stage 3's sentence away from Stage 1's; either mend them first (change 6, items 1 to 3) or mark them in the frozen file as unreliable.
3. **The default model once, with its numbers recorded** (plan J1): whether `qwen3.8:27b-mlx` beats candidate 1 where this model never did, before the strict policy is fixed for the final run.
