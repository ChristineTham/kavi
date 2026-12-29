# Audit reading: Saṅghabhedavastu s06 (The conversion of fifty young men)

- **Source:** `docs/eval/Saṅghabhedavastu-neon/2026-12-02/sections/s06.md` (lines 1342–1566 of GRETIL `Saṅghabhedavastu.md`, 5,239 words, 128 sentence units)
- **Model:** Gemini Neon (`agent-neon`) via `kavi_agent.py` (resumed from saved `stage1.txt` and `stage2.json` via `--stage1-from` / `--stage2-from`)
- **Wall time:** 178.7 s (Stage 1) + 2,497.7 s (Stage 2, prior run) + 2,096.6 s (Stage 3 resumed, ~35 m); 0 refusals, 0 halvings, 0 thinking overruns
- **Token estimates (`run.json`, Stage 3 resumed run):** ~1,353,238 prompt tokens, ~39,003 output tokens across 20 calls

## Stage summary

| Stage | Calls | Seconds | Key metrics |
|---|---:|---:|---|
| Stage 1 (prior run, `--stage1-from`) | 1 | 178.7 | Saved cleanly in `stage1.txt` |
| Stage 2 (prior run, `--stage2-from`) | 13 | 2,497.7 | 12 passes + 1 compound-gloss call; `parse_policy: model`, 1,086 departures from lexicon first candidate; 0 unanswered |
| Stage 3 (`copy`) | 5 | 323.8 | 128/128 baselines extracted, 0 missing |
| Stage 3 (`edit`) | 12 | 1,473.0 | 3 edit passes, converged; 92 edits proposed/applied (17 grammar, 75 meaning), 0 ungrounded, 41 sentences edited (42 kept, 13 reverted); problems 193 → 130 |
| Stage 3 (`judge`) | 3 | 273.7 | 3 judge calls |

## Audit findings

1. **Overall flow (`english.md`):** Smooth, faithful narrative and doctrinal prose covering the conversion of the fifty young men, the sixty gentlemen, the brahmin Deva, Nandā and Nandabalā, Urubilvākāśyapa, King Bimbisāra, Anāthapiṇḍada's invitation, Śāriputra's journey to Śrāvastī, and the purchase and gold-covering of Jetavana.
2. **Interlinear (`interlinear.md`):** 707 lines; grammatical symbols and word-by-word glosses align cleanly with all 128 sentence units.
3. **Stage 1 vs Stage 3:** 87/128 sentences unchanged; 41 sentences kept surgical edits (42 kept, 13 reverted); problems reduced from 193 → 130; converged on pass 3.
4. **Issues spotted during audit (for downstream review / manual polish):**
   - **No dictionary-gloss leaks** detected (`Pāṇ.`, `Siddh`, `MW`, `fr. ` all absent).
   - **Duplicate name in Māra passage (`4.1`, `5.1`):** `"Māra the evil one"` became `"Māra Māra"` where `pāpīyān` was replaced by `Māra`.
   - **Dropped / glitched vocative `kumāra` in Jetavana dialogue:** Three dropped vocatives leaving punctuation gaps (`"Grant me the park,."`, `"fixed the price of the park,;"`, `"I have no remorse,;"`) and one `"kumāra as;"` (same stray `as` seen in `s03`).
   - **Source editorial markup:** One GRETIL angle-bracketed vocative (`<gṛhapate>`) carried through verbatim.
   - **Recurring untranslated terms:** `kāla` (5) and `citta` (8) occasionally left untranslated.
