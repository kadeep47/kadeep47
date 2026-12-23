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

## 2026-12-24: List projects in plain Markdown, private ones included
- **Status:** changed
- **Context:** the owner asked for a project-list profile in the style of github.com/steipete ([prompt log](prompts/2026-12-24_profile-projects-list.md))
- **Options considered:** repair the old stat cards (depends on free third-party hosts that keep failing); the recruiter draft in PR 2 (reads like a resume and leaves out private work); a project list
- **Decision:** a project list, with 🔒 on private code, and our own script for the parts that change
- **Why:** it shows current work and has no image hosts to break
- **Revisit when:** a private project goes public, or a product gets its own domain
