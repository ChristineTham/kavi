# Audit reading: Śālistambasūtram (`kavi-translate`, Gemini Neon)

- **Source:** `/Users/christie/Repositories/Sanskrit/dsbc/texts/romanized/sūtrapiṭaka/mahāyānasūtra/Śālistambasūtram.md` (DSBC book 55, Vaidya 1961)
- **Run folder:** `docs/eval/Śālistambasūtram-neon/2026-12-02/run/`
- **Model:** Gemini Neon (`agent-neon`) across all three stages (`parse_policy: model`, `stage3_passes: 3`)
- **Scale & runtime:** 312 segments (40 blocks, 1,688 source words → 4,807 English words), 21 model calls (816,027 prompt tokens, 85,129 output tokens), 3,323.5 s (~55.4 min) total. Zero failed calls, zero halvings, zero unanswered words.

---

## 1. Plain-English translation (`english.md`)

Overall, `english.md` is complete, lucid, idiomatic, and doctrinally faithful across all 40 paragraphs. All deterministic invariants held:
- `evaṃ mayā śrutam` → *Thus heard by me.*
- Honorifics and vocatives (`Bhagavān`, `āyuṣmān`, `bhikṣus`, `Bhadanta Śāriputra`, `bodhisattva mahāsattva`, `Tathāgata`, `Sugata`, `lokavit`, `puruṣadamyasārathi`, `Śāstṛ`) remain untranslated without Victorian parentheticals.
- Glossary rulings are consistently applied (`pratītyasamutpāda` = contingent coarising, `pratyaya` = cause, `saṃskāra` = mental construction, `skandha` = collection, `upādāna` = fuel, `saṃjñā` = apperception, `duḥkha` = dissatisfaction, `nirvāṇa` = extinguishment, `svabhāva` = intrinsic nature, `dhātu` = component, `ārya` = liberated).

### Issues spotted in `english.md` (all deterministic post-processing / checker artifacts, not model errors)
1. **L37 (`dharmasvāminā`, seg 4.1):** Stage 1 wrote `"by the Bhagavān, the lord of the Dharma, the all-knowing one"`. Because `bhagavatā` appeared in the same segment, `lint.py` fired `'bhagavatā': honorific/vocative rendered in English as 'the Lord' — replaced by 'Bhagavān'`, turning `"the lord of the Dharma"` into `"the Bhagavān of the Dharma"`.
2. **L71 (seg 21.2/21.3 join):** `"with respect to these very six dhātus this is called avidyā"` lost the em-dash `—` that Stage 1 had between `components` and `this` at the segment boundary.
3. **L71 (seg 21.6):** `"an `vastu` (object)"` — indefinite article `an` remained before `vastu` after `object` was wrapped as `` `vastu` (object) ``.
4. **Sentence-initial lowercase technical terms:** Because the checker replaces subsequent occurrences of capitalized English glosses with lowercase Sanskrit terms, several sentences start lowercase: `"pratītyasamutpāda by name is this:"` (L37), `"karman is a hetu..."` / `"avidyā and tṛṣṇā..."` (L83), `"avidyā scatters..."` (L85), `"rūpa performs..."` (L87), `"karman to be experienced..."` (L97).
5. **Parenthetical editorial glosses preserved from Vaidya's edition:** `(he sees the Dharma)` (L45), `(the sprout?)` (L53), `(nor dependent on a single factor)` (L55), `(with ignorance as cause)` (L71) — faithfully mirror Vaidya's parenthetical emendations in the DSBC text.

---

## 2. Interlinear analysis (`interlinear.md`) & DSBC/Vaidya typos

