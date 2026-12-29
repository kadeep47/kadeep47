# Codebase cleanup, tech-debt removal and optimisation

- **Date:** 2026-12-29
- **Tool and model:** Antigravity, Gemini Helium (Medium)
- **Branch / PR:** `chore/2026-12-28_main/codebase-cleanup-tech-debt` (PR #5)

## Prompts
Summarised, because this repo is public: execute the staged codebase cleanup, tech-debt removal, and optimisation task from `TODO.md` on this branch; keep the PR cleanly scoped to `origin/main`; follow repo rules and public-repo safety; run all checks and tests; update tracking files (`TODO.md`, `CHANGELOG.md`, `docs/decisions.md`, prompt log); commit and push the branch without merging.

## Approach
- Read all 19 tracked files in the repository (README, agent files, tracking docs, scripts, tests, and GitHub workflows).
- Ran syntax checks, unit tests, local markdown link checks, and secret-pattern grep.
- Applied a test-first fix for `render_recent()` crashing when a repo has `pushed_at: None`.
- Sized `ThreadPoolExecutor(max_workers=len(SITES))` to match the 3 configured sites.
- Aligned `AGENTS.md` with the existing `scripts/check-*.sh` scripts and added `*.pyc` and `.env` to `.gitignore`.
- Left `README.md` untouched because `origin/main` has a Monday bot refresh of its generated blocks, and left workflow YAML unchanged.

## Outcome
- Fixed `render_recent()` edge case with a regression test in `tests/test_update_readme.py`.
- Optimised `ThreadPoolExecutor` pool sizing in `scripts/update_readme.py`.
- Updated `AGENTS.md`, `.gitignore`, `TODO.md`, `CHANGELOG.md`, and `docs/decisions.md`.
- All 8 unit tests, Python compile check, Bash syntax checks, and all repo check scripts pass.

## Handoff
- Done: cleanup pass complete, tested, and documented.
- Not verified: live HTTP calls to external sites inside `scripts/update_readme.py` (covered by mocked unit tests; runs weekly in `refresh-readme.yml`). Note that `origin/main`'s Monday refresh on 2026-12-28 reported Synapse API as not responding (probably sleeping or down — worth checking separately).
- Next: review and merge PR #5 into `main`.
