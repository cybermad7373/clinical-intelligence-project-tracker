"""Generate the live README.md dashboard and detailed wiki/*.md pages from data/*.json.

Usage:
    python scripts/build_docs.py
"""
from __future__ import annotations

import json
import sys
from datetime import date, datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO_SLUG = "cybermad7373/clinical-intelligence-project-tracker"
REPO_URL = f"https://github.com/{REPO_SLUG}"
PAGES_URL = "https://cybermad7373.github.io/clinical-intelligence-project-tracker/"
PEOPLE = ["Ruthravarshan", "Gopikasri", "Dharshini"]


def load(name: str, default=None):
    p = ROOT / "data" / name
    if not p.exists():
        return default if default is not None else {}
    return json.loads(p.read_text(encoding="utf-8"))


def completion(t: dict) -> float:
    st = t.get("status") or "Not started"
    if st == "Done":
        return 1.0
    if st in ("In progress", "Blocked"):
        return min(1.0, max(0.0, float(t.get("pct") or 0) / 100.0))
    return 0.0


def bar(pct: float, width: int = 12) -> str:
    filled = round((pct / 100.0) * width)
    filled = max(0, min(width, filled))
    return "█" * filled + "░" * (width - filled)


def status_badge(st: str) -> str:
    return {
        "Done": "🟢 Done",
        "In progress": "🔵 In progress",
        "Blocked": "🔴 Blocked",
        "Not started": "⚪ Not started",
    }.get(st, st)


def esc_cell(val) -> str:
    s = str(val or "").replace("\n", " ").replace("|", "\\|").strip()
    return s if s else "—"


def fmt_pts(v: float) -> str:
    return str(int(v)) if float(v).is_integer() else f"{v:.1f}"


def compute_metrics(tasks: list[dict], stages: list[dict], today_iso: str) -> dict:
    total_pts = sum(float(t.get("points") or 0) for t in tasks)
    earned_pts = sum(float(t.get("points") or 0) * completion(t) for t in tasks)
    overall_pct = round((earned_pts / total_pts) * 100) if total_pts else 0

    done = [t for t in tasks if t.get("status") == "Done"]
    ip = [t for t in tasks if t.get("status") == "In progress"]
    blocked = [t for t in tasks if t.get("status") == "Blocked"]
    not_started = [t for t in tasks if (t.get("status") or "Not started") == "Not started"]
    overdue = [t for t in tasks if t.get("status") != "Done" and t.get("end") and t["end"] < today_iso]

    current_stage = next((s for s in stages if (s.get("end") or "") >= today_iso), stages[-1] if stages else {})

    by_person = []
    for p in PEOPLE:
        ptasks = [t for t in tasks if t.get("owner") == p]
        p_pts = sum(float(t.get("points") or 0) for t in ptasks)
        p_earned = sum(float(t.get("points") or 0) * completion(t) for t in ptasks)
        p_pct = round((p_earned / p_pts) * 100) if p_pts else 0
        by_person.append({
            "name": p,
            "tasks": len(ptasks),
            "done": sum(1 for t in ptasks if t.get("status") == "Done"),
            "ip": sum(1 for t in ptasks if t.get("status") == "In progress"),
            "blocked": sum(1 for t in ptasks if t.get("status") == "Blocked"),
            "pts": p_pts,
            "earned": p_earned,
            "pct": p_pct,
        })

    by_stage = []
    for s in stages:
        stasks = [t for t in tasks if t.get("stage") == s["id"]]
        s_pts = sum(float(t.get("points") or 0) for t in stasks)
        s_earned = sum(float(t.get("points") or 0) * completion(t) for t in stasks)
        s_pct = round((s_earned / s_pts) * 100) if s_pts else 0
        by_stage.append({
            **s,
            "tasks": len(stasks),
            "done": sum(1 for t in stasks if t.get("status") == "Done"),
            "blocked": sum(1 for t in stasks if t.get("status") == "Blocked"),
            "pts": s_pts,
            "earned": s_earned,
            "pct": s_pct,
        })

    return {
        "total_tasks": len(tasks),
        "total_pts": total_pts,
        "earned_pts": earned_pts,
        "overall_pct": overall_pct,
        "done": done,
        "ip": ip,
        "blocked": blocked,
        "not_started": not_started,
        "overdue": overdue,
        "current_stage": current_stage,
        "by_person": by_person,
        "by_stage": by_stage,
    }


