# Track everything in git

- **Date:** 2026-12-23
- **Tool and model:** Claude Code, Opus 5.6 (lead) with a Sonnet subagent
- **Branch / PR:** `docs/2026-12-23_main/track-everything-in-git` / no PR yet

## Prompts
[prompt kept private]

## Approach
Added the shared tracking templates, described the repo in `AGENTS.md`, and rebuilt history only from `git log` and files in the repo. No application code was changed.

## Outcome
Added the logs and checks, and the tracking rule to `AGENTS.md`. `README.md` is unchanged. See `CHANGELOG.md`.

## Handoff
- **Done:** tracking files added; the three repo-check scripts run locally before commit.
- **Not done:** not pushed, no PR opened. No decisions were found to record in `docs/decisions.md`.
- **Not verified:** the CI workflow has not run on GitHub. History from before today covers only what commits and files state.
- **Next step:** review the diff, then push and open a PR.
