# Decisions

Append-only, newest first. Features added, changed, rejected or removed, pivots and design choices. Read this before proposing a feature. To reverse a decision, add a new entry; don't edit the old one.

<!-- Copy for each entry:

## YYYY-MM-DD: <decision in one line>
- **Status:** added / changed / rejected / removed / pivot
- **Context:** what prompted it (link the prompt log)
- **Options considered:** each one, with its trade-off
- **Decision:** …
- **Why:** …
- **Revisit when:** …
-->

## 2026-12-29: Keep the cleanup pass minimal and leave generated README blocks and CI intact
- **Status:** changed
- **Context:** codebase cleanup and tech-debt pass on PR #5 ([prompt log](prompts/2026-12-29_codebase-cleanup-tech-debt.md))
- **Options considered:** (a) also edit `README.md` generated blocks or merge `origin/main` into the branch; (b) rewrite or remove `.github/workflows/repo-checks.yml`; (c) fix only real defects, harden `.gitignore`, align `AGENTS.md`, and keep the diff minimal
- **Decision:** option (c)
- **Why:** `origin/main` received a Monday bot refresh of the generated `README.md` blocks; leaving `README.md` untouched avoids unnecessary merge churn. The two fixes in `scripts/update_readme.py` (`pushed_at` guard and `max_workers=len(SITES)`) address real edge cases without adding dependencies or changing output. `repo-checks.yml` is already active and small; leave workflow changes out of this cleanup pass.
- **Revisit when:** adding new check scripts, moving CI checks strictly local, or updating the profile project list

## 2026-12-24: List projects in plain Markdown, private ones included
- **Status:** changed
- **Context:** the owner asked for a project-list profile in the style of github.com/steipete ([prompt log](prompts/2026-12-24_profile-projects-list.md))
- **Options considered:** repair the old stat cards (depends on free third-party hosts that keep failing); the recruiter draft in PR 2 (reads like a resume and leaves out private work); a project list
- **Decision:** a project list, with 🔒 on private code, and our own script for the parts that change
- **Why:** it shows current work and has no image hosts to break
- **Revisit when:** a private project goes public, or a product gets its own domain
