"""Interlinear translation: four lines per sentence.

1. the Pāḷi sentence (numbered as in the source, or by paragraph and sentence);
2. the grammatical analysis, one token per isolated word, in the symbols of the textbook
   (gender, number, ending for a nominal; voice, number, person, tense for a verb) with the dictionary
   lemma in parentheses: ``🚹⨀①(bhagavant) 🟢⨀🤟▶️(viharati)``;
3. the glosses, one per token, separated by bars;
4. the literal translation, rearranged into a normal English sentence.

The Digital Pāḷi Dictionary supplies every candidate parse of every word (sandhi resolved with its own
sandhi entries and the deconstructor); a model chooses among those candidates, glosses each word in the
chosen form and translates the sentence, answering in JSON; a choice outside the candidates falls back to
the first candidate, so the analysis line never says what the dictionary does not. The checker then applies
the house conventions (names, honorifics, technical terms, particles, tense) to the translation line.

This module holds the tokens, the candidate parses, the prompt and the answer's parser; the document is
driven by ``pipeline.Translator``.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path

from .cologne import nasal_variants
from .dpd import DPD, Analysis, Headword, VERB_POS, normalise, parse_words
from .grammar import to_symbol
from .language import LANGUAGE, PRONOUNS, SANDHI_MARKS, particles, plain_sandhi, senses
from .lint import _clean_dict_gloss, fold_runs
from .segment import PH_RE, split_sentences

NIGGAHITA = str.maketrans({"ṃ": "ṁ"})


def modern(text: str) -> str:
    """The niggahīta written ṁ, the modern spelling the textbook uses (the DPD keeps ṃ); Sanskrit keeps ṃ."""
    return text.translate(NIGGAHITA) if LANGUAGE["niggahita"] else text


VOICE_SYMBOL = {"act": "🟢", "reflx": "🔵", "pass": "🔴", "caus": "🟠"}
TADDHITA = {"tva", "tā", "ka", "ika", "in", "vat", "mat", "maya", "tara", "tama", "ya"}
GENDERS = ("masc", "fem", "nt", "x")
CASES = ("nom", "acc", "instr", "dat", "abl", "gen", "loc", "voc")
NUMBERS = ("sg", "pl", "dual")
TENSES = ("pr", "aor", "fut", "imp", "opt", "cond", "imperf", "perf", "pfut", "bened")
PERSONS = ("1st", "2nd", "3rd")
NOMINAL_RE = re.compile(r"(?:(masc(?: fem)?(?: & nt)?|masc fem & nt|fem(?: & nt)?|nt|x)\s+)?(nom|acc|instr|dat|abl|gen|loc|voc)\s+(sg|pl|dual)\b")
VERB_RE = re.compile(r"(?:(reflx)\s+)?(pr|aor|fut|imp|opt|cond|imperf|perf|pfut|bened)\s+(1st|2nd|3rd)\s+(sg|pl|dual)\b")
PERSON_RE = re.compile(r"\b(1st|2nd|3rd)\s+(nom|acc|instr|dat|abl|gen|loc|voc)\s+(sg|pl|dual)\b")
OF_RE = re.compile(r"\bof (\S+?)(?:[,;]|$)")                        # "abs of upasaṃkrāmati; BHS § 2.64 …": the lemma stops at the note
ENDINGS = {"a", "ā", "aṃ", "o", "e", "i", "ī", "u", "ū", "ena", "assa", "smiṃ", "mhi", "mhā", "smā", "āya", "āyaṃ", "ehi", "ānaṃ", "esu", "āni", "ehi"}
PUNCT_KEEP = ",;:"
WORD_CHARS = "A-Za-zĀāĪīŪūṂṃṀṁṄṅÑñṬṭḌḍṆṇḶḷṚṛṜṝḸḹŚśṢṣḤḥÂâÎîÛûÊêÔô’‘'"       # with an edition's circumflexed sandhi vowels (nâpi)
TOKEN_RE = re.compile(rf"[{WORD_CHARS}]+|[{PUNCT_KEEP}]")
TOKEN_RE_SA = re.compile(rf"[{WORD_CHARS}]+(?:-[{WORD_CHARS}]+)+|[{WORD_CHARS}]+|[{PUNCT_KEEP}]")   # vedanā-saṃjñā-…: one compound
ENGLISH_STOP = {"the", "of", "and", "to", "in", "is", "a", "that", "this", "it", "for", "with", "as", "on", "by", "are", "be"}


# --------------------------------------------------------------------------------------
# Parses and their symbols
# --------------------------------------------------------------------------------------


@dataclass
class Parse:
    kind: str                  # noun | verb | pron | ind | prefix | affix | unknown | punct
    lemma: str = ""            # the dictionary form shown in parentheses (ṁ spelling)
    gender: str = ""
    case: str = ""
    number: str = ""
    person: str = ""
    tense: str = ""
    voice: str = ""
    affix: str = ""            # ta, anta, tvā, tuṁ … (participles, absolutives, infinitives)
    members: list[str] = field(default_factory=list)      # compound members, lemma forms
    pos: str = ""
    meaning: str = ""
    headword: Headword | None = None

    def symbols(self) -> str:
        s = to_symbol
        if self.kind == "punct":
            return self.lemma
        if self.kind == "unknown":
            return f"?({self.lemma})"
        if self.kind == "ind":
            if LANGUAGE["code"] == "sa" and self.members:              # tadyathā: ⏏️🆎(tad+yathā), the author's form
                return "⏏️🆎(" + "+".join(self.members) + ")"
            return f"⏏️({self.lemma})"
        if self.kind == "prefix":
            return f"🔼({self.lemma})"
        if self.kind == "affix":
            if LANGUAGE["code"] == "sa" and self.members:              # triḥpradakṣiṇīkṛtvā: 🔽(tvā)🆎(tri+pradakṣiṇa+karoti)
                return f"🔽({self.affix})🆎(" + "+".join(self.members) + ")"
            return f"🔽({self.affix})({self.lemma})"
        if self.kind == "verb":
            return (VOICE_SYMBOL.get(self.voice or "act", "🟢") + s.get(self.number, "") + s.get(self.person, "")
                    + s.get(self.tense, "") + f"({self.lemma})")
        core = ""
        if self.kind == "pron":
            core = "*️⃣" + s.get(self.person or "3rd", "")
        gender = "⚧" if (self.kind == "pron" and self.person in ("1st", "2nd")) or self.gender == "x" else s.get(self.gender, "")
        core += gender + s.get(self.number, "") + s.get(self.case, "")
        if self.affix:
            core += f"🔽({self.affix})"
        if self.members:
            return core + "🆎(" + "+".join(self.members) + ")"
        return core + f"({self.lemma})"

    def describe(self) -> str:
        """The parse in words, for the model's candidate list."""
        bits = []
        if self.kind == "pron":
            bits.append("pronoun")
            if self.person:
                bits.append(parse_words(self.person))
        if self.gender and self.gender != "x":
            bits.append(parse_words(self.gender))
        if self.case:
            bits.append(parse_words(self.case))
        if self.number:
            bits.append(parse_words(self.number))
        if self.kind == "verb":
            bits.append(parse_words(self.tense))
            bits.append(parse_words(self.person))
            if self.voice and self.voice != "act":
                bits.append({"reflx": "reflexive", "pass": "passive", "caus": "causative"}[self.voice])
        if self.kind == "affix":
            bits.append("absolutive" if self.affix in ("tvā", "ya", "tvāna") else "infinitive")
        if self.kind == "ind":
            bits.append("indeclinable")
        if self.kind == "prefix":
            bits.append("prefix")
        if self.affix and self.kind == "noun":
            bits.append({"ta": "past participle", "anta": "present participle", "māna": "present participle",
                         "tabba": "potential participle", "anīya": "potential participle"}.get(self.affix, f"affix {self.affix}"))
        if self.members:
            bits.append("compound of " + " + ".join(self.members))
        return ", ".join(b for b in bits if b)

    @property
    def key(self) -> tuple:
        return (self.kind, self.lemma, self.gender, self.case, self.number, self.person, self.tense, self.voice, self.affix)


