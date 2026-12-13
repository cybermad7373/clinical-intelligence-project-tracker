# Clinical Intelligence Platform (CIP)

Governed, evidence-first intelligence workspace for clinical research and life sciences.

Product definition, requirements and architecture live in [`docs/`](docs/):

- [ARCHITECTURE.md](docs/ARCHITECTURE.md) - master architecture (three-repository design in Part III, section 12)
- [TRD.md](docs/TRD.md) - technical requirements
- [BRD.md](docs/BRD.md) - business requirements

## Start here

Humans and AI agents should read these in order:

| File | Purpose |
|---|---|
| [AGENTS.md](AGENTS.md) | Cross-repo agent orchestrator; boundaries and routing |
| [DEVELOPMENT.md](DEVELOPMENT.md) | Workspace setup, data plane, branch and PR rules |
| [PROGRESS.md](PROGRESS.md) | Current state and S0 board |
| [DECISIONS.md](DECISIONS.md) | Platform decisions and open questions |
| [HANDOFF.md](HANDOFF.md) | What the next session must do |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Branch, commit, PR and review rules |
| [SECURITY.md](SECURITY.md) | Secrets, PHI and vulnerability reporting |
| [CLAUDE.md](CLAUDE.md) | Claude Code shim that imports `AGENTS.md` |

Each repository has its own `AGENTS.md`, `PROGRESS.md`, `DECISIONS.md`,
`HANDOFF.md` and `DEVELOPMENT.md`. The root files win on boundaries and
cross-repo sequencing; the repository files win on local commands.

## Repositories

| Directory | Role | Stack |
|---|---|---|
| [`clinical-intelligence-frontend`](clinical-intelligence-frontend/) | Experience only - UX, rendering, local UI state | React 18, TypeScript, Vite, TanStack Query, Zustand, Radix, ECharts, MapLibre |
| [`clinical-intelligence-backend`](clinical-intelligence-backend/) | Identity, policy, orchestration, LLM, RAG, calculators, audit, data | Python 3.12, FastAPI, Pydantic v2, SQLAlchemy, Alembic, Arq, OpenTelemetry |
| [`clinical-intelligence-mcp`](clinical-intelligence-mcp/) | Source integration layer - 16 domain servers | Python 3.12, MCP SDK, HTTPX, Pydantic v2, SciPy/NumPy/Statsmodels |
| [`clinical-intelligence-project-tracker`](clinical-intelligence-project-tracker/) | Plan, tasks, docs, team guide, shared setup files | Python scripts, JSON, Excel, GitHub Pages |

Boundaries (TRD section 1.1): the frontend never holds credentials or decides
authorisation; only the backend calls the LLM, executes tools, applies policy and
writes audit; MCP servers only expose typed tools over source integrations.

## Current state

- `docs/` is complete and is the source of truth for requirements.
- The frontend is scaffolded with CI and wireframe pages using sample data.
- The backend has a merged directory skeleton; source files are empty placeholders.
- The MCP repository has a structure merge with placeholder files; MCP-0.2
  completes the scaffold.
- The tracker holds 96 tasks / 366 points and integrates on `dev`; `main`
  publishes Pages. See [PROGRESS.md](PROGRESS.md) for the current board.
- Branch naming rules are active on all three code repositories. `main` needs a
  PR with one approving review; `dev` accepts direct pushes from any team member,
  with force-push and branch deletion still blocked. The live export is in
  `clinical-intelligence-project-tracker/shared_folder/root/repo-rulesets.json`.

## Local data plane

PostgreSQL 16 + pgvector, OpenSearch (lexical), Redis, and S3-compatible object
storage (MinIO):

```bash
cp .env.example .env
docker compose up -d
```

| Service | Endpoint |
|---|---|
| PostgreSQL | `localhost:5432` (db `cip`) |
| OpenSearch | `http://localhost:9200` (security plugin disabled for local dev only) |
| Redis | `localhost:6379` |
| MinIO | `http://localhost:9000`, console `http://localhost:9001` |

The free-only P0 deployment profile uses Supabase, Upstash, Render and Cloudflare
Pages instead. See `clinical-intelligence-project-tracker/docs/12-free-stack-setup.md`.

## Per-repo setup

Frontend (ready):

```bash
cd clinical-intelligence-frontend
cp .env.example .env
npm install
npm run dev
```

Backend (after BE-0.1 lands the tooling):

```bash
cd clinical-intelligence-backend
python -m venv .venv && .venv/Scripts/activate
pip install -e ".[dev]"
alembic upgrade head
uvicorn app.main:app --reload
```

MCP servers (after MCP-0.2 lands the scaffold; STDIO locally, streamable HTTP in
deployment):

```bash
cd clinical-intelligence-mcp
python -m venv .venv && .venv/Scripts/activate
pip install -e ".[dev]"
python -m servers.s02_literature.server
```

See each repository's `README.md` and `DEVELOPMENT.md` for details. Do not follow
a command that the scaffold does not support yet; check the repository
`PROGRESS.md` first.

## Contracts

Cross-repo models (`TenantContext`, `Plan`, `Citation`, `Provenance`, `Artifact`,
...) are defined by the versioned `cip-contracts` package (TRD section 1). Until
the package is published, canonical models are mirrored in `app/clinical/`
(backend) and `shared/schemas/` (MCP); keep them in sync and pin semver ranges
when the package lands.

Documentation rule (D14): product and architecture docs live in `docs/` only.
Code repositories may contain only operating files (`README.md`, `AGENTS.md`,
`CLAUDE.md`, `DEVELOPMENT.md`, `PROGRESS.md`, `DECISIONS.md`, `HANDOFF.md`).
