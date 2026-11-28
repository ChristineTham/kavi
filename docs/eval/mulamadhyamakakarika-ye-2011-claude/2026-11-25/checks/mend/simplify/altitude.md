# Simplify review: altitude

The subagent's report as it came back (2026-11-28T21:16:02.818Z); a general-purpose subagent, given `mend.diff`.

Files: /Users/christie/Repositories/Pali/kavi/src/kavi/pipeline.py; lint.py, interlinear.py and evaluate.py beside it. Findings verified by reading the code and the kept runs; behaviour forecasts are inferences.

Premise: `lint` is not given the lexicon's first reading: `Unit.analyses` (pipeline.py:111) puts the chosen headword first.

1. pipeline.py:742 (`give_way`, 385). The gloss line enforces the glossary by its own path and got only the self-inclusion hold. Why: lint's two rules (lint.py:294-299) are missing there; the mended page still has 11 "existent existent together" (model: "being existent together"; 11 before the mend) and 6 "primary cause and primary cause(s)" (model: "by causes and primary causes"). Deeper: one give-way routine given the scope's terms and counts, for a word (`token_terms`) and for a sentence. Elsewhere only colliding glosses change.

2. lint.py:564, pipeline.py:1414, interlinear.py:323. Three definitions of the terms a word stands for. Why: "a ruled word stands alone" is in the two new ones, not in `token_terms` (gloss line, `u.members`, Stage 1 rules); lint replaces its own ruled `present` by the caller's keys (287) and skips silently where they disagree (446); `evaluate.py:138` passes no counts. Deeper: the rule as an option of `token_terms`, `_term_counts` a Counter over it, lint's fallback on the same per-headword helper (in lint.py: interlinear imports lint). Neutral while only the checker uses the option.

3. pipeline.py:834, 1424, 428. The reading in force is defined three ways. Why: `head_of` is chosen-else-first; `_term_counts` counts chosen and first (one word may count twice); `fold_source_words` and `adverb_only` read first. Deeper: `Token.parse` (interlinear.py:290) everywhere. Neutral where chosen is the first candidate.

4. pipeline.py:855, 394. `allowed` grows by cases (`left`, the per-form guard) yet lacks the plural lint writes (lint.py:731). Why: `clean_ticks` strips each plural first-use span: none of the 14 in /Users/christie/Repositories/Pali/kavi/docs/eval/mulamadhyamakakarika-ye-2011-claude/2026-11-25/run-mended/report.md survives (4.1 "four causes": the mend's README blames the first reading, the report shows the checker's fix), nor the Heart's "no mental constructions". Deeper: one notion of a term's English forms (`term_key`). Changes the Heart page: the author's ruling.

5. pipeline.py:1147, 1165. Right place: `t.chosen` is set only inside `stage2`. The first call now only feeds `clean_ticks` at 787.

Right depth: `_replace_english`'s hyphen and `core_start` rules; the count gate.
