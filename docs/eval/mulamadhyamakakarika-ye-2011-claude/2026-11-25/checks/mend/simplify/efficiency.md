# Simplify review: efficiency

The subagent's report as it came back (2026-11-28T21:07:47.772Z); a general-purpose subagent, given `mend.diff`.

**Nothing worth changing for efficiency.** Every cost the diff adds is below your threshold, and the change is a net speed-up.

Measured, not inferred: I replayed the recorded Mūlamadhyamakakārikā run (922 units, 6,092 words) in memory with no model, through the working tree and through `code-snapshot-2` (the code before the mend). No file was written and no test was run.

| | before | after |
|---|---|---|
| `_finish_line`, whole text | 870 ms (940 µs per unit) | 580 ms (630 µs per unit) |
| of which `lint` | 577 ms | 265 ms |
| `stage2` without the model | 300 ms | 400 ms |

What the diff adds (measured unless marked):

- `/Users/christie/Repositories/Pali/kavi/src/kavi/pipeline.py:1165`, the second `_prepare_forms`: 95 ms per text (0.10 ms per unit). It changed 29 units, all among the 427 with a word read otherwise than its first candidate. Limiting the pass to those would save about 45 ms and could change behaviour, since `token_terms` also reads `chosen.members` when the first candidate is chosen (inference; no such case in this text).
- `/Users/christie/Repositories/Pali/kavi/src/kavi/pipeline.py:1419`, `_term_counts`: 39 µs per unit, 11.5 µs of it rebuilding `self.s.glossary_map` (183 entries, two `stat` calls). This is the one item that meets your glossary rule: `_finish_line` could pass the dict it already builds. It saves 10 ms per text, with no behaviour change.
- `/Users/christie/Repositories/Pali/kavi/src/kavi/lint.py:294` and `:448`, `_rendered`: 2,007 calls, 26 ms; about 0.5 ms in the Heart's densest sentences.
- `/Users/christie/Repositories/Pali/kavi/src/kavi/pipeline.py:385`, `give_way`: 3,126 calls, 12 ms.

No long-lived closure is introduced (read, not measured).

Not from this diff: `_replace_english` takes 132 ms of `lint`'s 265, with 1,896 regex compiles (one per phrase).
