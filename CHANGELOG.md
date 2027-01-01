# Changelog

All notable user-visible changes to this project are recorded here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added
- Rules on testing central claims (baseline, cost, evidence), placing failure modes beside the advice, everyday words and when to use the passive (1 January 2027).

## [1.1.0] - 2027-01-01

The checker finds more spelling errors with fewer false alarms, and the export builder and installer are safer. The British writing rules haven't changed.

### Added
- `prompts/check-invented-details.md`, an optional check for invented details (31 December 2026).
- `tests/test_scripts.py`, tests for the checker, the export builder and the installer, run on every pull request (1 January 2027).

### Changed
- US style: "dialogue" is now the word for conversation and "dialog box" the one for a user interface. The checker hints only at "dialogue box" (1 January 2027).
- `AGENTS.md` has a section on changing this repository's scripts, tests and workflows. It doesn't affect the writing rules (1 January 2027).

### Fixed
- The checker catches more US spellings in British text ("organizes", "analyzes", "organizer", "colorful") and more British ones in US text ("recognises", "modernise", "optimise").
- The checker no longer rejects "Belize", "outsized" and similar words, labels in curly single quotes, Markdown link targets such as `color-guide.md` or, in US text, "analyses" and "dialogue".
- `build-exports.py` stops and writes nothing when a reworded source would leave an export with the wrong language, or when an export would contain a relative link.
- `build-exports.py --install` changes only rule files it wrote itself and keeps the previous version as a `.bak` file instead of deleting it. It does not follow links.
- `check-prose.py` refuses an empty file, which used to pass, and gives a clear message for a file that is not UTF-8 instead of crashing. Both exit with code 2.
- The README no longer mentions a Lithuanian Antigravity rule, which was removed before 1.0.0.
- `check-prose.py --self-test` refuses to run under `python -O`, where it could not fail.

## [1.0.0] - 2026-12-31

First release: English writing rules (British, with opt-in US) for avoiding AI slop, their platform exports and the prose checker. Lithuanian and the voice-example files, listed under Added and Removed below, were in the repository before this release and are not part of it.

### Removed
- The voice-example files: `WRITING-EXAMPLES.md`, `samples/`, `voice-guides/` and the private cases template. The rules are for avoiding AI slop, not imitating a writer.
- Lithuanian: the style sheet, the three Lithuanian exports, `--lang lt` and the Lithuanian test briefs. They remain in the Git history.

### Added
- Writing rules, British and Lithuanian style sheets, platform exports and the prose checker (first public version, 12 December 2026).
- Opt-in US English style sheet, `--lang en-us` checker mode and US exports.
- `--json` output for `check-prose.py`, for CI and AI agents.
- Rules on staged writing, a portability test and weighing clusters of flagged expressions, plus matching LinkedIn, comment and sales-page guidance. The ideas are adapted from FeedHive's [AI Slop Detector](https://github.com/FeedHive/ai-slop-detector) (MIT); the wording is our own (27 December 2026).
- Short staged-writing and portability rules in the three compact ChatGPT versions. Copy the text into ChatGPT again to get them.
- Checker hints for more set-ups, engagement-bait closers and "no hype, just" sales lines (English only).
- Checker hints for staged set-ups, "It's not X. It's Y.", stacked hedges, decorative metaphors, stock LinkedIn lines and chatbot residue (English only).

### Fixed
- The checker no longer treats "not only…, but" as "not X, but Y" framing.
- The checker no longer reads `~~~` code blocks or HTML comments as prose.
- The checker catches dates with ordinals ("December 3rd, 2026") and "Moreover,"-style openers after a full stop.
- The maintenance notes and generated-file headers now list `US-STYLE.md`.
- The checker now catches expressions that the rules already listed but it missed ("pivotal", "testament", "underscore", "foster", "transformative", "a double-edged sword", "I hope this helps"), their plurals and verb forms, and "it’s worth noting" with a curly apostrophe.

### Changed
- Rewrites must keep every claim, count and strength and add no detail; thin requests get a usable draft with assumptions listed; links only to pages that were opened (31 December 2026).
- The checker flags "table", "practice" and "program" only where the wrong sense or spelling is likely, instead of every use (27 December 2026).
- Writing rules now cover elegant variation (repeat the precise term), accurate tense and aspect, authorship and AI-detector integrity, and more flagged words and shapes (merged from the older Writing Skill v2.0, 20 December 2026).
- Code is under the standard MIT `LICENSE`; CC BY 4.0 terms for the documents moved to `LICENSE-DOCS.md`.