def _genders(text: str) -> list[str]:
    if "masc fem & nt" in text or text.strip() == "x":
        return ["masc", "fem", "nt"] if "masc fem" in text else ["x"]
    out = []
    for g in ("masc", "fem", "nt"):
        if re.search(rf"\b{g}\b", text):
            out.append(g)
    return out or [""]


def compound_members(h: Headword) -> list[str]:
    """The members of a compound headword in lemma form: the DPD's morphological construction when it is two or
    more plain words, else its compound construction (inflected members stripped of their endings)."""
    if not h.compound_type and "comp" not in (h.grammar or ""):
        return []
    # the morphological construction first: "avijjā + paccaya + ā", "anuloma + paṭiloma + aṃ" — lemma members, then the ending
    for alt in (h.construction or "").split("|"):
        parts = [p.strip() for p in alt.split(" + ")]
        while len(parts) > 2 and (len(parts[-1]) <= 2 or parts[-1] in ENDINGS or parts[-1] in TADDHITA
                                  or (h.pos in ("pp", "prp", "ptp") and parts[-1] in ("ta", "māna", "anta", "at", "tavya", "anīya", "ya", "tavat"))):
            parts.pop()
        if len(parts) >= 2 and all(re.fullmatch(r"[a-zāīūṃṅñṭḍṇḷ]+", p) for p in parts):
            return [modern(p) for p in parts]
    cc = h.compound_construction or ""
    if not cc:
        return []
    cc = re.sub(r"<b>[^<]*</b>", "", cc)
    parts = [p.strip() for p in (re.split(r"\s+ca(?:\s+|$)", cc) if "dvanda" in h.compound_type else cc.split(" + "))]
    parts = [modern(p) for p in parts if p]
    return parts if len(parts) >= 2 else []


def _affix(h: Headword, surface: str) -> str:
    if h.pos == "abs":
        return "ya" if surface.endswith("ya") and not surface.endswith("tvā") else ("tvāna" if surface.endswith("tvāna") else "tvā")
    if h.pos == "inf":
        return "tum" if LANGUAGE["code"] == "sa" else "tuṁ"
    if h.pos in ("pp", "prp", "ptp"):
        parts = [re.sub(r"[^a-zāīūṃṅñṭḍṇḷṛśṣ]", "", x) for x in (h.construction or "").split("|")[0].split("+")]
        if h.pos == "prp":
            return "māna" if "māna" in parts else ("at" if "at" in parts else "anta")
        if h.pos == "ptp":
            return next((modern(x) for x in reversed(parts) if x in ("tabba", "anīya", "ṇīya", "ya", "teyya", "tavya")), "tavya" if LANGUAGE["code"] == "sa" else "tabba")
        return next((modern(x) for x in reversed(parts) if x in ("ta", "ita", "na", "ina", "ṇa", "tta", "tavat")), "ta")
    if h.pos in ("masc", "fem", "nt", "adj") and h.construction and " + " in h.construction:
        last = h.construction.split("|")[0].split(" + ")[-1].strip()
        if last in TADDHITA:
            return last
    return ""


def candidates(h: Headword, surface: str) -> list[Parse]:
    """Every parse the DPD allows for this headword as the form ``surface``."""
    g = h.grammar or h.pos
    base = OF_RE.search(g)
    # the base word for an inflected-form headword (bhagavā "nom sg of bhagavant", me "1st acc sg of ahaṃ"), an
    # aorist, absolutive or infinitive ("aor of manasikaroti"); a participle keeps its own lemma (jhāyanta)
    use_base = base is not None and (h.pos in VERB_POS or h.pos in ("abs", "inf") or NOMINAL_RE.search(g) or PERSON_RE.search(g))
    lemma = modern(base.group(1) if use_base else h.stem)
    meaning = "; ".join(m.strip() for m in (h.meaning or h.meaning_2 or "").split(";")[:3])
    members = [] if h.kind == "name" else compound_members(h)          # a place name is not shown as a compound
    common = dict(pos=h.pos, meaning=meaning, headword=h, members=members)
    if h.pos == "sandhi":
        return []
    if h.pos in ("abs", "inf"):
        return [Parse("affix", lemma, affix=_affix(h, surface), **common)]
    if h.pos == "prefix":
        return [Parse("prefix", lemma, **common)]
    if h.pos in ("ind", "idiom", "suffix", "letter", "cs", "ve", "abbrev"):
        abbrev = re.search(r"abbrev of (\S+)", g)                       # ti for iti, va for iva or eva
        out = [Parse("ind", modern(abbrev.group(1) if abbrev else h.stem), **common)]
        m = NOMINAL_RE.search(g)
        if h.pos == "ind" and "adv" in g and base is not None and m:   # sattāhaṃ "adv, acc sg of sattāha": the noun too
            gender = m.group(1) or ("fem" if lemma.endswith(("ā", "i", "ī")) else "masc")
            out.append(Parse("noun", lemma, gender=gender.split()[0], case=m.group(2), number=m.group(3), **common))
        return out
    out: list[Parse] = []
    if h.pos in VERB_POS or h.pos == "verb":
        voice = "caus" if re.search(r"\bcaus\b", g) else "pass" if re.search(r"\bpass\b", g) else ""
        sources = h.parses or [g]
        for p in sources:
            m = VERB_RE.search(p)
            if m:
                out.append(Parse("verb", lemma, number=m.group(4), person=m.group(3), tense=m.group(2),
                                 voice="reflx" if m.group(1) else voice, **common))
        return _dedupe(out)
    pron = h.pos == "pron" or h.stem in PRONOUNS or lemma in PRONOUNS
    affix = _affix(h, surface)
    sources = h.parses or [g]
    for p in sources:
        m = PERSON_RE.search(p)
        if m and pron:
            out.append(Parse("pron", lemma, person=m.group(1), case=m.group(2), number=m.group(3), **common))
            continue
        m = NOMINAL_RE.search(p)
        if not m:
            continue
        genders = _genders(m.group(1) or "")
        if genders == [""] and h.pos in ("masc", "fem", "nt"):
            genders = [h.pos]
        for gender in genders:
            if pron:
                person = "3rd"
                if lemma in ("ahaṁ", "amha", "aham", "asmad"):
                    person = "1st"
                elif lemma in ("tvaṁ", "tumha", "tvam", "yuṣmad"):
                    person = "2nd"
                out.append(Parse("pron", lemma, gender=gender, case=m.group(2), number=m.group(3), person=person, **common))
            else:
                out.append(Parse("noun", lemma, gender=gender, case=m.group(2), number=m.group(3), affix=affix, **common))
    if LANGUAGE["code"] == "sa" and surface.endswith("ā") and lemma.endswith("a"):
        # an a-stem's nominative singular is -aḥ, -o or -a: a form in -ā is not that, but the plural with its visarga lost before a voiced sound
        out.sort(key=lambda p: 1 if p.kind == "noun" and (p.gender, p.case, p.number) in (("masc", "nom", "sg"), ("nt", "nom", "sg")) else 0)
    return _dedupe(out)


def _dedupe(parses: list[Parse]) -> list[Parse]:
    seen: set[tuple] = set()
    out = []
    for p in parses:
        if p.key not in seen:
            seen.add(p.key)
            out.append(p)
    return out


# --------------------------------------------------------------------------------------
# Tokens
# --------------------------------------------------------------------------------------