Stage 2 ran in 4 passes (312 units, 0 unanswered) plus 1 compound-gloss check (7 re-asked, 5 changed). Across the entire 1,688-word sūtra, only **12 tokens** were left unparsed (`?(...)`):
- 3 directly caused by DSBC/Vaidya typos: `babhūvaṃ`, `aṅkurasyābhinirvṛttiebhavati`, `mātāpitṛsaṃyogadṛtusamavāyādanyeṣāṃ`
- 2 occurrences of `pumān` (masculine nom sg of `puṃs`, missing from lexicon lookup)
- 7 long sandhi/compound strings: `aṅkurātpatram`, `patrātkāṇḍam`, `śūkātpuṣpam`, `pṛthivyaptejovāyvākāśaṛtudhātusamavāyādbāhyasya`, `evamaptejovāyvākāśaṛtudhātavaścāvikalā`, `rūpālokākāśatajjamanasikārāśca`, `tasmātsthānāccyutam`.

Two minor sandhi-splitter misanalyses in `interlinear.md` (both still glossed accurately by Neon):
- `agnirupādānapratyaye` (seg 32.1) split as `agni+rupa+ādāna+pratyaya` instead of `agniḥ` + `upādānapratyaye` (glossed `"fire, in the cause of fuel"`).
- `cānyasya` (seg 20.1) parsed as `cānya` instead of `ca` + `anyasya` (glossed `"and of another"`).

### How DSBC/Vaidya typos were handled

All five typos flagged by the user—plus eleven additional DSBC/Vaidya typos present in `Śālistambasūtram.md`—were understood semantically by Neon in both Stage 1 and Stage 2 glosses, while Stage 2's grammatical tags faithfully reflected the corrupted surface forms:

| Source location | DSBC reading (expected) | Stage 2 parse in `interlinear.md` | Stage 2 gloss / `english.md` |
| :--- | :--- | :--- | :--- |
| L35 (seg 3.3) | `babhūvaṃ` (`babhūva`) | `?(babhūvaṃ)` | “became” / *the Bhagavān became silent* |
| L35 (seg 3.6) | `dharma katamaḥ` (`dharmaḥ`) | `🚹⨀①(dharma)` | “dharma” / *What is the Dharma?* |
| L87, L93 (segs 29.1, 32.1) | `...pratisaṃghau` (`...pratisaṃdhau`, correct at L85) | `🚹⨁①🆎(...pratisaṃgha)` (dual nom) | “at the rebirth-linking / in the joining...” / *at the reconnection...* |
| L101 (seg 36.1) | `punarnaṃ` (`punarna`) | `punar` + `naṃ` `🚹⨀②(na)` | “not” / *Nor again does he run after the present* |
| L103 (seg 37.1) | `...sārathiranattaraḥ` (`...ranuttaraḥ`) | `anattaraḥ` `🚹⨀①🔽(tara)(anattara)` | “unsurpassed” / *unsurpassed puruṣadamyasārathi* |
| L39 (seg 5.2) | `bhavapratyayā jāti` (`jātiḥ`) | `🚺⨀⓪(jāti)` (vocative) | “birth” / *`jāti` (birth) has existence as cause* |
| L51 (seg 11.12) | `savaṣāṃ` (`sarveṣāṃ`) | `🚺⨀②🆎(sava+ṣa)` | “of all” / *from the concurrence of all of them* |
| L53 (seg 12.9) | `aṅkurasyābhinirvṛttiebhavati` (`...vṛttirbhavati`) | `?(aṅkurasyābhinirvṛttiebhavati)` | “production of the sprout occurs” / *the coming forth of a sprout takes place* |
| L61 (seg 16.6) | `sattyāṃ` (`satyāṃ`) | `🚺⨀⑦(satti)` | “when existing” / *when jāti exists* |
| L61 (seg 16.8) | `abhinirvatitā` (`abhinirvartitā`) | `🚺⨂①🔽(tā)🆎(na+bhi+nivati)` | “produced” / *We are brought forth* |
| L63–65 (segs 17.8, 17.9, 18.1) | `yaṃ kāyasya` (`yaḥ`) | `*️⃣🤟🚹⨀②(yad)` (acc) | “which” / *That which...* |
| L65 (seg 18.2) | `ya kāyasya` (`yaḥ`) | `*️⃣🤟🚹⨀①(yad)` (nom) | “which” / *That which...* |
| L65 (seg 18.3) | `kāyasyotpattirnaṃ` (`...na`) | `naṃ` `🚻⨀①(na)` | “not” / *there is no arising of the body* |
| L69 (seg 20.1) | `manajo` (`manujo`, correct in 20.2) | `🚹⨀①🆎(mana+ja)` | “human” / *not a human* |
| L81 (seg 26.2) | `'nucchinno'pravartate` (`'nupravartate`, correct at L83) | `🚺⨀⓪🔽(tā)🆎(na+pravarta)` (voc) | “flows on” / *it flows on* (also triggered a false-positive vocative warning) |
| L87 (seg 29.1) | `mātāpitṛsaṃyogadṛtu...` (`...saṃyogād...`) | `?(mātāpitṛsaṃyogadṛtusamavāyādanyeṣāṃ)` | “from the union of mother and father...” / *from the union of mother and father...* |
| L95 (seg 33.3) | `vipulaphalābhinirvṛttataḥ` (`...vṛttitaḥ`) | `vipulaphalā` `🚺⨀①🆎` + ... | “abundant fruit” / *the coming forth of a vast fruit...* |

