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

Your output file: `/Users/christie/Repositories/Pali/kavi/docs/eval/mulamadhyamakakarika-ye-2011-claude/2026-11-25/final/judge/judge-6.json`


---

# Your verses

## Chapter 24

### 24.1
Sanskrit: yadi śūnyam idaṃ sarvam udayo nâsti na vyayaḥ | caturṇām āryasatyānām abhāvas te prasajyate
A: If all this is empty, there is no rising and no falling; / it follows for you that the four `āryasatya` (realisations) are non-existent.
B: If all this is empty, there is no arising, no passing away; / the non-existence of the four `āryasatya` (realisations) follows for you.

### 24.2
Sanskrit: parijñā ca prahāṇaṃ ca bhāvanā sākṣikarma ca | caturṇām āryasatyānām abhāvān nôpapadyate
A: Full understanding, giving up, cultivation and the `karman` (action) of witnessing / are not possible, because the four `āryasatya` are non-existent.
B: Full understanding, giving up, development and personal realisation, / because of the non-existence of the four `āryasatya`, are not possible.

### 24.3
Sanskrit: tadabhāvān na vidyante catvāry api phalāni ca | phalābhāve phalasthā no na santi pratipannakāḥ
A: Because of their non-existence, the four fruits too are not found; / when there is no fruit, those abiding in the fruit do not exist, nor those who have entered upon the way.
B: And because those are non-existent, the four fruits too are not found; / when the fruits are non-existent, there are none who stand in the fruits, nor are there those who have entered on the way.

### 24.4
Sanskrit: saṃgho nâsti na cet santi te ’ṣṭau puruṣapudgalāḥ | abhāvāc câryasatyānāṃ saddharmo ’pi na vidyate
A: There is no Saṃgha if those eight individual persons do not exist; / and because of the non-existence of the `āryasatya`, the true `dharma` (teaching) too is not found.
B: If those eight persons among men do not exist, there is no Saṃgha; / and because the `āryasatya` are non-existent, the true `dharma` (teaching) too is not found.

### 24.5
Sanskrit: dharme câsati saṃghe ca kathaṃ buddho bhaviṣyati | evaṃ trīṇy api ratnāni bruvāṇaḥ pratibādhase
A: And when there is no `dharma` and no Saṃgha, how will there be a Buddha? / Speaking thus, you repudiate all three jewels.
B: And when the `dharma` and the Saṃgha do not exist, how will there be a Buddha? / Speaking thus, you reject all three jewels.

### 24.6
Sanskrit: śūnyatāṃ phalasadbhāvam adharmaṃ dharmam eva ca | sarvasaṃvyavahārāṃś ca laukikān pratibādhase
A: Speaking of `śūnyatā` (emptiness), you repudiate the fruit as a real existent, `adharma` (demerit) and indeed `dharma` (merit), / and all worldly conventions.
B: Speaking of `śūnyatā` (emptiness), you reject the real existence of the fruit, `adharma` (demerit) and `dharma` (merit), / and all worldly conventions.

### 24.7
Sanskrit: atra brūmaḥ śūnyatāyāṃ na tvaṃ vetsi prayojanam | śūnyatāṃ śūnyatārthaṃ ca tata evaṃ vihanyase
A: Here we say: you do not know the purpose of `śūnyatā`, / `śūnyatā` and the meaning of `śūnyatā`; therefore you are thus thwarted.
B: Here we say: you do not know the purpose in `śūnyatā`, / nor `śūnyatā`, nor the meaning of `śūnyatā`; hence you are thus distressed.

### 24.8
Sanskrit: dve satye samupāśritya buddhānāṃ dharmadeśanā | lokasaṃvṛtisatyaṃ ca satyaṃ ca paramārthataḥ
A: The Buddhas' teaching of the `dharma` relies on two truths: / the truth of the `saṃvṛti` (convention) of the world and the truth according to the ultimate.
B: The teaching of the `dharma` by the Buddhas rests upon two truths: / the truth of worldly `saṃvṛti` (convention), and the truth according to the `paramārtha` (ultimate).

