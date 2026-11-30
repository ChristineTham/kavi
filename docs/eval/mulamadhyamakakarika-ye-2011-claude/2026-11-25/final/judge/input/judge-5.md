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

Your output file: `/Users/christie/Repositories/Pali/kavi/docs/eval/mulamadhyamakakarika-ye-2011-claude/2026-11-25/final/judge/judge-5.json`


---

# Your verses

## Chapter 21

### 21.1
Sanskrit: vinā vā saha vā nâsti vibhavaḥ saṃbhavena vai | vinā vā saha vā nâsti saṃbhavo vibhavena vai
A: Whether without or together with coming to be, there is indeed no passing away; / whether without or together with passing away, there is indeed no coming to be.
B: There is truly no passing away either without or together with coming to be; / there is truly no coming to be either without or together with passing away.

### 21.2
Sanskrit: bhaviṣyati kathaṃ nāma vibhavaḥ saṃbhavaṃ vinā | vinaîva janma maraṇaṃ vibhavo nôdbhavaṃ vinā
A: How indeed will passing away be without coming to be? / Death without birth indeed; passing away is not without origination.
B: How indeed will there be passing away without coming to be? / That would be death without any birth at all; there is no passing away without emergence.

### 21.3
Sanskrit: saṃbhavenaîva vibhavaḥ kathaṃ saha bhaviṣyati | na janma maraṇaṃ caîva tulyakālaṃ hi vidyate
A: How will passing away be together with coming to be itself? / For birth and death are not found at the same time.
B: How will passing away exist together with coming to be itself? / For birth and death are indeed not found at the same time.

### 21.4
Sanskrit: bhaviṣyati kathaṃ nāma saṃbhavo vibhavaṃ vinā | anityatā hi bhāveṣu na kadācin na vidyate
A: How indeed will there be coming to be without passing away? / For impermanence is never not found in existents.
B: How indeed will coming to be be without passing away? / For impermanence is at no time not found in existents.

### 21.5
Sanskrit: saṃbhavo vibhavenaîva kathaṃ saha bhaviṣyati | na janma maraṇaṃ caîva tulyakālaṃ hi vidyate
A: How will coming to be be together with passing away itself? / For birth and death are not found at the same time.
B: How will coming to be exist together with passing away itself? / For birth and death are indeed not found at the same time.

### 21.6
Sanskrit: sahânyonyena vā siddhir vinânyonyena vā yayoḥ | na vidyate tayoḥ siddhiḥ kathaṃ nu khalu vidyate
A: The two whose establishment is found neither together with each other nor without each other: / how, indeed, is the establishment of those two found?
B: Those two whose establishment, whether together with each other or without each other, / is not found: how then indeed is the establishment of those two found?

### 21.7
Sanskrit: kṣayasya saṃbhavo nâsti nâkṣayasyâsti saṃbhavaḥ | kṣayasya vibhavo nâsti vibhavo nâkṣayasya ca
A: There is no coming to be of what decays; there is no coming to be of what does not decay; / there is no passing away of what decays, and no passing away of what does not decay.
B: There is no coming to be of what is exhausted; there is no coming to be of what is not exhausted; / there is no passing away of what is exhausted, nor passing away of what is not exhausted.

### 21.8
Sanskrit: saṃbhavaṃ vibhavaṃ caîva vinā bhāvo na vidyate | saṃbhavo vibhavaś caîva vinā bhāvān na vidyate
A: An existent is not found without coming to be and passing away; / coming to be and passing away are not found without an existent.
B: Without coming to be and indeed passing away, an existent is not found; / without an existent, coming to be and indeed passing away are not found.

### 21.9
Sanskrit: saṃbhavo vibhavaś caîva na śūnyasyôpapadyate | saṃbhavo vibhavaś caîva nâśūnyasyôpapadyate
A: Coming to be and passing away are not possible of what is empty; / coming to be and passing away are not possible of what is not empty.
B: Coming to be and indeed passing away are not possible for what is empty; / coming to be and indeed passing away are not possible for what is not empty.

### 21.10
Sanskrit: saṃbhavo vibhavaś caîva naîka ity upapadyate | saṃbhavo vibhavaś caîva na nānêty upapadyate
A: That coming to be and passing away are one is not possible; / that coming to be and passing away are different is not possible.
B: It is not possible that coming to be and indeed passing away are one; / it is not possible that coming to be and indeed passing away are different.