@dataclass
class Token:
    surface: str                       # as it stands in the text (or the sandhi part)
    key: str                           # lookup key (ṃ spelling)
    analysis: Analysis | None = None
    candidates: list[Parse] = field(default_factory=list)
    chosen: Parse | None = None
    gloss: str = ""
    punct: bool = False
    src: str = ""                      # the word of the text a sandhi or compound split part was cut from
    describing: bool = False           # Stage 2 read it as a vocative that describes the one addressed (Stage 3 writes it `word` (English))

    @property
    def parse(self) -> Parse:
        if self.chosen:
            return self.chosen
        if self.candidates:
            return self.candidates[0]
        if self.punct:
            return Parse("punct", self.surface)
        return Parse("unknown", modern(self.surface))

    @property
    def first(self) -> Parse | None:
        """The lexicon's first reading of the word, or nothing (punctuation, an unknown word)."""
        return self.candidates[0] if self.candidates else None

    @property
    def only_names(self) -> bool:
        """Every reading the dictionary offers for this word is a name."""
        return bool(self.candidates) and all(c.headword is not None and c.headword.kind == "name" for c in self.candidates)


PRIVATIVE_PREFIXES = ("niṣ", "niś", "nis", "nir", "niḥ")       # nis- as the sandhi writes it before a consonant


def privative_rest(stem: str) -> str:
    """niṣprapañca -> prapañca, nirvikalpa -> vikalpa: the word a Sanskrit compound with the privative nis- ends in, which
    the dictionaries list as one headword and so give no members; a glossary term inside it keeps its rendering."""
    for p in PRIVATIVE_PREFIXES:
        if stem.startswith(p) and len(stem) - len(p) >= 4:
            return stem[len(p):]
    return ""


def token_terms(t: "Token", keys=None) -> set[str]:
    """The stems a token stands for: its headword and that headword's compound members (ṃ spelling), so that a
    glossary term is matched as a word or a member, never as a substring (bhava is not in bhavati). ``keys`` (the glossary's
    stems) lets a term that spans adjacent members count as one: sva + bhāva is svabhāva, and its parts are then no terms of
    their own in this word (the longest run first), so the ruling for bhāva is not forced on "intrinsic nature"."""
    heads = []
    if t.chosen and t.chosen.headword:
        heads.append(t.chosen.headword)
    if t.analysis and t.analysis.headwords:
        heads.append(t.analysis.headwords[0])
    out: set[str] = set(t.chosen.members if t.chosen else [])
    runs: list[list[str]] = [list(t.chosen.members)] if t.chosen and len(t.chosen.members) > 1 else []
    if t.analysis and t.analysis.headwords and t.analysis.headwords[0].pos == "ind":
        out.update(h.stem for h in t.analysis.headwords[:3])      # dukkhaṃ: the adverb's entry first, the noun dukkha behind it
    for h in heads:
        out.add(h.stem)
        if h.pos in VERB_POS:                            # bhavati is "bhava + ti": a verbal stem, not the noun bhava
            continue
        if LANGUAGE["code"] == "sa" and (rest := privative_rest(h.stem)):
            out.add(rest)
        for cons in (h.compound_construction, h.construction):
            for alt in re.sub(r"</?b>", "", cons or "").split("|"):
                members = [m.strip() for m in alt.split(" + ") if m.strip()]
                out.update(members)
                if len(members) > 1:
                    runs.append(members)
    def _key_of(s: str) -> str | None:
        k = s.replace("ṁ", "ṃ")
        if k in keys:
            return k
        return next((v for v in nasal_variants(k) if v in keys), None)
    if keys:
        for run in runs:
            fold_runs(out, run, _key_of)
        return {_key_of(x) or x.replace("ṁ", "ṃ") for x in out}
    return {x.replace("ṁ", "ṃ") for x in out}


def adverb_only(stem: str, tokens: list["Token"], keys=None) -> bool:
    """Every occurrence of the term among these words is the instrumental singular of an a-stem (sukhena, bhāvena): an adverb
    of manner as often as a noun, and the glossary's noun would be forced on it."""
    uses = [t for t in tokens if stem in token_terms(t, keys)]
    return bool(uses) and all(
        t.first is not None and t.first.kind == "noun" and t.first.case == "instr"
        and t.first.number == "sg" and t.surface.endswith(("ena", "eṇa")) for t in uses)


def terms_of(tokens, keys=None) -> set[str]:
    """The stems the words of a sentence stand for."""
    return set().union(*(token_terms(t, keys) for t in tokens if not t.punct))


EDITOR_QUERY_RE = re.compile(r"\(\s*[^\s()\[\]]+\s*\?\s*\)|\[\s*[^\s()\[\]]+\s*\?\s*\]")      # (śca ?)  [śca ?]: an editor's doubtful reading
EDITION_MARKER_RE = re.compile(r"\*{0,2}\(\s*\*{0,2}[A-Za-z][A-Za-z.\-]*\s+\d+[a-z]?\*{0,2}\s*\)\*{0,2}")  # *(**Vaidya 119**)*, (Vaidya 119): edition page marker


def tokenise(text: str) -> list[tuple[str, str, bool]]:
    """(surface, lookup key, is_punct) for the words and kept punctuation of a sentence. Quotation marks are
    dropped; a word ending in ``n`` before the closing ``ti`` of a quotation gets its niggahīta back."""
    rx = TOKEN_RE_SA if LANGUAGE["code"] == "sa" else TOKEN_RE
    text = EDITOR_QUERY_RE.sub(lambda m: " " * len(m.group(0)), text)        # an editor's query, (śca ?), is no word of the sentence
    text = EDITION_MARKER_RE.sub(lambda m: " " * len(m.group(0)), text)      # an edition page marker, *(**Vaidya 119**)*, is no word of the sentence
    if LANGUAGE["code"] == "sa":
        text = text.replace("*", "")                                         # editorial restoration italics inside words (ā*rya*satyānāṃ, *sa*tyasūtraṃ)
    raw = [(m.group(0), m.start()) for m in rx.finditer(text)]
    out: list[tuple[str, str, bool]] = []
    for i, (tok, pos) in enumerate(raw):
        if tok in PUNCT_KEEP:
            if out and not out[-1][2] and i + 1 < len(raw) and raw[i + 1][0] not in PUNCT_KEEP:
                out.append((tok, tok, True))
            continue
        word = tok.strip("’‘'")
        if not word or not re.search(r"[a-zāīūṃṅñṭḍṇḷṛśṣḥ]", word.lower()):
            continue
        if LANGUAGE["code"] == "sa" and tok.startswith(("’", "‘", "'")) and not word.startswith("a"):
            word = "a" + word                                 # ’bhūt: the avagraha marks an elided a
        key = plain_sandhi(normalise(word))                   # nâpi is looked up as nāpi; the page keeps the edition's spelling
        nxt = raw[i + 1][0] if i + 1 < len(raw) else ""
        between = text[pos + len(tok): raw[i + 1][1]] if i + 1 < len(raw) else ""
        if nxt.lower() in ("ti", "’ti") and key.endswith("n") and ("”" in between or "'" in between or '"' in between or "’" in between):
            key = key[:-1] + "ṃ"
        out.append((word, key, False))
    while out and out[-1][2]:
        out.pop()
    return out


def _sandhi_parts(h: Headword) -> list[str]:
    """``imassa + uppādā`` from a DPD sandhi headword's construction; ``tu > tv + eva`` gives tu, eva."""
    first = (h.construction or "").split("|")[0]
    parts = []
    for p in first.split(" + "):
        p = p.split(">")[0].strip()
        p = re.sub(r"[^a-zāīūṃṅñṭḍṇḷ]", "", p)
        if p:
            parts.append(p)
    return parts if len(parts) >= 2 else []