### 24.9
Sanskrit: ye ’nayor na vijānanti vibhāgaṃ satyayor dvayoḥ | te tattvaṃ na vijānanti gambhīre buddhaśāsane
A: Those who do not understand the distinction between these two truths / do not understand the `tattva` (reality) in the profound instruction of the Buddha.
B: Those who do not understand the division between these two truths / do not understand the `tattva` (reality) in the profound teaching of the Buddha.

### 24.10
Sanskrit: vyavahāram anāśritya paramārtho na deśyate | paramārtham anāgamya nirvāṇaṃ nâdhigamyate
A: Without relying on `vyavahāra` (convention), the `paramārtha` (ultimate) is not taught; / without arriving at the `paramārtha`, `nirvāṇa` (extinguishment) is not attained.
B: Without relying on `vyavahāra` (convention), the `paramārtha` is not taught; / without arriving at the `paramārtha`, `nirvāṇa` (extinguishment) is not attained.

### 24.11
Sanskrit: vināśayati durdṛṣṭā śūnyatā mandamedhasam | sarpo yathā durgṛhīto vidyā vā duṣprasādhitā
A: `śūnyatā` wrongly seen destroys one of dull intellect, / like a snake wrongly grasped, or a spell wrongly mastered.
B: `Śūnyatā` wrongly seen destroys one of slow wits, / like a snake wrongly grasped or a spell wrongly mastered.

### 24.12
Sanskrit: ataś ca pratyudāvṛttaṃ cittaṃ deśayituṃ muneḥ | dharmaṃ matvâsya dharmasya mandair duravagāhatām
A: And hence the sage's mind turned back from teaching / the `dharma`, having considered how hard this `dharma` is for the slow to fathom.
B: And hence the mind of the sage was turned back from teaching / the `dharma`, having considered how hard this `dharma` is for the dull to fathom.

### 24.13
Sanskrit: śūnyatāyām adhilayaṃ yaṃ punaḥ kurute bhavān | doṣaprasaṅgo nâsmākaṃ sa śūnye nôpapadyate
A: Moreover, as for the objection that you make against `śūnyatā`, / the consequence of fault is not ours; it is not possible in what is empty.
B: Moreover, the objection which you, sir, make to `śūnyatā`: / that consequence of fault is not ours; it is not possible in the empty.

### 24.14
Sanskrit: sarvaṃ ca yujyate tasya śūnyatā yasya yujyate | sarvaṃ na yujyate tasya śūnyaṃ yasya na yujyate
A: And everything is fitting for one for whom `śūnyatā` is fitting; / nothing is fitting for one for whom the empty is not fitting.
B: And everything is fitting for him for whom `śūnyatā` is fitting; / nothing is fitting for him for whom the empty is not fitting.

### 24.15
Sanskrit: sa tvaṃ doṣān ātmanīyān asmāsu paripātayan | aśvam evâbhirūḍhaḥ sann aśvam evâsi vismṛtaḥ
A: You, hurling your own faults upon us, / have, while mounted on the very horse, forgotten the very horse.
B: You, casting your own faults upon us, / have forgotten the very horse on which you are indeed mounted.

### 24.16
Sanskrit: svabhāvād yadi bhāvānāṃ sadbhāvam anupaśyasi | ahetupratyayān bhāvāṃs tvam evaṃ sati paśyasi
A: If you regard existents as really existent through `svabhāva` (intrinsic nature), / then, this being so, you see existents as without primary causes and causes.
B: If you perceive the real existence of existents as from `svabhāva` (intrinsic nature), / then, that being so, you see existents as without primary cause and cause.

