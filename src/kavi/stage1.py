"""Stage 1: a free translation of the whole text.

The model is given the whole text in one piece, in the work's own paragraphs and verse lines, with the hints, the glossary and the
rules that our approach offers for translating well, and writes the best natural English it can as plain text: no blocks, no
numbering, no structure for it to keep. Python afterwards takes out the marks the hints left, checks that the translation is
complete, and builds the Stage 1 page. The text is cut into passes only where the context window or the output limit forces it
(``chunks.plan``); a later pass is given the earlier source and its translation, then the next part.

The prompt is built from separate, switchable sections (``SECTIONS``) so that the Stage 1 loop can add, remove or reword one at a
time. The hints stand on the words of the text as inline marks where the earlier loops found that a hint far from its word is not
obeyed: ‹describing words of address›, «names, titles and kinship words», particles and pronouns followed by their English in
braces, and fused words split with ·. The loop decides which marks stay.

The helpers that clean a reply (``clean_reply``, ``settle_braces``, ``mark_words`` …) still live in ``pipeline``: they are imported
late, and move here when the old per-segment flow is removed.
"""

from __future__ import annotations

import re
import time
from dataclasses import dataclass, field

from .chunks import output_budget, pass_cost, plan
from .interlinear import backtick_curb, modern, vocative_rule
from .language import LANGUAGE
from .models import strip_wrapper
from .segment import PH_RE
from .spelling import australian

SECTIONS = ("rules", "glossary", "names", "address", "particles", "fused", "meanings", "constructions")
MAX_CONTINUATIONS = 4        # a reply cut at its limit is continued this often
MAX_TAILS = 2                # a translation that stops short is asked for its missing tail this often
SHORT_RATIO = 0.6            # English words under this share of the source's are too few for the whole text


# --------------------------------------------------------------------------------------
# The text, as plain paragraphs and verse lines
# --------------------------------------------------------------------------------------


def block_groups(units: list) -> list[list]:
    """The units grouped by the block (paragraph, verse, heading, list item, table) they came from, in order."""
    groups: list[list] = []
    for u in units:
        if groups and groups[-1][0].block is u.block:
            groups[-1].append(u)
        else:
            groups.append([u])
    return groups


def plain_line(u) -> str:
    """One unit as plain text: the placeholders of the inline markup and the daṇḍa that closes a verse line are gone."""
    from .pipeline import LAYOUT_MARKS_RE
    text = re.sub(r"(\*{1,3})(?=\S)(.+?)(?<=\S)\1", r"\2", PH_RE.sub("", u.masked or u.source))      # *emphasis* is markup too
    return re.sub(r"\s{2,}", " ", LAYOUT_MARKS_RE.sub("", modern(text).strip())).strip()


def _joiner(group: list) -> str:
    """A verse keeps its lines, and so does anything that is not a paragraph; a paragraph's sentences run on."""
    return "\n" if group[0].verse or group[0].block.kind != "para" else " "


def render_text(groups: list[list], line_of, stops: bool = False) -> str:
    """The text of these groups, one paragraph or verse per block, a blank line between blocks. With ``stops`` the sentences of a paragraph keep
    their ends as full stops (the daṇḍa that closed them is layout and is gone): a model given three sentences as one string writes one."""
    from .pipeline import close_sentence
    def block(g: list) -> str:
        lines = [x for x in (line_of(u) for u in g) if x]
        if stops and _joiner(g) == " ":
            lines = [close_sentence(x) for x in lines[:-1]] + lines[-1:]
        return _joiner(g).join(lines)
    return "\n\n".join(block(g) for g in groups)


def plain_text(units: list) -> str:
    """The whole text as plain paragraphs and verse lines, markup stripped, no numbering and no marks."""
    return render_text(block_groups(units), plain_line)


# --------------------------------------------------------------------------------------
# The hints, built once for the whole text
# --------------------------------------------------------------------------------------


