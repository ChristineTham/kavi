"""The Sanskrit layer: the Cologne parser, the hybrid readings and the key variants need no data; the lexicon tests
run only when `kavi setup --sanskrit` has been done."""

from pathlib import Path

import pytest

from kavi.bhs import readings
from kavi.cologne import clean_body, iter_entries, slp1_to_iast

DATA = Path(__file__).resolve().parents[1] / "data"
HAVE_DATA = (DATA / "vidyut" / "kosha").exists() and (DATA / "sanskrit.sqlite").exists()


def test_slp1_to_iast():
    assert slp1_to_iast("boDisattva") == "bodhisattva"
    assert slp1_to_iast("SUnyatA") == "śūnyatā"
    assert slp1_to_iast("saMskAra") == "saṃskāra"
    assert slp1_to_iast("kfzRa") == "kṛṣṇa"


def test_clean_body_mw_and_bhs():
    text, lex, pali = clean_body("<s>vi-√ hf</s> ¦ <ab>P.</ab> <s>-harati</s>, to put asunder, <ls>RV.</ls>;<div n=\"to\"/>to disperse", "mw")
    assert text.startswith("vi-√ hṛ P. -harati, to put asunder, RV.; to disperse"), text
    text, lex, pali = clean_body("{@bodhisattva@}¦ (= <lang>Pali</lang> ˚satta), {%person destined for enlightenment%}, <ls>Mvy</ls> 〔625〕", "bhs")
    assert "person destined for enlightenment" in text and pali == "satta"
    text, lex, pali = clean_body("{#vihf#}¦ {c1c} <ab>P.</ab> {@1@} To take away", "ap90")
    assert text.startswith("vihṛ P. 1 To take away")


def test_iter_entries(tmp_path):
    f = tmp_path / "x.txt"
    f.write_text("<L>1<pc>001,1<k1>a<k2>a-, an-\n{@a-, an-@}¦, negative prefix\n<LEND>\n<L>2<pc>001,1<k1>aMSa<k2>aMSa<h>1\nbody two\n<LEND>\n", encoding="utf-8")
    entries = list(iter_entries(f))
    assert [e["k1"] for e in entries] == ["a", "aMSa"] and entries[1]["h"] == "1" and entries[1]["body"] == "body two"


def test_join_prefix():
    from kavi.sanskrit import join_prefix
    assert join_prefix("adhy", "abhāṣata", "bhāṣate") == "adhibhāṣate"       # the prefix before the augment: its dictionary form
    assert join_prefix("praty", "abhāṣata", "bhāṣate") == "pratibhāṣate"
    assert join_prefix("anv", "agacchat", "gacchati") == "anugacchati"
    assert join_prefix("sam", "agacchat", "gacchati") == "saṃgacchati"
    assert join_prefix("nir", "akrāmat", "krāmati") == "niṣkrāmati"
    assert join_prefix("ud", "apatat", "patati") == "utpatati"
    assert join_prefix("pary", "avāpnuyāt", "avāpnoti") == "paryavāpnoti"   # before a vowel the junction is the text's own
    assert join_prefix("pari", "tyajati", "tyajati") == "parityajati"
    assert join_prefix("ni", "ṣikta", "sikta") == "niṣikta"                 # the ṣ the prefix causes stays on the lemma


def test_bhs_readings():
    assert ("bhavet", "§ 29.28 optative in -eya") in readings("bhaveya")
    assert any(r[0] == "loke" for r in readings("lokasmiṃ"))
    assert any(r[0] == "bodhisattvaḥ" for r in readings("bodhisatvo"))
    assert any(r[0] == "ekānte" for r in readings("ekāṃte"))
    assert any(r[0] == "sahasra" for r in readings("sahastra"))
    assert any(r[0] == "āyuṣmantam" for r in readings("āyusmantam"))


