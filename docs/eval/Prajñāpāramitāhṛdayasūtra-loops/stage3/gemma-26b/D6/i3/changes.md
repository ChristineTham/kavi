# D6 iteration 3 (2026-11-22): the reviewer's changes 1, 3 and 4 kept; change 2 reworked; five faults that iteration 2 found, mended

Iteration 2 (`../i2/outcome.md`) kept nothing: its judge answered `read=A, faithful=B` for every pair and the rule on those two answers put every edit back. Code: `../stage3.py.D6.i3`, `../models.py.at-D6.i3`; tests `../test_stages.py.at-D6.i3`;
229 pass (`tests/suite-2.txt`).

1. **The judge (change 2, reworked).** Its first question is about the edited sentence alone: "`sound`: is B sound English, a sentence that a reader who does not know Sanskrit understands at once? Answer `yes` or `no`. It is `no` when B repeats a word
   or an item by mistake, when a verb does not agree with its subject, when it is a row of words or a fragment where A is a sentence, or when a reader has to read it twice. B may be longer, plainer or more exact than A and still be sound: do not
   answer `no` because A reads more smoothly." The second is `faithful` (A, B or SAME) as before. The code keeps the edited sentence when it is sound, no less faithful, and more faithful or with fewer problems. Where it is faithful and not sound, the
   sentence is asked once more ("… was put back (it mends the fault but is not sound English: a reader stumbles on it). Give the mend again so that the whole sentence reads as natural English").
   **Measured on the judge alone before the run** (`../i2/judge-experiment/`, two calls): of seven pairs with a broken or doubtful mend, `no` for "he saw and saw them" and for 7.1 with an item said twice, `yes` for the other five (among them 8.1's
   awkward "The one having a covering of the mind, of the bodhisattva, …"); of five sound mends, `yes` for all five; `faithful=B` twelve times of twelve. So the judge now stops a broken sentence and no longer stops a sound one; it does not stop an
   awkward one, and it never finds the sentence before the more faithful.
2. **The genitive Check and its problem say which noun the genitive belongs to and give the English** ("It belongs to the noun next to it, `prajñāpāramitām`: 'the bodhisattva's perfection of wisdom'."): the noun that stands right after it, when
   that is a noun in another case; the phrase is made from the two words' meanings. Iteration 2's model wrote the genitive in with no noun to hang it on.
3. **A model's sentence is read in one Unicode form** (NFC, in `parse_edits` and `own_words`).
4. **A word's own untranslated form with its case word is no pasted meaning** (`copied_glosses`: "of the bodhisattva").
5. **`added_renderings`**: an English word that the edited sentence has more often than the analysis has words with that meaning, and more often than Stage 1's sentence has it, is a problem ("something is said twice"). A possessive is counted as the
   word itself in both counts (`meaning_words`).
6. **The host stops a reply that repeats the same few characters** (`models._runaway`).

Tried with no model: `replay-of-i2/` (iteration 2's replies through this code, the judge preferring every edited sentence): 3.2, 6.1, 6.3, 6.4 and 8.1 kept; 5.1 and 8.2 put back for a pasted meaning; 7.1 put back by the new check (an item said twice).
