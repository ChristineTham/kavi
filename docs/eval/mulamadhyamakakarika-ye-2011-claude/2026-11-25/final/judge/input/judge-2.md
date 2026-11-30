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

Your output file: `/Users/christie/Repositories/Pali/kavi/docs/eval/mulamadhyamakakarika-ye-2011-claude/2026-11-25/final/judge/judge-2.json`


---

# Your verses

## Chapter 7

### 7.1
Sanskrit: yadi saṃskṛta utpādas tatra yuktā trilakṣaṇī | athâsaṃskṛta utpādaḥ kathaṃ saṃskṛtalakṣaṇam
A: If arising is `saṃskṛta` (constructed), the triad of characteristics is fitting for it; / but if arising is `asaṃskṛta` (unconstructed), how is it a characteristic of the `saṃskṛta`?
B: If arising is `saṃskṛta` (constructed), the three characteristics are fitting for it; / but if arising is `asaṃskṛta` (unconstructed), how is it a characteristic of the `saṃskṛta`?

### 7.2
Sanskrit: utpādādyās trayo vyastā nâlaṃ lakṣaṇakarmaṇi | saṃskṛtasya samastāḥ syur ekatra katham ekadā
A: The three, arising and the rest, separately are not adequate for the work of a characteristic / of the `saṃskṛta`; combined, how could they be in one place at one time?
B: The three beginning with arising, when separate, are not adequate to the `karman` (action) of a characteristic / of the `saṃskṛta`; and how could they be combined in one place at one time?

### 7.3
Sanskrit: utpādasthitibhaṅgānām anyat saṃskṛtalakṣaṇam | asti ced anavasthaîvaṃ nâsti cet te na saṃskṛtāḥ
A: Of arising, enduring and dissolution, another characteristic of the `saṃskṛta`: / if there is one, thus there is infinite regress; if there is not, they are not `saṃskṛta`.
B: If arising, enduring and dissolution have another characteristic of the `saṃskṛta`, / there is thus an infinite regress; if they have not, they are not `saṃskṛta`.

### 7.4
Sanskrit: utpādotpāda utpādo mūlotpādasya kevalam | utpādotpādam utpādo maulo janayate punaḥ
A: The arising of arising is the arising of the root arising alone; / the root arising, in turn, generates the arising of arising.
B: The arising of arising is the arising of the root arising alone; / and the root arising in turn produces the arising of arising.

### 7.5
Sanskrit: utpādotpāda utpādo mūlotpādasya te yadi | maulenâjanitas taṃ te sa kathaṃ janayiṣyati
A: If, according to you, the arising of arising is the arising of the root arising, / how, according to you, will it, not produced by the root, produce that?
B: If, for you, the arising of arising is the arising of the root arising, / how, for you, will it, not generated by the root one, generate that?

### 7.6
Sanskrit: sa te maulena janito maulaṃ janayate yadi | maulaḥ sa tenâjanitas tam utpādayate katham
A: If, for you, it, generated by the root one, generates the root one, / how does that root one, not generated by it, produce it?
B: If, according to you, it produces the root when produced by the root, / how does that root, not produced by it, make it arise?

### 7.7
Sanskrit: ayam utpadyamānas te kāmam utpādayed imam | yadîmam utpādayitum ajātaḥ śaknuyād ayam
A: Granted, according to you this one, while arising, might make that one arise, / if this one, though unborn, were able to make that one arise.
B: This one, while arising, may well produce that one, for you, / if this one, unborn, could produce that one.

### 7.8
Sanskrit: pradīpaḥ svaparātmānau saṃprakāśayate yathā | utpādaḥ svaparātmānāv ubhāv utpādayet tathā
A: As a lamp illuminates itself and others, / so arising would make both itself and others arise.
B: Just as a lamp illuminates itself and another, / so arising would produce both itself and another.

### 7.9
Sanskrit: pradīpe nândhakāro ’sti yatra câsau pratiṣṭhitaḥ | kiṃ prakāśayate dīpaḥ prakāśo hi tamovadhaḥ
A: There is no darkness in the lamp, nor where it stands; / what does the lamp illuminate? For illumination is the destruction of darkness.
B: There is no darkness in a lamp, nor where it stands; / what does the lamp illuminate? For illumination is the destruction of darkness.