def render_dashboard_block(m: dict, risks: list[dict], comments: list[dict], today_iso: str, now_utc: str) -> str:
    cur = m["current_stage"]
    cur_line = (
        f"**Active Stage:** `{cur['id']}` — {cur['name']} (`{cur['start']}` → `{cur['end']}`) · Gate: _{cur.get('gate_status', 'Open')}_"
        if cur else ""
    )

    lines = [
        f"> **Last synced:** `{now_utc}` (as of `{today_iso}`) · {cur_line}",
        "",
        "### Overall Progress",
        "",
        "| Overall % | Points Earned | Tasks Done | In Progress | Blocked | Overdue |",
        "| :---: | :---: | :---: | :---: | :---: | :---: |",
        f"| **{m['overall_pct']}%** `{bar(m['overall_pct'], 14)}` | **{m['earned_pts']:.1f} / {fmt_pts(m['total_pts'])}** | **{len(m['done'])} / {m['total_tasks']}** | {len(m['ip'])} | {len(m['blocked'])} | {len(m['overdue'])} |",
        "",
        "### Progress by Team Member",
        "",
        "| Owner | Progress | % | Points (Earned / Total) | Done | In Progress | Blocked |",
        "| :--- | :--- | :---: | :---: | :---: | :---: | :---: |",
    ]
    for p in m["by_person"]:
        lines.append(
            f"| **{p['name']}** | `{bar(p['pct'])}` | {p['pct']}% | {p['earned']:.1f} / {fmt_pts(p['pts'])} | {p['done']} / {p['tasks']} | {p['ip']} | {p['blocked']} |"
        )

    lines += [
        "",
        "### Delivery Stages (`S0`–`S6`)",
        "",
        "| Stage | Name | Dates | Progress | % | Points | Done / Tasks | Gate Status |",
        "| :---: | :--- | :--- | :--- | :---: | :---: | :---: | :---: |",
    ]
    for s in m["by_stage"]:
        lines.append(
            f"| **{s['id']}** | [{s['name']}](wiki/Stages-and-Exit-Gates.md#{s['id'].lower()}) | `{s['start']}` → `{s['end']}` | `{bar(s['pct'], 10)}` | {s['pct']}% | {s['earned']:.1f} / {fmt_pts(s['pts'])} | {s['done']} / {s['tasks']} | {s.get('gate_status', 'Open')} |"
        )

    attention = m["blocked"] + [t for t in m["overdue"] if t.get("status") != "Blocked"]
    lines += ["", "### Needs Attention (Blocked / Overdue)", ""]
    if attention:
        lines += [
            "| ID | Stage | Task | Owner | Status | Due | Notes |",
            "| :--- | :---: | :--- | :--- | :--- | :---: | :--- |",
        ]
        for t in attention[:15]:
            lines.append(
                f"| `{t['id']}` | {t['stage']} | {esc_cell(t['task'])} | {esc_cell(t.get('owner') or 'Unassigned')} | {status_badge(t.get('status'))} | `{t.get('end') or '—'}` | {esc_cell(t.get('notes'))} |"
            )
    else:
        lines.append("_Nothing is currently blocked or overdue._")

    open_risks = [r for r in risks if r.get("status") not in ("Closed", "Mitigated")]
    lines += ["", f"### Open Decisions & Risks ({len(open_risks)} open / {len(risks)} total)", ""]
    if open_risks:
        lines += [
            "| # | Type | Item | Blocks | Owner | Needed By | Status |",
            "| :---: | :---: | :--- | :--- | :--- | :---: | :---: |",
        ]
        for r in open_risks:
            lines.append(
                f"| **{r['id']}** | {r['type']} | {esc_cell(r['item'])} | {esc_cell(r['blocks'])} | {esc_cell(r['owner'])} | `{r.get('needed_by') or '—'}` | {r['status']} |"
            )
    else:
        lines.append("_All tracked decisions and risks are closed/mitigated._")

    if comments:
        lines += ["", "### Recent Activity", ""]
        for c in comments[:8]:
            who = c.get("by_name") or "Team"
            when = (c.get("at") or "")[:16].replace("T", " ")
            lines.append(f"- `{when}` **{who}** on `{c.get('task')}`: {esc_cell(c.get('text'))}")

    return "\n".join(lines)