def test_panini_rules():
    from kavi.panini import (
        SVANGA_FEM_I,
        compound_junction_variants,
        external_sandhi_cands,
        is_agent_tr,
        undo_initial_vrddhi,
        undo_natva,
        undo_satva,
    )
    assert is_agent_tr("kartṛ") and is_agent_tr("gantṛ") and is_agent_tr("bhoktṛ")
    assert not is_agent_tr("pitṛ") and not is_agent_tr("mātṛ") and not is_agent_tr("svasṛ")
    assert "namati" in undo_natva("pra", "ṇamati")
    assert "sthitam" in undo_satva("prati", "ṣṭhitam")
    assert "durmanas" in undo_initial_vrddhi("daurmanas")
    assert "loka" in undo_initial_vrddhi("lauka")
    assert undo_initial_vrddhi("dhārma")[0] == "dharma" and "kṛṣṇa" in undo_initial_vrddhi("kārṣṇa")   # ār: a + r before ṛ
    assert "nyāya" in undo_initial_vrddhi("naiyāya") and "vyākaraṇa" in undo_initial_vrddhi("vaiyākaraṇa")   # Pāṇini 7.3.3
    assert "svasti" in undo_initial_vrddhi("sauvasti") and "dvāra" in undo_initial_vrddhi("dauvāra")
    assert ("yābhiḥ", "jñā") not in external_sandhi_cands("yābhijñā", 5)   # -bhi for -bhiḥ is a reading of an unknown form (bhs.py) only
    assert ("niḥ", "roga") in compound_junction_variants("nī", "roga")
    assert ("mahā", "ṛṣi") in compound_junction_variants("mahar", "ṣi")
    assert ("eka", "bhūta") in compound_junction_variants("ekī", "bhūta")
    assert ("punar", "ramate") in external_sandhi_cands("punāramate", 3)
    assert ("antaḥ", "śauṣiryam") in external_sandhi_cands("antaḥśauṣiryam", 4)
    assert ("kṛpā", "ātmaka") in compound_junction_variants("kṛpā", "tmaka")   # 6.1.101: ā + ā as well as a + ā
    assert {"aṅga", "mukha", "keśa"} <= SVANGA_FEM_I                          # 4.1.54–55 and the vārttika: tanvaṅgī, candramukhī


def test_senseless_entries():
    from kavi.cologne import Cologne
    for body in ("[niravadya, nt., a high number: LV 〔148.7, 8〕 (prose) …]", "niṣprapañca, see prapañca.", "kṛpā (ā), f., see s.v. below.",
                 "amba See ambā.", "buddha buddhi. See cols. 2 and 3.", "vi-śaya &c. See under vi-√ śī.", "manas [cf. Gk. μένος; Lat. Miner-va.]"):
        assert Cologne.senseless(body), body                          # a rejected reading, a bare cross-reference, a line of cognates
    for body in ("nir—avadya mf(ā)n. unblamable, unobjectionable, Up.; MBh. &c.", "kṛpā f. (g. bhidādi) pity, tenderness, compassion",
                 "viṣaya (= Skt.), range, sphere; on two somewhat dubious uses of the word in Laṅk 〔2.7〕 and 13 see s.vv. pratyātma",
                 "mogha m. a fence, hedge, L."):
        assert not Cologne.senseless(body), body