@dataclass
class Hints:
    term_rules: str = ""
    kept: dict = field(default_factory=dict)
    bare: list = field(default_factory=list)
    bare_forms: list = field(default_factory=list)
    address: list = field(default_factory=list)
    addressable: set = field(default_factory=set)
    marks: dict = field(default_factory=dict)          # id(unit) -> (describing words, bare words)
    glossed: dict = field(default_factory=dict)        # id(unit) -> [(word, English)] of its particles and pronouns
    fused: dict = field(default_factory=dict)          # id(unit) -> [(source, parts)]
    pairs: list = field(default_factory=list)          # every particle and pronoun with its English, for settle_braces
    terms: dict = field(default_factory=dict)          # the glossary's rulings the text uses, stem -> rendering, names and titles left out
    cases: dict = field(default_factory=dict)          # id(unit) -> {name as written: the English word of its case} for a name in an oblique case
    pronouns_glossed: bool = False
    any_glossed: bool = False
    any_fused: bool = False
    any_compounds: bool = False
    any_lists: bool = False
    any_stops: bool = False


def hints_for(tr, units: list) -> Hints:
    """The hints of the whole text, by the builders the Translator keeps: its glossary terms, its names and honorifics, the words
    that can be words of address, each unit's particles and pronouns, the words sandhi has fused, and the compounds shown as their members."""
    from .pipeline import CASE_WORDS, gloss_particles, address_keys, split_fused
    h = Hints()
    active = [u for u in units if u.source.strip()]
    h.kept = tr._kept_words(active)
    h.terms = {stem: gloss for stem, gloss in tr._term_uses(active).items() if stem not in h.kept}
    h.term_rules = tr._term_rules(active, skip=set(h.kept))                    # a name or title kept bare is no glossary term: one word, one instruction
    h.bare = list(dict.fromkeys(h.kept.values()))
    h.bare_forms = list(dict.fromkeys([*h.bare, *h.kept]))
    h.address = tr._address_words(active, h.kept)
    h.addressable = set().union(*(address_keys(w) for w in h.address)) if h.address else set()
    listed = set(h.address)
    pairs_all = []
    for u in active:
        h.marks[id(u)] = tr._marked_words(u, h.kept, listed)
        h.cases[id(u)] = {modern(t.surface): CASE_WORDS[t.first.case] for t in u.tokens
                          if LANGUAGE.get("code") == "sa" and t.first is not None and t.first.case in CASE_WORDS and modern(t.surface) in h.marks[id(u)][1]}   # Pāli: the -naṃ of the genitive and the dative is one form, so a case word would be a guess
        small, pronouns = tr._glosses(u)
        h.glossed[id(u)] = small + pronouns
        fused, shown = tr._fusions(u, h.kept), tr._compound_displays(u, h.kept)
        in_fused = {p for _, parts in fused for p in parts}
        h.fused[id(u)] = [(src, [shown.get(p, p) for p in parts]) for src, parts in fused] + [(w, [d]) for w, d in shown.items() if w not in in_fused]
        pairs_all.extend(small + pronouns)
        base = plain_line(u)
        split = split_fused(base, h.fused[id(u)])
        h.any_fused = h.any_fused or split != base
        h.any_compounds = h.any_compounds or bool(shown)
        h.any_lists = h.any_lists or any("+" in d for d in shown.values())
        h.any_glossed = h.any_glossed or gloss_particles(split, h.glossed[id(u)]) != split
        h.pronouns_glossed = h.pronouns_glossed or (bool(pronouns) and gloss_particles(split, pronouns) != split)
    h.pairs = pairs_all
    h.any_stops = any(len(g) > 1 and _joiner(g) == " " for g in block_groups(active))
    return h


def marked_line(u, hints: Hints, off: frozenset | set = frozenset()) -> str:
    """One unit as the prompt shows it: its words with the marks of the sections that are on."""
    from .pipeline import gloss_particles, mark_words, split_fused
    line = plain_line(u)
    if "fused" not in off:
        line = split_fused(line, hints.fused.get(id(u), []))
    if "particles" not in off:
        line = gloss_particles(line, hints.glossed.get(id(u), []))
    describing, bare = hints.marks.get(id(u), (set(), set()))
    return mark_words(line, set() if "address" in off else describing, set() if "names" in off else bare, hints.cases.get(id(u)))


# --------------------------------------------------------------------------------------
# The prompt
# --------------------------------------------------------------------------------------


