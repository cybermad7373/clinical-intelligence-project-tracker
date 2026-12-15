# PROGRESS.md - clinical-intelligence-project-tracker

Last updated: 2026-12-15
Owner: shared / stage lead

## Snapshot

| Item | State |
|---|---|
| Branch | `main` |
| Live tracker | Active (GitHub Pages) |
| Tasks | 68 total, 20 Done, 4 In progress, 63.4 / 216 points (29%) |
| S0 | 11 tasks, 5 Done, 2 In progress |
| Excel | Two-way synced |
| Wiki and README | Generated from `data/*.json` |
| Docs | Team guide, MCP docs, server pages present |
| Shared setup files | Added under `shared_folder/` |
| Open decisions | Q1-Q10; Q7, Q8, Q9, Q10 block S0-S3 work |

## S0 board

| ID | Owner | Task | Status |
|---|---|---|---|
| FE-0.1 | Ruthravarshan | Scaffold frontend | Done (PR #1) |
| FE-0.2 | Ruthravarshan | UI kit and wireframes | Done (PR #1, PR #4) |
| FE-0.3 | Ruthravarshan | Frontend CI | Done (active on `dev`) |
| BE-0.1 | Gopikasri | Backend scaffold | Done (PR #3) |
| BE-0.2 | Gopikasri | Backend CI | Not started |
| BE-0.3 | Dharshini | Hello-world FastMCP spike | Not started |
| MCP-0.1 | Gopikasri | NCBI key and `.env.example` | Not started; Q7 blocks |
| MCP-0.2 | Dharshini | MCP scaffold and registry | Done (PR #3) |
| MCP-0.3 | Dharshini | MCP CI and nightly probe | In progress (CI active; nightly probe pending) |
| MCP-0.4 | Gopikasri | PubMed fixtures | Not started |
| OPS-0.1 | Dharshini | Branch protection, PR template, CODEOWNERS | In progress (rulesets & PR templates active; CODEOWNERS pending) |

The tracker is the source of truth. This table reflects the last known state and
flags the known drift between code and task status.

## What changed on 2026-12-04

- Added `shared_folder/` with root-level agent setup files and a placement guide.
- Added operating files to all repositories (AGENTS, CLAUDE, DEVELOPMENT,
  PROGRESS, DECISIONS, HANDOFF, PR templates).
- Filled the empty backend README and created the MCP README.
- No changes to `data/*.json`, so the generated README and wiki are unchanged.

## Next

1. Update task statuses to match merged code: FE-0.1, FE-0.2, FE-0.3, and the
   backend structure task.
2. Rebuild the workbook, README and wiki after the status update.
3. Apply branch protection and CODEOWNERS (OPS-0.1).
4. Keep the tracker and root `PROGRESS.md` aligned at the Friday review.
5. Track Q7 and Q10 to resolution; they are on the critical path.

## Blockers and risks

| Item | Impact | Mitigation |
|---|---|---|
| Task status drift | The dashboard understates progress | Update the tracker this week |
| Q7 shared contact email | MCP registrations blocked | Programme manager decision |
| Q10 LLM route | S3 blocked | Architecture decision by 2027-01-15 |
| Q8/Q9 free stack and InfoSec | Deployment blocked | Programme manager and IT/CISO |
| Generated file edits | Workflows overwrite or break | Always run the build scripts |

## Update protocol

This file is a tracker-repo snapshot, not the plan. Update it when the repo
structure, workflows or shared files change. Plan status stays in
`data/tasks.json`; do not duplicate it here beyond the S0 summary.
