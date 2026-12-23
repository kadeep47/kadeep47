# kadeep47 GitHub profile: guide for AI agents

Shared rules: [kadeep47/agents-workflow](https://github.com/kadeep47/agents-workflow) `AGENTS.md` (private rule book; if you can't open it, the rules below are enough to work here). This file adds what is specific to this repo and wins on conflicts.

## What this is
My GitHub profile README: `README.md` here is shown on https://github.com/kadeep47. Recruiters and hiring managers read it first, so it must be accurate, short and current.

## Layout
- `README.md`: the profile page. Nothing else is rendered.

## Commands
None. Preview by viewing `README.md` on GitHub (or any Markdown preview).

## Repo rules
1. Facts about me come only from my resume's experience bank (`kadeep47/resume`, `master/experience-bank.md`). Skip anything marked ⚠️ there; never invent roles, numbers or employers.
2. No phone number, date of birth, home address or ID numbers. Public email and profile links only.
3. This is public content about me: open a PR and leave it for me to review; never merge or push to `main` yourself.
4. No tracking pixels or third-party widgets that break or slow the page; prefer plain Markdown.
5. Branch per change named `<type>/<YYYY-MM-DD>_main/<short-description>`, PR into `main`.
6. Track everything in git (shared `guides/project-memory.md`): prompts in `docs/prompts/`, decisions and rejections in `docs/decisions.md`, every change and fix in `CHANGELOG.md`. Start from the last handoff; run `bash scripts/check-tracking.sh origin/main` before finishing.
