# The code the final pages are built with

`code-snapshot/` (11:20) with one change, made at 12:17 after this run's Stage 3 showed a fault of the copy step: `stage3.own_words` looked for a sentence's
copied words from the start of the whole translation, so where the translation says the same words twice (23.2 and 23.6; 24.5 and 24.30) a later sentence was
given the first occurrence and the words at its own place were added to the sentence before it: the clause stood twice on the page (sentences 321.2 and 322.1,
370.1 and 370.2). The words are now looked for from the place where the sentence before begins (`own_words(..., start)`, `copied` in `stage3.run`); a test in
`tests/test_stages.py`; the Heart's three recorded Stage 3 runs replay identically (`checks/stage3-replays/`).

The final pages (`run-final/`) are this run's own recorded replies (`checks/rebuild/calls-live-17.jsonl`: the five copy calls, the five edit calls and the
judge of pass 1, the five edit calls and the judge of pass 2) put through this code with no model call (`rebuild.sh`).
