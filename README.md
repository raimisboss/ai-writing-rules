# Raimis Boss AI writing rules

Platform-agnostic, multilingual writing rules (British English, opt-in US English and Lithuanian), style sheets and deterministic prose checker for **Gemini / Antigravity, Claude and ChatGPT**.

## Repository layout

Edit only the canonical source files, then run `python3 scripts/build-exports.py` to rebuild every platform export cleanly with zero drift.

**Canonical sources (edit these):**
- `RULES.md` – lean core rules (~1,100 words: project-override rule, priorities, voice, logic, editing, verification)
- `formats/` – on-demand format modules (`ebook.md`, `linkedin.md`, `youtube.md`, `email.md`)
- `BRITISH-STYLE.md` – British spelling (`-ise`), idiom, double quotes, punctuation, dates, numbers and house style
- `US-STYLE.md` – opt-in US English style sheet (`-ize`/`-yze`, US punctuation, dates and idiom)
- `LITHUANIAN-STYLE.md` – VLKK typography (`„...“`, dates, numbers), polite `jūs`/`Jūs`, practical IT Lithuanian and English-calque review
- `WRITING-EXAMPLES.md` – before-and-after voice examples (stub awaiting my own EN/LT passages)
- `samples/` – approved writing samples grouped by format
- `voice-guides/` – distilled per-format voice guides
- `private/cases-and-stances.template.md` – template for a private, gitignored bank of anonymised client cases and core stances (`private/cases-and-stances.md`)

**Generated platform exports (do not edit directly):**
- `CLAUDE.md` – Claude Code adapter (imports `BRITISH-STYLE.md` and `LITHUANIAN-STYLE.md`)
- `GEMINI.md` – Gemini CLI adapter (imports `BRITISH-STYLE.md` and `LITHUANIAN-STYLE.md`)
- `AGENTS.md` – Antigravity, Codex, Cursor and cross-agent adapter
- `dist/all-in-one.md` – bilingual (EN + LT) upload for Claude.ai Projects, ChatGPT Projects / Custom GPTs and Gemini Gems
- `dist/all-in-one-lt.md` – dedicated Lithuanian upload for Lithuanian-only projects
- `dist/all-in-one-us.md` – opt-in US English upload for US teams and projects
- `dist/chatgpt-custom-instructions.txt` – compact British English version under 1,500 characters for ChatGPT Custom Instructions
- `dist/chatgpt-custom-instructions-lt.txt` – compact Lithuanian version under 1,500 characters for ChatGPT Custom Instructions
- `dist/chatgpt-custom-instructions-us.txt` – compact US English version under 1,500 characters for ChatGPT Custom Instructions
- `dist/global-preferences.txt` – short EN + LT snippet (~94 words) for Claude Preferences, Gemini Saved Info or lightweight global settings
- `dist/antigravity-rule-en.md` – Antigravity conditional rule for English prose (`trigger: model_decision`, under 24 KB)
- `dist/antigravity-rule-lt.md` – Antigravity conditional rule for Lithuanian prose (`trigger: model_decision`, under 24 KB)

**Tooling and tests:**
- `scripts/build-exports.py` – rebuilds all exports (`--install` also syncs `~/.gemini/config/rules/writing-rules-en.md` and `writing-rules-lt.md`; `--check` verifies zero drift)
- `scripts/check-prose.py` – deterministic English (`en` UK default, `--lang en-us` US) and Lithuanian (`--lang lt`) linter separating objective spelling/punctuation errors (exit `1`) from editorial review hints (exit `0`, or `1` with `--strict`), plus `--stats` / `--script` pacing at 130 WPM and `--self-test`. A passing run establishes only that implemented checks passed.
- `tests/eval-prompts.md` – 13 evaluation briefs (EN + LT) covering voice, meaning protection, arithmetic, source tracing, continuity, procedures and clean copy across Gemini, Claude and ChatGPT (saved runs live in `tests/results/`)
- `.github/workflows/check.yml` – GitHub Actions CI verifying export sync, checker self-tests and documentation linting on every push and pull request
- `.claude/rules/repository.md` – generated; gives Claude Code this repository's maintenance and changelog rules, which `CLAUDE.md` leaves out because users copy it as a writing adapter
- `.claude/skills/raimis-writing/SKILL.md` – optional on-demand Claude Code skill that loads `RULES.md` plus only the matching format and language files without cluttering coding turns

## Setup by platform

