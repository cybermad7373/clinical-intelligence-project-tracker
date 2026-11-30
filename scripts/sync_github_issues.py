"""Two-way sync between data/tasks.json and GitHub Issues.

Usage:
    set GITHUB_TOKEN=<token with issues:write>
    python scripts/sync_github_issues.py --repo cybermad7373/clinical-intelligence-project-tracker --mode push
    python scripts/sync_github_issues.py --repo cybermad7373/clinical-intelligence-project-tracker --mode pull
    python scripts/sync_github_issues.py --repo cybermad7373/clinical-intelligence-project-tracker --from-issue 12

Labels managed: stage:S0..S6, repo:Frontend|Backend|MCP|Docs|Ops, owner:<name>, status:<status>.
Issues are matched by task ID at the start of the title ("FE-0.1: ...").
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from datetime import date, datetime, timezone
from pathlib import Path

import httpx

ROOT = Path(__file__).resolve().parents[1]
API = "https://api.github.com"
COLORS = {"stage": "0b6e78", "repo": "2255c4", "owner": "6f7881", "status": "a35d00"}
STATUSES = {"Not started", "In progress", "Blocked", "Done"}


def client(token: str) -> httpx.Client:
    return httpx.Client(
        base_url=API,
        timeout=30,
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "cip-project-tracker-sync",
        },
    )


def paged(c: httpx.Client, url: str, **params):
    params.setdefault("per_page", 100)
    while url:
        r = c.get(url, params=params)
        r.raise_for_status()
        yield from r.json()
        url, params = r.links.get("next", {}).get("url"), {}


def ensure_labels(c: httpx.Client, repo: str, names: set[str], dry: bool) -> None:
    have = {l["name"] for l in paged(c, f"/repos/{repo}/labels")}
    for n in sorted(names - have):
        print("label +", n)
        if not dry:
            prefix = n.split(":")[0]
            c.post(f"/repos/{repo}/labels", json={"name": n, "color": COLORS.get(prefix, "6f7881")}).raise_for_status()


def issue_body(t: dict) -> str:
    pct = 100 if t.get("status") == "Done" else (t.get("pct") or 0)
    rows = [
        ("Stage", t["stage"]),
        ("Repo", t["repo"]),
        ("Owner", t.get("owner") or "Unassigned"),
        ("Reviewer", t.get("reviewer") or "—"),
        ("Points", t.get("points") or 0),
        ("Status", f'{t.get("status") or "Not started"} ({pct}%)'),
        ("Planned", f'{t.get("start") or "—"} → {t.get("end") or "—"}'),
        ("Actual end", t.get("actual_end") or "—"),
        ("Depends on", t.get("depends") or "—"),
        ("Deliverable", t.get("deliverable") or "—"),
        ("Notes", t.get("notes") or "—"),
    ]
    table = "\n".join(f"| {k} | {v} |" for k, v in rows)
    return (
        f"| Field | Value |\n|---|---|\n{table}\n\n"
        f"_Synced with `data/tasks.json` and `exports/CIP_Project_Tracker.xlsx`. "
        f"Closing this issue marks the task **Done**; updating `status:*` or `owner:*` labels syncs back automatically._\n"
    )


def push_tasks(c: httpx.Client, repo: str, tasks: list[dict], dry: bool) -> None:
    labels: set[str] = set()
    for t in tasks:
        labels |= {f'stage:{t["stage"]}', f'repo:{t["repo"]}', f'status:{t.get("status") or "Not started"}'}
        if t.get("owner"):
            labels.add(f'owner:{t["owner"]}')
    ensure_labels(c, repo, labels, dry)

    existing = {}
    for i in paged(c, f"/repos/{repo}/issues", state="all"):
        if "pull_request" not in i:
            existing[i["title"].split(":")[0].strip()] = i

    for t in tasks:
        want = {
            "title": f'{t["id"]}: {t["task"]}',
            "body": issue_body(t),
            "labels": sorted(
                l for l in [
                    f'stage:{t["stage"]}',
                    f'repo:{t["repo"]}',
                    f'status:{t.get("status") or "Not started"}',
                    f'owner:{t["owner"]}' if t.get("owner") else None,
                ] if l
            ),
            "state": "closed" if t.get("status") == "Done" else "open",
        }
        cur = existing.get(t["id"])
        if cur is None:
            print("create", t["id"])
            if not dry:
                r = c.post(f"/repos/{repo}/issues", json={k: want[k] for k in ("title", "body", "labels")})
                r.raise_for_status()
                if want["state"] == "closed":
                    c.patch(f'/repos/{repo}/issues/{r.json()["number"]}', json={"state": "closed"}).raise_for_status()
        else:
            same = (
                cur["title"] == want["title"]
                and (cur.get("body") or "") == want["body"]
                and cur["state"] == want["state"]
                and sorted(l["name"] for l in cur["labels"]) == want["labels"]
            )
            if same:
                continue
            print("update", t["id"], "#", cur["number"])
            if not dry:
                c.patch(f'/repos/{repo}/issues/{cur["number"]}', json=want).raise_for_status()
        time.sleep(0.35)


def apply_issue_to_task(issue: dict, by_id: dict[str, dict]) -> bool:
    if "pull_request" in issue:
        return False
    tid = issue["title"].split(":")[0].strip()
    t = by_id.get(tid)
    if not t:
        return False

    changed = False
    label_names = [l["name"] for l in issue.get("labels", [])]
    label_status = next((l.split(":", 1)[1] for l in label_names if l.startswith("status:")), None)
    label_owner = next((l.split(":", 1)[1] for l in label_names if l.startswith("owner:")), None)

    new_status = t.get("status") or "Not started"
    if issue.get("state") == "closed":
        new_status = "Done"
    elif label_status in STATUSES and label_status != "Done":
        new_status = label_status
    elif issue.get("state") == "open" and new_status == "Done":
        new_status = "In progress"

    if new_status != t.get("status"):
        t["status"] = new_status
        changed = True
        if new_status == "Done":
            t["pct"] = 100
            closed_at = (issue.get("closed_at") or "")[:10]
            t["actual_end"] = t.get("actual_end") or closed_at or date.today().isoformat()
        elif new_status == "Not started":
            t["pct"] = 0

    if label_owner is not None and label_owner != (t.get("owner") or ""):
        t["owner"] = label_owner
        changed = True

    if changed:
        t["updated_at"] = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
        t["updated_by_name"] = "GitHub Issue sync"
    return changed


def pull_issues(c: httpx.Client, repo: str, tasks: list[dict], issue_number: int | None, dry: bool) -> int:
    by_id = {t["id"]: t for t in tasks}
    updates = 0
    if issue_number is not None:
        r = c.get(f"/repos/{repo}/issues/{issue_number}")
        r.raise_for_status()
        if apply_issue_to_task(r.json(), by_id):
            updates += 1
    else:
        for i in paged(c, f"/repos/{repo}/issues", state="all"):
            if apply_issue_to_task(i, by_id):
                updates += 1

    if updates and not dry:
        (ROOT / "data" / "tasks.json").write_text(json.dumps({"tasks": tasks}, indent=1) + "\n", encoding="utf-8")
    print(f"{'[dry-run] ' if dry else ''}pulled {updates} task update(s) from GitHub Issues")
    return updates


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True, help="owner/name")
    ap.add_argument("--mode", choices=["push", "pull"], default="push")
    ap.add_argument("--from-issue", type=int, default=None, help="Sync a single issue number back into tasks.json")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        print("Set GITHUB_TOKEN first.", file=sys.stderr)
        return 2

    tasks = json.loads((ROOT / "data" / "tasks.json").read_text(encoding="utf-8"))["tasks"]
    with client(token) as c:
        if a.from_issue is not None or a.mode == "pull":
            pull_issues(c, a.repo, tasks, a.from_issue, a.dry_run)
        else:
            push_tasks(c, a.repo, tasks, a.dry_run)
    return 0


if __name__ == "__main__":
    sys.exit(main())
