# HANDOFF.md - CIP workspace handoff

Last updated: 2026-12-13
Prepared by: agent session (A13 policy announcement, tracker sync)
Next owner: whoever picks up the S0 critical path

## Where we are

- Requirements and architecture are complete in `docs/`.
- The frontend S1-S3 core is merged on `dev` (PR #4): shell/routing, API client
  with health widget, search, publication drawer, assistant SSE, MSW mocks.
  FE-4.1 Cloudflare Pages config and FE-4.2 Playwright/axe sit on unmerged
  branches; the app is not wired to the real backend yet.
- The backend directory skeleton is merged on `dev`, but every source file is
  empty. It does not run yet.
- The MCP repository has a structure merge with placeholder files. The PubMed
  slice cannot start until MCP-0.2 is completed.
- The tracker integrates on `dev`; `main` publishes GitHub Pages. It holds
  96 tasks / 366 points; 7 Done, 10 In progress, overall 10% (37.6 / 366).
- The tracker carries no planned, actual, due or needed-by dates. Status is the
  points-weighted overall percentage only.
- S6 is the complete POC add-on: 37 tasks / 191 points across all 16 servers.
- Agent operating files now exist in every repository. The root files are
  installed at `D:\CIP` and tracked for distribution in
  `clinical-intelligence-project-tracker/shared_folder/root/`.

## Immediate next actions

| Order | Action | Owner | Task | Done when |
|---|---|---|---|---|
| 1 | Commit and push the date-free tracker migration to `dev` | Stage lead | - | `dev` carries data, scripts, UI, generated files and rule changes |
| 2 | Review/merge FE-4.1 and FE-4.2; sign off FE-1.3 OpenAPI | Ruthravarshan | FE-4.1, FE-4.2, FE-1.3 | Branches merged; OpenAPI contract signed off |
| 3 | Complete the MCP scaffold and registry layout | Dharshini | MCP-0.2 | `shared/`, `registry/`, `pyproject.toml` and a runnable probe exist |
| 4 | Fill the backend skeleton; make `/docs` and `/health` run | Gopikasri | BE-0.1 | App starts; ruff, mypy, pytest configured |
| 5 | Confirm Q7 contact email; register the NCBI key | Gopikasri | MCP-0.1 | Key in GitHub secrets; name in `.env.example` |
| 6 | Record PubMed esearch/efetch fixtures | Gopikasri | MCP-0.4 | `fixtures/` committed with notes |
| 7 | Confirm CODEOWNERS; branch rules active (`main` PR-only with 1 approval; `dev` open to direct pushes; force-push/deletion blocked) | Dharshini | OPS-0.1 | CODEOWNERS present and reviewers active on all three repos |

## Resume commands

```powershell
# Workspace state; root files are already installed
cd D:\CIP
Get-ChildItem *.md
# refresh from the tracked copies only after updating shared_folder/root:
$src = "D:\CIP\clinical-intelligence-project-tracker\shared_folder\root"
Copy-Item "$src\*.md" "D:\CIP\"

# Frontend
cd D:\CIP\clinical-intelligence-frontend
git status
git pull --ff-only
npm install
npm run lint; npm run typecheck; npm test

# Backend (only after BE-0.1)
cd D:\CIP\clinical-intelligence-backend
git status
git pull --ff-only

# MCP
cd D:\CIP\clinical-intelligence-mcp
git status
git pull --ff-only
```

## Blockers and decisions needed

- **Q7**: shared contact mailbox. Every API registration and the MCP User-Agent
  need it. Blocks MCP-0.1.
- **Q10**: LLM route and pinned model. Blocks S3 and fixes embedding dimension.
- **Q8/Q9**: free-stack acceptance and InfoSec approval. Blocks deployment and
  any non-public data.
- **Q1**: WHO ICTRP licence decision. Affects India coverage.
- **Q11**: second pod / additional headcount for the POC. Decide before S6
  breadth starts; WIP stays at one server increment until then.

## Gotchas

- The workspace root is not a git repository. Do not try to commit root files;
  update `shared_folder/root/` and copy the change to `D:\CIP`.
- The backend files are empty by design of the first structure commit. Do not
  assume an implementation exists because a file exists.
- `app/services/pubmed_service.py` is a placeholder name. Production source access
  belongs in MCP; do not add NCBI HTTP calls there without an explicit decision.
- The frontend runs on MSW contract mocks; it is not wired to a real backend yet
  (`VITE_ENABLE_MOCKS=true`).
- The MCP repository has no registry, probe script or dependencies. MCP-0.2 creates
  them; do not invent alternate paths.
- Corporate proxy and CA: probes may return status 0 locally. Use GitHub Actions
  as the network ground truth.
- Tracker `README.md`, `wiki/*.md`, the Excel workbook and
  `docs/team-guide/data/plan.js` are generated. Run the scripts; do not hand-edit.
- Do not add date fields back to the tracker. No Gantt, countdown, overdue flag or
  per-task date column.
- Frontend CI runs Prettier check, so Markdown edits must pass `npm run
  format:check`.

## Contacts and ownership

| Area | Owner | Reviewer |
|---|---|---|
| Frontend | Ruthravarshan | Gopikasri |
| Backend | Gopikasri | Dharshini |
| MCP | Dharshini | Gopikasri |
| Tracker, docs, shared setup | Shared | Stage lead |

## Session log

| Date | Session | Result |
|---|---|---|
| 2026-12-04 | Agent operating files | Added AGENTS/CLAUDE/DEVELOPMENT/PROGRESS/DECISIONS/HANDOFF and PR templates to all repositories; root files installed at `D:\CIP` and tracked in `shared_folder/root/` |
| 2026-12-06 | Complete POC tracker migration | Removed dates, set points-weighted status, repurposed S6 for 16-server POC (96/366), corrected S0 statuses, updated rules, scripts, UI, workbook and team guide |
| 2026-12-09 | Moderate branch policy | Required 1 approving review with stale-review dismissal on the three code repos; removed direct-push exceptions from the docs; recorded A12 |
| 2026-12-09 | FE progress sync | Updated FE rows to the merged S1-S3 core and the FE-4.1/FE-4.2 branches; overall 10% (37.6 / 366) |
| 2026-12-13 | Git policy (A13) announcement | Opened the tracker Discussions (Announcements #98) so the team sees the `dev` direct-push change; recorded A13 and refreshed docs and the ruleset export. No task changes |
