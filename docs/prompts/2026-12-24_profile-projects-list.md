# Rebuild the profile around a project list

- **Date:** 2026-12-24
- **Tool and model:** Claude Code, Opus 5.6
- **Branch / PR:** `docs/2026-12-24_main/profile-projects-list`

## Prompts
Summarised, because this repo is public: update the outdated profile README; list current projects, including private ones, with one-line descriptions, status and how they are deployed, in the style of github.com/steipete; add the portfolio link; push it.

## Approach
Descriptions come from each repo's README and the portfolio. Deployment claims were checked against the running services. Sites that did not respond, or belong to someone else, are not linked.

## Outcome
New `README.md`, `scripts/update_readme.py`, its tests, and the `refresh-readme` workflow.

## Handoff
- Not verified: the scheduled workflow, which can only run once it is on `main`.
- Next: merge, then run `refresh-readme` once by hand.
