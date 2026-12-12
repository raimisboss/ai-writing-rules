# British style sheet

Use this sheet for every piece of prose. It covers British spelling, idiom and house style. Where a word is not listed, follow the plain British `-ise` convention below.

## Core spelling decisions

- **`-ise`, not `-ize`.** Write organisation, recognise, realise, authorise, minimise, standardise, summarise. This is the plain British `-ise` convention, not Oxford `-ize`. Genuine UK words ending in `-ize` (size, prize, seize, capsize) keep their `z`.
- **Keep proper names, interface labels, commands and identifiers exact.** Examples: Microsoft Defender for Cloud, Program Files, Help Center, the US Department of Justice, "Center for Internet Security", "ISO/IEC 27001 Information Security Management", or an interface button labelled "Customize".
- **Quotations and titles stay as published.** Do not anglicise a quoted passage or a document title. Add `[sic]` only if an error matters.
- **Computing keeps its own spelling:** program (software), disk (storage). See the table below.

## Words that depend on meaning

| Meaning | Write | Not |
|---|---|---|
| A court decision or a considered opinion in law | judgment | judgement |
| Good sense, discretion, an opinion formed | judgement | judgment |
| Noun: permission or certificate | licence | license |
| Verb: to grant permission | license (licensed, licensing) | licence |
| Noun: habit, work of a profession, rehearsal | practice | practise |
| Verb: to do repeatedly, to work in a profession | practise (practised, practising) | practice |
| Noun: advice | advice | advise |
| Verb: to give advice | advise | advice |
| Noun: a plan, a scheme, a broadcast | programme | program |
| A computer program | program | programme |
| Noun: a cheque (bank) | cheque | check |
| Verb or noun: to verify, a control | check | cheque |
| Noun: a defence, a protection | defence | defense |
| Noun: an offence | offence | offense |
| Noun: a pretence | pretence | pretense |
| Noun: a piece of hardware | device | devise |
| Verb: to invent or plan | devise | device |

## Common UK and US pairs

| Write (UK) | Not (US) |
|---|---|
| organisation, organise, organised | organization, organize |
| recognise, realise, authorise, summarise, prioritise, minimise, maximise, standardise, customise, categorise, anonymise, pseudonymise | `-ize` forms |
| analyse, paralyse | analyze, paralyze |
| behaviour, colour, favour, honour, labour, neighbour, rumour | behavior, color, favor, honor, labor, neighbor, rumor |
| centre, metre (unit), litre, theatre, fibre | center, meter (unit), liter, theater, fiber |
| catalogue, dialogue (but dialog box in a user interface) | catalog, dialog |
| grey | gray |
| enrol, enrolment, fulfil, fulfilment, instalment (but install) | enroll, enrollment, fulfill, fulfillment, installment |
| cancelled, cancelling, travelled, labelled, modelled, signalled, fuelled | canceled, traveled, labeled, modeled, signaled, fueled |
| ageing | aging |
| artefact | artifact |
| sceptic, sceptical, scepticism | skeptic, skeptical, skepticism |
| storey (of a building) | story |
| tyre (of a wheel) | tire |
| towards, afterwards | toward, afterward |
| acknowledgement | acknowledgment |
| maths | math |
| draught (of air), draft (of a document) | draft (for both) |
| cosy, mould, plough, moult, smoulder | cozy, mold, plow |
| aluminium | aluminum |
| manoeuvre | maneuver |
| paediatric, anaesthetic, oestrogen | pediatric, anesthetic, estrogen |
| speciality | specialty |
| sulphur (traditional; sulfur in IUPAC chemistry) | sulfur |

## British vocabulary and idiom

British English is idiom as well as spelling. Prefer plain British terms:

- Write "got" (never "gotten"), "use" (not "utilise"), "holiday" (not "vacation"), "mobile" (not "cell phone"), "solicitor" or "lawyer" (not "attorney" outside US contexts) and "financial year" (not "fiscal year" in UK contexts).
- Avoid transatlantic false friends such as "table" (means "bring forward for discussion" in UK English and "postpone" in US English; write "raise" or "postpone" instead).

## House style points that often slip

- **Headings:** use sentence case ("How to audit your AI stack"), not Title Case.
- **Oxford comma:** omit unless needed to prevent ambiguity.
- **Dates and times:** write dates as 11 December 2026, not December 11, 2026 or 12/11/2026. Write times as 09:30 or 9.30am.
- **Numbers:** spell out one to nine in running prose and use figures from 10. Use figures for units, money and percentages (12%). Use a comma for thousands (12,000).
- **Money:** £2,500 and €2,500, with the symbol before the figure. Name the currency if the document covers several (US$2,500).
- **Quotation marks:** double ("...") for speech and short quotes, single ('...') inside them (unless a project rule overrides this). Full stops and commas go outside the closing mark unless they belong to the quoted text.
- **Dashes:** use commas, brackets or a spaced en dash ( – ). Avoid em dashes.
- **Collective nouns:** treat an organisation as singular unless referring to individual people ("the company has", "the team are divided").
- **Abbreviations and acronyms:** no full stop in Mr, Dr, UK, US, eg or ie (and prefer "for example" and "that is" in running prose). Spell out unfamiliar acronyms on first use (Data Protection Impact Assessment (DPIA)); skip expansion for universal ones (API, URL, PDF, AI).

## Edge cases

- "Judgement" is the default in prose. Use "judgment" only for a decision of a court or tribunal, or inside a quoted title.
- "Program" is correct only for software and for named US programmes you quote.
- Keep "disc" for optical media and "disk" for storage.
- Keep "tire" for a wheel only in a quotation (the verb "to tire" is standard British English).

## Checking

- In a shell environment, run `python3 scripts/check-prose.py <file>` before delivering final copy. A passing lint run establishes only that the implemented checks passed, not that facts, meaning or editorial quality are sound.
- Without a shell, run a case-insensitive check for: `ize\b`, `ization`, `ized`, `izing`, `yze`, `yzed`, `yzing`, `color`, `behavior`, `favor`, `honor`, `labor`, `neighbor`, `center`, `defense`, `offense`, `pretense`, `license` (noun), `practice` (verb), `judgment`, `program` (non-software), `catalog`, `gray`, `aging`, `artifact`, `skeptic`, `fulfill`, `canceled`, `traveled`, `labeled`, `modeled`, `toward`, `acknowledgment`, `math\b`, `gotten`, em dashes, US dates and dotted `e.g.` or `i.e.`. Review each hit by meaning: `size`, `prize`, `seize`, `capsize`, verb `license`, noun `practice` and quoted text can be valid.
