# Audit reading: Saṅghabhedavastu s17 (Dhanapālaka in a previous birth)

- **Source:** `docs/eval/Saṅghabhedavastu-neon/2026-12-02/sections/s17.md` (lines 4040–4250 of GRETIL `Saṅghabhedavastu.md`, 5,012 words, 71 blocks, 121 sentence units)
- **Model:** Gemini Neon (`agent-neon`) via `kavi_agent.py`
- **Wall time:** 7,820.4 s (~2 h 10 m), 40 model calls in one uninterrupted run (0 refusals, 0 halvings, 0 thinking overruns)
- **Token estimates (`run.json`):** ~2,101,135 prompt tokens, ~179,976 output tokens

## Stage summary

| Stage | Calls | Seconds | Key metrics |
|---|---:|---:|---|
| Stage 1 | 1 | 461.0 | 71 blocks in 1 pass, 4,702 source → 8,786 English words, complete (70 paragraphs vs 71 blocks) |
| Stage 2 | 11 | 4,057.3 | 10 passes + 1 compound-gloss call (9 asked, 1 changed); `parse_policy: model`, 785 departures from lexicon first candidate; 0 unanswered |
| Stage 3 (`copy`) | 8 | 532.9 | 117 baselines extracted + 4 missing written |
| Stage 3 (`edit`) | 24 | 2,461.0 | 4 edit passes, converged; 30 edits proposed/applied (6 grammar, 20 meaning, 4 written), 0 ungrounded, 12 sentences edited (16 kept, 7 reverted); problems 130 → 121 |
| Stage 3 (`judge`) | 3 | 279.2 | 3 judge calls |

## Audit findings

1. **Overall flow (`english.md`):** Smooth, faithful narrative and verse translation covering Dhanapālaka's previous birth, Dhṛtarāṣṭra and Pūrṇamukha, Karadaṇḍī, the lion and jackal, Mṛgī and Mṛgādhipati, Āgneya the cat, the five causes of Sangha schism, Śāriputra and Mahāmaudgalyāyana restoring the Sangha, and the past-life tales of the jackal Śatadru, the elephant, and the archery master's pupils.
2. **Interlinear (`interlinear.md`):** 678 lines; grammatical symbols and word-by-word glosses align cleanly with all 121 sentence units.
3. **Stage 1 vs Stage 3:** 105/121 sentences unchanged; 12 sentences kept surgical edits (16 kept, 7 reverted); problems reduced from 130 → 121; converged cleanly on pass 4.
4. **Issues spotted during audit (for downstream review / manual polish):**
   - **No dictionary-gloss leaks** detected (`Pāṇ.`, `Siddh`, `MW`, `fr. ` all absent).
   - **Over-substitution (`1.1`):** `"fortunate aeon"` (*bhadrakalpa*) became `"Bhagavān aeon"` (same rewrite seen in `s11`).
   - **Minor punctuation & vocative form:** Double periods after `etc.` (`etc..` in `2.1`/`2.2`); anglicised plural `Bhavats` instead of `Bhavantaḥ` in the robber-captain episode; occasional `kāla` (9) and `citta` (4).