@pytest.mark.skipif(not HAVE_DATA, reason="Sanskrit data not installed (kavi setup --sanskrit)")
def test_lexicon_words():
    from kavi.sanskrit import SanskritLexicon, key_variants
    assert "Darmas" in key_variants("dharmaḥ") and "budDAnAm" in key_variants("buddhānāṃ") and "tAn" in key_variants("tāṃś")
    lx = SanskritLexicon(DATA)
    a = lx.analyse("viharati")
    assert a.headwords[0].lemma == "viharati" and a.headwords[0].pos == "pr" and "pr 3rd sg" in a.headwords[0].parses
    a = lx.analyse("bodhisattvaḥ")
    assert a.headwords[0].lemma == "bodhisattva" and "masc nom sg" in a.headwords[0].parses and a.headwords[0].kind == "honorific"
    a = lx.analyse("anutpannā")
    assert a.headwords[0].pos == "pp" and a.headwords[0].construction.startswith("na + utpanna")
    a = lx.analyse("mayā")
    assert a.headwords[0].lemma == "aham" and a.headwords[0].pos == "pron"
    a = lx.analyse("ekasmin")
    assert a.headwords[0].lemma == "eka" and "loc sg" in a.headwords[0].parses[0]
    a = lx.analyse("bodhisatvo")
    assert a.headwords[0].lemma == "bodhisattva" and "2.84" in a.note
    a = lx.analyse("prajñāpāramitācaryāṃ")
    assert a.headwords[0].construction.startswith("prajñā + pāramitā + cary")
    a = lx.analyse("kaścit")
    assert a.headwords[0].lemma == "kaścit" and a.headwords[0].pos == "pron" and a.headwords[0].construction == "kim + cit"
    a = lx.analyse("nāvidyā")                                        # two words: the particle and the term, which stays whole
    assert not a.headwords and a.splits[0].parts == ["na", "avidyā"]
    a = lx.analyse("vedanā-saṃjñā-saṃskāra-vijñānaṃ")                # a hyphenated compound is one word with its members
    assert a.headwords[0].construction == "vedanā + saṃjñā + saṃskāra + vijñāna"
    a = lx.analyse("tadyathā")
    assert a.headwords[0].pos == "ind" and a.headwords[0].construction == "tad + yathā"
    a = lx.analyse("amithyātvāt")
    assert a.headwords[0].construction == "na + mithyā + tva" and a.headwords[0].parses == ["nt abl sg"]
    a = lx.analyse("āryāvalokiteśvaro")                             # an epithet and a name: one name
    assert a.headwords[0].kind == "name" and not a.headwords[0].construction
    a = lx.analyse("rūpam")                                          # the dictionary's gender first
    assert a.headwords[0].pos == "nt" and a.headwords[0].parses[0] == "nt nom sg"
    a = lx.analyse("tathāgatāyārhate")                              # two inflected words, not a compound of scraps
    assert not a.headwords and a.splits[0].parts == ["tathāgatāya", "arhate"]
    a = lx.analyse("bodhi")                                          # the hybrid vocative in -i
    assert a.headwords[0].lemma == "bodhi" and "fem voc sg" in a.headwords[0].parses
    # the Diamond Sūtra's lessons (2026-11-02)
    a = lx.analyse("samanupaśyati")                                  # a prefixed verb the kosha lacks: sam + anu + paśyati
    assert a.headwords[0].lemma == "samanupaśyati" and a.headwords[0].pos == "pr" and "pr 3rd sg" in a.headwords[0].parses
    a = lx.analyse("paryavāpnuyāt")                                  # two prefixes: pary + av + āpnoti
    assert a.headwords[0].lemma == "paryavāpnoti" and a.headwords[0].pos == "opt"
    a = lx.analyse("arhate")                                         # an honorific is a noun, not the participle of arhati
    assert a.headwords[0].lemma == "arhat" and a.headwords[0].pos in ("masc", "adj") and a.headwords[0].kind == "honorific"
    a = lx.analyse("subhūte")                                        # the disciple, masculine, before the adjective subhūta
    assert a.headwords[0].lemma == "subhūti" and a.headwords[0].kind == "name" and a.headwords[0].parses == ["masc voc sg"]
    a = lx.analyse("anāthapiṇḍadasya")                               # a name stays whole, not na + nātha + piṇḍada
    assert a.headwords[0].kind == "name" and not a.headwords[0].construction
    a = lx.analyse("bhagavan")
    assert a.headwords[0].lemma == "bhagavat" and a.headwords[0].pos == "masc" and a.headwords[0].parses == ["masc voc sg"]
    a = lx.analyse("mahān")                                          # a strong form of mahat the kosha lacks
    assert a.headwords[0].lemma == "mahat" and "masc nom sg" in a.headwords[0].parses
    a = lx.analyse("sa")                                             # saḥ before a consonant: the nominative, not only the vocative
    assert a.headwords[0].lemma == "tad" and a.headwords[0].parses[0] == "masc nom sg"
    a = lx.analyse("āha")                                            # the perfect used as a present, as the author writes it
    assert a.headwords[0].lemma == "āha" and a.headwords[0].pos == "perf"
    a = lx.analyse("yāvaṃtaḥ")                                       # yāvat the adjective; the particle only when spelt so
    assert a.headwords[0].lemma == "yāvat" and a.headwords[0].pos == "adj"
    a = lx.analyse("sārdham")
    assert a.headwords[0].pos == "ind"
    a = lx.analyse("satvasaṃjñā")                                    # the member sattva (not satvan), the noun saṃjñā
    assert a.headwords[0].construction == "sattva + saṃjñā"
    a = lx.analyse("adhātuḥ")                                        # na + dhātu before two chance words
    assert a.headwords[0].construction == "na + dhātu"
    a = lx.analyse("upasaṃkkramya")
    assert a.headwords[0].pos == "abs" and a.headwords[0].lemma == "upasaṃkrāmati"
    # Pāṇinian rules & DSBC compound/sandhi tests
    a = lx.analyse("tadeva")
    assert a.splits[0].parts == ["tad", "eva"]
    a = lx.analyse("parakṛtam")
    assert a.headwords[0].construction == "para + kṛta + ta" and a.headwords[0].pos == "pp"
    a = lx.analyse("kiṃcit")
    assert a.headwords[0].lemma == "kaścit" and a.headwords[0].pos == "pron" and a.headwords[0].construction == "kim + cit"
    for agent_form, stem in [("kartā", "kartṛ"), ("gantā", "gantṛ"), ("bhoktā", "bhoktṛ")]:
        a = lx.analyse(agent_form)
        assert a.headwords[0].lemma == stem and a.headwords[0].pos == "masc" and "masc nom sg" in a.headwords[0].parses
    a = lx.analyse("utpādotpādamutpādo")
    assert a.splits[0].parts == ["utpādotpādam", "utpādo"]
    a = lx.analyse("abdhātuḥ")
    assert a.headwords[0].construction == "ap + dhātu"
    a = lx.analyse("kāyasyāntaḥśauṣiryamabhinirvartayati")
    assert a.splits[0].parts == ["kāyasya", "antaḥ", "śauṣiryam", "abhinirvartayati"]
    a = lx.analyse("bhagavānāyusmantamānandamāmantrayate")
    assert a.splits[0].parts == ["bhagavān", "āyusmantam", "ānandam", "āmantrayate"]
    a = lx.analyse("pṛthivyaptejovāyvākāśaṛtudhātusamavāyād")
    assert a.headwords[0].construction == "pṛthivī + ap + tejas + vāyu + ākāśa + ṛtu + dhātu + samavāya"
    # the code review of 2026-11-13: general rules, each checked over the Heart, the Diamond and the Mūlamadhyamakakārikā
    for form, lemma, prefix in [("adhyabhāṣata", "adhibhāṣate", "adhi"), ("pratyabhāṣata", "pratibhāṣate", "prati"), ("anvagacchat", "anugacchati", "anu")]:
        h = lx.analyse(form).headwords[0]                            # the prefix in its dictionary form, not adhy-bhāṣate
        assert h.lemma == lemma and h.pos == "imperf" and f"prefixed {prefix}-" in h.grammar, (form, h.lemma, h.grammar)
    assert lx.analyse("paryavāpnuyāt").headwords[0].lemma == "paryavāpnoti"
    for form in ("kimapi", "kamapi"):                                # kim + api: no lemma kaśapi
        h = lx.analyse(form).headwords[0]
        assert h.lemma == "kimapi" and h.pos == "pron" and h.construction == "kim + api"
    for stem in ("daurmanasya", "saumanasya", "rahasya", "phena", "śyena"):   # stems that end like a case form
        assert lx._nominal(stem), stem
    assert not lx._nominal("tasmāt") and not lx._nominal("tasya")
    a = lx.analyse("śokaparidevaduḥkhadaurmanasyopāyāsāḥ")
    assert a.headwords[0].construction == "śoka + parideva + duḥkha + daurmanasya + upāyāsa"
    a = lx.analyse("aniruddhaḥ")                                     # the disciple in the masculine singular
    assert a.headwords[0].kind == "name"
    a = lx.analyse("aniruddhā")                                      # the Heart Sūtra's anutpannā aniruddhā: the negated participle
    assert a.headwords[0].kind == "" and a.headwords[0].pos == "pp" and a.headwords[0].construction == "na + niruddha + ta"
    a = lx.analyse("sumeravaḥ")                                      # a name that is nothing else keeps its plural
    assert a.headwords[0].kind == "name"
    for form in ("nagaram", "vihāraḥ", "piṇḍāya"):                   # everyday words are no technical terms
        assert lx.analyse(form).headwords[0].kind == "", form
    for form, construction in [("sarvaduḥkhapraśamanaḥ", "sarva + duḥkha + praśamana"), ("buddhacakṣuḥ", "buddha + cakṣus"),
                               ("mahāpuruṣalakṣaṇaiḥ", "mahā + puruṣa + lakṣaṇa"), ("svaparātmānau", "sva + parātman"),
                               ("mahānagarīṃ", "mahā + nagarī"), ("anupadhiśeṣe", "na + upadhi + śeṣa"), ("akarmakaḥ", "na + karmaka")]:
        h = lx.analyse(form).headwords[0]                            # a describing compound keeps its members; a negation is shown
        assert h.kind == "" and h.construction == construction, (form, h.kind, h.construction)
    assert lx.analyse("yābhijñā").splits[0].parts == ["yā", "abhijñā"]
    assert lx.analyse("evātmeti").splits[0].parts == ["eva", "ātmā", "iti"]
    assert lx.analyse("pātracīvaramādāya").splits[0].parts == ["pātracīvaram", "ādāya"]
    first = lx._resolve("tathāgatasya")                              # the memoised lookups hand out their own lists
    first[0].clear()
    assert lx._resolve("tathāgatasya")[0] and lx._by_model("tathāgatasya") == lx._by_model("tathāgatasya")