### 7.10
Sanskrit: katham utpadyamānena pradīpena tamo hatam | nôtpadyamāno hi tamaḥ pradīpaḥ prāpnute yadā
A: How is darkness destroyed by a lamp that is arising, / when indeed the lamp that is arising does not reach darkness?
B: How is darkness destroyed by the lamp that is arising, / when indeed the lamp that is arising does not reach darkness?

### 7.11
Sanskrit: aprāpyaîva pradīpena yadi vā nihataṃ tamaḥ | ihasthaḥ sarvalokasthaṃ sa tamo nihaniṣyati
A: Or if darkness is destroyed by the lamp without indeed reaching it, / then, standing here, it will destroy the darkness that stands in the whole world.
B: Or if darkness is destroyed by the lamp without reaching it at all, / it, standing here, will destroy the darkness standing in the whole world.

### 7.12
Sanskrit: pradīpaḥ svaparātmānau saṃprakāśayate yadi | tamo ’pi svaparātmānau chādayiṣyaty asaṃśayam
A: If a lamp illuminates itself and others, / darkness too will without doubt conceal itself and others.
B: If a lamp illuminates itself and another, / darkness too will conceal itself and another, without doubt.

### 7.13
Sanskrit: anutpanno ’yam utpādaḥ svātmānaṃ janayet katham | athôtpanno janayate jāte kiṃ janyate punaḥ
A: How could this arising, not arisen, generate its own self? / But if, arisen, it generates: when it is born, what is generated again?
B: How could this arising, being unarisen, produce itself? / But if it produces when arisen, then, when it has been born, what is produced again?

### 7.14
Sanskrit: nôtpadyamānaṃ nôtpannaṃ nânutpannaṃ kathaṃcana | utpadyate tad vyākhyātaṃ gamyamānagatāgataiḥ
A: Neither what is arising, nor what has arisen, nor what has not arisen, in any way / arises; that has been explained by the being gone, the gone and the not gone.
B: Neither what is arising, nor the arisen, nor the unarisen arises in any way; / that has been explained by the being gone, the gone and the not gone.

### 7.15
Sanskrit: utpadyamānam utpattāv idaṃ na kramate yadā | katham utpadyamānaṃ tu pratītyôtpattim ucyate
A: When this, which is arising, does not proceed to origination, / how then is it said to be arising in dependence on origination?
B: When this that is arising does not proceed to an arising, / how, though, is it called what is arising contingent on an arising?

### 7.16
Sanskrit: pratītya yad yad bhavati tat tac chāntaṃ svabhāvataḥ | tasmād utpadyamānaṃ ca śāntam utpattir eva ca
A: Whatever comes to be in dependence, that is at peace in respect of `svabhāva` (intrinsic nature); / therefore both what is arising and origination itself are at peace.
B: Whatever comes to be contingently is calm in respect of intrinsic nature; / therefore what is arising is calm, and so indeed is arising.

### 7.17
Sanskrit: yadi kaścid anutpanno bhāvaḥ saṃvidyate kvacit | utpadyeta sa kiṃ tasmin bhāva utpadyate sati
A: If some unarisen existent were found somewhere, / it might arise; but why, then, does the existent arise when it exists?
B: If some existent that has not arisen is found somewhere, / it might arise; why, then, does the existent arise, when it exists?

### 7.18
Sanskrit: utpadyamānam utpādo yadi côtpādayaty ayam | utpādayet tam utpādam utpādaḥ katamaḥ punaḥ
A: And if this arising makes what is arising arise, / which arising, in turn, would make that arising arise?
B: And if this arising produces what is arising, / which arising, again, would produce that arising?

### 7.19
Sanskrit: anya utpādayaty enaṃ yady utpādo ’navasthitiḥ | athânutpāda utpannaḥ sarvam utpadyatāṃ tathā
A: If another arising produces this one, there is infinite regress; / but if it has arisen without an arising, let everything arise in that way.
B: If another arising makes it arise, there is an infinite regress; / but if it has arisen without arising, then let everything arise in that way.

