# HANDOFF.md - clinical-intelligence-project-tracker

Last updated: 2026-12-15
Owner: shared / stage lead
Next session: complete remaining S0/S1 backend & MCP tasks (BE-0.2, BE-0.3, BE-1.1, BE-1.2, MCP-0.3, MCP-0.4) and FE-1.3 OpenAPI sign-off

## Where we are

- The tracker is live on GitHub Pages and is the task source of truth.
- 68 tasks, 25 Done, 5 In progress, 88.9 / 216 points (41%).
- Frontend (`dev` @ `ce8610f` + `feat/fe-s5-s6-complete-ui` @ `9d1e22a`): 18/21 tasks Done (95% points), FE-4.1 In progress (70%), FE-6.1 In progress (90%); only FE-1.3 awaits BE-1.2 OpenAPI draft.
- Backend (`dev` @ `3db1c48`): BE-0.1 Done, BE-1.1 In progress (60%).
- MCP (`dev` @ `26fc353`): MCP-0.2, MCP-1.2, MCP-1.3, MCP-1.4, MCP-2.1, MCP-2.2 Done; MCP-0.3 In progress (50%).
- Generated files (`README.md`, `wiki/`, `exports/CIP_Project_Tracker.xlsx`) rebuilt from `data/tasks.json`.

## What to do next

1. Update the S0 statuses to match merged code:
   FE-0.1, FE-0.2, FE-0.3, and the backend structure task.
2. Set actual end dates and add PR links in `data/comments.json`.
3. Run `python scripts/build_xlsx.py` and `python scripts/build_docs.py`.
4. Commit the data, workbook, README and wiki changes together.
5. Confirm Q7 and Q10 owners and dates; they are on the critical path.
6. OPS-0.1: confirm CODEOWNERS; the branch rulesets are already active on all
   three code repositories.

## Commands

```powershell
cd D:\CIP\clinical-intelligence-project-tracker
git status
git pull --ff-only
python -m pip install openpyxl httpx
python scripts/build_xlsx.py
python scripts/build_docs.py
git diff --stat
```

## Gotchas

- Never hand-edit `README.md`, `wiki/*.md` or `exports/CIP_Project_Tracker.xlsx`.
- Generated commits must include `[skip ci]`.
- Task titles and issue titles must start with the task ID for sync matching.
- The workbook dashboard needs LibreOffice recalculation for non-Excel viewers.
- Do not put a real GitHub token in a shared terminal or a file.
- `shared_folder/` is public; no secrets or personal data.
- The tracker uses `main`; do not look for a `dev` branch.

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q7 | Shared contact email | Programme manager | Week 1 |
| Q8 | Cloudflare Pages + Render Free | Programme manager | Week 1 |
| Q9 | InfoSec approval and data classes | IT / CISO | Before Wave 2 |
| Q10 | LLM route and model | Architecture lead | 2027-01-15 |

## Session log

| Date | Session | Result |
|---|---|---|
| 2026-12-04 | Agent operating files | Added shared_folder root copies and tracker AGENTS/CLAUDE/DEVELOPMENT/PROGRESS/DECISIONS/HANDOFF; no data change |
