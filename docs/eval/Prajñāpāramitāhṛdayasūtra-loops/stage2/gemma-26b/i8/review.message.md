[The final message of the Stage 2 iteration 8 review (the same reviewer as iterations 1 to 7, fable, effort default, resumed by message), saved as delivered. It is model output, not the author's word. The full report is `review.md` in this folder.]

Iteration 8 review written to /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-loops/stage2/gemma-26b/i8/review.md (nothing else changed, no model run).

`VERDICT:` 140 model words (reference 140); 137 graded, 3 lexicon slot tokens set aside. Errors: PARSE 1, the lexicon's order (i7: 0, i6: 3, i4: 17); GLOSS 6 (i7: 8, i6: 12, i4: 8); CONV 0 (i7: 1, i6: 0, i4: 0); 7 distinct words (i7: 9, i6: 15, i4: 22). LEXICON 11 = 3 slots + 8 words (i7: 4 + 7). Reference errors found: 0. Agreement with the reference: symbols 129/137 = 94.2% (i7: 94.8%, i6: 92.6%, i4: 83.2%); meaning 131/137 = 95.6% (i7: 93.3%, i6: 91.1%, i4: 93.9%).

**Word rates**
- PARSE 1/137: `amithyatvāt`, a new word, offered masculine first where the neuter is candidate 2.
- GLOSS 6/137 = 4.4%:
  - `aniruddhā` "unobstructed";
  - `…dharmāḥ` (five of six members);
  - `…mārgā` ("the origin, the cessation, and the path of dissatisfaction": three things for four);
  - `cittāvaraṇaḥ` "mind-obscured";
  - `tryadhva…` "the three spheres";
  - `pārasaṃgate` (same gloss as `pāragate`).
- CONV 0. The checker again has "incantation" for the model's "mantra" in four compounds.
- Mended against i7: `eva` twice ("indeed") and the misspelling.
- Newly graded and right in both lines: `satyam` ("truth").
- Newly graded, gloss right: `amithyatvāt` ("from the absence of falsehood").
- LEXICON words outside the slots (8): the 7 of i7 plus `amithyatvāt` (-tva written inside the member, not as the affix). `tryadhvavyavasthitāḥ` now has the reference's members; only 🔽(ta) on a compound is left there.
- Still slots (3 tokens): `tadrūpam`; `cittāvaraṇana` + `astitvāt`.
- Both lines right: 125/137 = 91.2% (i7: 89.6%, i6: 85.2%, i4: 80.2%).
- One call, 228 s, nothing asked again.

**1. Line 2.** PARSE 1.
- The error is `amithyatvāt`, and it is the lexicon's. Change 19 (a negated abstract in -tva or -tā takes the abstract's gender) is the right general rule and is needed; with it PARSE is 0 on this text.
- The other new word, `satyam`, is right.
- The model's number named another candidate for 6 words and was right against candidate 1 for none:
  - `ārya` (vocative) and `pañca` (accusative), for the fifth run running;
  - `yat`, `sā`, `yā`, sent to the same rare homonyms as in i6;
  - `satyam` as the adverb "truly" with the gloss "thus". The reading is defensible but is not the author's token. The record has "truth", so the gloss written for another word was not kept.
- Over eight runs the model bettered the lexicon's first candidate twice in about seventy departures.

**2. Glosses.** GLOSS 6, CONV 0 (i4: 8, 0; i6: 12, 0; i7: 8, 1).
- `eva`: "indeed" in both places, written by the model itself. So this shows N24 (the sense alone in the list) or chance; N23 met no real case.
- `yāvat`: "as far as" twice; N21 and N24 hold.
- The misspelling: the model wrote "apperceptions" correctly, so N27 also met no real case.
- Change 18 (`tryadhva`): line 2 is better, line 3 still wrong. The meaning of `adhvan` now contains "time" and the model does not take it. The meaning shown for `tri` is the dictionary's paradigm, not "three".
- Change 17: both new glosses are right; unit 9.1 now says what the text says.
- Glosses that moved between i7 and i8 on the same prompt for the word (unstable):
  - `caryāṃ`, `vyavalokayati`, `pṛthak`/`pṛthag`, `paripūrṇāḥ`, `viparyāsātikrānto`, `anuttarāṃ`, the wording of `…mārgā`, and the spelling of "apperception";
  - the slot `astitvāt` ("from the reality of" against "from the non-existence").
- All but `astitvāt` move between acceptable wordings. `astitvāt` moves between right and wrong because the cut is wrong.
- Errors that have not moved in eight runs (stable): `aniruddhā`, `cittāvaraṇaḥ`, `pārasaṃgate`, `tryadhva…`. In seven of eight: the sixth member of `…dharmāḥ` and the list of `…mārgā`; both were right once, with thinking.

