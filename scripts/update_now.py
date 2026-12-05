#!/usr/bin/env python3
"""Rewrite the Now section of the profile README from live GitHub data.

Runs in GitHub Actions (or locally with GH_TOKEN) and only touches the text
between the NOW markers. Every number here comes from the GitHub API, so the
section cannot drift from the repositories.
"""
import datetime as dt
import json
import os
import pathlib
import re
import sys
import urllib.error
import urllib.request

OWNER = "logicfracture01"
REPOS = ["logic-motion", "logic-edit", "logic-metals", "logic-audio", "logic-router"]
SUITE = ["logic-motion", "logic-edit", "logic-metals"]  # the repositories with test counts
API = "https://api.github.com"
TOKEN = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
README = pathlib.Path(__file__).resolve().parent.parent / "README.md"
START, END = "<!-- NOW:START -->", "<!-- NOW:END -->"


def get(path, raw=False):
    req = urllib.request.Request(
        API + path,
        headers={
            "Accept": "application/vnd.github.raw" if raw else "application/vnd.github+json",
            "Authorization": f"Bearer {TOKEN}",
            "User-Agent": OWNER,
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.read().decode() if raw else json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise


def test_count():
    total, seen = 0, []
    for repo in SUITE:
        text = get(f"/repos/{OWNER}/{repo}/readme", raw=True) or ""
        m = re.search(r"(\d{2,4})\s+(?:unit\s+)?tests?\b", text)
        if m:
            total += int(m.group(1))
            seen.append(int(m.group(1)))
    return total if len(seen) == len(SUITE) else None


def main():
    if not TOKEN:
        sys.exit("GH_TOKEN is not set")

    now = dt.datetime.now(dt.timezone.utc)
    since = (now - dt.timedelta(days=7)).strftime("%Y-%m-%dT%H:%M:%SZ")

    repos, releases, commits, green = [], [], {}, []
    for repo in REPOS:
        meta = get(f"/repos/{OWNER}/{repo}")
        if not meta:
            continue
        repos.append(meta)

        rel = get(f"/repos/{OWNER}/{repo}/releases?per_page=1")
        if rel:
            releases.append((repo, rel[0]["tag_name"]))

        week = get(f"/repos/{OWNER}/{repo}/commits?since={since}&per_page=100") or []
        commits[repo] = len(week)

        runs = get(f"/repos/{OWNER}/{repo}/actions/runs?per_page=1")
        latest = (runs or {}).get("workflow_runs") or []
        if latest and latest[0].get("conclusion") == "success":
            green.append(repo)

    pushed = max(repos, key=lambda r: r["pushed_at"])
    day = pushed["pushed_at"][:10]
    week = commits.get(pushed["name"], 0)
    activity = f"{week} commit{'s' if week != 1 else ''} in the last 7 days"

    lines = [
        "## 00 — Now",
        "",
        f"<sub>Auto-refreshed · {now:%Y-%m-%d %H:%M} UTC · "
        f"[workflow](https://github.com/{OWNER}/{OWNER}/actions/workflows/now.yml)</sub>",
        "",
        f"- **Latest push** — `{pushed['name']}`, {day} · {activity}",
    ]
    if releases:
        lines.append("- **Latest release** — " + " · ".join(f"`{r} {t}`" for r, t in releases))
    if green:
        lines.append("- **CI green** — " + ", ".join(f"`{r}`" for r in green))
    count = test_count()
    suite = f"{len(repos)} public repositories · MIT"
    if count:
        suite = f"{len(repos)} public repositories · {count} tests · MIT"
    lines.append(f"- **Suite** — {suite}")

    block = "\n".join(lines) + "\n"

    text = README.read_text(encoding="utf-8")
    if START not in text or END not in text:
        sys.exit("NOW markers are missing from README.md")
    head, rest = text.split(START, 1)
    _, tail = rest.split(END, 1)
    updated = f"{head}{START}\n{block}{END}{tail}"
    if updated == text:
        print("now: unchanged")
        return
    README.write_text(updated, encoding="utf-8")
    print(f"now: updated ({pushed['name']}, {day}, {week} commits/7d)")


if __name__ == "__main__":
    main()