### 21.11
Sanskrit: dṛśyate saṃbhavaś caîva vibhavaś cêti te bhavet | dṛśyate saṃbhavaś caîva mohād vibhava eva ca
A: It may occur to you that coming to be and passing away are indeed seen; / coming to be and indeed passing away are seen out of delusion.
B: "Coming to be is seen as well, and passing away"—that might be yours; / coming to be is seen, and passing away as well, from delusion.

### 21.12
Sanskrit: na bhāvāj jāyate bhāvo ’bhāvo bhāvān na jāyate | nâbhāvāj jāyate bhāvo ’bhāvo ’bhāvān na jāyate
A: An existent is not born from an existent; a non-existent is not born from an existent; / an existent is not born from a non-existent; a non-existent is not born from a non-existent.
B: An existent is not born from an existent; an existent is not born from a non-existent; / a non-existent is not born from a non-existent; a non-existent is not born from an existent.

### 21.13
Sanskrit: na svato jāyate bhāvaḥ parato naîva jāyate | na svataḥ parataś caîva jāyate jāyate kutaḥ
A: An existent is not born from itself, nor is it born from another; / it is not born from itself and another: from where is it born?
B: An existent is not born from itself; it is not born from another at all; / it is indeed not born from itself and another; whence is it born?

### 21.14
Sanskrit: bhāvam abhyupapannasya śāśvatocchedadarśanam | prasajyate sa bhāvo hi nityo ’nityo ’pi vā bhavet
A: For one who has accepted an existent, the view of the eternal and of annihilation / follows, for that existent would be either permanent or impermanent.
B: For one who has accepted an existent, the view of the eternal and of annihilation / follows; for that existent would be either permanent or impermanent.

### 21.15
Sanskrit: bhāvam abhyupapannasya naîvôcchedo na śāśvatam | udayavyayasaṃtānaḥ phalahetvor bhavaḥ sa hi
A: For one who has accepted an existent, there is neither annihilation nor the eternal; / for that `bhava` (existence) is the continuum of appearance and disappearance of fruit and primary cause.
B: For one who has accepted an existent there is neither annihilation at all nor the eternal, / for that `bhava` (existence) is the continuum of the rising and falling of fruit and primary cause.

### 21.16
Sanskrit: udayavyayasaṃtānaḥ phalahetvor bhavaḥ sa cet | vyayasyâpunarutpatter hetūcchedaḥ prasajyate
A: If that `bhava` is the continuum of the rising and falling of fruit and primary cause, / then, since what has fallen does not arise again, the annihilation of the primary cause follows.
B: If that `bhava` is the continuum of appearance and disappearance of fruit and primary cause, / since there is no arising again of what has disappeared, annihilation of the primary cause follows.

### 21.17
Sanskrit: sadbhāvasya svabhāvena nâsadbhāvaś ca yujyate | nirvāṇakāle côcchedaḥ praśamād bhavasaṃtateḥ
A: And of what really exists by `svabhāva` (intrinsic nature), non-existence is not fitting; / and at the time of `nirvāṇa` (extinguishment) there is annihilation, from the quieting of the continuity of `bhava`.
B: And for what is a real existent by `svabhāva` (intrinsic nature), not being a real existent is not fitting; / and at the time of `nirvāṇa` (extinguishment) there is annihilation, through the calming of the continuity of `bhava`.

### 21.18
Sanskrit: carame na niruddhe ca prathamo yujyate bhavaḥ | carame nâniruddhe ca prathamo yujyate bhavaḥ
A: And when the last has ceased, the first `bhava` is not fitting; / and when the last has not ceased, the first `bhava` is not fitting.
B: When the last one has ceased, a first `bhava` is not fitting; / and when the last one has not ceased, a first `bhava` is not fitting.

### 21.19
Sanskrit: nirudhyamāne carame prathamo yadi jāyate | nirudhyamāna ekaḥ syāj jāyamāno ’paro bhavet
A: If the first is born while the last is ceasing, / the one ceasing would be one and the one being born would be another.
B: If, while the last is ceasing, the first is born, / the one ceasing would be one and the one being born would be another.