def write_readme(dashboard_md: str) -> None:
    content = f"""# Clinical Intelligence Platform — Project Tracker

> **Single source of truth for CIP delivery, tasks, Excel sync, and documentation.**  
> Maintained in GitHub (`data/*.json` ↔ `exports/CIP_Project_Tracker.xlsx` ↔ Web UI ↔ GitHub Issues ↔ Wiki) — no ADO or Jira required.

| Resource | Link |
| :--- | :--- |
| **Live Web Tracker UI** | [Open CIP Tracker (GitHub Pages)]({PAGES_URL}) |
| **Team Guide (Interactive Docs)** | [Open Team Guide]({PAGES_URL}docs/team-guide/) |
| **Excel Workbook (Two-Way Synced)** | [exports/CIP_Project_Tracker.xlsx](exports/CIP_Project_Tracker.xlsx) |
| **Detailed Project Wiki** | [wiki/Home.md](wiki/Home.md) · [GitHub Wiki Tab]({REPO_URL}/wiki) |
| **All Platform Documentation** | [docs/README.md](docs/README.md) · [BRD](docs/BRD.md) · [TRD](docs/TRD.md) · [Architecture](docs/ARCHITECTURE.md) |

---

## Live Project Dashboard

<!-- DASHBOARD:START -->
{dashboard_md}
<!-- DASHBOARD:END -->

---

## How Everything Stays in Sync

```text
  Web UI (GitHub Pages + PAT) ──┐
                                ├──▶ data/tasks.json ──(GitHub Action)──▶ exports/CIP_Project_Tracker.xlsx
  GitHub Issues (optional) ─────┘          ▲     │                                  │
                                           │     └──────(GitHub Action)──▶ README.md Dashboard & wiki/*.md
                                           └────────────(import_xlsx.py)────────────┘
```

1. **Edit in Excel ([exports/CIP_Project_Tracker.xlsx](exports/CIP_Project_Tracker.xlsx)):** Pull `main`, edit the yellow cells on `Tasks` / `Stages` / `Risks & Decisions`, save, and push to `main`. GitHub Actions runs `scripts/import_xlsx.py` → updates `data/*.json` → recalculates Excel formulas → updates this `README.md` dashboard, `wiki/`, and the live Web UI.
2. **Edit in the Web UI ([GitHub Pages]({PAGES_URL})):** Click **GitHub Sync** in the top bar once to connect your repo-scoped GitHub PAT (saved only in your browser). Edits commit straight to `data/tasks.json` and `data/comments.json`, automatically rebuilding Excel, `README.md`, and `wiki/`.
3. **Edit in GitHub Issues:** Issues labeled/closed in GitHub automatically sync back to `data/tasks.json`, Excel, and the dashboard.

---

## Repository Structure

```text
clinical-intelligence-project-tracker/
├── index.html                          # Live tracker web app (GitHub Pages + direct GitHub API sync)
├── README.md                           # Auto-updated project dashboard (this file)
├── data/
│   ├── tasks.json                      # Canonical 68-task plan (216 points, S0–S6)
│   ├── stages.json                     # Stage dates, goals, exit gates & sign-off status
│   ├── risks.json                      # Decisions (Q7–Q10, IDP) & Risks (R1–R6)
│   └── comments.json                   # Persistent task comments & status change history
├── exports/
│   └── CIP_Project_Tracker.xlsx        # Two-way synced Excel workbook with Dashboard formulas
├── wiki/                               # Detailed markdown Wiki pages (auto-synced from data/*.json)
├── docs/                               # Full CIP documentation (BRD, TRD, Architecture, MCP specs, Team Guide)
├── scripts/
│   ├── build_xlsx.py                   # data/*.json -> exports/CIP_Project_Tracker.xlsx
│   ├── import_xlsx.py                  # exports/CIP_Project_Tracker.xlsx -> data/*.json
│   ├── build_docs.py                   # data/*.json -> README.md dashboard + wiki/*.md
│   └── sync_github_issues.py           # Two-way sync between data/tasks.json and GitHub Issues
└── .github/
    ├── workflows/                      # sync-tracker.yml, sync-issues.yml, deploy-pages.yml
    ├── ISSUE_TEMPLATE/task.yml
    └── pull_request_template.md
```

## Quick Local Commands

```bash
pip install openpyxl httpx

# After editing Excel locally -> update JSON, README, and Wiki:
python scripts/import_xlsx.py
python scripts/build_xlsx.py
python scripts/build_docs.py

# Serve the Web UI locally:
python -m http.server 8000
```
"""
    (ROOT / "README.md").write_text(content, encoding="utf-8")


