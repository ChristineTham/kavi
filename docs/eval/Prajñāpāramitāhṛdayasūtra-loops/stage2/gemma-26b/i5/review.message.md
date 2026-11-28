[The final message of the Stage 2 iteration 5 review (the same reviewer as iterations 1 to 4, fable, effort default, resumed by message), saved as delivered. It is model output, not the author's word. The full report is `review.md` in this folder.]

Iteration 5 review written to /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-loops/stage2/gemma-26b/i5/review.md (nothing else changed, no model run).

`VERDICT:` 138 model words (reference 140); 131 graded, the same 7 lexicon slots set aside. Model errors: PARSE 17 (i4: 17; i1 to i3: 14, 16, 18), GLOSS 8 (i4: 8; 25, 10, 13), CONV 0 (i4: 0; 5, 1, 4); 23 distinct words (i4: 22). LEXICON 13 (7 slots + 6 words, as in i4). Reference errors found: 0. Agreement with the reference: symbols 109/131 = 83.2% (i4: 83.2%); meaning 123/131 = 93.9% (i4: 93.9%).

**Word rates**
- PARSE 17/131 = 13.0%: `ārya`, `pañca`, the six predicates of 6.1, `paripūrṇāḥ`, `duḥkhasamudayanirodhamārgā`, `ukto`, the four words of the mantra, `…sūtraṃ` in 10.1, `samāptam`.
  - Against i4: `samyaksaṃbodhim` is mended; `samāptam` is new (right in all four earlier runs).
  - The six predicates are feminine singular again (as in i1 and i2) where i4 had feminine plural.
- GLOSS 8/131 = 6.1%: `aniruddhā`, `vidyākṣayo`, `avidyākṣayo`, `jarāmaraṇakṣayo`, `cittāvaraṇaḥ`, `tryadhva…`, `sarvaduḥkhapraśamanaḥ`, `pārasaṃgate`.
  - Mended against i4 (4): `eva` twice ("only"), the last member of 6.3.5 (first time in five runs), the four-member list of 7.1.15 (now the reference's gloss).
  - New against i4 (4): the three -kṣaya compounds and `sarvaduḥkhapraśamanaḥ`, back in Sanskrit order with nothing relating the members ("knowledge exhaustion", "all dissatisfaction pacifying").
- CONV 0. The model wrote "mantra" in all four compounds again; the checker mended them.
- Both lines right: 104/131 = 79.4% (i4: 80.2%).
- One call, 721 s (i4: 246 s), nothing asked again, nothing unanswered.

**1. Line 2.** PARSE 17, as in i4.
- Of the 14 recorded parses that are not 1, one is right in effect (`atrasto`, same symbols) and 13 are wrong: `ārya`, `pañca`, the six of 6.1, `paripūrṇāḥ`, `ukto`, the second `gate`, `…sūtraṃ`, `samāptam`. All but `gate` left a right first candidate.
- The mapping changed one word, `ārya` (its number 1, its form "vocative", so candidate 2), and for the worse. The other 13 are the model's own numbers, which this time agree with the forms it wrote.
- The thinking works with forms but not with the candidates. It goes through all 138 words once, in order, writing a form for each. No candidate number appears in 25,414 characters, and the lists are consulted for meanings and members, not for which forms are possible.
- The forms are still guesses from the ending or from an English reading:
  - `sarvadharmāḥ` "masculine, nominative, plural", then six predicates "feminine, nominative, singular", then `paripūrṇāḥ` "feminine, nominative, plural";
  - `pañca` and `skandhāḥ` "accusative" as the object of `paśyati`;
  - `…sūtraṃ` accusative, and `samāptam` then made accusative to agree with it;
  - `ārya` "vocative (addressing Avalokiteśvara)";
  - `gate` masculine in one entry and neuter in the next.
- Against the lexicon's first candidate everywhere (5 errors) it is worse by 12. It mended none of the 5 and left a right candidate in 12, exactly as the unthinking run did.

**2. Glosses.** GLOSS 8, CONV 0: the counts of i4, and better than i2 (10 and 1, thinking on the old code).
- Thinking buys 4 words (the mended ones above). Two more glosses reach the reference's own wording (`svabhāvaśūnyān`, `caryāṃ`).
- It costs 4 words (the new ones above). The thinking shows one cause: it read rule 2's "no "is", no "and"" as a ban on "and" in a gloss, found the later sentence that allows it, and spent its care on the lists.
- The script's higher count (64 against 48) is wording, not error: "not" for "no" in seventeen places, and the articles dropped.
- Wrong in every run and untouched by thinking: `aniruddhā`, `tryadhva…`, `cittāvaraṇaḥ`, `pārasaṃgate`.

**3. Is thinking worth three times the time? No.**
- It buys nothing on either count (PARSE 17 and 17, GLOSS 8 and 8, CONV 0 and 0) for 721 s against 246 s. What it did in i2 (no fusion, titles, glossary words) is now done by the heading, the rules and the checker.
- Recommended setting for Stage 2 on this model: thinking off.
- Recommended policy for the number: keep the lexicon's first candidate wherever a word's candidates differ only in gender, case or number, for a thinking model as much as an unthinking one. Read the model's number only where the candidates differ in the word itself (another stem or cut), and only after twins are merged (N9). Keep writing form and number to `calls.jsonl`.
- Evidence: over five runs the model or its form left the first candidate about 50 times and was right twice. "The form for a thinking model only" is what this run tested: one change, wrong.
- On this text the policy gives 5 PARSE errors instead of 17 at once, and none of the graded words once the lexicon's order has 3(c), N12 and N9.
- It should be a setting. The final run's model (plan J1) deserves one run with its own numbers counted against candidate 1 before the setting is fixed for it.
- It changes what Stage 2 asks of the model, which touches the author's sentence that Stage 2's model chooses the parse. That is theirs to rule on.

**CHANGES (new only)**
- **N15, rule 2: the "no "and"" clause contradicts the compound sentence.** Proposed wording: "Add nothing from outside the word: no "is" or "are", no joining word that belongs to the sentence, nothing of a neighbouring word. Inside a compound, the words that relate its members (of, by, in, and) are part of its gloss." No risk.
- **N16, the policy of answer 3 as a setting** (12 of the 17 PARSE errors in each of the last two runs). It takes `lexicon` (as recommended) or `model` (as now), keeps form and number in `calls.jsonl`, and adds a line in `report.md` counting how often the model's number differed from the one used. It replaces N11(b) and (c). The author's decision.
- **N17, an agreement check for when the model's number is used.** Where its choice makes a participle or adjective disagree with the only noun it can belong to, or makes the only nominal of a verbless unit an accusative, keep candidate 1 and note it. It should demote, not forbid, and be scanned. It matters only if the `model` setting stays in use for some model.

**Earlier changes after this run**
- N11(a) is done and its answer is no.
- 3(c), N12 and N9 are, with N16, the whole of line 2 for this text (`…mārgā`, the four of the mantra, `ukto`).
- N13 (a particle's own sense shown) is still wanted: thinking off is the recommended setting, and that is where `eva` became "is" and "are".
- Change 6 (the 7 slots, the 6 LEXICON words, the meanings shown) is unchanged and, after N16, the largest block left.
- N14 is unchanged.
- The changes already made (heading, checker replacement, form not mapped without thinking) all hold with thinking on.
- Order I would take: N16 (once ruled on) with 3(c), N12 and N9; N13 and N15; change 6 with N14; then one run with thinking off.

**MODEL NOTES**
- JSON valid, one call, `finish: stop`, 16,967 output tokens; every entry echoes its listed word.
- The thinking writes a form for every word once, in order, as rule 1 asks. It writes no candidate number and does not check its form against the list.
- Forms are read off the ending or an English reading. Agreement is applied only where it suits a guess already made (`samāptam` after `…sūtraṃ`), not where the sentence shows it (`sarvadharmāḥ` and its predicates).
- The same word gets two forms in adjacent entries (`gate`).
- With thinking it reads the meaning shown critically (`eva`), counts out the members of long compounds and reaches the reference's wording more often. It also misreads a rule and reasons from the misreading.
- It still writes "mantra" inside compounds and "incantation" for the simple word.
- Wrong in all five runs whatever the setting: `aniruddhā`, `cittāvaraṇaḥ`, `tryadhva…`, `pārasaṃgate` in line 3; `…mārgā` and the four of the mantra in line 2.

**STOP?** No. Twelve PARSE errors wait on the policy for the model's number (N16) and five on the lexicon's order (3(c), N12, N9). Of the eight GLOSS errors, two wait on the meanings shown and four are the compound order i4 already had right without thinking. The 7 slots and 6 words are the lexicon's. What has resisted every general change in five runs is two glosses: `cittāvaraṇaḥ` and `pārasaṃgate`.
