# Simplify review: reuse

The subagent's report as it came back (2026-11-28T21:10:02.527Z); a general-purpose subagent, given `mend.diff`.

REUSE review of mend.diff (lines of the current files; short names are files in /Users/christie/Repositories/Pali/kavi/src/kavi/).

1. /Users/christie/Repositories/Pali/kavi/src/kavi/pipeline.py:834 — `head_of` repeats `Token.parse` (interlinear.py:291: the chosen reading, else the lexicon's first). Cost: a second definition of "the reading in force". Fix: `tok.parse.headword`. No behaviour change (every candidate carries its headword, interlinear.py:208; `chosen` is always a candidate). Verified.

2. /Users/christie/Repositories/Pali/kavi/src/kavi/lint.py:574-580 — `_headword_terms` copies the longest-run loop of `token_terms` (interlinear.py:350-357); `term_spans` (pipeline.py:321) is a third variant. With `term_counts`, lint replaces its own ruled result by the caller's (lint.py:288), so this copy decides the ruled terms only for `kavi eval` and tests. Lint cannot call `token_terms` (interlinear.py:30 imports lint: a cycle), but the import already runs the other way. Fix: one `fold_runs(out, run, is_term)` in lint.py; lint passes `glossary.get`, `token_terms` passes `lambda s: s.replace("ṁ", "ṃ") in keys`. No behaviour change. Verified.

3. /Users/christie/Repositories/Pali/kavi/src/kavi/pipeline.py:385 — `give_way` re-implements the hold-back this change gave `_replace_english` (`skip_phrases`, lint.py:674). Fix at pipeline.py:745: `hit = _replace_english(t.gloss, _plural_variants(alts), glossary[stem], True, every=True, keep_article=True, skip_phrases=[glossary[stem]])`. Behaviour CHANGES: the new test's six assertions still hold, but "object-support" stays (give_way: "object-cause"), "an aggregate" becomes "a collection" (give_way: "an collection"), a bare "being" stays. Needs the Stage 2 replay. Verified by a read-only run of both functions.

4. /Users/christie/Repositories/Pali/kavi/src/kavi/lint.py:676 — `skip_phrases` was added beside `skip_phrase`, which no caller passes now (src, tests, tools). Fix: drop the old parameter and its merge (681). No behaviour change. Verified.

5. /Users/christie/Repositories/Pali/kavi/src/kavi/lint.py:561 — `HOUSE_GLOSSES` repeats the five strings of the chain at 388-397 (three also in `HONORIFIC_MEANINGS`, 61-63) and knows a house word by its English. Fix: one stem-to-rendering table that the chain reads, and a flag set where it assigns. Changes behaviour only for an unruled word whose dictionary meaning equals one of the strings (inference); the duplication is verified.

`_rendered` and `_term_counts` have no existing counterpart. Nothing modified; suite not run.
