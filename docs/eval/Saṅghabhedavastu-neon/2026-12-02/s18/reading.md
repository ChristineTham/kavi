# Audit reading: Saṅghabhedavastu s18 (The fruit of ascetic life; Ajātaśatru visits the Buddha)

- **Source:** `docs/eval/Saṅghabhedavastu-neon/2026-12-02/sections/s18.md` (lines 4251–4436 of GRETIL `Saṅghabhedavastu.md`, 6,807 words, 190 sentence units)
- **Model:** Gemini Neon (`agent-neon`) via `kavi_agent.py` (resumed from saved `stage1.txt` and `stage2.json` via `--stage1-from` / `--stage2-from`)
- **Wall time:** 575.9 s (Stage 1) + 5,195.8 s (Stage 2, prior run) + 6,212.2 s (Stage 3 resumed, ~1 h 44 m); 0 refusals, 0 halvings, 0 thinking overruns
- **Token estimates (`run.json`, Stage 3 resumed run):** ~2,777,314 prompt tokens, ~47,861 output tokens across 37 model calls (39 logged)

## Stage summary

| Stage | Calls | Seconds | Key metrics |
|---|---:|---:|---|
| Stage 1 (prior run, `--stage1-from`) | 1 | 575.9 | Saved cleanly in `stage1.txt` (84 KB) |
| Stage 2 (prior run, `--stage2-from`) | 15 | 5,195.8 | 14 passes + 1 compound-gloss call; `parse_policy: model`, 1,403 departures from lexicon first candidate; 0 unanswered |
| Stage 3 (`copy`) | 7 | 786.3 | 190/190 baselines extracted, 0 missing |
| Stage 3 (`edit`) | 28 | 4,833.2 | 4 edit passes, converged cleanly (0 oscillation); 114 edits proposed/applied (11 grammar, 103 meaning), 0 ungrounded, 50 sentences edited (56 kept, 28 reverted); problems 221 → 186 |
| Stage 3 (`judge`) | 4 | 559.3 | 4 judge calls |

## Audit findings

1. **Overall flow (`english.md`):** Smooth, faithful rendering of the full *Śrāmaṇyaphala* discourse — King Ajātaśatru's moonlit visit to Jīvaka's mango grove, the six teachers' doctrines, the gradual training and similes, the four `dhyāna`s, and the six `abhijñā`s culminating in the exhaustion of the `āsrava`s.
2. **Interlinear (`interlinear.md`):** 973 lines; grammatical symbols and word-by-word glosses align cleanly with all 190 sentence units.
3. **Stage 1 vs Stage 3:** 140/190 sentences unchanged; 50 sentences kept surgical edits (56 kept, 28 reverted); problems reduced from 221 → 186; converged cleanly on pass 4 with 0 oscillation.
4. **Issues spotted during audit (for downstream review / manual polish):**
   - **No dictionary-gloss leaks** detected (`Pāṇ.`, `Siddh`, `MW`, `fr. ` all absent).
   - **First-use glossary match on English homonyms (section 84–85):**
     - One `"this being so"` became `"this sattva so"` (`being` matched `sattva`).
     - `"direct realisation"` (*sākṣātkriyā*) became `"direct \`āryasatya\` (realisation)"` / `"direct āryasatya"` (`realisation` matched `āryasatya`), plus one `"a āryasatya"`.
   - **Recurring untranslated terms:** `citta` (70, dense in the *jhāna*/*abhijñā* stock formulas) and `kāla` (10).
