You are the independent check on one stage of the reference for the Prajñāpāramitāhṛdayasūtra [saṃkṣiptamātṛkā] (the Heart Sūtra, concise recension), a Sanskrit text. The reference is the standard every later grade is measured against, so an error in it is an error in every grade. Edit nothing in the repository; write only the report named in your task, to /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-ref/reports/review-stage1.1.md.

## What you are given
- the original text: /Users/christie/Repositories/Sanskrit/dsbc/texts/romanized/sūtrapiṭaka/prajñāpāramitā/Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md (a front matter, then the text);
- the stage under review: /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-ref/stage1.txt (Stage 1: the free translation of the whole text);
- the exact prompt the writer was given: /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-ref/prompt1.txt (read it: it holds the rules the writer had to follow, the glossary's renderings for the terms the dictionary found in the text, and hints standing on the words of the text; its hints come from an automatic analysis and can themselves be wrong, and where a hint is wrong the writer was right to depart from it);
- `uv run kavi analyse --lang sa "word"` (run it from /Users/christie/Repositories/Pali/kavi) gives the dictionary's parses of a word. You may run it. Run no translation and no model.
Read no other file on this machine except these. In particular do not look for earlier translations or analyses of this text, in the repository or elsewhere, and do not search the web.

## Stage 1: the free translation
Check the whole translation against the original, passage by passage:
- **Accuracy:** every word and particle accounted for; nothing dropped, nothing added; case relations, tense, number, negation, compound analysis and sandhi read correctly; no commentary. Where the dsbc edition's text itself looks corrupt or doubtful, say so, and say whether the translation handled it well.
- **Comprehensibility:** natural idiomatic English that a reader who does not know the source understands on first reading; no calque, no stacked glosses, no stray source words.
- **Rules:** honorifics and names untranslated; the glossary's renderings; "Thus heard by me"; describing words of address in the `word` (English) form; Australian spelling; no "enlightenment" or "noble truth".
- **Completeness:** the translation covers the whole text, to its last word.

## Report: write it to /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-ref/reports/review-stage1.1.md, in this order
1. `VERDICT:` CLEAN or NOT CLEAN, with the counts of errors by kind.
2. `ERRORS:` a table, one row per error: location (paragraph, then the phrase) | what the reference says | what it should be | kind (ACCURACY, COMPREHENSIBILITY, RULE, COMPLETENESS) | how sure (certain, probable, doubtful).
3. `READINGS:` places where the original allows more than one reading, with your preference and why.
4. `STOP?` yes when nothing is left to change.

Your FINAL MESSAGE contains only: the VERDICT line, the counts, and the errors marked certain or probable, each with its exact correction. The full report is the file.