@pytest.mark.skipif(not HAVE_DATA, reason="Sanskrit data not installed (kavi setup --sanskrit)")
def test_stotra_lessons():
    """Rāhulabhadra's Prajñāpāramitāstotra (2026-11-13): general rules, each checked over the Heart, the Diamond, the
    Mūlamadhyamakakārikā and the stotra."""
    from kavi.sanskrit import SanskritLexicon
    lx = SanskritLexicon(DATA)
    h = lx.analyse("'mite").headwords[0]                              # the participle's own stem (not ānta), the negation's own entry
    assert h.lemma == "amita" and h.pos == "pp" and h.construction == "na + mita + ta" and "unmeasured" in h.meaning
    assert h.grammar.startswith("pp of māti") and "want" not in lx.analyse("amanti").headwords[0].meaning   # amati the verb, not amati f. "want"
    for form, parts in [("sudurbodhāsi", ["sudurbodhā", "asi"]), ("anuyātāsi", ["anuyātā", "asi"]), ("gambhīrāsi", ["gambhīrā", "asi"]),
                        ("tasyāmba", ["tasya", "amba"]), ("ceha", ["ca", "iha"])]:
        a = lx.analyse(form)                                         # a feminine in -ā + asi; a chance verb in the 2nd person is no reading
        assert not a.headwords and a.splits[0].parts == parts, (form, [x.stem for x in a.headwords], [x.parts for x in a.splits[:2]])
    assert lx.analyse("asi").headwords[0].lemma == "asti"
    h = lx.analyse("amba").headwords[0]
    assert h.lemma == "ambā" and h.parses == ["fem voc sg"] and "mother" in h.meaning
    assert lx.analyse("avagamyatām").headwords[0].lemma == "avagamyate"   # a third person stays a verb
    for form, construction, parse in [("buddhadharmapuraḥsarīm", "buddha + dharma + puraḥsara", "fem acc sg"),
                                      ("sarvānavadyāṅgi", "sarva + na + avadya + aṅga", "fem voc sg"),
                                      ("kṛpātmakāḥ", "kṛpā + ātmaka", "masc nom pl")]:
        h = lx.analyse(form).headwords[0]                            # mf(ī)n. feminines, -aṅgī, ā + ā, a negation opened once
        assert h.construction == construction and parse in h.parses, (form, h.construction, h.parses)
    h = lx.analyse("śatatamīm").headwords[0]                         # an ordinal's feminine in -ī
    assert h.lemma == "śatatama" and h.construction == "" and "fem acc sg" in h.parses
    h = lx.analyse("sarvavāgviśayātītāṃ").headwords[0]               # vāg- is vāc; the participle atīta before a dual imperative of atyeti
    assert h.construction == "sarva + vāc + viśaya + atīta + ta" and h.parses == ["fem acc sg"]
    assert lx.analyse("anavadyaḥ").headwords[0].construction == "na + avadya"
    assert lx.analyse("arhatāṃ").headwords[0].lemma == "arhat" and lx.analyse("vyākhyāto").headwords[0].pos == "pp"
    for form, verb in [("kṛtam", "karoti"), ("jātasya", "jāyate"), ("vidyamānaṃ", "vidyate"), ("siddhaḥ", "sidhyati"), ("smṛtam", "smarati")]:
        assert lx.analyse(form).headwords[0].grammar.startswith(f"p{'rp' if form.startswith('vidya') else 'p'} of {verb}"), (form, lx.analyse(form).headwords[0].grammar)
    assert lx.analyse("parinirvāpito").headwords[0].lemma == "parinirvāpita"
    assert lx.analyse("tenocyata").splits[0].analyses[1].headwords[0].lemma == "ucyate"   # e written a before a vowel: the common verb
    assert lx.analyse("sarvopalambhopaśamaḥ").headwords[0].construction == "sarva + upalambha + upaśama"
    h = lx.analyse("jarāmaraṇaduḥkhādi").headwords[0]               # a compound that ends in ādi (the noun, not the chance aorist of ādyate), as the author's page has it
    assert h.compound_construction == "jarā + maraṇa + duḥkha + ādi" and "nt nom sg" in h.parses, (h.compound_construction, h.parses)
    assert lx.analyse("darśanādi").headwords[0].compound_construction == "darśana + ādi"
    for stem, sense in [("niravadya", "unblamable"), ("niṣprapañca", "expansion"), ("kṛpā", "pity"), ("sattva", "being"), ("loka", "connected with roka"),
                        ("manas", "mind"), ("ātman", "breath"), ("anya", "other"), ("buddha", "awakened"), ("agni", "fire"),
                        ("dharma", "normally m. as in Skt."), ("prapañca", "hard to define"), ("saṃskāra", "Pali saṃkhāra")]:   # the last three: Edgerton's own entries are still the first
        assert sense in lx._meaning(stem)[0], (stem, lx._meaning(stem)[0][:80])
    assert lx.analyse("sarpo").headwords[0].pos == "masc"            # a line of cognates is no sense under a gender


