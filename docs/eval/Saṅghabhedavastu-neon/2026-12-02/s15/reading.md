# Audit reading: Saṅghabhedavastu s15 (The story of Vipaśyin)

- **Source:** `docs/eval/Saṅghabhedavastu-neon/2026-12-02/sections/s15.md` (lines 3575–3770 of GRETIL `Saṅghabhedavastu.md`, 5,143 words, 65 blocks, 120 sentence units)
- **Model:** Gemini Neon (`agent-neon`) via `kavi_agent.py`
- **Wall time:** 9,335.9 s (~2 h 36 m), 46 model calls in one uninterrupted run (0 refusals, 0 halvings, 0 thinking overruns)
- **Token estimates (`run.json`):** ~2,394,590 prompt tokens, ~188,523 output tokens

## Stage summary

| Stage | Calls | Seconds | Key metrics |
|---|---:|---:|---|
| Stage 1 | 1 | 469.5 | 65 blocks in 1 pass, 4,840 source → 9,538 English words, complete (64 paragraphs vs 65 blocks) |
| Stage 2 | 12 | 4,314.5 | 11 passes + 1 compound-gloss call (8 asked, 0 changed); `parse_policy: model`, 821 departures from lexicon first candidate; 0 unanswered |
| Stage 3 (`copy`) | 8 | 615.6 | 120/120 baselines extracted, 0 missing |
| Stage 3 (`edit`) | 32 | 3,515.6 | 4 edit passes, converged; 48 edits proposed/applied (16 grammar, 32 meaning), 0 ungrounded, 20 sentences edited (20 kept, 18 reverted); problems 199 → 194 |
| Stage 3 (`judge`) | 3 | 386.4 | 3 judge calls |

## Audit findings

1. **Overall flow (`english.md`):** Smooth, faithful narrative and verse translation covering the Vipaśyin past-life story of Śroṇakoṭīviṃśa, Nanda the mongoose, Devadatta gilding himself and branding wheel-marks on his feet, Devadatta's boulder attack from Gṛdhrakūṭa and the yakṣa Kumbhīra's sacrifice, and Kumbhīra's previous birth as a hunter.
2. **Interlinear (`interlinear.md`):** 664 lines; grammatical symbols and word-by-word glosses align cleanly with all 120 sentence units.
3. **Stage 1 vs Stage 3:** 100/120 sentences unchanged; 20 sentences kept surgical edits (18 reverted); problems reduced from 199 → 194; converged cleanly on pass 4.
4. **Issues spotted during audit (for downstream review / manual polish):**
   - **No dictionary-gloss leaks** detected (`Pāṇ.`, `Siddh`, `MW`, `fr. ` all absent).
   - **Over-substitution in hunter story:** `ruled a kingdom that was Bhagavān, flourishing, safe...` (same "blessed/prosperous" → `Bhagavān` rewrite seen in `s11`).
   - **Dropped noun before em-dash:** `the deva's son who had formerly been a — like a merchant...` (missing `yakṣa`).
   - **Literal split of `ekānta`:** `karmans that are dark in the anta` / `bright in the anta` (for *wholly dark / wholly bright*).
   - **Recurring untranslated terms:** Narrative `amba` (`He approached his amba`, `3.1`), literal `phala` (`roots and phala`), `ātman` for reflexive "life/self", `kāla` (32), and `citta` (19).