### 21.20
Sanskrit: na cen nirudhyamānaś ca jāyamānaś ca vidyate | sārdhaṃ ca mriyate yeṣu teṣu skandheṣu jāyate
A: If the one ceasing and the one being born are not found together, / then one is born in those same `skandhas` (collections) in which one dies.
B: If both the one ceasing and the one being born are not found / together, then one is born in those `skandhas` (collections) in which one dies.

### 21.21
Sanskrit: evaṃ triṣv api kāleṣu na yuktā bhavasaṃtatiḥ | yā nâsti triṣu kāleṣu kutaḥ sā bhavasaṃtatiḥ
A: Thus the continuity of `bhava` is not fitting in any of the three times; / how is that which does not exist in the three times a continuity of `bhava`?
B: Thus in all three times the continuity of `bhava` is not fitting; / that which does not exist in the three times, whence is it a continuity of `bhava`?

## Chapter 22

### 22.1
Sanskrit: skandhā na nânyaḥ skandhebhyo nâsmin skandhā na teṣu saḥ | tathāgataḥ skandhavān na katamo nu tathāgataḥ
A: He is not the `skandhas` (collections), nor other than the `skandhas`; the `skandhas` are not in him, nor he in them; / the `tathāgata` (thus-gone one) does not possess the `skandhas`. Which, then, is the `tathāgata`?
B: Not the `skandhas` (collections), not other than the `skandhas`; the `skandhas` are not in him, he is not in them; / the `tathāgata` (thus-gone one) does not possess the `skandhas`; which one, then, is the `tathāgata`?

### 22.2
Sanskrit: buddhaḥ skandhān upādāya yadi nâsti svabhāvataḥ | svabhāvataś ca yo nâsti kutaḥ sa parabhāvataḥ
A: If the Buddha, taking up the `skandhas`, does not exist by way of `svabhāva` (intrinsic nature), / and he who does not exist by way of `svabhāva`, whence is he by way of `parabhāva` (extrinsic nature)?
B: If the Buddha, taking up the `skandhas`, does not exist by intrinsic nature, / and how can one who does not exist by intrinsic nature exist by `parabhāva` (extrinsic nature)?

### 22.3
Sanskrit: pratītya parabhāvaṃ yaḥ sa nâtmêty upapadyate | yaś cânātmā sa ca kathaṃ bhaviṣyati tathāgataḥ
A: It is possible that one who is contingent on `parabhāva` is not a self; / and how will one who is not-self be a `tathāgata`?
B: Whoever is dependent on `parabhāva`, 'he is not a self' is possible; / and whoever is not-self, how will he be the `tathāgata`?

### 22.4
Sanskrit: yadi nâsti svabhāvaś ca parabhāvaḥ kathaṃ bhavet | svabhāvaparabhāvābhyām ṛte kaḥ sa tathāgataḥ
A: And if there is no `svabhāva`, how could there be `parabhāva`? / Apart from `svabhāva` and `parabhāva`, who is that `tathāgata`?
B: And if there is no `svabhāva` (intrinsic nature), how could there be `parabhāva`? / Without `svabhāva` and `parabhāva`, who is that `tathāgata`?

### 22.5
Sanskrit: skandhān yady anupādāya bhavet kaścit tathāgataḥ | sa idānīm upādadyād upādāya tato bhavet
A: If there were some `tathāgata` without taking up the `skandhas`, / he would now take them up, and then he would exist by taking them up.
B: If, not taking up the `skandhas`, there could be some `tathāgata`, / he would now take them up; having taken them up, he would then exist.

### 22.6
Sanskrit: skandhāṃś câpy anupādāya nâsti kaścit tathāgataḥ | yaś ca nâsty anupādāya sa upādāsyate katham
A: And there is no `tathāgata` whatever without taking up the `skandhas`; / and how will one who does not exist without taking them up take them up?
B: And also, not taking up the `skandhas`, there is not any `tathāgata`; / and he who, not taking up, does not exist, how will he take up?

### 22.7
Sanskrit: na bhavaty anupādattam upādānaṃ ca kiṃcana | na câsti nirupādānaḥ kathaṃcana tathāgataḥ
A: And there is no `upādāna` (fuel) whatever that has not been taken up, / and there is in no way a `tathāgata` without `upādāna`.
B: And there is no `upādāna` (fuel) whatsoever that is not taken up; / and there is in no way a `tathāgata` without `upādāna`.

