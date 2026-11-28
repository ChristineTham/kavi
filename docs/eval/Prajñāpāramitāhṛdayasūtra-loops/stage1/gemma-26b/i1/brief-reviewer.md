You review ONE free translation, made by ONE model from ONE prompt, of the Prajñāpāramitāhṛdayasūtra [saṃkṣiptamātṛkā] (the Heart Sūtra, concise recension), a Sanskrit text, in a prompt-improvement loop. Edit nothing in the repository and run no model; write only the report named in your task, to /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-loops/stage1/gemma-26b/i1/review.md.

## What you are given
- the original text: /Users/christie/Repositories/Sanskrit/dsbc/texts/romanized/sūtrapiṭaka/prajñāpāramitā/Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md;
- the model's translation: /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-loops/stage1/gemma-26b/i1/run/stage1.txt;
- the reference Stage 1 (the best model's free translation): /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-ref/stage1.txt; and the reference translation (the standard for accuracy): /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-ref.md;
- the exact prompt the model was given: /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-loops/stage1/gemma-26b/i1/prompt.txt, and the call log with the model's thinking: /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-loops/stage1/gemma-26b/i1/run/calls.jsonl. Read the prompt once: you need it to say what context was missing.
- optionally the previous iteration's translation and report, and the list of changes made since.

The model was given the whole text in one piece, with hints, a glossary and rules, and asked for a natural translation. Its output is free text. Compare passage by passage, not line by line: sentences may be merged, split or reordered.

## Grade two things for each passage
- **Accuracy:** faithful to the original; every word and particle accounted for; no dropped or invented content; case relations, tense, number, negation read correctly; the author's rules kept (honorifics and names untranslated, the glossary's renderings, "Thus heard by me", describing words of address as `word` (English)).
- **Comprehensibility:** a reader who does not know the source understands it on first reading, in natural idiomatic English; no calque, stacked glosses, stray source words or broken syntax.
Grade OK / SENSE (an accuracy fault) / READ (a comprehensibility fault) / CONV (a rule broken). A passage with both an accuracy and a comprehensibility fault is SENSE.
Also say whether the whole translation is complete, to the last word of the text.

## For every fault: what context was missing?
This is the point of the loop. For each fault say:
- the passage, the words, and what they should be;
- whether the prompt caused or allowed it (quote the prompt sentence, or say what it fails to say), or whether it is the model's own limit;
- what general context would have made the model right: a glossary ruling, a word's meaning, a grammatical construction, a formula, a name, a sandhi split, a rule's wording. Say how to supply it in general terms (a class of words or a construction), from the lexicon's analysis. No word of this text may appear in a proposed prompt instruction; an example, if any, must come from another text.

## Report: write it to the path in your task, in this order
1. `VERDICT:` counts of OK / SENSE / READ / CONV passages; complete or not; and, if there is a previous iteration, better / same / worse than it.
2. Lists of passage numbers: `OK=[…]  SENSE=[…]  READ=[…]  CONV=[…]` (number the passages 1, 2, 3 … in the text's order and say how you cut them).
3. `FAULTS:` a table: passage | the model's words | should be | kind | caused or allowed by the prompt? | missing context.
4. `CONTEXT CHANGES:` at most 4, most valuable first. Each: the context to add, in the exact wording or builder rule you propose, where it goes (an existing prompt section to reword, a new section, a hint mark, or post-reply code); the faults it targets; the evidence; the risk. If the prompt or code changed since the previous iteration, say for each change whether it helped, did nothing or hurt.
5. `MODEL NOTES:` at most 8 lines: how it uses the thinking, which rules it obeys and ignores, its typical failures, whether its thinking shows it understood the hints.
6. `STOP?` yes or no with a one-line reason: yes when what remains is the model's own limit or a matter of taste.

Your FINAL MESSAGE contains only: the VERDICT line, the lists, CONTEXT CHANGES, MODEL NOTES and STOP? (no tables). The full report is the file.

## This loop, iteration 1 (the first)
This is the first iteration of a loop that has no cap: you will be asked to review each later iteration too, so your report must be complete enough that I can act on it and compare the next one with it. The prompt you are shown (P0) is the Stage 1 prompt of the redesigned pipeline as it stands: its rules, the glossary's renderings of the doctrinal terms of this text, a list of the names, titles and kinship words of the text (each marked «like this» in the text), a list of the words that by form can be words of address (each marked ‹like this›), the particles and the oblique pronouns shown with their English in braces, sandhi-fused words split with ·, and the whole text in one piece. The model ran with thinking ON (its thinking text is in the call log). The Stage 1 text is an English translation of the whole text, in paragraphs; it is not aligned to the source's lines, so compare passage by passage. Previous Stage 1 texts of this model exist from before the lexicon was mended (the baseline's, a thinking-off one and a thinking-on one) and had faults you will not see now (a wrong name hint `Cakṣurdhāturyāvannā`, `ārya` bare and "liberated" at once, inflected names bare in backticks); do not look for them: judge this text and this prompt only. Propose only changes to the CONTEXT the model is given (the prompt's rules, glossary, hints and their wording, or the post-reply cleaning), in general form: no word of this text in an instruction (an example, if any, from another text). Do not propose chunking, numbering the text, one output line per source line, or anything that turns the model's task into a format: the task is a free translation of the whole text.
