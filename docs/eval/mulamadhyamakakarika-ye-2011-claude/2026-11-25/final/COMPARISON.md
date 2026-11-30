# kavi's Mūlamadhyamakakārikā compared with the author's page (2026-11-29)

The author: "compare translation to version in '…/buddhavacana/src/content/docs/Sanskrit Texts/mulamadhyamakakarika.mdx' and look for opportunities
to improve. Write out final version of translation to meobtis-en".

kavi's version is this run's (`../reading.md`): the three stages with Claude as the model, the pages of `../run-mended/`. The author's version is the
site page as it stood on 2026-11-29 (last changed 2026-11-25). This file says what the comparison found; `NOTES.md` is the working record;
`corrections/corrections.md` lists every line that was changed.

## 1. The two texts are the same text

Both follow Ye Shaoyong's edition (2011) with his verse numbers. The 447 verses of kavi's source file (the two of the benediction and 445 numbered)
have the same letters on the author's page, but for two misprints of Ye's that the page corrects and the source file keeps (`nirudhaṃ` 20.5, `dṛṣtir`
27.13). The page has two verses more, kept from outside Ye's text (12.5\*, [23.20]). So the versions can be compared verse for verse and word for word
(`compare/aligned.json`, `compare/chapters/`).

## 2. The form of the page: the largest difference

The author's house style for this text is written down in `buddhavacana/tools/mmk/BRIEF.md` ("the author's rules") and `RECORD.md`.