### 7.20
Sanskrit: sataś ca tāvad utpattir asataś ca na yujyate | na sataś câsataś cêti pūrvam evôpapāditam
A: Firstly, the origination of what exists, and of what does not exist, is not fitting, / nor of what both exists and does not exist: this was already demonstrated before.
B: To begin with, the arising of what exists and of what does not exist is not fitting, / nor of what both exists and does not exist: this has indeed been shown before.

### 7.21
Sanskrit: nirudhyamānasyôtpattir na bhāvasyôpapadyate | yaś cânirudhyamānas tu sa bhāvo nôpapadyate
A: The arising of an existent that is ceasing is not possible; / but an existent that is not ceasing is not possible.
B: The origination of an existent that is ceasing is not possible; / and that existent which is not ceasing, however, is not possible.

### 7.22
Sanskrit: nâsthitas tiṣṭhate bhāvaḥ sthito bhāvo na tiṣṭhati | na tiṣṭhate tiṣṭhamānaḥ ko ’nutpannaś ca tiṣṭhati
A: An existent that has not endured does not endure; an existent that has endured does not endure; / one that is enduring does not endure; and what unarisen one endures?
B: An existent that has not endured does not endure; an existent that has endured does not endure; / what is enduring does not endure; and what, not arisen, endures?

### 7.23
Sanskrit: sthitir nirudhyamānasya na bhāvasyôpapadyate | yaś cânirudhyamānas tu sa bhāvo nôpapadyate
A: The enduring of an existent that is ceasing is not possible; / and that existent which is not ceasing, however, is not possible.
B: The enduring of an existent that is ceasing is not possible; / but an existent that is not ceasing is not possible.

### 7.24
Sanskrit: jarāmaraṇadharmeṣu sarvabhāveṣu sarvadā | tiṣṭhanti katame bhāvā ye jarāmaraṇaṃ vinā
A: Among all existents, whose nature is always `jarāmaraṇa` (ageing and death), / which existents endure, that are without `jarāmaraṇa`?
B: When all existents at all times have the nature of `jarāmaraṇa` (ageing and death), / which existents are there that endure without `jarāmaraṇa`?

### 7.25
Sanskrit: sthityânyayā sthiteḥ sthānaṃ tayaîva ca na yujyate | utpādasya yathôtpādo nâtmanā na parātmanā
A: The enduring of enduring by another enduring, or by that very enduring, is not fitting, / just as the arising of arising is neither by itself nor by another.
B: The enduring of enduring by another enduring, and by that very one, is not fitting, / just as the arising of arising is neither by itself nor by another.

### 7.26
Sanskrit: nirudhyate nâniruddhaṃ na niruddhaṃ nirudhyate | tathā nirudhyamānaṃ ca kim ajātaṃ nirudhyate
A: The unceased does not cease; the ceased does not cease; / nor, likewise, does what is ceasing; and what that is unborn ceases?
B: What has not ceased does not cease; what has ceased does not cease; / likewise what is ceasing; and what, unborn, ceases?

### 7.27
Sanskrit: sthitasya tāvad bhāvasya nirodho nôpapadyate | nâsthitasyâpi bhāvasya nirodha upapadyate
A: To begin with, the cessation of an existent that has endured is not possible; / nor is the cessation of an existent that has not endured possible either.
B: Firstly, the cessation of an existent that has endured is not possible; / nor is the cessation of an existent that has not endured possible.

### 7.28
Sanskrit: tayaîvâvasthayâvasthā na hi saîva nirudhyate | anyayâvasthayâvasthā na cânyaîva nirudhyate
A: For a state, being that very one, does not cease by that very state; / nor does a state, being another, cease by another state.
B: For that very state does not cease by means of that very state; / and a different state does not cease by means of a different state.