def sections_text(hints: Hints, off: set) -> dict[str, str]:
    """The prompt's sections, by name; one that is switched off, or has nothing to say, is empty."""
    lang = LANGUAGE["name"]
    is_sa = LANGUAGE.get("code") == "sa"
    name_examples = "Bhagavān, Śāriputra, Śrāvastī" if is_sa else "Bhagavā, Ānanda, Sāvatthī, Jetavana"
    voc_examples = "Śāriputra, bhagavan, bhikṣavaḥ" if is_sa else "bhikkhave, bhante, Ānanda"
    idioms = ("\n   - 'yāvat' closing an abbreviated list means 'and so forth up to', and a negation after it is repeated: 'no A, and so forth up to no Z'."
              "\n   - A relative word with its answering demonstrative ('yad ... tad') is 'whatever ... that' only where the relative stands for a thing; "
              "for a person it is 'who ... he', and where it opens a clause of reason it is 'since ... therefore'." if is_sa else "")
    avagraha = (" An apostrophe at the start of a word stands for an elided a-: read 'x as ax, which often makes the word a negative." if is_sa else "")
    out = dict.fromkeys(SECTIONS, "")
    out["rules"] = (
        "Rules:\n"
        "1. Strictly literal and rationalist: render every word faithfully and drop no particle; write fluent English syntax, without theological, devotional or supernatural idiom, and no commentary. "
        "An editor's doubtful reading in brackets, such as (atha ?), is kept as its English in brackets with the question mark: (then ?).\n"
        f"2. Leave personal names, place names, honorific stems and titles untranslated (e.g. {name_examples}).\n"
        f"3. Vocatives: leave names, titles and customary forms of address in the vocative untranslated, without Victorian titles or parentheticals (e.g. {voc_examples}). "
        f"{vocative_rule()}. {backtick_curb()}.\n"
        "4. 'evaṃ me sutaṃ' / 'evaṃ mayā śrutam' is rendered 'Thus heard by me'." + idioms + "\n"
        "5. Never use Victorian or archaic Buddhist renderings such as 'enlightenment', 'noble truth', 'clinging' (for upādāna), 'element' (for dhātu or mahābhūta), 'fetters', 'effluents', 'cankers', 'taints', 'influxes', 'aggregates', 'volitional formations', 'dependent origination', or 'worldling'. Use Australian spelling and standard English punctuation; a paragraph or verse begins with a capital and ends with a full stop. "
        "The marks /, //, | and || are layout, not text: never write them." + (" A full stop inside a paragraph of the text ends one of the text's own sentences." if hints.any_stops else "") + "\n"
        "6. Construing: the lines of a verse, and the sentences of a paragraph, construe together. Before writing a sentence find its finite verb and its subject: "
        "a word in the accusative is never the subject (a passive verb with no nominative of its own has an unstated subject, 'one'; an accusative pronoun beside a participle "
        "is that participle's object), an adjective takes the case of the noun it agrees with (not of the nearest noun), and a negation negates the verb of its own clause. "
        "A word in the nominative is never the object of an active verb (a nominative phrase with no verb of its own is a sentence by itself: 'there are ...'), and a nominative "
        "compound that describes a person, with no noun for it to agree with, is the subject ('one whose ... is ...'). "
        "Add no noun or clause that has no word in the text, and leave out no word. A sentence of the text that has no verb takes 'is', 'are' or 'there is' in English, written "
        "plainly: never put a word in square brackets. An adjective or participle that agrees with a noun or pronoun in the next line of the same verse "
        "is written with that word repeated ('you, ...'); a repeated word is not an added word." + avagraha)
    if hints.term_rules:
        out["glossary"] = ("Doctrinal terms: use the glossary's renderings: " + hints.term_rules + ". A glossary term is written as its English rendering only, never left "
                           "untranslated. Before using a rendering, look at the word's case: a glossary word standing alone in the instrumental or ablative beside a verb "
                           "is normally an adverb of manner, and is translated as an English adverb.")
    if hints.bare:
        out["names"] = ("These words of this text are names, titles and kinship words: write each bare, exactly as shown (the plural with an English -s), wherever it occurs "
                        "and in whatever case form, as an ordinary word of the English sentence, with no backticks, quotation marks or italics and no English after it, as 'Ānanda' "
                        "is written in 'Ānanda said': " + ", ".join(hints.bare) + ".")
    if hints.address:
        out["address"] = (f"By their form these words of this text can be words of address: {', '.join(hints.address)}. Where one of them addresses someone (the sentence decides) "
                          "and is not a name, a title, a kinship word or a customary form of address, it is set off by commas, stands outside its clause (it is never the predicate "
                          "and never governed by 'in', 'to' or 'by') and is written `word` (English), with the word exactly as shown here. A formula of invocation or incantation quoted "
                          "in a text is addressed to the one it invokes: each of its words on this list is a word of address and is written `word` (English)"
                          + (", like `tāre` (saviour) in a formula to Tārā" if is_sa else "") + "; its closing exclamation is translated. Where it addresses no one it is plain "
                          f"English with no {lang} beside it, as is every word that is not on this list: only a word of this list is ever written in backticks.")
    if out["names"] and any(bare for _, bare in hints.marks.values()):
        out["names"] += (" In the text below, each such word is marked «like this»: the word itself is copied bare and not translated (the plural with an English -s), "
                         "but the English word that carries its case (by, of, to, from, in) is still written. The marks are not copied.")
    if out["address"] and any(describing for describing, _ in hints.marks.values()):
        out["address"] += (" In the text below, each possible describing word of address is marked ‹like this›: where it addresses someone it is set off by commas and "
                           "written `word` (English). The marks are not copied.")
    if hints.pronouns_glossed:
        out["particles"] = ("In the text below, each particle, each relative pronoun, and each personal pronoun or tad in a case other than the nominative is followed by its English in "
                            "braces: it is rendered once, in the English of its own sentence, and the braces are not copied. A brace holds only the English to write: where it "
                            "shows two words (who / which) write the one that fits, never both, and where it ends in a note after a comma (you, object) write only the English "
                            "before the comma.")
    elif hints.any_glossed:
        out["particles"] = ("In the text below, each particle is followed by its English in braces: it is rendered once, in the English of its own sentence, and the braces are not "
                            "copied. A brace holds only the English to write: where it shows two words (too / even) write the one that fits, never both.")
    if hints.any_fused:
        out["fused"] = "In the text below, a word that sandhi has fused with a small word is shown as its parts joined by ·; every part is translated, and the dots are not copied."
        if hints.any_compounds:
            out["fused"] += (" A long compound is shown the same way, as its members: every member is translated and none is left out; where a member is followed by its English in "
                             "braces, that English is the glossary's ruling for it (the braces are not copied). "
                             + ("Members joined by + are the items of a list: each is a separate item in English, in the text's order, with a comma after each, and the last is one more item, "
                                "never the thing the others describe. Members joined by · form one expression: " if hints.any_lists else "")
                             + ("T" if not hints.any_lists else "t") + "he last member is the thing named and the members before it say which: English puts the last member first and joins the rest "
                             "with 'of', or as adjectives, as 'dharma·cakra·pravartana' is 'the turning of the wheel of the Dhamma'; never a row of nouns with no word between them.")
    # "meanings" (the dictionary's meanings of unusual words) and "constructions" (grammar notes) stay empty until the Stage 1 loop
    # shows a text that needs them
    return {k: ("" if k in off else v) for k, v in out.items()}