### Gemini & Antigravity
- **Antigravity IDE (global conditional rules):** run `python3 scripts/build-exports.py --install` (or copy `dist/antigravity-rule-en.md` and `dist/antigravity-rule-lt.md` to `~/.gemini/config/rules/writing-rules-en.md` and `~/.gemini/config/rules/writing-rules-lt.md`). Split by language so each rule stays well under Antigravity's 24 KB limit and loads only on matching prose tasks.
- **Gemini Gems:** upload `dist/all-in-one.md` to the Gem's knowledge or instructions.
- **Gemini CLI:** copy or symlink `GEMINI.md`, `formats/`, `BRITISH-STYLE.md` and `LITHUANIAN-STYLE.md` into your writing workspace.

### Claude
- **Claude.ai global Preferences:** paste `dist/global-preferences.txt` into *Settings > Profile > Personal preferences*.
- **Claude.ai Projects (web or desktop):** upload `dist/all-in-one.md` to Project Knowledge (or paste it into Project Instructions). Add `WRITING-EXAMPLES.md` once populated.
- **Claude Code (writing repo):** keep `CLAUDE.md`, `formats/`, `BRITISH-STYLE.md`, `LITHUANIAN-STYLE.md`, `WRITING-EXAMPLES.md` and `scripts/check-prose.py` in the repository root. Project-level rules override this base (`Project rules beat these rules`).
- **Claude Code (coding repo or `~/.claude/`):** copy `.claude/skills/raimis-writing/SKILL.md` (alongside the rule files) to invoke writing rules on demand via `/raimis-writing`, or place rules in `.claude/rules/` with path scoping (`paths: ['**/*.md', '**/*.txt']`) so coding turns stay uncluttered.

### ChatGPT
- **ChatGPT Projects or Custom GPTs:** upload `dist/all-in-one.md` as project knowledge (and add `WRITING-EXAMPLES.md` once populated).
- **ChatGPT Custom Instructions (all chats):** paste `dist/chatgpt-custom-instructions.txt` (British English), `dist/chatgpt-custom-instructions-us.txt` (US English) or `dist/chatgpt-custom-instructions-lt.txt` (Lithuanian) into *Personalisation > Custom Instructions* (all guaranteed under the 1,500-character limit).

### Other coding agents (Codex, Cursor, Copilot)
- Copy `AGENTS.md`, `formats/`, `BRITISH-STYLE.md`, `LITHUANIAN-STYLE.md` and `scripts/check-prose.py` into any writing repository.

## Recommended drafting workflow (including HeyGen and YouTube)

1. **Start with raw private input:** record a quick, unscripted voice note purely for transcription (never published) or type rough bullet notes containing your actual examples, numbers and stance.
2. **Draft and tighten under `RULES.md`:** let Gemini, Claude or ChatGPT turn those raw notes into British-English prose (for YouTube and AI-avatar scripts: hook in the first 15 seconds, short spoken sentences paced around 130 words per minute, no channel welcome or long lists).
3. **Verify and deliver:** run `python3 scripts/check-prose.py --stats <file>` (or `--script` for video scripts, `--lang lt` for Lithuanian), review any editorial hints in context, request a separate editorial audit if you want one, then paste the clean script into HeyGen or publish.

## Commands

```bash
# Rebuild all platform exports after editing canonical files (RULES.md, formats/*.md, BRITISH-STYLE.md, US-STYLE.md or LITHUANIAN-STYLE.md)
python3 scripts/build-exports.py

# Rebuild and sync the local Antigravity rule in one step
python3 scripts/build-exports.py --install

# Check that exports have not drifted
python3 scripts/build-exports.py --check

# Lint a draft before publishing (UK English default, --lang en-us for US English, or --lang lt for Lithuanian; add --strict to fail on editorial hints)
python3 scripts/check-prose.py --stats path/to/draft.md
python3 scripts/check-prose.py --lang en-us --stats path/to/us-draft.md
python3 scripts/check-prose.py --lang lt --stats path/to/lt-draft.md

# Check a YouTube or HeyGen script (130 WPM runtime, first-15s hook, <= 20-word sentences)
python3 scripts/check-prose.py --script path/to/script.md

# Run the prose checker self-test
python3 scripts/check-prose.py --self-test
```

## Licence

Code (`scripts/`, `.github/`) uses the MIT licence (see the repository's `LICENSE` file). The writing rules, style sheets, format modules, platform exports, documentation and examples use CC BY 4.0 (see `LICENSE-DOCS.md`).
