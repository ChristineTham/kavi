[The final message of the Stage 2 iteration 10 review (the same reviewer as iterations 1 to 8, fable, effort default, resumed by message), saved as delivered. It is model output, not the author's word. The full report is `review.md` in this folder.]

Iteration 10 review written to /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-loops/stage2/gemma-26b/i10/review.md (nothing else changed, no model run; iteration 9 was not reviewed and its files were not opened).

`VERDICT:` 140 model words (reference 140); 137 graded, 3 lexicon slot tokens set aside (`tadrūpam`; `cittāvaraṇana` + `astitvāt`). Errors: PARSE 0 (i8: 1, i7: 0, i4: 17), GLOSS 9 (i8: 6, i7: 8, i4: 8), CONV 0 (i8: 0, i7: 1, i4: 0); 9 distinct words (i8: 7, i7: 9, i4: 22). LEXICON 11 = 3 slots + 8 words, as in i8. Reference errors found: 0. Agreement with the reference: symbols 129/137 = 94.2% (i8: 94.2%, i7: 94.8%, i4: 83.2%); meaning 128/137 = 93.4% (i8: 95.6%, i7: 93.3%, i4: 93.9%).

**Word rates**
- PARSE 0/137. Symbols are right for all 129 words whose right reading the lexicon offers.
- GLOSS 9/137 = 6.6%:
  - members in Sanskrit order with nothing relating them (5): `śūnyatālakṣaṇā` ("of emptiness characteristic", new; right in every earlier run I reviewed), `vidyākṣayo`, `avidyākṣayo`, `jarāmaraṇakṣayo`, `sarvaduḥkhapraśamanaḥ`;
  - a wrong sense: `aniruddhā` "unobstructed";
  - a member or prefix lost: `…dharmāḥ` (five of six), `pārasaṃgate` (same gloss as `pāragate`);
  - a calque: `cittāvaraṇaḥ` "mind-obscured".
- CONV 0. The checker has "incantation" for the model's "mantra" five times.
- Mended against i8: `tryadhvavyavasthitāḥ` ("established in the three times", wrong in every earlier run I reviewed) and `…mārgā` (the reference's four things, without commas).
- LEXICON words outside the slots (8), as in i8: `paripūrṇāḥ`, `prāptitvam`, `viparyāsātikrānto`, `niṣṭhanirvāṇaḥ`, `tryadhvavyavasthitāḥ`, `abhisaṃbuddhāḥ`, `amithyatvāt`, `pārasaṃgate`.
- Slot glosses: `tadrūpam` "thus shaped"; `astitvāt` "from the existence", the opposite of the text again.
- Both lines right: 121/137 = 88.3% (i8: 91.2%, i7: 89.6%, i4: 80.2%).
- One call, 244 s, nothing asked again.

**1. Line 2.** PARSE 0.
- Change 19 mended `amithyatvāt`: the neuter is now first.
- The 8 words whose symbols differ are all the lexicon's analysis, not its order. Five wait on the author's ruling: 🔽(ta) on a compound ending in a participle (3 words), `niṣṭhā`, and how -tva is written in a negated abstract.
- The model's number named another candidate for 14 words and was wrong against candidate 1 in all 14:
  - `ārya` (vocative), `pañca` (accusative), `…sūtraṃ` (accusative);
  - `yat`, `sā`, `yā` (the rare homonyms);
  - the six predicates of 6.1 and `paripūrṇāḥ` (feminine; for `amalā` its number is another word, "the umbilical cord");
  - `satyam` (the adverb, glossed "thus"; the record has "truth").
- With the lexicon's order as it now is, the model's number has not once been right against the first candidate.

**2. Glosses.** GLOSS 9, CONV 0 (i4: 8, 0; i7: 8, 1; i8: 6, 0).
- The second example did not hold the compounds. Four are in the Sanskrit order ("knowledge exhaustion", "the all-dissatisfaction pacifier") with "enemy destruction" named in the rule as what not to write, and a fifth joined them. Only `…mārgā` came out well.
- The same four were right in i4, i7 and i8 and wrong in i5, i6 and i10 (and, as you report, i9), across four wordings of the rule. The wording does not decide it.
- Errors that moved in between i8 and i10 (5): the four compounds and `śūnyatālakṣaṇā`. All are one kind; none changes the sense, all are un-English.
- Errors that moved out (2): `tryadhva…` and `…mārgā`. For `tryadhva…`, N29 (a numeral shown as its number) did what eight runs of prompting had not.
- Stable errors (4): `aniruddhā`, `cittāvaraṇaḥ`, `pārasaṃgate` (each in every run), and the sixth member of `…dharmāḥ` (every run without thinking but one).
- The script's 69 differing glosses are wording apart from these 9.

**3. Acceptable to freeze as Stage 3's input? Yes, with your marks and one more.**
- Line 2 will not mislead Stage 3: it is right wherever the lexicon has the reading, and the other 8 words differ in notation, not grammar.
- What can mislead in line 3 is small and known: `aniruddhā`, `tadrūpam`, and the `cittāvaraṇa` chain with `astitvāt`. Mark those as you propose.
- Add `pārasaṃgate` to the marks: its gloss is its neighbour's, so Stage 3 would lose "completely". Note also that 6.3.5 lacks "and phenomena".
- The five compounds in Sanskrit order do not mislead ("knowledge exhaustion" reads one way only). They are poor English in a line the reader sees, so they matter for the delivered interlinear more than for Stage 3.
- If you want the cleanest file rather than the latest: i8's line 3 is better by three words; i10 is better by one word in line 2 (`amithyatvāt`) and one gloss (`tryadhva`).
- The one general change I would make first is in the code: ask again once for the compounds in Sanskrit order (N31). Neither the prompt (four wordings, two examples) nor the lexicon can carry it.

**CHANGES (new only)**
- **N31, code: a second, short call for compound glosses in Sanskrit order (5 GLOSS here).**
  - Select non-list compounds whose gloss has no relating word or has the head's sense last.
  - Ask for those words only: the word, its members with meanings, the first gloss, and rule 2's compound sentence.
  - Take the answer only if it differs and contains a relating word.
  - Why: at temperature 0 the first call turns on a few characters in a 20,000-token prompt. The one focused second call in this loop (i3, the missing words named) was obeyed in every word.
  - Risk: compounds whose natural English is the Sanskrit order ("mind component", "perfect awakening") must not be flagged. Untested until a run shows it.
- **N32: the same second call carries N25 and N26.** It can also ask about a list with fewer items than members (`…dharmāḥ`) and two different words with one gloss (`pārasaṃgate`). All are questions to the model, never corrections.
- **N33: mark unreliable line-3 words in the kept Stage 2 file by rule, not by hand.** Candidates for a mark:
  - a token cut into members with no headword of the whole;
  - a dictionary compound whose first member is a pronoun stem;
  - a gloss equal to a neighbour's;
  - a list short of its members.

  Stage 3's prompt can then be told which glosses not to lean on.

**Earlier changes after this run**
- Change 19 and N29: made; both did exactly what they were for.
- N20 and its second example: shown not to hold. I would stop changing rule 2's compound wording; N31 replaces further prompt work.
- N25 and N26: fold into N32.
- N28 (no `form` and `parse` under the strict policy): its value has risen. The model wrote 14 wrong numbers, a third of the output is those two fields, and a simpler answer may be steadier. It needs its own measuring run.
- Change 6: unchanged (the `nāstitva` chain, `tadrūpam`, `aniruddha`'s meaning, then the symbols). It is the lexicon work of the next text; these words are marked in this one.
- Thinking stays off. I5 had the same four compounds in Sanskrit order with thinking on.
- Order after the freeze: N31 with N32, then N33; N28 with a measuring run; change 6.

**MODEL NOTES**
- JSON valid, one call, `finish: stop`, 8,417 output tokens; every entry echoes its listed word.
- Its number differed from candidate 1 for 14 words and was right for none; the strict policy keeps line 2 right.
- At temperature 0 the reply is a fixed function of the prompt. A change of a few characters far from a word can turn its gloss; compound order is the most sensitive, synonym choice next.
- A plain-English meaning shown at the word decides its gloss (`tri` "three", `eva` "indeed", `yāvat` "up to, as far as"); a rule with examples does not decide a compound's order.
- It writes "mantra" inside compounds and, this run, for the simple word too; the checker mends all five.
- Stable errors: `aniruddhā`, `cittāvaraṇaḥ`, `pārasaṃgate`, the sixth member of 6.3.5.

**STOP?** For this model's Stage 2 output on this text: yes, stop and freeze, with the marks. For the loop as a whole, words remain that a general change could fix, but none that the prompt can.
- By the code, uncertain until run: the five compounds in Sanskrit order, perhaps `…dharmāḥ` and `pārasaṃgate` (N31, N32).
- By the lexicon: `aniruddhā`; the 3 slot tokens; the symbols of `paripūrṇāḥ`, `abhisaṃbuddhāḥ`, `prāptitvam`.
- By no general change:
  - `cittāvaraṇaḥ` (the model's calque in every run);
  - the author's rulings: the strict parse policy, 🔽(ta) on a compound ending in a participle, `niṣṭha`/`niṣṭhā`, -tva in a negated abstract, `ārya` and `avalokiteśvara` as 🚹⨀①;
  - the reference: no error; only the wording "gone one".

The compound order is the model's limit under a single long prompt. I would ask again (N31), not use thinking and not do nothing:
- Not thinking: i5 thought for 721 s and wrote the same four compounds in Sanskrit order.
- Not nothing: compounds are most of the technical vocabulary of every text to come, and line 3 is a line the reader sees.
- Ask again: a short call about a few named words is the one form of instruction this model obeyed every time it was tried, and it costs seconds.