def free_messages(groups: list[list], hints: Hints, off: set, earlier: tuple[str, str] | None = None) -> list[dict]:
    """The prompt for a pass: the instruction, the sections that are on, and the text; a later pass is given the earlier source and
    its translation first."""
    lang = LANGUAGE["name"]
    parts = [f"Translate the whole of the following {lang} text into natural idiomatic English. Translate it as a text, not line by line: you may merge, split and "
             "reorder sentences as English requires, and you must leave nothing out. Write only the translation, in paragraphs that follow the text's own (a verse keeps "
             "its lines): a blank line in the text ends a paragraph, so keep every paragraph end, and write a line that the text repeats each time it occurs."]
    parts += [t for t in sections_text(hints, off).values() if t]
    if earlier:
        parts.append(f"The part of the text before this one, and its translation, so that the translation continues as one:\n\n{lang} text:\n{earlier[0]}\n\nTranslation:\n{earlier[1]}\n\n"
                     "Translate only the next part, below, continuing that translation.")
    parts.append(f"{lang} text:\n" + render_text(groups, lambda u: marked_line(u, hints, off), stops=True))
    return [{"role": "system", "content": f"You are an expert translator of classical {lang} Buddhist texts into natural, idiomatic English."},
            {"role": "user", "content": "\n\n".join(parts)}]