def write_wiki(tasks: list[dict], stages: list[dict], risks: list[dict], comments: list[dict], m: dict, dashboard_md: str, today_iso: str, now_utc: str) -> None:
    wiki_dir = ROOT / "wiki"
    wiki_dir.mkdir(parents=True, exist_ok=True)

    # _Sidebar.md
    (wiki_dir / "_Sidebar.md").write_text(f"""### CIP Project Wiki

- [Home & Live Dashboard](Home)
- [Stages & Exit Gates (S0–S6)](Stages-and-Exit-Gates)
- [Full Task Backlog](Task-Backlog)
- [Team Ownership & Workflow](Team-Ownership-and-Workflow)
- [Risks & Decisions](Risks-and-Decisions)
- [Excel & GitHub Sync Guide](Excel-and-GitHub-Sync-Guide)
- [Architecture & Docs Index](Architecture-and-Docs-Index)

---
**Quick Links**
- [Live Web Tracker]({PAGES_URL})
- [Team Guide]({PAGES_URL}docs/team-guide/)
- [GitHub Repo]({REPO_URL})
- [Excel Workbook]({REPO_URL}/blob/main/exports/CIP_Project_Tracker.xlsx)
""", encoding="utf-8")

    # Home.md
    (wiki_dir / "Home.md").write_text(f"""# Clinical Intelligence Platform — Project Wiki

Welcome to the central engineering and delivery wiki for **CIP (Clinical Intelligence Platform)**.  
This repository replaces ADO / Jira by keeping **GitHub Issues**, the **Web Tracker UI**, **Excel (`exports/CIP_Project_Tracker.xlsx`)**, **Wiki**, and **Platform Documentation (`docs/`)** synchronized in one place.

{dashboard_md}

---

## Detailed Wiki Pages

| Page | What's Inside |
| :--- | :--- |
| **[Stages & Exit Gates](Stages-and-Exit-Gates)** | Stage-by-stage schedule (`S0`–`S6`), goals, exit criteria, gate sign-off status, and task breakdown |
| **[Full Task Backlog](Task-Backlog)** | Complete {m['total_tasks']}-task ({fmt_pts(m['total_pts'])}-point) delivery backlog grouped by stage |
| **[Team Ownership & Workflow](Team-Ownership-and-Workflow)** | Per-person task queues (`Ruthravarshan`, `Gopikasri`, `Dharshini`), Definition of Done, branching & PR rules |
| **[Risks & Decisions](Risks-and-Decisions)** | Open architectural/IT decisions (`Q7`–`Q10`, `IDP`) and project risks (`R1`–`R6`) with mitigations |
| **[Excel & GitHub Sync Guide](Excel-and-GitHub-Sync-Guide)** | Exact SOP for updating tasks via Excel, Web UI, or GitHub Issues without conflicts |
| **[Architecture & Docs Index](Architecture-and-Docs-Index)** | Map to BRD, TRD, Architecture, 16 MCP Server Specs (`s01`–`s16`), Deployment, and Team Guide |
""", encoding="utf-8")

    # Stages-and-Exit-Gates.md
    st_lines = [
        "# Stages & Exit Gates (`S0`–`S6`)",
        "",
        f"> Generated `{now_utc}` from `data/stages.json` and `data/tasks.json`.",
        "",
        "| Stage | Name | Window | Progress | Points | Tasks Done | Gate Status | Sign-off |",
        "| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: |",
    ]
    for s in m["by_stage"]:
        st_lines.append(
            f"| **{s['id']}** | {s['name']} | `{s['start']}` → `{s['end']}` | `{bar(s['pct'], 10)}` {s['pct']}% | {s['earned']:.1f} / {fmt_pts(s['pts'])} | {s['done']} / {s['tasks']} | {s.get('gate_status', 'Open')} | `{s.get('signoff_date') or '—'}` |"
        )
    for s in m["by_stage"]:
        stasks = [t for t in tasks if t.get("stage") == s["id"]]
        st_lines += [
            "",
            f"## {s['id']} — {s['name']}",
            "",
            f"- **Window:** `{s['start']}` to `{s['end']}`",
            f"- **Goal:** {s['goal']}",
            f"- **Exit Gate:** {s['gate']}",
            f"- **Gate Status:** `{s.get('gate_status', 'Open')}`" + (f" (signed off `{s['signoff_date']}`)" if s.get("signoff_date") else ""),
            f"- **Progress:** **{s['pct']}%** ({s['earned']:.1f} / {fmt_pts(s['pts'])} pts · {s['done']} / {s['tasks']} tasks done)",
            "",
            "| ID | Repo | Task | Owner | Reviewer | Pts | Due | Status | % | Deliverable |",
            "| :--- | :---: | :--- | :--- | :--- | :---: | :---: | :--- | :---: | :--- |",
        ]
        for t in stasks:
            st_lines.append(
                f"| `{t['id']}` | {t['repo']} | {esc_cell(t['task'])} | {esc_cell(t.get('owner') or 'Unassigned')} | {esc_cell(t.get('reviewer'))} | {t.get('points', 0)} | `{t.get('end') or '—'}` | {status_badge(t.get('status'))} | {100 if t.get('status') == 'Done' else (t.get('pct') or 0)}% | {esc_cell(t.get('deliverable'))} |"
            )
    (wiki_dir / "Stages-and-Exit-Gates.md").write_text("\n".join(st_lines) + "\n", encoding="utf-8")

    # Task-Backlog.md
    tb_lines = [
        "# Full Task Backlog",
        "",
        f"> Total: **{m['total_tasks']} tasks** · **{fmt_pts(m['total_pts'])} points** · **{m['overall_pct']}% complete** (updated `{now_utc}`)",
        "",
    ]
    for s in m["by_stage"]:
        stasks = [t for t in tasks if t.get("stage") == s["id"]]
        tb_lines += [
            f"## {s['id']} · {s['name']} (`{s['start']}` → `{s['end']}`)",
            "",
            "| ID | Task | Repo | Owner | Reviewer | Pts | Planned | Status | % | Actual End | Depends On | Deliverable | Notes |",
            "| :--- | :--- | :---: | :--- | :--- | :---: | :--- | :--- | :---: | :---: | :--- | :--- | :--- |",
        ]
        for t in stasks:
            pct_val = 100 if t.get("status") == "Done" else (t.get("pct") or 0)
            tb_lines.append(
                f"| `{t['id']}` | {esc_cell(t['task'])} | {t['repo']} | {esc_cell(t.get('owner') or 'Unassigned')} | {esc_cell(t.get('reviewer'))} | {t.get('points', 0)} | `{t.get('start') or '—'}` → `{t.get('end') or '—'}` | {status_badge(t.get('status'))} | {pct_val}% | `{t.get('actual_end') or '—'}` | {esc_cell(t.get('depends'))} | {esc_cell(t.get('deliverable'))} | {esc_cell(t.get('notes'))} |"
            )
        tb_lines.append("")
    (wiki_dir / "Task-Backlog.md").write_text("\n".join(tb_lines), encoding="utf-8")

    # Team-Ownership-and-Workflow.md
    tm_lines = [
        "# Team Ownership & Ways of Working",
        "",
        "## Rules of Engagement",
        "",
        "1. **Definition of Done:** Merged to `dev` with tests passing and the deliverable demonstrable.",
        "2. **Blocked Rule:** Set status to `Blocked` the same day a blocker appears and state the reason + owner in `Notes` / comments.",
        "3. **Scoring Formula:** `Overall % = Σ(points × completion) ÷ Σ(points)`. `Done` = 100%, `Not started` = 0%, `In progress` / `Blocked` = `% complete`.",
        "4. **3-Repo Boundaries:** Frontend never holds secrets or calls clinical APIs; Backend is the sole LLM/MCP/audit/DB orchestrator; MCP servers never call LLMs or persist tenant data.",
        "5. **Profile P0 (Free-Only):** Only free services and public/synthetic data until InfoSec sign-off (`Q9`) and LLM route approval (`Q10`).",
        "",
        "## Workload Summary",
        "",
        "| Team Member | Primary Focus | Tasks | Points | Earned | % Complete |",
        "| :--- | :--- | :---: | :---: | :---: | :---: |",
    ]
    focus_map = {
        "Ruthravarshan": "Frontend (`React 18 + Vite`), UI kits, E2E/a11y, Cloudflare Pages, cross-reviews",
        "Gopikasri": "MCP Servers (`s01–s16`), `shared/http_client`, `cip-contracts`, PubMed/Trials/Drug tools",
        "Dharshini": "Backend (`FastAPI`), SSE streaming, LLM planner, Citation lock, OIDC, Render deploy",
    }
    for p in m["by_person"]:
        tm_lines.append(
            f"| **{p['name']}** | {focus_map.get(p['name'], '')} | {p['tasks']} | {fmt_pts(p['pts'])} | {p['earned']:.1f} | {p['pct']}% |"
        )
    for p in m["by_person"]:
        ptasks = [t for t in tasks if t.get("owner") == p["name"]]
        tm_lines += [
            "",
            f"## {p['name']} ({p['done']} / {p['tasks']} done · {p['pct']}%)",
            "",
            "| ID | Stage | Repo | Task | Pts | Due | Status | % | Deliverable |",
            "| :--- | :---: | :---: | :--- | :---: | :---: | :--- | :---: | :--- |",
        ]
        for t in ptasks:
            pct_val = 100 if t.get("status") == "Done" else (t.get("pct") or 0)
            tm_lines.append(
                f"| `{t['id']}` | {t['stage']} | {t['repo']} | {esc_cell(t['task'])} | {t.get('points', 0)} | `{t.get('end') or '—'}` | {status_badge(t.get('status'))} | {pct_val}% | {esc_cell(t.get('deliverable'))} |"
            )
    (wiki_dir / "Team-Ownership-and-Workflow.md").write_text("\n".join(tm_lines) + "\n", encoding="utf-8")

    # Risks-and-Decisions.md
    rk_lines = [
        "# Risks & Decisions Register",
        "",
        f"> Last updated `{now_utc}` from `data/risks.json`.",
        "",
        "## Decisions (`Q7`–`Q10`, `IDP`)",
        "",
        "| ID | Decision Item | Blocks | Owner | Needed By | Status | Notes |",
        "| :---: | :--- | :--- | :--- | :---: | :---: | :--- |",
    ]
    for r in risks:
        if r.get("type") == "Decision":
            rk_lines.append(
                f"| **{r['id']}** | {esc_cell(r['item'])} | {esc_cell(r['blocks'])} | {esc_cell(r['owner'])} | `{r.get('needed_by') or '—'}` | {r['status']} | {esc_cell(r.get('notes'))} |"
            )
    rk_lines += [
        "",
        "## Delivery & Technical Risks (`R1`–`R6`)",
        "",
        "| ID | Risk & Mitigation | Blocks | Owner | Status | Notes |",
        "| :---: | :--- | :--- | :--- | :---: | :--- |",
    ]
    for r in risks:
        if r.get("type") != "Decision":
            rk_lines.append(
                f"| **{r['id']}** | {esc_cell(r['item'])} | {esc_cell(r['blocks'])} | {esc_cell(r['owner'])} | {r['status']} | {esc_cell(r.get('notes'))} |"
            )
    (wiki_dir / "Risks-and-Decisions.md").write_text("\n".join(rk_lines) + "\n", encoding="utf-8")

    # Excel-and-GitHub-Sync-Guide.md
    (wiki_dir / "Excel-and-GitHub-Sync-Guide.md").write_text(f"""# Excel, Web UI & GitHub Sync Guide

This repository maintains **one canonical dataset** (`data/tasks.json`, `data/stages.json`, `data/risks.json`, `data/comments.json`) and keeps all views synchronized automatically via GitHub Actions.

---

## 1. Editing via Excel (`exports/CIP_Project_Tracker.xlsx`)

1. Run `git pull origin main` **before** opening the workbook (Excel files are binary — pulling first prevents merge conflicts).
2. Open `exports/CIP_Project_Tracker.xlsx` and edit only the **yellow cells**:
   - **Tasks tab:** `Owner`, `Reviewer`, `Planned start`, `Planned end`, `Status`, `% complete`, `Actual end`, `Depends on`, `Deliverable`, `Notes` (or add a new row with a unique `ID` + `Stage`).
   - **Stages tab:** `Gate status`, `Sign-off date`.
   - **Risks & Decisions tab:** `Status`, `Notes`.
3. Save and close Excel, then commit and push `exports/CIP_Project_Tracker.xlsx` to `main`.
4. GitHub Actions (`sync-tracker.yml`) detects that `.xlsx` changed and automatically:
   - Runs `python scripts/import_xlsx.py` → updates `data/*.json`
   - Runs `python scripts/build_xlsx.py` (with LibreOffice recalculation) → refreshes Dashboard formulas
   - Runs `python scripts/build_docs.py` → updates `README.md` dashboard & `wiki/*.md`
   - Commits the synced updates with `[skip ci]` (preventing infinite loops).

---

## 2. Editing via the Web Tracker UI ([GitHub Pages]({PAGES_URL}))

1. Open [{PAGES_URL}]({PAGES_URL}).
2. Click **GitHub Sync** in the top navigation bar and paste a fine-grained GitHub PAT with `Contents: Read and write` permission on `{REPO_SLUG}`. The token is stored **only in your browser's `localStorage`**.
3. Drag cards on the **Board**, update percentages/owners/comments in the task drawer, or update stage gates/risks on **Stages & Risks**.
4. Click **Sync to GitHub** (or enable auto-commit) to push `data/*.json` directly to `main`.
5. GitHub Actions immediately rebuilds `exports/CIP_Project_Tracker.xlsx`, `README.md`, and `wiki/`.

---

## 3. Editing via GitHub Issues

- On every push to `data/tasks.json`, `.github/workflows/sync-issues.yml` creates/updates one GitHub Issue per task (`FE-0.1: ...`) with labels `stage:*`, `repo:*`, `owner:*`, `status:*`.
- Closing or reopening an Issue (including via PR `Closes #12`) or changing its `status:*` / `owner:*` label automatically updates `data/tasks.json`, rebuilds Excel, and refreshes `README.md` and `wiki/`.

---

## 4. Initializing the GitHub Wiki Tab (One-Time Setup)

GitHub only creates the underlying `.wiki.git` repository after the first Wiki page is created in the browser:
1. Open **{REPO_URL}/wiki** and click **Create the first page** → **Save Page**.
2. From then on, `sync-tracker.yml` automatically mirrors `wiki/*.md` into the GitHub Wiki tab on every push!
""", encoding="utf-8")

    # Architecture-and-Docs-Index.md
    (wiki_dir / "Architecture-and-Docs-Index.md").write_text(f"""# Architecture & Platform Documentation Index

All CIP platform specifications, architecture documents, MCP server specs, and onboarding guides are maintained inside [`docs/`](../docs/README.md) in this repository.

## Core Specifications

| Document | Description |
| :--- | :--- |
| [docs/README.md](../docs/README.md) | Documentation home & generated source summary |
| [docs/BRD.md](../docs/BRD.md) | Business Requirements Document (personas, journeys, KPIs, acceptance criteria) |
| [docs/TRD.md](../docs/TRD.md) | Technical Requirements Document (stack, API routes, guardrails, NFRs) |
| [docs/ARCHITECTURE.md](../docs/ARCHITECTURE.md) | End-to-end system architecture & Postgres DDL |
| [docs/11-deployment-architecture.md](../docs/11-deployment-architecture.md) | Profile P0 (Free-Only) vs Profile P1 (Scale) architecture |
| [docs/12-free-stack-setup.md](../docs/12-free-stack-setup.md) | Free-tier setup guide (Cloudflare Pages, Render, Supabase, Upstash) |
| [docs/13-operations-runbook.md](../docs/13-operations-runbook.md) | Operations, monitoring, and incident runbook |

## Interactive Team Guide (HTML)

Hosted live on GitHub Pages at **[{PAGES_URL}docs/team-guide/]({PAGES_URL}docs/team-guide/)**:
- [Start here](../docs/team-guide/index.html) · [Get started: PubMed v0.1](../docs/team-guide/get-started-pubmed.html)
- [Architecture Overview](../docs/team-guide/01-architecture-overview.html) · [Functional Flow](../docs/team-guide/02-functional-flow.html)
- [Delivery Plan](../docs/team-guide/03-delivery-plan.html) · [Integration Contracts](../docs/team-guide/07-integration-contracts.html)
- [Onboarding & Ways of Working](../docs/team-guide/08-onboarding-and-ways-of-working.html) · [Platform Catalogue (16 Servers)](../docs/team-guide/09-platform-catalogue.html)

## MCP Design & Server Specs (`s01`–`s16`)

- [MCP Approach & Design Docs (`01`–`10`)](../docs/README.md)
- [All 16 Domain MCP Server Specs (`docs/servers/`)](../docs/servers/README.md)
""", encoding="utf-8")


def main() -> int:
    tasks = load("tasks.json", {}).get("tasks", [])
    stages = load("stages.json", {}).get("stages", [])
    risks = load("risks.json", {}).get("items", [])
    comments = load("comments.json", {}).get("comments", [])

    today_iso = date.today().isoformat()
    now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    metrics = compute_metrics(tasks, stages, today_iso)
    dashboard_md = render_dashboard_block(metrics, risks, comments, today_iso, now_utc)
    write_readme(dashboard_md)
    write_wiki(tasks, stages, risks, comments, metrics, dashboard_md, today_iso, now_utc)
    print(f"updated README.md and wiki/ ({metrics['total_tasks']} tasks, {metrics['overall_pct']}% complete)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