### 24.17
Sanskrit: kāryaṃ ca kāraṇaṃ caîva kartāraṃ karaṇaṃ kriyām | utpādaṃ ca nirodhaṃ ca phalaṃ ca pratibādhase
A: Effect and cause, agent, instrument, action, / arising and cessation and fruit, you reject.
B: You repudiate effect and indeed cause, agent, instrument and activity, / arising and cessation, and fruit.

### 24.18
Sanskrit: yaḥ pratītyasamutpādaḥ śūnyatāṃ tāṃ pracakṣmahe | sā prajñaptir upādāya pratipat saîva madhyamā
A: That which is `pratītyasamutpāda` (contingent coarising) we declare to be `śūnyatā`; / that is `prajñapti` (designation) in dependence; that itself is the middle way.
B: That which is `pratītyasamutpāda` (contingent coarising), we declare that to be `śūnyatā`; / that is a `prajñapti` (designation) in dependence; that itself is the `madhyamā pratipad` (middle way).

### 24.19
Sanskrit: apratītyasamutpanno dharmaḥ kaścin na vidyate | yasmāt tasmād aśūnyo ’pi dharmaḥ kaścin na vidyate
A: Since no `dharma` (phenomenon) whatever is found that is not contingently coarisen, / therefore no `dharma` whatever is found that is not empty either.
B: No `dharma` (phenomenon) whatever is found that has not contingently coarisen; / for which reason also no `dharma` whatever is found that is not empty.

### 24.20
Sanskrit: yady aśūnyam idaṃ sarvam udayo nâsti na vyayaḥ | caturṇām āryasatyānām abhāvas te prasajyate
A: If all this is not empty, there is no rising and no falling; / it follows for you that the four `āryasatya` are non-existent.
B: If all this is not empty, there is no arising, no passing away; / the non-existence of the four `āryasatya` follows for you.

### 24.21
Sanskrit: apratītyasamutpannaṃ kuto duḥkhaṃ bhaviṣyati | anityam uktaṃ duḥkhaṃ hi tat svābhāvye na vidyate
A: How will there be `duḥkha` (suffering) that has not contingently coarisen? / For `duḥkha` is said to be impermanent; that is not found in the state of `svabhāva`.
B: Whence will there be `duḥkha` (suffering) that is not contingently coarisen? / For `duḥkha` is said to be impermanent, and that is not found where there is intrinsic nature.

### 24.22
Sanskrit: svabhāvato vidyamānaṃ kiṃ punaḥ samudeṣyate | tasmāt samudayo nâsti śūnyatāṃ pratibādhataḥ
A: What exists by `svabhāva`, why will that originate again? / Therefore there is no origin for one who rejects `śūnyatā`.
B: How will what is found by `svabhāva` originate again? / Therefore there is no origin for one who repudiates `śūnyatā`.

### 24.23
Sanskrit: na nirodhaḥ svabhāvena sato duḥkhasya vidyate | svabhāvaparyavasthānān nirodhaṃ pratibādhase
A: No cessation is found of `duḥkha` that exists by `svabhāva`; / by persisting with `svabhāva` you repudiate cessation.
B: No cessation of `duḥkha` that exists by `svabhāva` is found; / because of the fixation on `svabhāva`, you reject cessation.

### 24.24
Sanskrit: svābhāvye sati mārgasya bhāvanā nôpapadyate | athâsau bhāvyate mārgaḥ svābhāvyaṃ te na vidyate
A: If there is intrinsic nature, the cultivation of the path is not possible; / but if that path is cultivated, intrinsic nature is not found for you.
B: When there is the state of `svabhāva`, the development of the path is not possible; / but if that path is developed, the state of `svabhāva` is not found for you.

### 24.25
Sanskrit: yadā duḥkhaṃ samudayo nirodhaś ca na vidyate | mārgo duḥkhanirodhaṃ tvāṃ katamaṃ prāpayiṣyati
A: When `duḥkha`, origin and cessation are not found, / to which cessation of `duḥkha` will the path bring you?
B: When `duḥkha`, origin and cessation are not found, / which path will bring you to the cessation of `duḥkha`?

