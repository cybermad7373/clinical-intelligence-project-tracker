# PROGRESS.md - clinical-intelligence-project-tracker

Last updated: 2026-12-13
Owner: shared / stage lead
Branch: `dev` (integration); `main` publishes GitHub Pages

## Snapshot

| Item | State |
|---|---|
| Branch | `dev`; `main` is the published branch |
| Live tracker | Serves `main`; a `dev` push does not publish |
| Tasks | 96 total, 7 Done, 366 points |
| Overall | 10% (37.6 / 366 points) |
| S0 | 11 tasks, 24 points, 2 Done |
| S6 | 37 tasks, 191 points (complete POC add-on) |
| Excel | Two-way synced |
| Wiki and README | Generated from `data/*.json` |
| Docs | Team guide, MCP docs, server pages present |
| Shared setup files | Added under `shared_folder/` |
| Open decisions | Q7-Q11; Q7, Q8, Q9, Q10 block S0-S3 work |

## S0 board

| ID | Owner | Task | Status |
|---|---|---|---|
| FE-0.1 | Ruthravarshan | Scaffold frontend | Done 100 |
| FE-0.2 | Ruthravarshan | UI kit and wireframes | In progress 70 |
| FE-0.3 | Ruthravarshan | Frontend CI | Done 100 |
| BE-0.1 | Gopikasri | Backend scaffold | In progress 25 (structure merged; files empty) |
| BE-0.2 | Gopikasri | Backend CI | Not started |
| BE-0.3 | Dharshini | Hello-world FastMCP spike | Not started |
| MCP-0.1 | Gopikasri | NCBI key and `.env.example` | Not started; Q7 blocks |
| MCP-0.2 | Dharshini | MCP scaffold and registry | In progress 30 (structure merged; shared/registry/probe missing; critical path) |
| MCP-0.3 | Dharshini | MCP CI and nightly probe | Not started |
| MCP-0.4 | Gopikasri | PubMed fixtures | Not started |
| OPS-0.1 | Dharshini | Branch protection, PR template, CODEOWNERS | In progress 60 (rules active with 1 required approval; CODEOWNERS not verified) |

The tracker is the source of truth. This table reflects the last known state and
flags the known drift between code and task status.

## What changed on 2026-12-13

- Branch policy: the three code repositories now allow direct pushes to `dev`
  from any team member, with force-push and branch deletion still blocked; `main`
  stays PR-only with one approving review (A13 supersedes the direct-push clause
  of A12). Tracker plan changes remain PR-only (T15). No task or code changes.
- Announced the change in GitHub Discussions (Announcements, #98); Discussions is
  now enabled on the tracker repository. The three code repositories still have
  Discussions disabled.

## What changed on 2026-12-09

- Branch policy set to moderate on the three code repositories: PRs need one
  approving review, stale approvals are dismissed on push, and direct pushes to
  `dev`/`main` stay blocked. Tracker plan changes are PR-only (T15).
- Frontend progress synced: S1-S3 core merged (PR #4) makes FE-1.1, FE-1.2,
  FE-2.2, FE-3.2 and FE-3.3 Done; FE-2.1, FE-2.3, FE-3.1, FE-4.1, FE-4.2 and
  FE-4.3 are In progress. Overall is 10% (37.6 / 366).

## What changed on 2026-12-06

- Removed planned, actual and due dates from tasks, stages, risks and all views.
  Status is now overall points-weighted % only.
- Repurposed S6 as "Complete POC add-on" and pre-loaded the full 16-server POC
  backlog: 28 new tasks, 150 points. Total is 96 tasks / 366 points.
- Corrected statuses to match merged code: FE-0.1 and FE-0.3 Done; FE-0.2,
  FE-1.1, FE-1.2, BE-0.1, MCP-0.2 and OPS-0.1 In progress.
- Added risks R7-R10 and open question Q11 (second pod).
- Added tracker integration rules: `dev` integrates, `main` publishes, and no
  date fields return.

## Next

1. Rebuild the workbook, README, wiki and team-guide plan data.
2. Verify every generated view shows overall % and no per-task dates.
3. Push the migration to `dev`; promote to `main` only when the stage lead asks.
4. Apply CODEOWNERS (OPS-0.1) and keep the critical path moving: MCP-0.2,
   BE-0.1, MCP-0.1/MCP-0.4, OPS-0.1.
5. Track Q7, Q8, Q9, Q10 and Q11 to resolution; Q7 and Q10 are on the critical
   path.

## Blockers and risks

| Item | Impact | Mitigation |
|---|---|---|
| Q7 shared contact email | MCP registrations blocked | Programme manager decision |
| Q10 LLM route | S3 blocked | Architecture decision |
| Q8/Q9 free stack and InfoSec | Deployment blocked | Programme manager and IT/CISO |
| POC breadth | 16 servers may dilute quality | 2-3 tools per server; WIP=1 |
| Generated file edits | Workflows overwrite or break | Always run the build scripts |

## Update protocol

This file is a tracker-repo snapshot, not the plan. Update it when the repo
structure, workflows or shared files change. Plan status stays in
`data/tasks.json`; do not duplicate it here beyond the S0 summary.
