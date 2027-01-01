# US English style sheet

Use this optional sheet when drafting or editing for a US audience or a team publishing in American English. Core voice, logic, structure, format rules and verification come from [RULES.md](RULES.md).

## Core spelling decisions

- **`-ize` and `-yze`:** Write organization, recognize, realize, authorize, minimize, standardize, summarize, analyze, paralyze.
- **Keep proper names, interface labels, commands and identifiers exact.** Do not rewrite quoted UK/international titles, product names or repository identifiers.
- **Quotations stay as published.** Keep quoted passages as written; add `[sic]` only if an error matters.

## Common US and UK pairs

| Write (US) | Not (UK) |
|---|---|
| organization, organize, organized | organisation, organise |
| recognize, realize, authorize, summarize, prioritize, minimize, maximize, standardize, customize, categorize, anonymize | `-ise` forms |
| analyze, paralyze | analyse, paralyse |
| behavior, color, favor, honor, labor, neighbor, rumor | behaviour, colour, favour, honour, labour, neighbour, rumour |
| center, meter (unit), liter, theater, fiber | centre, metre (unit), litre, theatre, fibre |
| catalog, dialog box in a user interface (but dialogue for conversation) | catalogue, dialogue box |
| gray | grey |
| enroll, enrollment, fulfill, fulfillment, installment | enrol, enrolment, fulfil, fulfilment, instalment |
| canceled, canceling, traveled, traveling, labeled, labeling, modeled, modeling, signaled, signaling, fueled, fueling | cancelled, travelled, labelled, modelled, signalled, fuelled |
| aging | ageing |
| artifact | artefact |
| skeptic, skeptical, skepticism | sceptic, sceptical, scepticism |
| toward, afterward | towards, afterwards |
| acknowledgment | acknowledgement |
| math | maths |
| cozy, mold, plow, molt, smolder | cosy, mould, plough, moult, smoulder |
| aluminum | aluminium |
| maneuver | manoeuvre |
| pediatric, anesthetic, estrogen | paediatric, anaesthetic, oestrogen |
| specialty | speciality |
| license (noun and verb), practice (noun and verb), judgment, program | licence (noun), practise (verb), judgement, programme |

## US vocabulary and idiom

Prefer plain American terms:

- Write "use" (not "utilize"), "vacation" (for time off), "cell phone" or "mobile", "attorney" or "lawyer", and "fiscal year".
- Avoid ambiguous UK-only uses of "table" (in US English "to table" means to postpone, whereas in UK English it means to bring forward; write "raise" or "postpone").

## House style

- **Headings:** use sentence case ("How to audit your AI stack"), not Title Case.
- **Oxford comma:** use it when it helps clarity in a series ("rules, exports, and checks").
- **Dates and times:** write dates as December 12, 2026 (not 12 December 2026). Write times as 9:30 AM or 09:30.
- **Numbers:** spell out one through nine in running prose and use figures from 10. Use figures for units, money, and percentages (12%). Use a comma for thousands (12,000).
- **Money:** \$2,500 (or US\$2,500 when a document mixes currencies).
- **Quotation marks:** double ("...") for speech and short quotes, single ('...') inside them. In US house style, periods and commas go inside closing quotation marks unless exact literalness is required for code, commands, or UI strings.
- **Dashes:** use commas, brackets, or a spaced en dash ( – ). Avoid em dashes.
- **Collective nouns:** treat an organization as singular ("the company has", "the team is").
- **Abbreviations:** `Mr.`, `Dr.`, `e.g.,`, `i.e.,` (or prefer "for example" and "that is" in running prose).

## Checking

- In a shell environment, run `python3 scripts/check-prose.py --lang en-us <file>` before delivering final copy. A passing lint run establishes only that the implemented checks passed, not that facts, meaning, or editorial quality are sound.