**3. Slots, and what is left of change 6.** Still slots: `tadrūpam`; `cittāvaraṇana` + `astitvāt`. Left, most valuable first:
1. `cittāvaraṇa` + `nāstitva`. A cut that keeps the written word one compound of headwords joined by a regular vowel junction should outrank one that ends a word inside it and leaves rare lexicographers' words. A word ending in -tvāt or -tayā is first tried as one abstract of the whole compound.
2. `tadrūpam`. Offer pronoun + word beside a dictionary compound whose first member is a pronoun stem. Put it first when a relative pronoun precedes in the unit or the second part also stands free there.
3. `aniruddha`'s meaning. For na + participle, show "not" + the participle's own first sense.
4. A numeral member shows its number (`tri` "three"), with `adhvan`'s short sense first.
5. -tva written once: 🔽(tva) plus the base as stem or member (`prāptitvam`, `amithyatvāt`). Symbols only.
6. 🔽(ta) on a participle of a prefixed root entered as an adjective (`paripūrṇa`, `abhisaṃbuddha`), and the stem in the text's nasal spelling. Symbols only.
7. For the author's ruling: 🔽(ta) on a compound ending in a participle; `niṣṭha` or `niṣṭhā`; how -tva is written for a negated abstract (the author's own token has `na+mithyātva`, the reference `na+mithyā`).

**CHANGES (new only)**
- **N29: a numeral member shows its number.** `tri` is shown as "tri trayas nom. acc. tisras trīṇi…"; numeral stems should show the English numeral. Other texts: `caturāryasatya`, `pañcaskandha`. No risk.
- **N30: under the strict policy, count and test the words where the model's number named another word and its gloss was replaced.** `satyam` "thus" became "truth" (right); the pronouns' glosses fitted candidate 1 and were kept (right). I could not see from the files which rule decided; it is worth a test and a line in the report.
- **Change 19 (already made): needed.**

**Earlier changes after this run**
- N23 and N27: made, but neither met a real case here.
- N24: made and working; the prompt is about 850 tokens shorter.
- Changes 17 and 18: made; one slot mended, one word's members right.
- N25 and N26: not made. They are now the only general changes aimed at two stable errors (`…dharmāḥ`, `pārasaṃgate`), and their gain is uncertain.
- N28 (drop `form` and `parse` under the strict policy): not made. The homonym mistake on the three pronouns recurring is one more argument for it.
- Thinking stays off.
- Order I would take: change 6 items 1 to 3 and N29; then the two runs with other seeds; N25 and N26 only if those runs confirm the two errors are stable; items 5 and 6 and N28 at leisure.

**MODEL NOTES**
- JSON valid, one call, `finish: stop`, 8,444 output tokens; every entry echoes its listed word.
- Its number differed from candidate 1 for 6 words and was right for none.
- With the particle's sense alone in the list it wrote "indeed" for `eva` both times.
- Wording drifts between runs for about ten words, nearly always between acceptable glosses. The one drift between right and wrong is on a word the lexicon cut wrongly.
- It writes "mantra" inside compounds in every run; the checker mends it.
- Where the cut is right, its glosses for newly cut words have been right at the first asking.

**STOP?** No by your rule, but only the lexicon is left.
- Within reach of a general change:
  - the PARSE error (change 19, made);
  - `aniruddhā` (meaning shown) and perhaps `tryadhva…` (N29);
  - the 3 slot tokens;
  - the symbols of 6 words;
  - uncertainly, in code: `…dharmāḥ` (N25) and `pārasaṃgate` (N26).
  - In the prompt: nothing.
- Beyond a general change:
  - the model's limit: `cittāvaraṇaḥ`, the list of `…mārgā`, probably `pārasaṃgate` and the sixth member of 6.3.5, and wording drift;
  - the author's rulings: the strict policy, 🔽(ta) on compounds ending in a participle, `niṣṭha`/`niṣṭhā`, -tva for a negated abstract, `ārya` and `avalokiteśvara` as 🚹⨀①;
  - the reference: no error found; only "gone one" against "gone".

**Ready to freeze as Stage 3's input?** Not this run, but the next could be. I would freeze after:
1. Change 19, plus the changes that alter what Stage 3 reads in 4.3, 8.2 and 6.1 (`tadrūpam`, the `nāstitva` chain, `aniruddha`'s meaning). If they are not made first, mark those three words as unreliable in the frozen file.
2. Your two runs with other seeds. Freeze the run whose only errors are the stable ones, and keep the list of words whose gloss moved so Stage 3's loop does not chase them.

Nothing else needs measuring for this model. For the final run's model (plan J1), one Stage 2 run with its numbers recorded will show whether the strict policy should stand for it too.
