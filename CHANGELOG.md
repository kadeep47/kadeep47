# Changelog

Newest first. Headings: Added, Changed, Fixed, Hotfix, Removed. Rejected ideas go in `docs/decisions.md`.

## 2026-12-29
### Fixed
- `scripts/update_readme.py`: skip repos with missing or `None` `pushed_at` in `render_recent()` so an empty repo cannot crash sorting with `TypeError` (with regression test).

### Changed
- `scripts/update_readme.py`: size `ThreadPoolExecutor` to `len(SITES)` instead of the default worker count for 3 health checks.
- `AGENTS.md`: document the existing `scripts/check-*.sh` scripts under Layout and Commands.
- `.gitignore`: ignore `*.pyc` and `.env`.
- `TODO.md`: mark the codebase cleanup pass complete and move it to Completed with verification notes.

## 2026-12-24
### Added
- Project list with one-line descriptions and status, including private projects, plus where each product is deployed.
- Portfolio and X links.
- Weekly refresh of live status and recently updated public repos (`refresh-readme` workflow), with tests.

### Removed
- Stat cards, streak card, view counter, empty Twitter badge and logo wall. The streak host is dead and the Rust logo returned 404.

## 2026-12-23
### Added
- Tracking files and checks: prompt log, decision log, changelog, `GEMINI.md`, repo-check scripts, CI workflow and PR template.

### Fixed
- CI: the branch name reaches `check-branch-name.sh` through an environment variable instead of being written into the shell command, so a crafted branch name can't run code. The check also accepts `master`, and `check-tracking.sh` is executable.

## 2026-12-10
### Added
- `AGENTS.md` and `CLAUDE.md` with rules for AI agents.

## 2023-06-25
### Added
- Profile README.

### Changed
- Three further updates to the profile README.
