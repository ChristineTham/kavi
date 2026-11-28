# Simplify review: simplification

The subagent's report as it came back (2026-11-28T21:10:38.439Z); a general-purpose subagent, given `mend.diff`.

Simplification; fixes 1–7 change no behaviour. 1–4 verified by reading and by an in-memory variant of lint.py run against the current file (60,000 random sentences, both languages: 0 differences; no file written); 5–7 by reading.

1. `/Users/christie/Repositories/Pali/kavi/src/kavi/lint.py:676,681` — `skip_phrase` is dead beside `skip_phrases`: no caller passes it. Drop it and `held`; iterate `skip_phrases`.

2. `lint.py:289-299` — the loop re-tests what `ruled` holds and rebuilds `beside`/`taken` per stem, though `[gloss] + beside` is always all `ruled`'s renderings. In glossary order:
```python
ruled = {s: g for s, g in glossary.items() if g and s in present and not (is_sa and s in HONORIFICS)}
held = list(ruled.values()); taken = {g.lower() for g in held}
for stem, gloss in ruled.items():
```
then `term_counts[stem]`, `v.lower() not in taken`, `skip_phrases=held`. (Not 454's `beside`: it keeps honorifics.)

3. `lint.py:443-457` — four `is_ruled` tests, a nested ternary, three dead guards: `if alternatives else []` (a dict since 270), `[gloss] if gloss else []`, 457's `and gloss` (`gloss` is non-empty after 445's `continue`):
```python
if glossary.get(gstem):
    if term_counts is not None and gstem not in term_counts: continue
    done = term_counts is not None and _rendered(text, gstem, gloss) >= term_counts[gstem]
    loose = [] if done else alternatives.get(gstem, [])
elif gloss in HOUSE_GLOSSES: loose = english_variants(h)
else: continue
raw_vars = _plural_variants([gloss] + loose)
```

4. `lint.py:698` — `if pref else 0` unreachable (`PREFIX_ONLY_RE` matches any string): `return mm.start() + PREFIX_ONLY_RE.match(mm.group(0)).end()`.

5. `/Users/christie/Repositories/Pali/kavi/src/kavi/pipeline.py:846,858` — `head_of(tok)` runs five times a token: `[h.stem for tok in u.tokens if (h := head_of(tok)) is not None]`; 1424 repeats its generator.

6. `lint.py:574-580` copies `token_terms`' longest-run loop (`/Users/christie/Repositories/Pali/kavi/src/kavi/interlinear.py:351-357`; differs by ṁ→ṃ and `in keys`): one helper in lint.py, both differences as arguments.

7. `/Users/christie/Repositories/Pali/kavi/tests/test_pipeline.py:1187` repeats 1186; 1202-1203 passes without the mend (old guard, `pipeline.py:440`).

8. Inference, unchecked: `HOUSE_GLOSSES` (`lint.py:561`) duplicates the literals at 388-397: one table.
