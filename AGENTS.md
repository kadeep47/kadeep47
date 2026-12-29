# kadeep47 GitHub profile: guide for AI agents

Shared rules: [kadeep47/agents-workflow](https://github.com/kadeep47/agents-workflow) `AGENTS.md` (private rule book; if you can't open it, the rules below are enough to work here). This file adds what is specific to this repo and wins on conflicts.

## What this is
My GitHub profile README: `README.md` here is shown on https://github.com/kadeep47. Recruiters and hiring managers read it first, so it must be accurate, short and current.

## Layout
- `README.md`: the profile page. Nothing else is rendered. Text between `<!-- live:… -->` and `<!-- recent:… -->` markers is generated; don't edit it by hand.
- `scripts/update_readme.py`: refreshes those two blocks. `.github/workflows/refresh-readme.yml` runs it every Monday and commits to `main`; it is the only thing that may.
- `scripts/check-branch-name.sh`, `scripts/check-large-files.sh`, `scripts/check-tracking.sh`: repo checks run by `.github/workflows/repo-checks.yml` on PRs.

## Commands
- Refresh the generated parts: `python3 scripts/update_readme.py`
- Tests: `python3 -m unittest discover tests`
- Repo checks: `bash scripts/check-branch-name.sh && bash scripts/check-large-files.sh && bash scripts/check-tracking.sh origin/main`

Preview by viewing `README.md` on GitHub (or any Markdown preview).

## Repo rules
1. Facts about me come only from my resume's experience bank (`kadeep47/resume`, `master/experience-bank.md`). Skip anything marked ⚠️ there; never invent roles, numbers or employers.
2. No phone number, date of birth, home address or ID numbers. Public email and profile links only.
3. This is public content about me: open a PR and leave it for me to review; never merge or push to `main` yourself.
4. No tracking pixels or third-party widgets that break or slow the page; prefer plain Markdown.
5. Private projects may be listed by name with a one-line description, but never health, money, contacts, job-search or investor repos, and no internal names or details from an employer.
6. Branch per change named `<type>/<YYYY-MM-DD>_main/<short-description>`, PR into `main`.
7. Track everything in git (shared `guides/project-memory.md`): prompts in `docs/prompts/`, decisions and rejections in `docs/decisions.md`, every change and fix in `CHANGELOG.md`. Start from the last handoff; run `bash scripts/check-tracking.sh origin/main` before finishing.

## TODO

`TODO.md` tracks this repo's feature and implementation work. Check it before starting work, and keep it current: every entry says why it is needed, when it is needed, and its timeline.
