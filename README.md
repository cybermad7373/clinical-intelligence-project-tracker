# cip-project-tracker

Who owns which CIP task, its status, % complete and the team's comments, in one place.

| What | Where |
|---|---|
| **Live tracker (use this every day)** | https://cybermad7373.github.io/clinical-intelligence-project-tracker/ |
| Team guide | https://cybermad7373.github.io/clinical-intelligence-project-tracker/docs/team-guide/ (local copy: `CIP/docs/team-guide/index.html`) |
| Get started: PubMed v0.1 | https://cybermad7373.github.io/clinical-intelligence-project-tracker/docs/team-guide/get-started-pubmed.html |
| Baseline plan | `data/tasks.json`, `data/stages.json`, `data/risks.json` |
| Excel export | `exports/CIP_Project_Tracker.xlsx` |

## How it works

```
data/*.json  ──(baseline, reviewed by PR)──▶  live tracker (shared, realtime)
                                                   │  status · % · owner · comments
                                                   ▼
                          Export → tasks.json ──▶ PR into this repo ──▶ build_xlsx.py
```

- The **live tracker** is the source of truth for status, % complete, owner changes and comments. Everyone with access sees changes immediately. Status changes and owner changes are logged in each task's history.
- This **repo** holds the plan baseline and its history. At the end of each stage (Friday review), the lead uses **Export → Copy tasks.json** in the tracker, commits it here, and runs `python scripts/build_xlsx.py`.
- The same `index.html` also runs **offline**: serve the repo folder (VS Code Live Server, or `python -m http.server 8000`) and open `http://localhost:8000`. Without the shared database it keeps changes in your browser only and says so on screen.

## Daily use

1. Open the live tracker. **Overview** shows overall % (points-weighted), what is blocked or overdue, and progress per person and stage.
2. **Board**: drag your card between Not started, In progress, Blocked and Done. It opens on the current stage.
3. **Tasks**: filter by owner, stage, status or repo; change status inline; click a row for details.
4. In a task: set % complete, change owner or dates, and add comments (PR links, what is blocking you).

Rules (same as the team guide): Done = merged to `dev` with the deliverable demonstrable. Set Blocked the same day and say why in a comment. Overall % = Σ(points × completion) ÷ Σ(points).

## Access

Share the live tracker with the three team members as **Contributor** (or higher) so they can change status and comment. Viewers and Commenters can read but not edit.

## Scripts

```bash
pip install openpyxl httpx

# Excel export with formulas, recalculated by LibreOffice if installed
python scripts/build_xlsx.py

# Optional: mirror tasks as GitHub issues (labels stage:/repo:/owner:/status:)
set GITHUB_TOKEN=...            # fine-grained token, Issues read/write
python scripts/sync_github_issues.py --repo Ruthravarshan/cip-project-tracker --dry-run
```

## Layout

```
cip-project-tracker/
├── index.html                  tracker app (live in the artifact, local when served from disk)
├── data/
│   ├── tasks.json              68 tasks, 216 points, S0–S6
│   ├── stages.json             goals and exit gates
│   └── risks.json              decisions Q7–Q10, IDP, risks R1–R6
├── exports/CIP_Project_Tracker.xlsx
├── scripts/
│   ├── build_xlsx.py
│   └── sync_github_issues.py
└── .github/                    issue template for new tasks, PR template
```

## Task fields

`id`, `stage`, `task`, `repo`, `owner`, `reviewer`, `points`, `start`, `end` (planned), `status`, `pct`, `actual_end`, `depends`, `deliverable`, `notes`. IDs: `FE-`, `BE-`, `MCP-`, `OPS-` + stage + number.

## Push to GitHub

This repo was created locally. Create an empty `cip-project-tracker` repository on GitHub (same owner as the other three), then:

```bash
git remote add origin https://github.com/Ruthravarshan/cip-project-tracker.git
git push -u origin main
```
