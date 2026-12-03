# HANDOFF.md - clinical-intelligence-project-tracker

Last updated: 2026-12-04
Owner: shared / stage lead
Next session: update task statuses, then rebuild the workbook, README and wiki

## Where we are

- The tracker is live on GitHub Pages and is the task source of truth.
- 68 tasks, 216 points, 0 Done in the tracker.
- The frontend and backend scaffolds have merged, but the tracker still shows
  their S0 tasks as Not started. The dashboard understates progress.
- Root-level agent setup files are in `shared_folder/root/`; the per-repository
  files are already on their branches.
- Generated files (`README.md`, `wiki/`, Excel) are unchanged because
  `data/*.json` was not edited.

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