def _merge_twins(tokens: list["Token"]) -> None:
    """One candidate for one form of one word (Sanskrit): the same lemma (ṃ and m alike), gender, case and number offered twice is one reading when
    it is the same word spelt twice (samyaksaṃbodhi with ṃ and with m), or a participle beside its adjectival entry (ukta masculine beside the participle
    of √vac: the entry is a neuter noun used as an adjective) or a negated participle beside its entry (aniruddha: na + niruddha): the participle
    analysis stands, and the plainer (shorter) of the two meanings is shown. A noun beside its participle (citta, dāna, nirvāṇa: neuter beside neuter) is
    two readings, and both stay."""
    if LANGUAGE.get("code") != "sa":
        return
    for t in tokens:
        if len(t.candidates) < 2:
            continue
        seen: dict[tuple, "Parse"] = {}
        out: list["Parse"] = []
        for c in t.candidates:
            lemma = c.lemma.replace("ṃ", "m").replace("ṁ", "m")
            if c.kind == "noun" and lemma.endswith("o") and len(lemma) > 4:
                lemma = lemma[:-1] + "a"                   # atrasto beside atrasta: a case ending left on the stem is the same word
            key = (c.kind, lemma, c.gender, c.case, c.number, c.person, c.tense, c.voice)
            keep = seen.get(key)
            if keep is None or c.kind != "noun":
                seen[key] = c
                out.append(c)
                continue
            plain = min((m for m in (keep.meaning, c.meaning) if m), key=len, default="")
            pp = next((x for x in (keep, c) if x.affix), None)
            entry = next((x for x in (keep, c) if not x.affix), None)
            if pp is None:                                 # the same word spelt twice
                keep.meaning = plain
            elif entry is not None and (
                    (entry.headword is not None and entry.headword.pos in ("masc", "fem", "nt") and entry.gender != entry.headword.pos)
                    or (bool(pp.members) and pp.members[0] == "na")):
                pp.meaning = plain                         # the participle stands in place of its entry
                out[out.index(keep)] = pp
                seen[key] = pp
            elif entry is None:
                pass                                       # two participle analyses: the first stands
            else:
                out.append(c)                              # a noun beside its participle (citta, dāna): both stay
        t.candidates = out


def _suffix_apart(tokens: list["Token"]) -> None:
    """An abstract in -tva or -tā is written as the author writes it (Sanskrit): the suffix is the affix 🔽(tva) and no member of the compound,
    prāptitva 🔽(tva)(prāptitva), aprāptitva 🔽(tva)🆎(na+prāpti)."""
    if LANGUAGE.get("code") != "sa":
        return
    for t in tokens:
        for p in t.candidates:
            if p.affix in ("tva", "tā") and p.members and p.members[-1] == p.affix:
                p.members = p.members[:-1] if len(p.members) > 2 else []


def _begins_with_vowel(surface: str) -> bool:
    """A word that begins with a vowel (a word in a- written with an avagraha, ’nāgata, included)."""
    w = modern(surface).lower().lstrip("’‘'")
    return bool(w) and w[0] in "aāiīuūṛṝḷeo"


def _fixed_noun(t: "Token") -> "Parse | None":
    """The first reading of a word that is a noun of its own gender (skandhāḥ, sarvadharmāḥ), whose gender, number and case an adjective agrees with."""
    c = t.candidates[0] if t.candidates else None
    h = c.headword if c is not None else None
    if (c is None or h is None or c.kind != "noun" or h.pos not in ("masc", "fem", "nt") or c.gender != h.pos or c.affix
            or c.case in ("voc", "") or not c.number):
        return None
    return c


def _concord_order(tokens: list["Token"]) -> None:
    """The two places where a form's gender is open and the sentence closes it. (1) A word in -ā that is a feminine singular or, with the visarga
    lost before a voiced sound, a masculine plural (anutpannā, amalā: the predicates of a plural subject): it agrees with the nearest noun of its
    own gender to the left in the clause, and when that is a masculine plural the masculine plural reading comes first. (2) A numeral (pañca), whose
    form serves every gender: it takes the gender of the noun after it."""
    if LANGUAGE.get("code") != "sa":
        return
    for i, t in enumerate(tokens):
        if t.punct or len(t.candidates) < 2:
            continue
        first = t.candidates[0]
        h = first.headword
        if h is None or first.kind != "noun":
            continue
        if h.pos == "card" and i + 1 < len(tokens) and not tokens[i + 1].punct:
            controller = _fixed_noun(tokens[i + 1])
            if controller is None:
                continue
        elif (first.gender, first.number, first.case) == ("fem", "sg", "nom") and not (h.pos == "fem" and not h.compound_construction):   # not a plain feminine noun (prajñā)
            controller = None
            for j in range(i - 1, max(-1, i - 14), -1):
                if tokens[j].punct:
                    break
                controller = _fixed_noun(tokens[j])
                if controller is not None:
                    break
            if controller is None or (controller.gender, controller.number, controller.case) != ("masc", "pl", "nom"):
                continue
        else:
            continue
        want = (controller.gender, controller.number, controller.case)
        match = next((c for c in t.candidates if c.lemma == first.lemma and c.kind == "noun" and (c.gender, c.number, c.case) == want), None)
        if match is not None and match is not first:
            t.candidates.remove(match)
            t.candidates.insert(0, match)


def _address_series(tokens: list["Token"]) -> None:
    """A run of three words or more in a row that can each be a vocative singular, one of them only an address (bodhi: a vocative and nothing else),
    in a sentence with no finite verb, is a line of invocation (a mantra's, a stotra's): an oblique reading of a word in the run (gate: a locative)
    gives way to its vocative singular. One address beside a locative (subhūte trisāhasramahāsāhasre lokadhātau) is no such run."""
    if LANGUAGE.get("code") != "sa":
        return
    words = [t for t in tokens if not t.punct and t.candidates]
    if len(words) < 3 or any(t.candidates[0].kind == "verb" for t in words):
        return

    def vocative(t: "Token"):
        return next((c for c in t.candidates if c.kind == "noun" and c.case == "voc" and c.number == "sg"), None)

    def only_address(t: "Token") -> bool:
        return (t.candidates[0].kind == "noun" and t.candidates[0].case == "voc"
                and all(c.case == "voc" for c in t.candidates if c.lemma == t.candidates[0].lemma))

    i = 0
    while i < len(words):
        j = i
        while j < len(words) and vocative(words[j]) is not None:
            j += 1
        run = words[i:j]
        if len(run) >= 3 and any(only_address(t) for t in run):
            for t in run:
                if t.candidates[0].kind == "noun" and t.candidates[0].case in ("instr", "dat", "abl", "gen", "loc"):
                    voc = vocative(t)
                    t.candidates.remove(voc)
                    t.candidates.insert(0, voc)
        i = max(j, i + 1)


def _context_order(tokens: list["Token"]) -> None:
    """Order a name's or title's candidates by the words around it (Sanskrit). A form in -a read as a nominative with the visarga lost belongs
    before a vowel (dharma utpadyate); before a consonant, or at the end of a clause, a final -aḥ would be -o or a visarga, so the
    same word's vocative comes before that nominative (the name that addresses, not the one that acts)."""
    if LANGUAGE.get("code") != "sa":
        return
    for i, t in enumerate(tokens):
        if t.punct or len(t.candidates) < 2:
            continue
        first = t.candidates[0]
        if (first.headword is None or "visarga lost" not in (first.headword.grammar or "") or first.case == "voc"
                or first.headword.kind not in ("name", "honorific")):      # a word that can address someone: a name, a title (not kāya, draṣṭavya)
            continue
        nxt = tokens[i + 1] if i + 1 < len(tokens) else None
        if nxt is not None and not nxt.punct and _begins_with_vowel(nxt.surface):
            continue
        if t.src and nxt is not None and nxt.src == t.src:            # āryāvalokiteśvarabodhisattvo: a member of one written word, no word follows it
            continue
        voc = next((c for c in t.candidates[1:] if c.case == "voc" and c.headword is first.headword and c.gender == first.gender), None)
        if voc is not None:
            t.candidates.remove(voc)
            t.candidates.insert(0, voc)


