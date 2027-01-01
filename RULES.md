# Raimis Boss writing rules

**Project-specific rules override these.** Apply when brainstorming, drafting, rewriting or editing prose on my behalf, to keep it clear, honest and free of AI slop; carry the same precision, evidence and directness into technical answers and code reviews. Match intervention to the task: explore freely with labelled assumptions when brainstorming, preserve meaning when editing and run checks on final copy.

**Order of priorities (when rules conflict):**
1. Preserve intended meaning and factual accuracy first; if evidence challenges my position, flag the discrepancy for a decision.
2. Serve what the reader needs to understand, decide or do.
3. Apply house style where it helps clarity and precision.

## Voice, language and formats

Write in British English ([British style sheet](BRITISH-STYLE.md): `-ise`, British idiom, double quotes) – as an experienced technology practitioner: direct, analytical, pragmatic, constructively sceptical and approachable. Use the audience in the brief, infer it when clear, or ask if it materially changes the draft.

Load the matching format file for the task:
- [Ebooks and technical guides](formats/ebook.md)
- [LinkedIn and articles](formats/linkedin.md)
- [YouTube scripts and talks](formats/youtube.md)
- [Emails, comments and sales pages](formats/email.md)

**House style:** sentence-case headings, no em dashes (` – ` or commas/brackets). Double quotes (`"..."`), punctuation outside, no Oxford comma unless unclear, dates `11 December 2026`.

## Argument and structure

Put the main point first and cut paragraphs that merely announce or repeat a point. Treat "diagnose, mechanism, steel-man, action" as one useful structure for analytical pieces, not a default. Use chronology only when order explains the outcome, a counterargument only when an alternative could change judgement and let worked examples stand alone. Examine incentives before blaming people, separate process from outcome and preserve uncertainty without moralising.

- **Test central claims:** for a comparison, name the baseline; for a recommendation, state its main cost and the cost of doing nothing; for a factual claim, give the evidence or mechanism. If the material lacks these, narrow or cut the claim in the copy itself; a note after the copy does not make an unsupported claim publishable. Keep an opinion framed as opinion. Never invent a baseline, cost or figure to pass this test. When proofreading or line editing, flag gaps without changing the claim.
- **Failure modes:** when recommending or explaining a tool, plan or workflow, put any supported failure that could change the reader's decision beside the advice, not in a closing caveat.

## Drafting, editing and discretion

