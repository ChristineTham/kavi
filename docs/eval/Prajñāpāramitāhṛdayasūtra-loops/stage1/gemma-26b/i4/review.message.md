[The final message of the Stage 1 iteration 4 review (the same reviewer as iterations 1 to 3, fable, effort default, resumed by message), saved as delivered. It is model output, not the author's word; it arrived as a hand-back of the subagent. The full report is `review.md` in this folder.]

Report written to /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-loops/stage1/gemma-26b/i4/review.md (nothing else changed, no model run).

VERDICT: 11 passages: OK 3 / SENSE 7 / READ 1 / CONV 0 (the one broken rule of form, the formula as plain English, is inside SENSE passage 10). Not complete: the title is missing altogether (passages 1 and 2); in passage 8 "no ageing and death" is swallowed by the list formula (only "no end of ageing and death" is written); in 9 "unafraid" is again an invented "having seen" and `(śca ?)` is dropped. Both list formulas, six senses, six objects, four members and the colophon are there. Against iteration 3: THE SAME overall, the faults moved: the three things aimed at are right (both formulas, the six objects, no square brackets) and things right in iteration 3 are wrong (title gone, formula plain English, the first compound of 10 an equation again, the colophon a noun stack). Against iteration 1: slightly better in accuracy, worse in completeness. Per passage (vs i3 / vs i1): 1 worse/worse; 2 same/same; 3 same/same; 4 slightly better/better; 5 same/better; 6 better/better; 7 better/better; 8 better/better; 9 same/same; 10 worse/same; 11 worse/worse.

OK=[3, 5, 6]  SENSE=[1, 2, 4, 7, 8, 9, 10]  READ=[11]  CONV=[]

Your observations, confirmed or corrected:
- Formulas, six objects, four truths, passage 5: confirmed. One correction: the second formula lost an item: "and so forth up to no end of ageing and death" has no "no ageing and death" (the model glossed the two negated items after the brace as one).
- The missing title: sampling, allowed by the layout. The thinking opens "Text: *Prajñāpāramitāhṛdayasūtram* [saṃkṣiptamātṛkā] (The Heart of the Perfection of Wisdom Sutra [Shortened Version])." and starts glossing at the homage: it took the heading and title lines, which stand directly under the prompt's label "Sanskrit text:", as the label of the text. Near the end: "Wait, I'll use 'The perfection of wisdom heart sutra' as the title", but its "Final paragraph structure" lists "1. Homage … 2. The ārya …" and the title is never written. Nothing in P3 changed there; iterations 1 to 3 made the title their paragraph 1. Yes, it is a completeness fault the code should catch: `complete: true` by length is wrong when two blocks of eleven have no English.
- Formula as plain English: the prompt's wording, the sampling deciding. The thinking quotes the invocation sentence in full together with the sentence after it ("… its closing exclamation is translated. Where it addresses no one it is plain English …") and concludes "the mantra is not addressing a person, it is the mantra itself. So it should be plain English." The escape clause stands directly after the invocation sentence and reads as its qualification; iteration 3 read the same two sentences and decided the other way.
- Passage 9: "the mind which has a covering/obstruction" is the nearest any iteration came to the possessive compound, but hung on the bodhisattva with the genitive as subject. The unsplit chain gave an invented "adrasta/adrasto" (32 occurrences); the second sentence's singulars are attached to the plural Buddhas, a clash the model notices and leaves. "three spheres".
- Passage 10: "the perfection of wisdom is the great incantation" and passage 11's noun stack: the `·` sentence was not consulted this run ("last member": 0 occurrences; iteration 3 quoted it twice). New and right: "because it is not false". New and wrong: "released through" for "spoken in" (the fused `prajñāpāramitāyāmukto` is still whole).
- Passage 7 in two paragraphs: the model's own layout; slight, not counted.

Each change of P3:
1. `yāvat{and so forth up to}`: HELPED, the prompt's effect (right from the first gloss; "so forth" 17 times in the thinking).
2. Lists joined by `+` with the new wording: HELPED, the prompt's effect (six senses, six objects with the sixth an item, four members, the collections of 6; the thinking copies the `+`). No harm. The `·` half of the paragraph was not consulted this run: sampling, not this change.
3. Brackets taken off after the reply: HELPED (the raw reply has "[being]" and "[it]"; both clean in the text).
4. Spelling pass: worked ("practicing" raw, "practising" in the text).

CONTEXT CHANGES: none proposed; the loop ends.

MODEL NOTES:
- Four runs, four different sets of rules consulted. Hints in place are obeyed nearly every time; a sentence in the rules is applied in one run and passed over or overruled in the next (the `·` sentence: applied in 3, not in 2 or 4; the invocation sentence: unread in 2, obeyed in 3, overruled by its neighbour in 4).
- 48,000 characters of thinking, about 15,000 on passage 9, ending where they began.
- A word it cannot segment it re-invents each run (`atrasto`: "fearless", "having seen", dropped, "having seen"); a meaning it does not know it never doubts ("unobstructed", "not impure", "three realms/spheres", "incomparable").
- It treats the title as the name of its task and may or may not write it; its final check never counts paragraphs against the text.
- It brackets supplied words in every run; the code now cleans them. Notes in italics again, no stray backticks.
- Random slips of omission each run (an item of a pair here, "unsurpassed" in 3, the gerundive in 2).

STOP? Yes: this is the end of the Stage 1 loop on this model. My condition's first half is met, by hints in place that will hold; the second half is not, but nothing newly wrong is caused by a change of P3: each was right in an earlier iteration under the same wording and is wrong now because a rule at a distance was not consulted or was overruled in this sample. The four iterations have 6, 6, 6 and 7 SENSE passages; the in-place changes fix what they aim at for good, the rest moves by the run, and the remaining errors of sense are the model's limits (the nominative phrase of 4, the possessive compound and genitive of 9, the word meanings in 7, 9, 10), which Stage 3 has Stage 2's analysis to correct.

FREEZE iteration 3's text (`i3/run/stage1.txt`) as Stage 3's input: the best by the grading (i3 OK 4 / SENSE 6 / READ 1 / CONV 0; i1 3/6/1/1; i2 1/6/4/0; i4 3/7/1/0), the only one with the title, bare names, the formula in the ruled form, the first compound of 10 right and no noun stacks. Its known faults are the ones Stage 2's analysis shows most plainly: the two list formulas, the sixth sense object, "pure, not impure", "three realms", the dropped "unafraid" and "unsurpassed", one "[there is]" (which the cleaning added since would remove). Iteration 4 is the second choice (better on 6, 7, 8; no title, formula plain). Keep P3 as the prompt: it holds the in-place gains of all four iterations; in production kavi gets one sample of this spread.

What a general change could still fix, none needing another iteration to judge:
- The completeness check: when the reply has fewer paragraphs than the text has blocks, test the first and last blocks for an anchor (a ruled rendering or kept name of that block); a block found missing is asked for alone in a tail pass and put in its place. It would have raised nothing false in iterations 1 to 3.
- The repeated title: where a block repeats the words of the block before it, the code writes the paragraph twice (my iteration 3 change 4 (b)).
- The formula's form: move the invocation sentence to the end of the address paragraph, after the escape clause, with "this holds even where no one is named"; whether it is read stays a matter of sampling, and Stage 3 writes the formula from Stage 2's glosses anyway.
- Three junctions still shown whole and misread in every iteration (`cittāvaraṇanāstitvādatrasto`, `prajñāpāramitāyāmukto`, the pair in the avagraha group that gives "incomparable"): lexicon items for the Stage 2 list.
- The fused adverb pair shown whole with one brace (passage 6: a fragment in iterations 2 and 3, fine in 4 by chance).
- The word meanings and the derived rendering of the glossary's participle: the author's rulings and Stage 3's work, as already decided.