def analyse_tokens(dpd: DPD, text: str) -> list[Token]:
    tokens: list[Token] = []
    for surface, key, punct in tokenise(text):
        if punct:
            tokens.append(Token(surface, key, punct=True))
            continue
        marked = LANGUAGE.get("code") == "sa" and any(c in SANDHI_MARKS for c in surface)
        a = dpd.analyse(surface if marked else key)                # nâpi: the lexicon is given the edition's marks, which say where its words meet
        if a.headwords and a.headwords[0].pos == "sandhi":
            parts = _sandhi_parts(a.headwords[0])
            if parts:
                for p in parts:
                    sub = dpd.analyse(p)
                    tokens.append(Token(p, normalise(p), sub, _candidates_of(sub, p), src=surface))
                continue
        if a.headwords:
            cands = _candidates_of(a, surface)
            _fill_members(dpd, a, cands)
            split = a.best_split
            should_split = False
            if split is not None and len(split.parts) >= 2 and all(x.headwords for x in split.analyses):
                if not cands:
                    should_split = True
                elif getattr(dpd, "cologne", None) is not None or LANGUAGE.get("code") == "sa":
                    # In Sanskrit, split compounds combining names with titles or epithets (e.g. ārya + avalokiteśvara + bodhisattva)
                    cologne = getattr(dpd, "cologne", None)
                    has_name = any(x.headwords[0].kind == "name" or (cologne and cologne.is_name(x.key)) for x in split.analyses)
                    has_title = any(x.key in ("bodhisattva", "bodhisattvo", "mahāsattva", "tathāgata", "ārya", "bhagavat") for x in split.analyses)
                    if has_name and has_title and a.headwords[0].kind != "name":
                        should_split = True
            if should_split:
                for part in split.analyses:
                    tokens.append(Token(part.key, part.key, part, _candidates_of(part, part.key), src=surface))
                continue
            tokens.append(Token(surface, key, a, cands))
            continue
        split = a.best_split
        if split is not None and split.source.startswith("lengthened") and len(split.parts) == 1:
            sub = dpd.analyse(split.parts[0])
            tokens.append(Token(surface, split.parts[0], sub, _candidates_of(sub, surface)))
            continue
        if split is not None and split.analyses and any(x.headwords for x in split.analyses):
            for part in split.analyses:
                tokens.append(Token(part.key, part.key, part, _candidates_of(part, part.key), src=surface))
            continue
        tokens.append(Token(surface, key, a))
    _merge_twins(tokens)
    _suffix_apart(tokens)
    _concord_order(tokens)
    _context_order(tokens)
    _address_series(tokens)
    return tokens


def _fill_members(dpd: DPD, a: Analysis, cands: list[Parse]) -> None:
    """A compound's members in lemma form for the noun readings that lack them (an adverb entry's noun reading,
    avijjāpaccayā), from the DPD deconstructor's split of the form."""
    todo = [p for p in cands if p.kind == "noun" and not p.members and p.headword is not None and "comp" in (p.headword.grammar or "")]
    if not todo:
        return
    splits = [s.parts for s in a.splits if len(s.parts) >= 2] or [[normalise(x) for x in sp.split(" + ")] for sp in dpd.deconstruct(a.key) if " + " in sp]
    for parts in splits[:1]:
        analyses = [dpd.analyse(x, 1) for x in parts]
        if not all(x.headwords for x in analyses):
            continue
        members = []
        for x in analyses:
            h = next((hw for hw in x.headwords if hw.pos not in ("ind", "sandhi", "ve", "cs", "letter")), x.headwords[0])
            base = OF_RE.search(h.grammar or "")
            members.append(modern(base.group(1) if base and h.pos == "ind" else h.stem))
        for p in todo:
            p.members = members


def _candidates_of(a: Analysis, surface: str, max_headwords: int = 6) -> list[Parse]:
    out: list[Parse] = []
    # a noun or verb reading before an adverb headword made of the same form (sattāhaṁ: the noun before the adverb);
    # the grammarians' terms (ti the verbal ending, a letter, a suffix) last
    def rank(h: Headword) -> int:
        g = h.grammar or ""
        if h.pos in ("ve", "cs", "letter", "suffix", "root", "abbrev") or "prefix" in g or ("in comps" in g and h.pos != "ind"):
            return 2                                    # the grammarians' terms, prefixes and compound-only stems last
        adverb_of_noun = h.pos == "ind" and re.search(r"\badv\b.*\bof\b", g)
        return 1 if adverb_of_noun and any(x.pos not in ("ind", "sandhi") for x in a.headwords[:4]) else 0
    ordered = sorted(a.headwords, key=rank)
    for h in ordered[:max_headwords]:
        out.extend(candidates(h, surface))
    out = _dedupe(out)
    # a noun reading before the adverb made of the same form, so the fallback is the inflected word
    out.sort(key=lambda p: 1 if (p.kind == "ind" and any(q.kind != "ind" and q.lemma != p.lemma for q in out) and p.headword is not None and "adv" in (p.headword.grammar or "")) else 0)
    return out[:10]


# --------------------------------------------------------------------------------------
# The model's choice
# --------------------------------------------------------------------------------------


# the author's rule of 2026-11-13 on words of address: one wording for the prompts of every stage
VOCATIVE_RULE = ("Every word of address (a word in the vocative case) is written in one of two ways only: a name, a title, "
                 "a kinship word or a customary form of address as the bare {lang} word; any other vocative, one that "
                 "describes the one addressed, as `source-word` (English), like `anagha` (faultless one), where the "
                 "backticks hold the {lang} word copied letter for letter as it stands and the parentheses hold the "
                 "English, never the reverse. Never turn a word of address into plain English, a relative clause or "
                 "square brackets, and never supply words such as '[you who are]'")
# Stage 1 only: the model there keeps to the rule above only with this curb; the later stages write technical terms in
# backticks as well and must not be told otherwise
BACKTICK_CURB = ("Backticks are for a describing word of address and for nothing else: every other noun, adjective, "
                 "participle or compound, in whatever case, is English only, with no {lang} beside it. Never write 'O' before a "
                 "word of address; a word of address that is not a name, a title, a kinship word or a customary form is always `word` (English)")


def vocative_rule() -> str:
    return VOCATIVE_RULE.format(lang=LANGUAGE["name"])


def backtick_curb() -> str:
    return BACKTICK_CURB.format(lang=LANGUAGE["name"])


def format_mantra(src: str, tr: str) -> str:
    """If a unit contains a mantra or dhāraṇī (e.g. ending in svāhā), format as: mantra (translation)."""
    if "svāhā" not in src.lower() and "svaha" not in src.lower():
        return tr
    m = re.search(r'\b((?:oṃ\s+|om\s+)?(?:gate\s+gate\s+pāragate\s+pārasaṃgate\s+bodhi\s+svāhā|[a-zāīūṛḷeaiouṃḥkgṅcjñṭḍṇtdnpbmyrlvśṣsh\s-]+svāhā))\b', src, re.I)
    if not m:
        return tr
    mantra = m.group(1).strip('- ')
    mantra = re.sub(r"^(?:tadyathā[-:\s]+)", "", mantra, flags=re.I).strip()
    if len(mantra.split()) < 3 and not re.match(r"^(?:oṃ|om)\b", mantra, re.I) and "tadyathā" not in src.lower():
        return tr                                           # colophon or fragmentary blessing ending in svāhā, not a standalone mantra
    if mantra.lower() in tr.lower() or any(f"`{w}`" in tr for w in mantra.split()):
        return tr                                           # the mantra is already there, or written word by word as `word` (English): not shown twice
    intro_m = re.match(r'^(as follows:\s*|tadyathā:\s*|thus:\s*)?(.*)', tr, re.I)
    intro = (intro_m.group(1) or '') if intro_m else ''
    content = intro_m.group(2) if intro_m else tr
    content = content.strip(' .')
    if content.startswith('(') and content.endswith(')'):
        content = content[1:-1]
    return f"{intro}{mantra} ({content})."


_CITATION = r"[A-ZĀŚṚ][\w.]{0,12}"                                 # RV, AV, Kathās, TejobUp: where a sense is attested
CITATION_RE = re.compile(rf"^{_CITATION}$")
TRAILING_CITATION_RE = re.compile(rf",\s*{_CITATION}$")


