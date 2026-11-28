# D6 iteration 5 (2026-11-22): the reviewer's changes 1 and 2 of iteration 4's review, one mend from the final run, and two measurements

Iteration 4 passed the rule (17 passing units against Stage 1's 12) and its audit said two of six kept edits break the author's definition: 6.1 reworded a sound phrase because a Check line the sentence already satisfied was read as an order, and
7.1's second attempt rewrote a sentence whose fault was one missing phrase (`../i4/review.md`). Code: `../stage3.py.D6.i5`; tests `../test_stages.py.at-D6.i5`.

1. **A Check line is shown only where the code cannot see that the sentence already shows it** (`check_met`, `unit_block`; in the edit prompt the test is on the sentence after `Translation:`, in the judge's on A). Not shown: the formula's line when the
   sentence has the formula; a list's when the sentence has a list of that many items (the longest list for the longest compound); the nominative's when the sentence has 'there is / are / was / were'; the genitive's when its English stands in the sentence
   and not as the subject; a describing compound's when the sentence has the English of every part of the compound's meaning (in any form of the word: `family`), not as 'is' with the bare noun and not in a 'there is …' clause. The line for two words
   given the same English is always shown (the code cannot test it). On the frozen inputs the first edit prompt now has 9 Check lines where iteration 4's had 14: gone are 5.1's and 7.1's four-item lists, 6.3's first list, and the describing lines of 6.1
   and 9.1 (`prompt-offline.txt`). Target: 6.1's rewording, and the satisfied four-item Check that fed 7.1's rewrite.
2. **A mend that only adds takes almost nothing out, and the note after a put-back is short** (the loop).
   - Where every problem of the sentence is a formula left out or a word the model listed as left out, an edit that takes more than three words out of the sentence is put back unjudged: "the fault is a word left out: put its English at its place
     and change nothing else; this edit takes N words out of the sentence". (Not a cap on edits: it holds only where the fault itself is an omission, so that the size of the edit follows its fault.)
   - A note after a put-back names at most two of the problems a check found ("and N more of the same kind") and ends: "Start again from the sentence after `Translation:`: copy it and change only what the fault requires."
   - A sentence is told again when the reason is of a new kind (refused; a pasted meaning; a check; not sound; the judge; more than the fault asks), once for each kind.
   Target: 7.1's rewrite (replayed on iteration 4's replies, both of its attempts are put back by this: 28 and 16 words gone).
3. **One word in its forms** (`family`, `meaning_parts`, `meaning_words`): the counts of `lost_renderings` and `added_renderings` take a word by its first five letters when it is longer, and a hyphened word by its parts. Found in the final run on
   qwen: "engaged in the practice of" for "practising" was counted as a rendering lost and a right mend was put back.

4. **The judge's second question is `says`** (the reviewer's change 3; `JUDGE`, `parse_judgements`, the decision in `run`): "does B say something of the ORIGINAL sentence that A does not say? Answer `more` when B has a word, an item or a relation of
   the original … that A lacks or has wrong; `same` when B says what A says in other words; `less` when B has lost something of the original that A has, or says something the original does not." The edited sentence stays when it is sound English and
   says more, or says the same with fewer problems. **Measured on the judge alone first** (`measurements/says.json`, `says-2.json`; 13 pairs, two calls): `same` for a rewording with no fault behind it (iteration 4's 6.1) and for two synonym swaps
   (9.2 "far shore", 2.1 "Salutation"); `more` for all six sound mends (3.2, 6.3, 6.4, 7.1, 8.1, 8.3); `less` (and `sound=no`) for 7.1 with two items dropped; `sound=no` for iteration 3's 8.2 ("is the final extinguishment"). Two answers it gets
   wrong or arguably: `more` for 5.1's plurals pasted from Stage 2 (the plural is the original's; the pasted-meaning check puts that edit back), and `more` for 4.3 with Stage 2's flagged "thus shaped" written in (it follows the analysis; the
   pasted-meaning check stops that one too). `faithful` had been B for 34 pairs of 34.
