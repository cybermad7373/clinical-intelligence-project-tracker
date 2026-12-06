## What changed in the plan

- [ ] Task added / removed / re-scoped (list IDs):
- [ ] Owner or points changed (list IDs):
- [ ] Status snapshot exported from the live tracker

## Checks

- [ ] `data/tasks.json` is valid JSON and every task has `id`, `stage`, `task`, `repo`, `owner`, `points`, `status`
- [ ] `python scripts/build_xlsx.py` run and `exports/CIP_Project_Tracker.xlsx` committed
- [ ] `python scripts/build_docs.py` run and generated `README.md` / `wiki/` committed
- [ ] `python scripts/build_team_guide_plan.py` run and `docs/team-guide/data/plan.js` committed
- [ ] Approved by the stage lead
