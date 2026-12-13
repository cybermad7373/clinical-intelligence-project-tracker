# DEVELOPMENT.md - workspace setup and delivery workflow

Workspace-level setup for CIP. Each repository has a `DEVELOPMENT.md` with the
commands that are specific to it.

Last updated: 2026-12-04

## 1. Prerequisites

| Tool | Version | Needed for |
|---|---|---|
| Git | current | All repositories |
| VS Code | current | Recommended editor; Markdown, Python, ESLint, Prettier |
| Node.js | 20 LTS | Frontend |
| npm | bundled with Node 20 | Frontend |
| Python | 3.12 | Backend and MCP |
| Docker Desktop | current | Local data plane (PostgreSQL, OpenSearch, Redis, MinIO) |
| Corporate CA bundle | from IT | Corporate proxy and TLS inspection |
| GitHub access | member | All four repositories |

Do not disable TLS verification to get around the proxy. Configure the CA bundle.

## 2. Workspace layout

Clone the repositories into `CIP/` next to `docs/`:

```text
CIP/
  docs/                                  # canonical product docs
  AGENTS.md                              # root orchestrator
  DEVELOPMENT.md                         # this file
  PROGRESS.md  DECISIONS.md  HANDOFF.md
  CONTRIBUTING.md  SECURITY.md
  clinical-intelligence-frontend/
  clinical-intelligence-backend/
  clinical-intelligence-mcp/
  clinical-intelligence-project-tracker/
```

Clone commands (adjust the remote URLs if your environment differs):

```powershell
git clone https://github.com/cybermad7373/clinical-intelligence-frontend.git
git clone https://github.com/cybermad7373/clinical-intelligence-backend.git
git clone https://github.com/cybermad7373/clinical-intelligence-mcp.git
git clone https://github.com/cybermad7373/clinical-intelligence-project-tracker.git
```

## 3. Local data plane

The root has `docker-compose.yml` and `.env.example` for the local data plane:

```powershell
Copy-Item .env.example .env
docker compose up -d
docker compose ps
```

| Service | Endpoint | Notes |
|---|---|---|
| PostgreSQL 16 + pgvector | `localhost:5432`, db `cip` | user `cip`, password from `.env` |
| OpenSearch | `http://localhost:9200` | security plugin disabled for local dev only |
| Redis | `localhost:6379` | cache, rate limits |
| MinIO | `http://localhost:9000`, console `http://localhost:9001` | S3-compatible object storage |

Stop with `docker compose down`. `docker compose down -v` deletes local data; do
not use it unless you intend to reset.

The P0 free deployment does not use this stack. It uses two Supabase projects,
Upstash Redis, Render Free and Cloudflare Pages. See
`clinical-intelligence-project-tracker/docs/12-free-stack-setup.md`.

## 4. Repository setup

| Repository | State | Command source |
|---|---|---|
| Frontend | Scaffolded; CI active | `clinical-intelligence-frontend/DEVELOPMENT.md` |
| Backend | Directory skeleton only; source files empty. BE-0.1 adds tooling | `clinical-intelligence-backend/DEVELOPMENT.md` |
| MCP | Empty placeholder files. MCP-0.2 completes `shared/`, `servers/`, `registry/` | `clinical-intelligence-mcp/DEVELOPMENT.md` |
| Tracker | Active | `clinical-intelligence-project-tracker/DEVELOPMENT.md` |

### Frontend (ready now)

```powershell
cd clinical-intelligence-frontend
Copy-Item .env.example .env
npm install
npm run dev
```

Open `http://localhost:5173`. The Vite dev server uses strict port 5173.

### Backend (after BE-0.1)

```powershell
cd clinical-intelligence-backend
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
alembic upgrade head
uvicorn app.main:app --reload
```

Open `http://localhost:8000/docs`. Until the tooling exists, do not invent it;
BE-0.1 is the task that creates `pyproject.toml` (or a populated
`requirements.txt`), lint/type/test config and the runnable FastAPI entry point.

### MCP (after MCP-0.2)

```powershell
cd clinical-intelligence-mcp
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
python scripts\probe_endpoints.py --server s02_literature
python -m servers.s02_literature.server
```

The registry and probe scripts do not exist yet. MCP-0.2 creates the layout and
MCP-0.3 creates CI and the nightly probe.

### Tracker

```powershell
cd clinical-intelligence-project-tracker
pip install openpyxl httpx
python scripts/build_xlsx.py
python scripts/build_docs.py
python scripts/build_team_guide_plan.py
```

The tracker `README.md` and `wiki/*.md` are generated. Never hand-edit them.

## 5. Branch model and pull requests

| Branch | Purpose | Rules |
|---|---|---|
| `main` | Released code only | Protected. The owner merges at the end of a stage |
| `dev` | Integration; always builds | Direct push allowed; force-push and deletion blocked (decision A13) |
| `feat/<TASK-ID>-<slug>` | One task | Branch from `dev` |

Allowed branch prefixes: `feat/`, `fix/`, `hotfix/`, `chore/`, `docs/`,
`refactor/`, `test/`, `ci/`, `perf/`. Any other prefix is rejected by the branch
ruleset.

