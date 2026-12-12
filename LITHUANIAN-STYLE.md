# Lithuanian style sheet (VLKK ir praktinė IT kalba)

Use this sheet whenever writing, rewriting or editing prose in Lithuanian. Core voice, logic, structure, format rules and verification come from [RULES.md](RULES.md).

## Address and tone

- **Polite address (`jūs` / `Jūs`):** use lowercase `jūs` in public content (articles, LinkedIn, YouTube scripts, ebooks and sales pages). Use capitalised `Jūs` in direct one-to-one emails and client messages.
- **Calm, natural Lithuanian register:** sound like an experienced technology practitioner speaking to directors and teams – never like translated American marketing copy or bureaucratic officialese.

## Practical IT Lithuanian terminology

- Use established Lithuanian terms where natural: *dirbtinis intelektas (DI)*, *duomenų apsauga*, *BDAR* (for GDPR), *tiekėjas*, *prieiga*, *užklausa*, *saugumo spraga*, *vidaus taisyklės*.
- Keep standard IT terms that Lithuanian practitioners actually use (*API*, *SaaS*, *Cloud*, *DevOps*, *ChatGPT*, *Claude*, *ISO/IEC 27001*) rather than forced purist coinages. Keep proper names, interface labels, commands, identifiers, product names and quoted titles in their original spelling.
- Define unfamiliar terms or acronyms once on first use and keep the chosen term consistent across the whole piece.

## VLKK typography, dates and numbers

- **Quotation marks:** use Lithuanian quotes **`„...“`** (never English `"..."` or `'...'`). Put symbolic company, product or publication names in `„...“` inside running sentences (for example *įmonė „Acme“*, *asistentas „Claude“*). Do not put quotes around standalone headings.
- **Dashes:** use a spaced en dash (**` – `**) for sentence breaks and unspaced **`–`** for ranges (*2025–2026 m.*, *5–8 d.*, *20–100 darbuotojų*). Never use em dashes (`—`). Use a hyphen (`-`) without spaces for compounds and inflected numbers (*3-iasis*, *1990-ieji*).
- **Headings:** use sentence case and omit the trailing full stop (*Kaip per dvi valandas sustabdyti duomenų nutekėjimą*).
- **Dates and times:** write dates as **`2026 m. gruodžio 11 d.`** in running prose (no leading zero on single-digit days: *gruodžio 5 d.*) or **`2026-12-11`** in short or official formats. Write times as **`09:30`** or **`14.30 val.`** (never mix a colon with *val.*, such as *14:30 val.*).
- **Numbers, decimals and money:** use a comma for decimals (`12,5 %`), a space for thousands (`2 500 €`) and a space before `%` and `€` (`149 €`, `12 %`). Spell out one to nine (*vienas*–*devyni*) in running prose; use figures from 10 and for units, money and percentages.
- **Abbreviations:** standard Lithuanian abbreviations keep their full stop (*pvz.*, *t. y.*, *m.*, *d.*, *val.*, *mln.*); prefer full words (*pavyzdžiui*, *tai yra*) in running prose.

## Review English calques (*vertalai*) and Lithuanian AI slop in context

Review flagged expressions in context; keep genuinely precise domain uses and rewrite empty filler into natural Lithuanian:

- **English calques:** *„vaidina svarbų vaidmenį“* → *„turi įtakos“* / *„svarbu“*; *„dienos pabaigoje“* → *„galiausiai“* / *„iš esmės“*; *„įgalinti“* (*empower*) → *„padėti“* / *„leisti“*; *„atskleisti potencialą“* → state the concrete gain; *„naviguoti“* (metaphorical) → *„tvarkytis“* / *„spręsti“*; *„sklandus“* (*seamless*) and *„tvirtas“* (*robust* as buzzword) → describe the concrete property.
- **Redundant possessives (`savo`, `jūsų`):** drop English-style repetition. Write *„pasiekite tikslus versle“*, not *„pasiekite savo tikslus savo versle“*.
- **Hidden verbs:** write *„įvertinti“*, *„nuspręsti“*, *„ištirti“* instead of *„atlikti vertinimą“*, *„priimti sprendimą“*, *„vykdyti tyrimą“*.
- **Synthetic openings and structures:** cut *„Šiandieniniame sparčiai besikeičiančiame pasaulyje...“*, *„Skaitmeniniame amžiuje...“*, *„Nenuginčijama, kad...“*, *„Verta paminėti, kad...“*, *„Tai ne tik X, tai – Y“*, trailing participle commentary (*„...taip pabrėžiant svarbą“*, *„...atveriant naujas galimybes“*), forced triads (*„greitai, patikimai ir efektyviai“*), vague authority (*„ekspertai teigia“*, *„tyrimai rodo“*) and LinkedIn bait (*„Ką manote jūs? Parašykite komentaruose!“*).

## Checking Lithuanian drafts

- Run `python3 scripts/check-prose.py --lang lt --stats <file>` (or `--script` for YouTube and HeyGen scripts at 130 words per minute) and assess any editorial review hints in context. A passing lint run establishes only that the implemented checks passed.
- Without a shell, check for English quotes (`"` or `'`), em dashes (`—`), missing spaces before `%` or `€`, redundant `savo`/`jūsų`, English calques and case/agreement errors in complex sentences.
