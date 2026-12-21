# Reading: Nagaropamasūtra (kavi-translate with Gemini Neon)

*(This reading is my own audit of the `agent-neon` run on 2026-12-22.)*

## Run summary

- **Source:** `/Users/christie/Repositories/Sanskrit/gretil/texts/religious-literature/buddhist/n/Nagaropamasūtra.md` (`gretil:sa_nagaropamasUtra`, Bongard-Levin, Boucher, Fukita & Wille 1996, Pelliot/Stein reconstruction + Petrovsky Appendix), cleaned to `nagaropama-clean.md` (2,228 words, 84 units; inline English apparatus notes, restoration `*`/`**`/parentheses, and zero-width spaces removed).
- **Model:** `agent-neon` (fresh Gemini Neon subagent per call via `.agents/skills/kavi-translate`, orchestrated by `run_nag.py`)
- **Parse policy:** `model` (441 model departures from lexicon #1, 0 overridden; 2 compound re-asks, 0 changed)
- **Total calls:** 23 (21 driver calls logged + 2 re-asks; `stage1`: 1, `stage2`: 5, `stage3.copy`: 4, `stage3`: 12, `stage3.judge`: 1)
- **Wall time:** 2,315.2 s (~38.5 min); 805,315 prompt tokens, 82,337 completion tokens, 0 failures
- **Outputs:**
  - `docs/eval/Nagaropamasūtra-neon/2026-12-22/run/english.md` (173 lines)
  - `docs/eval/Nagaropamasūtra-neon/2026-12-22/run/interlinear.md`
  - `docs/eval/Nagaropamasūtra-neon/2026-12-22/run/report.md`
  - `docs/eval/Nagaropamasūtra-neon/2026-12-22/timing.jsonl`
- **Delivery:** Not delivered to `meobtis-en` (awaiting author instruction).

## Stage 1 vs Stage 3

- **Stage 1** translated both `I. Canonical Text` (`I.1`–`I.40`) and `II. Appendix` (`II.1`–`II.32`) cleanly in 1 whole-text pass (4,497 English words).
- **Stage 3** left 75 of 84 units unchanged, edited 6 units (9 kept, 14 reverted, 0 refused; problems 179 → 166; reached pass-4 backstop due to repeated warnings on the untranslatable dhāraṇī/mantrapada syllables in Part II).

## Part I vs Part II quality — critical items to clean up before delivery

- **Part I (`I.1`–`I.40`, lines 23–101):** Reads cleanly and accurately throughout, following all glossary rulings. Only one minor typo on line 99 (`I.39`): `a bhikṣuṇy too ... a bhikṣuṇy too` → `a bhikṣu too ... a bhikṣuṇī too`.
- **Part II (`II.1`–`II.32`, lines 103–173):** Post-processing (`lint.py`) injected raw Monier-Williams / BHS dictionary entries into the prose whenever it encountered `māriṣa` and the apotropaic `mantrapada` syllables:
  1. **`māriṣa` (17 occurrences):** rendered as `māriṣa (perhaps fr. Pāli mārisa = mādṛśa, ‘colleague’` (with unclosed parenthesis). Clean to `māriṣa`.
  2. **Six `mantrapada` passages (`II.2`, `II.3`, `II.14`, `II.18`, `II.20`, `II.23`):** raw dictionary glosses (e.g. `1. pat Ā. (Dhātup. xxvi, 50) patyate...`, `Sparśin (only ifc.) touching, handling, GṛŚrS svāhā (II.18 ...)`, `1. vedin knowing...`, `bhāvin becoming...`) were pasted into the mantra syllables. Restore the clean Stage 1 mantra syllables (`vaḍa, saraḍa, cappuṣa, śaraṅgulī`, etc.) in both `english.md` and `interlinear.md` line 4.
  3. **Minor inflected/glossary slips in Part II:** `the arhataḥ` (`II.5`, `II.6`) and `the arhaṃtaḥ` (`II.10`) → `the arhat`; `Śakra, Bhagavān of devas` / `Brahmā, Bhagavān of the assembly` (`II.10`) → `Śakra, lord of devas` / `Brahmā Sabhāpati`; `three `kāla` (times)` (`II.11`) → `three times`.
