# TODO

## Basic information

This file tracks what this project still needs: features to build and
implementation work to do. Every entry, in either section, must say:

- **Why** — why this is needed at all.
- **When** — when it is needed (the trigger, milestone or date that makes it due).
- **Timeline** — the expected timeline to do it once it is due.

Add new entries under the right section, keep the checkboxes honest, and move
finished entries to the bottom with the date they were done. Record the work in
the commits and in `CHANGELOG.md` where this repo has one.

## Features

Feature work: new capabilities this project should gain. One entry per feature.

<!--
### <Feature name>

- [ ] <What to build, in one or two lines.>
  - **Why:** <why this feature is needed>
  - **When:** <when it is needed — trigger, milestone or date>
  - **Timeline:** <expected timeline once due>
-->

_No feature entries yet._

## Implementation

Implementation work: building, fixing, cleaning up and improving what exists.
One entry per piece of work, each with why, when and timeline as above.

_No open implementation entries._

## Completed

- [x] **Codebase cleanup, tech-debt removal and optimisation** (2026-12-29) —
  audited all 19 tracked files, shell scripts, workflows, links, and tests.
  - Guarded `render_recent()` in `scripts/update_readme.py` against repos with
    missing/`None` `pushed_at` (with a unit test written first).
  - Sized `ThreadPoolExecutor(max_workers=len(SITES))` in
    `scripts/update_readme.py` instead of spawning the default pool size for 3
    health checks.
  - Documented the existing `scripts/check-*.sh` scripts in `AGENTS.md`.
  - Added `*.pyc` and `.env` to `.gitignore`.
  - Verified: `python3 -m unittest discover -v tests` (8/8 pass),
    `python3 -m py_compile scripts/update_readme.py tests/test_update_readme.py`,
    `bash -n scripts/*.sh`, `check-branch-name.sh`, `check-large-files.sh`,
    `check-tracking.sh origin/main`, local markdown link check (11 files OK),
    and secret-pattern grep (none found).
  - **Why:** every idea here has gone through multiple iterations and changes
    without a dedicated cleanup pass, so debt and misalignment accumulate.
  - **When:** before the next feature iteration on this repo, or whenever an
    agent next picks this repo up — whichever comes first.
  - **Timeline:** one focused pass; small repos in a single sitting, larger
    ones split into reviewed commits on the same branch.
