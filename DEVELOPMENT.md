# DEVELOPMENT.md - clinical-intelligence-project-tracker

Local setup and workflow for the tracker. Read `AGENTS.md` first.

Last updated: 2026-12-04

## 1. Prerequisites

- Python 3.12
- `openpyxl` and `httpx`
- LibreOffice (`soffice`) on PATH for Excel formula recalculation (optional but
  recommended; CI installs `libreoffice-calc`)
- Git access to `cybermad7373/clinical-intelligence-project-tracker`

## 2. Setup

```powershell
cd D:\CIP\clinical-intelligence-project-tracker
python -m pip install openpyxl httpx
```

No virtual environment is required for the scripts, but use one if you prefer.

## 3. Data and generated files

| File | Role |
|---|---|
| `data/tasks.json` | Canonical task data |
| `data/stages.json` | Stage gates and sign-off |
| `data/risks.json` | Decisions and risks register |
| `data/comments.json` | Task comments and PR links |
| `exports/CIP_Project_Tracker.xlsx` | Generated workbook; also an edit surface |
| `README.md` | Generated dashboard |
| `wiki/*.md` | Generated wiki |
| `docs/team-guide/data/*.js` | Generated guide data |

Never hand-edit a generated file. Edit the data or the workbook, then run the
scripts.

## 4. Commands

```powershell
python scripts/import_xlsx.py                 # Excel -> JSON
python scripts/import_xlsx.py --dry-run       # validate without writing
python scripts/build_xlsx.py                  # JSON -> Excel
python scripts/build_xlsx.py --no-recalc      # skip LibreOffice recalculation
python scripts/build_docs.py                  # JSON -> README + wiki
```

GitHub Issues two-way sync:

```powershell
$env:GITHUB_TOKEN = "<repo-scoped token with issues:write>"
python scripts/sync_github_issues.py --repo cybermad7373/clinical-intelligence-project-tracker --mode push
python scripts/sync_github_issues.py --repo cybermad7373/clinical-intelligence-project-tracker --mode pull
python scripts/sync_github_issues.py --repo cybermad7373/clinical-intelligence-project-tracker --from-issue 12
```

## 5. Edit flows

### Excel

1. Pull `main`.
2. Edit the yellow cells on `Tasks`, `Stages` or `Risks & Decisions`.
3. Save and push the workbook.
4. CI imports the workbook into JSON, rebuilds Excel, README and wiki, and
   commits with `[skip ci]`.

### Web UI

1. Open the live tracker.
2. Connect a repo-scoped GitHub PAT (stored only in the browser).
3. Edit task data; the UI commits to `data/tasks.json` and `data/comments.json`.
4. CI rebuilds Excel, README and wiki.

### GitHub Issues

Task titles start with the task ID. Labels: `stage:S0..S6`,
`repo:Frontend|Backend|MCP|Docs|Ops`, `owner:<name>`, `status:<status>`.
Issues are matched by task ID.

## 6. CI and Pages

| Workflow | Trigger | Effect |
|---|---|---|
| `sync-tracker.yml` | push to `main` touching data, exports or scripts | import Excel, rebuild JSON/Excel/README/wiki |
| `sync-issues.yml` | `data/tasks.json` push or issue events | two-way GitHub Issues sync |
| `deploy-pages.yml` | push to `main` | deploy tracker and docs to GitHub Pages |

Generated commits include `[skip ci]`. Do not remove it; it prevents a loop.

## 7. Validation

- JSON parses.
- Every task has the required fields and a valid status, stage, repo and owner.
- Points are 1, 2, 3, 5 or 8.
- `build_xlsx.py` and `build_docs.py` run without errors.
- No secrets, tokens or personal data in data or comments.
- The diff contains only the intended data, workbook, README and wiki changes.

## 8. Troubleshooting

| Symptom | Cause | Action |
|---|---|---|
| Dashboard shows empty formulas | LibreOffice not on PATH | Install LibreOffice or open the workbook in Excel |
| `import_xlsx.py` rejects rows | Invalid status/stage/ID | Fix the yellow cells; use the allowed vocabulary |
| Sync loop | A generated commit lacks `[skip ci]` | Restore the marker |
| Issues not matching | Title does not start with the task ID | Rename the issue |
| Pages stale | Workflow failed | Check Actions and re-run `deploy-pages.yml` |
| PAT errors in the web UI | Missing `contents`/`issues` scope | Recreate a repo-scoped token |

## 9. Definition of done

- Data valid; workbook, README and wiki rebuilt.
- PR template checks complete.
- Stage lead approval for plan changes.
- No generated file edited by hand.
- `PROGRESS.md` and `HANDOFF.md` updated.
