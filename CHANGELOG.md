# Changelog

All notable user-visible changes to this project are recorded here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

No version has been tagged yet. The first tag (for example `v1.0.0`) will move these entries into a release.

### Added
- Writing rules, British and Lithuanian style sheets, platform exports and the prose checker (first public version, 12 December 2026).
- Opt-in US English style sheet, `--lang en-us` checker mode and US exports.
- `--json` output for `check-prose.py`, for CI and AI agents.

### Changed
- Writing rules now cover elegant variation (repeat the precise term), accurate tense and aspect, authorship and AI-detector integrity, and more flagged words and shapes (merged from the older Writing Skill v2.0, 20 December 2026).
- Code is under the standard MIT `LICENSE`; CC BY 4.0 terms for the documents moved to `LICENSE-DOCS.md`.