def test_junction_marks_without_data():
    """An edition's circumflexed sandhi vowels (Ye Shaoyong's Mūlamadhyamakakārikā, 2011): the plain vowel for a lookup, and the cuts a mark allows."""
    from kavi.language import junction_marked, plain_sandhi
    from kavi.sanskrit import as_printed, marked_cuts, normalise
    assert plain_sandhi("nâpi naîva pratītyêmān itîme nôtpadyate sādhûktam") == "nāpi naiva pratītyemān itīme notpadyate sādhūktam"
    assert plain_sandhi("nāmâikonaviṃśatitamaṃ") == "nāmaikonaviṃśatitamaṃ" and plain_sandhi("Nâpi") == "Nāpi"
    assert plain_sandhi("bhāi rājā") == "bhāi rājā"                             # a text without the marks is unchanged
    assert normalise("Nâpi,") == "nāpi" and as_printed("Nâpi,") == "nâpi" and as_printed("’stîty") == "astîty"
    assert junction_marked("na dvābhyāṃ nâpy ahetutaḥ")                         # macrons and circumflexes: the circumflex marks a junction
    assert not junction_marked("Tathâgata nirvâna") and not junction_marked("tathāgataḥ")   # an old romanisation's â is ā; a text without marks
    assert marked_cuts("nâpi") == [["na", "api"], ["na", "āpi"], ["nā", "api"], ["nā", "āpi"]]
    assert ["tathā", "eva", "ādhipateyaṃ"] in marked_cuts("tathaîvâdhipateyaṃ") and ["nāma", "ekonaviṃśatitamaṃ"] in marked_cuts("nāmâikonaviṃśatitamaṃ")
    assert ["nirmimīta", "ṛddhisaṃpadā"] in marked_cuts("nirmimītârddhisaṃpadā") and ["na", "ārabhyate"] in marked_cuts("nârabhyate")   # a + ṛ, and a + ā before r
    assert ["pratītya", "imān"] in marked_cuts("pratītyêmān") and ["jātu", "upapadyate"] in marked_cuts("jātûpapadyate") and ["na", "utpadyate"] in marked_cuts("nôtpadyate")


