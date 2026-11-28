[The final message of the Stage 2 iteration 4 review (the same reviewer as iterations 1 to 3, fable, effort default, resumed by message), saved as delivered. It is model output, not the author's word. The full report is `review.md` in this folder.]

Iteration 4 review written to /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-loops/stage2/gemma-26b/i4/review.md (nothing else changed, no model run).

`VERDICT:` 138 model words (reference 140); 131 graded, 7 lexicon slots set aside. Model errors: PARSE 17 (i1: 14, i2: 16, i3: 18), GLOSS 8 (25, 10, 13), CONV 0 (5, 1, 4); 22 distinct words (41, 23, 32). LEXICON 13 = 7 slots + 6 words (before: 10 + 7). Reference errors found: 0. Agreement with the reference: symbols 109/131 = 83.2% (83.7%, 82.2%, 81.4%); meaning 123/131 = 93.9% (76.7%, 91.5%, 86.8%).

**Word rates**
- Slots mended by the lexicon and now graded, both right: `cakṣuḥśrotraghrāṇajihvākāyamanāṃsi` (one word, the reference's token) and `jarāmaraṇakṣayo`.
- Still slots (7 tokens): `tadrūpam`, `ihaṃ`, `cakṣurdhāturyāvanna`, `śca`, `cittāvaraṇana`, `astitvāt`, `satyamamithyatvāt`.
- PARSE 17/131 = 13.0%: `ārya`, `pañca`, the six predicates of 6.1 and `paripūrṇāḥ`, `duḥkhasamudayanirodhamārgā`, `samyaksaṃbodhim` (new, slight), `ukto`, the four words of the mantra, `…sūtraṃ` in 10.1.
  - Right now and wrong in iteration 3: `avalokiteśvara`, `jñānaṃ`.
  - Still right: `śāriputra` three times, `śūnyatāyā`.
- GLOSS 8/131 = 6.1%:
  - `eva` "is" (4.1) and `eva` "are" (5.1), both new;
  - `aniruddhā` "unobstructed";
  - `…dharmāḥ` (last member dropped, four runs running);
  - `…mārgā` (now "the origin, cessation, and path of dissatisfaction": three things for four);
  - `cittāvaraṇaḥ` "mind-covered";
  - `tryadhva…` "three realms";
  - `pārasaṃgate` (same gloss as `pāragate`).
- CONV 0.
- LEXICON words outside the slots (6): `paripūrṇāḥ`, `abhisaṃbuddhāḥ`, `viparyāsātikrānto`, `tryadhvavyavasthitāḥ`, `niṣṭhanirvāṇaḥ`, `prāptitvam` (the stem is now shown as `prāptitva` where the reference has `prāpti`). `manodhātuḥ` is fully right.
- Symbols right where a right candidate existed: 109/125 = 87.2%. Both lines right: 105/131 = 80.2% (64.3%, 78.3%, 71.3%).
- One call, 246 s, no fused entry, nothing asked again, nothing unanswered.

**1. Line 2.** PARSE 17.
- Candidate 1 is wrong in 5: `…mārgā` (singular first) and the four of the mantra (masculine locative first, feminine vocative third). In those four the model also chose another wrong number (neuter locative, neuter dual).
- The model left a right candidate 1 in 12: `ārya` (vocative), `pañca` (accusative), the seven of 6.1 (feminine), `samyaksaṃbodhim` and `ukto` (a twin candidate), `…sūtraṃ` (accusative).
- The lexicon's first candidate taken everywhere would now give 5 PARSE errors, against 13 on iteration 3's lists and 14 on iteration 1's. That is 120 of 131 symbols right (91.6%); the run has 109. Every word the eight lexicon changes aimed at is right as candidate 1.
- The model now chooses, and wrongly. Its number is not 1 for 18 words (4 in iteration 3): two are harmless and none of the other 16 is right. In 5 of the 18 the number is not even the form it wrote (`gate` "neuter, nominative, dual" #2 is a locative).
- Over the four runs it left candidate 1 about 35 times and was right twice.
- Left in the lexicon's order:
  - (a) i1 change 3(c), not made: a masculine nominative singular is not a regular reading of an a-stem form in -ā, so the plural goes first (`…mārgā`).
  - (b) New: in a unit with no finite verb, beside a word that can only be a vocative (`bodhi`), the vocative readings of the words in series with it go first (the mantra's four).
  - (c) N9, not made: one candidate for one form of one word (`ukto`, `samyaksaṃbodhim`, `abhisaṃbuddhāḥ`, `atrasto`).
  - With these three, candidate 1 would be wrong for no graded word of this text.

**2. Glosses.** GLOSS 25 → 10 → 13 → 8; CONV 5 → 1 → 4 → 0. This is the best of the four runs, without thinking.
- The heading as the listed words stopped the joined echoes entirely: all 138 entries echo their listed word. The model fused nowhere.
- The checker's replacement works: the model wrote "mantra" in all four compounds again, and the record has "incantation" in all four.
- Also gone since iteration 3: three hyphen strings, `yāvat` "as long as" (now "until", marginal), `yā` "the". `manodhātuḥ` is "mind component".
- The cost of the split heading is two new errors: `eva` is glossed "is" and "are" (and the slot `tadrūpam` "is thus formed"). Seeing the words apart, the model reads the line as English and gives the particle the copula. The meaning shown for `eva` is Edgerton's special sense and no help to it.
- The model's own gloss for `abhisaṃbuddhāḥ` was "deeply versed" (the meaning shown); the code restored "fully awakened". I did not trace which rule did it.

**3. The words asked again.** None: one call, no entry refused, no word unanswered. The new joined-echo recognition met no real case in this run, so only its unit tests cover it.

**CHANGES (new only)**
- **N11: without thinking, the model's number is not evidence (12 PARSE).** In my order:
  - (a) run this same code once with thinking on before deciding. This has been the missing measurement since iteration 2; S3 now maps a thinking model's form among the forms of the word its number names.
  - (b) for an unthinking model, read the number only where the candidates differ in the word (lemma or cut), and keep candidate 1 where they differ only in gender, case or number.
  - (c) at the least, refuse a number whose candidate does not have the form the model itself wrote (5 of 18).
  - Option (b) changes what Stage 2 asks of an unthinking model, so it is the author's decision; I state it and do not assume it.
- **N12, lexicon order: a series beside a word that can only be a vocative (4 PARSE).** In a unit with no finite verb, the vocative readings of words in series with it come first. Other texts: lines of address in a stotra or dhāraṇī. Risk: a locative absolute beside an address; scan the hymn and the Diamond before and after.
- **N13, meaning shown for a particle, now urgent (2 GLOSS, 1 slot).** Show the language's own short sense (`PARTICLES`) before any dictionary entry. Add to rule 2, after the "no "is"" sentence: "an indeclinable is glossed by its own meaning, never by a verb".
- **N14, token rule: an uncut chain is not a name (1 slot gloss).** `cakṣurdhāturyāvanna` gets "Cakṣurdhāturyāvannā" from the code, over the model's attempt. Keep the model's gloss and flag the word.

**Earlier changes after this run**
- 3(a), 3(b), N8 and lexicon changes 2 to 8: made; all eleven target words are right as candidate 1, three slot tokens are mended, no regression in this text.
- 3(c): not made; one word here.
- N9: not made; its value has risen (four words offered a twin, two symbols lost).
- N5: made; no real case met it, because N6 removed the cause.
- N6: made; the largest single gain of the run. N13 is its side effect.
- N7: made; `jñānaṃ` is right again. The model's own numbers have taken the mapping's place as the source of error.
- N10: made; 4 CONV gone.
- i1 change 6: partly made. Left:
  - the chains (`cakṣurdhātur yāvan na`, `satyam amithyatvāt`, `cittāvaraṇa`+`nāstitva`);
  - `tadrūpam` both ways, `tryadhva` expanded, the editor's `(śca ?)`;
  - 🔽(ta) on participles of prefixed roots and off compounds; `prāptitva` shown as `prāpti`;
  - the meanings shown.
- Thinking: the case for it has changed. It bought the glosses in iteration 2; this run has better glosses without it. What it might still buy is line 2, never measured with the form field.
- Order I would take: N11(a) first, since it decides N11(b); N13; N9 with 3(c) and N12; the rest of change 6; N14 with the chains.

**MODEL NOTES**
- JSON valid, one call, `finish: stop`, 8,335 output tokens; every entry echoes its listed word and has `form` before `parse`.
- With the words listed apart it fuses nothing, but it reads the line as English and gives a particle the copula.
- It gives a number other than 1 for 18 words; none of those choices is right where it matters, and in 5 the number is not the form it wrote.
- Its forms are guesses from the ending (-ā feminine, -aṃ accusative, -e neuter dual) and change from run to run (`gate` locative three times, dual now).
- Every compound but one is rendered in full and in English order; glossary words are used for simple words, not inside compounds ("mantra", mended by the checker).
- It copies the meaning shown when that is all it has ("unobstructed", "deeply versed", "realms").
- Of two candidates with the same form it takes the second when the first's meaning is a root entry (`ukto`, `atrasto`, `samyaksaṃbodhim`).
- Names and honorifics are bare; no parenthetical glosses.

**STOP?** No. Twelve PARSE errors are the model's departures from a right first candidate and wait on N11 and the one run with thinking on. Five wait on the lexicon's order (3(c), N12), and two of the twelve on N9. Four of the eight GLOSS errors wait on N13 and the other meanings shown. Seven slot tokens and six words are still the lexicon's. What no general change seems to reach after four runs is small: the dropped member of 6.3.5, `cittāvaraṇaḥ`, `pārasaṃgate`.
