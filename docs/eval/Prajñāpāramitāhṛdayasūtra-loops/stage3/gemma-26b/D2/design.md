# Stage 3, design D2 (2026-11-15), made after D1 was rejected

D1 was rejected by its reviewer (`../rejected/D1/`, report `D1/i1/review.md`): under the reject rule it had 10 passing units against Stage 1's 10, 4 units worse on
comprehensibility and 0 better, and 2 units worse on accuracy. Each change below answers a cause the reviewer named, with the unit it was seen in. D2 is a new design
from the author's specification (the free translation is the base; the analysis decides the grammar; the output must be comprehensible, natural English), not a patch of
the D1 wording. The code snapshots of D2 as first run are `stage3.py.D2` and `pipeline.py.at-D2` in this folder.

## What D2 changes, and the evidence

1. **Grammar from the analysis, wording from the free translation.** The draft prompt now says the free translation is the base ("keep its words wherever they are right"),
   to change a sentence only where the analysis shows an error in it or where its English is not natural, that the analysis decides the grammar and its meanings are
   dictionary senses that check the sense, never the wording, and never English in the order of the original. D1 built every line from the glosses in source order ("Words: …
   Sentence: …" in its thinking); evidence: 0.1, 1.2 (a gloss copied into the title), 8.1 (calque), the worsenings of 5.1 and 9.1.
2. **A rule for disagreement.** The analysis can be wrong for a word (a long word cut wrongly, a neighbour's meaning, a sense that does not fit); where following it would
   make the sentence say the opposite of the free translation, or nonsense, the model looks at the original word again and keeps the free translation's reading if the word
   allows it. Rule 3's "exactly as listed" for words of address now says the English listed is a guide. Evidence: 8.2 (the opposite of the text) and 9.2 (`pārasaṃgate`),
   the two units worse than Stage 1; both were Stage 2 words the frozen README flags, which D1 made binding.
3. **The judge measures against the original.** It asks which is the better translation of the ORIGINAL sentence, with the analysis a help and not the authority
   ("where it contradicts a version that makes sense, that version wins; a sense that follows a dictionary meaning into nonsense loses; a version that drops a word or an
   item of a list loses"), and it is shown Stage 1's whole translation and the translation so far. D1's judge was asked for "accuracy to the analysis" and saw neither.
   Evidence: it twice discarded the correct "non-existence" of 8.2 and defended the analysis ("A follows the provided analysis").
4. **One complete sentence for each prose unit; a unit's number only at the start of its line.** Only the lines marked verse line share a sentence; the analysis block
   marks a heading and a verse line; the parser cuts a reply line where another unit's number begins, instead of keeping the lines with inline numbers. Evidence: the
   draft's runs of units on one line (3.1, 8.1), which cost a re-ask; the chain 8.1 to 8.3; 3.1/3.2.
5. **The refine is told an omission loses.** "A change never leaves out something the current sentence had"; a whole item of a list left out is named as a fault. Evidence:
   6.2 pass 2 (the proposal lost "no feeling"), 6.4 and 7.1 (`yāvat` dropped).
6. **Formulas stated in the rules (Sanskrit).** `yāvat` closing an abbreviated list is "and so forth up to" and a negation after it is repeated; a relative with its answering
   demonstrative is "whatever … that" (a thing) or "who … he" (a person); a nominative is never the object of an active verb; a nominative phrase with no verb is a sentence
   by itself. Evidence: 6.4, 7.1, 3.2, 5.1.
7. **The conventions pass, mended in code (the reviewer's change 4).**
   (a) an English word is wrapped as a term only when the unit's own source has that term's stem, and not when two stems of the unit share a gloss
       (`vidyā` and `jñāna` are both "knowledge": 7.1 was given `jñāna`);
   (b) a title (heading) is left as the source writes it, with its English beside it (`_title_forms`), and the first-use wrapping skips headings;
   (c) the square brackets of a source line that has them are kept (`[saṃkṣiptamātṛkā]`: 0.1);
   (d) a describing word of address is written `word` (English) wherever it stands and is not made bare after its first use; a mantra the English already writes word by
       word is not shown again (9.2).
   Not changed: bare after first use for plurals and compound members (the reviewer's 4b: the author must say which way); recorded in the notes for the author.
8. **The refine passes' backstop is 3** (it was 6). The reviewer's variants showed that D1 gained almost everything in pass 1 and that pass 4 changed nothing in 204 s; the
   loop still stops when no unit improves, and the backstop is reported if hit.

## What is the same as D1

The draft is one call over the whole text, thinking on; the refine passes with a per-unit judge, a version a unit has already had never judged again; Python builds the
interlinear; the checks are warnings. No reference is read. D1's variants showed that the refine with a judge was worth carrying into the next design (it lifts passing
units from 8 to 10 and halves both kinds of worsening).

## Risks the reviewer named

A Stage 1 error of sense (not grammar) is kept (watch 8.3, 6.1); letting Stage 3 overrule a line-3 meaning is the author's decision (the other road is the Stage 2 loop);
a prose sentence the segmenter cut in two; a wrongly supplied subject; (d) touches the author's earlier ruling on how a mantra is shown.