@pytest.mark.skipif(not HAVE_DATA, reason="Sanskrit data not installed (kavi setup --sanskrit)")
def test_junction_marks():
    """In an edition that marks where two words have met in a vowel, a marked word is cut at its marks and a word without a mark is never cut."""
    from kavi.interlinear import analyse_tokens
    from kavi.language import set_language
    from kavi.sanskrit import SanskritLexicon
    lx = SanskritLexicon(DATA)
    set_language(lx)
    lx.junction_marks = True
    for word, parts in [("nâpi", ["na", "api"]), ("nâpy", ["na", "apy"]), ("câpy", ["ca", "apy"]), ("evâyaṃ", ["eva", "ayaṃ"]), ("cêty", ["ca", "ity"]),
                        ("nâsti", ["na", "asti"]), ("nâstîti", ["na", "asti", "iti"]), ("nôtpadyate", ["na", "utpadyate"]), ("nâtmā", ["na", "ātmā"]),
                        ("saîva", ["sā", "eva"]),                                              # sa before a vowel stands in hiatus: sā
                        ("tathaîvâdhipateyaṃ", ["tathā", "eva", "ādhipateyaṃ"]), ("kalpanâtrôpapadyate", ["kalpanā", "atra", "upapadyate"]),
                        ("nirmimītârddhisaṃpadā", ["nirmimīta", "ṛddhisaṃpadā"]),               # a + ṛ
                        ("nāmaîkādaśamaṃ", ["nāma", "ekādaśamaṃ"]),                            # a part between two marks is one word: not eka + adaśamaṃ
                        ("gantâtha", ["gantā", "atha"]), ("’stîty", ["asti", "ity"])]:
        a = lx.analyse(word)
        assert not a.headwords and a.splits and a.splits[0].parts == parts, (word, [s.parts for s in a.splits], [h.stem for h in a.headwords])
    for word, construction in [("buddhānuśāsanam", "buddha + anuśāsana"), ("pūrvāparasahakramāḥ", "pūrvāpara + saha + krama"),
                               ("tathāgataparīkṣā", "tathāgata + parīkṣā"), ("darśanādi", "darśana + ādi"),
                               ("jarāmaraṇaduḥkhādi", "jarā + maraṇa + duḥkha + ādi")]:
        a = lx.analyse(word)                                                    # one word or a compound: the edition would have marked a junction of two words
        assert a.headwords and (a.headwords[0].compound_construction or a.headwords[0].construction) == construction, (word, a.headwords[:1], [s.parts for s in a.splits])
        assert not any(s.source == "sandhi" for s in a.splits), (word, [s.parts for s in a.splits])
    assert lx.analyse("nāstitvaṃ").headwords[0].stem == "nāstitva" and lx.analyse("anupaśyasi").headwords[0].pos == "pr"
    tokens = analyse_tokens(lx, "na svato nâpi parato na dvābhyāṃ nâpy ahetutaḥ")
    assert [t.surface for t in tokens] == ["na", "svato", "na", "api", "parato", "na", "dvābhyāṃ", "na", "apy", "ahetutaḥ"], [t.surface for t in tokens]
    assert tokens[2].src == "nâpi" and tokens[3].src == "nâpi" and tokens[7].src == "nâpy"
    lx.junction_marks = False                                                   # a text with no such marks: the plain spelling is read as before
    assert lx.analyse("pakṣo").headwords[0].stem == "pakṣa"                     # the thesis (pakṣaḥ), not an address to the nāga king Pakṣu
    assert lx.analyse("subhūte").headwords[0].kind == "name" and lx.analyse("ānanda").headwords[0].kind == "name"   # a name's vocative stays where no well-known nominative competes
    assert lx.analyse("nâpi").splits[0].parts == ["na", "api"]                  # nāpi, by the table of pairs


