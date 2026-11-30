# Judging two translations of the Mūlamadhyamakakārikā, verse by verse

You are one of seven judges, each with a group of chapters of Nāgārjuna's *Mūlamadhyamakakārikā* (Ye Shaoyong's edition, 2011). You read Sanskrit.
Your verses follow this brief in the same file; your output file is named at the end of the brief. Read nothing else and write nothing else; run no
command.

For each verse you are given the Sanskrit (its two half-verses, separated by `|`) and two English translations, **A** and **B**, each in two lines
(separated by `/`), one line to a half-verse. The labels are drawn at random for each verse: A in one verse and A in the next need not be the same
translator. Do not try to work out who wrote which; judge each verse on its own.

In the Sanskrit a circumflex marks a vowel in which two words have met: `nâpi` is na api, `itîme` iti ime, `naîva` na eva, `nôtpadyate` na utpadyate.

## How to judge (the rubric of the person whose texts these are)

Grade each translation of each verse on three things:

1. **accuracy**: faithful to the Sanskrit, in agreement with its grammar (who does what to whom, case, number, tense, mood, negation, which clause a
   word belongs to), nothing dropped (every word, the particles too, answers to something) and nothing invented (no explanation or emphasis that
   answers to no word). Where the Sanskrit allows two construals, either is accurate; prefer neither for that alone.
2. **comprehensibility**: understood on first reading as English, natural idiomatic English; no calque, no stacked glosses, no stray Sanskrit word
   left untranslated (the terms in the house form below are not stray).
3. **conventions**: the house rules below.

A translation **passes** a verse when it passes all three. Then compare the two on each of accuracy and comprehensibility (`A`, `B` or `same`), and
say which is the better translation of the verse overall (`A`, `B` or `same`): accuracy weighs most; comprehensibility decides between two equally
accurate lines. `same` means no difference that matters, not "both are good".

## The house rules (conventions)

- Terms kept in Sanskrit, written in backticks with the English in parentheses at their first occurrence in each chapter and in backticks alone after
  that: śūnyatā (emptiness), svabhāva (intrinsic nature), parabhāva (extrinsic nature), dharma (by context: phenomenon, teaching, merit), pratītyasamutpāda
  (contingent coarising), nirvāṇa (extinguishment), saṃsāra (cycle of rebirth), tathāgata (thus-gone one), skandha (collection), dhātu (component),
  āyatana (sense base), karman (action), kleśa (defilement), saṃskṛta (constructed), asaṃskṛta (unconstructed), saṃskāra (mental construction), prapañca
  (proliferation), saṃvṛti (convention), paramārtha (ultimate), āryasatya (realisation), upādāna (fuel), prajñapti (designation), vyavahāra (convention),
  tattva (reality), dṛṣṭi (view), vijñāna (consciousness), nāmarūpa (phenomenal objects), avidyā (ignorance), tṛṣṇā (craving), bhava (existence), jāti
  (birth), jarāmaraṇa (ageing and death), duḥkha (suffering), prajñā (wisdom). A verse is not marked down for which occurrence carries the gloss: you see
  one verse at a time.
- Every other word in plain English, always the same word: pratyaya cause, hetu primary cause, ālambana / ārambaṇa objective support, anantara immediate
  antecedent, adhipati dominant cause, bhāva existent, abhāva non-existent, utpāda arising, nirodha cessation, saṃbhava coming to be, vibhava passing
  away, gati going, gantṛ goer, gamana motion, gata gone, agata not gone, gamyamāna being gone, kartṛ / kāraka agent, phala fruit, indhana firewood, agni
  fire, nitya permanent, śāśvata eternal, uccheda annihilation, antavat finite, ananta infinite, bandhana bondage, mokṣa release, viparyāsa / viparyaya
  distortion, ātman self, ārya liberated, buddha Buddha, upādāya taking up. Verbs: yujyate "is fitting", upapadyate "is possible", vidyate "is found",
  prasajyate "follows", sidhyati "is established", saṃbhavati "comes to be", gamyate "is traversed". Titles: the Bhagavān, the Teacher, the Conqueror.
- Never "enlightenment", "noble" (for ārya), "aggregate", "condition" (for pratyaya), "clinging" (for upādāna), "perception" (for saṃjñā), "element"
  (for dhātu). Australian spelling.

