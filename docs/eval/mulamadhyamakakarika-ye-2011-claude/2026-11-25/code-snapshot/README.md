# The code this run's Stage 3 uses

A copy of `src/kavi` as it stood on 2026-11-28 at 11:20, taken because another session was changing kavi's source while this run was under way (between
09:18 and 09:55 it changed `config.py`, `pipeline.py`, `stage3.py`, `lint.py`, `interlinear.py` and `segment.py`). Stage 2's recorded choices are numbers into
the lexicon's candidate lists, so the code must not shift between Stage 2 and Stage 3.

- Stages 1 and 2 ran on the code as it stood at 06:44 (this run's own changes for the edition's junction marks, `checks/README.md`).
- The copy here has, besides those, the other session's changes up to 09:55. With it both prompts of this text are byte for byte what they were at 06:42
  (`checks/after-other-session/`), so the words, their candidates and the hints are the same.
- One of the other session's changes matters for this run: `Settings.parse_policy_for` now gives `model` for a Sanskrit text when the Stage 2 model is an
  `agent-*` model (it was `lexicon` for every Sanskrit run). Stage 3 and the pages here therefore take the model's own choice of candidate.

`SHA256SUMS` lists the files. The run uses it as `PYTHONPATH=<this folder>` with `--data-dir` naming the repository's `data`.