| | the author's page | kavi's page |
| :--- | :--- | :--- |
| which ruled words stand in Sanskrit | a list of 34 "kept in Sanskrit" (śūnyatā, svabhāva, dharma, karman, nirvāṇa …); about 65 others are "plain English, always the same word" (bhāva existent, pratyaya cause, hetu primary cause, phala fruit …) | every word the glossary has a line for: 105 of them stand in this text |
| a kept term's first use | `term` (English), at its first occurrence **in each chapter** | `term` (English), once in the document |
| a kept term afterwards | in backticks: `svabhāva` (so too on the Heart Sūtra's page) | bare: svabhāva |
| a first use in the plural | `skandhas` (collections) | the English stays ("collections"), the term is bare after it (a fault: the form rules strip the plural span) |

On kavi's page of 2026-11-28 about 460 of the 922 lines carry a bare Sanskrit word, most of them `bhāva`, `phala`, `hetu`, `pratyaya`, `gantṛ`, which the
author's page writes in English. kavi's glossary cannot say "always this English word, never the Sanskrit": a line makes the word a technical term.

## 3. The words

- **The glossary agrees.** Of the 74 words the author's brief rules as plain English, kavi's Sanskrit glossary has 57 with the same rendering and lacks
  17: ārambaṇa, anantara, ādhipateya, gata, agata, gamyamāna, vimukti, viparyaya, kāraṇa, kārya, and seven verbs (yujyate "is fitting", upapadyate "is
  possible", vidyate "is found", prasajyate "follows", sidhyati "is established", saṃbhavati "comes to be", gamyate "is traversed").
- **One conflict:** `duḥkha`. kavi's `sanskrit.txt` has "dissatisfaction" and rules "suffering" out; the author's brief, this page and the Heart Sūtra's
  page have "suffering"; kavi's Pāḷi glossary has `dukkha: suffering`.
- **The recurring verbs are not kept apart.** kavi's lines have "tenable" for both `yujyate` (17 of 28) and `upapadyate` (21 of 54), "exists" for
  `vidyate` (24 of 78) beside `asti`, "is entailed" for `prasajyate`; the author's page has one English word for each, every time.
- Word by word (`compare/words-summary.md`): of 5,870 words lined up, kavi's line 2 has the same symbols as the author's hand-checked interlinear
  for 5,388 (91.8%); 225 have the same lemma and other symbols (a pronoun's gender in an oblique case, an active for a middle, a participle's mark); 257
  another lemma (a final changed before the next word that the lexicon does not undo: `cen`, `ced`, `tac`, `dhi`, `punā`; a compound cut wrongly:
  `vedanādi` as veda + nādin); 57 are divided otherwise, 42 of them `nâsti`, which the author's page keeps as one word. The gloss is the same for 3,925
  of the 5,613 words with the same lemma.

## 4. The sentences

Seven reviewing subagents read the two versions side by side (`reviews/`: the brief `BRIEF-2.md`, one reading file and one output a group of
chapters), with the author's construal as the standard and one rule: a line changes only where it says something other than the Sanskrit as the
author construes it, leaves a word out or adds one, does not use a ruled rendering, or is not sound English, never because the author words it
otherwise. I read every proposal against the Sanskrit (`corrections/decisions.md`).

- **195 proposals; 189 accepted as written, 4 reworded, 2 refused** (8.5: the term step writes `dharma` and `adharma` as the author's page does);
  **12 lines corrected by me** that no reviewer proposed (`upādāya` "taking up" in seven lines of chapter 25; `deva` "god" in 27.15 and 27.16; the
  title of chapter 22). **205 of the 922 lines changed** (`corrections/corrections.md`, each with the old line, the new one and the reason):
  118 for a ruled rendering, 64 for the sense, 13 for the English, 8 for words added, 2 for a word left out.
- **What kavi gets wrong, repeatedly** (the reviewers' `patterns`, by my count of the corrections):
  - the ruled verbs (§3): `yujyate` and `yukta` "tenable" everywhere, `upapadyate` "tenable" in places (30 lines had "tenable");
  - a ruled term hidden in an adverb: `svabhāvataḥ`, `svabhāvena` "intrinsically", `tattvataḥ` "not real" (20 lines);
  - `duḥkha` "dissatisfaction" (kavi's glossary; 23 lines); `anta` "extreme" inside antavat, ananta, pūrvānta, aparānta (the author: finite,
    infinite, the past, the future; 16 lines); `gata`, `agata`, `gamyamāna` as "what has been gone over" (chapters 2, 3, 7, 10 and 16; 21 lines);
    `viparyaya` "error", `anyathābhāva` "existing otherwise";
  - titles left in Sanskrit (the Śāstṛ, the Jinas, śrāvakas, pratyekabuddhas, lokanāthas, deva) where the author's page has English;
  - "There is", "There are" put before a list or a relative clause that runs into the next verse (17.4, 17.5, 17.28, 11.7);
  - a particle given a stock word: `kila` "indeed" (the author: "it is said"), `punaḥ` "again" where it is "later" or joins the sentence,
    `eva` tied to the nearest word;
  - a connective or a case form tied to the nearer clause against the author's construal (`tasmāt` 17.25, 20.24, 26.10; `yadi` 10.6, 22.2).
- **Where the reviewers found kavi's line the better** (kept as kavi has it; for the author to look at): 8.8 and 10.10 (the author's construal does not
  follow Ye's text, by the reviewers' reading), 25.14 (`nirvāṇa ubhayaṃ` as the locative `nirvāṇe` in sandhi), 24.25 (`katamaṃ` agrees with
  `duḥkhanirodhaṃ`, as the author's note grants), 21.12 (the four clauses in the order of the printed text), 12.4, 17.31 (the optative), 20.7, 23.19,
  25.15–16, 17.8, 17.10, 5.6. And one note on the page: the title of chapter 20 is `Hetuparīkṣā` there, `*Hetuphalaparīkṣā` in Ye's text.

## 5. The final version

`pages/english.md` and `pages/interlinear.md`, built with no model call by `build.sh` from this run's recorded Stage 1, Stage 2 and Stage 3 and the
corrections; written to `meobtis-en/en/mulamadhyamakakarika-ye-2011.md` and `meobtis-en/interlinear/mulamadhyamakakarika-ye-2011.md` on 2026-11-30
at 10:32 (`deliver.sh`, `delivery/`: nothing was at those paths; the files there are byte for byte the pages here; nothing committed in meobtis-en).

- **The English** is kavi's translation (Stage 3's judged lines) with the 205 corrections, in the author's house form: the 34 kept terms in backticks,
  glossed at their first occurrence in each chapter (128 first uses), every other ruled word in its plain English; `dharma` glossed as the author's page
  glosses it in that verse (phenomenon, teaching, merit, righteousness); a verse that runs on into the next keeps its colon or semicolon. In 19 lines the
  terms were placed by hand (`overrides.json`) where the English of a term occurred more often than kavi counts the term (8.2, 8.13, 10.1, 10.2, 13.3,
  16.6, 17.16, 17.30, 22.1, 22.9, 26.6).
- **The interlinear page** keeps kavi's lines 1 and 2 (line 2 the model's choice of candidate) and its glosses on line 3, of which 198 are brought to the
  same rulings (`build/gloss-rulings.md`: suffering, distortion, fitting, possible, is found, follows, comes to be, is traversed, the being gone, finite,
  infinite, taking up, thus-gone one, the Teacher, the Conquerors); line 4 is the English above.
- **Not done:** the two verses the author's page keeps from outside Ye's text (12.5\*, [23.20]) are not in the source file and so not in the pages;
  the two misprints the author's page corrects (20.5 `nirudhaṃ`, 27.13 `dṛṣtir`) stand as printed on line 1, the analysis reading the right words;
  line 2 is kavi's analysis, not the author's hand-checked one (91.8% of words agree in symbols, §3); a term after its first use in a chapter is in
  backticks but not glossed again, as the author's page does it.
