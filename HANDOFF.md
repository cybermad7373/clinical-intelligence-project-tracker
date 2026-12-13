# HANDOFF.md - clinical-intelligence-project-tracker

Last updated: 2026-12-13
Owner: shared / stage lead
Branch: `dev` (integration); `main` publishes GitHub Pages
Next session: verify the no-date migration in generated views, then continue the
critical path

## Where we are

- The tracker now integrates on `dev`; `main` is the published branch. A `dev`
  push does not update the live site.
- The plan is 96 tasks / 366 points. Seven tasks are Done, ten In progress;
  overall is 10% (37.6 / 366).
- Planned, actual and due dates are removed from tasks, stages, risks and views.
  Status is overall points-weighted % only.
- S6 is "Complete POC add-on" with 37 tasks / 191 points. The full 16-server POC
  backlog is pre-loaded (28 new tasks / 150 points).
- Status corrections applied: FE-0.1 and FE-0.3 Done; FE-0.2, BE-0.1, MCP-0.2
  and OPS-0.1 In progress.
- Frontend rows now match the repo: FE-1.1, FE-1.2, FE-2.2, FE-3.2 and FE-3.3
  Done; FE-2.1, FE-2.3, FE-3.1, FE-4.1, FE-4.2 and FE-4.3 In progress.
- Root-level agent setup files are in `shared_folder/root/`; keep the copies in
  sync with the repo rules.

## What to do next

1. Run `python scripts/build_xlsx.py`, `python scripts/build_docs.py` and
   `python scripts/build_team_guide_plan.py`.
2. Verify no view renders a task due date, Gantt, countdown or overdue flag.
3. Confirm the workbook, README, wiki and team-guide plan data match the JSON.
4. Commit the data, rules, scripts, UI and generated files together on `dev`.
5. Continue the critical path: MCP-0.2 and BE-0.1, then MCP-0.1/MCP-0.4 and
   OPS-0.1.
6. Confirm Q7 and Q10 owners; they block MCP registration and S3.

## Commands

```powershell
cd D:\CIP\clinical-intelligence-project-tracker
git status
git pull --ff-only
python -m pip install openpyxl httpx
python scripts/build_xlsx.py
python scripts/build_docs.py
python scripts/build_team_guide_plan.py
git diff --stat
```

## Gotchas

- Never hand-edit `README.md`, `wiki/*.md` or `exports/CIP_Project_Tracker.xlsx`.
- Generated commits must include `[skip ci]`.
- Task titles and issue titles must start with the task ID for sync matching.
- The workbook dashboard needs LibreOffice recalculation for non-Excel viewers.
- Do not put a real GitHub token in a shared terminal or a file.
- `shared_folder/` is public; no secrets or personal data.
- The tracker uses `dev`; `main` is publish-only. Never push directly to `dev`
  or `main`; open a PR. Only the sync workflows commit generated files.
- Do not add date fields back. The UI, scripts and schema must stay date-free.

## Open questions

| ID | Question | Owner |
|---|---|---|
| Q7 | Shared contact email | Programme manager |
| Q8 | Cloudflare Pages + Render Free | Programme manager |
| Q9 | InfoSec approval and data classes | IT / CISO |
| Q10 | LLM route and model | Architecture lead |
| Q11 | Second pod / additional headcount | Stage lead |

## Session log

| Date | Session | Result |
|---|---|---|
| 2026-12-04 | Agent operating files | Added shared_folder root copies and tracker AGENTS/CLAUDE/DEVELOPMENT/PROGRESS/DECISIONS/HANDOFF; no data change |
| 2026-12-06 | Complete POC plan migration | Removed all dates, repurposed S6, added 28 POC tasks (96/366), corrected S0 statuses, updated rules and risks |
| 2026-12-09 | Moderate branch policy | Recorded T15; tracker plan changes are PR-only into `dev`; generated sync commits remain the only direct-commit path |
| 2026-12-09 | FE progress update | FE-1.1/1.2/2.2/3.2/3.3 Done; FE-2.1/2.3/3.1/4.1/4.2/4.3 In progress; overall 10% (37.6/366) |
| 2026-12-13 | Git policy (A13) announcement | Enabled Discussions and opened Announcements #98 for the `dev` direct-push change; synced DECISIONS, ruleset export and docs. No task changes |