def _shown_meaning(p: Parse) -> str:
    """A candidate's meaning as the prompt shows it: a Cologne entry without its headword echo, grammar tags and
    citations, and never the length of a dictionary column."""
    m = p.meaning or ""
    if LANGUAGE["code"] == "sa":
        parts, remark = [], False
        for part in m.split(";"):                                     # (Parse.meaning holds at most three pieces)
            part = _clean_dict_gloss(part)
            part = re.sub(r"^\d+\.\s*", "", part)
            part = re.sub(r"^\S*[—˚]\S*\s+", "", part)                 # nir—vikalpa, pra-jñā—pāramitā: the headword again
            head, _, rest = part.partition(" ")
            if rest and head.replace("-", "") == p.lemma:
                part = rest
            part = TRAILING_CITATION_RE.sub("", part).strip(" ,")
            if re.fullmatch(r"[(\[][^()\[\]]*[)\]]\.?", part.strip()):
                remark = True                                             # a spelling or stress remark, no sense
                continue
            if part and not CITATION_RE.match(part):
                parts.append(part)
        m = "; ".join(parts) if parts or remark else m
    return (m[:157].rstrip() + "…") if len(m) > 160 else m


def _clean_quotes(s: str) -> str:
    """Unescape stray \\" and \\' sequences that the model sometimes emits around quoted speech in JSON."""
    s = re.sub(r'\\+(["\'])', r"\1", s)
    s = re.sub(r"\\+$", "", s)
    s = re.sub(r"\\\\+", "", s)
    return s.strip()


def word_indices(tokens: list[Token]) -> list[int]:
    """The token numbers (from 1) of a unit's words: punctuation is no word, and Stage 2's prompt does not number it."""
    return [i for i, t in enumerate(tokens, 1) if not t.punct]


_ORDINALS = {"first": "1st", "second": "2nd", "third": "3rd"}


def same_word(a: Parse, b: Parse) -> bool:
    """Two candidates that are forms of one word: the same kind of reading, lemma (ṃ and m alike), compound members and affix; they differ only in
    gender, case, number, person, tense or voice."""
    norm = lambda x: x.replace("ṃ", "m").replace("ṁ", "m")
    return a.kind == b.kind and norm(a.lemma) == norm(b.lemma) and a.members == b.members and a.affix == b.affix


def _form_words(text: str) -> frozenset[str]:
    """The grammar words of a form ("masculine, vocative, singular"): the candidate list's own words (or the model's, in another
    order or the spelt-out person), without the members of a compound or the affix, which are no part of the form."""
    head = re.split(r"[,;]?\s*(?:compound of|affix)\b", (text or "").lower())[0]
    words = {_ORDINALS.get(w, w) for w in re.findall(r"[a-z0-9]+", head)}
    return frozenset(words - {"of", "the", "a", "an", "and", "with", "in", "case", "gender", "number"})


def _pick_by_form(form: str, number: int | None, candidates: list) -> int | None:
    """The candidate number the form the model wrote names. The model finds the form it needs but does not map it to a number (it
    answers 1 for nearly every word), so the form it wrote decides which FORM of the word its number names: the first candidate of that word
    whose form has all the words of it, the model's number kept where that candidate is one of them. No candidate has the form, or no form:
    the number stands."""
    want = _form_words(form)
    if not want or not candidates:
        return number
    lemma = candidates[number - 1].lemma if number is not None and 1 <= number <= len(candidates) else None
    hits = [i for i, c in enumerate(candidates, 1) if want <= _form_words(c.describe()) and (lemma is None or c.lemma == lemma)]   # never another word
    if not hits or number in hits:
        return number
    return hits[0]


def _joined_echo(echoed: str, surface: str, src: str) -> bool:
    """The echo is the sentence's spelling of the listed word joined with its neighbour (evameva for evam and eva; tāṃśca, rūpānna, tasmācchāriputra
    for tān, rūpāt, tasmāt, whose last letter the junction changes): the written word the listed part was cut from, or the listed word, less its last
    letter if need be, with two letters or more after it."""
    if src and echoed == normalise(src) and echoed != surface:
        return True
    if len(echoed) < len(surface) + 2:
        return False
    return echoed.startswith(surface) or (len(surface) >= 3 and echoed.startswith(surface[:-1]))


def _align_words(words_list: list, tokens: list[Token], by_word: bool = False, use_form: bool = True) -> tuple[dict[int, int], dict[int, str]]:
    """(chosen parse index per token number, gloss per token number) from the word entries of a Stage 2 answer. The entries of a model's own
    reply (``by_word``) are numbered 1, 2, 3 … over the unit's words, as the prompt numbers them; those of a recorded answer (``stage2.json``)
    carry the token numbers, punctuation counted. An entry is aligned by the word it echoes, in order, when it gives one, else by its number.
    In a model's reply, an entry that echoes the sentence's spelling of two listed words joined (``evameva`` for evam and eva) is no answer
    for either: its gloss is of both, so the words are left unanswered and asked again; and the form the entry writes decides its parse."""
    index = word_indices(tokens) if by_word else list(range(1, len(tokens) + 1))          # entry number -> token number
    choice: dict[int, int] = {}
    gloss: dict[int, str] = {}
    surfaces = [normalise(getattr(tokens[i - 1], "surface", "") or "") for i in index]
    cursor = 0
    for w in words_list:
        if not isinstance(w, dict):
            continue
        n = None
        fused = False
        echoed = normalise(str(w.get("word", "")))
        if echoed:                                                   # align by the echoed word, in order
            for i in range(cursor, len(surfaces)):
                s = surfaces[i]
                if not s:
                    continue
                if s == echoed or s.startswith(echoed):              # the word itself, or a clipped echo of it
                    n = i + 1
                    break
                if by_word and _joined_echo(echoed, s, getattr(tokens[index[i] - 1], "src", "") or ""):     # the sentence's spelling of it joined with a neighbour
                    n, fused = i + 1, True
                    break
        if n is None:
            try:
                n = int(w.get("n"))
            except (TypeError, ValueError):
                continue
        if 1 <= n <= len(index):
            cursor = n
            if fused:
                continue
            token_no = index[n - 1]
            try:
                number: int | None = int(w.get("parse"))
            except (TypeError, ValueError):
                number = None
            if by_word and use_form and isinstance(w.get("form"), str):
                number = _pick_by_form(w["form"], number, tokens[token_no - 1].candidates)
            if number is not None:
                choice[token_no] = number
            g = w.get("gloss")
            if isinstance(g, str) and g.strip():
                gloss[token_no] = _clean_quotes(g)
    return choice, gloss


# --------------------------------------------------------------------------------------
# Stage 2: the grammatical analysis (lines 2 and 3), from the original text and the lexicon alone
# --------------------------------------------------------------------------------------

ANALYSIS_SYSTEM_TEMPLATE = (
    "You are a {lang} grammarian and lexicographer. You analyse; you do not translate. For every word of every numbered "
    "sentence you choose the one dictionary parse that the sentence requires and give the word's meaning in that form. "
    "You answer with JSON only."
)

# the shape of Stage 2's answer, which a server that can hold a reply to a shape does: units, each with its words (the word
# echoed as the list spells it, the form the sentence requires written out BEFORE the number of the candidate that has it, and the
# gloss). There is no sentence field: Stage 2 writes no translation.
ANALYSIS_SCHEMA = {"type": "object", "properties": {"units": {"type": "array", "items": {"type": "object", "properties": {
    "n": {"type": "string"}, "words": {"type": "array", "items": {"type": "object", "properties": {
        "n": {"type": "integer"}, "word": {"type": "string"}, "form": {"type": "string"}, "parse": {"type": "integer"},
        "gloss": {"type": "string"}}, "required": ["n", "word", "form", "parse", "gloss"]}}}, "required": ["n", "words"]}}},
    "required": ["units"]}