Rules:

1. One task, one branch, one PR. PR title starts with the task ID:
   `MCP-2.1: add search_pubmed tool`.
2. Keep a PR under about 400 changed lines.
3. One approving review from the repo owner or designated reviewer is required
   before merge. Frontend PRs that change API calls also need Gopikasri. If the
   owner wrote the PR, the other engineer approves.
4. Green CI and one approving review before merging to `main`. `dev` accepts
   direct pushes from any team member; a PR is still the norm when review is
   wanted (decision A13).
5. No secrets in git. `.env` locally, GitHub Actions secrets in CI.
6. No documentation inside code repositories beyond the operating files.

Direct pushes to `dev` are allowed for any team member, markdown-only files
included, but force-push and branch deletion stay blocked (decision A13 in
`DECISIONS.md`). `main` remains PR-only (decision A12). The tracker sync workflows
are the only direct commits to the tracker's published branch.

## 6. Environment and secrets

- Root `.env`: local docker compose only.
- `clinical-intelligence-frontend/.env`: public client configuration only.
  `VITE_API_BASE_URL`, `VITE_OIDC_CLIENT_ID`, `VITE_OIDC_AUTHORITY`. Anything
  `VITE_*` is visible in the browser bundle.
- Backend and MCP: values come from the environment or a vault. Names only in
  `.env.example` and the MCP registry.
- Known variable families: `CIP_PROFILE`, `CIP_MCP_TRANSPORT`,
  `CIP_APP_DB_URL`, `CIP_APP_DB_DIRECT_URL`, `CIP_REFERENCE_DB_URL`,
  `CIP_UPSTASH_REDIS_URL`, `CIP_ALLOWED_ORIGINS`, `CIP_OIDC_ISSUER`,
  `CIP_OIDC_AUDIENCE`, `CIP_LLM_PROVIDER`, `CIP_LLM_MODEL`, `CIP_LLM_API_KEY`,
  `CIP_NCBI_API_KEY`, `CIP_NCBI_EMAIL`. Do not add a variable without updating
  `.env.example`.
- Never log a secret or PHI. Redact before telemetry.

## 7. Verification before a PR

| Repository | Commands |
|---|---|
| Frontend | `npm run lint`, `npm run format:check`, `npm run typecheck`, `npm test`, `npm run build` |
| Backend | `ruff check .`, `mypy app`, `pytest` (after BE-0.1) |
| MCP | `ruff check .`, `mypy shared servers`, `pytest` (after MCP-0.2) |
| Tracker | valid JSON; `python scripts/build_xlsx.py`; `python scripts/build_docs.py`; `python scripts/build_team_guide_plan.py` |

If a check cannot run because the scaffold is missing, record that in the PR
description. Never report a check as passing when it did not run.

## 8. Documentation workflow

- Requirements, architecture and contracts: `docs/`.
- MCP source catalogue, feasibility, build plan, deployment and runbook:
  `clinical-intelligence-project-tracker/docs/`.
- Team guide: `clinical-intelligence-project-tracker/docs/team-guide/` (generated
  data from `docs/servers/*.md` and `data/*.json`).
- Update docs in the same PR as the behaviour.
- Do not edit generated files by hand. Run the build script.

## 9. Troubleshooting

| Symptom | Likely cause | Action |
|---|---|---|
| TLS or certificate error | Corporate proxy | Point Git, npm and pip at the corporate CA bundle; never disable verification |
| `npm install` fails or hangs | Proxy or CA | `npm config set cafile <path>`; retry |
| `pip install` fails | Proxy or CA | `pip config set global.cert <path>`; set `SSL_CERT_FILE` and `REQUESTS_CA_BUNDLE` |
| PubMed probe returns status 0/000 | Corporate network blocked the call | Not a source outage; run the probe in GitHub Actions |
| Postgres port blocked | Office network | Run migrations from GitHub Actions or the Supabase SQL editor |
| Supabase project paused | Free tier inactivity | Restore in the dashboard; see the operations runbook |
| Frontend can reach the API but gets CORS | Backend `CIP_ALLOWED_ORIGINS` | Set it to the Pages/dev URL |

## 10. S0 delivery order

1. MCP-0.2 - scaffold the MCP repository and registry (blocks the slice).
2. BE-0.1 - fill the backend skeleton; runnable `/docs` and `/health`.
3. MCP-0.1 and MCP-0.4 - NCBI key and recorded PubMed fixtures.
4. BE-0.2, MCP-0.3, OPS-0.1 - CI, nightly probe, branch protection/CODEOWNERS.
5. FE-0.2 - finalise wireframes; keep frontend CI green (FE-0.3 is Done).

## 11. Session protocol

Start: check the branch, `git pull --ff-only`, read `PROGRESS.md` and
`HANDOFF.md`, confirm the task ID.

End: run checks, update `PROGRESS.md` and `HANDOFF.md`, add a `DECISIONS.md` row
if needed, and update the tracker (status, points/percentage, PR link).
