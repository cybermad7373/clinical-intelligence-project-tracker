# DECISIONS.md - clinical-intelligence-project-tracker

Tracker-specific decisions. Platform decisions are in the root `DECISIONS.md`.
Add a row; never rewrite history. Statuses: Accepted, Superseded, Proposed.

## Local decisions

| ID | Date | Decision | Status | Rationale |
|---|---|---|---|---|
| T1 | 2026-12-04 | `data/*.json` is the canonical task source; the workbook, web UI and issues are mirrors | Accepted | One machine-readable source; every surface rebuilds from it |
| T2 | 2026-12-04 | `README.md` dashboard and `wiki/*.md` are generated | Accepted | Prevent drift across three views |
| T3 | 2026-12-04 | The Excel workbook is a supported two-way edit surface | Accepted | The team wants spreadsheet editing without Jira/ADO |
| T4 | 2026-12-04 | GitHub Issues mirror tasks two-way, matched by task ID | Accepted | Work happens in GitHub; no separate tool |
| T5 | 2026-12-04 | Fixed task vocabulary: FE/BE/MCP/OPS IDs, S0-S6, four statuses, five repos, 1/2/3/5/8 points | Accepted | Scripts, labels and UI depend on it |
| T6 | 2026-12-04 | The tracker uses `main`; the code repositories use `dev` | Accepted | Pages, workflows and generated dashboard build from `main` |
| T7 | 2026-12-04 | `shared_folder/` distributes root-level agent setup files; it is not product data | Accepted | The workspace root is not a git repository |
| T8 | 2026-12-04 | Generated commits use `[skip ci]` | Accepted | Prevents workflow loops |
| T9 | 2026-12-04 | Plan changes use PRs; stage lead approves | Accepted | Auditability and review |
| T10 | 2026-12-04 | `PROGRESS.md` and `HANDOFF.md` in this repo describe the tracker repo, not the programme plan | Accepted | The plan lives in data; avoid duplicate boards |

## Inherited decisions that shape this repo

| ID | Decision |
|---|---|
| D14 / A5 | Product docs in root `docs/`; operating files only in repos |
| D15 | Generated docs come from canonical data; never hand-edit |
| D16 | Free-only P0; GitHub Pages, Actions |
| A4 | The tracker is the task source of truth for every repository |

## Open questions

| ID | Question | Impact |
|---|---|---|
| Q7 | Shared contact email | MCP-0.1 and API registrations |
| Q8 | Cloudflare Pages + Render Free | Deployment tasks |
| Q9 | InfoSec approval and data classes | Non-public data |
| Q10 | LLM route and model | S3 |

## Template

```markdown
| T11 | YYYY-MM-DD | What was decided | Accepted | Why |
```