### 24.26
Sanskrit: svabhāvenâparijñānaṃ yadi tasya punaḥ katham | parijñānaṃ nanu kila svabhāvaḥ samavasthitaḥ
A: If by `svabhāva` there is no full understanding of it, how could there later / be full understanding? Does not `svabhāva` indeed stand firm?
B: If it is by `svabhāva` not fully understood, how, later, is there the full understanding of it? / Is not `svabhāva` indeed fixed?

### 24.27
Sanskrit: prahāṇasākṣātkaraṇe bhāvanā caîvam eva te | parijñāvan na yujyante catvāry api phalāni ca
A: In just the same way, for you giving up, witnessing and cultivation, / like full understanding, are not fitting, nor are the four fruits.
B: Giving up and personal realisation, and development, in just this way for you, / like full understanding, are not fitting, and the four fruits too.

### 24.28
Sanskrit: svabhāvenânadhigataṃ yat phalaṃ tat punaḥ katham | śakyaṃ samadhigantuṃ syāt svabhāvaṃ parigṛhṇataḥ
A: A fruit which by `svabhāva` is unattained, how could that later / be attainable, for one who holds to `svabhāva`?
B: How, later, could a fruit that is by `svabhāva` unattained / be attainable for one who holds to `svabhāva`?

### 24.29
Sanskrit: phalābhāve phalasthā no na santi pratipannakāḥ | saṃgho nâsti na cet santi te ’ṣṭau puruṣapudgalāḥ
A: When the fruits are non-existent, there are none who stand in the fruits, nor are there those who have entered on the way; / if those eight persons among men do not exist, there is no Saṃgha.
B: When there is no fruit, those abiding in the fruit do not exist, nor those who have entered upon the way; / there is no Saṃgha if those eight individual persons do not exist.

### 24.30
Sanskrit: abhāvāc câryasatyānāṃ saddharmo ’pi na vidyate | dharme câsati saṃghe ca kathaṃ buddho bhaviṣyati
A: And because the `āryasatya` are non-existent, the true `dharma` too is not found; / and when there is no `dharma` and no Saṃgha, how will there be a Buddha?
B: And because of the non-existence of the `āryasatya`, the true `dharma` too is not found; / and when the `dharma` and the Saṃgha do not exist, how will there be a Buddha?

### 24.31
Sanskrit: apratītyâpi bodhiṃ ca tava buddhaḥ prasajyate | apratītyâpi buddhaṃ ca tava bodhiḥ prasajyate
A: It follows, for you, that there is a Buddha even without depending on awakening; / it follows, for you, that there is awakening even without depending on a Buddha.
B: And it follows for you that there is a Buddha even without being contingent on awakening; / and it follows for you that there is awakening even without being contingent on a Buddha.

### 24.32
Sanskrit: yaś câbuddhaḥ svabhāvena sa bodhāya ghaṭann api | na bodhisattvacaryāyāṃ bodhiṃ te ’dhigamiṣyati
A: And one who by `svabhāva` is not a Buddha, even striving for awakening, / will not, for you, attain awakening in the conduct of a bodhisattva.
B: And one who is by `svabhāva` not a Buddha, even though striving for awakening, / will, according to you, not attain awakening in the conduct of a bodhisattva.

### 24.33
Sanskrit: na ca dharmam adharmaṃ vā kaścij jātu kariṣyati | kim aśūnyasya kartavyaṃ svabhāvaḥ kriyate na hi
A: And no one will ever do `dharma` or `adharma`; / what is there to be done for what is not empty? For `svabhāva` is not made.
B: And no one will ever do `dharma` or `adharma`; / what is to be done with what is not empty? For `svabhāva` is not made.

### 24.34
Sanskrit: vinā dharmam adharmaṃ ca phalaṃ hi tava vidyate | dharmādharmanimittaṃ ca phalaṃ tava na vidyate
A: For according to you the fruit is found without `dharma` and `adharma`; / and according to you a fruit occasioned by `dharma` and `adharma` is not found.
B: For a fruit is found for you without `dharma` and `adharma`; / and a fruit occasioned by `dharma` and `adharma` is not found for you.

