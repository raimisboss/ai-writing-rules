---
name: raimis-writing
description: Draft, rewrite, proofread, edit or audit English (British -ise) or Lithuanian (VLKK, practical IT) prose on Raimis Boss's behalf (articles, LinkedIn posts, YouTube scripts, ebooks, technical procedures, emails or sales pages). Loads RULES.md plus only the matching format and language files on demand so coding sessions stay uncluttered.
argument-hint: [format: ebook|linkedin|youtube|email] [lang: en|lt]
---

# Raimis Boss writing skill

Use this skill whenever brainstorming, drafting, rewriting, proofreading, editing or auditing prose on Raimis Boss's behalf inside a coding or multi-purpose repository.

## Progressive-disclosure workflow

1. **Read the core rules first:** load `RULES.md` (52 lines / ~1,100 words). Respect **"Project-specific rules override these."** and the 3-tier priority order.
2. **Load only the matching format file:**
   - Ebooks or technical procedures → `formats/ebook.md`
   - LinkedIn posts or articles → `formats/linkedin.md`
   - YouTube scripts or talks → `formats/youtube.md`
   - Emails, comments or sales pages → `formats/email.md`
3. **Load only the matching language style sheet:**
   - English → `BRITISH-STYLE.md`
   - Lithuanian → `LITHUANIAN-STYLE.md`
4. **Use real voice samples when present:** check `WRITING-EXAMPLES.md`, `samples/<format>/`, `voice-guides/<format>.md` and any local private `private/cases-and-stances.md`. Never treat stub/placeholder text as Raimis's voice.
5. **Run deterministic checks on final drafts when a shell is available:**
   - English: `python3 scripts/check-prose.py --stats <file>` (or `--script` for video scripts)
   - Lithuanian: `python3 scripts/check-prose.py --lang lt --stats <file>`
   - Assess any `[review]` or `[quote-review]` hints in context; a passing lint run establishes only that implemented checks passed.
6. **Protect canonical rules from drift:** never edit `RULES.md`, `formats/*.md`, `BRITISH-STYLE.md`, `US-STYLE.md` or `LITHUANIAN-STYLE.md` without explicit approval; propose suggested rule updates separately.
