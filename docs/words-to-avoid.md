# Words to Avoid (Victorian and Archaic Renderings)

Kavi's translations follow a rationalist, literal, modern Australian English register. Many familiar Buddhist English terms were coined by 19th- and early-20th-century translators (often borrowing Victorian Christian, moralistic, or archaic vocabulary) and obscure the concrete imagery or philosophical precision of the Pāḷi and Sanskrit originals.

This document lists the words and idioms to avoid, their source terms, and the required renderings enforced by `src/kavi/glossaries/default.txt` (Pāḷi), `src/kavi/glossaries/sanskrit.txt` (Sanskrit), `src/kavi/lint.py`, and the Stage 1 / Stage 3 prompts.

---

## 1. Defilements, Bonds, and Fuel (Fire & Binding Metaphors)

Early translations routinely replaced concrete metaphors (fire/fuel, binding, contamination) with archaic Victorian words.

| Avoid | Source (Pāḷi / Sanskrit) | Use instead | Why |
|---|---|---|---|
| **clinging**, **grasping**, **attachment**, **appropriation** | `upādāna` | **fuel** (`upādāna`) | Preserves the fire metaphor (*Everything is burning*, Gombrich 2009); `upādāna` is what feeds the fire of existence. |
| **aggregates of clinging** / **grasping** | `upādānakkhandha` / `upādānaskandha` | **collection of fuel** (`upādānaskandha`) | Same fire metaphor; `khandha`/`skandha` is a heap/collection (of fuel), not a Latinate "aggregate". |
| **fetters**, **shackles**, **chains** | `saññojana` / `saṃyojana`, `bandhana` | **bond** (`saṃyojana`), **bondage** (`bandhana`) | "Fetters" is archaic Victorian prison idiom; use plain modern "bond" / "bound". |
| **effluents**, **cankers**, **taints**, **influxes**, **fermentations**, **outflows**, **pollutants** | `āsava` / `āsrava` | **defilement** (`āsrava`) | "Cankers", "taints", and "effluents" are archaic Victorian/medicalised terms; use "defilement". |
| **afflictions**, **corruptions** | `kilesa` / `kleśa` | **defilement** (`kleśa`) | Consistent, plain modern term. |

---

## 2. Core Doctrinal Vocabulary

| Avoid | Source (Pāḷi / Sanskrit) | Use instead | Why |
|---|---|---|---|
| **dependent origination**, **dependent arising**, **dependent co-arising**, **conditioned arising**, **dependently arisen/originated** | `paṭiccasamuppāda` / `pratītyasamutpāda`, `paṭiccasamuppanna` / `pratītyasamutpanna` | **contingent coarising**, **contingently coarisen** | Author ruling (2026-11-24): clearer and more exact. |
| **condition**, **requisite**, **basis**, **support** | `paccaya` / `pratyaya` | **cause** (`pratyaya`) | Author ruling: `paccaya`/`pratyaya` is "cause" (and `hetu` is "primary cause"). |
| **noble truth**, **pure truth** | `ariyasacca` / `āryasatya` | **realisation** (`āryasatya`) | Author ruling: things to be realised, not aristocratic "noble truths". |
| **noble**, **holy**, **pure** *(for `ariya`/`ārya`)* | `ariya` / `ārya` | **liberated** | Author ruling: `ariya`/`ārya` means "liberated" (so `āryaśrāvaka` = "disciple of the liberated"). |
| **enlightenment**, **supreme/full/perfect enlightenment** | `bodhi`, `sambodhi` / `saṃbodhi`, `sammāsambodhi` / `samyaksaṃbodhi` | **awakening**, **full awakening**, **perfect awakening** | Strictly forbidden everywhere: overloaded with spiritualist and European Enlightenment connotations. |
| **suffering** *(in Sanskrit)* | `duḥkha` | **dissatisfaction** (`duḥkha`) | `duḥkha` covers existential unsatisfactoriness, not merely physical pain or suffering. *(Note: Pāḷi `default.txt` currently retains `dukkha: suffering` pending separate author ruling.)* |
| **aggregate**, **heap** | `khandha` / `skandha` | **collection** (`skandha`) | Plain English; avoids Victorian Latinate jargon. |
| **volitional formations**, **mental fabrications**, **mental formations**, **confections**, **coefficients** | `saṅkhāra` / `saṃskāra`, `abhisaṃskāra` | **mental construction** (`saṃskāra`) | Avoids archaic "confections" and opaque "volitional formations". |
| **name and form**, **mentality-materiality**, **mind and body** | `nāmarūpa` | **phenomenal objects** (`nāmarūpa`) | Author ruling: avoids Cartesian mind-body dualism. |
| **perception**, **recognition**, **notion** | `saññā` / `saṃjñā` | **apperception** (`saṃjñā`) | Distinguishes cognitive labelling/classification from bare sense perception. |
| **becoming**, **state of being** | `bhava` | **existence** (`bhava`) | Plain English. |
| **rebirth**, **re-becoming**, **future life** | `punabbhava` / `punarbhava` | **appearing again** | Literal and avoids metaphysical assumptions. |
| **element**, **elements** *(for `dhātu`)* | `dhātu` | **component** (`dhātu`) | Plain structural term rather than classical alchemy "element". |
| **great element(s)**, **primary element(s)** | `mahābhūta` | **great component** (`mahābhūta`) | Author ruling (2026-12-22): avoids "element" consistently across both `dhātu` and `mahābhūta`. |
| **thirst** | `taṇhā` / `tṛṣṇā` | **craving** (`tṛṣṇā`) | Natural English for the doctrinal term. |
| **unbinding**, **blowing out** | `nibbāna` / `nirvāṇa` | **extinguishment** (`nirvāṇa`) | Keeps the fire metaphor directly. |
| **inherent existence**, **own-being**, **self-nature**, **essence** | `svabhāva` | **intrinsic nature** (`svabhāva`) | Standard modern philosophical English. |
| **soul**, **spirit**, **ego** | `atta` / `ātman` | **self** (`ātman`) | Avoids Christian/Freudian baggage. |
| **worldling**, **common worldling** | `puthujjana` / `pṛthagjana` | **an ordinary person** | "Worldling" is archaic Victorian English. |

