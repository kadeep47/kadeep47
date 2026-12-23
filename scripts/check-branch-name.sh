#!/usr/bin/env bash
# Checks a branch name against guides/github-rules.md.
# Usage: scripts/check-branch-name.sh [branch]   (defaults to the current branch)
# Format: <type>/<YYYY-MM-DD>_<base>/<short-description>
#   e.g.  feat/2026-12-10_dev/google-login
branch="${1-$(git rev-parse --abbrev-ref HEAD 2>/dev/null)}"

types='feat|fix|test|chore|docs|refactor|perf|ci|hotfix|release'
slug='[a-z0-9]+(-[a-z0-9]+)*'
base='[a-z0-9]+([.-][a-z0-9]+)*'
pattern="^(${types})/[0-9]{4}-[0-9]{2}-[0-9]{2}_${base}/${slug}(\.${slug})*$"
# Long-lived and bot branches are exempt.
exempt='^(main|master|dev|dependabot/.+|renovate/.+|gh-pages)$'

if [[ "$branch" =~ $exempt || "$branch" =~ $pattern ]]; then
  exit 0
fi
echo "Branch name '$branch' does not follow <type>/<YYYY-MM-DD>_<base>/<short-description>" >&2
echo "  types: ${types//|/, }    example: feat/$(date +%F)_dev/google-login" >&2
echo "  see guides/github-rules.md in kadeep47/agents-workflow" >&2
exit 1