### 24.35
Sanskrit: dharmādharmanimittaṃ vā yadi te vidyate phalam | dharmādharmasamutpannam aśūnyaṃ te kathaṃ phalam
A: Or if a fruit occasioned by `dharma` and `adharma` is found for you, / how is a fruit arisen from `dharma` and `adharma` not empty, for you?
B: Or if, according to you, a fruit occasioned by dharma and non-dharma is found, / how, according to you, is a fruit arisen from dharma and non-dharma not empty?

### 24.36
Sanskrit: sarvasaṃvyavahārāṃś ca laukikān pratibādhase | yat pratītyasamutpādaṃ śūnyatāṃ pratibādhase
A: And you reject all worldly conventions, / in that you reject `pratītyasamutpāda` [and] `śūnyatā`.
B: And you repudiate all worldly conventions, / since you repudiate `pratītyasamutpāda`, `śūnyatā`.

### 24.37
Sanskrit: na kartavyaṃ bhavet kiṃcid anārabdhā bhavet kriyā | kārakaḥ syād akurvāṇaḥ śūnyatāṃ pratibādhataḥ
A: There would be nothing to be done, action would be unbegun, / an agent would be one not acting, for one who rejects `śūnyatā`.
B: There would be nothing whatever to be done, activity would be unbegun, / and an agent would be one who does not act, for one who repudiates `śūnyatā`.

### 24.38
Sanskrit: ajātam aniruddhaṃ ca kūṭasthaṃ ca bhaviṣyati | vicitrābhir avasthābhiḥ svabhāve rahitaṃ jagat
A: The world will be unborn, unceased and unchanging, / devoid of its varied states, if there is `svabhāva`.
B: Unborn and unceased and immovable will be / the world, devoid of its diverse states, when there is `svabhāva`.

### 24.39
Sanskrit: asaṃprāptasya ca prāptir duḥkhaparyantakarma ca | sarvakleśaprahāṇaṃ ca yady aśūnyaṃ na vidyate
A: And the attainment of what is unattained, and the act of ending `duḥkha`, / and the giving up of all `kleśa` (defilements) are not found, if it is not empty.
B: The attaining of what has not been attained, the `karman` that brings `duḥkha` to a close, / and the giving up of all `kleśas` (defilements) are not found if it is not empty.

### 24.40
Sanskrit: yaḥ pratītyasamutpādaṃ paśyatîdaṃ sa paśyati | duḥkhaṃ samudayaṃ caîva nirodhaṃ mārgam eva ca
A: He who sees `pratītyasamutpāda` sees this: / `duḥkha` and indeed origin, cessation and indeed the path.
B: One who sees `pratītyasamutpāda`, he sees this: / `duḥkha` and origin and cessation and the path.

## Chapter 27

### 27.1
Sanskrit: abhūm atītam adhvānaṃ nâbhūvam iti dṛṣṭayaḥ | yās tāḥ śāśvatalokādyāḥ pūrvāntaṃ samupāśritāḥ
A: The `dṛṣṭis` (views) 'I existed in the past period' and 'I did not exist', / which are those beginning with 'the world is eternal', rely on the past.
B: 'I was in the past time', 'I was not': the `dṛṣṭis` (views) / which are those, 'eternal world' and so on, rest upon the past.

### 27.2
Sanskrit: dṛṣṭayo na bhaviṣyāmi kim anye ’nāgate ’dhvani | bhaviṣyāmîti cântādyā aparāntaṃ samāśritāḥ
A: The `dṛṣṭis` 'I shall not exist' and 'shall I exist as another in the future period?', / 'the finite' and so on, rely on the future.
B: The `dṛṣṭis` 'I shall not be' and 'shall I be another in the future time?', / 'finite' and so on, rest upon the future.