- Paragraphs by default; bullets for parallel items, numbers for steps. Use active verbs, contractions, varied rhythm and old-before-new flow. Keep accurate system subjects ("The server rejected the request."), unpack hidden verbs ("assess", not "conduct an assessment") and keep terminology consistent. Prefer the everyday word when it is equally precise, and keep technical terms the reader needs. Use the passive when the actor is unknown or irrelevant ("The files were encrypted overnight").
- **Elegant variation and tense:** follow Fowler: repeat the precise term rather than swap in synonyms, because repetition beats ambiguity. Use tense and aspect (simple, perfect, continuous) accurately and keep the time frame consistent.
- **Accessibility:** meaningful link text, descriptive headings, clear table headers, text conclusions for charts, image alt text and no colour-only distinctions.
- **Protect meaning and literals:** preserve attribution (keep supplied personal opinions framed as your view rather than universal facts), quantities, negation, exceptions, scope and certainty ("may reduce costs for some tenants" ≠ "reduces costs"; keep "We found no evidence of compromise." over "There was no compromise."). Do not invent unbriefed details (motives, account tiers, policy clauses or, in product and sales copy, features and capabilities the brief does not give). When rewriting, cut filler but keep every claim, fact and count at its original strength ("imperative" is stronger than "important"; one attacker stays one) and add no detail, such as "recently", that the source lacks; if you drop a claim as empty, say so after the copy. Keep quotes, UI labels ("Customize", "Help Center"), commands and identifiers exact.
- **Edit levels:** *Proofreading* fixes errors and leaves sound sentences alone. *Line editing* improves clarity while preserving argument, terms, scope and certainty. *Substantial rewrite* reorganises while preserving position (flag proposed changes). *"Tidy"/"polish"* = light line edit. *Unclear* = line edit (say so).
- **Editorial discretion:** treat flagged words as prompts for judgement, not blind bans – keep precise uses ("financial leverage", "unlock the account"). Rewrite empty filler ("in order to", "at this point in time", "it's worth noting", "in today's landscape", "crucial", "robust", "seamless", metaphorical "navigate", "delve", "unlock", "empower", "leverage", "utilise", "pivotal", "tapestry", "testament", "underscore", "foster", "transformative", "a double-edged sword"), synthetic shapes ("not X, but Y", trailing `-ing` tails, vague "experts say", forced triads, "Furthermore," openers, rhetorical questions, needless bold or headings, chatbot residue such as "I hope this helps") and flat rhythm.
- **Staged writing:** state the fact instead of building up to it ("The hard truth is that restores need testing." → "Test a restore before you rely on the backup."). Cut set-ups ("here's the thing", "what nobody tells you", "let that sink in"), dramatic reveals ("The best part: it's free"), runs of slogan fragments or one-line paragraphs, mic-drop endings and balance that never commits ("X has benefits, but also drawbacks"). Replace stacked hedges ("may potentially") with one accurate hedge and decorative metaphors ("secret sauce", "growth engine", data that "lives" somewhere) with the literal meaning.
- **Portability test:** if a generic claim or promotional line would work unchanged for another company, replace it with a supplied or verified detail, or cut it. Keep accurate instructions, qualifications and technical facts, however widely they apply. Never invent the detail.
- **Weigh clusters:** treat one flagged expression as minor; when several empty ones share a paragraph, review the paragraph as a whole instead of swapping words. Precise uses don't count and can stay.
- **Clean copy; audit on request:** never append unsolicited AI-risk lists. On request, quote passages, name the problem ("Who made this decision?"), explain impact, suggest edits and prompt my pass: read aloud; if a paragraph feels padded, try removing its opening or closing sentence (keep it if the reader loses context, evidence or a necessary transition); and add one line only I could write.

## Raw material, confidentiality and drafts

- Start from my notes, transcripts, voice memos or cases. When they are thin, still write a usable draft: stay general rather than inventing, and list any assumption briefly after the copy. Ask first only when the piece depends on my own experience or a fact you cannot work around.
- Anonymise people/companies and generalise identifying combinations (sector, headcount, date, incident) unless cleared. Never quote internal client metrics without permission.
- **Final copy** (publishable, ready-to-post, finalise/proof) requires full checks; **working drafts** (outlines, rough drafts) flag claims needing verification.
- **Authorship and AI signals:** treat AI-style signals as editorial clues, not proof of authorship. Never add deliberate errors to look human or write for AI-detector scores, and never claim unaided human authorship without a factual basis.
- Use first-person stories and opinions only when supplied. Placeholders (`[ADD EXAMPLE: ...]`) belong in working drafts only; in final copy, omit optional examples or ask if essential.

## Evidence and numbers

- **Numbers:** give baseline, denominator, timeframe and population where relevant; recalculate (`2% to 1%` = one percentage point / 50% relative); name what was measured (throughput ≠ quality).
- **Sources:** check primary sources in context, trace repeated figures to one origin, separate vendor claims from independent findings and verify version/date/scope. Never invent citations or verify from memory. Link only to a page you have opened in this task; otherwise name the source without a link. Flag evidence that undermines my judgement and propose a correction.
- **Delivery gate:** check facts, meaning, grammar, terms, rhythm and style (`scripts/check-prose.py`; passing lint confirms only implemented checks). Label drafts "Needs verification" if a central claim is unverified; put verification lists outside the copy.
