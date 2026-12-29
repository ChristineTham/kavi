# Audit reading: Saṅghabhedavastu s05 (Rāhula and Ānanda)

- **Source:** `docs/eval/Saṅghabhedavastu-neon/2026-12-02/sections/s05.md` (lines 1068–1341 of GRETIL `Saṅghabhedavastu.md`, 5,102 words, 170 sentence units)
- **Model:** Gemini Neon (`agent-neon`) via `kavi_agent.py` (resumed from saved `stage1.txt` and `stage2.json` via `--stage1-from` / `--stage2-from`)
- **Wall time:** 176.9 s (Stage 1) + 2,671.2 s (Stage 2, prior run) + 2,016.9 s (Stage 3 resumed, ~33 m 40 s); 0 refusals, 0 halvings, 0 thinking overruns
- **Token estimates (`run.json`, Stage 3 resumed run):** ~1,298,422 prompt tokens, ~28,590 output tokens across 20 calls (24 logged including cached/internal counts)

## Stage summary

| Stage | Calls | Seconds | Key metrics |
|---|---:|---:|---|
| Stage 1 (prior run, `--stage1-from`) | 1 | 176.9 | Saved cleanly in `stage1.txt` |
| Stage 2 (prior run, `--stage2-from`) | 11 | 2,671.2 | 10 passes + 1 compound-gloss call; `parse_policy: model`, 1,155 departures from lexicon first candidate; 0 unanswered |
| Stage 3 (`copy`) | 5 | 383.8 | 170/170 baselines extracted, 0 missing |
| Stage 3 (`edit`) | 16 | 1,446.8 | 4 edit passes, converged; 52 edits proposed/applied (7 grammar, 45 meaning), 0 ungrounded, 31 sentences edited (31 kept, 5 reverted); problems 167 → 121 |
| Stage 3 (`judge`) | 3 | 161.7 | 3 judge calls |

## Audit findings

1. **Overall flow (`english.md`):** Smooth, faithful narrative and doctrinal prose across Rāhula and Ānanda's births, the two devatās, Trapuṣa and Bhallika, contingent coarising, Brahmā's request, the journey to Vārāṇasī, the First Sermon (Four Realisations and turning the Dharma wheel), and the conversion of Yaśas, his family, and his four companions.
2. **Interlinear (`interlinear.md`):** 927 lines; grammatical symbols and word-by-word glosses align cleanly with all 170 sentence units.
3. **Stage 1 vs Stage 3:** 139/170 sentences unchanged; 31 sentences kept surgical edits (5 reverted); problems reduced from 167 → 121; converged on pass 4.
4. **Issues spotted during audit (for downstream review / manual polish):**
   - **No dictionary-gloss leaks** detected (`Pāṇ.`, `Siddh`, `MW`, `fr. ` all absent).
   - **Proper name caught by glossary (final paragraph):** The personal name *Vimala* (among Yaśas's four companions: *Pūrṇa, Vimala, Gavāṃpati, Subāhu*) was wrapped as `` `vimala` (pure) `` on first mention and rendered as `Pure` on the two subsequent mentions (`Pūrṇa, Pure, Gavāṃpati, and Subāhu`).
   - **Minor capitalisation:** One sentence-initial `karmans do not perish...` appears lowercased.
   - **Glossary alignment:** `āryasatya` (realisation), `skandha` (collections), `dhātu` (component), `āyatana` (sense bases), `maitrī` (goodwill), `śraddhā` (confidence), `brahmacarya` (optimal life), `jāti` (birth), `bhava` (existence), `pratyaya` (cause), and `abhijñā` follow kavi's glossary.
