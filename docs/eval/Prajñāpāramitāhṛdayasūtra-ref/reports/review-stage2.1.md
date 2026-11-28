# Review of the reference Stage 2 (lines 2 and 3): Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā]

## 1. VERDICT

`VERDICT:` NOT CLEAN. 15 errors: PARSE 12, GLOSS 1, CONV 1, COMPLETENESS 1 (12 certain, 3 probable); and 7 smaller points of line 2 (4 probable, 3 doubtful).

Where the 15 come from:

- **8 PARSE: the dictionary offers no right candidate** (10 word slots: 4.3.8; 6.1.1; 6.3.2 with 6.3.3; 6.4.2; 7.1.13; 8.1.2; 8.3.1 with 8.3.2; 9.1.8). For these the number in `stage2.json` cannot be right whichever is chosen, so the reference has to carry the correct symbols by hand, and a later grade must not count a model's choice among the wrong candidates.
- **3 PARSE and 1 GLOSS: in the readable form only** (4.1.2, 6.1.2, 6.2.2: Śāriputra; the gloss of 6.4.2). `stage2.json` is right at the first three; the fault is in how the answer becomes lines 2 and 3.
- **1 PARSE: a reading of the edition** (8.2.4).
- **1 COMPLETENESS: one sentence in two units** (8.1 and 8.2).
- **1 CONV: the writer's gloss of ārya** (3.1.1), already bare in the readable form.

What is sound. All 22 units and all 139 words are answered, and every parse number exists among its word's candidates. Wherever the dictionary offers the right candidate, the writer chose it (case, number, gender, person, tense, lemma), including the less obvious ones: pañca as masculine nominative (3.2.1); the six predicates of 6.1 as masculine nominative plural with the visarga lost; śūnyatāyā as ablative with pṛthak (4.2.6); duḥkhasamudayanirodhamārgā as plural (7.1.15); atrasta and abhisaṃbuddha by the right lemma (8.3.3, 8.4.7). No gloss is wrong for its word and form, the glossary renderings of rule 5 are kept (bhāva inside svabhāva rightly excepted: READINGS 8), the names are bare, and the vocatives of the mantra have their English alone.

## 2. ERRORS

In the second column, where `stage2.json` and the readable form (`stage2-run/report.md`) agree, the value is given once.

