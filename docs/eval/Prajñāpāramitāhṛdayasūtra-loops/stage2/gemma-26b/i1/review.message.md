[The final message of the Stage 2 iteration 1 reviewer (fable, effort default), saved as delivered. It is model output, not the author's word. The full report is `review.md` in this folder.]

Full report written to /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-loops/stage2/gemma-26b/i1/review.md (nothing else changed, no model run).

`VERDICT:` 139 model words (reference 140); 129 graded on the model's choice, 10 set aside as lexicon slots with no right candidate. Model errors: PARSE 14, GLOSS 25, CONV 5 (41 distinct words; 3 carry a PARSE and a GLOSS error). LEXICON 17 (the 10 slots + 7 more words whose right symbols no candidate offers). Reference errors found: 0 (2 queries for the author). Agreement with the reference: symbols 108/129 = 83.7%; meaning 99/129 = 76.7%.

**Word rates (for comparison across iterations)**
- Graded: 129 (139 less the slot tokens `tadrūpam`, `ihaṃ`, `cakṣuḥ`, `śrotraghrāṇajihvākāyamanāṃsi`, `cakṣurdhāturyāvanna`, `jarāmaraṇakṣayo`, `śca`, `cittāvaraṇana`, `astitvāt`, `satyamamithyatvāt`).
- PARSE 14/129 = 10.9%: `pañca`; `śāriputra` in 4.1 and 6.1; `śūnyatālakṣaṇā`, `anutpannā`, `aniruddhā`, `amalā`, `vimalā`, `ūnā`; `duḥkhasamudayanirodhamārgā`; `gate` twice, `pāragate`, `pārasaṃgate`. In every one, candidate 1 was wrong and a later candidate was right.
- GLOSS 25/129 = 19.4%:
  - 6 fusion glosses plus 1 unanswered word (`eva`);
  - 5 titles left in Sanskrit;
  - 5 hyphen calques;
  - 3 wrong senses (`aniruddhā` "unobstructed", `yāvat` "as long as", `tryadhva…` "three realms");
  - 3 members or prefixes dropped;
  - 2 case-word faults (`sarvajñāya`, `caryāṃ`) and 1 supplied "is".
- CONV 5/129 = 3.9%: `svabhāvaśūnyān` "empty of inherent existent", and the four mantra compounds.
- LEXICON 17: the 10 slots plus `paripūrṇāḥ`, `manodhātuḥ`, `prāptitvam`, `viparyāsātikrānto`, `niṣṭhanirvāṇaḥ`, `tryadhvavyavasthitāḥ`, `abhisaṃbuddhāḥ`.
- Symbols right where a right candidate existed: 108/122 = 88.5%. Words right in both lines: 83/129 = 64.3%.
- Unanswered: 2. `eva` is the model's (fusion echo); `śrotraghrāṇa…` is the lexicon's wrong cut.
- Reference queries, not errors:
  - `ārya` and `avalokiteśvara` are marked 🚹⨀① although they are compound members in this edition.
  - The reference has "gone one" where the author's own tab has "gone".

**CHANGES (most valuable first)**

1. **Prompt and aligner: the listed word, not the sentence's spelling** (6 GLOSS, 2 unanswered, 7 unit re-asks).
   - Evidence: the model echoes the fused spelling (`tāṃśca`, `śūnyataiva`, `yadrūpaṃ`, `evameva`, `tasmācchāriputra`, `yāvanna`, …) and glosses both parts. `_align_words` in `interlinear.py` accepts it through `echoed.startswith(surfaces[i])`, so the fused gloss is kept.
   - Prompt, replacing the parenthesis about parts: "Where the sentence writes two words together, the list gives them as separate numbered words. Answer the list, not the sentence: copy each listed word exactly as the list spells it, give each its own entry, and gloss only that part; never give two listed words one entry or one gloss."
   - Code: accept an echo only if it equals the listed word or is shorter. A longer echo is a fusion: discard its gloss and re-ask with a line naming the fault. A later pass's answer replaces a fused first answer.
   - Risk: a junction spelling of the listed word (`tasmāc` for `tasmāt`) must still be accepted.

2. **Make the model choose** (14 PARSE).
   - Evidence: `parse` = 1 for 138 of 139 words; rule 1 had no effect; thinking was off, though the design has it on.
   - Change: turn thinking on for Stage 2, and/or add a field before `parse`: `"form": "nominative plural masculine, agrees with word 1"`.
   - Instruction for it: "First write in "form" the case, number and gender (or person, number and tense) the sentence requires for this word and what it agrees with or depends on; then give in "parse" the number of the candidate that has exactly that form."
   - Add to rule 1: "Words that stand in a series with the same ending have the same case; a series that contains a word of address is a series of vocatives."
   - The code can check `form` against the candidate chosen.
   - Risk: about a third more output tokens; the vocative sentence may over-apply to a locative series.

3. **Lexicon: the order of candidates** (10 of the 14 PARSE errors go even if the model keeps answering 1).
   - (a) A nominative "with the visarga lost before a vowel" comes first only when the next word begins with a vowel other than a; otherwise the vocative comes first. Targets `śāriputra` twice; elsewhere `kauśika`, `ānanda`.
   - (b) Among readings of one lemma that differ only in gender, number or case, those agreeing with a noun of fixed gender in the same sentence come first, the nearest noun deciding. A form in -ā before a voiced sound counts as a possible masculine nominative plural. Targets `pañca` and the six predicates of 6.1; elsewhere `ye dharmā hetuprabhavā`.
   - (c) A regular reading comes before an irregular one: no masculine nominative singular first for an a-stem form in -ā, and a noun before a perfect of a rare root (`cakṣus` before `kṣāyati`).
   - Risk: predicate adjectives agreeing with another noun, and BHS verse singulars in -ā. Reorder only, never remove, and measure "first candidate = corrected token" over the MMK and the Diamond before and after.

4. **Glossary terms in compounds; wording of rules 3 and 5** (5 CONV, 5 untranslated titles, `manodhātuḥ`).
   - Code: match the glossary against adjacent members joined (sva+bhāva = `svabhāva`), longest first and suppressing its parts, and against the last segment of an unexpanded dictionary compound (`manodhātu` → `dhātu`).
   - Code: the checker must not make a gloss ungrammatical. The model wrote "inherent existence"; the checker turned it into "inherent existent".
   - Rule 5 opening: "These technical terms take these glosses, also where the term is a member of a compound:".
   - Rule 3 opening: "Honorifics, the names of persons and places, the titles of persons and customary forms of address"; and at its end: "Everything else is translated: the title of a text, the name of a teaching or a formula, and every compound is glossed in English, member by member."
   - Risk: compounds that are personal names; the lexicon marks those.

5. **Prompt rule 2: what a gloss contains** (about 10 GLOSS).
   - Add: "The preposition stays with the word that carries the case ("homage" + "to the teacher", never "homage to" + "the teacher"); a nominative or an accusative takes no preposition. Supply nothing that the word does not say: no "is", no "and", no word of a neighbour. A compound's gloss renders every member, in English order with the word that relates them (of, by, in, and), never a string of hyphenated nouns; a compound that lists several things may run over four words. Two different words do not get the same gloss when a prefix distinguishes them."
   - Risk: longer glosses for long compounds, which is wanted here.

6. **Lexicon: tokens and meanings no choice can mend** (17 LEXICON words, 4 GLOSS). Each is a general rule and needs whole-text scans of the Heart, the Diamond and the MMK.
   - (a) Chains: try a visarga, -r or -m junction between members or words before any cut that leaves a scrap or a function word inside a compound. A cut with fewer members that are headwords or glossary terms outranks one with more and shorter parts (jarā+maraṇa+kṣaya against jarā+na+mara+nakṣi). Add this as a criterion; do not reorder the ranking in `docs/sanskrit-scope.md` §6.
   - (b) Offer a headword that is also two words both ways (`tadrūpam`). Expand a dictionary compound where the dictionary marks its members (`mano—dhātu`, `try-adhva`). An editor's bracketed query (`(śca ?)`) is not a word.
   - (c) Symbols: mark 🔽(ta) on an adjective in -ta/-na that is the participle of a prefixed root (`paripūrṇa`, `abhisaṃbuddha`; elsewhere `saṃskṛta`, `pratipanna`). Put no 🔽(ta) on a compound whose last member is a participle unless it is na+participle, as the author's tokens have it. Treat -tva as an affix only, never also a member.
   - (d) Meanings shown:
     - for a particle, `PARTICLES` or Monier-Williams' general sense before Edgerton's special one (`eva`, `yāvat`);
     - a member's meaning cut after its leading brackets, so the first sense survives (`tryadhva`, `niṣṭha`, `hṛdaya`);
     - for na+participle, the negated member's sense (`aniruddha`);
     - an unanswered word's fallback gloss is the short first sense, never a whole entry.

**MODEL NOTES**
- JSON was valid in all three calls with no truncation (6,513 tokens, 177 s for the whole text in one pass); unit and word numbers were right wherever it did not fuse words.
- It does not choose a parse: 138 of 139 answers are `1`, so line 2 of this run is the lexicon's ranking.
- It echoes the sentence's spelling, not the listed word, at every junction (8 places), glosses the fusion, and returns the same wrong answer on an identical re-ask.
- It uses a candidate's meaning when that is short and plain, and its own knowledge otherwise; a truncated or special-sense meaning misleads it (`yāvat`, `tryadhva`, `aniruddha`).
- Rule 5 is obeyed for simple words and ignored inside compounds it treats as names (the mantra compounds, the titles).
- Typical gloss failures: hyphen strings in Sanskrit order, the last member of a long list dropped, a preposition or "is" moved between neighbours, articles added freely (harmless).
- Names and honorifics are kept bare as the rules ask, with no parenthetical glosses.
- Without thinking it is fast and well formed but does no grammar; that must come from thinking, the stated-form field, or the order of the candidates.

**STOP?** No. General changes remain for the 14 PARSE errors, most of the 30 GLOSS/CONV errors and the 17 LEXICON words.
