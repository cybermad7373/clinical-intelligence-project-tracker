# PROGRESS.md - CIP workspace status

Last updated: 2026-12-04
Source of truth for tasks: `clinical-intelligence-project-tracker/data/tasks.json`
and the GitHub issues synced from it. This file is a snapshot; when it disagrees
with the tracker, the tracker wins and this file is corrected.

## Snapshot by repository

| Repository | Branch | State | Next |
|---|---|---|---|
| `clinical-intelligence-frontend` | `dev` | Scaffolded React 18 + TS + Vite app, Tailwind, Zustand, TanStack Query, React Router; CI; Search, Assistant, Home and About pages; Publication drawer; Vitest tests; sample data. FE-1.2 health widget is on an unmerged branch (`aecc377`) | Finish FE-0.2 review; review/merge FE-1.2; add MSW when the endpoint contract exists |
| `clinical-intelligence-backend` | `dev` | Directory skeleton merged (`app/api`, `app/core`, `app/llm`, `app/rag`, `app/services`). All committed source files are 0 bytes; no pyproject/CI/Dockerfile | BE-0.1: make it runnable (`/docs`, `/health`) |
| `clinical-intelligence-mcp` | `dev` | Structure merge (PR #1) with empty `requirements.txt` and s01/s02/s03/s08 `server.py` placeholders; README documents the layout; no shared/registry/probe | MCP-0.2: complete `shared/`, `registry/`, probe and pyproject |
| `clinical-intelligence-project-tracker` | `main` | Live tracker, data, wiki, docs, team guide; shared setup files added | Keep task data, Excel, README and wiki in sync |
| `docs/` | n/a | BRD, TRD, architecture complete | Update when contracts or decisions change |

## S0 board (2026-12-01 to 2026-12-12)

Tracker status is shown first; code evidence is shown separately because the
tracker has not been updated since the first scaffold merges.

| ID | Owner | Task | Tracker | Code evidence |
|---|---|---|---|---|
| FE-0.1 | Ruthravarshan | Scaffold React + TS + Vite, ESLint, Prettier, structure | Not started | Scaffold merged (`63c5e65`) |
| FE-0.2 | Ruthravarshan | UI kit and wireframes for Search, Publication detail, Assistant | Not started | Wireframe pages merged (`9ed7153`) |
| FE-0.3 | Ruthravarshan | Frontend CI: lint, type-check, Vitest on every PR | Not started | CI workflow merged; runs on push/PR |
| BE-0.1 | Gopikasri | Scaffold FastAPI: pyproject, ruff, mypy, pytest, Dockerfile | Not started | Directory skeleton only; files empty |
| BE-0.2 | Gopikasri | Backend CI: lint, tests, Docker build | Not started | Not started |
| BE-0.3 | Dharshini | Hello-world FastMCP server called from Python | Not started | Not started |
| MCP-0.1 | Gopikasri | Register NCBI API key; add to `.env.example` | Not started | Not started; Q7 contact email blocks it |
| MCP-0.2 | Dharshini | Scaffold MCP repo: `shared/`, `servers/`, `registry/` | Not started | Structure merged; empty files; shared/registry/probe still missing; critical path |
| MCP-0.3 | Dharshini | MCP CI: lint, tests, nightly probe | Not started | Not started |
| MCP-0.4 | Gopikasri | PubMed esearch/efetch spike with fixtures | Not started | Not started |
| OPS-0.1 | Dharshini | Branch protection, PR template, CODEOWNERS | Not started | Rules active on all 3 repos (export in `shared_folder/root/repo-rulesets.json`); PR templates added; CODEOWNERS not verified |

Overall tracker: 0 of 68 tasks Done (0 of 216 points). S0: 0 of 11 Done.

## What changed on 2026-12-04

- Added operating files to every repository: `AGENTS.md`, `CLAUDE.md`,
  `DEVELOPMENT.md`, `PROGRESS.md`, `DECISIONS.md`, `HANDOFF.md` and a PR
  template.
- Filled the empty backend README; created the MCP README.
- Installed root-level files at `D:\CIP` and tracked distribution copies in
  `clinical-intelligence-project-tracker/shared_folder/` (the workspace root is
  not a git repository).
- No product code changed.

## Next five actions

1. Dharshini: MCP-0.2 - scaffold the MCP repository and registry layout.
2. Gopikasri: BE-0.1 - fill the backend skeleton and make `/docs` and `/health`
   run; add lint/type/test tooling.
3. Gopikasri: resolve Q7 contact email and register the NCBI key (MCP-0.1).
4. Gopikasri: MCP-0.4 - record PubMed fixtures.
5. Dharshini: OPS-0.1 - apply the rulesets and CODEOWNERS to all three repos.

## Blockers and risks

| Item | Impact | Mitigation |
|---|---|---|
| Tracker shows all S0 tasks Not started while FE work is merged | Progress visibility is wrong | Update tracker status and actual dates this week |
| Backend files are empty | No runnable backend; FE cannot integrate | BE-0.1 is the critical path |
| MCP scaffold incomplete | PubMed slice cannot start | Complete MCP-0.2 |
| Q7 shared contact email not confirmed | API registrations and User-Agent contact blocked | Programme manager decision |
| Q10 LLM route not decided | S3 blocked; vector dimension and privacy posture unknown | Decide before 2027-01-15 |
| Corporate proxy blocks source calls | Local probes fail | Run probes in GitHub Actions; configure CA |
| One person owns each repo | Single point of failure | Cross-review and handoff files |

## Update protocol

At the end of a session or PR:

1. Update the snapshot and S0 board if the state changed.
2. Update the tracker first (status, actual end date, PR link); then mirror the
   summary here.
3. Add a one-line entry under "What changed" with the date.
4. Keep this file under one screen per section; detail belongs in the repository
   `PROGRESS.md` or the tracker.
