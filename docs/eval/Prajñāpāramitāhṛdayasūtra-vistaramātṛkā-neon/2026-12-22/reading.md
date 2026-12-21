# Reading: Prajñāpāramitāhṛdayasūtra [vistaramātṛkā] (kavi-translate with Gemini Neon)

*(This reading is my own audit of the `agent-neon` run on 2026-12-22.)*

## Run summary

- **Source:** `/Users/christie/Repositories/Sanskrit/dsbc/texts/romanized/sūtrapiṭaka/prajñāpāramitā/Prajñāpāramitāhṛdayasūtram [vistaramātṛkā].md` (`dsbc:71`, P. L. Vaidya 1961), cleaned to `heart-long-clean.md` (253 words, 29 units; Vaidya's `[` `]` brackets stripped, `viharati cittāvaraṇaḥ` emended to `viharaty acittāvaraṇaḥ` as in the short version).
- **Model:** `agent-neon` (fresh Gemini Neon subagent per call via `.agents/skills/kavi-translate`, orchestrated by `run_heart_long.py`)
- **Parse policy:** `model` (25 model departures from lexicon #1, 0 overridden; 2 compound re-asks, 0 changed)
- **Total calls:** 5 (`stage1`: 1, `stage2`: 2, `stage3.copy`: 1, `stage3`: 1 — converged on pass 1 with 0 edits needed)
- **Wall time:** 789.0 s (~13 min); 56,734 prompt tokens, 10,816 completion tokens, 0 failures
- **Outputs:**
  - `docs/eval/Prajñāpāramitāhṛdayasūtra-vistaramātṛkā-neon/2026-12-22/run/english.md` (46 lines)
  - `docs/eval/Prajñāpāramitāhṛdayasūtra-vistaramātṛkā-neon/2026-12-22/run/interlinear.md` (170 lines)
  - `docs/eval/Prajñāpāramitāhṛdayasūtra-vistaramātṛkā-neon/2026-12-22/run/report.md`
  - `docs/eval/Prajñāpāramitāhṛdayasūtra-vistaramātṛkā-neon/2026-12-22/timing.jsonl`
- **Delivery:** Not delivered to `meobtis-en` (awaiting author instruction).

## Stage 1 vs Stage 3

- **Stage 1** translated the entire extended Heart Sūtra cleanly in 1 pass (610 English words), adhering to every glossary ruling (`skandha`, `svabhāva`, `śūnyatā`, `saṃskāra`, `saṃjñā`, `dhātu`, `duḥkha`, `samudaya`, `nirodha`, `mārga`, `viparyāsa`, `niṣṭhanirvāṇa`, `samyaksaṃbodhi`, `evaṃ mayā śrutam`, vocative mantra epithets `` `gate` (gone one) `` etc.).
- **Stage 3** proposed 0 edits and converged immediately on pass 1 (all 29 units unchanged; all 6 warnings in `report.md` are benign: title words, `rājagṛhe`/`gṛdhrakūṭe`, `sma`, `kulaputra`).

## Minor items to clean up before delivery

1. **`english.md` line 36 (`3.3`, `3.4`):** Lowercased sentence initials `` `rūpa` (form) is ... `` and `śūnyatā is not separate` → capitalise to `` `Rūpa` (form) `` and `Śūnyatā`.
2. **`interlinear.md` compound/sandhi parses (4 spots):**
   - Line 48 (`gambhīrāvasaṃbodhaṃ`): `🚹⨁①(gambhīra) 🚹⨀②🆎(na+saṃbodha)` → `🚹⨀②🆎(gambhīra+avasaṃbodha)` (`profound awakening`).
   - Line 98 (`śabdo`, `gandho`): `🚹⨀⑤(śabd)`, `🚹⨀⑤(gandh)` → `🚹⨀①(śabda)`, `🚹⨀①(gandha)`.
   - Line 118 (`cittāvaraṇanāstitvāt`): `🚻⨀①🆎(citta+avara+nanā) 🚻⨀⑤🔽(tva)(astitva)` → `🚻⨀⑤🆎(citta+āvaraṇa+na+astitva)` (`from the non-existence of obstruction of mind`).
   - Line 163 (`sadevamānuṣāsuragandharvaśca`): `⏏️(sat) ⏏️(evam) 🚹⨀③🔽(ta)(ānivas) 🚹⨀①🆎(asura+gandharva)` → `🚹⨀①🆎(sa+deva+mānuṣa+asura+gandharva)` (`together with devas, humans, asuras, and gandharvas`).
3. **Frontmatter `english_title`:** Add `english_title: "The Heart of the Perfection of Wisdom (Extended Version)"` when delivering to `meobtis-en`.
