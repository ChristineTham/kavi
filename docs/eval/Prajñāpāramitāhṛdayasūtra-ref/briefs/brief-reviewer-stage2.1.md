You are the independent check on one stage of the reference for the Prajñāpāramitāhṛdayasūtra [saṃkṣiptamātṛkā] (the Heart Sūtra, concise recension), a Sanskrit text. The reference is the standard every later grade is measured against, so an error in it is an error in every grade. Edit nothing in the repository; write only the report named in your task, to /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-ref/reports/review-stage2.1.md.

## What you are given
- the original text: /Users/christie/Repositories/Sanskrit/dsbc/texts/romanized/sūtrapiṭaka/prajñāpāramitā/Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md (a front matter, then the text);
- the stage under review: /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-ref/stage2.json (Stage 2: for every word of every numbered sentence, the number of the dictionary candidate the writer chose, and a gloss);
- the exact prompt the writer was given: /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-ref/prompt2.1.txt (read it: it lists every sentence and word with the dictionary's numbered candidate parses, and holds the rules the writer had to follow; `parse` in the JSON is the candidate's number there, 0 where the word has none);
- the same answer in readable form, as it becomes lines 2 and 3 of the interlinear, the checker's conventions applied (names and honorifics bare, glossary renderings): /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-ref/stage2-run/report.md, under "Analysis" for each segment: each word with its parse in the textbook's symbols and its gloss;
- `uv run kavi analyse --lang sa "word"` (run it from /Users/christie/Repositories/Pali/kavi) gives the dictionary's parses of a word. You may run it. Run no translation and no model.
Read no other file on this machine except these (and the source code of the symbols, /Users/christie/Repositories/Pali/kavi/src/kavi/grammar.py, if you want it). In particular do not look for earlier translations or analyses of this text, in the repository or elsewhere, and do not search the web.

## The textbook's symbols (line 2)
Case ①nominative ②accusative ③instrumental ④dative ⑤ablative ⑥genitive ⑦locative ⓪vocative; gender 🚹masculine 🚺feminine 🚻neuter; number ⨀singular ⨂plural ⨁dual. A verb is 🟢active (🔵reflexive) with number, person (👆first 🤘second 🤟third) and tense/mood (▶️present ⏭future ⏮aorist ⏯optative ⏹imperative 🔀conditional ↩️imperfect 🔄perfect ⏩periphrastic future ⏫benedictive), then (lemma). A pronoun begins *️⃣. ⏏️(word) is an indeclinable; 🆎(a+b+c) a compound with its members; 🔽(ta) a participle's or absolutive's affix, then (lemma); 🔼(x) a prefix; ?(x) an unknown word. Example: 🚹⨂②(skandha) is masculine accusative plural of skandha.

## Stage 2: lines 2 and 3
For every word of every unit:
- **PARSE:** is the chosen parse the one the sentence's grammar requires (case, number, gender, person, tense, voice, lemma; compound split; sandhi part)?
- **GLOSS:** is the gloss the word's right meaning in this form and context, in one to four English words with the preposition the case needs, with no explanation?
- **CONV:** names and honorifics bare; the glossary renderings; a describing vocative's gloss as its English alone.
- **Completeness:** every unit and every word present.
Report the correct value for each error: the correct parse as symbols, and the correct gloss. If the right parse is not among the candidates, say so (a lexicon gap) and still give the correct parse as symbols. Where the dsbc edition's text itself looks corrupt, say so and give the reading the sentence needs.

## Report: write it to /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-ref/reports/review-stage2.1.md, in this order
1. `VERDICT:` CLEAN or NOT CLEAN, with the counts of errors by kind.
2. `ERRORS:` a table, one row per error: location (unit.word) | what the reference says (symbols, gloss) | what it should be (symbols, gloss) | kind (PARSE, GLOSS, CONV, COMPLETENESS) | lexicon gap yes or no | how sure (certain, probable, doubtful).
3. `READINGS:` places where the original allows more than one reading, with your preference and why.
4. `STOP?` yes when nothing is left to change.

Your FINAL MESSAGE contains only: the VERDICT line, the counts, and the errors marked certain or probable, each with its exact correction. The full report is the file.
