# Lexicon change 16 (made 2026-11-15, Stage 2 loop, after iteration 6's review)

Source: the iteration 6 review (`../stage2/gemma-26b/i6/review.md`, N22). Before: `after-9.json`; after: `after-10.json` (the real source); the difference: `diff-9-to-10.md` (empty); the test run: `tests-5.txt` (185 pass); the scan: `scan10.sh`, `scan10.stdout.txt` (42.0 s).

First candidates matching the author's tokens, `after-9` to `after-10`: Heart 98 of 106 compared (unchanged); Diamond 2,806 of 3,210 (unchanged); MMK 3,979 of 4,598 (unchanged). **0 improvements, 0 regressions, 0 neutral.**

## Change 16: a noun's -o left on the stem is the same word (`interlinear._merge_twins`)
`atrasto` (the Heart's `cittāvaraṇanāstitvādatrasto`, last word) was offered under two headwords, `atrasto` and `atrasta`, so its candidates were twins that the merge did not recognise (the key differs by the lemma). In the merge's key a noun lemma of more than four letters ending in -o is compared as -a. General: any noun the dictionary lists once with a case ending left on the stem. Not visible in the author's pages (the word occurs in the Heart's other edition only); the unit test of `_merge_twins` covers it and the Heart run shows one candidate.

`SENSES` (`language.py`, N21) changes only the meaning shown for ten Sanskrit particles in Stage 2's prompt, not the analysis, so it needs no scan.
