"""Australian spelling, applied after a reply.

Every prompt of kavi says "Use Australian spelling", and every model ignores it on some words in every run (characterized, practicing, color, savior): a rule of
spelling is mechanical, so it is applied in code, to the Stage 1 text, the Stage 2 glosses and the Stage 3 lines, and the models are left to write English.
Only words with a certain Australian form are changed: the -ize and -yze verbs (realize, characterize, analyze) with their forms, the -or and -er words
(color, favor, center) and a short list of others; a word that merely looks like one (size, prize, seize, honorific, laboratory) is left alone.
"""

from __future__ import annotations

import re

WORD_RE = re.compile(r"[A-Za-z]+")
IZE_RE = re.compile(r"^(\w*?[a-z])(iz|yz)(e|es|ed|ing|ation|ations|er|ers)$", re.I)
KEEP_IZE = frozenset("size sizes sized sizing prize prizes prized seize seizes seized seizing capsize capsized resize resized oversize oversized undersized bronze".split())
OR_BASES = {"color": "colour", "favor": "favour", "honor": "honour", "labor": "labour", "neighbor": "neighbour", "behavior": "behaviour", "savior": "saviour", "vapor": "vapour",
            "rumor": "rumour", "humor": "humour", "flavor": "flavour", "harbor": "harbour", "endeavor": "endeavour", "armor": "armour", "odor": "odour", "splendor": "splendour",
            "valor": "valour", "vigor": "vigour", "rigor": "rigour", "fervor": "fervour", "candor": "candour", "clamor": "clamour", "glamor": "glamour", "parlor": "parlour",
            "tumor": "tumour", "demeanor": "demeanour", "savor": "savour", "ardor": "ardour"}
OR_SUFFIXES = ("", "s", "ed", "ing", "ful", "fully", "less", "able", "ably", "ite", "ites", "al", "ally", "ist", "ists", "er", "ers")
RE_WORDS = {"center": "centre", "fiber": "fibre", "theater": "theatre", "meter": "metre", "caliber": "calibre", "somber": "sombre", "luster": "lustre", "specter": "spectre",
            "scepter": "sceptre", "saber": "sabre"}                                   # + s only (centering and centered would need more than the base)
EXACT = {"practicing": "practising", "practiced": "practised", "aging": "ageing", "gray": "grey", "grays": "greys", "defense": "defence", "defenses": "defences",
         "offense": "offence", "offenses": "offences", "analog": "analogue", "catalog": "catalogue", "dialog": "dialogue", "plow": "plough", "plowed": "ploughed",
         "skeptic": "sceptic", "skeptics": "sceptics", "skeptical": "sceptical", "sulfur": "sulphur", "mold": "mould", "molds": "moulds", "cozy": "cosy",
         "mustache": "moustache", "pajamas": "pyjamas", "enrollment": "enrolment", "fulfillment": "fulfilment", "installment": "instalment", "skillful": "skilful",
         "willful": "wilful", "judgement": "judgement", "unwavering": "unwavering"}


def _case(original: str, new: str) -> str:
    return new[:1].upper() + new[1:] if original[:1].isupper() else new


def australian_word(word: str) -> str:
    """The Australian spelling of one word, or the word itself."""
    low = word.lower()
    if low in EXACT:
        return _case(word, EXACT[low])
    if low in KEEP_IZE:
        return word
    m = IZE_RE.match(word)
    if m and len(m.group(1)) >= 3:
        return m.group(1) + ("is" if m.group(2).lower() == "iz" else "ys") + m.group(3)
    for base, au in OR_BASES.items():
        if low.startswith(base) and low[len(base):] in OR_SUFFIXES:
            return _case(word, au + low[len(base):])
    for base, au in RE_WORDS.items():
        if low == base or low == base + "s":
            return _case(word, au + low[len(base):])
    return word


def australian(text: str) -> str:
    """The text with each word in its Australian spelling."""
    return WORD_RE.sub(lambda m: australian_word(m.group(0)), text)
