#!/usr/bin/env bash
# Checks that a repo keeps its own history in git (see guides/project-memory.md).
#   - the agent files, changelog, decision log and prompt log are tracked, and not git-ignored
#   - CLAUDE.md and GEMINI.md import AGENTS.md, so every agent reads the same rules
#   - with a base branch: the change adds a CHANGELOG.md entry and a docs/prompts/ log
# It checks that the files are there and touched, not that what they say is complete or free of secrets.
# Usage: scripts/check-tracking.sh [base]   (run from the repo root; e.g. origin/dev)
base="${1-}"
bad=0
problem() { echo "$1" >&2; bad=1; }
tracked() { git ls-files --error-unmatch -- "$1" >/dev/null 2>&1; }

for f in AGENTS.md CLAUDE.md GEMINI.md README.md CHANGELOG.md docs/decisions.md docs/prompts/README.md; do
  tracked "$f" || problem "not tracked in git: $f  (copy it from agents-workflow templates/)"
done
for f in CLAUDE.md GEMINI.md; do
  if tracked "$f" && ! grep -qE '^@(\./)?AGENTS\.md' "$f"; then
    problem "$f does not import AGENTS.md  (move the shared rules to AGENTS.md)"
  fi
done
if git check-ignore -q --no-index docs/prompts/2000-01-01_example.md; then
  problem "docs/prompts/ is git-ignored"
fi

if [ -n "$base" ]; then
  if changed="$(git diff --name-only --diff-filter=d "$base"...HEAD 2>/dev/null)"; then
    grep -qx 'CHANGELOG.md' <<<"$changed" || problem "no CHANGELOG.md entry in this change"
    grep -qE '^docs/prompts/[0-9]{4}-[0-9]{2}-[0-9]{2}_.+\.md$' <<<"$changed" ||
      problem "no prompt log in this change  (docs/prompts/<YYYY-MM-DD>_<short-description>.md)"
  else
    problem "cannot compare with base '$base'"
  fi
fi
exit $bad