---

## 3. Practice, Meditation, and Ethics

| Avoid | Source (Pāḷi / Sanskrit) | Use instead | Why |
|---|---|---|---|
| **mindfulness** | `sati` / `smṛti` | **awareness** (`smṛti`) | Avoids modern wellness-industry overload; closer to attentive presence/memory. |
| **concentration** | `samādhi` | **focus** (`samādhi`) | Plain, concrete English. |
| **trance**, **meditative absorption**, **absorption** | `jhāna` / `dhyāna` | **mental disposition** (`dhyāna`) | Author ruling: not an altered-state trance or absorption. |
| **morality**, **precepts** | `sīla` / `śīla` | **virtue** (`śīla`) | Avoids moralistic/rule-bound Victorian connotations. |
| **faith**, **belief** | `saddhā` / `śraddhā` | **confidence** (`śraddhā`) | Avoids Christian theological "faith". |
| **holy life**, **pure life**, **celibacy**, **chaste life**, **spiritual life** | `brahmacariya` / `brahmacarya` | **the optimal life** (`brahmacarya`) | Avoids Christian monastic framing. |
| **loving-kindness**, **benevolence** | `mettā` / `maitrī` | **goodwill** (`maitrī`) | "Loving-kindness" is a King James / Victorian Bible word. |
| **revulsion**, **disgust**, **disillusionment** | `nibbidā` / `nirveda` | **disenchantment** (`nirveda`) | Author ruling: cool seeing-through, not visceral disgust. |
| **direct knowledge**, **supernormal knowledge**, **superknowledge** | `abhiññā` / `abhijñā` | **experiential understanding** (`abhijñā`) | Rationalist, non-occult rendering. |
| **ascetic**, **recluse**, **mendicant** | `samaṇa` / `śramaṇa`, `paribbājaka` / `parivrājaka` | **wanderer** (`śramaṇa`), **renunciant** (`parivrājaka`) | Clear distinction; avoids archaic "mendicant"/"recluse". |

---

## 4. Honorifics, Titles, and Forms of Address (Leave Untranslated)

Never translate honorifics, titles, or vocatives into Victorian church English, and never add Victorian parentheticals like `(the Blessed One)` or `(venerable)`.

| Avoid | Source (Pāḷi / Sanskrit) | Use instead |
|---|---|---|
| **the Blessed One**, **the Lord**, **the Exalted One**, **the World-Honoured One** | `bhagavā` / `bhagavān` | **Bhagavā** / **Bhagavān** |
| **Venerable**, **Reverend**, **Elder** | `āyasmā` / `āyuṣmān` | **āyasmā** / **āyuṣmān** |
| **Venerable Sir**, **Lord**, **Sir** | `bhante` / `bhadanta` | **bhante** / **Bhadanta** |
| **monk**, **monks**, **mendicant**, **nun** | `bhikkhu` / `bhikṣu`, `bhikkhunī` / `bhikṣuṇī` | **bhikkhu** / **bhikṣu**, **bhikṣuṇī** |
| **noble son**, **son of good family**, **gentleman** | `kulaputta` / `kulaputra` | **kulaputta** / **kulaputra** *(in vocative)* |
| **Worthy One**, **Saint**, **Perfected One** | `arahant` / `arhat` | **arahant** / **arhat** *(or "liberated one" where translated)* |
| **O** *(before vocatives, e.g. "O monks", "O Śāriputra")* | *(vocative case)* | Drop "O" completely (`bhikṣus`, `Śāriputra`). |

---

## 5. Archaic Idioms and Spelling

| Avoid | Use instead |
|---|---|
| **Thus have I heard** | **Thus heard by me** (`evaṃ me sutaṃ` / `evaṃ mayā śrutam`) |
| **aging**, **realize**, **recognize**, **analyze**, **practice** *(verb)*, **favor**, **honor**, **center** | Australian English: **ageing**, **realise**, **recognise**, **analyse**, **practise** *(verb)*, **favour**, **honour**, **centre** |
| **verily**, **lo**, **behold**, **forsooth**, **hither**, **thither**, **whence** *(when awkward)* | Plain modern English |