### 7.29
Sanskrit: yadaîva sarvadharmāṇām utpādo nôpapadyate | tadaîva sarvadharmāṇāṃ nirodho nôpapadyate
A: Just when the arising of all `dharmas` (phenomena) is not possible, / just then the cessation of all `dharmas` is not possible.
B: Just when the arising of all `dharmas` (phenomena) is not possible, / just then, the cessation of all `dharmas` is not possible.

### 7.30
Sanskrit: sataś ca tāvad bhāvasya nirodho nôpapadyate | ekatve na hi bhāvaś ca nâbhāvaś côpapadyate
A: To begin with, the cessation of an existent that exists is not possible, / for an existent and a non-existent are not possible in oneness.
B: Firstly, the cessation of an existent that exists is not possible; / for in oneness, an existent and a non-existent are not both possible.

### 7.31
Sanskrit: asato ’pi na bhāvasya nirodha upapadyate | na dvitīyasya śirasaś chedanaṃ vidyate yathā
A: Nor is the cessation of an existent that does not exist possible, / just as no cutting off of a second head is found.
B: Nor is the cessation of an existent that does not exist possible, / just as no cutting off of a second head is found.

### 7.32
Sanskrit: na svātmanā nirodhasya nirodho na parātmanā | utpādasya yathôtpādo nâtmanā na parātmanā
A: The cessation of cessation is neither by itself nor by another, / just as the arising of arising is neither by itself nor by another.
B: The cessation of cessation is not by its own self, nor by another, / just as the arising of arising is neither by itself nor by another.

### 7.33
Sanskrit: utpādasthitibhaṅgānām asiddher nâsti saṃskṛtam | saṃskṛtasyâprasiddhau ca kathaṃ setsyaty asaṃskṛtam
A: Since arising, enduring and dissolution are not established, there is nothing `saṃskṛta`; / and when the `saṃskṛta` is not established, how will the `asaṃskṛta` be established?
B: Because arising, enduring and dissolution are not established, there is no `saṃskṛta`; / and when the `saṃskṛta` is not established, how will the `asaṃskṛta` be established?

### 7.34
Sanskrit: yathā māyā yathā svapno gandharvanagaraṃ yathā | tathôtpādas tathā sthānaṃ tathā bhaṅga udāhṛtam
A: Like an illusion, like a dream, like a city of gandharvas, / so arising, so enduring, so dissolution have been declared.
B: Like an illusion, like a dream, like a city of gandharvas: / so is arising, so is enduring, so is dissolution declared.

## Chapter 8

### 8.1
Sanskrit: sadbhūtaḥ kārakaḥ karma sadbhūtaṃ na karoty ayam | kārako nâpy asadbhūtaḥ karmâsadbhūtam īhate
A: This really existing agent does not do a really existing `karman` (action); / nor does a not really existing agent strive for a not really existing `karman`.
B: This real agent does not perform a real `karman` (action); / nor does an unreal agent attempt an unreal `karman`.

### 8.2
Sanskrit: sadbhūtasya kriyā nâsti karma ca syād akartṛkam | sadbhūtasya kriyā nâsti kartā ca syād akarmakaḥ
A: What really exists has no activity, and the `karman` would be without an agent; / what really exists has no activity, and the agent would be without `karman`.
B: There is no activity of the real, and the `karman` would be without an agent; / there is no activity of the real, and the agent would be without a `karman`.

### 8.3
Sanskrit: karoti yady asadbhūto ’sadbhūtaṃ karma kārakaḥ | ahetukaṃ bhavet karma kartā câhetuko bhavet
A: If an unreal agent performs an unreal `karman`, / the `karman` would be without a primary cause, and the agent would be without a primary cause.
B: If a not really existing agent does a not really existing `karman`, / the `karman` would be without a primary cause, and the agent would be without a primary cause.

### 8.4
Sanskrit: hetāv asati kāryaṃ ca kāraṇaṃ ca na vidyate | tadabhāve kriyā kartā karaṇaṃ ca na vidyate
A: When there is no primary cause, neither effect nor cause is found; / in the non-existence of that, activity, agent and instrument are not found.
B: When there is no primary cause, effect and cause are not found; / when those are non-existent, activity, agent and instrument are not found.