---

## 3. Stage 1 vs Stage 3 surgical edits

Stage 3 ran 3 edit passes (9 edit calls, 2 judge calls) and converged cleanly (`converged: True`, `backstop: False`).
- **303 / 312** segments remained Stage 1's own words unchanged; **9 segments** were edited (16 words replaced out of 4,807 total).
- **14 edits proposed**, all 14 grounded in Stage 2 (4 grammar, 10 meaning), 0 refused by code checks; the impartial judge **kept 9** and **reverted 5**.

Every one of the 9 kept edits was a genuine, surgical improvement with zero degradation:
1. **6.2 & 6.4 (`āryāṣṭāṅgiko`, pass 2):** `ārya eightfold path` → `eightfold path of the liberated` (pass 1's `liberated eightfold path` was wisely reverted by the judge for awkwardness; pass 2 rephrased it idiomatically and was kept).
2. **7.2 (`āryaprajñānetraḥ`, pass 1):** `the eye of ārya wisdom` → `the eye of liberated wisdom`.
3. **8.4 (`āryadharmābhisamaye`, pass 1):** `in the realisation of the ārya Dharma` → `in the realisation of the liberated Dharma`.
4. **17.3 (`dhātūnāṃ`, pass 1):** `From the concurrence of which six?` → `From the concurrence of which six components?` (restored omitted `dhātūnāṃ`).
5. **20.1 & 20.2 (`mānavo`, pass 1):** `not a youth` → `not a mortal` (aligned with `mānava` = mortal in the `manuja/mānava` pair).
6. **29.1 & 32.1 (`māyālakṣaṇasvabhāveṣu`, pass 1):** `having illusion, its characteristic, and its intrinsic nature` → `having the intrinsic nature of the characteristic of illusion` (fixed a bahuvrīhi/tatpuruṣa compound that Stage 1 had split into a three-item list).

The 5 reverted edits were all appropriately rejected by the judge: pass 1's awkward `liberated eightfold path` (6.2, 6.4), `nourisher, spirit` → `nourished one, man` (21.2), and two stylistic rewrites of `what was spoken by the bodhisattva mahāsattva Maitreya` (38.1, passes 1 and 3).

---

## 4. `report.md` warnings & parse policy

- **Parse policy:** `model` (all 308 cases where Gemini Neon chose a candidate other than the lexicon's first were honoured; 0 overridden).
- **Warnings (69 warnings across 66 units):**
  - `particle not rendered`: 45 (mostly `tu`, `ca`, `vā`, `eva`, `sma`, `hi` rendered implicitly in idiomatic English).
  - `the same line as ...`: 17 (formulaic repeated refrains in the external/internal five-aspect and mirror/moon sections — expected, not errors).
  - `describing word of address not written as ...`: 4 — all 4 are false positives from indeclinable/typo words parsed as vocative (`yaduta` ×3, `apravartate` ×1).
  - `source word left in the English`: 3 (`śālistambasūtram` in the title 0.1; `rājagṛhe` and `gṛdhrakūṭe` in 2.2).