### 27.3
Sanskrit: abhūm atītam adhvānam ity etan nôpapadyate | yo hi janmasu pūrveṣu sa eva na bhavaty ayam
A: 'I existed in the past period': this is not possible, / for he who was in former births is not this very one.
B: 'I was in the past time' — this is not possible; / for the one who was in previous births, this one is not that very one.

### 27.4
Sanskrit: sa evâtmêti tu bhaved upādānaṃ viśiṣyate | upādānavinirmukta ātmā te katamaḥ punaḥ
A: But if it were 'that very one is the self', the `upādāna` (fuel) differs; / freed from `upādāna`, which one, then, is your self?
B: But it might be thought that the self is that very one and that the `upādāna` (fuel) differs; / what, then, is your self apart from `upādāna`?

### 27.5
Sanskrit: upādānavinirmukto nâsty ātmêti kṛte sati | syād upādānam evâtmā nâsti câtmêti vaḥ punaḥ
A: When it has been settled that there is no self apart from `upādāna`, / the `upādāna` itself would be the self; and then, again, for you there is no self.
B: When it is settled that there is no self freed from `upādāna`, / the self would be the `upādāna` itself; and then again, for you, the self does not exist.

### 27.6
Sanskrit: na côpādānam evâtmā vyeti tat samudeti ca | kathaṃ hi nāmôpādānam upādātā bhaviṣyati
A: And the `upādāna` itself is not the self: it passes away and it originates; / for how indeed will the `upādāna` be the taker of fuel?
B: And the self is not the `upādāna` itself: that passes away and arises; / for how indeed will the `upādāna` be the taker of fuel?

### 27.7
Sanskrit: anyaḥ punar upādānād ātmā naîvôpapadyate | gṛhyeta hy anupādāno yady anyo na ca gṛhyate
A: And a self other than the `upādāna` is not possible at all; / for if it were other, it would be apprehended without `upādāna`, and it is not apprehended.
B: Again, a self other than `upādāna` is not possible at all; / for if it were other, it would be grasped without `upādāna`, and it is not grasped.

### 27.8
Sanskrit: evaṃ nânya upādānān na côpādānam eva saḥ | ātmā nâsty anupādāno nâpi nâsty eṣa niścayaḥ
A: Thus it is not other than `upādāna`, nor is it the `upādāna` itself; / there is no self without `upādāna`, nor even does it not exist: this is the conclusion.
B: Thus it is not other than the `upādāna`, nor is it the `upādāna` itself; / there is no self without `upādāna`, nor does it not exist: this is certain.

### 27.9
Sanskrit: nâbhūm atītam adhvānam ity etan nôpapadyate | yo hi janmasu pūrveṣu tato ’nyo na bhavaty ayam
A: 'I did not exist in the past period': this is not possible, / for this one is not other than he who was in former births.
B: 'I was not in the past time' — this is not possible; / for the one who was in previous births, this one is not other than that.

### 27.10
Sanskrit: yadi hy ayaṃ bhaved anyaḥ pratyākhyāyâpi taṃ bhavet | tathaîva ca sa saṃtiṣṭhet tatra jāyeta câmṛtaḥ
A: For if this one were other, it would exist even setting that one aside; / and that one would remain just so, and there it would be born not having died.
B: For if this one were other, he would exist even with that one rejected; / and that one would remain just as he was, and one who has not died would be born there.

### 27.11
Sanskrit: ucchedaḥ karmaṇāṃ nāśaḥ kṛtam anyena karma ca | pratisaṃvedayaty anya evamādi prasajyate
A: Annihilation, the perishing of `karmans` (actions), and a `karman` done by one / being experienced by another: this and the like follow.
B: Annihilation, the loss of `karman` (actions), and `karman` done by one / another experiences: this and so on follows.