### 8.5
Sanskrit: dharmādharmau na vidyete kriyādīnām asaṃbhave | dharme câsaty adharme ca phalaṃ tajjaṃ na vidyate
A: `dharma` (merit) and `adharma` (demerit) are not found when activity and the rest do not come to be; / and when there is no `dharma` and no `adharma`, the fruit born of them is not found.
B: `dharma` (merit) and `adharma` (demerit) are not found when there is no coming to be of activity and the rest; / and when there is no `dharma` and no `adharma`, the fruit born of them is not found.

### 8.6
Sanskrit: phale ’sati na mokṣāya na svargāyôpapadyate | mārgaḥ sarvakriyāṇāṃ ca nairarthakyaṃ prasajyate
A: When there is no fruit, a path to release or to heaven is not possible, / and it follows that all activities are pointless.
B: When there is no fruit, neither for release nor for heaven is there possible / a path; and the uselessness of all activities follows.

### 8.7
Sanskrit: kārakaḥ sadasadbhūtaḥ sadasat kurute na tat | parasparaviruddhaṃ hi sac câsac caîkataḥ kutaḥ
A: An agent who both really exists and does not really exist does not do that which both exists and does not exist; / for whence, in one place, the existing and the not existing, which are mutually contradictory?
B: An agent both real and unreal does not perform that which is both real and unreal; / for how could the real and the unreal, mutually contradictory, be together?

### 8.8
Sanskrit: satā ca kriyate nâsan nâsatā kriyate ca sat | kartrā karma prasajyante doṣās tatra ta eva hi
A: And the unreal is not performed by a real, nor is the real performed by an unreal, / agent; [as to] action, for those very faults follow there.
B: And a non-existing `karman` is not done by an existing agent, nor an existing one by a non-existing agent; / for there those very same faults follow.

### 8.9
Sanskrit: nâsadbhūtaṃ na sadbhūtaḥ sadasadbhūtam eva vā | karoti kārakaḥ karma pūrvoktair eva hetubhiḥ
A: Neither an unreal one nor one that is both real and unreal does the real / agent perform as `karman`, for the very reasons stated before.
B: A really existing agent does not do a `karman` that does not really exist, or indeed one that both really exists and does not, / on the very grounds stated before.

### 8.10
Sanskrit: nâsadbhūto ’pi sadbhūtaṃ sadasadbhūtam eva vā | karoti kārakaḥ karma pūrvoktair eva hetubhiḥ
A: Nor does a not really existing agent do a `karman` that really exists, or indeed one that both really exists and does not, / on the very grounds stated before.
B: Nor a real one, nor one that is both real and unreal, does the unreal / agent perform as `karman`, for the very reasons stated before.

### 8.11
Sanskrit: karoti sadasadbhūto na san nâsac ca kārakaḥ | karma tatra vijānīyāt pūrvoktair eva hetubhiḥ
A: An agent who both really exists and does not really exist does not do a `karman` that exists or one that does not exist; / there one should understand this on the very grounds stated before.
B: An agent both real and unreal does not perform a real, nor an unreal, / `karman`; there one should understand from the very reasons stated before.

### 8.12
Sanskrit: pratītya kārakaḥ karma taṃ pratītya ca kārakam | karma pravartate nânyat paśyāmaḥ siddhikāraṇam
A: The agent proceeds in dependence on the `karman`, and in dependence on that agent / the `karman` proceeds; we see no other cause of establishment.
B: The agent proceeds contingent on the `karman`, and the `karman` contingent on that agent; / we see no other cause of their establishment.

### 8.13
Sanskrit: evaṃ vidyād upādānaṃ vyutsargād iti karmaṇaḥ | kartuś ca karmakartṛbhyāṃ śeṣān bhāvān vibhāvayet
A: Thus one should know `upādāna` (fuel), from this setting aside of `karman` / and agent; and by `karman` and agent one should discern the remaining existents.
B: Thus one should understand `upādāna` (fuel), by the dismissal of `karman` / and of agent; and by `karman` and agent one should discern the remaining existents.

## Chapter 9

