#!/usr/bin/env python3
"""Refresh the activity columns of the README tool table from GitHub.

For every table row whose Tool cell links a GitHub repo, this fills in:
  Status        archived / active / slow / stale, from the last commit on the default branch
                (rows marked `deprecated` stay deprecated unless archived; rows without a
                GitHub link, e.g. AWS services, are left alone)
  Last release  latest release tag and date (or "none")
  Last commit   date of the newest commit on the default branch
  Stars         stargazer count

It also rewrites links for repos that moved, and the "last checked" date.

Usage:
  scripts/update-status.py             update README.md in place
  scripts/update-status.py --dry-run   print what would change, write nothing

Auth: GH_TOKEN or GITHUB_TOKEN, else `gh auth token`. Standard library only.
"""

from __future__ import annotations

import datetime as dt
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

README = Path(__file__).resolve().parent.parent / "README.md"
COLUMNS = ["Tool", "What it does", "Replaces (Wiz)", "Status", "Last release", "Last commit", "Stars", "Notes"]
ACTIVE_DAYS, SLOW_DAYS = 183, 365
LINK = re.compile(r"\]\(https://github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+?)\)")
CELL_SPLIT = re.compile(r"(?<!\\)\|")
TODAY = dt.date.today()
IN_ACTIONS = os.environ.get("GITHUB_ACTIONS") == "true"


def token() -> str:
    for var in ("GH_TOKEN", "GITHUB_TOKEN"):
        if os.environ.get(var):
            return os.environ[var]
    try:
        return subprocess.run(["gh", "auth", "token"], check=True, capture_output=True, text=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        sys.exit("No GitHub token: set GH_TOKEN or run `gh auth login`.")


TOKEN = token()


def api(path: str):
    req = urllib.request.Request(
        f"https://api.github.com/{path}",
        headers={"Authorization": f"Bearer {TOKEN}", "Accept": "application/vnd.github+json",
                 "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "k8s-security-status"},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise


def fetch(repo: str) -> dict:
    info = api(f"repos/{repo}")
    if info is None:
        return {"repo": repo, "missing": True}
    full = info["full_name"]
    commits = api(f"repos/{full}/commits?per_page=1&sha={info['default_branch']}") or []
    last_commit = commits[0]["commit"]["committer"]["date"][:10] if commits else info["pushed_at"][:10]
    rel = api(f"repos/{full}/releases/latest")
    if rel is None:  # no stable release; take the newest one of any kind (pre-releases)
        rels = api(f"repos/{full}/releases?per_page=1") or []
        rel = rels[0] if rels else None
    release = f"{rel['tag_name']} ({rel['published_at'][:10]})" if rel and rel.get("published_at") else "none"
    return {"repo": repo, "full": full, "archived": info["archived"], "stars": info["stargazers_count"],
            "last_commit": last_commit, "release": release}


def status_for(d: dict, recorded: str) -> str:
    if d["archived"]:
        return "archived"
    if recorded == "deprecated":
        return "deprecated"
    age = (TODAY - dt.date.fromisoformat(d["last_commit"])).days
    return "active" if age <= ACTIVE_DAYS else "slow" if age <= SLOW_DAYS else "stale"


def stars(n: int) -> str:
    return f"{n / 1000:.1f}k".replace(".0k", "k") if n >= 1000 else str(n)


def split_row(line: str) -> list[str]:
    return [c.strip() for c in CELL_SPLIT.split(line.strip())[1:-1]]


def join_row(cells: list[str]) -> str:
    return "| " + " | ".join(cells) + " |"


def main() -> int:
    dry = "--dry-run" in sys.argv
    lines = README.read_text().splitlines()

    repos = sorted({m.group(1) for l in lines if l.startswith("| ") and (m := LINK.search(split_row(l)[0] if split_row(l) else ""))})
    with ThreadPoolExecutor(max_workers=8) as pool:
        data = {d["repo"]: d for d in pool.map(fetch, repos)}

    out, header, changes, attention = [], None, [], []
    for line in lines:
        if not line.startswith("|"):
            header = None if not line.strip() else header
            out.append(line)
            continue
        cells = split_row(line)
        if cells and cells[0] == "Tool" and "What it does" in cells:
            header = cells
            out.append(join_row(COLUMNS))
            continue
        if header is None:
            out.append(line)
            continue
        if set("".join(cells)) <= set("-: "):
            out.append("|" + "---|" * len(COLUMNS))
            continue
        row = dict(zip(header, cells))
        for col in COLUMNS:
            row.setdefault(col, "")
        name = re.sub(r"[*~⭐\[\]]|\(http[^)]*\)", "", row["Tool"]).strip()
        m = LINK.search(row["Tool"])
        if not m:
            row["Last release"] = row["Last release"] or "n/a"
            row["Last commit"] = row["Last commit"] or "n/a"
            row["Stars"] = row["Stars"] or "n/a"
        elif data[m.group(1)].get("missing"):
            attention.append(f"{name}: github.com/{m.group(1)} not found (deleted or private?)")
        else:
            d = data[m.group(1)]
            if d["full"].lower() != m.group(1).lower():
                row["Tool"] = row["Tool"].replace(f"github.com/{m.group(1)})", f"github.com/{d['full']})")
                changes.append(f"{name}: repo moved {m.group(1)} -> {d['full']} (link updated)")
            new = status_for(d, row["Status"])
            if new != row["Status"]:
                changes.append(f"{name}: status {row['Status'] or '(none)'} -> {new}")
                if new == "archived" and "~~" not in row["Tool"]:
                    attention.append(f"{name}: now {new} but not struck through; pick a successor for Notes")
            row["Status"], row["Last release"], row["Last commit"], row["Stars"] = (
                new, d["release"], d["last_commit"], stars(d["stars"]))
        out.append(join_row([row[c] for c in COLUMNS]))

    text = "\n".join(out) + "\n"
    text = re.sub(r"last checked \*\*\d{4}-\d{2}-\d{2}\*\*", f"last checked **{TODAY}**", text)

    print(f"Checked {len(repos)} repos.")
    for c in changes:
        print("  changed:   " + c)
    for a in attention:
        print("  attention: " + a)
        if IN_ACTIONS:
            print(f"::warning title=Tool status::{a}")
    if not changes and not attention:
        print("  No status changes.")
    if not dry:
        README.write_text(text)
        print(f"Wrote {README.name}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