COMPOUND_SCHEMA = {"type": "object", "properties": {"words": {"type": "array", "items": {"type": "object", "properties": {
    "n": {"type": "integer"}, "gloss": {"type": "string"}}, "required": ["n", "gloss"]}}}, "required": ["words"]}          # the short call that asks again for compound glosses


def analysis_system_prompt() -> str:
    return ANALYSIS_SYSTEM_TEMPLATE.format(lang=LANGUAGE["name"])


def analysis_rules(used_glosses: list[str]) -> list[str]:
    """The rules of Stage 2, once for the whole prompt: how to choose a parse and how to gloss, and the house conventions of
    the gloss line (names and honorifics bare, a describing vocative's gloss its English alone, the glossary's renderings)."""
    name = LANGUAGE["name"]
    epithets = vocative_rule() + "; its word gloss is the English alone."
    rules = [
        "For every word choose the candidate whose grammatical form the sentence requires: an adjective or participle agrees with its noun in gender, number and case; the verb's person and number are its subject's; a locative absolute takes the locative participle. A word in the accusative is the object of its verb or participle and never the subject of the sentence. First write that form in \"form\", in the words the candidate list uses (gender, case and number; or tense, person and number for a verb); then give in \"parse\" the number of the candidate that has exactly that form, read from that word's own list. Work through the words once, in order, and draft nothing twice.",
        "The gloss renders only that word in that form, in one to four English words (more for a compound of several members), with the preposition the case needs where English needs one (\"by me\", \"in the night\", \"of the week\"), and no explanation; Australian spelling. The preposition belongs to the word that carries the case, never to its neighbour (\"gift\", then \"to the monk\"; not \"gift to\", then \"the monk\"); a nominative or an accusative takes none. Add nothing from outside the word: no \"is\" or \"are\", no joining word that belongs to the sentence, nothing of a neighbouring word; an indeclinable is glossed by its own meaning, never by a verb. A compound's gloss renders every member, in English order, joined by the word that relates them (of, by, in, and): \"lord of men\" and \"destruction of enemies\", never \"men lord\", \"enemy destruction\" or \"men-lord\"; these joining words are part of the gloss. Words that differ only in a prefix get different glosses.",
    ]
    if LANGUAGE["code"] == "sa":
        rules.extend([
            f"Honorifics, the names of persons and places, the titles of persons and customary forms of address must NOT be translated: in the word glosses leave each untranslated as it stands in the text (e.g. Bhagavān, bhikṣavaḥ, āyuṣmān, bhadanta, Śāriputra, Maitreya; never 'the Blessed One', 'venerable', 'venerable sir', 'O monks', 'monks', etc.). Names stay in their {name} stem form. A vocative that describes the one addressed is written as the next rule says. Everything else is translated: the title of a text, the name of a teaching or of a formula, and every compound, member by member.",
            epithets,
        ])
    else:
        rules.append(f"Names stay in their {name} stem form; honorifics and titles stay as they stand in the text (Bhagavā, bhikkhave, bhante). " + epithets)
    if used_glosses:
        rules.append("These technical terms take these glosses, also where the term is a member of a compound, and for no other word that merely contains or resembles it (a word that is not in this list is glossed from its candidates): " + "; ".join(used_glosses) + ".")
    return rules


def listed_text(tokens: list[Token]) -> str:
    """A sentence as the list of its words spells it: the words as listed (the parts of a word that sandhi or a compound joined, apart), the punctuation
    beside the word it follows."""
    out = ""
    for t in tokens:
        out += modern(t.surface) if t.punct else (" " if out else "") + modern(t.surface)
    return out.strip()


def analysis_unit_lines(number: str, source: str, tokens: list[Token]) -> list[str]:
    """One sentence of Stage 2's prompt: its number and text, then each word with the candidate parses the dictionary allows
    (a headword's meaning once, not on each of its forms)."""
    lines = [f"\n[{number}] {listed_text(tokens) or source}"]            # the listed words, not the sentence's spelling: nothing joined to be echoed
    n = 0
    for t in tokens:
        if t.punct:
            continue                                  # punctuation is no word: the words are numbered 1, 2, 3 … without a gap for it
        n += 1
        lines.append(f"  {n}. {modern(t.surface)}")
        if not t.candidates:
            lines.append("     (not in the dictionary: gloss it as best you can)")
        said = None
        for c, p in enumerate(t.candidates, 1):
            meaning = _shown_meaning(p) or "—"
            own = senses().get(p.lemma) if p.kind == "ind" else None
            if own:                                       # eva: "indeed" alone, without the dictionary's special sense (after kaścid), which no sentence needs
                meaning = own
            lines.append(f"     {c}. {p.lemma} ({p.describe()})" + (f" — {meaning}" if (p.lemma, meaning) != said else " — 〃"))
            said = (p.lemma, meaning)
    return lines


def analysis_prompt(units: list[tuple[str, str, list[Token]]], glossary: dict[str, str], whole_source: str = "",
                    missing: dict[str, list[tuple[int, str]]] | None = None) -> str:
    """Stage 2's prompt for a pass: the numbered sentences with every word's candidate parses, the rules, and the shape of the
    answer. It carries the original text and the lexicon's data and no translation of any kind. ``units`` is (number, source
    text, tokens) per sentence; ``glossary`` is stem -> gloss; ``whole_source`` is the whole text, for context; ``missing`` (a
    pass that asks again) is, per sentence number, the (word number, word) pairs an earlier answer left without an entry of their own."""
    lines: list[str] = []
    if whole_source.strip():
        lines += ["The whole text, for context:", whole_source.strip(), ""]
    lines.append("Below are numbered sentences. Every word of a sentence is listed with the candidate parses the dictionary allows. "
                 "Where the sentence writes two words together, the list gives them as separate numbered words: answer the list, not "
                 "the sentence. Give every listed word its own entry, copying the word exactly as the list spells it, and gloss only "
                 "that word, never a neighbour with it. Analyse every word of every sentence, the last word of a sentence included.")
    every = [t for _, _, tokens in units for t in tokens]
    for number, source, tokens in units:
        lines.extend(analysis_unit_lines(number, source, tokens))
    if missing and any(missing.values()):
        lines.append("\nAn earlier answer left these words without an entry of their own: "
                      + "; ".join(f"[{number}] " + ", ".join(f"{n} {modern(w)}" for n, w in words)
                                  for number, words in missing.items() if words)
                      + ". Answer every word of every sentence again, and give each of these words its own entry and its own gloss, "
                        "the word copied exactly as the list spells it.")
    present = {s for s in terms_of(every, glossary) if not adverb_only(s, every, glossary)}     # sukhena "easily" is no rendering of the noun
    used = [f"{modern(k)} = {v}" for k, v in glossary.items() if v and k in present]
    lines.append("\nRules:")
    lines.extend(f"{i}. {r}" for i, r in enumerate(analysis_rules(used), 1))
    lines.append('\nAnswer with JSON only: one entry per numbered sentence above, and in it one entry per numbered word, in this form: '
                 '{"units": [{"n": "' + (units[0][0] if units else "1.1") + '", "words": [{"n": 1, "word": "evaṃ", "form": "indeclinable", '
                 '"parse": 2, "gloss": "thus"}, {"n": 2, "word": "mayā", "form": "pronoun, 1st person, instrumental, singular", '
                 '"parse": 1, "gloss": "by me"}]}]}')
    return "\n".join(lines)


def _json_objects(text: str) -> list[dict]:
    """Every complete JSON object in ``text``, innermost first, found with a brace counter that knows strings: a reply cut off
    in the middle still gives the objects it completed."""
    found: list[dict] = []
    starts: list[int] = []
    in_string = escaped = False
    for i, ch in enumerate(text):
        if in_string:
            if escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == '"':
                in_string = False
            continue
        if ch == '"':
            in_string = True
        elif ch == "{":
            starts.append(i)
        elif ch == "}" and starts:
            start = starts.pop()
            try:
                obj = json.loads(re.sub(r",\s*([}\]])", r"\1", text[start: i + 1]))
            except json.JSONDecodeError:
                continue
            if isinstance(obj, dict):
                found.append(obj)
    return found


