# Stage 3, design D5 (2026-11-21): surgical edits only, at the author's word

The author, verbatim (2026-11-21): **"Can you confirm the prompt for Stage 3 is not rewriting the translation but surgically editing based on identified faults"** and then
**"Please improve Stage 3 so edits are always surgical - it never rewrites the translation"**.

What was true of D4 (the frozen design, iteration 1): its refine and baseline prompts were surgical, its draft prompt was not. The draft wrote every sentence anew with Stage 1 as "your base", and was allowed to change a
sentence "where its English is not natural". In the delivered run 12 of 18 sentences were Stage 1's own words and six were edited, but nothing enforced it: two runs of nearly the same prompt differed in eleven of 21 lines
(D4 iteration 2's reviewer), and D4 iteration 2 was rejected for a sentence the draft had rewritten wrongly (8.2). A prompt cannot guarantee "never rewrites" (the Stage 1 loop's lesson: a prose rule is read or not by chance),
so D5 guarantees it in the code.

## What D5 is

1. **The text of Stage 3 is Stage 1's own text.** One short call without thinking copies, for each numbered sentence (titles too), the words of the free translation that render it; the code then takes those words from
   Stage 1's text itself, character for character (`own_words`), and refuses a copy that does not stand there. Where one sentence of the translation renders two numbered sentences it is divided between them. A sentence with
   no fault is therefore Stage 1's sentence, unchanged, by construction: there is no draft.
2. **The model finds faults and gives edits; it never writes a sentence that exists.** The edit call is given, for each sentence, the hinted source line, Stage 2's analysis, the Check lines (as in D4), the sentence of the
   translation (`Translation:`) and the problems the code's checks found in it. It answers in JSON with a list of edits, each with four parts: `n` (the sentence), `fault` (the word of the original and what the sentence
   gets wrong), `find` (the words at fault, copied exactly) and `replace`. A fault is a closed list: a wrong subject or object, case relation, agreement, tense or number; a negation lost or added; a word, a particle or an
   item of a list left out, or a word added; a glossary rendering not used or a rule broken; a Check line not met; a problem a check found. "English that could be put better" is not a fault (that clause of D4's draft is gone).
   A sentence with no fault gets no edit.
3. **The code applies the edits and refuses a rewrite** (`apply_edit`, `words_replaced`): `find` must stand in the sentence exactly once; the edit replaces that span and nothing else; and the edits of a sentence may together
   replace at most a third of the words of Stage 1's sentence (`Settings.stage3_max_change`, 0.34; three words for a short sentence), counted by a word-level comparison with Stage 1's own sentence, so that neither one large
   edit nor several passes can rewrite it. An edit that is refused (not found, found twice, a rewrite) is reported and told to the model once in the next pass; it is never applied in another form by the code.
4. **A sentence the free translation left out** (`Translation: (none)`) is the one thing the model writes: there is nothing to rewrite. It is counted and reported (`written`).
5. **The judge and the loop are D4 iteration 1's**, on edited sentences instead of drafts: for every sentence that an edit changed, the judge is asked which is better, A (the sentence before) or B (the sentence with the
   edits, each shown with its fault), with the problems the code found in each; B is kept if the judge says B and it has no more problems, or the judge says SAME and it has fewer; a B with more problems is never kept; a copied
   gloss counts against B (the rule that passed). Then the code's checks run on the accepted text, and only the sentences that still have a problem are given to the edit call again, up to `stage3_passes` more passes; the loop
   stops when no sentence has a problem or no edit was kept.
6. **Everything is kept**: `stage3.baselines.txt` (Stage 1's words for each sentence), `stage3.edits.json` (every edit of every pass: its fault, whether it was applied or why it was refused, what the judge decided),
   `stage3.pass<k>.txt` (the text with pass k's edits) and `stage3.pass<k>b.txt` (after the judge), `stage3.passes.json`.

## What does not change

The hinted source lines, the Check lines and `problems_of` (D3, D4), the titles (a heading and a line that repeats it take the free translation's title and are never edited), the two-question judge, the conventions pass after
Stage 3 (the author's house form: first-use `term` (gloss), bare names, the title as the source writes it), the warnings. Stage 1 and Stage 2 are not touched.

## What it costs, said plainly

- Stage 3 can no longer mend a sentence that is wrong as a whole (the Heart's 8.2): a mend that would replace more than a third of it is refused, and the sentence stays Stage 1's. Such a sentence is Stage 1's to get right
  (its loop), and the report says which sentences had a refused rewrite.
- Unnatural English in Stage 1 is not a fault for Stage 3 to mend.
- The alignment of Stage 1's text to the numbered sentences is the model's copying, checked by the code against Stage 1's own text.

## The rule still applies

D5 is a new design: its first iteration on the frozen Stage 1 and Stage 2 is reviewed under the author's rule (Stage 3 must be objectively better than Stage 1). D4 iteration 1 stays archived as the last design that passed
(`../D4/stage3.py.D4`).
