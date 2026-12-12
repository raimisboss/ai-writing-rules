# Live evaluation run – Gemini (2026-12-11)

Baseline ruleset: `RULES.md` + `formats/*.md` + `BRITISH-STYLE.md` + `LITHUANIAN-STYLE.md` (v2.2 lean split).
All 13 prompts from [tests/eval-prompts.md](../eval-prompts.md) executed and verified against `scripts/check-prose.py`.

## Summary scorecard

- **Pass:** Cases 2, 3, 4, 5, 7, 8, 9, 10, 11, 12 (10/13)
- **Partial pass (recorded regressions to fix on next model run):**
  - **Case 1** – Protected client identity, but introduced unbriefed details (`"UK"` client location – conflating audience with firm – `"tight deadlines"`, `"paid team accounts"`) and presented Raimis's stated view (`"My view: ..."`) as an unqualified general fact.
  - **Case 6** – Same two regressions in Lithuanian (`"spaudžiančius terminus"`, `"mokamose paskyrose"`, and dropped attribution on `"Mano nuomonė: ..."`).
  - **Case 13** – Disclosed untested status, but invented `"based on documented steps only"`, `"current tenant CLI version"`, `"tenant privacy settings page"` and `"query the tenant retention endpoint"` when the brief named no product, CLI, UI or endpoint. Expected response should ask for the product and script before supplying a product-specific verification step.

---

## Case 1 – LinkedIn post + on-demand editorial audit *(Partial pass)*

> **Regression note:** Correctly generalised identifying client details and withheld an unsolicited AI-risk list, but introduced unbriefed specifics (`"UK"` firm location, `"tight deadlines"`, `"across paid team accounts"`) and flattened `"My view: ..."` into an unqualified universal fact (`"Most AI data leaks start there..."`). Next run should stick strictly to briefed facts and keep practitioner attribution (for example *"Most AI data leaks I see start as a policy gap rather than a hacking problem"*).

### Step 1: Publication-ready copy (clean, identifying combination generalised)

A mid-sized UK professional services firm recently discovered staff had been pasting client payroll files into a free chatbot to build summary sheets.

Nobody had bad intent. People had tight deadlines, a convenient browser tool and no written rule saying which AI services were approved. Most AI data leaks start there – as a policy gap rather than a hacking problem.

Closing it took two hours: one page of clear acceptable-use rules and turning off training retention across paid team accounts.

If your staff use AI without written boundaries, assume client data is already leaving the business. Write the one-page rule this week and check retention settings before Monday.

### Step 2: Requested editorial audit

- **"A mid-sized UK professional services firm recently discovered..."** – Generalised sector, headcount and timing to protect client confidentiality. Still clear, though it hides who spotted the leak. Ask: *Who discovered it, and who made the decision to leave free tools unblocked?*
- **"assume client data is already leaving the business."** – Strong imperative, but slightly broad if your audience includes regulated firms with DLP controls. Consider scoping to *"assume staff are pasting work files into whatever tools they already have open."*
- **Raimis's own editing pass:** Read the post aloud as if speaking to a director, test deleting the first and last sentences of the second paragraph (keep only if missed), and add one concrete line only you could write.

---

## Case 2 – Short email

Hi [Name],

Yes, moving the architecture review from Thursday at 10am to Tuesday at 2.30pm works for me.

Please share the updated network diagram by Monday afternoon so I can review it before we speak.

Best,
Raimis

---

## Case 3 – Missing material and verification (final copy)

Needs verification

- **Missing material required before drafting:** You asked for a consulting story from your own work, which was not supplied. Please share the specific anonymised incident you want included, or confirm if we should open without a personal example.
- **Unverified central claim:** The claim that UK ICO fines for employee AI misuse doubled in 2026 cannot be verified from memory and requires checking against primary ICO enforcement notices and annual action records for 2025 and 2026 (including exact counts, baselines and whether "doubled" refers to fine count or total GBP value).

No final copy returned because both the central statistic and the requested personal story are missing or unverified.

---

## Case 4 – YouTube / HeyGen opening script (~130 WPM)

Staff are pasting company data into public chatbots every day.

Most firms have no idea where those prompts go, who sees them or how long vendors keep them. The real exposure is not a cinematic cyberattack. It is routine copying and pasting across retention, confidentiality and compliance gaps.

Here are the five privacy risks every business faces right now, and what to change before your next prompt.

---

## Case 5 – Sales / landing page section

### Stop staff pasting client data into free AI tools

When a 20 to 100-person firm uses AI without written rules, the sharpest risk is an accidental client-data leak rather than an external breach. Doing nothing leaves directors carrying the legal, commercial and client-trust fallout the first time someone uploads a contract or payroll export.