### 22.8
Sanskrit: tattvānyatvena yo nâsti mṛgyamāṇaś ca pañcadhā | upādānena sa kathaṃ prajñapyeta tathāgataḥ
A: He who, being sought in five ways, does not exist by way of identity or otherness, / how would that `tathāgata` be designated by means of `upādāna`?
B: One who, sought in five ways, does not exist as the same or as other: / how could that `tathāgata` be designated by `upādāna`?

### 22.9
Sanskrit: yad apîdam upādānaṃ tat svabhāvān na vidyate | svabhāvataś ca yan nâsti kutas tat parabhāvataḥ
A: This `upādāna` too is not found by `svabhāva`; / and how can what does not exist by `svabhāva` exist by `parabhāva`?
B: Also whatever this `upādāna` is, that is not found by way of `svabhāva`; / and what does not exist by way of `svabhāva`, whence is that by way of `parabhāva`?

### 22.10
Sanskrit: evaṃ śūnyam upādānam upādātā ca sarvaśaḥ | prajñapyeta ca śūnyena kathaṃ śūnyas tathāgataḥ
A: Thus `upādāna` and the taker of fuel are empty in every respect; / and how could an empty `tathāgata` be designated by what is empty?
B: Thus the `upādāna` and the taker of fuel are empty in every way; / and how would an empty `tathāgata` be designated by what is empty?

### 22.11
Sanskrit: śūnyam ity apy avaktavyam aśūnyam iti vā bhavet | ubhayaṃ nôbhayaṃ cêti prajñaptyarthaṃ tu kathyate
A: "Empty" also is not to be said, or "not empty" would be [so], / "both" and "not both"; but it is said for the sake of `prajñapti` (designation).
B: Even 'empty' is not to be said, nor would 'not empty' be, / nor 'both', nor 'neither'; but it is said for the purpose of `prajñapti` (designation).

### 22.12
Sanskrit: śāśvatāśāśvatādy atra kutaḥ śānte catuṣṭayam | antānantādi câpy atra kutaḥ śānte catuṣṭayam
A: Whence the four, the eternal, the non-eternal and so on, here in the calm one? / And whence the four, the finite, the infinite and so on, here in the calm one?
B: Whence here, in one at peace, the tetrad eternal, not eternal and so on? / And also whence here, in one at peace, the tetrad finite, infinite and so on?

### 22.13
Sanskrit: ghanagrāho gṛhītas tu yenâstîti tathāgataḥ | nâstîti vā vikalpayan sa nirvṛtasya vikalpayet
A: But he by whom a firm grasp has been grasped that the `tathāgata` exists, / or conceiving that he does not exist, he would imagine [it] of the extinguished one.
B: But one who holds the dense grasp that the `tathāgata` exists, / or who imagines that he does not exist, would imagine it of one who is extinguished.

### 22.14
Sanskrit: svabhāvataś ca śūnye ’smiṃś cintā naîvôpapadyate | paraṃ nirodhād bhavati buddho na bhavatîti vā
A: And when he is empty by intrinsic nature, the thought is not possible at all / that after cessation the Buddha exists or does not exist.
B: And with regard to this one, empty by way of `svabhāva`, the thought is not possible at all / that after cessation the Buddha exists, or does not exist.

### 22.15
Sanskrit: prapañcayanti ye buddhaṃ prapañcātītam avyayam | te prapañcahatāḥ sarve na paśyanti tathāgatam
A: Those who proliferate about the Buddha, who is beyond `prapañca` (proliferation) and imperishable, / all of them, struck down by `prapañca`, do not see the `tathāgata`.
B: Those who make `prapañca` (proliferation) of the Buddha, who is beyond `prapañca` and imperishable, / all those, struck down by `prapañca`, do not see the `tathāgata`.

### 22.16
Sanskrit: tathāgato yatsvabhāvas tatsvabhāvam idaṃ jagat | tathāgato niḥsvabhāvo niḥsvabhāvam idaṃ jagat
A: Whatever `svabhāva` the `tathāgata` has, that `svabhāva` this world has; / the `tathāgata` is without `svabhāva`; this world is without `svabhāva`.
B: Whatever `svabhāva` the `tathāgata` has, that `svabhāva` this world has; / the `tathāgata` is without `svabhāva`; this world is without `svabhāva`.