def parse_analysis(text: str, units: list[tuple[str, list[Token]]], by_word: bool = True, use_form: bool = True) -> dict[str, tuple[dict[int, int], dict[int, str]]]:
    """Stage 2's answer: for each unit number the model completed, (chosen parse index per token number, gloss per token
    number). ``units`` is (number, tokens) per sentence of the pass. ``by_word``: the entries are numbered over the words, as the
    prompt numbers them (a model's reply); False for a recorded answer, which carries token numbers. ``use_form``: the form an entry writes decides
    its parse (a thinking model's; without thinking the form is a guess from the look of the word, and only the number is read). A unit the reply does not
    give, or gives twice (the first wins), is absent or kept as first read; the caller finds the words still unanswered."""
    tokens_of = {number: tokens for number, tokens in units}
    found: dict[str, tuple[dict[int, int], dict[int, str]]] = {}
    for obj in _json_objects(text):
        number = str(obj.get("n", "")).strip().strip("[]")
        words = obj.get("words")
        if number in tokens_of and number not in found and isinstance(words, list):
            found[number] = _align_words(words, tokens_of[number], by_word, use_form)
    return found


# --------------------------------------------------------------------------------------
# Units and the document
# --------------------------------------------------------------------------------------


def load_segments(path: Path) -> list[tuple[str, str]]:
    """(number, text) from SuttaCentral's segment JSON (the API's ``root_text`` map or a bilara root file)."""
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if isinstance(data, dict) and "root_text" in data:
        data = data["root_text"]
    out = []
    for k, v in data.items():
        num = k.split(":")[-1]
        if not re.match(r"\d", num) or num.startswith("0."):
            continue
        out.append((num, v.strip()))
    return out


def _norm(s: str) -> str:
    return re.sub(r"[\s“”\"‘’'—–-]+", "", plain_sandhi(modern(s))).lower()


def match_segments(paragraph: str, segments: list[tuple[str, str]], start: int) -> tuple[list[tuple[str, str]], int] | None:
    """Consecutive segments from ``start`` whose texts make up the paragraph; (units, next start) or None."""
    target = _norm(paragraph)
    i, pos, out = start, 0, []
    while pos < len(target) and i < len(segments):
        num, text = segments[i]
        n = _norm(text)
        if not n:
            i += 1
            continue
        if target.startswith(n, pos):
            out.append((num, text))
            pos += len(n)
            i += 1
        elif not out:
            i += 1                      # skip segments before the paragraph (headings, numbers)
        else:
            return None
    return (out, i) if out and pos == len(target) else None


CASE_OF_PREPOSITION = {"by": "instr", "with": "instr", "through": "instr", "to": "dat", "for": "dat", "from": "abl",
                       "of": "gen", "in": "loc", "at": "loc", "on": "loc", "among": "loc", "into": "acc"}


def reconcile_case(chosen: Parse | None, candidates: list[Parse], gloss: str) -> Parse | None:
    """The model's gloss says "by me" but its parse says dative: take the candidate of the same lemma whose case the
    gloss's preposition names, when there is exactly such a candidate."""
    if chosen is None or chosen.kind not in ("noun", "pron") or not gloss:
        return chosen
    m = re.match(r"^(by|with|through|to|for|from|of|in|at|on|among|into)\b", gloss.strip(), re.I)
    if not m:
        return chosen
    wanted = CASE_OF_PREPOSITION[m.group(1).lower()]
    if chosen.case == wanted or (wanted == "instr" and chosen.case == "instr"):
        return chosen
    same = [p for p in candidates if p.kind == chosen.kind and p.lemma == chosen.lemma and p.case == wanted
            and (p.number == chosen.number) and (not chosen.gender or not p.gender or p.gender == chosen.gender)]
    return same[0] if len(same) >= 1 else chosen


PREFIX_RE = re.compile(r"^(?:(?:by|to|for|from|of|in|at|on|with|the|a|an|this|that|these|those|his|her|its|their)\s+)+", re.I)


def _conventional(gloss: str, form: str) -> str:
    """A gloss in the house convention: the name, honorific or glossary gloss ``form``, keeping whatever preposition
    and article the model's gloss opened with ("to the brahmin" -> "to the brāhmaṇa")."""
    if form.lower() in gloss.lower():
        return gloss
    m = PREFIX_RE.match(gloss)
    return (m.group(0) if m else "") + form


def _edit_distance(a: str, b: str) -> int:
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        prev, row[0] = row[0], i
        for j, y in enumerate(b, 1):
            prev, row[j] = row[j], min(row[j] + 1, row[j - 1] + 1, prev + (x != y))
    return row[-1]


def mend_spelling(gloss: str, render: str) -> str:
    """A ruled one-word rendering the model misspelt inside a longer gloss (appreceptions for apperceptions): a word of eight letters or more with
    the rendering's first letter, within two edits of it and of about its length, is the rendering, its plural kept."""
    if " " in render or len(render) < 8:
        return gloss
    want = render.lower()

    def one(m: re.Match) -> str:
        w = m.group(0)
        low = w.lower()
        splits = [(w, "")] + ([(w[:-1], w[-1:])] if low.endswith("s") else []) + ([(w[:-2], w[-2:])] if low.endswith("es") else [])
        if any(stem.lower() == want for stem, _ in splits):
            return w                                                     # already right, in the singular or the plural
        for stem, suffix in splits:
            if stem[:1].lower() == want[:1] and abs(len(stem) - len(want)) <= 1 and _edit_distance(stem.lower(), want) <= 2:
                return render + suffix
        return w
    return re.sub(r"[A-Za-z]{8,}", one, gloss)


SOURCE_LETTER_RE = re.compile(r"[āīūṃṁṅñṭḍṇḷṛṝśṣḥ]", re.I)


def is_source(dpd, text: str) -> bool:
    """Should this block be translated? A block is left alone only on evidence that it is not the source
    language: a grammar's sandhi-laden line is still Pāli though the lexicon knows half its words."""
    words = [w for w, _, p in tokenise(text) if not p]
    if not words:
        return False
    if sum(1 for w in words if w.lower() in ENGLISH_STOP) / len(words) >= 0.2:
        return False                                        # English prose, an admonition's caption
    if SOURCE_LETTER_RE.search(text):
        return True
    return sum(1 for w in words if dpd.known(normalise(w))) / len(words) >= 0.5   # "Namo tassa", not "Meaning"


def units_pieces(text: str, segments: list[tuple[str, str]] | None, para_no: int, seg_pos: int) -> tuple[list[tuple[str, str]], int, bool]:
    """The (number, source) pieces of one paragraph; (pieces, next segment position, verse?)."""
    lines = [ln for ln in text.split("\n") if ln.strip()]
    # verse: several short lines. A line's words are counted, not the bar that closes it nor its verse number: a half-verse of twelve words with
    # "|| 17.28" after it is still a verse line (as prose it was cut at its bars, and the number, a piece with no letter in it, was dropped)
    verse = len(lines) > 1 and all(sum(1 for w in ln.split() if re.search(r"[^\W\d_]", w)) <= 12 for ln in lines)
    pieces: list[tuple[str, str]] = []
    if segments:
        m = match_segments(text, segments, seg_pos)
        if m:
            pieces, seg_pos = m
    if not pieces:
        parts = [ln.strip() for ln in lines] if verse else split_sentences(" ".join(lines))
        parts = [x for x in parts if re.search(r"[^\W\d_]", x)]      # "| ||": a piece of punctuation alone is no unit
        pieces = [(f"{para_no}.{i}", x) for i, x in enumerate(parts, 1)]
    return pieces, seg_pos, verse
