"""Create or update one GitHub issue per task in data/tasks.json (optional).

Use this only if the team also wants tasks visible as GitHub issues (for
example to link PRs with "Closes #12"). The live tracker stays the source of
truth for status and comments; this script copies the plan across one way.

    set GITHUB_TOKEN=<fine-grained token with Issues: read/write on the repo>
    python scripts/sync_github_issues.py --repo Ruthravarshan/cip-project-tracker --dry-run
    python scripts/sync_github_issues.py --repo Ruthravarshan/cip-project-tracker

Labels created: stage:S0..S6, repo:Frontend|Backend|MCP, owner:<name>,
status:<status>. Issues are matched by the task ID at the start of the title,
so re-running updates instead of duplicating. Done tasks are closed.
Needs: pip install httpx
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path

import httpx

ROOT = Path(__file__).resolve().parents[1]
API = "https://api.github.com"
COLORS = {"stage": "0b6e78", "repo": "2255c4", "owner": "6f7881", "status": "a35d00"}


def client(token: str) -> httpx.Client:
    return httpx.Client(base_url=API, timeout=30, headers={
        "Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "cip-project-tracker-sync"})


def paged(c: httpx.Client, url: str, **params):
    params.setdefault("per_page", 100)
    while url:
        r = c.get(url, params=params)
        r.raise_for_status()
        yield from r.json()
        url, params = r.links.get("next", {}).get("url"), {}


def ensure_labels(c, repo, names, dry):
    have = {l["name"] for l in paged(c, f"/repos/{repo}/labels")}
    for n in sorted(names - have):
        print("label +", n)
        if not dry:
            c.post(f"/repos/{repo}/labels", json={"name": n, "color": COLORS[n.split(":")[0]]}).raise_for_status()


def body(t: dict) -> str:
    rows = [("Stage", t["stage"]), ("Repo", t["repo"]), ("Owner", t.get("owner") or "Unassigned"), ("Reviewer", t.get("reviewer") or ""),
            ("Points", t.get("points")), ("Planned", f'{t.get("start")} → {t.get("end")}'), ("Depends on", t.get("depends") or "—"),
            ("Deliverable", t.get("deliverable") or "—")]
    table = "\n".join(f"| {k} | {v} |" for k, v in rows)
    return f"| Field | Value |\n|---|---|\n{table}\n\n_Synced from `data/tasks.json`. Update status and comments in the live tracker._\n"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True, help="owner/name")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        print("Set GITHUB_TOKEN first.", file=sys.stderr)
        return 2
    tasks = json.loads((ROOT / "data" / "tasks.json").read_text(encoding="utf-8"))["tasks"]
    with client(token) as c:
        labels = set()
        for t in tasks:
            labels |= {f'stage:{t["stage"]}', f'repo:{t["repo"]}', f'status:{t.get("status") or "Not started"}'}
            if t.get("owner"):
                labels.add(f'owner:{t["owner"]}')
        ensure_labels(c, a.repo, labels, a.dry_run)
        existing = {}
        for i in paged(c, f"/repos/{a.repo}/issues", state="all"):
            if "pull_request" not in i:
                existing[i["title"].split(":")[0].strip()] = i
        for t in tasks:
            want = {"title": f'{t["id"]}: {t["task"]}', "body": body(t),
                    "labels": sorted(l for l in [f'stage:{t["stage"]}', f'repo:{t["repo"]}', f'status:{t.get("status") or "Not started"}',
                                                 f'owner:{t["owner"]}' if t.get("owner") else None] if l),
                    "state": "closed" if t.get("status") == "Done" else "open"}
            cur = existing.get(t["id"])
            if cur is None:
                print("create", t["id"])
                if not a.dry_run:
                    r = c.post(f"/repos/{a.repo}/issues", json={k: want[k] for k in ("title", "body", "labels")})
                    r.raise_for_status()
                    if want["state"] == "closed":
                        c.patch(f'/repos/{a.repo}/issues/{r.json()["number"]}', json={"state": "closed"}).raise_for_status()
            else:
                same = cur["title"] == want["title"] and cur["state"] == want["state"] and sorted(l["name"] for l in cur["labels"]) == want["labels"]
                if same:
                    continue
                print("update", t["id"], "#", cur["number"])
                if not a.dry_run:
                    c.patch(f'/repos/{a.repo}/issues/{cur["number"]}', json=want).raise_for_status()
            time.sleep(0.4)  # stay well under GitHub's secondary rate limits
    return 0


if __name__ == "__main__":
    sys.exit(main())