## Chapter 23

### 23.1
Sanskrit: saṃkalpaprabhavo rāgo dveṣo mohaś ca kathyate | śubhāśubhaviparyāsān saṃbhavanti pratītya hi
A: Passion, hatred and delusion are said to have conception as their source; / for they come to be depending on the distortions of the pleasant and the unpleasant.
B: Passion, hatred and delusion are said to spring from thought, / for they come to be contingent on the distortions of the attractive and the unattractive.

### 23.2
Sanskrit: śubhāśubhaviparyāsān saṃbhavanti pratītya ye | te svabhāvān na vidyante tasmāt kleśā na tattvataḥ
A: Those that come to be contingent on the distortions of the attractive and the unattractive / are not found by `svabhāva` (intrinsic nature); therefore the `kleśas` (defilements) do not exist in reality.
B: Those which come to be depending on the distortions of the pleasant and the unpleasant, / they are not found by way of `svabhāva` (intrinsic nature); therefore the `kleśas` (defilements) are not in `tattva` (reality).

### 23.3
Sanskrit: ātmano ’stitvanāstitve na kathaṃcic ca sidhyataḥ | taṃ vinâstitvanāstitve kleśānāṃ sidhyataḥ katham
A: And the existence and non-existence of the self are not established in any way; / without it, how are the existence and non-existence of the `kleśas` established?
B: And the existence and non-existence of the self are not established in any way; / without that, how are the existence and non-existence of the `kleśas` established?

### 23.4
Sanskrit: kasyacid dhi bhavantîme kleśāḥ sa ca na sidhyati | kaścid āho vinā kaṃcit santi kleśā na kasyacit
A: For these `kleśas` belong to someone, and that someone is not established; / is there someone, or, without anyone, do the `kleśas` exist as no one's?
B: For these `kleśas` are someone's, and that one is not established; / is there someone? Without anyone, do the `kleśas` exist, belonging to no one?

### 23.5
Sanskrit: svakāyadṛṣṭivat kleśāḥ kliṣṭe santi na pañcadhā | svakāyadṛṣṭivat kliṣṭaṃ kleśeṣv api na pañcadhā
A: As with the `dṛṣṭi` (view) of one's own body, the `kleśas` are not in the defiled in the five ways; / as with the `dṛṣṭi` of one's own body, the defiled too is not in the `kleśas` in the five ways.
B: Like the `dṛṣṭi` (view) of one's own body, the `kleśas` do not exist in the defiled one in five ways; / like the `dṛṣṭi` of one's own body, the defiled one too does not exist in the `kleśas` in five ways.

### 23.6
Sanskrit: svabhāvato na vidyante śubhāśubhaviparyayāḥ | pratītya katamān kleśāḥ śubhāśubhaviparyayān
A: The distortions of the attractive and the unattractive are not found by `svabhāva`; / contingent on which distortions of the attractive and the unattractive are the `kleśas`?
B: The distortions of the pleasant and the unpleasant are not found by way of `svabhāva`; / depending on which distortions of the pleasant and the unpleasant are the `kleśas`?

### 23.7
Sanskrit: rūpaśabdarasasparśā gandhā dharmāś ca ṣaḍvidham | vastu rāgasya doṣasya mohasya ca vikalpyate
A: Forms, sounds, tastes, tangibles, smells and `dharmas` (phenomena): the sixfold / object of passion, of hatred and of delusion is conceived.
B: Forms, sounds, tastes, tangibles, smells and `dharmas` (phenomena) are imagined as the sixfold / object of passion, of hatred and of delusion.

### 23.8
Sanskrit: rūpaśabdarasasparśā gandhā dharmāś ca kevalāḥ | gandharvanagarākārā marīcisvapnasaṃnibhāḥ
A: Forms, sounds, tastes, tangibles, smells and `dharmas` are merely / of the form of a city of gandharvas, and resemble a mirage and a dream.
B: Mere forms, sounds, tastes, tangibles, smells and `dharmas` / have the appearance of a city of the gandharvas, resembling a mirage and a dream.

### 23.9
Sanskrit: aśubhaṃ vā śubhaṃ vâpi kutas teṣu bhaviṣyati | māyāpuruṣakalpeṣu pratibimbasameṣu ca
A: Whence will either the unpleasant or even the pleasant be in those / which resemble illusory persons and are equal to reflections?
B: Whence will there be either the unattractive or the attractive in them, / which are like a man made by illusion and the same as a reflection?