# --------------------------------------------------------------------------------------
# After the reply
# --------------------------------------------------------------------------------------


def paragraphs_of(text: str) -> list[str]:
    return [p.strip() for p in re.split(r"\n\s*\n", text.strip()) if p.strip()]


def clean_text(text: str, hints: Hints, kinds: list[str] | None = None) -> str:
    """The reply as the free translation: the marks, dots and braces of the text's hints taken out, a gloss after a name or title
    removed, a backticked word that is not a word of address unwrapped, a capital where a paragraph or verse begins and a full stop
    where one ends. ``kinds`` are the kinds of the source blocks, when the reply has one paragraph for each."""
    from .pipeline import clean_reply, close_sentence, settle_braces, unwrap_unlisted
    text = settle_braces(clean_reply(text), hints.pairs)
    text = re.sub(r"\[([a-z][a-z' -]{0,30})\]", lambda m: m.group(1) if len(m.group(1).split()) <= 3 else m.group(0), text)      # a word the model supplied in square brackets ([is]): it stands, the brackets go
    for stem, render in hints.terms.items():             # a glossary term left in the English as the source word (mantra): its rendering, never the stem
        word = modern(stem)
        if render and word.lower() != render.lower():
            text = re.sub(r"(?<![`\w])" + re.escape(word) + r"(s?)(?![`\w])",
                          lambda m, r=render: (r[:1].upper() + r[1:] if m.group(0)[:1].isupper() else r) + m.group(1), text, flags=re.I)
    if hints.bare_forms:
        names = "|".join(map(re.escape, hints.bare_forms))
        text = re.sub(r"`?\b(" + names + r")(s?)`?\s*\([^()]*\)", r"\1\2", text, flags=re.I)
        text = re.sub(r"`(" + names + r")(s?)`", r"\1\2", text, flags=re.I)         # a name or title the model put in backticks: it is an ordinary word of the sentence
    text = unwrap_unlisted(text, hints.addressable)
    out = []
    paras = paragraphs_of(text)
    for i, para in enumerate(paras):
        lines = [ln.strip() for ln in para.split("\n") if ln.strip()]
        lines[0] = lines[0][:1].upper() + lines[0][1:]
        kind = kinds[i] if kinds and len(kinds) == len(paras) else ("para" if len(para.split()) > 6 else "heading")
        if kind == "para":
            lines[-1] = close_sentence(lines[-1])
        out.append("\n".join(lines))
    return australian("\n\n".join(out))                          # the models write characterized and practicing whatever the rule says


def match_paragraphs(n_blocks: int, english: str) -> list[str] | None:
    """The Stage 1 page: the free translation's paragraphs, one for each block of the document when their counts agree; None when
    they do not, and the free text is given as it is."""
    paras = paragraphs_of(english)
    return paras if len(paras) == n_blocks else None


def too_short(source_words: int, n_blocks: int, english: str) -> bool:
    """The translation has fewer paragraphs than the source has blocks and is also too short for it: it stopped before the end."""
    return len(paragraphs_of(english)) < n_blocks and len(english.split()) < SHORT_RATIO * source_words


# --------------------------------------------------------------------------------------
# The stage
# --------------------------------------------------------------------------------------


@dataclass
class Stage1Result:
    text: str                                  # the free translation, cleaned
    raw: str                                   # as the model wrote it, passes joined
    stats: dict = field(default_factory=dict)
    matched: list | None = None                # its paragraphs, one per block, when the counts agree


def plan_passes(tr, groups: list[list], hints: Hints, off: set, ctx: int):
    """The passes the context window and the output limit allow for these blocks (one when the whole text fits), and the function that
    estimates a pass's reply in tokens."""
    think, headroom = tr.s.think_for(1), tr.s.thinking_headroom
    block_tokens = {id(g): tr._estimate(render_text([g], lambda u: marked_line(u, hints, off), stops=True)) for g in groups}
    fixed = tr._estimate("\n\n".join(t for t in sections_text(hints, off).values() if t)) + 600

    def reply_tokens(gs: list) -> int:
        return 6 * sum(u.words for g in gs for u in g) + 128

    def cost(gs: list) -> int:
        return pass_cost(fixed + sum(block_tokens[id(g)] for g in gs), reply_tokens(gs), think, headroom)

    return plan(groups, cost, ctx), reply_tokens


