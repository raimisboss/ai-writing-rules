#!/usr/bin/env python3
"""Deterministic checker for Raimis Boss English (UK and US) prose rules.

Exit behaviour:
    - Exits 1 on objective spelling, date or punctuation [error] hits.
    - Exits 0 on editorial [review] or [quote-review] suggestions unless --strict is set.
    - Exits 2, without checking anything, if a file is missing, unreadable, empty or not UTF-8.
    - A passing run establishes only that the implemented checks passed.

Usage:
    python3 scripts/check-prose.py path/to/draft.md [more_files...]
    python3 scripts/check-prose.py --script path/to/youtube-script.md
    python3 scripts/check-prose.py --self-test
    cat draft.md | python3 scripts/check-prose.py -
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

WPM_AVATAR = 130

# Genuine UK words and names that only look like US -ize forms
UK_IZE_ALLOW_RE = re.compile(
    r"(?:(?:bite|cap|down|family|full|king|life|mid|out|over|pint|plus|queen|re|right|super|under|un|up)?siz|"
    r"(?:re)?seiz|priz)(?:e|es|ed|er|ers|ing|able)|assizes?|baizes?|maizes?|belize|pfizer",
    re.I,
)

# Known proper-name / product / UI phrases whose US spelling must stay intact
PROPER_NAME_SPANS_RE = re.compile(
    r"\b(?:"
    r"(?:Help|Admin|Security|Trust|Support|Control|Download|Action|Notification|Privacy|Compliance|Partner|Developer|Learning|Resource|Account|Billing|Safety|Service|Status|Command|Data|Cloud|Operations|Research|National|World|Trade|Medical)\s+Center"
    r"|Center\s+for\s+[A-Z][A-Za-z0-9-]*"
    r"|Department\s+of\s+(?:Defense|Labor)"
    r"|Program\s+Files"
    r"|Microsoft\s+Defender(?:\s+for\s+[A-Z][A-Za-z]+)?"
    r")\b"
)

# Objective US spelling / idiom errors in non-quoted British prose
US_EXACT_WORDS = {
    "acknowledgment": "acknowledgement",
    "acknowledgments": "acknowledgements",
    "afterward": "afterwards",
    "aging": "ageing",
    "aluminum": "aluminium",
    "anesthetic": "anaesthetic",
    "anesthetics": "anaesthetics",
    "artifact": "artefact",
    "artifacts": "artefacts",
    "behavior": "behaviour",
    "behavioral": "behavioural",
    "behaviors": "behaviours",
    "canceled": "cancelled",
    "canceling": "cancelling",
    "catalog": "catalogue",
    "catalogs": "catalogues",
    "cellphone": "mobile (UK idiom)",
    "cellphones": "mobiles (UK idiom)",
    "center": "centre",
    "centered": "centred",
    "centers": "centres",
    "color": "colour",
    "colored": "coloured",
    "coloring": "colouring",
    "colors": "colours",
    "cozy": "cosy",
    "defense": "defence",
    "defenses": "defences",
    "enroll": "enrol",
    "enrollment": "enrolment",
    "estrogen": "oestrogen",
    "favor": "favour",
    "favored": "favoured",
    "favorite": "favourite",
    "favorites": "favourites",
    "favors": "favours",
    "fiber": "fibre",
    "fibers": "fibres",
    "fueled": "fuelled",
    "fueling": "fuelling",
    "fulfill": "fulfil",
    "fulfillment": "fulfilment",
    "gotten": "got",
    "gray": "grey",
    "grays": "greys",
    "honor": "honour",
    "honored": "honoured",
    "honors": "honours",
    "installment": "instalment",
    "installments": "instalments",
    "labeled": "labelled",
    "labeling": "labelling",
    "labor": "labour",
    "labored": "laboured",
    "labors": "labours",
    "liter": "litre",
    "liters": "litres",
    "maneuver": "manoeuvre",
    "maneuvers": "manoeuvres",
    "math": "maths",
    "modeled": "modelled",
    "modeling": "modelling",
    "mold": "mould",
    "molt": "moult",
    "neighbor": "neighbour",
    "neighborhood": "neighbourhood",
    "neighbors": "neighbours",
    "offense": "offence",
    "offenses": "offences",
    "pediatric": "paediatric",
    "plow": "plough",
    "pretense": "pretence",
    "rumor": "rumour",
    "rumors": "rumours",
    "signaled": "signalled",
    "signaling": "signalling",
    "skeptic": "sceptic",
    "skeptical": "sceptical",
    "skepticism": "scepticism",
    "skeptics": "sceptics",
    "smolder": "smoulder",
    "smoldering": "smouldering",
    "specialty": "speciality",
    "theater": "theatre",
    "theaters": "theatres",
    "toward": "towards",
    "traveled": "travelled",
    "traveling": "travelling",
    "vacation": "holiday (UK idiom)",
}

# Objective UK spelling errors in non-quoted US prose (--lang en-us)
UK_EXACT_WORDS = {
    "acknowledgement": "acknowledgment",
    "acknowledgements": "acknowledgments",
    "afterwards": "afterward",
    "ageing": "aging",
    "aluminium": "aluminum",
    "anaesthetic": "anesthetic",
    "anaesthetics": "anesthetics",
    "analyse": "analyze",
    "analysed": "analyzed",
    "analysing": "analyzing",
    "anonymise": "anonymize",
    "anonymised": "anonymized",
    "anonymising": "anonymizing",
    "artefact": "artifact",
    "artefacts": "artifacts",
    "authorise": "authorize",
    "authorised": "authorized",
    "authorising": "authorizing",
    "behaviour": "behavior",
    "behavioural": "behavioral",
    "behaviours": "behaviors",
    "cancelled": "canceled",
    "cancelling": "canceling",
    "catalogue": "catalog",
    "catalogues": "catalogs",
    "categorise": "categorize",
    "categorised": "categorized",
    "categorising": "categorizing",
    "centre": "center",
    "centred": "centered",
    "centres": "centers",
    "colour": "color",
    "coloured": "colored",
    "colouring": "coloring",
    "colours": "colors",
    "cosy": "cozy",
    "customise": "customize",
    "customised": "customized",
    "customising": "customizing",
    "defence": "defense",
    "defences": "defenses",
    "enrol": "enroll",
    "enrolment": "enrollment",
    "favour": "favor",
    "favoured": "favored",
    "favourite": "favorite",
    "favourites": "favorites",
    "favours": "favors",
    "fibre": "fiber",
    "fibres": "fibers",
    "fuelled": "fueled",
    "fuelling": "fueling",
    "fulfil": "fulfill",
    "fulfilment": "fulfillment",
    "grey": "gray",
    "greys": "grays",
    "honour": "honor",
    "honoured": "honored",
    "honours": "honors",
    "instalment": "installment",
    "instalments": "installments",
    "judgement": "judgment",
    "labelled": "labeled",
    "labelling": "labeling",
    "labour": "labor",
    "laboured": "labored",
    "labours": "labors",
    "licence": "license",
    "licences": "licenses",
    "litre": "liter",
    "litres": "liters",
    "manoeuvre": "maneuver",
    "manoeuvres": "maneuvers",
    "maths": "math",
    "maximise": "maximize",
    "maximised": "maximized",
    "maximising": "maximizing",
    "minimise": "minimize",
    "minimised": "minimized",
    "minimising": "minimizing",
    "modelled": "modeled",
    "modelling": "modeling",
    "mould": "mold",
    "moult": "molt",
    "neighbour": "neighbor",
    "neighbourhood": "neighborhood",
    "neighbours": "neighbors",
    "oestrogen": "estrogen",
    "offence": "offense",
    "offences": "offenses",
    "organise": "organize",
    "organised": "organized",
    "organises": "organizes",
    "organising": "organizing",
    "organisation": "organization",
    "organisations": "organizations",
    "paediatric": "pediatric",
    "paralyse": "paralyze",
    "paralysed": "paralyzed",
    "paralysing": "paralyzing",
    "plough": "plow",
    "practise": "practice",
    "practised": "practiced",
    "practising": "practicing",
    "pretence": "pretense",
    "prioritise": "prioritize",
    "prioritised": "prioritized",
    "prioritising": "prioritizing",
    "programme": "program",
    "programmes": "programs",
    "realise": "realize",
    "realised": "realized",
    "realising": "realizing",
    "recognise": "recognize",
    "recognised": "recognized",
    "recognising": "recognizing",
    "rumour": "rumor",
    "rumours": "rumors",
    "sceptic": "skeptic",
    "sceptical": "skeptical",
    "scepticism": "skepticism",
    "sceptics": "skeptics",
    "signalled": "signaled",
    "signalling": "signaling",
    "smoulder": "smolder",
    "smouldering": "smoldering",
    "speciality": "specialty",
    "standardise": "standardize",
    "standardised": "standardized",
    "standardising": "standardizing",
    "summarise": "summarize",
    "summarised": "summarized",
    "summarising": "summarizing",
    "theatre": "theater",
    "theatres": "theaters",
    "towards": "toward",
    "travelled": "traveled",
    "travelling": "traveling",
    "tyre": "tire",
    "tyres": "tires",
}

# Further UK/US pairs, used in both directions
UK_US_PAIRS = {
    "armour": "armor",
    "behaviourally": "behaviorally",
    "cataloguing": "cataloging",
    "centimetre": "centimeter",
    "centimetres": "centimeters",
    "centring": "centering",
    "colourful": "colorful",
    "colourless": "colorless",
    "counselled": "counseled",
    "counselling": "counseling",
    "counsellor": "counselor",
    "counsellors": "counselors",
    "defenceless": "defenseless",
    "endeavour": "endeavor",
    "endeavours": "endeavors",
    "enrols": "enrolls",
    "favourable": "favorable",
    "favourably": "favorably",
    "favouring": "favoring",
    "favouritism": "favoritism",
    "flavour": "flavor",
    "flavoured": "flavored",
    "flavours": "flavors",
    "fulfils": "fulfills",
    "honourable": "honorable",
    "honourably": "honorably",
    "honouring": "honoring",
    "humour": "humor",
    "jewellery": "jewelry",
    "kilometre": "kilometer",
    "kilometres": "kilometers",
    "labouring": "laboring",
    "millimetre": "millimeter",
    "millimetres": "millimeters",
    "neighbouring": "neighboring",
    "odour": "odor",
    "odours": "odors",
    "skilful": "skillful",
    "skilfully": "skillfully",
    "traveller": "traveler",
    "travellers": "travelers",
    "vapour": "vapor",
    "wilful": "willful",
    "wilfully": "willfully",
}
US_EXACT_WORDS.update({us: uk for uk, us in UK_US_PAIRS.items()})
UK_EXACT_WORDS.update(UK_US_PAIRS)

# 'analyses' is also the plural noun, so it is not an objective error
CONTEXT_WORDS_US = {
    "analyses": "the US verb is 'analyzes'; the plural noun 'analyses' is fine",
}

# Context-dependent words: suggestions for editorial judgement (never hard failures)
CONTEXT_WORDS = {
    "dialog": "use 'dialogue' unless referring to a UI 'dialog box'",
    "judgment": "use 'judgement' unless referring to a court or tribunal ruling",
    "license": "noun in UK English is 'licence'; 'license' is verb only",
    "tire": "wheel is 'tyre' in UK English (verb 'to tire' is fine)",
    "meter": "unit of length is 'metre' in UK English (measuring device 'meter' is fine)",
    "attorney": "use 'solicitor' or 'lawyer' outside US contexts",
    "utilise": "prefer plain English 'use' unless context requires it",
    "utilised": "prefer plain English 'used' unless context requires it",
    "utilising": "prefer plain English 'using' unless context requires it",
}

# Shared English editorial & mechanical patterns
PATTERNS_EN_SHARED: list[tuple[re.Pattern[str], str, str]] = [
    (re.compile(r"—"), "error", "em dash found (use comma, brackets or spaced en dash ' – ')"),
    (re.compile(r"\bin order to\b", re.I), "review", "filler phrase 'in order to' (usually 'to')"),
    (re.compile(r"\bat this point in time\b", re.I), "review", "filler phrase 'at this point in time' (usually 'now')"),
    (re.compile(r"\bit(?:['’]s| is) worth noting\b", re.I), "review", "throat-clearing 'it's worth noting'"),
    (re.compile(r"\bin today(?:'s|’s)\b.*\blandscape\b", re.I), "review", "stock opening 'in today's ... landscape'"),
    (
        re.compile(
            r"\b(crucial|robust|seamless|seamlessly|delv(?:e|es|ed|ing)|unlock(?:s|ed|ing)?|"
            r"empower(?:s|ed|ing)?|leverag(?:e|es|ed|ing)|tapestry|myriad|plethora|game-changer|synergy|"
            r"pivotal|testaments?|underscor(?:e|es|ed)|(?<!, )underscoring|foster(?:s|ed|ing)?|transformative|"
            r"double-edged swords?)\b",
            re.I,
        ),
        "review",
        "flagged expression – review in context (keep precise uses such as 'financial leverage')",
    ),
    (re.compile(r"\bnavigat(?:e|es|ed|ing)\b", re.I), "review", "check 'navigate' – avoid metaphorical use"),
    (re.compile(r"(?:^\s*|(?<=[.!?]\s))(?:Furthermore|Additionally|Moreover|Ultimately),", re.I), "review", "mechanical transition opener"),
    (re.compile(r"\b(?:experts say|experts argue|studies show|many organisations find|many organizations find|critics argue)\b", re.I), "review", "vague authority – name the source or state the claim directly"),
    (re.compile(r"\bnot\s+(?!only\b)[^.,;:\n]{2,40},\s+but\b", re.I), "review", "possible 'not X, but Y' AI framing"),
    (re.compile(r"\b(?:it|this)(?:['’]s| is) not (?:an?|about|just)\b[^.;:\n]{1,60}[.;,–]\s+(?:it|this)(?:['’]s| is)\b", re.I), "review", "possible 'It's not X. It's Y.' AI framing"),
    (
        re.compile(
            r"\b(?:here(?:['’]s| is) the (?:thing|deal)|the (?:hard |uncomfortable )?truth is|the reality is|"
            r"what (?:nobody|no one) tells you|what most people (?:miss|get wrong)|you might be wondering|"
            r"this is where it gets interesting|this changes everything|let that sink in|read that again)\b"
            r"|\bhere(?:['’]s| is) (?:the problem|what (?:it|this) taught me)\b"
            r"|\bthat(?:['’]s| is) where (?:we|I) come in\b|\blet(?:['’]s| us) (?:get into it|dive in(?:to)?)\b"
            r"|\bthe best part(?::| is\b)",
            re.I,
        ),
        "review",
        "staged set-up – start with the fact itself",
    ),
    (
        re.compile(
            r"\bI(?:['’]d| would) love to hear (?:it\b|yours\b|your (?:thoughts|story|take)\b|what you think\b)"
            r"|\bwhat(?:['’]s| is) your take\?|\b(?:drop (?:it|them|yours)|let (?:me|us) know) in the comments\b"
            r"|\U0001F447",
            re.I,
        ),
        "review",
        "engagement bait – end on the decision or next step",
    ),
    (re.compile(r"\bno (?:hype|fluff|jargon)\b[^.!?\n]{0,30}\bjust\b", re.I), "review", "stock sales line – say what the reader gets"),
    (re.compile(r"\b(?:may|might|could|can) (?:potentially|possibly|perhaps)\b", re.I), "review", "stacked hedge – one is enough if the doubt is real"),
    (re.compile(r"\b(?:secret sauce|silver bullet|holy grail|growth engine)\b", re.I), "review", "decorative metaphor – say what happens"),
    (re.compile(r"\b(?:data|files|documents|records) (?:(?:lives?|sits?)(?=\s+(?:in|on|at|within|inside|across)\b)|(?:lives|sits)(?=\s*(?:[.,;:?!]|$)))", re.I), "review", "decorative metaphor – usually 'is stored'"),
    (re.compile(r"\b(?:thrilled|excited|humbled|proud) to (?:announce|share)\b|\bunpopular opinion:|(?:^|[.!?]\s+)(?:agree|thoughts)\?\s*$", re.I), "review", "stock LinkedIn line – open or end on the specific point"),
    (re.compile(r"\bI hope this helps\b|(?:^|[.!?]\s+)as an AI(?: language model| model| assistant)?,\s+I\b|\bcontentReference\[\S*|\boaicite\b|\bturn\d+search\d+\b", re.I), "review", "possible chatbot residue – if so, delete it and check any claim beside it"),
    (re.compile(r",\s+(?:highlighting|underscoring|showcasing|demonstrating|emphasising|emphasizing|signalling|signaling|reflecting)\b", re.I), "review", "possible trailing '-ing' commentary tail"),
    (
        re.compile(
            r"\b(?:conduct(?:s|ed|ing)? an? (?:assessment|review|audit|investigation|analysis)|"
            r"(?:make(?:s|ing)?|made)\s+a\s+decision|"
            r"perform(?:s|ed|ing)? an? (?:analysis|assessment|audit|review)|"
            r"carry(?:ing)? out an? (?:investigation|audit|review)|"
            r"carried out an? (?:investigation|audit|review)|"
            r"provide(?:s|d)? an? explanation|"
            r"give(?:s|n)? consideration to|"
            r"take(?:s|n)? into consideration)\b",
            re.I,
        ),
        "review",
        "hidden verb (nominalisation) – consider a direct active verb",
    ),
]

# Objective mechanical errors vs editorial suggestions (British English)
PATTERNS_EN: list[tuple[re.Pattern[str], str, str]] = [
    (re.compile(r"\b(?:e\.g\.|i\.e\.|Mr\.|Dr\.|U\.K\.|U\.S\.)", re.I), "error", "full stop in abbreviation (drop dots, or write 'for example'/'that is')"),
    (re.compile(r"\b(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2}(?:st|nd|rd|th)?,\s+\d{4}\b"), "error", "US date format (use '11 December 2026')"),
    (re.compile(r"\bcell phones?\b", re.I), "review", "US idiom 'cell phone' – prefer British 'mobile'"),
    (re.compile(r"\b(?:to|will|should|could|may|might|must|would|we|they)\s+table\s+(?:the|an?|this|that|it|any)\b|\btabl(?:ed|ing)\b", re.I), "review", "'table' as a verb is ambiguous between UK and US English (use 'raise' or 'postpone')"),
    (re.compile(r"\b(?:(?<!theory )to|will|should|could|can|may|might|must|would|we|you|they)\s+practice\s+\w", re.I), "review", "verb in UK English is 'practise'; 'practice' is noun only"),
    (re.compile(r"\b(?:training|awareness|education|loyalty|mentoring|exchange|research|television|TV|radio)\s+programs?\b", re.I), "review", "use 'programme' unless referring to software or a named US programme"),
    (re.compile(r"\bfiscal year\b", re.I), "review", "US idiom 'fiscal year' – use 'financial year' in UK contexts"),
    *PATTERNS_EN_SHARED,
]

# Objective mechanical errors vs editorial suggestions (US English)
PATTERNS_EN_US: list[tuple[re.Pattern[str], str, str]] = [
    (re.compile(r"\b\d{1,2}(?:st|nd|rd|th)?\s+(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{4}\b"), "error", "UK date format (use 'December 11, 2026')"),
    (re.compile(r"\bdialogue box(?:es)?\b", re.I), "review", "in a user interface, US English uses 'dialog box'"),
    (re.compile(r"\butiliz(?:e|ed|ing)\b", re.I), "review", "prefer plain English 'use' unless context requires it"),
    *PATTERNS_EN_SHARED,
]

IZE_RE = re.compile(
    r"\b([A-Za-z]+(?:[iy]z(?:e|es|ed|er|ers|ing|able)|iz(?:ation|ations|ational|ationally)))\b", re.I
)
# In US English a word ending in -ise is a UK spelling unless it is one of these, which keep the 's' in both
ISE_RE = re.compile(r"[a-z]+is(?:e|es|ed|er|ers|ing|able|ation|ations|ational|ationally)", re.I)
LYSE_RE = re.compile(r"(?:psychoana|ana|cata|dia|electro|hydro|para)lys(?:e|ed|er|ers|ing|able)", re.I)
US_ISE_ALLOW_RE = re.compile(
    r"(?:counter|dis|en|disen|fore|im|in|mis|non|out|over|pre|re|super|un|under)?"
    r"(?:[a-z]*(?:rais|prais|nois|pois|wis|guis|cruis|bruis|brais|chais|eis)|"
    r"(?:ad|de|impro|re|super|tele)?vis|(?:a|counter|en|high|low|mid|moon|sun|up)?ris|"
    r"advertis|anis|appris|ceris|chastis|chemis|circumcis|compris|compromis|concis|demis|despis|enterpris|"
    r"excis|exercis|exorcis|expertis|franchis|incis|liais|malais|marquis|mayonnais|merchandis|mis|mortis|"
    r"paradis|practis|precis|premis|promis|repris|surmis|surpris|tortois|treatis|trellis|turquois|valis|"
    r"bourgeois|hollandais|polonais|cris|dais|iris|mantis|metropolis|necropolis|pelvis|penis|ibis|clematis|epidermis|cannabis|portcullis|"
    r"ambrois|blais|denis|elis|elois|helois|kais|lois|louis)"
    r"(?:e|es|ed|er|ers|ing|able|ation|ations|ational|ationally)|disable",
    re.I,
)
WORD_RE = re.compile(r"\b([A-Za-z]+)\b")
INLINE_CODE_RE = re.compile(r"`[^`]+`")
# A Markdown link definition, '[label]: path'. Anything Markdown would not read as one, such as
# '[note]: two words', stays prose. Inline links are handled by blank_link_targets().
LINK_DEFINITION_RE = re.compile(r"^( {0,3}\[[^\]^][^\]]*\]:)\s*(?:<[^>\n]*>|\S+)(?=\s*$|\s+[\"'(])")
HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.S)
URL_RE = re.compile(r"https?://\S+")
SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?])\s+")
INLINE_DOUBLE_QUOTE_RE = re.compile(r'"([^"\n]+)"|“([^”\n]+)”')
INLINE_SINGLE_QUOTE_RE = re.compile(r"(?:(?<=^)|(?<=[\s(\[–-]))'([^'\n]+)'(?=$|[\s.,;:!?)\]])")
# The curly apostrophe is also the closing mark. One between two letters does not end the quotation. Nor does
# one after an 's' if a closing mark is still to come and either the next word has a capital (‘Users’ Settings’)
# or that later mark cannot be a possessive. Otherwise the quotation ends, so an error is not hidden.
INLINE_CURLY_SINGLE_QUOTE_RE = re.compile(
    r"‘(?:[^‘’\n]|(?<=\w)’(?=\w)|(?<=[sS])’(?=\s(?:[A-Z][^‘\n]*’(?!\w)|"
    r"[^‘\n]*(?:(?<![sS])’(?!\w)|’(?=\s*(?:$|[.,;:!?)\]]))))))+’"
)


def link_target_end(line: str, start: int) -> int:
    """Return where the link destination starting at `start` ends, or -1 if this is not a Markdown link."""
    if line.startswith("<", start):
        end = line.find(">", start) + 1
        if not end:
            return -1
    else:
        end, depth = start, 0
        while end < len(line) and not line[end].isspace():
            if line[end] == "\\" and line[end + 1 : end + 2] in ("(", ")", "\\"):
                end += 1
            elif line[end] == "(":
                depth += 1
                if depth > 32:  # the limit in CommonMark's own parser
                    return -1
            elif line[end] == ")":
                if depth == 0:
                    break
                depth -= 1
            end += 1
        if depth or end == start:
            return -1
    rest = line[end:]
    after = rest.lstrip()
    closes = after.startswith(")") or (after != rest and after.startswith(('"', "'", "(")))
    return end if closes else -1


def blank_link_targets(line: str) -> str:
    """Remove the path from '](path "title")'. Link text and titles stay, because readers see them."""
    out: list[str] = []
    pos = 0
    while (mark := line.find("](", pos)) >= 0:
        start = mark + 2
        while start < len(line) and line[start].isspace():
            start += 1
        end = link_target_end(line, start)
        out.append(line[pos : mark + 2])
        pos = end if end >= 0 else mark + 2
    out.append(line[pos:])
    return "".join(out)


def strip_non_prose(line: str) -> str:
    line = INLINE_CODE_RE.sub("", line)
    line = blank_link_targets(line)
    line = LINK_DEFINITION_RE.sub(r"\1", line)
    line = URL_RE.sub("", line)
    return line


def find_spans(line: str, regexes: tuple[re.Pattern[str], ...]) -> list[tuple[int, int]]:
    spans: list[tuple[int, int]] = []
    for regex in regexes:
        for m in regex.finditer(line):
            spans.append((m.start(), m.end()))
    return spans


def inside_spans(start: int, end: int, spans: list[tuple[int, int]]) -> bool:
    return any(s <= start and end <= e for s, e in spans)


def blank_non_prose_blocks(text: str) -> list[str]:
    """Return the lines with fenced code and HTML comments blanked, keeping line numbers."""
    lines = text.splitlines()
    out: list[str] = []
    fence = ""
    in_comment = False
    for idx, line in enumerate(lines):
        if in_comment:
            end = line.find("-->")
            if end < 0:
                out.append("")
                continue
            line = line[end + 3 :]
            in_comment = False
        stripped = line.strip()
        if fence:
            if stripped.startswith(fence):
                fence = ""
            out.append("")
            continue
        if stripped.startswith(("```", "~~~")):
            fence = stripped[:3]
            out.append("")
            continue
        line = HTML_COMMENT_RE.sub("", INLINE_CODE_RE.sub("", line))
        start = line.find("<!--")
        # An unclosed marker hides nothing, so a stray '<!--' cannot switch the checker off
        if start >= 0 and any("-->" in later for later in lines[idx + 1 :]):
            line = line[:start]
            in_comment = True
        out.append(line)
    return out


def extract_prose_paragraphs(text: str) -> list[tuple[int, str]]:
    """Return (start_line, paragraph_text) for running prose paragraphs."""
    paragraphs: list[tuple[int, str]] = []
    buf: list[str] = []
    start_line = 1

    def flush() -> None:
        if buf:
            paragraphs.append((start_line, " ".join(buf)))
            buf.clear()

    for idx, raw_line in enumerate(blank_non_prose_blocks(text), start=1):
        stripped = raw_line.strip()
        if (
            not stripped
            or stripped.startswith("#")
            or stripped.startswith(">")
            or stripped.startswith("|")
            or stripped.startswith("---")
            or re.match(r"^(?:[-*+]|\d+\.)\s+", stripped)
        ):
            flush()
            continue
        if not buf:
            start_line = idx
        buf.append(strip_non_prose(stripped))

    flush()
    return paragraphs


def analyse_pacing(
    text: str,
    filename: str,
    script_mode: bool,
) -> tuple[dict[str, object], list[str]]:
    """Compute word count, 130 WPM spoken duration, sentence length and rhythm hints."""
    paragraphs = extract_prose_paragraphs(text)
    all_words: list[str] = []
    sentence_lengths: list[int] = []
    pacing_reviews: list[str] = []
    max_sentence_words = 20 if script_mode else 28

    for start_line, para in paragraphs:
        words = re.findall(r"\b[\w'-]+\b", para)
        all_words.extend(words)
        sentences = [
            s.strip()
            for s in SENTENCE_SPLIT_RE.split(para)
            if s.strip()
        ]
        para_lengths: list[int] = []

        for sent in sentences:
            s_words = re.findall(r"\b[\w'-]+\b", sent)
            if not s_words:
                continue
            wc = len(s_words)
            sentence_lengths.append(wc)
            para_lengths.append(wc)
            if wc > max_sentence_words:
                label = "script sentence" if script_mode else "sentence"
                pacing_reviews.append(
                    f"{filename}:{start_line}: [review] long {label} ({wc} words; aim <= {max_sentence_words}) – consider splitting"
                )

        if len(para_lengths) >= 4 and (max(para_lengths) - min(para_lengths)) <= 3:
            pacing_reviews.append(
                f"{filename}:{start_line}: [review] flat sentence rhythm ({len(para_lengths)} sentences all {min(para_lengths)}–{max(para_lengths)} words)"
            )

    total_words = len(all_words)
    seconds = round((total_words / WPM_AVATAR) * 60) if total_words else 0
    avg_len = round(sum(sentence_lengths) / len(sentence_lengths), 1) if sentence_lengths else 0.0
    longest = max(sentence_lengths) if sentence_lengths else 0
    first_15s = " ".join(all_words[: round(WPM_AVATAR * 0.25)])

    stats: dict[str, object] = {
        "words": total_words,
        "sentences": len(sentence_lengths),
        "avg_sentence_words": avg_len,
        "longest_sentence_words": longest,
        "spoken_seconds": seconds,
        "first_15s_preview": first_15s,
    }
    return stats, pacing_reviews


def format_duration(seconds: int) -> str:
    mins, secs = divmod(seconds, 60)
    if mins:
        return f"{mins}m {secs:02d}s"
    return f"{secs}s"


def check_text(
    text: str,
    filename: str,
    lang: str = "en",
    script_mode: bool = False,
    include_pacing: bool = False,
) -> tuple[list[str], list[str], dict[str, object]]:
    errors: list[str] = []
    reviews: list[str] = []

    def record(severity: str, is_quoted: bool, line_no: int, message: str) -> None:
        if is_quoted:
            reviews.append(f"{filename}:{line_no}: [quote-review] {message}")
        elif severity == "error":
            errors.append(f"{filename}:{line_no}: [error] {message}")
        else:
            reviews.append(f"{filename}:{line_no}: [review] {message}")

    for idx, raw_line in enumerate(blank_non_prose_blocks(text), start=1):
        stripped = raw_line.strip()
        is_blockquote = stripped.startswith(">")
        line = strip_non_prose(raw_line)
        quoted_spans = find_spans(line, (INLINE_DOUBLE_QUOTE_RE, INLINE_SINGLE_QUOTE_RE, INLINE_CURLY_SINGLE_QUOTE_RE))
        proper_spans = find_spans(line, (PROPER_NAME_SPANS_RE,))

        if lang == "en":
            for m in IZE_RE.finditer(line):
                word = m.group(1)
                if not UK_IZE_ALLOW_RE.fullmatch(word):
                    if inside_spans(m.start(), m.end(), proper_spans):
                        continue
                    in_q = is_blockquote or inside_spans(m.start(), m.end(), quoted_spans)
                    record("error", in_q, idx, f"US -ize/-yze spelling '{word}'")

            for m in WORD_RE.finditer(line):
                word = m.group(1)
                low = word.lower()
                if inside_spans(m.start(), m.end(), proper_spans):
                    continue
                in_q = is_blockquote or inside_spans(m.start(), m.end(), quoted_spans)
                if low in US_EXACT_WORDS:
                    record("error", in_q, idx, f"'{word}' -> {US_EXACT_WORDS[low]}")
                elif low in CONTEXT_WORDS:
                    record("review", in_q, idx, f"'{word}' – {CONTEXT_WORDS[low]}")

            patterns = PATTERNS_EN
        else:
            for m in WORD_RE.finditer(line):
                word = m.group(1)
                low = word.lower()
                if inside_spans(m.start(), m.end(), proper_spans):
                    continue
                in_q = is_blockquote or inside_spans(m.start(), m.end(), quoted_spans)
                if low in UK_EXACT_WORDS:
                    record("error", in_q, idx, f"'{word}' -> {UK_EXACT_WORDS[low]}")
                elif LYSE_RE.fullmatch(word) or (ISE_RE.fullmatch(word) and not US_ISE_ALLOW_RE.fullmatch(word)):
                    record("error", in_q, idx, f"UK -ise/-yse spelling '{word}'")
                elif low in CONTEXT_WORDS_US:
                    record("review", in_q, idx, f"'{word}' – {CONTEXT_WORDS_US[low]}")

            patterns = PATTERNS_EN_US

        for pattern, severity, message in patterns:
            for m in pattern.finditer(line):
                in_q = is_blockquote or inside_spans(m.start(), m.end(), quoted_spans)
                record(severity, in_q, idx, f"{message} (matched: '{m.group(0)}')")

    stats, pacing_reviews = analyse_pacing(text, filename, script_mode=script_mode)
    if include_pacing or script_mode:
        reviews.extend(pacing_reviews)

    return errors, reviews, stats


def run_self_test() -> int:
    if not __debug__:
        # python -O removes every assert below, so a pass would mean nothing
        print("SELF-TEST NOT RUN: start Python without -O or PYTHONOPTIMIZE.", file=sys.stderr)
        return 2

    # 1. Clean British prose with double quotes, genuine -ize words and proper UI names ('Help Center')
    clean = (
        'Last month a 40-person firm pasted files into a free chatbot and later checked the Help Center. '
        'Staff said "we needed it fast", and nobody meant any harm. '
        'They resized the budget, seized control of retention settings and wrote a one-page rule on 11 December 2026.\n'
    )
    errs, revs, stats = check_text(clean, "clean.md", lang="en", include_pacing=True)
    assert not errs and not revs, f"Expected clean pass, got errors={errs}, reviews={revs}"
    assert stats["words"] > 40 and stats["spoken_seconds"] > 0, f"Unexpected stats: {stats}"

    # 2. Objective US spellings & punctuation fail as [error]; editorial style hits are [review]
    dirty = (
        "In today's rapidly evolving landscape, experts say organizations must leverage robust tools — "
        "e.g. on December 11, 2026 — in order to analyze behavior, highlighting the color. "
        "Leaders must conduct an assessment before they make a decision.\n"
    )
    errs, revs, _ = check_text(dirty, "dirty.md", lang="en")
    assert len(errs) >= 7, f"Expected >=7 objective errors on dirty text, got {len(errs)}: {errs}"
    assert any("flagged expression" in r for r in revs), f"Expected editorial review for leverage/robust, got {revs}"
    assert any("nominalisation" in r for r in revs), f"Expected nominalisation hint, got {revs}"

    # 3. Legitimate domain vocabulary ('financial leverage') must NOT hard-fail
    fin = "The firm cut financial leverage before refinancing its debt.\n"
    errs_fin, revs_fin, _ = check_text(fin, "finance.md", lang="en")
    assert not errs_fin, f"Legitimate 'financial leverage' must not trigger hard error: {errs_fin}"
    assert len(revs_fin) == 1 and "[review]" in revs_fin[0], f"Expected 1 editorial review, got {revs_fin}"

    # 4. Accurate system subject ('The server rejected the request.') must pass cleanly
    sys_msg = "The server rejected the request.\n"
    errs_sys, revs_sys, _ = check_text(sys_msg, "system.md", lang="en")
    assert not errs_sys and not revs_sys, f"Expected clean pass on system sentence, got {errs_sys} {revs_sys}"

    # 5. Quoted UI labels ('Customize', "Customize") and proper names (Help Center, Program Files) must not fail
    ui_label = 'Select "Customize" in Settings, or check the Microsoft 365 Admin Center and Program Files.\n'
    errs_ui, revs_ui, _ = check_text(ui_label, "ui.md", lang="en")
    assert not errs_ui, f"Quoted UI label / proper names must not trigger hard error: {errs_ui}"
    assert len(revs_ui) == 1 and "[quote-review]" in revs_ui[0], f"Expected only quote-review for Customize, got {revs_ui}"

    quoted = "> The Center for Internet Security analyzed color standards.\n"
    errs_q, revs_q, _ = check_text(quoted, "quoted.md", lang="en")
    assert not errs_q, f"Blockquote should not trigger hard errors, got {errs_q}"
    assert len(revs_q) >= 2 and all("[quote-review]" in r for r in revs_q), f"Expected quote-review hints, got {revs_q}"

    # 6. Flat rhythm & long script sentence detection
    flat = (
        "Teams share files with public tools every day. "
        "Staff paste client notes into free chat windows. "
        "Leaders miss the leak until clients complain loud. "
        "Firms then scramble to write rules too late.\n"
    )
    _, revs_flat, _ = check_text(flat, "flat.md", lang="en", include_pacing=True)
    assert any("flat sentence rhythm" in r for r in revs_flat), f"Expected flat rhythm warning, got {revs_flat}"

    long_script = (
        "This single spoken sentence keeps running far too long for a calm avatar delivery "
        "because it stacks clause after clause without pausing for breath at all.\n"
    )
    _, revs_script, _ = check_text(long_script, "script.md", lang="en", script_mode=True)
    assert any("long script sentence" in r for r in revs_script), f"Expected long script warning, got {revs_script}"

    # 7. Context-dependent English terms ('dialog box', 'fiscal year') emit editorial reviews, not hard errors
    ctx_en = "Open the dialog box to export the US fiscal year summary.\n"
    errs_ctx, revs_ctx, _ = check_text(ctx_en, "context.md", lang="en")
    assert not errs_ctx, f"Context-dependent EN terms must not hard-fail: {errs_ctx}"
    assert len(revs_ctx) == 2 and all("[review]" in r for r in revs_ctx), f"Expected 2 editorial reviews, got {revs_ctx}"

    # 8. Clean US prose (--lang en-us) passes; UK spellings & UK dates fail as [error]
    clean_us = (
        "On December 12, 2026, the organization analyzed its retention policy and updated Help Center links. "
        "Staff can compromise security when they utilize unapproved tools, so the team set clear rules.\n"
    )
    errs_us, revs_us, _ = check_text(clean_us, "clean-us.md", lang="en-us")
    assert not errs_us, f"Expected zero errors on clean US prose, got {errs_us}"
    assert len(revs_us) == 1 and "[review]" in revs_us[0], f"Expected 1 review for 'utilize', got {revs_us}"

    dirty_us = "On 12 December 2026, the organisation analysed the colour of its defence programme.\n"
    errs_us2, _, _ = check_text(dirty_us, "dirty-us.md", lang="en-us")
    assert len(errs_us2) >= 6, f"Expected >=6 objective US errors on UK text, got {len(errs_us2)}: {errs_us2}"

    # 9. Every flagged expression named in RULES.md is caught, including inflections and curly apostrophes
    # 10. Staged set-ups, stacked hedges, decorative metaphors, LinkedIn stock lines and chatbot debris are reviewed
    # 11. 'table', 'practice' and 'program' are reviewed only where the wrong sense or spelling is likely
    expected_hints = {
        "flagged expression": (
            "This was a pivotal change.",
            "The result is a testament to planning.",
            "The reports are testaments to planning.",
            "The outage underscores the risk.",
            "Good rules foster trust.",
            "They promised a transformative tool.",
            "Automation is a double-edged sword.",
            "These tools are double-edged swords.",
            "The tool empowers staff.",
            "The team leveraged its contacts.",
            "She delves into the logs.",
        ),
        "throat-clearing": ("It\u2019s worth noting that backups failed.",),
        "It's not X. It's Y.": ("It's not a tool. It's a teammate.",),
        "staged set-up": (
            "Here's the thing: most people quit.",
            "The hard truth is that restores need testing.",
            "What nobody tells you is the cost.",
            "The best part: it's free.",
            "Let that sink in.",
        ),
        "stacked hedge": ("This may potentially reduce costs.",),
        "decorative metaphor": (
            "Consistency is the secret sauce.",
            "Check where your customer data lives.",
            "Client records live in the CRM.",
        ),
        "stock LinkedIn line": (
            "I'm thrilled to announce a new guide.",
            "Unpopular opinion: passwords are fine.",
            "Backups matter. Agree?",
            "Thoughts?",
        ),
        "chatbot residue": (
            "I hope this helps.",
            "As an AI language model, I cannot say.",
            "See the report contentReference[oaicite:0].",
            "The figure is 12% turn0search0.",
        ),
        "'table' as a verb": ("We will table the proposal.", "The board tabled the motion."),
        "verb in UK English is 'practise'": ("Teams need to practice restores.", "You should practice monthly."),
        "use 'programme'": ("Run a training program for staff.",),
    }
    for fragment, samples in expected_hints.items():
        for sample in samples:
            errs_h, revs_h, _ = check_text(sample + "\n", "hints.md", lang="en")
            assert not errs_h and len(revs_h) == 1 and fragment in revs_h[0], (
                f"Expected exactly one {fragment!r} hint for {sample!r}, got {errs_h} {revs_h}"
            )

    # 12. Plain sentences close to those patterns must stay clean (guards against false alarms)
    for sample in (
        "The change may reduce costs for some tenants.",
        "We do not agree with the auditor.",
        "Do the checksums agree?",
        "Did the team share its thoughts?",
        "The data is stored in Frankfurt.",
        "It's not available in the UK. It's sold in Ireland from May.",
        "She lives in Vilnius and works with customer data.",
        "The client records live sessions.",
        "The service exports data live to the dashboard.",
        "We use it as an AI model for testing.",
        "The contentReferenceId field is optional.",
        "The table below lists each price.",
        "Good practice is to test restores.",
        "It is common to move from theory to practice.",
        "The program crashed on start-up.",
    ):
        errs_c, revs_c, _ = check_text(sample + "\n", "near-miss.md", lang="en")
        assert not errs_c and not revs_c, f"Expected clean pass for {sample!r}, got {errs_c} {revs_c}"

    # 13. '~~~' fences and HTML comments are not prose; line numbers and nearby prose still count
    for hidden in ("~~~\norganize\n~~~\n", "```\n~~~\norganize\n```\n", "<!-- organize -->\n", "<!--\norganize\n-->\n"):
        errs_x, revs_x, _ = check_text(hidden, "hidden.md", lang="en")
        assert not errs_x and not revs_x, f"Expected {hidden!r} to be skipped, got {errs_x} {revs_x}"
    errs_x, _, _ = check_text("<!-- note --> organize\nUse `<!--` then organize.\n<!-- unclosed\norganize\n", "seen.md", lang="en")
    assert [e.split(":")[1] for e in errs_x] == ["1", "2", "4"], f"Expected errors on lines 1, 2 and 4, got {errs_x}"

    # 14. Ordinal dates fail; a mechanical opener is caught after a full stop as well
    for lang, sample in (("en", "We met on December 3rd, 2026."), ("en-us", "We met on 3rd December 2026.")):
        errs_d, _, _ = check_text(sample + "\n", "date.md", lang=lang)
        assert len(errs_d) == 1 and "date format" in errs_d[0], f"Expected date error for {sample!r}, got {errs_d}"
    _, revs_m, _ = check_text("Costs rose. Moreover, staff left.\n", "opener.md", lang="en")
    assert len(revs_m) == 1 and "transition opener" in revs_m[0], f"Expected opener hint, got {revs_m}"

    # 15. Social and sales set-ups and engagement bait found in drafts written without the rules
    for fragment, samples in {
        "staged set-up": (
            "But here's the problem.",
            "My project failed. Here's what it taught me.",
            "That's where we come in.",
            "Let's get into it.",
            "Let’s dive in.",
        ),
        "engagement bait": (
            "When did you last test your backup? \U0001F447",
            "I'd love to hear it.",
            "I would love to hear your thoughts.",
            "What's your take?",
            "Let me know in the comments.",
            "Drop yours in the comments.",
        ),
        "stock sales line": ("No hype and no jargon, just practical help.",),
    }.items():
        for sample in samples:
            _, revs_s, _ = check_text(sample + "\n", "social.md", lang="en")
            assert len(revs_s) == 1 and fragment in revs_s[0], f"Expected one {fragment!r} hint for {sample!r}, got {revs_s}"
    for sample in (
        "The job is not only to approve the request, but to record it.",
        "I would love to hear from you before Friday.",
        "Here's the report you asked for.",
        "Let's get the backup restored.",
        "We found no jargon in the contract.",
    ):
        errs_c, revs_c, _ = check_text(sample + "\n", "near-miss.md", lang="en")
        assert not errs_c and not revs_c, f"Expected clean pass for {sample!r}, got {errs_c} {revs_c}"

    # One word must not produce two hints
    _, revs_dup, _ = check_text("The failure exposed a fault, underscoring the risk.\n", "dup.md", lang="en")
    assert len(revs_dup) == 1, f"Expected one hint for one word, got {revs_dup}"

    print("SELF-TEST OK: all 15 check groups passed (EN UK + EN US + pacing).")
    return 0


def read_prose(target: str) -> str:
    """Read a file, or stdin for '-'. Raises ValueError with a message for the user if there is nothing to check."""
    try:
        data = sys.stdin.buffer.read() if target == "-" else Path(target).read_bytes()
    except OSError as exc:
        raise ValueError(f"Cannot read the file ({exc.strerror}): {target}") from exc
    try:
        text = data.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise ValueError(f"Not UTF-8 text: {target}. Save it as UTF-8 and try again.") from exc
    if not text.strip():
        raise ValueError(f"The file is empty, so nothing was checked: {target}")
    return text.replace("\r\n", "\n")


def main() -> int:
    parser = argparse.ArgumentParser(description="Check prose against Raimis Boss English (UK/US) rules.")
    parser.add_argument("files", nargs="*", help="Markdown or text files to check, or '-' for stdin")
    parser.add_argument("--lang", choices=["en", "en-us"], default="en", help="Language ruleset: 'en' (UK default) or 'en-us' (US)")
    parser.add_argument("--strict", action="store_true", help="Exit non-zero on review hints as well as errors")
    parser.add_argument("--stats", action="store_true", help="Print word count, 130 WPM spoken duration and rhythm hints")
    parser.add_argument("--script", action="store_true", help="Enable YouTube/avatar script pacing checks (<= 20-word sentences + first-15s preview)")
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON output for CI and AI agents")
    parser.add_argument("--self-test", action="store_true", help="Run built-in verification tests")
    args = parser.parse_args()

    if args.self_test:
        return run_self_test()

    if not args.files:
        parser.error("provide one or more file paths, '-' for stdin, or --self-test")

    all_errors: list[str] = []
    all_reviews: list[str] = []
    all_stats: list[dict[str, object]] = []

    for target in args.files:
        if target != "-" and not Path(target).is_file():
            print(f"File not found: {target}", file=sys.stderr)
            return 2
        try:
            content = read_prose(target)
        except ValueError as exc:
            print(exc, file=sys.stderr)
            return 2
        name = "<stdin>" if target == "-" else str(Path(target))

        errs, revs, stats = check_text(
            content,
            name,
            lang=args.lang,
            script_mode=args.script,
            include_pacing=args.stats,
        )
        all_errors.extend(errs)
        all_reviews.extend(revs)
        if args.stats or args.script:
            all_stats.append({"file": name, **stats})

        if not args.json and (args.stats or args.script):
            dur = format_duration(int(stats["spoken_seconds"]))
            print(
                f"Stats ({name}): {stats['words']} words | {stats['sentences']} sentences | "
                f"avg {stats['avg_sentence_words']} w/sent (max {stats['longest_sentence_words']}) | "
                f"~{dur} at {WPM_AVATAR} WPM"
            )
            if args.script and stats["first_15s_preview"]:
                print(f"First ~15s hook ({name}): {stats['first_15s_preview']}")

    if args.json:
        payload: dict[str, object] = {
            "lang": args.lang,
            "strict": args.strict,
            "ok": not all_errors and not (args.strict and all_reviews),
            "error_count": len(all_errors),
            "review_count": len(all_reviews),
            "errors": all_errors,
            "reviews": all_reviews,
        }
        if all_stats:
            payload["stats"] = all_stats
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        if all_errors or (args.strict and all_reviews):
            return 1
        return 0

    for item in all_errors:
        print(item)
    for item in all_reviews:
        print(item)

    if not all_errors and not all_reviews:
        print("OK: implemented checks passed (review facts, meaning and editorial quality separately).")
        return 0

    print(f"\nSummary: {len(all_errors)} objective error(s), {len(all_reviews)} editorial review hint(s).")
    if all_errors or (args.strict and all_reviews):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
