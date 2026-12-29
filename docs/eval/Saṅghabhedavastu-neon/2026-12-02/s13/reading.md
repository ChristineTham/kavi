# Audit reading: Saṅghabhedavastu s13 (The sickness of the Buddha; the Buddha heals Devadatta)

- **Source:** `docs/eval/Saṅghabhedavastu-neon/2026-12-02/sections/s13.md` (lines 2874–3120 of GRETIL `Saṅghabhedavastu.md`, 5,636 words, 179 sentence units)
- **Model:** Gemini Neon (`agent-neon`) via `kavi_agent.py` (resumed from saved `stage1.txt` via `--stage1-from`)
- **Wall time:** 576.2 s (Stage 1, prior run) + 10,982.2 s (Stages 2–3 resumed, ~3 h 03 m); 65 calls in resumed run (66 total; 0 refusals, 0 halvings, 0 thinking overruns)
- **Token estimates (`run.json`, Stages 2–3):** ~3,250,704 prompt tokens, ~194,672 output tokens

## Stage summary

| Stage | Calls | Seconds | Key metrics |
|---|---:|---:|---|
| Stage 1 (prior run, `--stage1-from`) | 1 | 576.2 | Saved cleanly in `stage1.txt` |
| Stage 2 | 14 | 4,720.1 | 13 passes + 1 compound-gloss call (4 asked, 2 changed); `parse_policy: model`, 891 departures from lexicon first candidate; 0 unanswered |
| Stage 3 (`copy`) | 14 | 802.0 | 177 baselines extracted + 2 missing written |
| Stage 3 (`edit`) | 48 | 5,018.3 | 4 edit passes, converged; 50 edits proposed/applied (15 grammar, 33 meaning, 2 written), 0 ungrounded, 25 sentences edited (27 kept, 15 reverted); problems 143 → 133 |
| Stage 3 (`judge`) | 3 | 398.4 | 3 judge calls |

## Audit findings

1. **Overall flow (`english.md`):** Smooth, faithful narrative prose across the Buddha's sickness and healing of Devadatta, the stories of King Mahendrasena, King Śibi, and Prince Viśākha and his ungrateful wife (former lives of Devadatta).
2. **Interlinear (`interlinear.md`):** 954 lines; grammatical symbols and word-by-word glosses align cleanly with all 179 sentence units.
3. **Stage 1 vs Stage 3:** 152/179 sentences unchanged; 25 sentences kept surgical edits (27 kept, 15 reverted); problems reduced from 143 → 133; converged cleanly on pass 4.
4. **Issues spotted during audit (for downstream review / manual polish):**
   - **No dictionary-gloss leaks** detected (`Pāṇ.`, `MW`, `fr. ` all absent).
   - **Spelling slip:** `bodhisatvā` appears in the Viśākha episode alongside `bodhisattva` (same slip seen in `s03`).
   - **Glossary terms on literal nouns:** `phala` applied to tree/mountain fruit (`roots and phalas`, `flowers, \`phala\` (fruits)`) and `mārga` applied to a physical road (`had the mārga adorned`), plus recurring `kāla` (17), `citta` (6), and lowercased `"deva,"`.
