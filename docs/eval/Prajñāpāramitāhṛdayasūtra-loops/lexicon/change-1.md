# Lexicon change 1: a name's vocative before its nominative with a lost visarga (made 2026-11-14, Stage 2 loop, after iteration 1)

Source: the iteration 1 reviewer's change 3(a) (`../stage2/gemma-26b/i1/review.md`, section 4). Before this change the dump is `before-1.json` (identical in first candidates to `before-0.json`: the Group A changes of the prompt and aligner leave the tokens alone); after: `after-1.json`; the difference: `diff-1.md`; the test run: `tests-1.txt` (174 pass).

## The wrong parse
`śāriputra` in the Heart (4.1 `iha śāriputra rūpaṃ …`, 6.1 `ihaṃ śāriputra sarvadharmāḥ …`): the lexicon's first candidate was "masculine nominative singular, with the visarga lost before a vowel", but the next word begins with a consonant, where a final -aḥ is -o, so the word is the vocative: the name that addresses. The model answers 1 for nearly every word, so line 2 was wrong wherever candidate 1 was.

## The general rule (`interlinear._context_order`, called at the end of `analyse_tokens`; Sanskrit only)
For a NAME or TITLE (headword kind `name` or `honorific`) whose first candidate is a nominative read with the visarga lost: when the next word does not begin with a vowel (or there is no next word in the clause, or punctuation follows), the same word's vocative (same headword and gender) is moved to the front, the nominative stays behind it. Before a vowel the lost visarga is real (`dharma utpadyate`), so nothing changes there. Nothing is removed, only ordered.

## How it was reached (prototypes in a scratch copy of the source, scanned with `PYTHONPATH`)
1. The first version demoted every reading marked "visarga lost" below the others. Scan: 0 improvements, 4 neutral changes, two of them worse in kind: `śāriputra` became the neuter compound `śāri+putra` (the vocative of the masculine carries the same mark), and `śubha` (MMK 23.10.2) became the verb `śubhati`. Rejected.
2. The second version promoted only the same word's vocative, for any word, before a vowel other than a (a word in a- counted as a consonant). Scan: 4 improvements, 2 regressions, 10 neutral. One regression (MMK 19.3.8 `pratyutpanna’nāgataśca`, the nominative before a word in a- written with an avagraha) showed that a word in a- must count as a vowel. Amended.
3. The third version (any vowel keeps the nominative): 4 improvements, 1 regression, 10 neutral (`kāya`, `ghrāṇa`, `draṣṭavya`, `avantya`, `asaha`, `śubha`: ordinary words that became vocatives with no better reading; `diff` kept as `proto/diff-1-prototype-2-any-name-or-noun.md`). Narrowed to names and titles.
4. The final version (this change): names and titles only.

## The scan (author's Heart, Diamond and MMK pages; first candidate against the author's token)
`before-1` to `after-1`: **6 improvements, 1 regression, 2 neutral.** First candidates matching the author: Heart 52 to 54 of 69; Diamond 2,720 to 2,723 of 3,126 (four improvements, one regression); MMK 3,948 unchanged of 4,573.

| class | where | word | before | after | author |
| --- | --- | --- | --- | --- | --- |
| IMPROVEMENT | Heart 2.1.2 | śāriputra | 🚹⨀①(śāriputra) | 🚹⨀⓪(śāriputra) | 🚹⨀⓪ |
| IMPROVEMENT | Heart 3.1.2 | śāriputra | 🚹⨀① | 🚹⨀⓪ | 🚹⨀⓪ |
| IMPROVEMENT | Diamond 8.4.4 | sugata | 🚹⨀①(sugata) | 🚹⨀⓪(sugata) | 🚹⨀⓪ |
| IMPROVEMENT | Diamond 9.11 (the second unit of that number, `bahu bhagavan bahu sugata`) | sugata | 🚹⨀① | 🚹⨀⓪ | 🚹⨀⓪ |
| IMPROVEMENT | Diamond 10.21.4 (`mahān bhagavan mahān sugata`) | sugata | 🚹⨀① | 🚹⨀⓪ | 🚹⨀⓪ |
| IMPROVEMENT | Diamond 11.12.4 | sugata | 🚹⨀① | 🚹⨀⓪ | 🚹⨀⓪ |
| NEUTRAL | Diamond 14.4.3 (`paramāścaryaṃ sugata`, a unit not aligned with the author's) | sugata | 🚹⨀① | 🚹⨀⓪ | none: the same phrase as the improvements, so the vocative is right |
| NEUTRAL | Heart 4.1.2 and 5.1.2, the split `tasmāc·chāriputra` (`chāriputra`) | chāriputra | 🚹⨀① | 🚹⨀⓪ | none comparable: right (the Heart's own vocative) |
| REGRESSION by the script | Diamond 5.11.17 (`… āścaryaṃ bhagavan paramāścaryaṃ sugata`) | sugata | 🚹⨀① | 🚹⨀⓪ | 🚹⨀① |

**A fault of my scan script, found and mended while writing this:** the Diamond page repeats unit numbers (487 units under 386 numbers), and the first dump kept units in a dict keyed by the number, so a repeated unit overwrote the earlier one and the diff saw only 2,615 of the Diamond's 3,126 words (the totals in the dump's summary were right; the diff was not). `lexicon_scan.py` now keeps repeated units as `NUMBER#2` and so on, and has `--disable MODULE.FUNCTION` to dump the state before a change already in the source. The first dumps are kept as `before-0.partial.json`, `before-1.partial.json`, `after-1.partial.json` and `diff-1.partial.md` (they showed 4 improvements, 1 regression and 2 neutral: the two further `sugata` improvements were in the overwritten units). `before-1.json` and `after-1.json` are the corrected dumps (`before-1` is the same code with `kavi.interlinear._context_order` switched off, so it is exactly the state before this change). Earlier scans that quoted the Diamond's diff (iteration 1's change list had none) are not affected.

**The one regression is the author's page disagreeing with itself:** the author's own tokens for `sugata` at the end of the identical phrase at 9.11.4 and 10.21.4 are the vocative ⓪, and 5.11.17 has the nominative ①. The rule treats the three alike. **For the author:** is the token at Diamond 5.11.17 meant to be a nominative? (It reads as a vocative, `bhagavan … sugata`.) No change is made to their page.

## Left
The reviewer's 3(b) (readings that agree with a noun of fixed gender in the sentence first: `pañca`, the six predicates of Heart 6.1) and 3(c) (a regular reading before an irregular one; a rare homonym of a numeral or function word last) are not made yet.