## Your output

One JSON file and nothing else (no code fence in it), a list with one entry for every verse of your file, in order:

```
[{"verse": "1.1",
  "A": {"accuracy": "pass", "comprehensibility": "pass", "conventions": "pass", "fault": ""},
  "B": {"accuracy": "fail", "comprehensibility": "pass", "conventions": "pass", "fault": "what is wrong, in one sentence"},
  "accuracy": "A", "comprehensibility": "same", "overall": "A",
  "why": "one sentence: what makes the difference, or 'no difference that matters'"}]
```

- `fault` is empty when all three pass; otherwise one sentence naming the word of the Sanskrit or the English that fails.
- Be strict and even-handed: the same fault counts the same in A and in B.
- Work through every verse of your file; do not stop early and do not ask questions.

Your output file: `/Users/christie/Repositories/Pali/kavi/docs/eval/mulamadhyamakakarika-ye-2011-claude/2026-11-25/final/judge/judge-7.json`


---

# Your verses

## Chapter 25

### 25.1
Sanskrit: yadi śūnyam idaṃ sarvam udayo nâsti na vyayaḥ | prahāṇād vā nirodhād vā kasya nirvāṇam iṣyate
A: If all this is empty, there is no rising and no falling; / through the giving up or the cessation of what is `nirvāṇa` (extinguishment) maintained?
B: If all this is empty, there is no arising and no passing away; / through abandoning or through cessation of what is `nirvāṇa` (extinguishment) accepted?

### 25.2
Sanskrit: yady aśūnyam idaṃ sarvam udayo nâsti na vyayaḥ | prahāṇād vā nirodhād vā kasya nirvāṇam iṣyate
A: If all this is not empty, there is no arising and no passing away; / through abandoning or through cessation of what is `nirvāṇa` accepted?
B: If all this is not empty, there is no rising and no falling; / through the giving up or the cessation of what is `nirvāṇa` maintained?

### 25.3
Sanskrit: aprahīṇam asaṃprāptam anucchinnam aśāśvatam | aniruddham anutpannam etan nirvāṇam ucyate
A: Not abandoned, not attained, not annihilated, not eternal, / not ceased, not arisen: this is called `nirvāṇa`.
B: Not given up, not attained, not annihilated, not eternal, / unceased, unarisen: this is called `nirvāṇa`.

### 25.4
Sanskrit: bhāvas tāvan na nirvāṇaṃ jarāmaraṇalakṣaṇam | prasajyetâsti bhāvo hi na jarāmaraṇaṃ vinā
A: To begin with, `nirvāṇa` is not an existent; it would follow that it has the characteristic of `jarāmaraṇa` (ageing and death), / for there is no existent without `jarāmaraṇa`.
B: To begin with, `nirvāṇa` is not an existent: having `jarāmaraṇa` (ageing and death) as its characteristic would follow; / for there is no existent without `jarāmaraṇa`.

### 25.5
Sanskrit: bhāvaś ca yadi nirvāṇaṃ nirvāṇaṃ saṃskṛtaṃ bhavet | nâsaṃskṛto vidyate hi bhāvaḥ kvacana kaścana
A: And if `nirvāṇa` were an existent, `nirvāṇa` would be `saṃskṛta` (constructed); / for no `asaṃskṛta` (unconstructed) existent whatsoever is found anywhere.
B: And if `nirvāṇa` were an existent, `nirvāṇa` would be `saṃskṛta` (constructed), / for no `asaṃskṛta` (unconstructed) existent whatever is found anywhere.

### 25.6
Sanskrit: bhāvaś ca yadi nirvāṇam anupādāya tat katham | nirvāṇaṃ nânupādāya kaścid bhāvo hi vidyate
A: And if `nirvāṇa` were an existent, how would that `nirvāṇa` be without taking up? / For no existent whatever is found without taking up.
B: And if `nirvāṇa` were an existent, how could that `nirvāṇa` be without taking up? / For no existent at all is found without taking up.