def prompts(tr, units: list, ctx: int) -> tuple[list[list[dict]], int]:
    """The prompt of Stage 1's first pass, exactly as ``run`` sends it (a later pass is given the earlier replies, which only a run
    has), and how many passes the planner cuts the text into."""
    active = [u for u in units if u.source.strip()]
    groups = block_groups(active)
    hints = hints_for(tr, active)
    off = set(tr.s.stage1_off)
    passes, _ = plan_passes(tr, groups, hints, off, ctx)
    return ([free_messages(passes[0], hints, off)] if passes else []), len(passes)


def run(tr, units: list, whole_source: str = "") -> Stage1Result:
    """Run Stage 1 on the whole text: one pass when the context window holds it, else the passes the planner cuts, each given what
    came before. A reply cut at its limit is continued; a translation that stops short is asked for its tail."""
    t0 = time.time()
    active = [u for u in units if u.source.strip()]
    groups = block_groups(active)
    hints = hints_for(tr, active)
    off = set(tr.s.stage1_off)
    model = tr.models.get("stage1")
    ctx = tr._context_of(model)
    think, headroom = tr.s.think_for(1), tr.s.thinking_headroom
    words = lambda gs: sum(u.words for g in gs for u in g)
    passes, reply_tokens = plan_passes(tr, groups, hints, off, ctx)
    stats = {"units": len(active), "blocks": len(groups), "passes": 0, "continuations": 0, "tails": 0,
             "plan": [[g[0].number for g in p] for p in passes]}
    pieces: list[str] = []
    done_groups: list[list] = []

    def ask(messages: list[dict], reply_est: int) -> tuple[str, str | None]:
        prompt = messages[-1]["content"]
        budget = output_budget(reply_est, ctx, tr._estimate(prompt), think, headroom, tr.s.max_output_tokens)
        reply = tr._chat("stage1", model, messages, budget, think)
        return strip_wrapper(reply.text), reply.finish_reason

    for chunk in passes:
        earlier = ("\n\n".join(_plain_of(done_groups)), "\n\n".join(pieces)) if pieces else None
        messages = free_messages(chunk, hints, off, earlier)
        tr.progress(f"stage 1: {len(chunk)} block(s) [{chunk[0][0].number}…{chunk[-1][-1].number}]")
        stats["passes"] += 1
        text, finish = ask(messages, reply_tokens(chunk))
        for _ in range(MAX_CONTINUATIONS):
            if finish != "length":
                break
            stats["continuations"] += 1
            messages = messages + [{"role": "assistant", "content": text},
                                   {"role": "user", "content": "Continue the translation exactly from where you stopped, mid-sentence if need be. Write only the rest, without repeating anything."}]
            more, finish = ask(messages, reply_tokens(chunk))
            text = text.rstrip() + (" " if not more.startswith("\n") else "") + more.lstrip(" ")
        for _ in range(MAX_TAILS):
            if not too_short(words(chunk), len(chunk), text):
                break
            stats["tails"] += 1
            have = len(paragraphs_of(text))
            rest = chunk[have:]
            if not rest:
                break
            tail_messages = free_messages(rest, hints, off, ("\n\n".join(_plain_of(chunk[:have])), text))
            more, _ = ask(tail_messages, reply_tokens(rest))
            text = text.rstrip() + "\n\n" + more.lstrip()
        pieces.append(text)
        done_groups.extend(chunk)
    raw = "\n\n".join(pieces)
    kinds = [g[0].block.kind for g in groups]
    clean = clean_text(raw, hints, kinds)
    matched = match_paragraphs(len(groups), clean)
    stats.update(words_source=words(groups), words_english=len(clean.split()), paragraphs=len(paragraphs_of(clean)),
                 complete=not too_short(words(groups), len(groups), clean), matched=matched is not None,
                 seconds=round(time.time() - t0, 2))
    tr.runlog.keep("stage1.txt", clean + "\n")
    tr.runlog.stage("stage1", **stats)
    return Stage1Result(clean, raw, stats, matched)


def _plain_of(groups: list[list]) -> list[str]:
    return [_joiner(g).join(x for x in (plain_line(u) for u in g) if x) for g in groups]