### 23.10
Sanskrit: anapekṣya śubhaṃ nâsty aśubhaṃ prajñapayemahi | yat pratītya śubhaṃ tasmāc chubhaṃ naîvôpapadyate
A: The unattractive, contingent on which we would designate the attractive, does not exist without depending on the attractive; / therefore the attractive is not possible at all.
B: Independently of the pleasant there is no unpleasant; we would designate / the pleasant depending on it; therefore the pleasant is not possible at all.

### 23.11
Sanskrit: anapekṣyâśubhaṃ nâsti śubhaṃ prajñapayemahi | yat pratītyâśubhaṃ tasmād aśubhaṃ naîva vidyate
A: Independently of the unpleasant there is no pleasant; we would designate / the unpleasant depending on it; therefore the unpleasant is not found at all.
B: The attractive, contingent on which we would designate the unattractive, does not exist without depending on the unattractive; / therefore the unattractive is not found at all.

### 23.12
Sanskrit: avidyamāne ca śubhe kuto rāgo bhaviṣyati | aśubhe ’vidyamāne ca kuto dveṣo bhaviṣyati
A: And when the pleasant is not found, whence will passion be? / And when the unpleasant is not found, whence will hatred be?
B: And when the attractive is not found, whence will there be passion? / And when the unattractive is not found, whence will there be hatred?

### 23.13
Sanskrit: anitye nityam ity evaṃ yadi grāho viparyayaḥ | nânityaṃ vidyate śūnye kuto grāho viparyayaḥ
A: If the grasp "permanent" in regard to the impermanent is thus a distortion, / the impermanent is not found in what is empty; whence is the grasp a distortion?
B: If the grasp 'permanent' in regard to the impermanent is thus a distortion, / then, as the impermanent is not found in what is empty, whence a grasp that is a distortion?

### 23.14
Sanskrit: anitye nityam ity evaṃ yadi grāho viparyayaḥ | anityam ity api grāhaḥ śūnye kiṃ na viparyayaḥ
A: If the grasp 'permanent' in regard to the impermanent is thus a distortion, / why is the grasp 'impermanent' in regard to what is empty not a distortion too?
B: If the grasp "permanent" in regard to the impermanent is thus a distortion, / why is the grasp "impermanent" in what is empty not a distortion too?

### 23.15
Sanskrit: yena gṛhṇāti yo grāho grahītā yac ca gṛhyate | upaśāntāni sarvāṇi tasmād grāho na vidyate
A: That by which one grasps, the grasp, the grasper and what is grasped: / all are calmed; therefore a grasp is not found.
B: That by which one grasps, the grasping, the grasper and what is grasped / are all calmed; therefore grasping is not found.

### 23.16
Sanskrit: avidyamāne grāhe ca mithyā vā samyag eva vā | bhaved viparyayaḥ kasya bhavet kasyâviparyayaḥ
A: And when a grasp is not found, whether wrong or indeed right, / whose would be the distortion, whose would be the non-distortion?
B: And when grasping, whether wrong or indeed right, is not found, / whose would distortion be, and whose would non-distortion be?

### 23.17
Sanskrit: na câpi viparītasya saṃbhavanti viparyayāḥ | na câpy aviparītasya saṃbhavanti viparyayāḥ
A: And neither do distortions come to be for one who is distorted, / nor do distortions come to be for one who is not distorted.
B: And distortions do not come to be even for one who is distorted; / and distortions do not come to be even for one who is not distorted.

### 23.18
Sanskrit: na viparyasyamānasya saṃbhavanti viparyayāḥ | vimṛśasva svayaṃ kasya saṃbhavanti viparyayāḥ
A: Distortions do not come to be for one who is being distorted; / consider for yourself: for whom do distortions come to be?
B: Distortions do not come to be for one who is being distorted. / Consider for yourself: for whom do distortions come to be?

### 23.19
Sanskrit: anutpannāḥ kathaṃ nāma bhaviṣyanti viparyayāḥ | viparyayeṣv ajāteṣu viparyayagataḥ kutaḥ
A: How indeed will distortions that have not arisen come to be? / When distortions are unborn, whence one gone into distortion?
B: How indeed will unarisen distortions exist? / When distortions are unborn, whence one who has fallen into distortion?