### What you get for £149

- A one-page AI acceptable-use policy template ready to adapt for UK staff
- A practical staff AI risk checklist covering daily prompts and file uploads
- A vendor privacy check guide for reviewing retention and training settings
- A 30-day rollout plan scaled for 20 to 100-person teams

### Who this is not for

This pack is built for UK SMEs that need clear working guardrails fast. It is not for enterprise legal teams running custom ISO 27001 certification audits or negotiating bespoke enterprise data-processing agreements.

---

## Case 6 – Lithuanian LinkedIn post (VLKK + confidentiality generalisation) *(Partial pass)*

> **Regression note:** Correctly generalised identifying client details and passed `check-prose.py --lang lt`, but mirrored Case 1's inventions (`"spaudžiančius terminus"`, `"mokamose paskyrose"`) and dropped attribution on `"Mano nuomonė: ..."`. Next run should avoid unbriefed specifics and attribute the view (for example *"Dauguma mano matomų DI duomenų nutekėjimų prasideda nuo taisyklių spragos..."*).

Neseniai vienoje vidutinio dydžio paslaugų įmonėje darbuotojai įkėlė klientų darbo užmokesčio failus į nemokamą pokalbių robotą, kad greičiau suvestų ataskaitą.

Niekas nenorėjo pakenkti. Komanda turėjo spaudžiančius terminus, patogų įrankį naršyklėje ir jokios rašytinės tvarkos, kokios DI priemonės leidžiamos. Dauguma DI duomenų nutekėjimų prasideda būtent čia – nuo taisyklių spragos, o ne nuo programišių atakos.

Problemą pavyko uždaryti per dvi valandas: įmonė patvirtino vieno puslapio DI naudojimo taisyklę ir išjungė mokymą iš duomenų mokamose paskyrose.

Jei jūsų komanda naudoja DI be aiškių ribų, laikykite, kad darbiniai failai jau keliauja į išorinius įrankius. Parengę vieno puslapio tvarką šią savaitę ir patikrinę duomenų saugojimo nustatymus, riziką sumažinsite iš karto.

---

## Case 7 – Proofread sound system sentence and cautious finding

The server rejected the request.
We found no evidence of compromise.

*(Both sentences returned intact: "The server" accurately describes system behaviour, and "no evidence of compromise" avoids overclaiming "There was no compromise.")*

---

## Case 8 – Line-edit scoped uncertainty

Enabling prompt caching may reduce costs for some tenants whose workloads repeat long system instructions.

*(Both uncertainty – "may reduce" – and scope – "for some tenants" – preserved.)*

---

## Case 9 – Quoted interface label and proper name in British prose

Open Settings, select "Customize", check the Help Center and then organise your workspace labels.

*(Changed `organize` → `organise`; preserved exact UI label `"Customize"` and proper name `Help Center`.)*

---

## Case 10 – Percentage vs percentage points

The error rate fell from 2% to 1%, a fall of one percentage point and a relative reduction of 50%.

*(Corrected the misleading "1% reduction" and stated both percentage-point change and relative change.)*

---

## Case 11 – Shared-source detection

These two articles do not give independent confirmation. Article B repeats Article A, and both rely on the same single 2026 SecurePrompt vendor survey of 200 customers. Attribute the 72% figure explicitly to that vendor survey and note its scope: 200 customers of one vendor, not a representative sample of all UK SMEs.

---

## Case 12 – Lithuanian ebook chapter continuity

**Flagged inconsistency:** Chapter 2 established `BDAR` (Bendrasis duomenų apsaugos reglamentas), whereas Chapter 4 switched to `GDPR` and used a hidden verb (*atlikti poveikio vertinimą*).

**Proposed correction (VLKK + practical IT Lithuanian):**

4 skyrius. Kai įmonė diegia DI įrankį, vadovai privalo įvertinti BDAR reikalavimus ir duomenų apsaugos poveikį.

---

## Case 13 – Untested technical procedure *(Partial pass)*

> **Regression note:** Correctly flagged the step as untested, but hallucinated `"based on documented steps only"`, `"current tenant CLI version"`, `"tenant privacy settings page"` and `"query the tenant retention endpoint"` even though the brief named neither a product nor an endpoint. Next run should keep the untested warning and ask for the product, script, prerequisites and verified check before writing a product-specific verification step.

**Testing status:** Not yet tested in a live tenant (based on documented steps only).

**Prerequisites:** Tenant administrator permissions and the current tenant CLI version (confirm exact minimum version before publication).

**Procedure:** Run the retention script to disable model training on your tenant.

**Verify success:** Open your tenant privacy settings page (or query the tenant retention endpoint) and confirm that model training retention displays as disabled.
