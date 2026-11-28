# Stage 2 review: Prajñāpāramitāhṛdayasūtra, gemma4:26b-mlx, iteration 5 (thinking ON; code, prompt and lexicon S3, as in iteration 4)

Reviewed: `i5/run/report.md`, `i5/run/stage2.json`, `i5/run/calls.jsonl` (the reply as written and the 25,414 characters of thinking), `i5/prompt.txt` (identical to `i4/prompt.txt`), `i5/disagreements.md`, against the reference, the author's interlinear and the four earlier reviews. Counting is iteration 4's: 131 words graded, the same 7 slot tokens set aside, the same classes and gloss criteria. Nothing was changed but this file; no model was run.

## 1. VERDICT

`VERDICT:` 138 model words (reference 140); 131 graded, 7 lexicon slots set aside. Model errors: **PARSE 17** (i4: 17; i1 to i3: 14, 16, 18), **GLOSS 8** (i4: 8; 25, 10, 13), **CONV 0** (i4: 0; 5, 1, 4); 23 distinct words (i4: 22). **LEXICON 13** (7 slots + 6 words, as in iteration 4). **Reference errors found: 0.** Agreement with the reference on the graded words: **symbols 109/131 = 83.2%** (i4: 83.2%); **meaning 123/131 = 93.9%** (i4: 93.9%); both right 104/131 = 79.4% (i4: 80.2%).

| | i2 (thinking, old code) | i4 (off, S3) | i5 (thinking, S3) |
| --- | --- | --- | --- |
| graded words | 129 | 131 | 131 |
| PARSE | 16 | 17 | 17 |
| of which: candidate 1 wrong | 15 | 5 | 5 |
| of which: a right candidate 1 left | 1 (code) | 12 | 12 |
| GLOSS | 10 | 8 | 8 |
| CONV | 1 | 0 | 0 |
| symbols right | 82.2% | 83.2% | 83.2% |
| meaning right | 91.5% | 93.9% | 93.9% |
| recorded parse not 1 | 3 | 18 | 14 |
| seconds / output tokens | 645 / 15,068 | 246 / 8,335 | 721 / 16,967 |

The totals are those of iteration 4 on both lines, by different words, at 2.9 times the time. The lexicon's first candidate taken everywhere would still give 5 PARSE errors.

## 2. DISAGREEMENTS

### 2a. Line 2: every word with a PARSE error in any iteration

