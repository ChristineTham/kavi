# D4, iteration 2: the changes made after iteration 1's review (PASS), cumulative

The reviewer of iteration 1 (`../i1/review.md`, `review.message.md`) passed D4 (16 passing units against Stage 1's 10; accuracy 8 / 13 / 0; comprehensibility 0 / 21 / 0) and proposed four general changes, because faults a general change could fix remained
(8.3, the 8.1/8.2 seam with 8.1's semicolon, 8.1's genitive, and the draft's 9.2, saved only by the baseline step). The loop skill says a passing design goes on with its changes, cumulative and uncapped, until the reviewer finds no such fault. All four are made; one is done differently, and the reason is given.

1. **A copied gloss is shown to the judge and not counted against the draft** (target 8.3: the judge chose the draft, and the code kept Stage 1's wrong "three realms" because the copied gloss counted as one problem against none). In the baseline step the A/B decision counts the problems
   without the copied glosses (`without_copied`); the judge is shown them as a note, reworded: "B writes the analysis's meaning '…' for `…` where A has other words. If A's words mean the same as the original word, A's words are better; if A's words say something the original word does not, or leave it
   out, B's are." (`for_the_judge`). A copied gloss still counts as a problem for the refine.
2. **An incomplete numbered sentence.** The reviewer proposed (a) a problem for a non-verse line that ends in a semicolon, comma or colon or begins with a small letter, (b) a joined pair decided together, (c) a final semicolon or comma become a full stop in the conventions, (d) a sentence in the prompt.
   Made: (d) the prompt (draft and refine): "also where the {lang} sentence runs on over two numbers: repeat the subject and end each line with a full stop"; and (a) and (c) as one deterministic tidy of the model's line as it is read (`tidy_line`, for a paragraph's sentence only, never a verse line, a list item or a title):
   a final semicolon, comma or colon becomes a full stop and a small English letter at the start a capital (a bare honorific such as `ārya` keeps its small letter). **Why not as a problem:** a draft sentence that ends in a semicolon would count one problem against the baseline's none and the baseline step would then discard it, losing 8.1's gain
   (accuracy better than Stage 1); a tidy keeps the model's words and mends only the form. (b) is not needed once no line is marked as continuing.
3. **Rule 3** ends "Write each of them in exactly this form every time it occurs, the word in backticks and then its English in parentheses: never the English alone, never the word alone. Where the listed English does not fit the word, write better English inside the parentheses."
   (it replaces "The English listed is a guide: use the word's meaning in the sentence", which made the draft write 9.2 as English alone).
4. **The genitive Check line names what to write**: "`X` is in the genitive: write it as 'of …' or '…'s' with the noun it belongs to; it is not the subject of the verb." and, where line 2 shows exactly one finite verb and one nominative, "The subject of `V` is the nominative `N`."
   (every Check line that named the English to write was obeyed in iteration 1, and the one that only forbade was not).

Tests: 217 pass. Not done, out of Stage 3's reach (the reviewer): 6.1 "unobstructed" (Stage 2 / the lexicon) and 9.1 (inherited).