| location (unit.word) | what the reference says (symbols, gloss) | what it should be (symbols, gloss) | kind | lexicon gap | how sure |
| --- | --- | --- | --- | --- | --- |
| 3.1.1 ārya | `stage2.json`: candidate 1, 🚹⨀①(ārya) “liberated”. Readable form: 🚹⨀①(ārya) “ārya”. | 🚹⨀①(ārya) “ārya”. Before a name it is the honorific, left as it stands (rule 3 of the prompt; the dictionary itself counts it an honorific), as the readable form already has it. The glossary's ārya = liberated is for the term. | CONV | no | probable |
| 4.1.2 śāriputra | `stage2.json`: candidate 2, 🚹⨀⓪(śāriputra) “Śāriputra” (right). Readable form: 🚻⨀⓪🆎(śāri+putra) “śāri (L. also written śārī or sāri) a partic. bird (= śār”. | 🚹⨀⓪(śāriputra) “Śāriputra” | PARSE, with CONV (readable form only) | no | certain |
| 6.1.2 śāriputra | the same as 4.1.2 | 🚹⨀⓪(śāriputra) “Śāriputra” | PARSE, with CONV (readable form only) | no | certain |
| 6.2.2 śāriputra | the same as 4.1.2 | 🚹⨀⓪(śāriputra) “Śāriputra” | PARSE, with CONV (readable form only) | no | certain |
| 4.3.8 tadrūpam | candidate 1, 🚻⨀①🆎(tad+rūpa) “that, form” | Two words, as yadrūpaṃ is two in the same sentence. tat: *️⃣🤟🚻⨀①(tad) “that”. rūpam: 🚻⨀①(rūpa) “form”. | PARSE (word division) | yes | certain |
| 6.1.1 ihaṃ | parse 0, ?(ihaṃ) “here” | ⏏️(iha) “here”. The edition's ihaṃ is a misprint (or a Prakrit by-form) of iha, which the same formula has at 4.1. | PARSE | yes (no candidate) | certain |
| 6.3.2 cakṣuḥ and 6.3.3 śrotraghrāṇajihvākāyamanāṃsi | 6.3.2: candidate 2, 🚻⨀①(cakṣus) “eye”. 6.3.3: candidate 1, 🚻⨂①🆎(śrotra+ghrāṇa+jihvā+kāya+manas) “ear, nose, tongue, body and mind”. | One word, the compound of six: cakṣuḥśrotraghrāṇajihvākāyamanāṃsi 🚻⨂①🆎(cakṣus+śrotra+ghrāṇa+jihvā+kāya+manas) “eye, ear, nose, tongue, body and mind”. | PARSE (word division) | yes | certain |
| 6.4.2 cakṣurdhāturyāvanna | candidate 1, 🚻⨀①🆎(kṣāyati+dha+turī+vannā); gloss in `stage2.json` “eye component, up to no” | Three words. cakṣurdhātuḥ (written -dhātur before y): 🚹⨀①🆎(cakṣus+dhātu) “eye component”. yāvat (written yāvan before n): ⏏️(yāvat) “up to”. na: ⏏️(na) “no”. | PARSE (word division) | yes | certain |
| 6.4.2 cakṣurdhāturyāvanna, the gloss | Readable form: “Cakṣurdhāturyāvannā” (the writer's gloss replaced by the wrong compound, taken for a name). | The three glosses of the row above: “eye component”, “up to”, “no”. | GLOSS (readable form only) | yes (the wrong candidate is reported as a name) | certain |
| 7.1.13 jarāmaraṇakṣayo | candidate 1, 🚹⨂①🆎(jarā+na+mara+nakṣi) “exhaustion of ageing and death” | 🚹⨀①🆎(jarā+maraṇa+kṣaya) “exhaustion of ageing and death”: singular, of kṣaya, like vidyākṣayo and avidyākṣayo before it. The gloss is right as it is. | PARSE (members, lemma, number) | yes | certain |
| 8.1.2 śca | parse 0, ?(śca) “and” | Not a word of the sūtra: “(śca ?)” is the editor's query, proposing bodhisattvaśca for bodhisattvasya. Best left out of the analysis; if it is kept, ⏏️(ca) “and”, the ś being the nominative ending of the conjecture. | PARSE | yes (no candidate) | probable |
| 8.1 and 8.2, the units | Two units: “bodhisattvasya(śca ?)” and “prajñāpāramitāmāśritya viharati cittāvaraṇaḥ”. | One unit: it is one sentence, cut at the question mark of the editor's query. The words' analyses do not change; Stage 3's line does. | COMPLETENESS (unit boundary) | no | certain |
| 8.2.4 cittāvaraṇaḥ | candidate 1, 🚹⨀①🆎(citta+āvaraṇa) “having obstruction of mind” (right for the word as printed) | The reading the sentence needs is viharaty acittāvaraṇaḥ: 🚹⨀①🆎(na+citta+āvaraṇa) “without obstruction of mind”. See READINGS 3. | PARSE, with GLOSS (reading of the edition) | no (the dictionary reads acittāvaraṇaḥ rightly; the printed word has no a-) | probable (it emends the edition: the author's ruling) |
| 8.3.1 cittāvaraṇana and 8.3.2 astitvāt | 8.3.1: candidate 1, 🚻⨀①🆎(citta+avara+nanā) “of obstruction of mind, non-”. 8.3.2: candidate 1, 🚻⨀⑤🔽(tva)(astitva) “because of existence”. | One word, a compound in the ablative: cittāvaraṇanāstitvāt 🚻⨀⑤🔽(tva)🆎(citta+āvaraṇa+nāsti), nāsti being na+asti: “because of non-existence of obstruction of mind”. | PARSE (word division), with GLOSS | yes | certain |
| 9.1.8 satyamamithyatvāt | candidate 1, 🚻⨀⑤🆎(sat+yama+mithyatva) “true, because of non-falsity” | Two words. satyam: 🚻⨀①(satya) “true”. amithyatvāt: 🚻⨀⑤🔽(tva)🆎(na+mithyā) “because of non-falsity” (the dictionary, given the word alone, has it as not + mithyatva). | PARSE (word division) | yes | certain |

### Smaller points of line 2

All on the dictionary's side: the candidate the writer chose is the right one in case, number and gender, and the gloss is right. They are measured against the conventions as `CLAUDE.md` states them (every past participle 🔽(ta); compounds fully expanded; -tva set apart). I have not seen the author's own Heart Sūtra tab, so each is for the author's standard to confirm.

| location (unit.word) | what the reference says (symbols, gloss) | what it should be (symbols, gloss) | kind | lexicon gap | how sure |
| --- | --- | --- | --- | --- | --- |
| 8.4.7 abhisaṃbuddhāḥ | 🚹⨂①(abhisaṃbuddha) “fully awakened to” | 🚹⨂①🔽(ta)(abhisaṃbuddha), the same gloss: a past participle, here the sentence's predicate; the dictionary lists it as an adjective only. | PARSE (participle affix) | yes | probable |
| 9.2.4 pāragate | 🚺⨀⓪🆎(pāra+gata) “one gone beyond” | 🚺⨀⓪🔽(ta)🆎(pāra+gata), the same gloss, as gate (9.2.2, 9.2.3) and pārasaṃgate (9.2.5) have it in the same line. | PARSE (participle affix) | yes | probable |
| 6.4.3 manodhātuḥ | 🚹⨀①(manodhātu) “mind component” | 🚹⨀①🆎(manas+dhātu), the same gloss, as the dictionary expands cakṣurdhātu (cakṣus+dhātu) in the same sentence. | PARSE (compound not expanded) | yes | probable |
| 7.1.19 prāptitvam | 🚻⨀①🔽(tva)🆎(prāpti+tva) “state of attainment” | 🚻⨀①🔽(tva)(prāpti), the same gloss: -tva is set apart once, not also counted a member. | PARSE (affix shown twice) | yes | probable |
| 6.1.13 paripūrṇāḥ | 🚹⨂①(paripūrṇa) “full” | 🚹⨂①🔽(ta)(paripūrṇa), the same gloss: a participle by formation, an adjective by use. | PARSE (participle affix) | yes | doubtful |
| 8.4.1 tryadhvavyavasthitāḥ | 🚹⨂①🔽(ta)🆎(tryadhva+vyavasthita) “abiding in three times” | 🚹⨂①🔽(ta)🆎(tri+adhvan+vyavasthita), the same gloss, if tryadhva is to be expanded. | PARSE (compound not fully expanded) | yes | doubtful |
| 9.1.3 and 9.1.4, the member mahā | 🆎(prajñā+pāramitā+mahā+mantra), 🆎(mahā+vidyā+mantra); the dictionary entry attached to the member is mahā “a cow” | The member is mahat in its compound form, “great” (the writer glossed it so). Line 2 prints mahā either way; mahat only if the standard cites the stem. | PARSE (member's lemma) | yes | doubtful |

### What `kavi analyse` shows at the gaps

For whoever mends the dictionary (I changed nothing):

- **tadrūpam** (4.3.8): `tadrūpa` is a headword of Monier-Williams ("thus shaped") and is preferred to tat + rūpam; `yadrūpaṃ` is cut yat + rūpaṃ.
- **cakṣuḥśrotra…** (6.3.2, 6.3.3): the word is cut after cakṣuḥ; the remainder is read as the compound of five.
- **cakṣurdhāturyāvanna** (6.4.2): `cakṣurdhātuḥ`, `cakṣurdhāturyāvat` (= cakṣurdhātuḥ + yāvat) and `yāvanna` (= yāvat + na) are each read rightly; the three together are not. The wrong compound, which ends in vannā (a woman's name), is reported as a name (Cakṣurdhāturyāvannā), which is the readable form's gloss.
- **jarāmaraṇakṣayo** (7.1.13): `jarāmaraṇakṣayaṃ` and `jarāmaraṇakṣayāt` are read rightly (jarā+maraṇa+kṣaya); the nominative in -o, and in -aḥ, is read as the plural of a stem in -kṣi.
- **cittāvaraṇanāstitvāt** (8.3.1, 8.3.2): the stem `cittāvaraṇanāstitva` is read rightly (citta+āvaraṇa+nāsti+tva); the ablative is cut cittāvaraṇana + astitvāt.
- **satyamamithyatvāt** (9.1.8): `satyam` and `amithyatvāt` are each read rightly when given alone.
- **ihaṃ**, **śca** (6.1.1, 8.1.2): not in the dictionary.
- **acittāvaraṇaḥ** (8.2.4): read rightly (na+citta+āvaraṇa), also inside `viharatyacittāvaraṇaḥ`.
- **śāriputra**: reported as a name (Śāriputra), and **ārya** as an honorific; the readable form nevertheless shows Śāriputra as the neuter compound śāri+putra with the dictionary's text for a gloss.

## 3. READINGS

Statements about other recensions and translations are from memory; nothing was looked up for this review.

1. **9.2.2 to 9.2.6, the mantra (gate gate pāragate pārasaṃgate bodhi).** The forms in -e allow three readings. (a) Feminine vocative singular, the reference's (candidate 3), with bodhi a vocative in -i (the dictionary's own note: Edgerton § 10.33): a chain of addresses closed by svāhā, the form such formulas regularly take, gate and the rest either addressing the perfection of wisdom or describing bodhi. (b) Masculine or neuter locative singular (candidates 1 and 2), "when gone …", which leaves bodhi without a construction. (c) An eastern nominative singular in -e, "gone, gone …", which the familiar English versions in effect translate; it is not among the candidates. I prefer (a): it is the only reading in which every word, bodhi included, has a regular construction. The reference stands, and its glosses follow rule 4 (the English alone). A later grade should treat (b) as a reading, not an error. In pārasaṃgate, sam- is either completive ("gone completely beyond", the reference) or saṃgata is "arrived at" ("arrived at the far shore"); either stands.
2. **6.1.4 śūnyatālakṣaṇā.** (a) One compound, śūnyatā+lakṣaṇa, describing sarvadharmāḥ: "having emptiness as characteristic" (the reference). (b) Two words in sandhi, śūnyatā and alakṣaṇāḥ: "[are] emptiness, without characteristic", which would open the run of privatives (alakṣaṇā anutpannā aniruddhā amalā) and is, as far as I remember, how the Tibetan translation divides it. The edition's spelling allows both, since it writes a fused vowel junction as one word (śūnyataiva, nonā). I prefer (a), the usual reading of the Sanskrit and the one the Chinese versions reflect; the dictionary offers only (a). The reference stands. Reading (b) would be 🚺⨀①(śūnyatā) “emptiness” and 🚹⨂①🆎(na+lakṣaṇa) “without characteristic”.
3. **8.2.4 cittāvaraṇaḥ.** As printed: "dwells having obstruction of mind", followed at 8.3 by "because of non-existence of obstruction of mind, unafraid". The two can stand together only as successive states (first obstructed, then not), which the sentence does not say. Other recensions read viharaty acittāvaraṇaḥ, "dwells without obstruction of mind", which 8.3 then takes up as its reason; in the edition's division viharati cittāvaraṇaḥ the a- is lost. I think the sentence needs acittāvaraṇaḥ. Whether the reference follows the print or the reading the sentence needs is the author's ruling; whichever it is, the reference's three stages must agree on it.
4. **8.1.1 bodhisattvasya and the query "(śca ?)".** The transmitted word is the genitive. The editor proposes bodhisattvaśca, a nominative with ca, to give viharati a subject. So: (a) the genitive with prajñāpāramitām, "having relied on the bodhisattva's perfection of wisdom, [one] dwells …", the subject unexpressed; (b) the conjecture, "and the bodhisattva, having relied on the perfection of wisdom, dwells …". In fuller recensions the genitive stands beside a preceding aprāptitvāt which this edition lacks. I prefer to analyse the word as printed (the reference's 🚹⨀⑥ “of the bodhisattva”) and to leave the query out of the analysis (ERRORS, 8.1.2).
5. **9.1.8 satyam** (once the word is divided). Neuter nominative singular, a predicate "true" or "truth" (the series is masculine, so it is no attribute of mantraḥ), or the indeclinable satyam "truly"; the dictionary has both. I prefer the nominative: "[it is] true, because of non-falsity". ⏏️(satyam) “truly” is a reading, not an error.
6. **9.1.3 prajñāpāramitāmahāmantro.** One compound as printed, with the masculine jñātavyaḥ agreeing with it: "the great incantation of the perfection of wisdom is to be known as …" (the reference). Other recensions have jñātavyam and prajñāpāramitā as a nominative of its own; not this edition. The reference stands.
7. **3.2.1 and 3.2.2 pañca skandhāḥ.** Nominative, and the form can be nothing else: an elliptical clause for what he saw ("[there are] five collections"), taken up by tān. The reference stands.
8. **3.2.6 svabhāvaśūnyān.** "Empty of intrinsic nature" (śūnya with the thing lacking), the reference's, against "empty by nature". The first is the sense of the phrase in this literature and follows the author's svabhāva = intrinsic nature. Rule 5 of the prompt lists bhāva = existent and not svabhāva, because the dictionary cuts the compound sva+bhāva+śūnya; the writer rightly did not apply it here. A later run that obeys rule 5 to the letter will differ from the reference at this word through the prompt, not through the model.
9. **6.1.7 and 6.1.9 amalā, na vimalā.** amala is "without stain" and vimala "with the stain gone". The reference's “stainless” and “freed from stain” keep the two apart and give the pair its sense ("stainless, not freed from stain"). Other recensions have avimalā; the sense is the same. No change.
10. **8.3.5 niṣṭhanirvāṇaḥ.** niṣṭha- as printed, niṣṭhā- in other recensions; either way the compound describes the unexpressed subject, and the glossary fixes the rendering. No change.
11. **7.1.19 prāptitvam, and the paragraph that ends with it.** Fuller recensions have na prāptiḥ here and aprāptitvāt with the next sentence. As printed the word is a regular neuter nominative. No change.
12. **3.1.1 to 3.1.3.** āryāvalokiteśvarabodhisattvo is one compound (the dictionary reads it so when the word is given alone), shown as three words so that the name and its titles stand whole; ārya and avalokiteśvara therefore carry the nominative singular of the whole. Acceptable.
13. **0.1.2 and 1.2.1 saṃkṣiptamātṛkā.** The editor's label for the shorter of his two texts; mātṛkā here is the matrix, the source text. “short recension” gives the sense; “concise” would be nearer to saṃkṣipta. No change needed.
14. **2.1.1 namaḥ.** Nominative (the reference) or accusative; no difference of sense.
15. **Length of glosses.** Twelve glosses have more than rule 2's four words (the title three times, 5.1.3, 6.3.3, 6.3.6, 6.4.2, 7.1.13, 7.1.15, 8.3.1, 9.1.3, 9.1.6). Each is a compound whose members each need a word, or a glossary rendering that is itself several words. I do not count them as errors.

## 4. STOP?

No. To change before this stage is frozen: the 12 certain errors (the 8 words or word pairs with no right candidate, which need the correct symbols written in by hand; Śāriputra three times and the gloss of 6.4.2 in the readable form; units 8.1 and 8.2 as one), and decisions on the 3 probable ones (ārya at 3.1.1, the editor's query at 8.1.2, acittāvaraṇaḥ at 8.2.4) and on the 4 probable smaller points of line 2.

---

Scope: read for this review were the original text, `stage2.json`, `prompt2.1.txt`, `stage2-run/report.md` and `src/kavi/grammar.py`, and nothing else (so not the skills and the plan that `CLAUDE.md` names: the task's limit on reading excluded them); `kavi analyse --lang sa` was run on single words and sentences, with no translation and no model. Time: 2026-11-14, about 19:33 to 19:52 (about 19 minutes).
