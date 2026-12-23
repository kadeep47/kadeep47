# Changelog

Newest first. Headings: Added, Changed, Fixed, Hotfix, Removed. Rejected ideas go in `docs/decisions.md`.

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
