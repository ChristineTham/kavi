# Audit reading: Saṅghabhedavastu s14 (The story of Viśvantara)

- **Source:** `docs/eval/Saṅghabhedavastu-neon/2026-12-02/sections/s14.md` (lines 3121–3574 of GRETIL `Saṅghabhedavastu.md`, 5,420 words, 139 blocks, 328 sentence units)
- **Model:** Gemini Neon (`agent-neon`) via `kavi_agent.py`
- **Wall time:** 9,695.2 s (~2 h 42 m), 42 model calls in one uninterrupted run (0 refusals, 0 halvings, 0 thinking overruns)
- **Token estimates (`run.json`):** ~2,401,567 prompt tokens, ~204,174 output tokens

## Stage summary

| Stage | Calls | Seconds | Key metrics |
|---|---:|---:|---|
| Stage 1 | 1 | 381.1 | 139 blocks in 1 pass, 5,121 source → 9,915 English words, complete & matched |
| Stage 2 | 12 | 4,602.0 | 11 passes + 1 compound-gloss call (13 asked, 0 changed); `parse_policy: model`, 1,012 departures from lexicon first candidate; 0 unanswered |
| Stage 3 (`copy`) | 9 | 768.6 | 315 baselines extracted + 13 missing written |
| Stage 3 (`edit`) | 18 | 3,438.7 | 3 edit passes, converged; 78 edits proposed/applied (13 grammar, 52 meaning, 13 written), 0 ungrounded, 33 sentences edited (48 kept, 17 reverted); problems 222 → 191 |
| Stage 3 (`judge`) | 3 | 465.8 | 3 judge calls |

## Audit findings

1. **Overall flow (`english.md`):** Smooth, faithful prose and verse across the Viśvantara story and Śroṇa Koṭīviṃśa's awakening, verses, and karmic background.
2. **Interlinear (`interlinear.md`):** 1,738 lines; grammatical symbols and word-by-word glosses align cleanly with all 328 sentence units (including heavy verse passages).
3. **Stage 1 vs Stage 3:** 282/328 sentences unchanged; 33 sentences kept surgical edits (48 kept, 17 reverted); problems reduced from 222 → 191; converged cleanly on pass 3.
4. **Issues spotted during audit (for downstream review / manual polish):**
   - **No dictionary-gloss leaks** detected (`Pāṇ.`, `Siddh`, `MW`, `fr. ` all absent).
   - **Awkward genitive edit (`3.1`):** `"consecrated kṣatriya kings"` became `"consecrated of kṣatriyas kings"`.
   - **Untranslated adjective (`1.1`):** `"prosperous"` became `"bhadra"`.
   - **Minor casing & recurring terms:** Quote-initial lowercased `"karmans do not perish..."`; `citta` (32) and `kāla` (3).