### 25.7
Sanskrit: bhāvo yadi na nirvāṇam abhāvaḥ kiṃ bhaviṣyati | nirvāṇaṃ yatra bhāvo na nâbhāvas tatra vidyate
A: If `nirvāṇa` is not an existent, will `nirvāṇa` be a non-existent? / Where there is no existent, no non-existent is found.
B: If `nirvāṇa` is not an existent, will `nirvāṇa` be a non-existent? / Where there is no existent, there no non-existent is found.

### 25.8
Sanskrit: yady abhāvaś ca nirvāṇam anupādāya tat katham | nirvāṇaṃ na hy abhāvo ’sti yo ’nupādāya vidyate
A: And if `nirvāṇa` is a non-existent, how would that `nirvāṇa` be without taking up? / For there is no non-existent that is found without taking up.
B: And if `nirvāṇa` were a non-existent, how could that `nirvāṇa` be without taking up? / For there is no non-existent that is found without taking up.

### 25.9
Sanskrit: ya ājavaṃjavībhāva upādāya pratītya vā | so ’pratītyânupādāya nirvāṇam upadiśyate
A: Whatever state of moving to and fro there is, taking up or depending, / that, not depending and not taking up, is taught to be `nirvāṇa`.
B: The state of coming and going, which takes up or is contingent: / that, when not contingent and not taking up, is taught as `nirvāṇa`.

### 25.10
Sanskrit: prahāṇaṃ câbravīc chāstā bhavasya vibhavasya ca | tasmān na bhāvo nâbhāvo nirvāṇam iti yujyate
A: And the Teacher spoke of the abandoning of `bhava` (existence) and of passing away; / therefore it is fitting that `nirvāṇa` is not an existent and not a non-existent.
B: And the Teacher spoke of the giving up of `bhava` (existence) and of passing away; / therefore it is fitting that `nirvāṇa` is neither an existent nor a non-existent.

### 25.11
Sanskrit: bhaved abhāvo bhāvaś ca nirvāṇam ubhayaṃ yadi | bhaved abhāvo bhāvaś ca mokṣas tac ca na yujyate
A: If `nirvāṇa` were both, a non-existent and an existent, / release would be a non-existent and an existent, and that is not fitting.
B: If `nirvāṇa` were both a non-existent and an existent, / release would be a non-existent and an existent, and that is not fitting.

### 25.12
Sanskrit: bhaved abhāvo bhāvaś ca nirvāṇam ubhayaṃ yadi | nânupādāya nirvāṇam upādāyôbhayaṃ hi tat
A: If `nirvāṇa` were both a non-existent and an existent, / `nirvāṇa` would not be without taking up, for both of those take up.
B: If `nirvāṇa` were both, a non-existent and an existent, / `nirvāṇa` would not be without taking up; for both of those take up.

### 25.13
Sanskrit: bhaved abhāvo bhāvaś ca nirvāṇam ubhayaṃ katham | asaṃskṛtaṃ hi nirvāṇaṃ bhāvābhāvau ca saṃskṛtau
A: How could `nirvāṇa` be both a non-existent and an existent? / For `nirvāṇa` is `asaṃskṛta`, and the existent and the non-existent are `saṃskṛta`.
B: How could `nirvāṇa` be both, a non-existent and an existent? / For `nirvāṇa` is `asaṃskṛta`, and the existent and the non-existent are `saṃskṛta`.

### 25.14
Sanskrit: bhaved abhāvo bhāvaś ca nirvāṇa ubhayaṃ katham | tayor abhāvo hy ekatra prakāśatamasor iva
A: How could there be both a non-existent and an existent in `nirvāṇa`? / For the two are non-existent in one place, like light and darkness.
B: How could `nirvāṇa` be both, a non-existent and an existent? / For the non-existence of those two in one place is like that of light and darkness.

### 25.15
Sanskrit: naîvâbhāvo naîva bhāvo nirvāṇam iti yâñjanā | abhāve caîva bhāve ca sā siddhe sati sidhyati
A: The manifestation that `nirvāṇa` is neither a non-existent at all nor an existent at all / is established only when the non-existent and the existent are established.
B: The making clear that `nirvāṇa` is neither a non-existent nor an existent, / that is established only when a non-existent and an existent are both established.