"cand." numbers are those of `i5/prompt.txt` (= iteration 4's). "form" is the form the model wrote in its reply (the same as in its thinking), "#" its own number, then the recorded parse after the mapping.

| unit.word | surface | i4 | i5: form, # → recorded | reference | verdict | vs i4 (and i1 to i3) | cause |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 3.1.1 | ārya | 🚹⨀⓪ (its number 2) | "masculine, vocative, singular", #1 → mapped to 2, 🚹⨀⓪ | 🚹⨀① | MODEL WRONG | SAME (i1, i2 right; i3 wrong) | the thinking: "Masculine, vocative, singular (addressing Avalokiteśvara)". The one word the mapping changed, and for the worse: the model's number was the right one |
| 3.1.2 | avalokiteśvara | 🚹⨀① | nominative, #1 | 🚹⨀① | agree | SAME | |
| 3.2.1 | pañca | 🚹⨂② (#4) | "masculine, accusative, plural", #4 → 🚹⨂② | 🚹⨂①, cand. 1 | MODEL WRONG | SAME | the thinking takes `pañca skandhāḥ` as the object of `paśyati` and calls `skandhāḥ` "masculine, accusative, plural" too, a form that word cannot have (no such candidate, so its number 1 stood) |
| 4.1.2, 6.1.2, 6.2.2 | śāriputra | 🚹⨀⓪ | vocative, #1 | 🚹⨀⓪ | agree | SAME | |
| 4.2.6 | śūnyatāyā | 🚺⨀⑤ | ablative, #1 | 🚺⨀⑤ | agree | SAME | |
| 6.1.4 | śūnyatālakṣaṇā | 🚺⨀① (#2) | "feminine, nominative, singular", #2 → 🚺⨀① | 🚹⨂①, cand. 1 | MODEL WRONG | SAME | the thinking gives all six the feminine singular beside `sarvadharmāḥ`, which it calls "masculine, nominative, plural" three lines above: rule 1's agreement is not applied |
| 6.1.5 | anutpannā | 🚺⨂① (#3) | the same form, #2 → 🚺⨀① | 🚹⨂① | MODEL WRONG | WORSE (the number is wrong again, as in i1, i2) | same |
| 6.1.6 | aniruddhā | 🚺⨂① | #2 → 🚺⨀① | 🚹⨂① | MODEL WRONG | WORSE | same |
| 6.1.7 | amalā | 🚺⨂① | #2 → 🚺⨀① | 🚹⨂① | MODEL WRONG | WORSE | same |
| 6.1.9 | vimalā | 🚺⨂① | #2 → 🚺⨀① | 🚹⨂① | MODEL WRONG | WORSE | same |
| 6.1.11 | ūnā | 🚺⨂① | #2 → 🚺⨀① | 🚹⨂① | MODEL WRONG | WORSE | same |
| 6.1.13 | paripūrṇāḥ | 🚺⨂① (#2) | "feminine, nominative, plural", #2 → 🚺⨂① | 🚹⨂①🔽(ta) | MODEL WRONG + LEXICON | SAME | plural here and singular for the six before it: the form follows each ending, not the sentence |
| 7.1.15 | duḥkhasamudayanirodhamārgā | 🚹⨀① | "masculine, nominative, singular", #1 | 🚹⨂①, cand. 2 | MODEL WRONG | SAME (all five runs) | the lexicon's order; the gloss is now the reference's plural list, with a singular form |
| 7.1.17 | jñānaṃ | 🚻⨀① | nominative, #1 | 🚻⨀① | agree | SAME | with thinking it writes "nominative" (iterations 3 and 4: "accusative") |
| 8.3.6 | samyaksaṃbodhim | 🆎(samyak+sambodhi) (#2) | #1 → 🆎(samyak+saṃbodhi) | the same | agree | BETTER | the twin candidate not taken this time |
| 9.1.10 | ukto | 🚹⨀①(ukta) (#2) | #2 → 🚹⨀①(ukta) | 🚹⨀①🔽(ta)(ukta) | MODEL WRONG | SAME | N9: the twin with the readable meaning |
| 9.2.2 | gate | 🚻⨀⑦ (#2) | "masculine, locative, singular", #1 → 🚹⨀⑦ | 🚺⨀⓪, cand. 3 | MODEL WRONG | SAME (as i1 to i3) | the lexicon's order; the thinking copies candidate 1 |
| 9.2.3 | gate | 🚻⨀⑦ (#2) | "neuter, locative, singular", #2 → 🚻⨀⑦ | 🚺⨀⓪ | MODEL WRONG | SAME | the same word, the next entry, another gender |
| 9.2.4 | pāragate | 🚻⨁① (#4) | "masculine, locative, singular", #1 → 🚹⨀⑦ | 🚺⨀⓪ | MODEL WRONG | SAME (nearer: no dual) | the lexicon's order |
| 9.2.5 | pārasaṃgate | 🚻⨀⑦ (#2) | the same, #1 → 🚹⨀⑦ | 🚺⨀⓪ | MODEL WRONG | SAME | the lexicon's order |
| 10.1.2 | prajñāpāramitāhṛdayasūtraṃ | 🚻⨀② (#2) | "neuter, accusative, singular", #2 → 🚻⨀② | 🚻⨀①, cand. 1 | MODEL WRONG | SAME | the subject of `samāptam` |
| 10.1.3 | samāptam | 🚻⨀①🔽(ta) | "neuter, accusative, singular", #3 → 🚻⨀②🔽(ta) | 🚻⨀①🔽(ta), cand. 1 | MODEL WRONG (new) | WORSE (right in all four earlier runs) | the model made the participle agree with its own wrong accusative: the agreement rule applied to an error |

PARSE 17 = `ārya`, `pañca`, the six of 6.1, `paripūrṇāḥ`, `…mārgā`, `ukto`, the four of the mantra, `…sūtraṃ`, `samāptam`. Against iteration 4: `samyaksaṃbodhim` mended, `samāptam` new.

The one harmless parse that is not 1: 8.2.3 `atrasto` #2 (the same symbols).

### 2b. Line 3: every word with a GLOSS or CONV error in any iteration, and those that changed

| unit.word | surface | i2 | i4 | i5 | verdict (i5) | kind | vs i4 / i2 | note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.1.1, 1.1.1, 10.1.2 | the title | translated | translated | “heart of perfection of wisdom sutra” | BOTH ACCEPTABLE | - | SAME / SAME | untranslated only in i1 |
| 0.1.2, 1.2.1 | saṃkṣiptamātṛkā | “condensed matrix” | “the condensed matrix” | “condensed matrix” | BOTH ACCEPTABLE | - | SAME / SAME | |
| 2.1.2 | sarvajñāya | right | right | “to All Knowing” | BOTH ACCEPTABLE | - | SAME / SAME | wrong only in i1 |
| 3.1.6 | caryāṃ | “in practice” | “the conduct” | “practice” | agree | - | SAME / BETTER | the reference's word |
| 3.2.6 | svabhāvaśūnyān | “empty of existent” | “of intrinsic nature empty” | “empty of intrinsic nature” | agree | - | BETTER / BETTER | the reference's gloss, for the first time |
| 4.1.7 | eva | “indeed” | “is” | “only” | BOTH ACCEPTABLE | - | BETTER / SAME | the thinking reads the dictionary's sense, rejects it ("often a particle of emphasis") and settles on "only" |
| 5.1.2 | eva | “indeed” | “are” | “only” | BOTH ACCEPTABLE | - | BETTER / SAME | |
| 5.1.3 | vedanāsaṃjñāsaṃskāravijñānāni | plurals | plurals | “feeling, apperception, mental construction and consciousness” | BOTH ACCEPTABLE | - | SAME / SAME | |
| 6.1.6 | aniruddhā | “unobstructed” | the same | the same | MODEL WRONG | GLOSS (b) | SAME / SAME | wrong in all five runs: the meaning shown |
| 6.3.2 | cakṣuḥśrotra… | (slot) | right | “eye, ear, nose, tongue, body and mind” | agree | - | SAME | |
| 6.3.5 | rūpaśabdagandharasaspraṣṭavyadharmāḥ | last member dropped | the same | “form, sound, smell, taste, touch and phenomena” | BOTH ACCEPTABLE | - | BETTER / BETTER | every member, for the first time in five runs: the thinking counts the members out twice |
| 6.4.3 | manodhātuḥ | “mind” | “mind component” | “mind component” | agree | - | SAME / BETTER | |
| 7.1.6 | vidyākṣayo | “knowledge's destruction” | “exhaustion of knowledge” | “knowledge exhaustion” | MODEL WRONG | GLOSS (f) | WORSE / WORSE | the members in Sanskrit order with nothing to relate them; the hyphen is gone and the fault is not |
| 7.1.8 | avidyākṣayo | “ignorance's destruction” | “exhaustion of ignorance” | “ignorance exhaustion” | MODEL WRONG | GLOSS (f) | WORSE / WORSE | same |
| 7.1.9 | yāvat | “as long as” | “until” | “until” | BOTH ACCEPTABLE (marginal) | - | SAME / BETTER | |
| 7.1.13 | jarāmaraṇakṣayo | (slot) | “cessation of ageing and death” | “ageing and death exhaustion” | MODEL WRONG | GLOSS (f) | WORSE | same fault (kṣaya is now "exhaustion" throughout, which is the right word) |
| 7.1.15 | duḥkhasamudayanirodhamārgā | two possessives | three things “of dissatisfaction” | “dissatisfaction, origin, cessation and path” | agree | - | BETTER / BETTER | the reference's gloss, for the first time |
| 8.1.6 | cittāvaraṇaḥ | “mind-obscured” | “mind-covered” | “mind covering” | MODEL WRONG | GLOSS (f) | SAME / SAME | wrong in all five runs |
| 8.3.1 | tryadhvavyavasthitāḥ | “… three worlds” | “… three realms” | “situated in three realms” | MODEL WRONG | GLOSS (b) | SAME / SAME | wrong in all five runs: the truncated meaning shown |
| 9.1.3 to 9.1.6 | the mantra compounds | “… incantation” | “… incantation” (checker) | “great incantation of perfection of wisdom”, “great knowledge incantation”, “unexcelled incantation”, “unrivalled incantation” | BOTH ACCEPTABLE | - | SAME / SAME | the model wrote "mantra" in all four again, with thinking; the checker mended them. In iteration 2 thinking had written "incantation" itself |
| 9.1.7 | sarvaduḥkhapraśamanaḥ | “pacifying all dissatisfaction” | “the pacifier of all dissatisfaction” | “all dissatisfaction pacifying” | MODEL WRONG | GLOSS (f) | WORSE / WORSE | Sanskrit order |
| 9.2.5 | pārasaṃgate | = `pāragate`'s | the same fault | “gone to the far shore”, = `pāragate`'s | MODEL WRONG | GLOSS (d) | SAME / SAME | the thinking: "Both are correct." Wrong in all five runs |

GLOSS 8: `aniruddhā`, `vidyākṣayo`, `avidyākṣayo`, `jarāmaraṇakṣayo`, `cittāvaraṇaḥ`, `tryadhva…`, `sarvaduḥkhapraśamanaḥ`, `pārasaṃgate`. Against iteration 4: four mended (`eva` ×2, `…dharmāḥ`, `…mārgā`), four new (the three kṣaya compounds, `sarvaduḥkhapraśamanaḥ`). CONV 0.

Wording that changed and is BOTH ACCEPTABLE in both runs: the articles are gone (“in perfection of wisdom”, “incantation”); `na` is “not” throughout the lists where the reference and iteration 4 have “no” (17 words: this alone is most of the rise in the script's count of differing glosses, 48 to 64); `anutpannā` “unborn”, `amalā` “spotless”, `vimalā` “stainless”, `paripūrṇāḥ` “full”, `anuttarāṃ` “unexcelled”, `āśritya` “relying on”, `ukto` “uttered”, `tadyathā` “thus”, `svāhā` “hail”. Still “characterized”.

LEXICON words outside the slots (6), unchanged: `paripūrṇāḥ`, `abhisaṃbuddhāḥ`, `viparyāsātikrānto`, `tryadhvavyavasthitāḥ`, `niṣṭhanirvāṇaḥ`, `prāptitvam`.

### 2c. The 7 slot tokens (not counted)

`tadrūpam` “thus shaped” (no copula now); `cittāvaraṇana` “absence of mind covering” and `astitvāt` “from existence” (the pair says the thing twice and then its opposite; the thinking sees that the cut is odd: "This is unusual. Let's assume it means 'absence of mind-covering'"); `satyamamithyatvāt` “from truth and falsehood” (the negation lost, as in iteration 2); `cakṣurdhāturyāvanna` (the model: “eye and two higher components”; the code: “Cakṣurdhāturyāvannā”); `ihaṃ`; `śca`.

## 3. REFERENCE ERRORS

None found. Query 2 of iteration 1 stands (“gone one” against the author's “gone”).

## 4. ANSWERS TO THE COORDINATOR'S QUESTIONS

**1. Line 2.** PARSE 17, as in iteration 4.

- **The 14 recorded parses that are not 1: 1 right in effect** (`atrasto`, the same symbols under either number) **and 13 wrong**: `ārya`, `pañca`, the six predicates of 6.1, `paripūrṇāḥ`, `ukto`, the second `gate`, `…sūtraṃ`, `samāptam`. Every one of the 13 left a right first candidate except `gate`, whose first candidate is wrong too.
- **The mapping changed one word, `ārya`** (the model's number 1, its form "vocative", so candidate 2): for the worse. The other 13 are the model's own numbers, and this time the numbers agree with the forms it wrote: the mapping had nothing else to do. Its restriction to the forms of the word the number names did no harm.
- **Does the thinking work with the candidates and the forms?** With the forms, yes: it goes through all 138 words once, in order, writing a form for each (iteration 2 did so for the first third of the text only), and the reply's forms are those of the thinking. With the candidates, no: no candidate number is written anywhere in 25,414 characters ("candidate" occurs once), and the lists are consulted for meanings and members (`eva`, `cittāvaraṇanā`, `pañcan`), not for which forms are possible. So the forms are still guesses from the ending and from an English reading of the sentence:
  - `sarvadharmāḥ` "masculine, nominative, plural", then six predicates "feminine, nominative, singular", then `paripūrṇāḥ` "feminine, nominative, plural";
  - `pañca` and `skandhāḥ` "accusative" as the object of `paśyati`, a form `skandhāḥ` does not have;
  - `…sūtraṃ` "accusative", and then `samāptam` made accusative to agree with it;
  - `ārya` "vocative (addressing Avalokiteśvara)" in a sentence of narration;
  - `gate` masculine in one entry and neuter in the next.
- **Against the lexicon's first candidate everywhere (5 errors): worse, by 12.** The thinking model mended none of the 5 (it copied candidate 1 in all of them but one `gate`) and left a right candidate in 12. Thinking with the form field chooses no better than no thinking: iteration 4 also had 5 + 12.

**2. Glosses.** GLOSS 8, CONV 0: the counts of iteration 4, and better than iteration 2 (10 and 1), which was the same model thinking on the old code.

- What thinking buys now (4 words): the two `eva` (“only”, where the unthinking run wrote “is” and “are”), the last member of 6.3.5 (dropped in all four earlier runs), and the four-member list of 7.1.15. Two more glosses reach the reference's own wording (`svabhāvaśūnyān`, `caryāṃ`), and the copula on the slot `tadrūpam` is gone.
- What it costs (4 words): the three compounds in -kṣaya and `sarvaduḥkhapraśamanaḥ` are back in Sanskrit order with nothing to relate the members (“knowledge exhaustion”, “all dissatisfaction pacifying”), where iteration 4 had “exhaustion of knowledge” and “the pacifier of all dissatisfaction”. The thinking shows one cause: it read rule 2's "no "is", no "and"" as a ban on "and" in a gloss ("Rule 2 says "no 'and'"… I will use: "dissatisfaction, origin, cessation, path""), found the later sentence that allows it, and spent its care on the lists; the "of" compounds got none.
- The script's higher count (64 against 48) is wording, not error: "not" for "no" in seventeen places and the articles dropped.
- Left in every run and untouched by thinking: `aniruddhā`, `tryadhva…` (the meanings shown), `cittāvaraṇaḥ`, `pārasaṃgate`.
- Thinking did not make the model use the glossary's word inside a compound this time ("mantra" four times, mended by the checker), though it did in iteration 2.

**3. Is thinking worth three times the time for Stage 2, with this code? No.**

- On this evidence it buys nothing on either count: PARSE 17 and 17, GLOSS 8 and 8, CONV 0 and 0, for 721 s against 246 s. It trades four gloss errors for four others and one parse error for another.
- Its remaining use in iteration 2 (no fusion, titles, glossary words, no re-ask) is now done by the heading, the rules and the checker without it.
- **Recommended setting for Stage 2 on this model: thinking off.**
- **Recommended policy for the number: keep the lexicon's first candidate wherever a word's candidates differ only in gender, case or number**, for a thinking model as much as for an unthinking one; read the model's number only where the candidates differ in the word itself (another stem, another cut of a compound), and there only after twins are merged (N9). Keep writing the form and the number to `calls.jsonl`, so the policy can be re-measured.
  - The evidence: over five runs the model (or its form) left the first candidate about 50 times and was right twice; in this run and the last, 12 of 17 PARSE errors are such departures from a right candidate, and thinking did not change that. "The form for a thinking model only" is what this run tested: 1 change, wrong.
  - What it gives on this text: 5 PARSE errors instead of 17 at once, and none of the graded words once the lexicon's order has 3(c), N12 and N9.
  - What it gives up: a model that knew better than the lexicon in case or number. This model does not. That may not hold for the default model, so the policy should be a setting, and the final run's model (plan J1) deserves one run with its own numbers recorded and counted against candidate 1 before the setting is fixed for it.
  - It changes what Stage 2 asks of the model (the meaning of each word in the form the lexicon gives, and the choice of word where the lexicon is in doubt; not the form). That touches the author's sentence that Stage 2's model chooses the parse, so it is theirs to rule on.

## 5. CHANGES

### New in this iteration

**N15. Rule 2: the "no "and"" clause contradicts the compound sentence (the model's own confusion, visible in the thinking).** Present wording: "Add nothing the word does not say: no "is", no "and", nothing of a neighbouring word." and, two sentences on, "with the word that relates them (of, by, in, and)". Proposed: "Add nothing from outside the word: no "is" or "are", no joining word that belongs to the sentence, nothing of a neighbouring word. Inside a compound, the words that relate its members (of, by, in, and) are part of its gloss." Evidence: the thinking drops "and" from three compounds, re-reads the rule, and puts it back. Risk: none.

**N16. The policy of answer 3, as a setting (12 of the 17 PARSE errors in each of the last two runs).** `stage2_parse_from`: `lexicon` (candidate 1 wherever the candidates differ only in gender, case or number; the model's number where they differ in the word), `model` (as now), with the form and number always kept in `calls.jsonl`; a line in `report.md` counting how often the model's number differed from the one used. It replaces N11(b) and (c) of iteration 4 and makes N11(a) (this run) its evidence. The author's decision, as said above.

**N17. A check the code can make when the model's number is used at all: agreement inside the unit.** Where the model's choice makes a participle or adjective disagree with the only noun it can belong to, or (as in 10.1) makes the only nominal of a verbless unit an accusative, keep candidate 1 and note it. This is the residue of N7(b); it matters only if the `model` setting of N16 stays in use for some model. Evidence: `…sūtraṃ` and `samāptam`, the six of 6.1. Risk: a real accusative in an elliptical unit (a heading "to X"), so it should demote, not forbid, and be scanned.

### Earlier changes after this run

- **N11(a)** (this run) is done and answers the question it was asked: no.
- **3(c), N12, N9** (the lexicon's order and the twin candidates): unchanged in value and now, with N16, the whole of line 2 for this text: `…mārgā`, the four of the mantra, `ukto`.
- **N13** (a particle's own sense shown): still wanted, since Stage 2 without thinking is the recommended setting and that is where `eva` became “is” and “are”.
- **Change 6** (the 7 slot tokens, the 6 LEXICON words, the meanings shown for `aniruddha` and `tryadhva`): unchanged, and after N16 the largest block of errors left.
- **N14** (an uncut chain is not a name): unchanged.
- **Rule 2's compound sentence:** obeyed for lists with thinking and for "of" compounds without it; no wording has got both from this model. N15 removes the one confusion the thinking shows.
- Nothing in this run changes the value of the changes already made (the heading, the checker's replacement, the form not mapped without thinking): all three still hold with thinking on.

Order I would take: N16 (once ruled on) with 3(c), N12 and N9; N13 and N15; change 6 with N14; then one run, thinking off, as the measure of S4.

## 6. MODEL NOTES

- JSON valid, one call, `finish: stop`, 16,967 output tokens of which roughly half are thinking; every entry echoes its listed word; nothing asked again.
- The thinking now writes a form for every word, once, in order, as rule 1 asks; it writes no candidate number and does not check its form against the list.
- Its forms are still read off the ending or off an English reading of the line; agreement is applied only where it suits a guess already made (`samāptam` after `…sūtraṃ`), not where the sentence shows it (`sarvadharmāḥ` and its predicates).
- The same word gets two forms in two adjacent entries (`gate`).
- With thinking it reads the meaning shown critically (`eva`), counts out the members of long compounds, and reaches the reference's wording more often; it also misreads a rule and reasons from the misreading.
- It still writes "mantra" inside compounds and "incantation" for the simple word.
- Wrong in all five runs, whatever the setting: `aniruddhā`, `cittāvaraṇaḥ`, `tryadhva…`, `pārasaṃgate` in line 3; `…mārgā` and the four of the mantra in line 2.
- Names and honorifics bare; a describing vocative written as rule 4 asks (`bodhi` (awakening)), which the code reduces to the English.

## 7. STOP?

**No.** Twelve PARSE errors wait on the policy for the model's number (N16) and five on the lexicon's order (3(c), N12, N9); of the eight GLOSS errors two wait on the meanings shown and four are the compound order that iteration 4 already had right without thinking; the 7 slot tokens and 6 words are the lexicon's (change 6). What has resisted every general change in five runs is two glosses: `cittāvaraṇaḥ` and `pārasaṃgate`.