### 9.1
Sanskrit: darśanaśravaṇādīni vedanādīni câpy atha | bhavanti yasya prāg ebhyaḥ so ’stîty eke vadanty uta
A: Seeing, hearing and so on, and also feeling and so on: / he to whom they belong exists before them, so indeed some say.
B: Now seeing, hearing and the rest, and feeling and the rest too: / he whose they are exists prior to these — so indeed some say.

### 9.2
Sanskrit: kathaṃ hy avidyamānasya darśanādi bhaviṣyati | bhāvasya tasmāt prāg ebhyaḥ so ’sti bhāvo vyavasthitaḥ
A: For how will seeing and so on belong to an existent that is not found? / Therefore, before them, that existent exists, settled.
B: For how will seeing and the rest come to be of an existent that is not found? / Therefore that existent exists, established prior to these.

### 9.3
Sanskrit: darśanaśravaṇādibhyo vedanādibhya eva ca | yaḥ prāg vyavasthito bhāvaḥ kena prajñapyate ’tha saḥ
A: That existent which is settled before seeing, hearing and so on, and indeed before feeling and so on: / by what, then, is it designated?
B: Seeing, hearing and the rest, and feeling and the rest as well: / the existent that is established prior to them — by what, then, is it designated?

### 9.4
Sanskrit: vinâpi darśanādīni yadi câsau vyavasthitaḥ | amūny api bhaviṣyanti vinā tena na saṃśayaḥ
A: And if that one is established even without seeing and the rest, / those too will exist without that one; there is no doubt.
B: And if it is settled even without seeing and so on, / those too will exist without it, no doubt.

### 9.5
Sanskrit: ajyate kenacit kaścit kiṃcit kenacid ajyate | kutaḥ kiṃcid vinā kaścit kiṃcit kaṃcid vinā kutaḥ
A: Someone is made manifest by something; something is made manifest by someone. / Whence someone without something? Whence something without someone?
B: Someone is made manifest by something; something is made manifest by someone: / whence someone without something? Whence something without someone?

### 9.6
Sanskrit: sarvebhyo darśanādibhyaḥ kaścit pūrvo na vidyate | ajyate darśanādīnām anyena punar anyadā
A: No one is found prior to all of seeing and the rest; / rather, he is made manifest by a different one of seeing and the rest at a different time.
B: Someone prior to all of seeing and the rest is not found; / rather, he is made manifest by another of seeing and the rest at another time.

### 9.7
Sanskrit: sarvebhyo darśanādibhyo yadi pūrvo na vidyate | ekaikasmāt kathaṃ pūrvo darśanādeḥ sa vidyate
A: If one prior to all of seeing and the rest is not found, / how is he found prior to each one of seeing and the rest?
B: If he is not found prior to all of seeing and the rest, / how is he found prior to each one of seeing and the rest?

### 9.8
Sanskrit: draṣṭā sa eva sa śrotā sa eva yadi vedakaḥ | ekaikasmād bhavet pūrvam evaṃ caîtan na yujyate
A: If that very one is the seer, that one the hearer, that very one the feeler, / he would be prior to each one; and so this is not fitting.
B: If the very same one is the seer, he the hearer, the very same one the feeler, / he would exist prior to each one; and in this way that is not fitting.

### 9.9
Sanskrit: draṣṭânya eva śrotānyo vedako ’nyaḥ punar yadi | sati syād draṣṭari śrotā bahutvaṃ câtmanāṃ bhavet
A: If, again, the seer is quite different, the hearer different, the feeler different, / there would be a hearer when there is a seer, and there would be a multiplicity of selves.
B: If, again, the seer is indeed one, the hearer another and the feeler another, / then when there is a seer there would be a hearer, and there would be a multiplicity of selves.

### 9.10
Sanskrit: darśanaśravaṇādīni vedanādīni câpy atha | bhavanti yebhyas teṣv eṣa bhūteṣv api na vidyate
A: Seeing, hearing and so on, and also feeling and so on: / this one is not found even in those elements from which they come to be.
B: Now seeing, hearing and the rest, and feeling and the rest too: / in those elements from which they come to be, this one is not found either.