### 27.12
Sanskrit: nâpy abhūtvā samudbhūto doṣo hy atra prasajyate | kṛtako vā bhaved ātmā saṃbhūto vâpy ahetukaḥ
A: Nor has it emerged without having existed, for here a fault follows: / the self would either be made or have come to be without a primary cause.
B: Nor has it arisen without having been, for here a fault follows: / the self would be either made, or else come to be without a primary cause.

### 27.13
Sanskrit: evaṃ dṛṣtir atīte yā nâbhūm aham abhūm aham | ubhayaṃ nôbhayaṃ cêti naîṣā samupapadyate
A: Thus the `dṛṣṭi` about the past, which is 'I was not', 'I was', / 'both', and 'not both' — this is not possible.
B: Thus the view about the past, 'I did not exist', 'I existed', / 'both' or 'neither', is not possible.

### 27.14
Sanskrit: adhvany anāgate kiṃ nu bhaviṣyāmîti darśanam | na bhaviṣyāmi cêty etad atītenâdhvanā samam
A: The view 'shall I exist in the future period?' / and 'I shall not exist': this is the same as with the past period.
B: The view 'shall I indeed be in the future time?' / and 'I shall not be' — this is the same as with the past time.

### 27.15
Sanskrit: sa devaḥ sa manuṣyaś ced evaṃ bhavati śāśvatam | anutpannaś ca devaḥ syāj jāyate na hi śāśvatam
A: If that god is that human, there is thus the eternal; / and the god would be unarisen, for the eternal is not born.
B: If that god is that human, thus it is eternal; / and the god would be unarisen, for the eternal is not born.

### 27.16
Sanskrit: devād anyo manuṣyaś ced aśāśvatam ato bhavet | devād anyo manuṣyaś cet saṃtatir nôpapadyate
A: If the human is other than the god, from that it would be non-eternal; / if the human is other than the god, continuity is not possible.
B: If the human is different from the god, there would hence be the non-eternal; / if the human is different from the god, continuity is not possible.

### 27.17
Sanskrit: divyo yady ekadeśaḥ syād ekadeśaś ca mānuṣaḥ | aśāśvataṃ śāśvataṃ ca bhavet tac ca na yujyate
A: If one part were divine and one part human, / it would be both non-eternal and eternal, and that is not fitting.
B: If one part were divine and one part human, / it would be non-eternal and eternal; and that is not fitting.

### 27.18
Sanskrit: aśāśvataṃ śāśvataṃ ca prasiddham ubhayaṃ yadi | sidhyen na śāśvataṃ kāmaṃ naîvâśāśvatam ity api
A: If both the non-eternal and the eternal were established, / 'neither eternal, granted, nor non-eternal' too would be established.
B: If both the non-eternal and the eternal were established, / then 'neither eternal nor non-eternal' could admittedly be established too.

### 27.19
Sanskrit: kutaścid āgataḥ kaścit kiṃcid gacchet punaḥ kvacit | yadi tasmād anādis tu saṃsāraḥ syān na câsti saḥ
A: If someone who had come from somewhere were in any way to go on again to somewhere, / `saṃsāra` (cycle of rebirth) would therefore be without beginning; but he does not exist.
B: If someone, having come from somewhere, were in any way to go again somewhere, / then `saṃsāra` (cycle of rebirth) would indeed be beginningless; and that one does not exist.

### 27.20
Sanskrit: nâsti cec chāśvataḥ kaścit ko bhaviṣyaty aśāśvataḥ | śāśvato ’śāśvataś câpi dvābhyām ābhyāṃ tiraskṛtaḥ
A: If there is no one eternal, who will be non-eternal, / or both eternal and non-eternal, or set apart from both of these?
B: If there is no one eternal, who will be non-eternal, / both eternal and non-eternal, or set apart from both of these?

### 27.21
Sanskrit: antavān yadi lokaḥ syāt paralokaḥ kathaṃ bhavet | athâpy anantavāṃl lokaḥ paralokaḥ kathaṃ bhavet
A: If the world were finite, how could there be another world? / And even if the world were infinite, how could there be another world?
B: If the world were finite, how would there be the other world? / And if the world were infinite, how would there be the other world?

