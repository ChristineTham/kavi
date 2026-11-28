# D6 iteration 2: nothing kept; rejected by me on its face (2026-11-22 07:21)

The run (`run/`, 06:55 to 07:21, 1,554 s on a busy host: copy 15 s, edit pass 562 s, judge 104 s, second edit pass 759 s cut at its token limit, judge 109 s). 20 edits proposed in two passes, 16 applied by the code, **0 kept, 12 put back**:
all 21 sentences are Stage 1's own, so Stage 3 has no more passing sentences than Stage 1 and fails the rule by construction. Not sent to the reviewer.

## What the run shows, change by change

1. **A `Problem:` line for the nominative and the genitive Check (change 1): worked as a driver.** 3.2 was mended rightly in the first pass ("There were the five collections, and he saw them as empty of intrinsic nature."). 8.1's genitive was
   written in ("The one having a covering of the mind, of the bodhisattva, relying on the perfection of wisdom, dwells."), which satisfies the check and reads badly; the line did not say which noun the genitive belongs to.
2. **The judge's two answers with the rule "kept only when neither answer is A" (change 2): this is what emptied the run.** The judge answered `read=A, faithful=B` for every one of the nine pairs it was shown in two passes, sound mends among them
   (3.2; 6.3 "There are no eyes, ears, … or minds; there are no forms, sounds, smells, tastes, touches, or things."; 6.4). Asked which of two versions reads more naturally, it names Stage 1's sentence every time; asked which is more faithful, the
   edited one every time. In neither question does it tell a good mend from a bad one, so a rule on those two answers keeps everything (iteration 1's single verdict, B four times of four) or nothing (this run).
3. **Every word accounted for, with a `left_out` list (change 3): the list stayed empty in both passes**, but the model gave more edits for a word with "another sense" (6.1 "spotless, not pure, … not full": right; 5.1 the plurals of Stage 2's gloss
   pasted: put back by the pasted-meaning check, rightly).
4. **Asked once more after a pasted meaning (change 4):** 8.2 was asked again; the second pass's reply broke down before it got there (below).

## Faults of the code and the host that the run found

- **A model's copy of a sentence in another Unicode form.** Of three edits for 6.1 the third wrote `ā` as `a` with a combining macron; the code took that as a change, and `lost_renderings` then missed "Śāriputra" and put the right mend back.
- **A name with its case word counted as a pasted meaning.** 8.1's "of the bodhisattva" is Stage 2's meaning for `bodhisattvasya` word for word, and is also exactly what the genitive problem asks for.
- **A runaway reply.** The second edit pass did not think (no thinking text), wrote `{"n":-1, "word": "none", …}` and an unknown key, and then `is-is-is-…` inside a JSON string for some 15,000 tokens until its limit: 759 s. The server does not hold
  this model to the JSON shape strictly, and kavi's runaway check looked only for `\u0` escapes.
- **An item said twice.** 7.1 came back twice as "… and so forth up to no ageing and death; there is no ageing and death and no end of ageing and death": nothing lost, one item added; no check saw it.

## What is changed for iteration 3 (the reviewer's changes 1, 3 and 4 stay; change 2 is reworked)

- **The judge's first question is about the edited sentence alone:** `sound`: is B sound English that a reader understands at once, yes or no ("do not answer `no` because A reads more smoothly"); the second is `faithful` as before. The edited sentence
  stays when it is sound, no less faithful, and more faithful or with fewer problems; where it is faithful and not sound it is asked once more. Tried on the judge alone before any run (`judge-experiment/`): of seven pairs with a broken or doubtful mend
  it answered `no` for the doubled word ("he saw and saw them") and the doubled item (7.1) and `yes` for the rest, among them 8.1's awkward sentence; `faithful=B` for all seven.
- The genitive Check and its problem name the noun the genitive stands before ("It belongs to the noun next to it, `prajñāpāramitām`").
- A model's sentence is read in one Unicode form (NFC). A word's own untranslated form with its case word is no pasted meaning. `added_renderings`: an English word that the edited sentence has more often than the analysis has words with that
  meaning, and more often than Stage 1's sentence, is a problem. `models._runaway` also stops a reply that repeats the same few characters.