### 9.11
Sanskrit: darśanaśravaṇādīni vedanādīni câpy atha | na vidyate ced yasya syur na vidyanta imāny api
A: Now seeing, hearing and the rest, and feeling and the rest too: / if he whose they would be is not found, these are not found either.
B: Seeing, hearing and so on, and also feeling and so on: / if he to whom they would belong is not found, these too are not found.

### 9.12
Sanskrit: prāk ca yo darśanādibhyaḥ sāṃprataṃ côrdhvam eva ca | na vidyate ’sti nâstîti nivṛttās tatra kalpanāḥ
A: And he who, before seeing and the rest, and at present, and after as well, / is not found — with regard to him the conceptions "he exists", "he does not exist" have ceased.
B: He who is not found before seeing and the rest, nor at present, nor indeed afterwards: / about him the conceptions 'he exists' and 'he does not exist' have ceased.

## Chapter 10

### 10.1
Sanskrit: yadîndhanaṃ bhaved agnir ekatvaṃ kartṛkarmaṇoḥ | anyaś ced indhanād agnir indhanād apy ṛte bhavet
A: If the fire should be the firewood, there is oneness of agent and `karman` (object); / if the fire is other than the firewood, it would exist even without the firewood.
B: If firewood were fire, agent and `karman` (object) would be one; / if fire were other than firewood, it would exist even without firewood.

### 10.2
Sanskrit: nityapradīpta eva syād apradīpanahetukaḥ | punarārambhavaiyarthyam evaṃ câkarmakaḥ sati
A: It would simply be permanently ablaze, without a primary cause of kindling; / beginning again is pointless; and, this being so, it is without `karman`.
B: It would indeed be permanently alight, without a primary cause of kindling; / starting it again would be pointless, and, this being so, it would be without `karman`.

### 10.3
Sanskrit: paratra nirapekṣatvād apradīpanahetukaḥ | punarārambhavaiyarthyaṃ nityadīpte prasajyate
A: Because of not depending on another, it is without a primary cause of kindling; / in the permanently ablaze [fire] the pointlessness of beginning again follows.
B: Because it does not depend on another, it is without a primary cause of kindling; / and when it is permanently alight, it follows that starting it again is pointless.

### 10.4
Sanskrit: tatraîtat syād idhyamānam indhanaṃ bhavatîti cet | kenêdhyatām indhanaṃ tat tāvanmātram idaṃ yadā
A: If here this should be so: "the firewood is that which is being kindled", / by what is that firewood to be kindled, when this is only that much?
B: If on this point it is thought that what is being kindled is the firewood, / by what is that firewood to be kindled, when this is only so much?

### 10.5
Sanskrit: anyo na prāpsyate ’prāpto na dhakṣyaty adahan punaḥ | na nirvāsyaty anirvāṇaḥ sthāsyate vā svaliṅgavān
A: Being other, it will not reach it; not having reached it, it will not burn it; and again, not burning, / it will not be extinguished; or, unextinguished, it will stay, possessing its own mark.
B: Being other, it will not reach; not having reached, it will not burn; not burning, moreover, / it will not be extinguished; or, not extinguished, it will remain, bearing its own mark.

### 10.6
Sanskrit: anya evêndhanād agnir indhanaṃ prāpnuyād yadi | strī saṃprāpnoti puruṣaṃ puruṣaś ca striyaṃ yathā
A: If the fire were wholly other than the firewood, it could reach the firewood, / just as a woman reaches a man, and a man a woman.
B: If fire were indeed other than firewood, it could reach the firewood, / as a woman reaches a man and a man a woman.

### 10.7
Sanskrit: anya evêndhanād agnir prāpnuyāt kāmam indhanaṃ | agnīndhane yadi syātām anyonyena tiraskṛte
A: The fire, wholly other than the firewood, may well reach the firewood, / if the fire and the firewood were set apart from one another.
B: Fire, being indeed other than firewood, could admittedly reach the firewood, / if fire and firewood existed each set aside from the other.

