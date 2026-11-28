# Stage 2 review: Prajñāpāramitāhṛdayasūtra, gemma4:26b-mlx, iteration 1

Reviewed: `run/report.md`, `run/stage2.json`, `run/calls.jsonl`, `prompt.txt`, `disagreements.md`, against `Prajñāpāramitāhṛdayasūtra-ref/stage2.reference.md`, the author's interlinear (`author-reference/author-interlinear.json`), the source and `kavi analyse --lang sa`. Nothing in the repository was changed and no model was run.

## 1. VERDICT

`VERDICT:` 139 model words (reference 140); 129 graded on the model's choice, 10 set aside as lexicon slots with no right candidate. Model errors: **PARSE 14, GLOSS 25, CONV 5** (41 distinct words; 3 words carry a PARSE and a GLOSS error). **LEXICON 17** (the 10 slots + 7 more words whose right symbols no candidate offers). **Reference errors found: 0** (2 queries for the author, section 3). Agreement with the reference on the 129 graded words: **symbols 108/129 = 83.7%** (of the 122 where a right candidate existed: 108 = 88.5%); **meaning 99/129 = 76.7%**; both right: 83/129 = 64.3%.

How the counting was done, so the next iteration counts the same way:

- **Graded words (129):** the model's 139 tokens less the 10 slot tokens: `tadrūpam` (4.3), `ihaṃ` (6.1), `cakṣuḥ` and `śrotraghrāṇajihvākāyamanāṃsi` (6.3), `cakṣurdhāturyāvanna` (6.4), `jarāmaraṇakṣayo` (7.1), `śca` (8.1), `cittāvaraṇana` and `astitvāt` (8.2), `satyamamithyatvāt` (9.1). If the lexicon mends a slot, it joins the graded words.
- **PARSE:** a wrong candidate chosen where the right one was offered. **LEXICON:** the right symbols were not obtainable from any candidate (counted once per word, apart from the model's errors). **GLOSS / CONV:** one per word at most; a word may have one PARSE and one GLOSS or CONV.
- **GLOSS criteria used:** (a) a gloss that carries a neighbouring word (the fusion glosses); (b) a wrong sense for the context; (c) a case word lost, added or moved; (d) a member of a compound dropped; (e) a compound left in Sanskrit; (f) a string of hyphenated nouns that leaves the relation of the members unsaid ("ignorance-exhaustion"); (g) a word supplied that is not in the word ("is"). An article ("the form"), a synonym, or "relying upon" for "having relied on" is BOTH ACCEPTABLE (the author's own glosses use articles).
- **The one fact that explains line 2:** the model answered `"parse": 1` for **138 of 139 words** (the exception: `śāriputra` in 6.2, in a re-ask). It did not choose; line 2 is the lexicon's first candidate. All 14 PARSE errors are "candidate 1 was wrong and a later candidate was right".

## 2. DISAGREEMENTS

Unit.word numbers are the model's (`report.md`, token numbers). Symbols are abbreviated where both sides agree.

### 2a. Words with an error (model, lexicon or both)

| unit.word | surface | model | reference | verdict | correct | kind | cause |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0.1.1 | Prajñāpāramitāhṛdayasūtram | “the Prajñāpāramitāhṛdayasūtra” | “Perfection of Wisdom Heart Sūtra” | MODEL WRONG | reference (author, colophon: “the Heart of the Perfection of Wisdom”) | GLOSS (e) | prompt: rule 3 "names, titles … must NOT be translated" read as covering the title of a work; rule 5's `prajñāpāramitā = perfection of wisdom` ignored |
| 0.1.2 | saṃkṣiptamātṛkā | “the saṃkṣiptamātṛkā” | “short recension” | MODEL WRONG | reference, or “concise matrix” | GLOSS (e) | same |
| 1.1.1 | prajñāpāramitāhṛdayasūtram | as 0.1.1 | as 0.1.1 | MODEL WRONG | reference | GLOSS (e) | same |
| 1.2.1 | saṃkṣiptamātṛkā | as 0.1.2 | as 0.1.2 | MODEL WRONG | reference | GLOSS (e) | same |
| 2.1.2 | sarvajñāya | 🚹⨀④ “the All Knowing” | “to the All Knowing” | MODEL WRONG | reference | GLOSS (c) | model: the dative's "to" was put on the word before (`namaḥ` “salutation to”); rule 2 does not say the preposition stays with the word that carries the case |
| 3.1.6 | caryāṃ | 🚺⨀② “in the course” | “practice” | MODEL WRONG | “the course” / “practice” (accusative, object of `caramāṇo`) | GLOSS (c) | model: glossed the phrase, not the form; rule 2 names prepositions for oblique cases only |
| 3.2.1 | pañca | 🚻⨂① (cand. 1) | 🚹⨂① (cand. 3) | MODEL WRONG | reference (agrees with `skandhāḥ`) | PARSE | model always answers 1; lexicon lists the neuter first |
| 3.2.4 | tān | “and them” | “them” | MODEL WRONG | reference | GLOSS (a) | model echoed the unsplit `tāṃśca` and glossed both parts; the aligner took it for `tān` |
| 3.2.6 | svabhāvaśūnyān | “empty of inherent existent” | “empty of intrinsic nature” | MODEL WRONG | reference (glossary: `svabhāva: intrinsic nature \| inherent existence …`) | CONV | code: the model wrote “empty of inherent existence”; the term list is made from the split members (sva+bhāva+śūnya), so `svabhāva` never reached rule 5 and `bhāva = existent` did; the checker then turned "existence" into "existent" |
| 4.1.2 | śāriputra | 🚹⨀① (cand. 1) | 🚹⨀⓪ (cand. 2) | MODEL WRONG | reference | PARSE | lexicon ranks "nominative with the visarga lost before a vowel" first although `rūpaṃ` follows; model answers 1 |
| 4.1.4 | śūnyatā | “is emptiness” | “emptiness” | MODEL WRONG | reference | GLOSS (g) | model; rule 2 "renders only that word" not obeyed |
| 4.1.6 | śūnyatā | “emptiness indeed” | “emptiness” | MODEL WRONG | reference | GLOSS (a) | fusion echo `śūnyataiva` |
| 4.3.1 | yat | “what form” | “what” | MODEL WRONG | reference | GLOSS (a) | fusion echo `yadrūpaṃ` (kept from pass 1 although pass 3 answered `yad` “which”) |
| 4.3.8 | tadrūpam | 🚻⨀①🆎(tad+rūpa) “that form” | `tat` *️⃣🤟🚻⨀①(tad) “that” + `rūpam` 🚻⨀①(rūpa) “form” | LEXICON slot | reference | LEXICON | the dictionary headword tadrūpa ("thus shaped") is the only reading; the two-word reading is not offered |
| 5.1.1 | evam | “thus indeed” | “thus” | MODEL WRONG | reference | GLOSS (a) | fusion echo `evameva`, three passes running |
| 5.1.2 | eva | unanswered: a 40-word Edgerton entry stands as the gloss | “just” | MODEL WRONG | reference | GLOSS (missing) | fusion echo: `eva` never had its own entry; the re-ask repeats the same prompt and got the same answer; the fallback gloss is Edgerton's special sense of `eva` |
| 6.1.1 | ihaṃ | ?(ihaṃ) “here” | ⏏️(iha) “here” | LEXICON slot | reference | LEXICON | no candidate; gloss right |
| 6.1.2 | śāriputra | 🚹⨀① | 🚹⨀⓪ | MODEL WRONG | reference | PARSE | as 4.1.2 (`sarvadharmāḥ` follows) |
| 6.1.4 | śūnyatālakṣaṇā | 🚺⨀① (cand. 1) | 🚹⨂① (cand. 2) | MODEL WRONG | reference (agrees with `sarvadharmāḥ`; -āḥ before a voiced sound) | PARSE | model answers 1; lexicon lists feminine singular first |
| 6.1.5 | anutpannā | 🚺⨀① | 🚹⨂① | MODEL WRONG | reference | PARSE | same |
| 6.1.6 | aniruddhā | 🚺⨀① “unobstructed” | 🚹⨂① “unceased” | MODEL WRONG | reference (“not stopped”, author) | PARSE + GLOSS (b) | parse as above; gloss copied from the meaning shown (Monier-Williams' "unobstructed, ungovernable, self-willed"), not the negation of niruddha |
| 6.1.7 | amalā | 🚺⨀① | 🚹⨂① | MODEL WRONG | reference | PARSE | as 6.1.4 |
| 6.1.9 | vimalā | 🚺⨀① | 🚹⨂① | MODEL WRONG | reference | PARSE | as 6.1.4 |
| 6.1.11 | ūnā | 🚺⨀① | 🚹⨂① | MODEL WRONG | reference | PARSE | as 6.1.4 |
| 6.1.13 | paripūrṇāḥ | 🚹⨂①(paripūrṇa) | 🚹⨂①🔽(ta)(paripūrṇa) | lexicon | reference (author: 🔽(ta)) | LEXICON | no candidate is a past participle (Cologne `mfn.`) |
| 6.2.1 | tasmāt | “therefore, Śāriputra” | “therefore” | MODEL WRONG | reference | GLOSS (a) | fusion echo `tasmācchāriputra` (pass 1 kept; pass 2 answered `tasmāc` “therefore”) |
| 6.3.2 | cakṣuḥ | 🟢⨂🤟🔄(kṣāyati) “eye, ear, nose, tongue, body, and mind” | one compound 🚻⨂①🆎(cakṣus+śrotra+ghrāṇa+jihvā+kāya+manas) | LEXICON slot | reference | LEXICON | the compound is cut after `cakṣuḥ`; and candidate 1 of the scrap is a perfect of kṣai, above the noun cakṣus |
| 6.3.3 | śrotraghrāṇajihvākāyamanāṃsi | unanswered | (part of the compound) | LEXICON slot | reference | LEXICON | the model answered the whole compound once (rightly, as a reader); the second part had no entry |
| 6.3.6 | rūpaśabdagandharasaspraṣṭavyadharmāḥ | “forms, sounds, smells, tastes, and touches” | “forms, sounds, smells, tastes, tangibles and mental phenomena” | MODEL WRONG | “forms, sounds, smells, tastes, tangibles and phenomena” | GLOSS (d) | model dropped the last member (dharma); rule 2's "one to four words" pushes it to shorten a six-member compound |
| 6.4.2 | cakṣurdhāturyāvanna | 🚻⨀①🆎(kṣāyati+dha+turī+vannā) | `cakṣurdhātuḥ` 🚹⨀①🆎(cakṣus+dhātu) + `yāvat` + `na` | LEXICON slot | reference | LEXICON | the chain -r y- / -n n- is not cut (`cakṣurdhātuḥ` alone analyses rightly) |
| 6.4.3 | manodhātuḥ | 🚹⨀①(manodhātu) “the mind” | 🚹⨀①🆎(manas+dhātu) “mind component” | lexicon + MODEL WRONG | reference | LEXICON + GLOSS (d) | a dictionary headword compound is shown unexpanded (Monier-Williams prints `mano—dhātu`); so `dhātu = component` never reached rule 5 and the model dropped the member |
| 7.1.6 | vidyākṣayo | “knowledge-exhaustion” | “exhaustion of knowledge” | MODEL WRONG | reference | GLOSS (f) | model: hyphenated calque in Sanskrit order; rule 2 says nothing of compounds |
| 7.1.8 | avidyākṣayo | “ignorance-exhaustion” | “exhaustion of ignorance” | MODEL WRONG | reference | GLOSS (f) | same |
| 7.1.9 | yāvat | “as long as” | “up to” | MODEL WRONG | reference (the abbreviating yāvat) | GLOSS (b) | meaning shown is Edgerton's "(1) how (exclamatory)"; neither it nor the model gives "up to, as far as" |
| 7.1.13 | jarāmaraṇakṣayo | 🚹⨂①🆎(jarā+na+mara+nakṣi) | 🚹⨀①🆎(jarā+maraṇa+kṣaya) | LEXICON slot | reference | LEXICON | wrong cut although `jarāmaraṇaṃ` and `vidyākṣayo` are cut rightly beside it |
| 7.1.15 | duḥkhasamudayanirodhamārgā | 🚹⨀① (cand. 1) “dissatisfaction-origin-cessation-path” | 🚹⨂① (cand. 2) “dissatisfaction, origin, cessation and path” | MODEL WRONG | reference | PARSE + GLOSS (f) | lexicon lists a masculine nominative singular first for a form in -ā (not a regular reading of an a-stem); model answers 1 and writes a hyphen string |
| 7.1.19 | prāptitvam | 🚻⨀①🔽(tva)🆎(prāpti+tva) | 🚻⨀①🔽(tva)(prāpti) | lexicon | reference (author's convention: -tva set apart, as in 🔽(tva)🆎(na+prāpti)) | LEXICON | -tva shown both as an affix and as a compound member. Gloss “attainment” / “state of attainment”: BOTH ACCEPTABLE |
| 8.1.2 | śca | ?(śca) “and” | (not a word of the reference) | LEXICON slot | the editor's query: leave unanalysed | LEXICON | the bracketed query of the editor is tokenised as a word |
| 8.1.6 | cittāvaraṇaḥ | “mind-covered” | “having obstruction of mind” | MODEL WRONG | “with obstructed mind” / reference | GLOSS (f) | model: calque that reads as "covered by mind" |
| 8.2.1 | cittāvaraṇana | 🚻⨀①🆎(citta+avara+nanā) “distressed by the non-existence of mind-coverings” | `cittāvaraṇanāstitvāt` 🚻⨀⑤🔽(tva)🆎(citta+āvaraṇa+nāstitva) “because of non-existence of obstruction of mind” | LEXICON slot | reference | LEXICON | cut before `astitvāt` instead of taking nāstitva; the model echoed the whole surface word `cittāvaraṇanāstitvādatrasto` and glossed all of it (and "distressed" for `atrasto` is the opposite sense) |
| 8.2.2 | astitvāt | 🚻⨀⑤🔽(tva)(astitva) “because of the non-existence” | (part of the above) | LEXICON slot | reference | LEXICON | same cut |
| 8.2.4 | viparyāsātikrānto | 🚹⨀①🔽(ta)🆎(viparyāsa+atikrānta) | 🚹⨀①🆎(viparyāsa+atikrānta) | lexicon / code | reference = the author's token | LEXICON | the author writes 🔽(ta) on a simple participle and on na+participle, not on a compound whose last member is a participle; the only candidate carries it. Gloss “surpassing distortion”: BOTH ACCEPTABLE |
| 8.2.5 | niṣṭhanirvāṇaḥ | 🆎(niṣṭha+nirvāṇa) | 🆎(niṣṭhā+nirvāṇa) | lexicon | reference = the author's token | LEXICON | only candidate; first member given as the adjective niṣṭha. Gloss “the final extinguishment”: the glossary's own rendering, BOTH ACCEPTABLE |
| 8.3.1 | tryadhvavyavasthitāḥ | 🚹⨂①🔽(ta)🆎(tryadhva+vyavasthita) “established in the three realms” | 🚹⨂①🆎(tri+adhvan+vyavasthita) “abiding in three times” | lexicon + MODEL WRONG | reference = the author's token | LEXICON + GLOSS (b) | tryadhva not expanded, 🔽(ta) as 8.2.4; the meaning shown for tryadhva is cut off before its sense ("…in comp., of"), and the model guessed "realms" |
| 8.3.7 | abhisaṃbuddhāḥ | 🚹⨂①(abhisambuddha) | 🚹⨂①🔽(ta)(abhisaṃbuddha) | lexicon | reference | LEXICON | no participle candidate (Cologne `mfn.`); the meaning shown ("deeply versed in") misleads, the model's “fully awakened” is right |
| 9.1.3 | prajñāpāramitāmahāmantro | “the Prajñāpāramitā-mahā-mantra” | “great incantation of the perfection of wisdom” | MODEL WRONG | reference | CONV | rule 5 ignored inside a compound (`prajñāpāramitā`, `mantra`), compound left in Sanskrit; the checker did not mend it (it mended the simple `mantraḥ`, 9.1.11) |
| 9.1.4 | mahāvidyāmantro | “the mahā-vidyā-mantra” | “incantation of great knowledge” | MODEL WRONG | reference | CONV | same (`vidyā`, `mantra`) |
| 9.1.5 | anuttaramantro | “the unsurpassed mantra” | “unsurpassed incantation” | MODEL WRONG | reference | CONV | `mantra = incantation` not applied in a compound |
| 9.1.6 | asamasamamantraḥ | “the incomparable mantra” | “incantation equal to the unequalled” | MODEL WRONG | “the unequalled incantation” or reference | CONV | same ("incomparable" itself is acceptable; the author has "unequalled") |
| 9.1.7 | sarvaduḥkhapraśamanaḥ | “the all-dissatisfaction-pacifier” | “allaying all dissatisfaction” | MODEL WRONG | reference / “allayer of all dissatisfaction” | GLOSS (f) | model: hyphen calque |
| 9.1.8 | satyamamithyatvāt | 🚻⨀⑤🆎(sat+yama+mithyatva) | `satyam` 🚻⨀①(satya) “true” + `amithyatvāt` 🚻⨀⑤🔽(tva)🆎(na+mithyā) “because of non-falsity” | LEXICON slot | reference | LEXICON | the -m junction of two words is not cut |
| 9.2.2 | gate | 🚹⨀⑦🔽(ta) (cand. 1) “gone” | 🚺⨀⓪🔽(ta) (cand. 3) “gone one” | MODEL WRONG | reference = the author's token (a locative is defensible in grammar, but the author's reading is the standard and `bodhi` beside it can only be a vocative) | PARSE | model answers 1. Gloss: BOTH ACCEPTABLE (the author has “gone”) |
| 9.2.3 | gate | same | same | MODEL WRONG | reference | PARSE | same |
| 9.2.4 | pāragate | 🚹⨀⑦🆎 (cand. 1) | 🚺⨀⓪🆎 (cand. 3) | MODEL WRONG | reference | PARSE | same. Gloss “gone to the far shore”: BOTH ACCEPTABLE |
| 9.2.5 | pārasaṃgate | 🚹⨀⑦🔽(ta)🆎 (cand. 1) “gone to the far shore” | 🚺⨀⓪🆎(pāra+saṃgata) “one gone completely beyond” | MODEL WRONG | reference | PARSE + GLOSS (d) | parse as above (and candidate 3 would still carry 🔽(ta): the convention of 8.2.4); gloss identical to `pāragate`'s, saṃ- lost |
| 10.1.2 | prajñāpāramitāhṛdayasūtraṃ | as 0.1.1 | as 0.1.1 | MODEL WRONG | reference | GLOSS (e) | as 0.1.1 |

### 2b. Disagreements settled as BOTH ACCEPTABLE (wording only: the remaining gloss rows of `disagreements.md`)

2.1.1 `namaḥ` “salutation to” / “homage” (the "to" is counted once, at 2.1.2); 3.1.1 `ārya` “the ārya”; 3.1.3 “the bodhisattva”; 3.1.5 and 9.1.9 “in the perfection of wisdom”; 3.1.8 “examines” / “looks closely” (author “looks upon”); 3.2.2 “the collections”; 4.1.3, 4.1.8, 4.2.1, 4.2.9 “the form” / “from the form” (the article is odd for a generic noun: prefer none); 4.1.7 `eva` “indeed” / “itself”; 4.2.3, 4.2.8 `pṛthak` “separately” / “separate”; 4.3.6 `yā` “which” / “what”; 5.1.3 the plurals of the dvandva; 6.1.4 “characterized by emptiness” (the author's wording; Australian spelling wants "characterised"); 6.1.5 “unborn” / “unarisen”; 6.1.7 “spotless”; 6.1.9 “pure”; 6.1.13 “complete”; 7.1.10 `na` “not” / “no”; 7.1.19 gloss; 8.1.4, 8.3.4 “relying upon”; 8.2.3 “fearless”; 8.2.4 gloss; 8.2.5 gloss; 8.3.5 “the unsurpassed”; 8.3.7 “fully awakened”; 9.1.11 “the incantation”; 9.2.1 `tadyathā` “thusly” / “namely” (the author: “as follows”; "thusly" is poor English); 9.2.2 to 9.2.4 glosses; 9.2.7 “hail!”.

### 2c. Words where model and reference agree and both deserve a second look (not counted)

- 3.1.1 `ārya` and 3.1.2 `avalokiteśvara`, both 🚹⨀①: in this edition they are the prior members of one compound (`āryāvalokiteśvarabodhisattvo`), so neither stands in a case. The lexicon offers no stem-form (compound member) reading, and the author's own token (of the other edition's `āryāvalokiteśvaro`) is one name. See section 3, query 1.

### 2d. The two unanswered words

- 5.1.2 `eva`: the model wrote `evameva` as one entry in all three passes; the aligner gave that entry to `evam` (it accepts an echo that begins with the listed word), so `eva` stayed empty. The re-ask sends the same prompt, so the same answer came back twice more.
- 6.3.3 `śrotraghrāṇajihvākāyamanāṃsi`: the model answered the whole compound `cakṣuḥśrotraghrāṇajihvākāyamanāṃsi` as one word (which is what it is); the lexicon's wrong cut made that two slots, and the answer went to the first. A lexicon error, not the model's.
- In both, the fallback gloss is the dictionary's raw first entry (40 words for `eva`): a fallback should be the first sense, cut to a few words.

## 3. REFERENCE ERRORS

None found: every disagreement in which the reference's symbols or meaning could be checked against the source, the dictionary and the author's interlinear came out for the reference or as acceptable wording. Two queries, for the author, not corrections:

1. **3.1.1 / 3.1.2 `ārya`, `avalokiteśvara` as 🚹⨀①.** They are compound members in the dsbc text. Either the reference keeps the three-token cut with the first two marked as stem forms (no such symbol is in use), or the unit is one token 🚹⨀①🆎(ārya+avalokiteśvara+bodhisattva), or (the author's convention "names and honorifics whole in stem form") the cut stands as it is. A ruling would settle the lexicon's cut too.
2. **9.2.2 to 9.2.5, the glosses “gone one”, “one gone beyond”.** The author's own tab has “gone”, “gone beyond”, “gone altogether beyond”. Rule 4 of the prompt ("its word gloss is the English alone") allows both; the reference could follow the author's wording.

## 4. CHANGES (most valuable first)

**1. Prompt and aligner: the listed word, not the sentence's spelling (8 words: 6 GLOSS, 2 unanswered; 7 unit re-asks, 41 s).**
- Evidence: the model echoed `tāṃśca`, `śūnyataiva`, `yadrūpaṃ`, `evameva`, `tasmācchāriputra`, `yāvanna`, `cakṣuḥśrotra…`, `cittāvaraṇanāstitvādatrasto` (the spelling of the sentence line) and glossed the fusion; `_align_words` (`interlinear.py`, `echoed.startswith(surfaces[i])`) accepts the fused echo as the answer for the first part, so the fused gloss is kept and is not re-asked.
- Prompt, in place of "(a word written together with another in the sentence is listed as its parts)": "Where the sentence writes two words together, the list gives them as separate numbered words. Answer the list, not the sentence: copy each listed word exactly as the list spells it, give each its own entry, and gloss only that part; never give two listed words one entry or one gloss."
- Code: accept an echo only when it equals the listed word, or is shorter (a truncated echo); an echo longer than the listed word is a fusion: its gloss is discarded and the unit is asked again with one added line naming the fault ("your entry N joined listed words N and N+1: give each its own entry"), in general wording. A later pass's answer for a word replaces a fused first answer.
- Risk: more re-asks at first; a model that writes the junction form of the listed word (`tasmāc` for `tasmāt`) must still be accepted (compare after undoing the final-consonant junction, or accept a difference in the last letter only).

**2. Make the model choose: thinking on for Stage 2, or the form stated before the number (14 PARSE).**
- Evidence: `parse` = 1 for 138 of 139 words; rule 1 (agreement) is in the prompt and had no effect; thinking was off in this run although the design has it on for all three stages.
- Change: run Stage 2 with thinking on (the design's setting), and/or add a field before `parse` in the answer's form: `{"n": 2, "word": "…", "form": "nominative plural masculine, agrees with word 1", "parse": 3, "gloss": "…"}`, with the instruction "First write in "form" the case, number and gender (or person, number and tense) the sentence requires for this word and what it agrees with or depends on; then give in "parse" the number of the candidate that has exactly that form." Add to rule 1: "Words that stand in a series with the same ending have the same case; a series that contains a word of address is a series of vocatives."
- The code can check `form` against the chosen candidate and take the candidate that matches the stated form when the number disagrees.
- Risk: about a third more output tokens; thinking tokens need the headroom; the vocative sentence may over-apply to a locative series, so check on a whole text.

**3. Lexicon: the order of a word's candidates (so that candidate 1 is right far more often: 10 of the 14 PARSE errors even if the model keeps answering 1).**
- (a) A nominative "with the visarga lost before a vowel" (a form in -a of an a-stem) is offered first only when the next word begins with a vowel other than a; otherwise the vocative comes first. Targets `śāriputra` ×2. Another text: `kauśika`, `ānanda`, `subhūte`-type addresses in any sūtra prose. Risk: texts written with hiatus or with the junctions undone; so reorder, do not remove.
- (b) Among readings of one lemma that differ only in gender, number or case (an adjective, a participle, a numeral, a compound offered in several genders), those that agree with a noun of fixed gender in the same sentence come first, the nearest noun deciding; a form in -ā before a voiced sound counts as a possible masculine nominative plural. Targets `pañca`, `śūnyatālakṣaṇā`, `anutpannā`, `aniruddhā`, `amalā`, `vimalā`, `ūnā`. Another text: `ye dharmā hetuprabhavā`; the Diamond's `sarve … parinirvāpayitavyāḥ`. Risk: a predicate adjective that agrees with a different noun; measure by "first candidate = corrected token" over the MMK and the Diamond before and after.
- (c) A regular reading comes before an irregular one of the same lemma: a masculine nominative singular is not a regular reading of an a-stem form in -ā (`duḥkhasamudayanirodhamārgā`: plural first); a noun reading comes before a perfect of a rare root (`cakṣuḥ`: cakṣus before kṣāyati). Risk: verse texts in Buddhist Hybrid Sanskrit where -ā singulars are real; they stay as later candidates.

**4. Glossary terms in compounds, and the wording of rules 3 and 5 (5 CONV, 5 GLOSS (e), 1 GLOSS (d)).**
- Code: match the glossary against a token's members and also against adjacent members joined (sva+bhāva = svabhāva), the longest match first and suppressing its parts (so `bhāva = existent` is not listed, and the checker does not rewrite, where svabhāva covers it); and against the last segment of an unexpanded dictionary compound (manodhātu → dhātu). The checker must not replace a word inside a gloss by a rendering that makes it ungrammatical ("inherent existent").
- Prompt, rule 5 opening: "These technical terms take these glosses, also where the term is a member of a compound:". Rule 3, in place of "Honorifics, names, titles and customary forms of address": "Honorifics, the names of persons and places, the titles of persons and customary forms of address"; and at its end: "Everything else is translated: the title of a text, the name of a teaching or a formula, and every compound is glossed in English, member by member."
- Evidence: 0.1.1, 0.1.2, 1.1.1, 1.2.1, 10.1.2, 9.1.3 to 9.1.6, 3.2.6, 6.4.3. Risk: a compound that is a person's name (the lexicon marks names; they stay under the first clause).

**5. Prompt rule 2: what a gloss may and may not contain (about 10 GLOSS).**
- Wording to add: "The preposition stays with the word that carries the case ("homage" + "to the teacher", never "homage to" + "the teacher"); a nominative or an accusative takes no preposition. Supply nothing that the word does not say: no "is", no "and", no word of a neighbour. A compound's gloss renders every member, in English order with the word that relates them (of, by, in, and), never a string of hyphenated nouns; a compound that lists several things may run over four words. Two different words do not get the same gloss when a prefix distinguishes them."
- Evidence: 2.1.2, 3.1.6, 4.1.4, 6.3.6, 7.1.6, 7.1.8, 7.1.15, 8.1.6, 9.1.7, 9.2.5. Risk: longer glosses for long compounds (wanted here); the examples are not words of this text.

**6. Lexicon: the tokens and meanings no choice can mend (17 LEXICON words, 4 GLOSS).** Each a general rule, each to be scanned over the Heart, the Diamond and the MMK before and after:
- (a) Chains: a visarga, -r or -m junction between two members or words is tried before any cut that leaves a scrap or a function word inside a compound (`cakṣuḥ`+`śrotra…` as one compound, `…dhātur yāvan na`, `satyam amithyatvāt`, `cittāvaraṇa`+`nāstitva`, `jarā+maraṇa+kṣaya` against jarā+na+mara+nakṣi); a cut whose members are dictionary headwords or glossary terms and are fewer outranks one with more and shorter parts. Risk: the ranking of splits that survived five scans (`docs/sanskrit-scope.md` §6): add as a criterion, do not reorder.
- (b) A dictionary headword that is also two words (`tadrūpam`) is offered both ways; a dictionary compound is shown expanded where the dictionary marks its members (`mano—dhātu`, `try-adhva`). An editor's query in brackets (`(śca ?)`) is not a word of the sentence.
- (c) Symbols: an adjective in -ta/-na that is the participle of a prefixed root is marked 🔽(ta) (`paripūrṇa`, `abhisaṃbuddha`; other texts: `saṃskṛta`, `pratipanna`); a compound whose last member is a participle carries no 🔽(ta) unless it is na+participle (the author's tokens); -tva is an affix only, never also a member (`prāptitva`).
- (d) Meanings shown: for a particle or adverb the language's own table (`PARTICLES`) or Monier-Williams' general sense comes before Edgerton's special one (`eva`, `yāvat`); a member's meaning is cut after its leading brackets and cross-references are skipped, so that the first sense survives (`tryadhva`, `niṣṭha`, `hṛdaya`, `sama`); for na+participle the negated member's sense is shown, not a lexicalised adjective's (`aniruddha`); an unanswered word's fallback gloss is that short first sense, never a whole entry.

## 5. MODEL NOTES

- JSON: valid in all three calls, `finish: stop`, no truncation (6,513 output tokens, 177 s for the whole text in one pass); unit numbers and word numbers were the prompt's wherever it did not fuse words.
- It does not choose a parse: 138 of 139 answers are `1`. Line 2 of this run is the lexicon's ranking.
- It echoes the sentence's spelling, not the listed word, at every junction (8 places) and glosses the fusion; the same wrong answer comes back on an identical re-ask.
- It uses the candidates' meanings when they are short and plain ("unborn", "spotless", "unobstructed") and its own knowledge when they are not ("fully awakened", "practising"); a truncated or special-sense meaning misleads it (`yāvat`, `tryadhva`, `aniruddha`).
- Rule 5 is obeyed for simple words (apperception, mental constructions, dissatisfaction, extinguishment, (past)) and ignored inside compounds whose members it treats as a name (the mantra compounds, the titles).
- Typical gloss failures: compounds as hyphen strings in Sanskrit order; the last member of a long list dropped; a preposition or "is" moved between neighbours; articles added freely (harmless).
- Names and honorifics are kept bare as the rules ask (Śāriputra, Avalokiteśvara, ārya, bodhisattva); no parenthetical glosses.
- Without thinking it is fast and well formed but does no grammar; the grammar must come from thinking, from the stated-form field, or from the order of the candidates.

## 6. STOP?

**No.** General changes remain for at least 14 PARSE, most of the 30 GLOSS/CONV and the 17 LEXICON words (changes 1 to 6).
