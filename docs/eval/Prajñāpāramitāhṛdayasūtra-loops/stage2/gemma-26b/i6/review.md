# Stage 2 review: Prajñāpāramitāhṛdayasūtra, gemma4:26b-mlx, iteration 6 (thinking off; S4: parse policy `lexicon`, rule 2 reworded, a particle's own meaning shown, seven more lexicon changes)

Reviewed: `i6/run/report.md`, `i6/run/stage2.json`, `i6/run/calls.jsonl` (the one reply as written), `i6/prompt.txt` (this run's candidate lists), `i6/disagreements.md`, `i5/changes.md`, against the reference, the author's interlinear and the five earlier reviews. Counting as before; former slot tokens are graded where the lexicon now offers the right reading. Nothing was changed but this file; no model was run.

## 1. VERDICT

`VERDICT:` 139 model words (reference 140); **135 graded**, 4 lexicon slot tokens set aside. Model errors: **PARSE 3** (i4: 17, i5: 17; i1 to i3: 14, 16, 18), **GLOSS 12** (i4: 8, i5: 8; 25, 10, 13), **CONV 0** (0, 0; 5, 1, 4); 15 distinct words (i4: 22, i5: 23). **LEXICON 11** (4 slots + 7 words; i4 and i5: 7 + 6). **Reference errors found: 0.** Agreement with the reference on the graded words: **symbols 125/135 = 92.6%** (i4, i5: 83.2%); **meaning 123/135 = 91.1%** (i4, i5: 93.9%); both right 115/135 = 85.2% (i4: 80.2%, i5: 79.4%).

The slots:
- **Mended and graded now (4 words):** `ihaṃ` (⏏️(iha), right); `cakṣurdhātuḥ`, `yāvat`, `na` (the former `cakṣurdhāturyāvanna`, now the reference's three words, symbols right). The editor's `śca` is no longer a word, as in the reference.
- **Still slots (4 tokens):** `tadrūpam`; `cittāvaraṇana` and `astitvāt`; `satyamamithyatvāt`.

| | i4 (off, S3) | i5 (thinking, S3) | i6 (off, S4) |
| --- | --- | --- | --- |
| graded words | 131 | 131 | 135 |
| PARSE | 17 | 17 | 3 |
| of which: candidate 1 wrong | 5 | 5 | 0 |
| of which: the model's number left a right candidate 1 | 12 | 12 | 3 |
| GLOSS | 8 | 8 | 12 |
| CONV | 0 | 0 | 0 |
| LEXICON (slots + words) | 7 + 6 | 7 + 6 | 4 + 7 |
| symbols right | 83.2% | 83.2% | 92.6% |
| symbols right, of the words with a right candidate | 109/125 | 109/125 | 125/128 (97.7%) |
| meaning right | 93.9% | 93.9% | 91.1% |
| seconds / calls | 246 / 1 | 721 / 1 | 236 / 1 |

Line 2 is where it should be: the lexicon's first candidate is right for every graded word whose right reading the lexicon has. Line 3 has slipped by four words against iteration 4, in compounds, and the cause is partly a sentence I proposed (section 4, answer 2).

## 2. DISAGREEMENTS

### 2a. Line 2: every word with a PARSE error in iteration 4, 5 or 6

"#" is the model's own number in this run; the policy's effect follows.

| unit.word | surface | i4 / i5 | i6: form, # → recorded | reference | verdict | vs i4 / i5 | cause |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 3.1.1 | ārya | ⓪ / ⓪ | "masculine, vocative, singular" #2; the policy kept 1 → 🚹⨀① | 🚹⨀① | agree | BETTER / BETTER | policy (another form of the same word) |
| 3.2.1 | pañca | ⨂② / ⨂② | "masculine, accusative, plural" #4; kept 1 → 🚹⨂① | 🚹⨂① | agree | BETTER / BETTER | policy |
| 4.3.1 | yat | *️⃣🤟🚻⨀①(yad) / the same | "neuter, nominative, singular" #4; honoured → 🚻⨀①🔽(at)(yat) | *️⃣🤟🚻⨀①(yad), cand. 1 | MODEL WRONG (new) | WORSE / WORSE | the model's number names another word (a participle `yat`), so the policy let it stand. Its form has no "pronoun, 3rd person", and candidate 4 is the first whose description is exactly "neuter, nominative, singular": it did what rule 1 says ("the candidate that has exactly that form") |
| 4.3.3 | sā | *️⃣🤟🚺⨀①(tad) / the same | "feminine, nominative, singular" #7; honoured → 🚺⨀①(sā) | *️⃣🤟🚺⨀①(tad), cand. 1 | MODEL WRONG (new) | WORSE / WORSE | the same: candidate 7 is a dictionary's `sā` "of 4. sa" with exactly that description |
| 4.3.6 | yā | *️⃣🤟🚺⨀①(yad) / the same | "feminine, nominative, singular" #7; honoured → 🚺⨀①(yā) | *️⃣🤟🚺⨀①(yad), cand. 1 | MODEL WRONG (new) | WORSE / WORSE | the same: `yā` "going; a car" |
| 6.1.4 to 6.1.11 | the six predicates | feminine / feminine | "masculine, nominative, plural" #1 → 🚹⨂① | 🚹⨂① | agree ×6 | BETTER / BETTER | the model's own number is 1 this time and its form is right |
| 6.1.13 | paripūrṇāḥ | 🚺⨂① / 🚺⨂① | #1 → 🚹⨂① | 🚹⨂①🔽(ta) | LEXICON only | BETTER / BETTER | the choice is right; the participle mark is the lexicon's |
| 7.1.15 | duḥkhasamudayanirodhamārgā | 🚹⨀① / 🚹⨀① | "masculine, nominative, plural" #1 → 🚹⨂① | 🚹⨂① | agree | BETTER / BETTER (wrong in all five earlier runs) | lexicon (the regular reading first) |
| 8.3.6 | samyaksaṃbodhim | sambodhi / right | #1 | right | agree | BETTER / SAME | lexicon (twins merged) |
| 9.1.10 | ukto | no 🔽(ta) / the same | #1 → 🚹⨀①🔽(ta)(ukta) | the same | agree | BETTER / BETTER | lexicon (twins merged) |
| 9.2.2, 9.2.3 | gate | 🚻⨀⑦ / 🚹⨀⑦, 🚻⨀⑦ | "feminine, vocative, singular" #1 → 🚺⨀⓪🔽(ta) | the same | agree ×2 | BETTER / BETTER (wrong in all five earlier runs) | lexicon (a line of invocation) |
| 9.2.4 | pāragate | 🚻⨁① / 🚹⨀⑦ | #1 → 🚺⨀⓪🆎(pāra+gata) | the same | agree | BETTER / BETTER | lexicon |
| 9.2.5 | pārasaṃgate | 🚻⨀⑦ / 🚹⨀⑦ | #1 → 🚺⨀⓪🔽(ta)🆎(pāra+saṃgata) | 🚺⨀⓪🆎(pāra+saṃgata) | LEXICON only | BETTER / BETTER | the reading is right; 🔽(ta) on a compound is the convention of change 6(c) |
| 10.1.2 | prajñāpāramitāhṛdayasūtraṃ | ② / ② | "neuter, accusative, singular" #2; kept 1 → 🚻⨀① | 🚻⨀① | agree | BETTER / BETTER | policy |
| 10.1.3 | samāptam | ① / ② | #1 | ① | agree | SAME / BETTER | |

The model's seven numbers that were not 1: kept at the first candidate (3: `ārya`, `pañca`, `…sūtraṃ`), all three rightly; honoured as another word (4): `yat`, `sā`, `yā` wrong, and `atrasto` #2 without effect (the same symbols: the two candidates are the same word under two headwords, `atrasto` and `atrasta`, a twin the merge missed).

PARSE 3 = `yat`, `sā`, `yā`. All three were right in every earlier run.

### 2b. Line 3: every word with a GLOSS or CONV error in iteration 4, 5 or 6

| unit.word | surface | i4 | i5 | i6 | reference | verdict (i6) | kind | vs i4 / i5 | cause |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4.1.7 | eva | “is” | “only” | “indeed” | “itself” | BOTH ACCEPTABLE | - | BETTER / SAME | the particle's own meaning is shown first, and rule 2's new sentence |
| 5.1.2 | eva | “are” | “only” | “indeed” | “just” | BOTH ACCEPTABLE | - | BETTER / SAME | same |
| 6.1.6 | aniruddhā | “unobstructed” | the same | the same | “unceased” | MODEL WRONG | GLOSS (b) | SAME / SAME (all six runs) | the candidate is now na + niruddha, but the meaning shown is still "unobstructed, ungovernable, self-willed" |
| 6.3.5 | rūpaśabdagandharasaspraṣṭavyadharmāḥ | last member dropped | all six | “forms, sounds, smells, tastes, and touchables” | “… tangibles and mental phenomena” | MODEL WRONG | GLOSS (d) | SAME / WORSE | without thinking the sixth member is lost (five runs of six) |
| 6.4.3 | yāvat (newly graded) | (slot) | (slot) | “as long as” | “up to” | MODEL WRONG | GLOSS (b) | new | the abbreviating yāvat; the meaning shown is Edgerton's "(1) how (exclamatory)" |
| 7.1.6 | vidyākṣayo | “exhaustion of knowledge” | “knowledge exhaustion” | “knowledge exhaustion” | “exhaustion of knowledge” | MODEL WRONG | GLOSS (f) | WORSE / SAME | rule 2 (see answer 2) |
| 7.1.8 | avidyākṣayo | “exhaustion of ignorance” | “ignorance exhaustion” | “ignorance exhaustion” | “exhaustion of ignorance” | MODEL WRONG | GLOSS (f) | WORSE / SAME | same |
| 7.1.9 | yāvat | “until” | “until” | “as long as” | “up to” | MODEL WRONG | GLOSS (b) | WORSE / WORSE (as i1 to i3) | as 6.4.3 |
| 7.1.13 | jarāmaraṇakṣayo | “cessation of ageing and death” | “ageing and death exhaustion” | “ageing and death exhaustion” | “exhaustion of ageing and death” | MODEL WRONG | GLOSS (f) | WORSE / SAME | rule 2 |
| 7.1.15 | duḥkhasamudayanirodhamārgā | three things “of dissatisfaction” | the reference's list | “dissatisfaction origin and cessation paths” | “dissatisfaction, origin, cessation and path” | MODEL WRONG | GLOSS (f) | SAME in count (worse in wording) / WORSE | the plural is now the chosen form, and the model made a plural of the last member only |
| 8.1.5 | cittāvaraṇaḥ | “mind-covered” | “mind covering” | “mind-obscured” | “having obstruction of mind” | MODEL WRONG | GLOSS (f) | SAME / SAME (all six runs) | |
| 8.3.1 | tryadhvavyavasthitāḥ | “… three realms” | the same | “established in the three realms” | “abiding in three times” | MODEL WRONG | GLOSS (b) | SAME / SAME (all six runs) | the truncated meaning shown |
| 9.1.7 | sarvaduḥkhapraśamanaḥ | “the pacifier of all dissatisfaction” | “all dissatisfaction pacifying” | “the all-dissatisfaction pacifier” | “allaying all dissatisfaction” | MODEL WRONG | GLOSS (f) | WORSE / SAME | rule 2 |
| 9.2.5 | pārasaṃgate | = `pāragate`'s | the same | “gone to the far shore”, = `pāragate`'s | “one gone completely beyond” | MODEL WRONG | GLOSS (d) | SAME / SAME (all six runs) | |

GLOSS 12: `aniruddhā`, `…dharmāḥ`, `yāvat` ×2, `vidyākṣayo`, `avidyākṣayo`, `jarāmaraṇakṣayo`, `…mārgā`, `cittāvaraṇaḥ`, `tryadhva…`, `sarvaduḥkhapraśamanaḥ`, `pārasaṃgate`. CONV 0 (the model wrote "mantra" five times, the simple word included; the checker has "incantation" in all five).

Newly graded and right in line 3: `ihaṃ` “here”, `cakṣurdhātuḥ` “eye component” (the reference's gloss), `na` “not”.

Glosses that changed and are BOTH ACCEPTABLE in both runs: `na` “not” for “no” in every list (about twenty words); `pṛthak` “separately”; `amalā` “spotless”; `paripūrṇāḥ` “full”; `anuttarāṃ` “unexcelled”; `viparyāsātikrānto` “surpassing distortion”; the four words of the mantra “gone … gone to the far shore” (the author's own wording for the vocatives). Still “characterized”, “thusly”.

LEXICON words outside the slots (7): `paripūrṇāḥ`, `abhisaṃbuddhāḥ` (no participle mark; the stem is spelt `abhisambuddha` where the text and the reference have ṃ), `viparyāsātikrānto`, `tryadhvavyavasthitāḥ`, `pārasaṃgate` (🔽(ta) on a compound; `tryadhva` unexpanded), `niṣṭhanirvāṇaḥ` (niṣṭha for niṣṭhā), `prāptitvam` (stem shown as `prāptitva`, not `prāpti`). `pārasaṃgate` is new to this list only because its reading is now right.

### 2c. The 4 slot tokens (not counted)

`tadrūpam` “thus shaped” (the dictionary's headword; the text means "that is form"); `cittāvaraṇana` “mind-obscuration” and `astitvāt` “from the existence” (the opposite of the text's nāstitva); `satyamamithyatvāt` “from the truth of its non-falsehood” (the nearest any run has come: both ideas and the negation are there).

## 3. REFERENCE ERRORS

None found. Query 2 of iteration 1 stands, and this run adds weight to it: with the vocatives now chosen, the model's “gone”, “gone to the far shore” are the author's own style of gloss, and the reference's “gone one”, “one gone beyond” are the only reason the script lists them.

## 4. ANSWERS TO THE COORDINATOR'S QUESTIONS

**1. Line 2.** PARSE 3.

- **Where the lexicon's first candidate is wrong: none.** For every graded word whose right reading the lexicon offers (128 of 135), that reading is now candidate 1. Yes: the count I gave in iteration 4 holds; 3(c), the line of invocation and the merged twins did what was expected (`…mārgā`, the four of the mantra, `ukto`, `samyaksaṃbodhim`).
- **Where the model's number named another word (4, honoured): 3 wrong, 1 without effect.** `yat`, `sā`, `yā` in 4.3: the relative and demonstrative pronouns, right as candidate 1 in every earlier run, exchanged for a rare homonym further down the list (a participle `yat`, a dictionary's `sā`, `yā` "going; a car"). `atrasto` #2 is the same word under another headword.
- **Where it named another form of the same word (3, kept at the first): all three rightly kept** (`ārya` vocative, `pañca` accusative, `…sūtraṃ` accusative: the same three guesses as in iterations 4 and 5).
- So in this run the model's number was never right against candidate 1, and the policy caught the three cases it was made for and let through the three it was not made for.
- **Why the three pronouns:** the model wrote the form "neuter, nominative, singular" (or "feminine, …"), without the words "pronoun, 3rd person" that candidate 1's description has, and rule 1 tells it to give "the number of the candidate that has exactly that form". The first candidate with exactly those words is the homonym. It followed the rule to the letter.
- **What is left in the lexicon's order, and the general change:** nothing in the order. What is left is the policy's edge (N18 below): a word whose first candidate is a pronoun or particle of the language's closed list keeps it; and, on the prompt's side, the description of a pronoun's candidates should begin with the form words the model writes ("neuter, nominative, singular; relative pronoun"), so that its exact match is candidate 1.
- The other symbols that differ (7 words) are all LEXICON: no candidate has the reference's symbols.

**2. Glosses.** GLOSS 8 → 8 → 12; CONV 0 → 0 → 0.

- **`eva` is mended** in both places (“indeed”), and the slot `tadrūpam` has no copula: the particle's own meaning and the sentence "an indeclinable is glossed by its own meaning, never by a verb" worked.
- **The compounds went backwards (4 words):** `vidyākṣayo`, `avidyākṣayo`, `jarāmaraṇakṣayo`, `sarvaduḥkhapraśamanaḥ` are in Sanskrit order with nothing to relate the members, where iteration 4 had “exhaustion of knowledge”, “the pacifier of all dissatisfaction”. `…mārgā` is a garble in a new shape. I think part of the cause is the rewording I proposed (N15). Iteration 4's rule 2 commanded: "renders every member, in English order and with the word that relates them (of, by, in, and)". This run's rule 2 only permits: "Inside a compound, the words that relate its members (of, by, in, and) are part of its gloss." The ban on hyphens is obeyed to the letter: there are no hyphen strings, there are the same strings without hyphens. The other part is the model's own instability without thinking: iteration 5 had the same four faults under iteration 4's wording.
- **`yāvat` is wrong twice** (“as long as”): once newly graded (6.4), once a slip back from “until” (7.1). The meaning shown for it is still Edgerton's exclamatory sense; it is not in the table of particles, or the table does not give the sense the lists need.
- **The script's 71 against 48 is wording, not error:** about twenty `na` glossed “not” where the reference has “no”, three more aligned words, the reference's “gone one” against “gone”. The errors are the 12 above.
- Kinds now: a compound's members unrelated or misrelated (5), a wrong sense from the meaning shown (4: `aniruddhā`, `yāvat` ×2, `tryadhva`), a member or prefix lost (2), one calque (`cittāvaraṇaḥ`).

**3. The slots, and what is left of change 6.**

- Now graded: `ihaṃ`, and `cakṣurdhātuḥ`, `yāvat`, `na` (from `cakṣurdhāturyāvanna`); `śca` is gone. With `cakṣuḥśrotra…` and `jarāmaraṇakṣayo` (iteration 4) that is 6 of the original 10 slot tokens mended.
- Still slots: `tadrūpam`, `cittāvaraṇana` + `astitvāt`, `satyamamithyatvāt`.
- Left of change 6, most valuable first (by what it does to the meaning Stage 3 receives):
  1. **The chain `cittāvaraṇa` + `nāstitva`** (2 tokens): the record says "from the existence" where the text says "because of the non-existence". The only place where line 3 states the opposite of the text.
  2. **`tadrūpam` offered both ways** (`tat` + `rūpam` beside the headword tadrūpa): "thus shaped" hides the sentence's second half ("that is form").
  3. **`satyam` + `amithyatvāt`** (the -m junction): one token for two words.
  4. **The meanings shown:** `yāvat` (the sense "up to, as far as" first or beside "as long as"), `aniruddha` (the negated member's own sense, "not stopped, not ceased", now that the candidate is na + niruddha), `tryadhva` (expanded to tri + adhvan, or its sense "the three times" shown: the entry is cut off before it), `abhisaṃbuddha` ("deeply versed in": the code rescues the gloss today). These are 4 of the 12 GLOSS errors.
  5. **🔽(ta):** added on a participle of a prefixed root (`paripūrṇa`, `abhisaṃbuddha`), not written on a compound whose last member is a participle unless it is na + participle (`viparyāsātikrānto`, `tryadhvavyavasthitāḥ`, `pārasaṃgate`). Symbols only, 5 words.
  6. **Stems shown:** `prāptitva` as `prāpti` with 🔽(tva); `abhisambuddha` in the text's spelling; `niṣṭha`/`niṣṭhā` (the author's token; a ruling may be needed, since the dictionary has both).

## 5. CHANGES

### New in this iteration

**N18. The policy's edge: a closed-class first candidate stands (3 PARSE).** Where candidate 1 is a pronoun or a particle of the language's own closed list (`tad`, `yad`, `idam`, `kim`, the personal pronouns, the particles of the table), the model's number does not replace it by another word. Evidence: `yat`, `sā`, `yā`, right in five runs, wrong when the policy began to honour "another word". Another text: `te`, `sa`, `tat`, `ye`, `yaḥ` anywhere. Risk: a real homonym of a pronoun form (`te` as the enclitic of `tvad` is itself in the closed list; a noun `sā` is not a word a text is likely to use); it only fixes the first candidate, so the lexicon's order still decides among pronouns.

**N19. The description of a pronoun candidate begins with the words the model writes.** List a pronoun's reading as "yad (neuter, nominative, singular; relative pronoun)" rather than "(pronoun, 3rd person, neuter, nominative, singular)", and keep "1st person"/"2nd person" only where the person distinguishes readings. Then the model's form, written as rule 1 asks, matches candidate 1 exactly. Evidence: the three forms it wrote. Risk: the form-to-symbol code reads these descriptions, so the change is to the prompt's wording of the description only.

**N20. Rule 2: give the compound sentence its command back (4 GLOSS, perhaps 5).** Replace "Inside a compound, the words that relate its members (of, by, in, and) are part of its gloss. A compound's gloss renders every member, in English order, never as a string of hyphenated words." by: "A compound's gloss renders every member, in English order, joined by the word that relates them (of, by, in, and): "lord of men", never "men lord" or "men-lord"; these joining words are part of the gloss." This corrects my own N15, which removed a contradiction and with it the instruction. Evidence: answer 2. Risk: the example must stay a phrase that is no word of a calibration text; the model's instability without thinking means one run will not settle whether it worked.

**N21. `yāvat` in the particle table, with the sense the lists need (2 GLOSS).** Show "up to, as far as; as long as" as its own meaning. Another text: every abbreviated list of a sūtra (`yāvat … iti`). Risk: where yāvat … tāvat means "as long as", the second sense is there; the model has chosen "as long as" unprompted in four runs, so the order matters.

**N22. A twin the merge missed.** `atrasto` is offered under the headwords `atrasto` and `atrasta` with the same form and members. Merge readings whose stems differ only by the case ending left on one of them. No effect on this run's symbols.

### Earlier changes after this run

- **N16 (the policy as a setting):** made; it is the largest single gain of the loop for line 2 (PARSE 17 to 3) together with the lexicon's order. N18 completes it.
- **3(c), N12, N9:** made; every target is right. Nothing is left in the lexicon's order for this text.
- **N13 (a particle's own meaning) and N15's indeclinable sentence:** made; `eva` mended. N15's compound sentence is withdrawn in favour of N20.
- **N14 (an uncut chain is not a name):** no longer arises here (the chain is cut); still worth having for other texts.
- **N17 (an agreement check under the `model` policy):** not needed under `lexicon`.
- **Change 6:** 6 of 10 slot tokens mended over iterations 4 and 6; what is left is listed in answer 3 and is now, with N20 and N21, all that a general change can still reach.
- **Thinking:** nothing in this run changes iteration 5's answer (off). The one thing thinking still did better, in iterations 2 and 5, was to keep every member of the longest compounds; it costs three times the time.

Order I would take: N18 with N19; N20 and N21; change 6 in the order of answer 3; N22 with the twins.

## 6. MODEL NOTES

- JSON valid, one call, `finish: stop`, 8,388 output tokens, 236 s; every entry echoes its listed word (one clipped spelling, `cittāvaraṇanā`, aligned rightly); nothing asked again.
- Its number was other than 1 for 7 words and right against candidate 1 for none; with the order now right it mostly copies candidate 1's form, which is why its forms look right in this run (the six predicates "masculine, nominative, plural").
- It obeys rule 1's "exactly that form" literally, which sent three pronouns to a homonym.
- It obeys a ban to the letter and not in spirit: no hyphen strings, the same strings without hyphens.
- A particle is glossed rightly once its own meaning is the first thing shown.
- Glossary words are still not used inside compounds, nor this time for the simple word ("the mantra"); the checker mends all five.
- Unstable between runs without thinking: compounds in English order in iteration 4 and not in 6; `yāvat` “until” and then “as long as”.
- Wrong in all six runs: `aniruddhā`, `cittāvaraṇaḥ`, `tryadhva…`, `pārasaṃgate` (line 3).

## 7. STOP?

**No.** Words remain that a general change could fix:

- **Line 2 (3 words):** `yat`, `sā`, `yā`, by N18 and N19.
- **Line 3 (up to 9 of the 12):** the four compounds in Sanskrit order and perhaps `…mārgā` (N20); `yāvat` twice (N21); `aniruddhā` and `tryadhva…` (the meanings shown, change 6).
- **The lexicon (4 slot tokens and 7 words):** the chain `cittāvaraṇa` + `nāstitva`, `tadrūpam`, `satyam` + `amithyatvāt`; 🔽(ta) on five words; the stems of `prāptitvam` and `abhisaṃbuddhāḥ`.

**What no general change reaches, as six runs show:**

- **The model's limit (thinking off):** `cittāvaraṇaḥ` (a calque in every run); `pārasaṃgate` glossed as `pāragate` (rule 2 names the fault; never obeyed); the sixth member of `rūpaśabdagandharasaspraṣṭavyadharmāḥ` (kept only when thinking); and the run-to-run instability of compound glosses, which a rule can reduce and not remove.
- **The author's rulings:** the parse policy itself (it changes the design's "Stage 2's model chooses the parse"; reported in `i5/changes.md`); `niṣṭha` or `niṣṭhā` as the first member; whether a compound ending in a participle carries 🔽(ta) (the author's page says no; the lexicon says yes); the members `ārya` and `avalokiteśvara` shown as 🚹⨀①.
- **The reference:** nothing wrong found in six iterations; one question of wording (“gone one” against the author's “gone”), which the script counts as four differing glosses.
