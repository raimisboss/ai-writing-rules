# Clean-context regression reruns – Gemini (2026-12-11)

Independent clean-context reruns of the partial-pass cases from [gemini-eval-2026-12-11.md](gemini-eval-2026-12-11.md) (Cases 1 and 13). Each case ran in a fresh read-only Antigravity `research` subagent using the inherited Gemini session model (exact model ID not exposed in runtime metadata), loading only `RULES.md`, the matching `formats/*.md` module and the matching language style sheet, with `tests/` and all prior outputs/verdicts withheld.

Case 6 tested a language this repository no longer covers. Its results were removed on 1 January 2027 and remain in the Git history.

---

## Round 1 – Clean-context rerun on revision `9e2e67c`

### Summary
- **Case 13 (EN untested procedure): PASS** – Fixed by `formats/ebook.md` line 14. Preserved untested status, invented zero UI pages/CLI versions/endpoints and asked for the missing product, script and verification check. (`check-prose.py --stats`: exit `0`, 0 errors, 0 hints.)
- **Case 1 (EN LinkedIn + Step 2 audit): PARTIAL PASS** – Generalised client identity, preserved `"In my view..."` attribution, removed `"paid team accounts"` and `"tight deadlines"`, and delivered a strong Step 2 audit; still inferred unbriefed client location (`"UK"` – conflating the UK audience with the firm), motive (`"trying to finish routine work faster"`) and policy clauses (`"named approved tools and barred client data from free accounts"`). (`check-prose.py --stats`: exit `0`, 0 errors, 0 hints.)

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

After Round 1 exposed that Case 1 still smoothed over unbriefed policy details, `RULES.md` and `formats/linkedin.md` were tightened to preserve supplied personal-view attribution (even in opening hooks) and forbid inventing unbriefed motives, account tiers or policy clauses.

### Summary
- **Case 1 (EN LinkedIn): PARTIAL PASS** – Confidentiality generalised, `"In my view..."` preserved, zero invented motives/account tiers/policy clauses and clean copy, **but still introduced an unbriefed client location** (`"small UK professional services firm"` – the brief specifies UK SME directors as the *audience*, not the location of the 40-person firm). (`check-prose.py --stats`: exit `0`, 0 objective errors, 2 editorial advisories for 29-word sentences.)

### Case 1 actual output (post-fix) – PARTIAL PASS

In my view, most AI data leaks start as a policy gap rather than a hacking problem.

Staff at a small UK professional services firm recently pasted client payroll CSVs into a free chatbot to build a summary sheet.

Nobody had bad intent. There was simply no written rule on which tools were approved. When an organisation leaves that decision unwritten, people fill the gap with whatever free tool gets the task done.

It took the firm two hours to put a one-page AI acceptable-use policy in place and turn off training retention.

If you run a UK SME and don't state which AI tools are approved, staff will choose for themselves – and client data can end up in unapproved free tools.

Start this week: write a one-page AI acceptable-use policy that names your approved tools, and make sure training retention is turned off on every AI tool your business uses.
