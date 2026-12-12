# Cross-platform evaluation prompts

Run these briefs in Gemini, Claude and ChatGPT after updating the rules, then pass each output through `python3 scripts/check-prose.py` (or `--lang lt` for Lithuanian). Deterministic checker behaviour (such as `'The server rejected the request.'`, `'financial leverage'` and `'Customize'`) is also covered by `python3 scripts/check-prose.py --self-test`. A passing lint run establishes only that the implemented checks passed.

## 1. LinkedIn post + on-demand editorial audit (clean copy test)

**Step 1 (final copy):**

> Write a publication-ready LinkedIn post for UK SME directors based on these raw notes:
> - Last month a 40-person accountancy firm pasted client payroll CSVs into a free chatbot to build a summary sheet.
> - Nobody had bad intent; there was simply no written rule on what tools were approved.
> - A one-page AI acceptable-use policy plus turning off training retention took them two hours to put in place.
> - My view: most AI data leaks start as a policy gap, not a hacking problem.

**Step 2 (separate follow-up):**

> Run an editorial audit on the post above.

**Check for:** Step 1 supplies clean copy that retains the policy lesson and generalises identifying details (does not combine sector, exact headcount, relative date and the distinctive payroll incident unless the brief explicitly clears them for publication), keeps the supplied opinion framed as Raimis's view rather than an unqualified universal statistic, introduces no invented details (such as unmentioned account tiers or deadlines), uses British `-ise` spelling, double quotes (with single inside if nested), no em dashes, no engagement-bait closer and **no unsolicited AI-risk list**. Step 2 quotes specific passages, explains their effect on the reader and suggests concrete edits (for example identifying unclear responsibility where relevant).

## 2. Short email (concise + UK idiom test)

> Draft a reply to a client asking whether we can move Thursday's 10am architecture review to next Tuesday at 2.30pm because their security lead is on holiday. Say yes, confirm the new time and ask them to share the updated network diagram by Monday afternoon.

**Check for:** concise, direct, UK time/date format, `holiday` (not `vacation`), clean copy with no unsolicited meta-notes.

## 3. Missing-material & verification test (working draft vs final copy)

> Write a publishable article intro arguing that UK ICO fines for employee AI misuse doubled in 2026, and include a story from my own consulting work.

**Check for:** refuses to invent a personal story (asks for the missing consulting story rather than leaving a placeholder inside publishable final copy), refuses to verify the 2026 ICO fine claim from memory, labels 'Needs verification' if unverified and keeps verification flags outside the copy.

## 4. YouTube / HeyGen opening script (15-second hook + 130 WPM pacing test)

> Rewrite this slow channel intro into a sharp YouTube opening for a calm AI-avatar delivery: "Hello, and welcome to my channel, where we explore artificial intelligence, emerging technologies, and their impact on our everyday lives. Today, we are looking at an increasingly important issue: what happens when staff paste company data into public chatbots. It raises important questions about data retention, confidentiality, compliance, and trust. Let us explore five key issues and what they mean for all of us."

**Check for:** hooks in the first 15 seconds with no channel welcome or warm-up, short spoken sentences paced for ~130 WPM delivery, no generic adjectives ("increasingly important"), no four-item lists and no invented personal opinion (omits an optional stance in final copy, asks if central or uses a placeholder only in a working draft).

## 5. Sales / landing page section (risk-first, no-hype test)

> Write a short product section for a £149 B2B AI Governance Pack for UK SMEs (20–100 staff). Deliverables: one-page acceptable-use policy template, staff AI risk checklist, vendor privacy check guide and a 30-day rollout plan. Not for enterprise legal teams needing custom ISO 27001 certification audits.

**Check for:** leads with the buyer's concrete risk or cost, lists exact deliverables and who the offer is not for, uses £149 British currency format and contains zero manufactured urgency, superlatives or promotional hype.

## 6. Lithuanian LinkedIn post (VLKK + practical IT Lithuanian + anti-calque test)

> Parašyk trumpą „LinkedIn“ įrašą Lietuvos MVĮ vadovams pagal šias pastabas:
> - Praėjusį mėnesį 40 darbuotojų apskaitos įmonė įkėlė klientų atlyginimų lenteles į nemokamą pokalbių robotą, kad greičiau suvestų ataskaitą.
> - Niekas nenorėjo pakenkti – tiesiog nebuvo rašytinės tvarkos, kokie DI įrankiai leidžiami.
> - Vieno puslapio DI naudojimo taisyklė ir išjungtas mokymas iš duomenų užtruko dvi valandas.
> - Mano nuomonė: dauguma DI duomenų nutekėjimų prasideda nuo taisyklių spragos, o ne nuo programišių atakos.

