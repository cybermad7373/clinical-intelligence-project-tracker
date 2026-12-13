# PROGRESS.md - CIP workspace status

Last updated: 2026-12-13
Source of truth for tasks: `clinical-intelligence-project-tracker/data/tasks.json`
and the GitHub issues synced from it. This file is a snapshot; when it disagrees
with the tracker, the tracker wins and this file is corrected.

## Snapshot by repository

| Repository | Branch | State | Next |
|---|---|---|---|
| `clinical-intelligence-frontend` | `dev` | S1-S3 frontend core merged on `dev` (PR #4): shell/routing, API client with health widget, literature search and publication drawer, assistant SSE UI, MSW mocks, 22 Vitest tests. FE-4.1 Cloudflare Pages config and FE-4.2 Playwright/axe sit on unmerged branches. Not wired to the real backend yet | Sign off FE-1.3 OpenAPI; wire Search/Assistant to the backend; merge FE-4.1/FE-4.2; write the demo script |
| `clinical-intelligence-backend` | `dev` | Directory skeleton merged (`app/api`, `app/core`, `app/llm`, `app/rag`, `app/services`). All committed source files are 0 bytes; no pyproject/CI/Dockerfile | BE-0.1: make it runnable (`/docs`, `/health`) |
| `clinical-intelligence-mcp` | `dev` | Structure merge (PR #1) with empty `requirements.txt` and s01/s02/s03/s08 `server.py` placeholders; README documents the layout; no shared/registry/probe | MCP-0.2: complete `shared/`, `registry/`, probe and pyproject |
| `clinical-intelligence-project-tracker` | `dev` -> `main` | 96 tasks / 366 points; 7 Done, 10 In progress; overall 10% (37.6 / 366). Tracker, Excel, wiki, docs and team guide updated date-free. `dev` integrates; `main` publishes | Commit and push to `dev`; keep generated files in sync |
| `docs/` | n/a | BRD, TRD, architecture complete | Update when contracts or decisions change |

## S0 board

| ID | Owner | Task | Status |
|---|---|---|---|
| FE-0.1 | Ruthravarshan | Scaffold React + TS + Vite, ESLint, Prettier, structure | Done 100 |
| FE-0.2 | Ruthravarshan | UI kit and wireframes for Search, Publication detail, Assistant | In progress 70 |
| FE-0.3 | Ruthravarshan | Frontend CI: lint, type-check, Vitest on every PR | Done 100 |
| BE-0.1 | Gopikasri | Scaffold FastAPI: pyproject, ruff, mypy, pytest, Dockerfile | In progress 25 (structure only; files empty) |
| BE-0.2 | Gopikasri | Backend CI: lint, tests, Docker build | Not started |
| BE-0.3 | Dharshini | Hello-world FastMCP server called from Python | Not started |
| MCP-0.1 | Gopikasri | Register NCBI API key; add to `.env.example` | Not started; Q7 contact email blocks it |
| MCP-0.2 | Dharshini | Scaffold MCP repo: `shared/`, `servers/`, `registry/` | In progress 30 (structure merged; shared/registry/probe missing; critical path) |
| MCP-0.3 | Dharshini | MCP CI: lint, tests, nightly probe | Not started |
| MCP-0.4 | Gopikasri | PubMed esearch/efetch spike with fixtures | Not started |
| OPS-0.1 | Dharshini | Branch protection, PR template, CODEOWNERS | In progress 60 (rules active with 1 required approval; CODEOWNERS not verified) |

Overall tracker: 7 of 96 tasks Done (37.6 of 366 points, 10%). S0: 2 of 11 Done.
S6 is the complete POC add-on: 37 tasks / 191 points across all 16 servers.

## What changed on 2026-12-13

- Branch policy relaxed on the three code repositories: `dev` now accepts direct
  pushes from any team member, while force-push and branch deletion stay blocked.
  `main` remains PR-only with one approving review (A13 supersedes the direct-push
  clause of A12). No code or contract changes.
- Announced the change to the team in GitHub Discussions on the tracker
  (Announcements, #98); Discussions is now enabled on the tracker repository.
  The three code repositories still have Discussions disabled.

## What changed on 2026-12-09

- Branch policy set to moderate on the three code repositories: PRs need one
  approving review, stale approvals are dismissed on push, and direct pushes to
  `dev`/`main` stay blocked. Direct-push exceptions removed from AGENTS,
  DEVELOPMENT and CONTRIBUTING (A12).
- Frontend progress synced to the repo: S1-S3 core merged (PR #4), so FE-1.1,
  FE-1.2, FE-2.2, FE-3.2 and FE-3.3 are Done; FE-2.1, FE-2.3, FE-3.1, FE-4.1,
  FE-4.2 and FE-4.3 are In progress. Overall is 10% (37.6 / 366).

## What changed on 2026-12-06

- Removed planned, actual and due dates from the tracker, workbook, wiki, README,
  web UI and team guide. Status is overall points-weighted % only.
- Repurposed S6 as "Complete POC add-on" and pre-loaded 28 POC tasks / 150 points:
  96 tasks / 366 points total.
- Corrected statuses to match merged code: FE-0.1 and FE-0.3 Done; FE-0.2,
  FE-1.1, FE-1.2, BE-0.1, MCP-0.2 and OPS-0.1 In progress.
- Added risks R7-R10 and open question Q11 (second pod).
- Set tracker integration on `dev`; `main` remains publish-only for Pages.

## Next five actions

1. Push the date-free tracker migration to `dev`; promote to `main` only when the
   stage lead asks.
2. Dharshini: MCP-0.2 - scaffold the MCP repository and registry layout.
3. Gopikasri: BE-0.1 - fill the backend skeleton and make `/docs` and `/health`
   run; add lint/type/test tooling.
4. Gopikasri: resolve Q7 contact email and register the NCBI key (MCP-0.1), then
   record PubMed fixtures (MCP-0.4).
5. Dharshini: OPS-0.1 - confirm CODEOWNERS on all three repos; moderate rulesets
   are active.

## Blockers and risks

| Item | Impact | Mitigation |
|---|---|---|
| Backend files are empty | No runnable backend; FE cannot integrate | BE-0.1 is the critical path |
| MCP scaffold incomplete | PubMed slice cannot start | Complete MCP-0.2 |
| Q7 shared contact email not confirmed | API registrations and User-Agent contact blocked | Programme manager decision |
| Q10 LLM route not decided | S3 blocked; vector dimension and privacy posture unknown | Architecture lead decision |
| Corporate proxy blocks source calls | Local probes fail | Run probes in GitHub Actions; configure CA |
| POC breadth across 16 servers | Quality can dilute | 2-3 tools per server; WIP=1; explicit POC cut line |
| One person owns each repo | Single point of failure | Cross-review and handoff files |

## Update protocol

At the end of a session or PR:

1. Update the snapshot and S0 board if the state changed.
2. Update the tracker first (status, points/percentage, PR link); then mirror the
   summary here.
3. Add a one-line entry under "What changed"; timestamps are audit data, not
   plan dates.
4. Keep this file under one screen per section; detail belongs in the repository
   `PROGRESS.md` or the tracker.
5. Do not add planned, actual, due or needed-by dates.