5. **The words with no English are found by a call of their own, and the left-out list is taken out of the edit call** (the reviewer's change 4; `ALIGN`, `align_messages`, `parse_alignment`, `unrendered`, `named_words`, the loop). After the copy call,
   one call without thinking asks, for every word of every sentence's analysis, the words of the sentence that render it, or `none`. The code makes a problem line ("the sentence has no English for `<word>`: add it at its place", the analysis's meaning not
   quoted) of each word given `none`, of each word given words that do not stand in the sentence, and of each word given a part of another word's glossary rendering; particles and other indeclinables are left out. The problem stands until a kept edit
   names the word. It is one of the problems whose mend only adds (change 2). **Measured first** (`measurements/align.json`; one call, 180 s, an entry for every one of the 137 words): `none` for the two formulas, `cittāvaraṇaḥ` (8.1) and `atrasto` (8.2), and
   for `sma` twice (a particle, as asked); for `caryāṃ` (3.1) it wrote the analysis's meaning, which does not stand in the sentence; `anuttarāṃ` (8.3) it gave "perfect", half of the glossary's "perfect awakening" for the word beside it. With the three
   rules the code gets exactly the four words Stage 1 has no English for (3.1 `caryāṃ`, 8.1 `cittāvaraṇaḥ`, 8.2 `atrasto`, 8.3 `anuttarāṃ`) and no other. Stage 2's flagged meanings are not touched by it (`tadrūpam` is given "is form", `astitvāt`
   "from the non-existence of which"). In the edit prompt the paragraph on going word by word and the `left_out` list are gone (empty in every pass of three runs); "A sentence that agrees with its analysis gets no edit, and most sentences get none" is back,
   and the sentence on a word that says "another thing than the analysis's meaning" stays. `kavi prompt --stage 3` shows the alignment call between the copy call and the edit call.

6. **A reply that cannot be used is asked for again, not lost** (the loop; found in attempt 1 of this iteration and in the final run on qwen). An edit reply with no JSON at all is asked once more with the next seed before the pass is halved (attempt 1: the
   model did not think and wrote the prompt back as a web page, 823 s to its limit). An edit reply cut at its limit keeps the edits it finished and is asked again for the sentences after the last of them (the final run on qwen, attempt 4: the answer was
   cut after seven edits and 8.2, 8.3 and 9.1 were never reached). The alignment call is given the room its answer needs (about thirty tokens a word; attempt 1 gave it half and its answer was cut) and is asked again with twice the room if it is cut.

7. **An answer of blank space is cut and asked for again with thinking** (`models._runaway`; `Translator._chat(overrun_retry=…)`; found in attempt 2). After its thinking the model wrote nothing but blank space to its limit (1,040 s); the code took the
   empty answer for a thinking overrun and asked again without thinking, which gave twelve poor edits (one of them, a sixth sense object made up, kept by the judge). The host now stops an answer that is nothing but blank space, and for an answer held
   to a JSON shape Stage 3 asks again itself, with thinking and the next seed.
8. **The alignment call is off unless asked for (`--stage3-align`, `Settings.stage3_align`), and a pasted meaning always puts an edit back** (decided after attempt 3, the one run with the alignment's problem lines; `run-attempt3-stopped/`).
   In that run's first pass the problem lines brought one sound mend (8.3 "unrivalled perfect awakening") and two edits I do not trust, both kept by the judge (`says=more`): 6.1 "all things are of emptiness characteristic" (the alignment call had
   written "charactarised by emptiness" for the word, which does not stand in the sentence, so the code reported the word as having no English, and the model then wrote Stage 2's flagged wording in), and 3.1 "practising the profound course of conduct in
   the perfection of wisdom" (the missing `caryāṃ` added and "profound" moved to the wrong noun). So: the code now takes the words the model gives as standing in the sentence when each of them is there in another spelling or form; a meaning of the
   analysis pasted in where the sentence before had none puts the edit back whatever else the edit mends (it had counted one problem against the one it mended); and the call itself is not asked unless the setting is on. What it would add to the
   passing sentences of the Heart is nothing (8.3 keeps "three realms"), and each problem line it makes is a chance of a sentence made worse; it is kept, measured and tested, for the next text or the next round.

Tests: 232 pass (`tests/suite-8.txt`). Attempts 1, 2 and 3 of the run were stopped by me (after 19, 26 and 20 minutes) for the faults of points 6, 7 and 8 (`run-attempt1-stopped/`, `run-attempt2-stopped/`, `run-attempt3-stopped/`). Attempt 4 is the
iteration's run: changes 1 to 4 and the mends of points 6 and 7, the alignment call off.

Tried with no model: `replay-of-i4/` (iteration 4's replies and the measured alignment through this code, the judge preferring every edited sentence): 3.2, 6.3, 6.4 and 8.1 kept; 7.1 put back twice and 8.2 put back twice (each time: the fault is a
word left out, and the edit takes 28, 16, 8 and 13 words out of the sentence); 6.1's rewording is still kept in the replay, since the judge is set to prefer it (in the measurement the real judge said `same`).