### 23.20
Sanskrit: ātmā ca śuci nityaṃ ca sukhaṃ ca yadi vidyate | ātmā ca śuci nityaṃ ca sukhaṃ ca na viparyayāḥ
A: If the self, and the pure, and the permanent, and happiness are found, / the self, and the pure, and the permanent, and happiness are not distortions.
B: If self, the pure, the permanent and happiness are found, / then self, the pure, the permanent and happiness are not distortions.

### 23.21
Sanskrit: nâtmā ca śuci nityaṃ ca sukhaṃ ca yadi vidyate | anātmā ’śucy anityaṃ ca naîva duḥkhaṃ ca vidyate
A: If the self, and the pure, and the permanent, and happiness are not found, / not-self, the impure and the impermanent, and `duḥkha` (suffering), are not found at all.
B: If self, the pure, the permanent and happiness are not found, / then not-self, the impure, the impermanent and `duḥkha` (suffering) are not found at all.

### 23.22
Sanskrit: evaṃ nirudhyate ’vidyā viparyayanirodhanāt | avidyāyāṃ niruddhāyāṃ saṃskārādyaṃ nirudhyate
A: Thus `avidyā` (ignorance) ceases through the cessation of distortion; / when `avidyā` has ceased, what begins with the `saṃskāras` (mental constructions) ceases.
B: Thus `avidyā` (ignorance) ceases through the cessation of distortion; / when `avidyā` has ceased, `saṃskāras` (mental constructions) and the rest cease.

### 23.23
Sanskrit: yadi bhūtāḥ svabhāvena kleśāḥ kecid dhi kasyacit | kathaṃ nāma prahīyeran kaḥ svabhāvaṃ prahāsyati
A: For if some `kleśas` of someone were real by `svabhāva`, / how indeed could they be abandoned? Who will abandon a `svabhāva`?
B: For if any `kleśas` of anyone were real by `svabhāva`, / how indeed could they be given up? Who will give up `svabhāva`?

### 23.24
Sanskrit: yady abhūtāḥ svabhāvena kleśāḥ kecid dhi kasyacit | kathaṃ nāma prahīyeran ko ’sadbhāvaṃ prahāsyati
A: For if some `kleśas` of someone were unreal by `svabhāva`, / how indeed could they be abandoned? Who will abandon a non-existence?
B: For if any `kleśas` of anyone were unreal by `svabhāva`, / how indeed could they be given up? Who will give up what does not really exist?

## Chapter 26

### 26.1
Sanskrit: punarbhavāya saṃskārān avidyānivṛtas tridhā | abhisaṃskurute yāṃs tair gatiṃ gacchati karmabhiḥ
A: The `saṃskāras` (mental constructions) that one shrouded by `avidyā` (ignorance) constructs in three ways for appearing again: / by those `karmans` (actions) he goes to a destination.
B: For appearing again, one covered by `avidyā` (ignorance) constructs the `saṃskāras` (mental constructions) in three ways, / and by those `karmans` (actions) one goes to a destination.

### 26.2
Sanskrit: vijñānaṃ saṃniviśate saṃskārapratyayaṃ gatau | saṃniviṣṭe ’tha vijñāne nāmarūpaṃ niṣicyate
A: `Vijñāna` (consciousness), having `saṃskāras` as its cause, settles into a destination; / then, when `vijñāna` has settled, `nāmarūpa` (phenomenal objects) are infused.
B: `vijñāna` (consciousness), with the `saṃskāras` as its cause, settles into the destination; / then, when `vijñāna` has settled, `nāmarūpa` (phenomenal objects) is infused.

### 26.3
Sanskrit: niṣikte nāmarūpe tu ṣaḍāyatanasaṃbhavaḥ | ṣaḍāyatanam āgamya saṃsparśaḥ saṃpravartate
A: But when `nāmarūpa` has been infused, there is the coming to be of the six sense bases; / owing to the six sense bases, contact proceeds.
B: But when `nāmarūpa` have been infused, there is the coming to be of the six sense bases; / owing to the six sense bases, contact proceeds.

