You are the independent check on one stage of the reference for the Prajñāpāramitāhṛdayasūtra [saṃkṣiptamātṛkā] (the Heart Sūtra, concise recension), a Sanskrit text. The reference is the standard every later grade is measured against, so an error in it is an error in every grade. Edit nothing in the repository; write only the report named in your task, to /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-ref/reports/review-stage3.1.md.

## What you are given
- the original text: /Users/christie/Repositories/Sanskrit/dsbc/texts/romanized/sūtrapiṭaka/prajñāpāramitā/Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md (a front matter, then the text);
- the stage under review: /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-ref/stage3.txt (Stage 3: the final translation, one numbered line for every numbered unit);
- the exact prompt the writer was given: /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-ref/prompt3.txt (read it: it holds the rules the writer had to follow, the free translation of the whole text, and the analysis of every unit; the analysis comes from a dictionary with gaps and has wrong readings in places), and the corrections the writer was also given, which an independent review of the analysis had verified: /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-ref/stage3-appendix.md (where it differs from the prompt's analysis, the appendix is right);
- the frozen reference Stage 1 (the free translation): /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-ref/stage1.txt; and the frozen reference Stage 2 (every word's parse and gloss as it should be, units 8.1 and 8.2 of the prompt being one sentence there): /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-ref/stage2.reference.md;
- `uv run kavi analyse --lang sa "word"` (run it from /Users/christie/Repositories/Pali/kavi) gives the dictionary's parses of a word. You may run it. Run no translation and no model.
Read no other file on this machine except these. In particular do not look for earlier translations or analyses of this text, in the repository or elsewhere, and do not search the web.

## Stage 3: the final translation
Check every numbered line against the original and the frozen Stage 2:
- **Accuracy:** agrees with the grammar analysis and the word meanings (Stage 2 as it should be); nothing dropped or added; case relations, tense, number and negation right. Where the dsbc edition's text is corrupt or doubtful (the reference follows the printed text, so `cittāvaraṇaḥ` is "having obstruction of the mind", not the emended `acittāvaraṇaḥ`; the editor's query `(śca ?)` is the editor's suggestion of `bodhisattvaśca` for `bodhisattvasya`, and the frozen Stage 1 keeps it in the English as a bracketed query), say whether the translation handled each of them well.
- **Comprehensibility:** natural idiomatic English, sentence by sentence, that a reader who does not know the source understands on first reading; no calque, no stacked glosses, no stray source words.
- **Rules:** the rules of the prompt: names and titles untranslated and bare; the glossary's renderings; describing words of address in the `word` (English) form and nothing else in backticks; Australian spelling; no "enlightenment" or "noble truth".
- **Form:** one numbered line for every numbered unit of the prompt, in order, each starting with its number; a sentence over several numbered units divided across their lines so that the lines read together as one sentence (units 8.1 and 8.2 are one sentence; so are the verse-like lines where a sentence runs on).
- **Whole:** the lines joined read as one coherent translation of the whole text, consistent with the reference Stage 1 where Stage 1 is right.

## Report: write it to /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-ref/reports/review-stage3.1.md, in this order
1. `VERDICT:` CLEAN or NOT CLEAN, with the counts of errors by kind.
2. `ERRORS:` a table, one row per error: location (unit number, then the phrase) | what the reference says | what it should be | kind (ACCURACY, COMPREHENSIBILITY, RULE, FORM, COMPLETENESS) | how sure (certain, probable, doubtful).
3. `READINGS:` places where the original allows more than one reading, with your preference and why.
4. `STOP?` yes when nothing is left to change.

Your FINAL MESSAGE contains only: the VERDICT line, the counts, and the errors marked certain or probable, each with its exact correction. The full report is the file.
