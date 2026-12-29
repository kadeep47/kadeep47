#!/usr/bin/env python3
"""Refresh the generated parts of README.md: live status and recently updated public repos.

Only text between the <!-- name:start --> and <!-- name:end --> markers changes.
Uses the standard library only. Run: python3 scripts/update_readme.py
"""
import datetime
import json
import os
import re
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

USER = "kadeep47"
README = Path(__file__).resolve().parent.parent / "README.md"
SITES = [
    ("Portfolio", "https://kumar-akashdeep.vercel.app"),
    ("Synapse web app", "https://synapse-web-syk3.onrender.com"),
    ("Synapse API", "https://synapse-api-2wyi.onrender.com/health"),
]
# Event and coursework repos that say little about current work.
SKIP = {USER, "hackerhouse", "SIH"}
RECENT = 5


def is_up(url, attempts=2, timeout=75):
    """Free Render services sleep when idle and need about a minute to wake."""
    for _ in range(attempts):
        try:
            with urllib.request.urlopen(url, timeout=timeout) as response:
                if response.status == 200:
                    return True
        except OSError:
            pass
    return False


def fetch_repos():
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "profile-readme"}
    if token := os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    url = f"https://api.github.com/users/{USER}/repos?type=owner&sort=pushed&per_page=100"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as response:
        return json.load(response)


def render_live(results, today):
    items = [f"{'🟢' if up else '🟠'} [{name}]({url}){'' if up else ' (not responding)'}" for name, url, up in results]
    return f"**Status on {today:%d %b %Y}:** " + " · ".join(items)


def render_recent(repos):
    # The private check matters if a token with wider access is ever used.
    shown = [
        r for r in repos
        if r.get("pushed_at") and not (r["private"] or r["fork"] or r["archived"] or r["name"] in SKIP)
    ]
    shown.sort(key=lambda r: r["pushed_at"], reverse=True)
    lines = []
    for repo in shown[:RECENT]:
        day = datetime.date.fromisoformat(repo["pushed_at"][:10])
        lines.append(f"- [{repo['name']}]({repo['html_url']}) - {day:%d %b %Y}")
    return "\n".join(lines)


def replace_block(text, name, body):
    start, end = f"<!-- {name}:start -->", f"<!-- {name}:end -->"
    pattern = re.compile(re.escape(start) + ".*?" + re.escape(end), re.S)
    if len(pattern.findall(text)) != 1:
        raise ValueError(f"expected exactly one {name} block")
    return pattern.sub(lambda _: f"{start}\n{body}\n{end}", text)


def main():
    with ThreadPoolExecutor(max_workers=len(SITES)) as pool:
        up = list(pool.map(is_up, [url for _, url in SITES]))
    results = [(name, url, ok) for (name, url), ok in zip(SITES, up)]
    text = README.read_text(encoding="utf-8")
    text = replace_block(text, "live", render_live(results, datetime.datetime.now(datetime.timezone.utc).date()))
    text = replace_block(text, "recent", render_recent(fetch_repos()))
    README.write_text(text, encoding="utf-8")
    print("\n".join(f"{'up  ' if ok else 'DOWN'} {name}" for name, _, ok in results))


if __name__ == "__main__":
    sys.exit(main())