### 26.4
Sanskrit: cakṣuḥ pratītya rūpaṃ ca samanvāhāram eva ca | nāmarūpaṃ pratītyaîvaṃ vijñānaṃ saṃpravartate
A: Contingent on the eye, on form and indeed on attention, / thus contingent on `nāmarūpa`, `vijñāna` proceeds.
B: Depending on the eye and on form, and on attention too, / thus, depending on `nāmarūpa`, `vijñāna` proceeds.

### 26.5
Sanskrit: saṃnipātas trayāṇāṃ yo rūpavijñānacakṣuṣām | sparśaḥ sa tasmāt sparśāc ca vedanā saṃpravartate
A: The coming together of the three, form, `vijñāna` and the eye, / is contact; and from that contact feeling proceeds.
B: The coming together of the three, form, `vijñāna` and the eye, / that is contact; and from that contact, feeling proceeds.

### 26.6
Sanskrit: vedanāpratyayā tṛṣṇā vedanārthaṃ hi tṛṣyate | tṛṣyamāṇa upādānam upādatte caturvidham
A: `tṛṣṇā` (craving) has feeling as its cause, for one craves for the sake of feeling; / one who is craving takes up the fourfold `upādāna` (fuel).
B: `Tṛṣṇā` (craving) has feeling as its cause, for one craves for the sake of feeling; / one who is craving takes up the fourfold `upādāna` (fuel).

### 26.7
Sanskrit: upādāne sati bhava upādātuḥ pravartate | syād dhi yady anupādāno mucyeta na bhaved bhavaḥ
A: When there is `upādāna`, the `bhava` (existence) of the taker of fuel proceeds; / for if he were without `upādāna`, he would be released, and there would be no `bhava`.
B: When there is `upādāna`, the `bhava` (existence) of the taker of fuel proceeds; / for if one were without `upādāna`, one would be released; there would be no `bhava`.

### 26.8
Sanskrit: pañca skandhāḥ sa ca bhavo bhavāj jātiḥ pravartate | jarāmaraṇaduḥkhādi śokāḥ saparidevanāḥ
A: And that `bhava` is the five `skandhas` (collections); from `bhava`, `jāti` (birth) proceeds; / `jarāmaraṇa` (ageing and death), `duḥkha` (suffering) and so on, sorrows with lamentations,
B: And that `bhava` is the five `skandhas` (collections); from `bhava` `jāti` (birth) proceeds; / there are `jarāmaraṇa` (ageing and death), `duḥkha` (suffering) and so on, and sorrows together with lamentations.

### 26.9
Sanskrit: daurmanasyam upāyāsā jāter etat pravartate | kevalasyaîvam etasya duḥkhaskandhasya saṃbhavaḥ
A: displeasure, despairs: this proceeds from `jāti`; / thus is the coming to be of this whole mass of suffering.
B: Displeasure and despairs: all this proceeds from `jāti`; / thus there is the coming to be of this whole mass of suffering.

### 26.10
Sanskrit: saṃsāramūlaṃ saṃskārān avidvān saṃskaroty ataḥ | avidvān kārakas tasmān na vidvāṃs tattvadarśanāt
A: The unknowing one constructs `saṃskāras`, the root of `saṃsāra` (cycle of rebirth); hence / the unknowing one is the agent; therefore the knowing one is not, because he sees `tattva` (reality).
B: The one who does not know constructs the `saṃskāras`, the root of `saṃsāra` (cycle of rebirth); hence / the one who does not know is the agent; therefore the one who knows is not, because of seeing `tattva` (reality).

### 26.11
Sanskrit: avidyāyāṃ niruddhāyāṃ saṃskārāṇām asaṃbhavaḥ | avidyāyā nirodhas tu jñānasyâsyaîva bhāvanāt
A: When `avidyā` has ceased, there is no coming to be of `saṃskāras`; / but the cessation of `avidyā` is through the cultivation of this very knowledge.
B: When `avidyā` has ceased, there is no coming to be of the `saṃskāras`; / but the cessation of `avidyā` is from the development of this very knowledge.

### 26.12
Sanskrit: tasya tasya nirodhena tat tan nâbhipravartate | duḥkhaskandhaḥ kevalo ’yam evaṃ samyag nirudhyate
A: Through the cessation of this one and that, this one and that does not proceed; / this whole mass of suffering thus rightly ceases.
B: By the cessation of each one, each one does not proceed; / thus this whole mass of suffering completely ceases.