### 25.16
Sanskrit: naîvâbhāvo naîva bhāvo nirvāṇaṃ yadi vidyate | naîvâbhāvo naîva bhāva iti kena tad ajyate
A: If `nirvāṇa`, neither a non-existent nor an existent, is found, / by what is that "neither a non-existent nor an existent" made clear?
B: If `nirvāṇa` is found as neither a non-existent at all nor an existent at all, / by what is that 'neither a non-existent at all nor an existent at all' made manifest?

### 25.17
Sanskrit: paraṃ nirodhād bhagavān bhavatîty eva nâjyate | na bhavaty ubhayaṃ cêti nôbhayaṃ cêti nâjyate
A: It is not made clear at all that the Bhagavān exists after cessation; / nor is "he does not exist", nor "both", nor "not both" made clear.
B: It is not made manifest at all that after cessation the Bhagavān exists; / it is not made manifest that he does not exist, or both, or neither.

### 25.18
Sanskrit: tiṣṭhamāno ’pi bhagavān bhavatîty eva nâjyate | na bhavaty ubhayaṃ cêti nôbhayaṃ cêti nâjyate
A: Even while he endures, it is not made manifest at all that the Bhagavān exists; / it is not made manifest that he does not exist, or both, or neither.
B: Even while the Bhagavān remains, it is not made clear at all that he exists; / nor is "he does not exist", nor "both", nor "not both" made clear.

### 25.19
Sanskrit: na saṃsārasya nirvāṇāt kiṃcid asti viśeṣaṇam | na nirvāṇasya saṃsārāt kiṃcid asti viśeṣaṇam
A: There is no distinction at all of `saṃsāra` (cycle of rebirth) from `nirvāṇa`; / there is no distinction at all of `nirvāṇa` from `saṃsāra`.
B: There is nothing whatever that distinguishes `saṃsāra` (cycle of rebirth) from `nirvāṇa`; / there is nothing whatever that distinguishes `nirvāṇa` from `saṃsāra`.

### 25.20
Sanskrit: nirvāṇasya ca yā koṭiḥ koṭiḥ saṃsaraṇasya ca | na tayor antaraṃ kiṃcit susūkṣmam api vidyate
A: And what is the limit of `nirvāṇa` and the limit of cycling through rebirth, / between those two no difference at all, not even a very subtle one, is found.
B: And the limit of `nirvāṇa` and the limit of wandering on: / no difference whatever, not even the most subtle, is found between the two.

### 25.21
Sanskrit: paraṃ nirodhād antādyāḥ śāśvatādyāś ca dṛṣṭayaḥ | nirvāṇam aparāntaṃ ca pūrvāntaṃ ca samāśritāḥ
A: The `dṛṣṭis` (views) about what is after cessation, about the finite and so on, and about the eternal and so on, / rely on `nirvāṇa`, on the future and on the past.
B: The `dṛṣṭis` (views) "after cessation", "finite" and so on, and "eternal" and so on, / rest upon `nirvāṇa`, upon the future and upon the past.

### 25.22
Sanskrit: śūnyeṣu sarvadharmeṣu kim anantaṃ kim antavat | kim anantaṃ cântavac ca nânantaṃ nântavac ca kim
A: When all `dharmas` (phenomena) are empty, what is infinite, what is finite, / what is both infinite and finite, and what is neither infinite nor finite?
B: When all `dharmas` (phenomena) are empty, what is infinite? What is finite? / What is both infinite and finite? And what is neither infinite nor finite?

### 25.23
Sanskrit: kiṃ tad eva kim anyat kiṃ śāśvataṃ kim aśāśvatam | aśāśvataṃ śāśvataṃ ca kiṃ vā nôbhayam apy atha
A: What is that very thing? What is other? What is eternal? What is not eternal? / What is both not eternal and eternal? Or again, what is neither of the two?
B: What is just that, what is other, what is eternal, what is not eternal, / what is both not eternal and eternal, or what, then, is not both?

### 25.24
Sanskrit: sarvopalambhopaśamaḥ prapañcopaśamaḥ śivaḥ | na kvacit kasyacit kaścid dharmo buddhena deśitaḥ
A: The calming of all apprehension, the calming of `prapañca` (proliferation), is auspicious; / no `dharma` whatever was taught by the Buddha anywhere to anyone.
B: The quieting of all apprehension, the auspicious quieting of `prapañca` (proliferation): / no `dharma` was taught by the Buddha anywhere to anyone.
