# HANDOFF.md - CIP workspace handoff

Last updated: 2026-12-04
Prepared by: agent session (setup of agent operating files)
Next owner: whoever picks up the S0 critical path

## Where we are

- Requirements and architecture are complete in `docs/`.
- The frontend scaffold, wireframes and CI are merged on `dev`. FE-1.2 health
  status work sits on an unmerged `feat/fe-1.2-backend-health-status` branch
  (`aecc377`); review it before starting duplicate work.
- The backend directory skeleton is merged on `dev`, but every source file is
  empty. It does not run yet.
- The MCP repository has a structure merge with placeholder files. The PubMed
  slice cannot start until MCP-0.2 is completed.
- The tracker is live on `main` and still shows all 68 tasks as Not started.
- Agent operating files now exist in every repository. The root files are
  installed at `D:\CIP` and tracked for distribution in
  `clinical-intelligence-project-tracker/shared_folder/root/`.

## Immediate next actions

| Order | Action | Owner | Task | Done when |
|---|---|---|---|---|
| 1 | Review and merge FE-1.2 health status, or confirm it is still active | Ruthravarshan | FE-1.2 | Branch reviewed; PR opened or work continues deliberately |
| 2 | Complete the MCP scaffold and registry layout | Dharshini | MCP-0.2 | `shared/`, `registry/`, `pyproject.toml` and a runnable probe exist |
| 3 | Fill the backend skeleton; make `/docs` and `/health` run | Gopikasri | BE-0.1 | App starts; ruff, mypy, pytest configured |
| 4 | Confirm Q7 contact email; register the NCBI key | Gopikasri | MCP-0.1 | Key in GitHub secrets; name in `.env.example` |
| 5 | Record PubMed esearch/efetch fixtures | Gopikasri | MCP-0.4 | `fixtures/` committed with notes |
| 6 | Confirm CODEOWNERS; rules are already active | Dharshini | OPS-0.1 | CODEOWNERS present and reviewers active on all three repos |
| 7 | Update the tracker with the work already merged | Ruthravarshan / owners | - | FE-0.1, FE-0.3, OPS-0.1 reflect reality |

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
- The tracker is out of date compared with the merged frontend/backend scaffolds.
  Update it before the Friday review.

## Gotchas

- The workspace root is not a git repository. Do not try to commit root files;
  update `shared_folder/root/` and copy the change to `D:\CIP`.
- The backend files are empty by design of the first structure commit. Do not
  assume an implementation exists because a file exists.
- `app/services/pubmed_service.py` is a placeholder name. Production source access
  belongs in MCP; do not add NCBI HTTP calls there without an explicit decision.
- The frontend uses static sample data. It is not wired to the backend yet.
- The MCP repository has no registry, probe script or dependencies. MCP-0.2 creates
  them; do not invent alternate paths.
- Corporate proxy and CA: probes may return status 0 locally. Use GitHub Actions
  as the network ground truth.
- Tracker `README.md` and `wiki/*.md` are generated. Do not hand-edit.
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