@pytest.mark.skipif(not HAVE_DATA, reason="Sanskrit data not installed (kavi setup --sanskrit)")
def test_heart_sutra_compounds():
    from kavi.sanskrit import SanskritLexicon
    lx = SanskritLexicon(DATA)
    a1 = lx.analyse("cittāvaraṇanāstitvād")
    assert a1.headwords and a1.headwords[0].stem == "cittāvaraṇanāstitva"
    assert a1.headwords[0].compound_construction == "citta + āvaraṇa + nāstitva"
    a2 = lx.analyse("prajñāpāramitāhṛdayaṃ")
    assert a2.headwords and a2.headwords[0].stem == "prajñāpāramitāhṛdaya"
    assert a2.headwords[0].compound_construction == "prajñā + pāramitā + hṛdaya"


@pytest.mark.skipif(not HAVE_DATA, reason="Sanskrit data not installed (kavi setup --sanskrit)")
def test_diamond_sutra_lexicon_sandhi_and_bhs():
    from kavi.sanskrit import SanskritLexicon
    lx = SanskritLexicon(DATA)
    # Cologne fixes: decimal Lbody, homonym without space, BHS Skt. gender, L.-only gloss
    assert "kṣānti-vādin" in lx.analyse("kṣāntivādin").headwords[0].meaning
    bhag = lx.analyse("bhagavat").headwords[0]
    assert bhag.pos == "masc" and "possessing fortune" in bhag.meaning
    assert "in comp. for mahat" in lx.analyse("mahā").headwords[0].meaning
    assert "masc nom sg" in lx.analyse("ucchedaḥ").headwords[0].parses
    assert "to be completely" in lx.analyse("parinirvāpayitavyāḥ").headwords[0].meaning
    # Sandhi pairs, enclitic ena, and tor li (-l -> -n)
    for word, parts in [("cāpy", ["ca", "api"]), ("nedaṃ", ["na", "idam"]), ("nāmāyaṃ", ["nāma", "ayaṃ"]),
                        ("cainaṃ", ["ca", "enaṃ"]), ("vāgacchati", ["vā", "āgacchati"]),
                        ("saivāpāramitā", ["sa", "eva", "apāramitā"]),
                        ("dvātṛṃśanmahāpuruṣalakṣaṇānīti", ["dvātṛṃśat", "mahāpuruṣalakṣaṇāni", "iti"])]:
        a = lx.analyse(word)
        assert not a.headwords and a.splits and a.splits[0].parts == parts, (word, a.headwords[:1], [s.parts for s in a.splits[:2]])
    assert lx.analyse("bhagaval").headwords[0].lemma == "bhagavat"
    assert lx.analyse("gaṃgānadīvālukopamāl").headwords[0].compound_construction == "gaṅgā + nadī + vāluka + upama"
    # Compounds & single words preserved against false splits
    assert lx.analyse("tāvaṃtya").headwords[0].stem == "tāvat"
    assert lx.analyse("rūpakāyapariniṣpattyā").headwords[0].compound_construction == "rūpa + kāya + pariniṣpatti"
    assert lx.analyse("vināśaḥ").headwords[0].stem == "vināśa"
    assert lx.analyse("sarvasaṃjñā").headwords[0].compound_construction == "sarva + saṃjñā"
    assert lx.analyse("paścimikāyaṃ").headwords[0].stem == "paścimika"
    assert lx.analyse("paramapāramitā").headwords[0].compound_construction == "parama + pāramitā"
    assert lx.analyse("pūrvāhṇakālasamaye").headwords[0].compound_construction == "pūrva + āhna + kāla + samaya"
    assert lx.analyse("agrayānasaṃprasthitānāṃ").headwords[0].compound_construction == "agra + yāna + saṃprasthita"
    assert lx.analyse("śreṣṭhayānasaṃprasthitānāṃ").headwords[0].compound_construction == "śreṣṭha + yāna + saṃprasthita"
    assert lx.analyse("bodhisatvayānasaṃprasthitair").headwords[0].compound_construction == "bodhi + sattva + yāna + saṃprasthita"
    assert lx.analyse("gaṃgānadyāṃ").headwords[0].compound_construction == "gaṅgā + nadī"
    # BHS verb and vocative morphology
    assert lx.analyse("bhāṣeyaṃ").headwords[0].lemma == "bhāṣate" and lx.analyse("bhāṣeyaṃ").headwords[0].pos == "opt"
    assert lx.analyse("acchetsīn").headwords[0].lemma == "chinatti" and lx.analyse("acchetsīn").headwords[0].pos == "aor"
    assert lx.analyse("abhū").headwords[0].lemma == "bhavati" and lx.analyse("abhū").headwords[0].pos == "aor"
    assert lx.analyse("jānituṃ").headwords[0].lemma == "jānāti" and lx.analyse("jānituṃ").headwords[0].pos == "inf"
    assert lx.analyse("deśetvā").headwords[0].lemma == "deśayati" and lx.analyse("deśetvā").headwords[0].pos == "abs"
    assert lx.analyse("bhagavaṃ").headwords[0].lemma == "bhagavat" and lx.analyse("bhagavaṃ").headwords[0].parses == ["masc voc sg"]