### 27.22
Sanskrit: skandhānām eṣa saṃtāno yasmād dīpārciṣām iva | tasmān nânantavattvaṃ ca nântavattvaṃ ca yujyate
A: Since this continuum of the `skandhas` (collections) is like that of the flames of a lamp, / therefore neither being infinite nor being finite is fitting.
B: Since this continuity of `skandhas` (collections) is like that of the flames of a lamp, / therefore neither infinitude nor finitude is fitting.

### 27.23
Sanskrit: pūrve yadi ca bhajyerann utpadyeran na câpy amī | skandhāḥ skandhān pratītyêmān atha loko ’ntavān bhavet
A: And if the former ones were to break up and those `skandhas` were not to arise / contingent on these `skandhas`, then the world would be finite.
B: And if the previous ones were to break up, and those `skandhas` / were not to arise in dependence on these, then the world would be finite.

### 27.24
Sanskrit: pūrve yadi na bhajyerann utpadyeran na câpy amī | skandhāḥ skandhān pratītyêmāṃl loko ’nanto bhaved atha
A: If the former ones were not to break up and those `skandhas` were not to arise / contingent on these `skandhas`, then the world would be infinite.
B: If the previous ones were not to break up, and those `skandhas` / were not to arise in dependence on these, then the world would be infinite.

### 27.25
Sanskrit: antavān ekadeśaś ced ekadeśas tv anantavān | syād antavān anantaś ca lokas tac ca na yujyate
A: If one part were finite but one part were infinite, / the world would be both finite and infinite, and that is not fitting.
B: If one part were finite but one part infinite, / the world would be finite and infinite; and that is not fitting.

### 27.26
Sanskrit: kathaṃ tāvad upādātur ekadeśo vinaṅkṣyate | na naṅkṣyate caîkadeśa evaṃ caîtan na yujyate
A: To begin with, how will one part of the taker of fuel perish / and one part not perish? In this way that is not fitting.
B: How, in the first place, will one part of the taker of fuel perish, / and one part not perish? And thus this is not fitting.

### 27.27
Sanskrit: upādānaikadeśaś ca kathaṃ nāma vinaṅkṣyate | na naṅkṣyate caîkadeśo naîtad apy upapadyate
A: And how indeed will one part of the `upādāna` perish / and one part not perish? That too is not possible.
B: And how indeed will one part of the `upādāna` perish, / and one part not perish? This too is not possible.

### 27.28
Sanskrit: antavac câpy anantaṃ ca prasiddham ubhayaṃ yadi | sidhyen naîvântavat kāmaṃ naîvânantavad ity api
A: If both the finite and the infinite were established, / then 'neither finite nor infinite' could admittedly be established too.
B: If both the finite and the infinite were established, / 'neither finite, granted, nor infinite' too would be established.

### 27.29
Sanskrit: atha vā sarvabhāvānāṃ śūnyatvāc chāśvatādayaḥ | kva kasya katamāḥ kasmāt saṃbhaviṣyanti dṛṣṭayaḥ
A: Or rather, because all existents are empty, where, for whom, / which, and why will the `dṛṣṭis` of the eternal and so on come to be?
B: Or else, because of the emptiness of all existents, 'eternal' and so on — / where, of whom, which ones, from what, will the `dṛṣṭis` come to be?

### 27.30
Sanskrit: sarvadṛṣṭiprahāṇāya yaḥ saddharmam adeśayat | anukampām upādāya taṃ namasyāmi gautamam
A: The one who, for the abandoning of all `dṛṣṭis`, taught the true `dharma` (teaching) / out of compassion — to him, Gautama, I bow.
B: He who taught the true `dharma` (teaching) for the giving up of all `dṛṣṭis`, / out of compassion: to him, Gautama, I bow.
