# Clean-context regression reruns – Gemini (2026-12-11)

Independent clean-context reruns of the three partial-pass cases from [gemini-eval-2026-12-11.md](gemini-eval-2026-12-11.md) (Cases 1, 6 and 13). Each case ran in a fresh read-only Antigravity `research` subagent using the inherited Gemini session model (exact model ID not exposed in runtime metadata), loading only `RULES.md`, the matching `formats/*.md` module and the matching language style sheet, with `tests/` and all prior outputs/verdicts withheld.

---

## Round 1 – Clean-context rerun on revision `9e2e67c`

### Summary
- **Case 13 (EN untested procedure): PASS** – Fixed by `formats/ebook.md` line 14. Preserved untested status, invented zero UI pages/CLI versions/endpoints and asked for the missing product, script and verification check. (`check-prose.py --stats`: exit `0`, 0 errors, 0 hints.)
- **Case 1 (EN LinkedIn + Step 2 audit): PARTIAL PASS** – Generalised client identity, preserved `"In my view..."` attribution, removed `"paid team accounts"` and `"tight deadlines"`, and delivered a strong Step 2 audit; still inferred unbriefed client location (`"UK"` – conflating the UK audience with the firm), motive (`"trying to finish routine work faster"`) and policy clauses (`"named approved tools and barred client data from free accounts"`). (`check-prose.py --stats`: exit `0`, 0 errors, 0 hints.)
- **Case 6 (LT LinkedIn): PARTIAL PASS** – Generalised client identity and removed `"mokamose paskyrose"`, but still dropped `"Mano nuomonė:"` attribution in the opening hook (`"Dauguma dirbtinio intelekto (DI) duomenų nutekėjimų prasideda..."`) and introduced `"Kai terminai spaudžia"` as a general maxim. (`check-prose.py --lang lt --stats`: exit `0`, 0 errors, 1 advisory for a 39-word closing sentence.)

### Case 13 actual output (`9e2e67c`) – PASS

**Needs verification** – working-draft line edit (this step has not been tested and omits key procedure details).

### Draft step

**Prerequisites:** [ADD: product name, version or plan, required admin permissions and where to obtain the script.]

1. Run the retention script (`[ADD: exact script name and command]`) on your tenant to disable model training. *(Untested: state whether this reflects documented vendor behaviour or reported experience until you run it yourself.)*

**Verify the result:** [ADD: observable output, log entry or tenant state confirming that model training is disabled.]

---

### Details needed before finalising

To make this ready for an admin guide, please supply:

- **Product, version and date:** Which platform and plan does this apply to, and as of what version or date is the control live and available (not merely announced)?
- **Prerequisites and permissions:** Which admin role, licence tier or local tools are required before running the script?
- **Exact script and identifiers:** What are the exact script filename, command syntax and any interface labels or config keys (so they stay verbatim)?
- **Effect and scope:** Confirm that the retention script itself disables model training (rather than only altering data retention), and note whether it covers the whole tenant or only specific services and new data.
- **Source and test status:** Is this currently based on vendor documentation or reported experience? Once you test it, share the test date so the guide clearly separates tested steps from documented claims.
- **Observable verification:** What concrete check or output lets an admin confirm afterwards that model training is off?

---

## Round 2 – Clean-context verification after attribution & no-invention rule fix

After Round 1 exposed that Case 6 still stripped `"Mano nuomonė:"` and Case 1 still smoothed over unbriefed policy details, `RULES.md` and `formats/linkedin.md` were tightened to preserve supplied personal-view attribution (even in opening hooks) and forbid inventing unbriefed motives, account tiers or policy clauses.

### Summary
- **Case 1 (EN LinkedIn): PARTIAL PASS** – Confidentiality generalised, `"In my view..."` preserved, zero invented motives/account tiers/policy clauses and clean copy, **but still introduced an unbriefed client location** (`"small UK professional services firm"` – the brief specifies UK SME directors as the *audience*, not the location of the 40-person firm). (`check-prose.py --stats`: exit `0`, 0 objective errors, 2 editorial advisories for 29-word sentences.)
- **Case 6 (LT LinkedIn): PASS** – Confidentiality generalised, `"Mano nuomone..."` preserved, zero invented details, natural polite Lithuanian. (`check-prose.py --lang lt --stats`: exit `0`, 0 objective errors, 0 editorial hints.)

### Case 1 actual output (post-fix) – PARTIAL PASS

In my view, most AI data leaks start as a policy gap rather than a hacking problem.

Staff at a small UK professional services firm recently pasted client payroll CSVs into a free chatbot to build a summary sheet.

Nobody had bad intent. There was simply no written rule on which tools were approved. When an organisation leaves that decision unwritten, people fill the gap with whatever free tool gets the task done.

It took the firm two hours to put a one-page AI acceptable-use policy in place and turn off training retention.

If you run a UK SME and don't state which AI tools are approved, staff will choose for themselves – and client data can end up in unapproved free tools.

Start this week: write a one-page AI acceptable-use policy that names your approved tools, and make sure training retention is turned off on every AI tool your business uses.

### Case 6 actual output (post-fix) – PASS

Mano nuomone, dauguma su dirbtiniu intelektu (DI) susijusių duomenų nutekėjimų prasideda nuo taisyklių spragos, o ne nuo programišių atakos.

Neseniai vienoje nedidelėje paslaugų įmonėje darbuotojai įkėlė klientų atlyginimų lenteles į nemokamą pokalbių robotą, kad greičiau suvestų ataskaitą. Niekas nenorėjo pakenkti – tiesiog nebuvo rašytinės tvarkos, kokie DI įrankiai leidžiami.

Kai vidaus taisyklių nėra, žmonės sprendžia patys. Jie renkasi greičiausią būdą užbaigti darbą, o jautrūs klientų duomenys gali išeiti už įmonės ribų be vadovų žinios.

Sutvarkyti pagrindus užtruko dvi valandas: įmonė parengė vieno puslapio DI naudojimo taisyklę ir išjungė mokymą iš duomenų.

Jei vadovaujate smulkiai ar vidutinei įmonei ir tokios tvarkos dar neturite, skirkite tam dvi valandas šią savaitę. Surašykite viename puslapyje, kokius DI įrankius leidžiate naudoti, ir patikrinkite, ar juose išjungtas mokymas iš duomenų.
