# Audit reading: Saṅghabhedavastu s03 (The Sārakalyāṇi-tree, the goose and Devadatta's first quarrel)

- **Source:** `docs/eval/Saṅghabhedavastu-neon/2026-12-02/sections/s03.md` (lines 447–788 of GRETIL `Saṅghabhedavastu.md`, 5,156 words, 108 blocks, 260 sentence units)
- **Model:** Gemini Neon (`agent-neon`) via `kavi_agent.py` (resumed from saved `stage1.txt` and `stage2.json` via `--stage1-from` / `--stage2-from`)
- **Wall time:** 268.8 s (Stage 1) + 3,522.7 s (Stage 2, prior run) + 2,708.3 s (Stage 3 resumed, ~45 m); 0 refusals, 0 halvings, 0 thinking overruns
- **Token estimates (`run.json`, Stage 3 resumed run):** ~1,424,106 prompt tokens, ~28,744 output tokens across 22 calls

## Stage summary

| Stage | Calls | Seconds | Key metrics |
|---|---:|---:|---|
| Stage 1 (prior run, `--stage1-from`) | 1 | 268.8 | 108 blocks in 1 pass, saved cleanly in `stage1.txt` |
| Stage 2 (prior run, `--stage2-from`) | 12 | 3,522.7 | 11 passes + 1 compound-gloss call (15 asked); `parse_policy: model`, 1,065 departures from lexicon first candidate; 0 unanswered |
| Stage 3 (`copy`) | 7 | 533.6 | 255 baselines extracted + 5 missing written |
| Stage 3 (`edit`) | 12 | 1,875.1 | 3 edit passes, converged; 69 edits proposed/applied (14 grammar, 50 meaning, 5 written), 0 ungrounded, 21 sentences edited (27 kept, 35 reverted); problems 292 → 266 |
| Stage 3 (`judge`) | 3 | 271.9 | 3 judge calls |

## Audit findings

1. **Overall flow (`english.md`):** Smooth, faithful narrative prose across the Sārakalyāṇī tree and goose quarrel with Devadatta, the Four Sights, the farming village and rose-apple tree, the palace precautions and harem scene, the dreams, the Great Departure, Kanthaka and Chandaka's return, and the taking of the yellow robes.
2. **Interlinear (`interlinear.md`):** 1,389 lines; grammatical symbols and word-by-word glosses align cleanly with the 260 sentence units.
3. **Stage 1 vs Stage 3:** 234/260 sentences unchanged; 21 sentences kept surgical edits (35 reverted); problems reduced from 292 → 266; converged on pass 3.
4. **Issues spotted during audit (for downstream review / manual polish):**
   - **Untranslated kinship noun in narrative:** `Their aṃba was old` (`aṃba` left untranslated outside vocative address).
   - **Minor speech-opening glitch:** `"kumāra as, I will not give these..."` (stray `as` after `kumāra`).
   - **Spelling / gender slip:** `bodhisatvā` appears in several sentences of the final episode alongside `bodhisattva` / `bodhisatva`.
   - **Source editorial markup:** GRETIL angle brackets (`<yadi>`, `<iti>`, `<pratigṛhya>`) carried through verbatim.
   - **Recurring patterns:** `kāla` (6), `citta` (8), `mārga` left untranslated in places, and lowercased quote-initial vocatives (`"deva too..."`, `"bho, man..."`).
