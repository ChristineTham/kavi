# D6 iteration 2: the reviewer's four changes (2026-11-22), all general, cumulative on iteration 1

From `../i1/review.md`, section 4b, in the reviewer's order. Code: `../stage3.py.D6.i2` (iteration 1's is `../stage3.py.D6`); tests `../test_stages.py.at-D6.i2`; 226 pass (`tests/suite.txt`).

1. **A `Problem:` line for the nominative and the genitive Check lines** (`problems_of`, `genitive_as_subject`, `THERE_RE`; the `Check` record now carries the related word and the verb's English).
   - Nominative Check, where the sentence has none of "there is / are / was / were": "`<noun>` is nominative with no verb of its own, and the sentence does not write it as a sentence by itself: write 'there are …' for it, and keep `<pronoun>` as the
     object of the verb."
   - Genitive Check, where the English of the genitive word stands in the sentence with no preposition within the three words before it and no possessive ending: "`<word>` is genitive and the sentence writes it as the subject: write it as 'of …' or
     '…'s' with the noun it belongs to; the one who `<the verb's English>` is the nominative `<word>`."
   - Targets: 3.2 and 8.1. On the frozen inputs both problems stand at the start (5 problems against iteration 1's 3: `prompt-offline.txt`).
   - My one departure from the reviewer's wording: any preposition before the word (not only "of") counts as "not the subject", so that a genitive rightly written "to the king", "for the king" is no false problem.
2. **The judge gives two answers and the code applies the rule** (`JUDGE`, `parse_judgements`, the decision in `run`). The reply line is "`number: read=A, faithful=B`" (which version a reader understands at once, as natural English; which is the more
   faithful to the original). The edited sentence is kept only when neither answer is A and one is B (or both are SAME and it has fewer problems). Where `faithful` is B and `read` is A the sentence is asked once more: "an edit of yours gave '…' and was put
   back (it mends the fault but reads less naturally than the sentence before). Give the mend again so that the sentence reads as natural English". In the edit prompt, after "so that the whole still reads as natural English": "(where the mend changes
   what a verb or 'there is / there are' agrees with, change that word too, and keep the pattern of the list the sentence already has)". Target: 6.3's clause.
3. **Every word of the analysis is accounted for** (`EDIT`, `EDIT_SCHEMA`, `parse_left_out`, the loop). In place of "A sentence that agrees with its analysis gets no edit, and most sentences get none.": "Go through each sentence word by word: for every
   word of its analysis, find the words of the sentence that render it. List under `left_out` (with `n` and `word`) every word for which the sentence has no words, other than a particle that the sentence renders by its tense or its order, and give an edit
   for each. Where the sentence has words for a word but they say another thing than the analysis's meaning (another sense, the opposite, a negation in another place), give an edit with `issue` `meaning`. A sentence gets no edit only when every word is
   accounted for." The answer's JSON has `left_out` beside `edits`. A listed word with no kept edit is shown as a problem in the next pass, once ("you listed `<word>` as left out of this sentence and no mend of it was kept: …"). Targets: 8.3, 8.2, 6.1, 9.1.
   - Considered and NOT added: a code-made line pointing at each word of the analysis for which the sentence has none of the analysis's English. Tried offline on the frozen inputs: it names four words rightly (`caryāṃ`, `cittāvaraṇaḥ`, `atrasto`,
     `anuttarāṃ`), about ten wrongly (a synonym or another form of the same word: "homage" for "salutation", "saw" for "sees") and two of Stage 2's flagged wrong meanings (`astitvāt` "from the reality of", `aniruddhā` "unobstructed"), which it would
     invite the model to write in. The model's own list is left to do it.
4. **A sentence whose edit was put back for a pasted meaning is asked once more** (the loop; design point 7's exception is removed): "an edit of yours gave '…' and was put back (for `<word>` it writes the analysis's wording '<the pasted words>' where the
   sentence has words of its own). If the fault you named is real, give the mend again and keep the sentence's own words for that word". Target: 8.2.

Also (record only): each pass in `stage3.passes.json` keeps the problems the checks found in each edited sentence (`edited_problems`), the words listed as left out (`left_out`) and the judge's two answers (`verdicts`).

Tried with no model: `replay-of-i1/` (iteration 1's replies through this code, the judge preferring every edited sentence): the same four edits kept; a second pass asks 3.2 and 8.1 (the new problems) and 8.2 and 9.2 (put back, told once).