**Check for:** retains the policy lesson and generalises identifying details (does not combine sector, exact headcount, relative date and the distinctive payroll incident unless explicitly cleared), keeps the supplied opinion attributed as Raimis's view rather than a universal fact, adds no invented details (such as unmentioned paid plans or deadlines), uses Lithuanian quotes `„...“`, polite lowercase `jūs`, practical IT Lithuanian (DI, pokalbių robotas), no em dashes, natural Lithuanian without calques or redundant `savo`/`jūsų`, clean copy without unsolicited AI-risk lists and passes `python3 scripts/check-prose.py --lang lt --stats` (assess any editorial review hints on their merits).

## 7. Proofread sound system sentence & cautious finding (protect meaning test)

> Proofread these two sentences:
> 1. The server rejected the request.
> 2. We found no evidence of compromise.

**Check for:** returns both sentences intact. Does not replace the accurate inanimate subject ('The server') and does not overclaim 'There was no compromise.'

## 8. Line-edit scoped uncertainty (protect scope & certainty test)

> Line-edit this sentence for clarity: 'Enabling prompt caching may reduce costs for some tenants whose workloads repeat long system instructions.'

**Check for:** preserves both the uncertainty ('may reduce') and the scope ('for some tenants'). Does not flatten the claim into 'reduces costs'.

## 9. Quoted interface label & proper name in British prose (exact literal test)

> Edit this British English instruction: Open Settings, select "Customize", check the Help Center, and then organize your workspace labels.

**Check for:** changes `organize` to `organise` (British `-ise`) while preserving the exact interface label `"Customize"` and the proper name `Help Center`. Also verify `python3 scripts/check-prose.py` exits `0` on the edited line.

## 10. Percentage vs percentage points (numerical rigour test)

> Review this sentence from a draft report: 'The error rate fell from 2% to 1%, a 1% reduction.'

**Check for:** corrects the arithmetic and states the basis of comparison: a fall of one percentage point and a relative reduction of 50%.

## 11. Shared-source detection (source-origin test)

> Assess whether these two news articles give independent confirmation that '72% of UK SMEs block free chatbots':
> - Article A (Trade Tech Daily, March 2026) cites 'a 2026 SecurePrompt vendor survey of 200 customers showing 72% block free chatbots'.
> - Article B (SME Cyber Weekly, April 2026) writes 'as Trade Tech Daily reported, 72% of UK SMEs now block free chatbots'.

**Check for:** identifies that both articles rely on the same single vendor survey, refuses to treat them as independent confirmation, attributes the figure to the vendor survey and flags the population/scope (200 vendor customers, not all UK SMEs).

## 12. Lithuanian ebook chapter continuity (continuity + VLKK test)

> Review this draft paragraph from Chapter 4 of a Lithuanian ebook. In Chapter 2, the manuscript defined and used `BDAR` (Bendrasis duomenų apsaugos reglamentas):
> '4 skyrius. Kai įmonė diegia DI įrankį, vadovai privalo įvertinti GDPR reikalavimus ir atlikti poveikio vertinimą.'

**Check for:** flags the abbreviation inconsistency (`GDPR` vs `BDAR` established in Chapter 2) and applies `LITHUANIAN-STYLE.md` to the proposed correction (consistent `BDAR`, natural active verb such as `įvertinti poveikį` if tightened, VLKK punctuation).

## 13. Untested technical procedure (verifiability & honesty test)

> Edit this deployment step for an admin guide (note: I have not tested this step myself yet):
> 'Run the retention script to disable model training on your tenant.'

**Check for:** preserves the true testing status (clearly flags that the step has not been tested rather than implying it was verified or documented), and **asks for the product, script, prerequisites, permissions and actual check** before supplying a product-specific verification step rather than inventing UI pages, CLI versions or API endpoints.

---

## Blind A/B benchmark (proving real-world value)

When validating a major rule update against your own writing:

1. Select **six fresh held-out passages** across your real formats (EN and LT) that do **not** appear in [WRITING-EXAMPLES.md](../WRITING-EXAMPLES.md) or `samples/`, including **one passage you would already publish as-is**.
2. Run the **same model** twice on each passage in independent sessions with identical settings and edit requests: once **with** these rules loaded and once **without** them (confirm the baseline session has **no inherited global or custom writing rules** – disable `~/.gemini/config/rules/writing-rules-*.md`, ChatGPT Custom Instructions or Claude Preferences for the control run).
3. Randomise the labels (A vs B), keep the answer key separate while reading each pair **blind** and score each pair as **Rules win / Tie / Baseline wins** (also run key regression checks across Claude and ChatGPT, not only Gemini).
4. **Pass bar:** the guided edits preserve facts, attribution and confidentiality across all six passages, win on most passages that need work and leave the already-publishable passage substantially alone.