### 10.8
Sanskrit: yadîndhanam apekṣyâgnir apekṣyâgniṃ yadîndhanam | katarat pūrvaniṣpannaṃ yad apekṣyâgnir indhanam
A: If the fire depends on the firewood, and if the firewood depends on the fire, / which of the two is accomplished first, that depending on which there is fire or firewood?
B: If fire depends on firewood and if firewood depends on fire, / which of the two is accomplished first, depending on which there is fire or firewood?

### 10.9
Sanskrit: yadîndhanam apekṣyâgnir agneḥ siddhasya sādhanam | bhaviṣyatîndhanaṃ câpi bhaviṣyati niragnikam
A: If the fire depends on the firewood, the establishing of a fire that is established / will come to be; and the firewood too will be without fire.
B: If fire depends on firewood, there is the establishing of a fire already established, / and there will also be firewood without fire.

### 10.10
Sanskrit: yo ’pekṣya sidhyate bhāvas tam evâpekṣya sidhyati | yadi yo ’pekṣitavyaḥ sa sidhyatāṃ kam apekṣya kaḥ
A: If that on which an existent depends for its establishment is itself established depending on that very existent, / then which is to be established depending on which?
B: The existent that is established depending on another — depending on that very existent the other is established: / if that which is to be depended on is to be established, which, depending on which?

### 10.11
Sanskrit: yo ’pekṣya sidhyate bhāvaḥ so ’siddho ’pekṣate katham | athâpy apekṣate siddhas tv apekṣâsya na yujyate
A: The existent that is established in dependence: how does it depend when it is not established? / But even if it depends when established, its dependence is not fitting.
B: The existent that is established depending — how does it, not established, depend? / Or if it depends once established, then its dependence is not fitting.

### 10.12
Sanskrit: apekṣyêndhanam agnir na nânapekṣyâgnir indhanam | apekṣyêndhanam agniṃ na nânapekṣyâgnim indhanam
A: There is no fire depending on firewood, nor fire not depending on firewood; / there is no firewood depending on fire, nor firewood not depending on fire.
B: There is no fire depending on the firewood, nor fire not depending on the firewood; / there is no firewood depending on the fire, nor firewood not depending on the fire.

### 10.13
Sanskrit: āgacchaty anyato nâgnir indhane ’gnir na vidyate | tathêndhane śeṣam uktaṃ gamyamānagatāgataiḥ
A: Fire does not come from elsewhere; fire is not found in firewood; / likewise, as to firewood, the rest has been stated by the being gone, the gone and the not gone.
B: The fire does not come from elsewhere; the fire is not found in the firewood; / likewise, as to the firewood, the rest has been stated by means of the being gone, the gone and the not gone.

### 10.14
Sanskrit: indhanaṃ punar agnir na nâgnir anyatra cêndhanāt | nâgnir indhanavān nâgnāv indhanāni na teṣu saḥ
A: Again, the fire is not the firewood; nor is the fire elsewhere than the firewood; / the fire does not possess firewood; the firewood is not in the fire, nor is the fire in it.
B: Again, firewood is not fire, nor is fire elsewhere than firewood; / fire does not possess firewood; firewood is not in it, nor is fire in firewood.

### 10.15
Sanskrit: agnīndhanābhyāṃ vyākhyāta ātmopādānayoḥ kramaḥ | sarvo niravaśeṣeṇa sārdhaṃ ghaṭapaṭādibhiḥ
A: By fire and firewood the sequence of the self and the `upādāna` (fuel) is explained, / all of it without remainder, together with pot, cloth and the rest.
B: By fire and firewood the whole procedure for self and `upādāna` (fuel) is explained / without remainder, together with the pot, the cloth and the rest.

### 10.16
Sanskrit: ātmanaś ca satattvaṃ ye bhāvānāṃ ca pṛthak pṛthak | nirdiśanti na tān manye śāsanasyârthakovidān
A: Those who teach the sameness of the self and of existents, and their separateness: / I do not think them skilled in the meaning of the teaching.
B: And those who declare the sameness of the self and of existents, and their separateness, / I do not think them skilled in the meaning of the teaching.
