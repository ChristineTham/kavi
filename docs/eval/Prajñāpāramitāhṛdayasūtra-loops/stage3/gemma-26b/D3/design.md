# Stage 3, design D3 (2026-11-15), made after D2 was rejected

D1 and D2 were each rejected by their reviewers under the reject rule (`../rejected/D1/`, `../D2/i1/review.md`): both tied Stage 1 at 10 passing units, gained the same two units (1.1, 8.3)
and lost the same two (0.1, 9.2). The reviewers' common finding: the model reads the grammar and notes it in its thinking, and then keeps the free translation (D2) or the glosses (D1);
neither design joined Stage 2's grammar to Stage 1's English. The Stage 1 loop had found the cause and the remedy: a hint standing on the word is obeyed nearly every time and a prose rule
is read or not by chance. D3 is a new design that applies that to Stage 3: the code makes the checks from line 2 and the lexicon, puts them where the model reads them, tests the English for
the ones it can settle, and has the refine write again only the sentences with a problem, told what it is. This follows the author's words that Stage 3 "takes Stage 1's free translation
and rewords or restructures it to take Stage 2 into account", that the loop "is allowed to run multiple times until there is no further improvement", and (his question of 2026-11-15) that
Stage 2's analysis should be as deterministic as it can be: D3 uses only line 2 (the lexicon's first candidate) and the lexicon for its checks, never line 3's glosses.

## What D3 is

1. **The hinted source line.** Each sentence is shown with the hints Stage 1 was given (`stage1.marked_line`, without the name and address marks): a particle's English in braces, `+` joining
   the items of a list compound and `·` the members of any other compound, `yāvat{and so forth up to}` for the word that closes an abbreviated list, the junction splits. The legend is
   Stage 1's own wording for these marks. Evidence: D2's 6.3, 6.4 and 7.1 had the facts on the word line (`yāvat — as far as`) and the rule in a list, and the rule was quoted three
   times in the thinking and never applied; Stage 1's iteration 4, with the hint in place, wrote both formulas and the six objects.
2. **Check lines** under each sentence's analysis, made by the code from line 2 and the lexicon alone (`stage3.unit_checks`): the formula that closes an abbreviated list; the number of items
   of each list compound; two different words that the analysis gives the same English (D2's 9.2: `pāragate` and `pārasaṃgate`, "gone to the far shore" twice, the one accuracy-worse unit).
   The prompt says: under a sentence, the lines marked Check name what its English must show; before keeping the free translation's sentence see that it shows each of them.
3. **A title is not analysed.** A heading, and a line that only repeats it (`stage3.mark_titles`: its letters are contained in a heading's), is shown as `(heading)` or `(title)` with no word lines, and
   its English is the free translation's, as it stands. It gets no first-use wrapping, no full stop and no checks. Evidence: D2's 0.1 and 1.2 copied Stage 2's "the condensed matrix" where the free
   translation had "Shortened Version"; 1.1 was wrapped at first use inside the title's second writing.
4. **The disagreement rule decides by the original word**, in both directions (the reviewer's change 2): if the analysis divides the word into the parts it really has and its negation, case and
   number are those of the word, the analysis is right and the free translation changes; if it cuts the word wrongly or gives a neighbour's meaning, the free translation's reading stays. Rule 3
   lists the words of address only and keeps the free translation's English where it already writes the word so. Evidence: D2's 6.1 (a right analysis sent away by the tie rule), 8.2 (the model re-cut the
   word itself and got "non-existence": the best thing in the run), 9.2.
5. **A subject rule** for a sentence about a person the original does not name (the reviewer's change 3): the person is the subject and the description what is said of him; a describing phrase never
   opens a sentence with no one for it to describe. Evidence: D2's 8.1 and 8.2.
6. **The refine is driven by the checks.** After the draft the code tests each sentence's English for the problems it can settle (`stage3.problems_of`): the formula missing; a list with fewer items than its
   members (each list compound needs a list of its own in the sentence); and the checks of `warnings_for` (a lost negation, a source word left, a describing word of address not in its form, a copy of the
   source, grammatical tags, lost placeholders; not the particles' English, which a sentence may render by its tense). The refine writes again only the sentences with a problem, told what it is, and
   returns only those. D2's holistic refine and judge took 1,802 s for a net of one word because the draft was the free translation and a refine that checks against it finds nothing.
7. **Keeping a new version.** The code counts the problems of the old and the new version of each sentence; the judge (two questions: which a reader who does not know the language understands at once,
   which is the more faithful to the original; B replaces A only if no worse on either and better on one; the problems found in each are shown to it) is asked about every version that does not have
   more. Fewer problems: kept unless the judge prefers the old one. As many: kept only if the judge prefers the new one. More: never kept. The verdicts are matched by the full unit number, and a number
   the judge shortens to its block ("3" for 3.1) is read as the one asked unit it begins (D2's pass 2 lost a verdict so).
8. **The loop** stops when no sentence has a problem or no new version was kept; the backstop is 3 passes, reported if hit; a version a unit has already had is never judged again.
9. **The conventions** are those of D2 (first use `term` (gloss), then the bare term; a title as the source writes it with its English in parentheses; a mantra not shown twice; the describing
   words of address keep their form), with the title lines left out of the first-use wrapping and the full stop. The author's ruling is still needed on plurals and compound members after first use
   (the reviewers' list), so those inconsistencies stay and are reported.

## What is deliberately not done

- No check built on line 3's glosses (they can be wrong for a word: the frozen README lists seven); no check for plurals or genitives (the reviewer's suggestion: too fuzzy to settle by code).
- The 8.1 and 8.2 constructions (possessive compounds, a subjectless sentence) are left to the subject rule alone; if they stay wrong they are the model's limit and a case for the author.
- Nothing text-specific: the checks read the lexicon's parse, the particle table and the hints' own marks.

## Risks

A check built from a wrong parse is obeyed too (the lexicon's list marks were scanned on three whole texts in the Stage 1 and Stage 2 loops); a false problem makes the refine rewrite a sentence that was
right (the new version is then kept only if it has fewer problems or the judge prefers it); the count of list items is lenient (an item with an "and" counts twice), so a short list can pass.
