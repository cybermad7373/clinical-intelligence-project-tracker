# DECISIONS.md - CIP decision log

This is the short decision register for the workspace. The authoritative platform
register is `clinical-intelligence-project-tracker/docs/07-decisions-and-open-questions.md`.
When a decision changes, add a new row; never rewrite history.

Statuses: `Accepted`, `Superseded`, `Proposed`, `Open`.

## Operating decisions

| ID | Date | Decision | Status | Rationale |
|---|---|---|---|---|
| A1 | 2026-12-04 | The workspace root owns an `AGENTS.md` orchestrator; each repository owns a scoped `AGENTS.md`; `CLAUDE.md` imports the same rules | Accepted | One rule set, discovered by every agent, no duplicated instructions |
| A2 | 2026-12-04 | Each repository maintains `PROGRESS.md`, `DECISIONS.md` and `HANDOFF.md`; the root maintains workspace versions | Accepted | State, rationale and next-session context survive a context reset |
| A3 | 2026-12-04 | Markdown-only operating files may be fast-tracked during S0 when the owner asks; if the live ruleset blocks a direct push, use a short PR | Superseded by A12 | Removes setup friction without bypassing branch protection |
| A4 | 2026-12-04 | The tracker remains the task source of truth; `PROGRESS.md` is a snapshot that cites task IDs | Accepted | Avoids two conflicting boards |
| A5 | 2026-12-04 | D14 is narrowed: product and architecture docs stay in root `docs/`; repositories may contain only operating files (`README`, `AGENTS`, `CLAUDE`, `DEVELOPMENT`, `PROGRESS`, `DECISIONS`, `HANDOFF`, GitHub templates) | Accepted | Agents need local instructions without creating a second docs tree |
| A6 | 2026-12-04 | The frontend keeps Tailwind CSS, React Router and lucide-react from its scaffold, in addition to the documented TanStack Query, Zustand and Radix stack | Accepted | Working scaffold; revisit only if it conflicts with the design-system requirements |
| A7 | 2026-12-04 | The backend skeleton merged with empty files is treated as structure only, not as implemented functionality | Accepted | Prevents agents from assuming working code; BE-0.1 completes it |
| A8 | 2026-12-04 | The tracker uses `main` for these files; the three code repositories use `dev` | Superseded by A9 | The tracker site, workflows and generated dashboard are built from `main` |
| A9 | 2026-12-06 | The tracker integrates on `dev`; `main` is publish-only for GitHub Pages. Direct `dev` pushes only when the stage lead explicitly asks; never direct to `main` | Accepted | Keeps generated churn off the published branch |
| A10 | 2026-12-06 | The tracker has no planned start/end, actual-end, due or needed-by dates. Progress is the points-weighted overall percentage only | Accepted | Removes schedule noise; status is the single measure |
| A11 | 2026-12-06 | S6 is the complete POC add-on: all 16 servers with 2-3 real tools each, a manifest, a seeded backend path, a UI surface and a side-by-side test | Accepted | A demonstrable POC beats a broad but shallow catalogue |
| A12 | 2026-12-09 | Moderate branch policy: a PR into `dev` or `main` requires one approving review; stale approvals are dismissed on push; direct pushes are blocked on the three code repositories. Supersedes A3 and the direct-`dev` clause of A9 | Accepted | The lenient profile allowed merges with zero approvals; strict extras (code owners, last-push approval, thread resolution) stay deferred |
| A13 | 2026-12-13 | Direct pushes are allowed to `dev` on the three code repositories for any team member; `dev` keeps force-push and branch deletion protection. `main` stays PR-only with one approving review. Supersedes the direct-push clause of A12 | Accepted | The review gate blocked routine `dev` integration; opening `dev` while guarding history keeps momentum without risking `main` |

## Inherited platform decisions (do not reopen without new information)

Source: `docs/07-decisions-and-open-questions.md`.

| ID | Decision | Status |
|---|---|---|
| D1 | 16 logical servers, grouped into 3 deployables by risk: public read, tenant read, write | Accepted |
| D2 | 8-15 LLM-visible tools per server; prefer extending parameters over adding tools | Accepted |
| D3 | Cross-server workflows live in the backend, not in a separate MCP server | Accepted |
| D4 | Python, official MCP SDK and `httpx`; PMC blocks `requests` | Accepted |
| D5 | Full User-Agent with contact on every source call | Accepted |
| D6 | Bulk T3 sources load into Postgres and are queried locally | Accepted |
| D7 | Benchmarks run on the AACT snapshot only | Accepted |
| D8 | No captcha bypass, no scraping against robots.txt or terms | Accepted |
| D9 | ICD-11 runs as WHO's local container | Accepted |
| D10 | tx.fhir.org is dev only; production terminology is self-hosted | Accepted |
| D11 | PMC OA Web Service replaced by OAI-PMH + BioC + PMC Article Datasets | Accepted |
| D12 | Pharmacovigilance outputs carry a non-removable server-side disclaimer | Accepted |
| D13 | Licensed adapters are built behind flags and invisible until `status=active` | Accepted |
| D14 | All product documentation lives in the root `docs/`; see A5 for the carve-out | Accepted |
| D15 | `registry/sources.yaml` and `registry/credentials.yaml` are the source of truth; docs 03/04 are generated | Accepted |
| D16 | Free-only P0: Cloudflare Pages, Render Free, Supabase Free x2, Upstash Free, GitHub Actions; no Vercel Hobby | Accepted |
| D17 | Two Supabase projects: `cip-app` (tenant data) and `cip-reference` (public bulk) | Accepted |
| D18 | P0 search is pgvector halfvec + Postgres FTS with RRF | Accepted |
| D19 | P0 runs MCP tools in-process (`CIP_MCP_TRANSPORT=inproc`); 3 HTTP deployables with mTLS in P1 | Accepted |
| D20 | Heavy jobs run on GitHub Actions; short jobs via pgmq + pg_cron -> backend | Accepted |
| D21 | AACT is queried directly; only date-stamped aggregates are stored | Accepted |
| D22 | P0 holds public data and synthetic documents only | Accepted |

## Open questions

Source: `docs/07-decisions-and-open-questions.md`.

| ID | Question | Owner | Status |
|---|---|---|---|
| Q1 | Buy WHO ICTRP weekly files? | Sponsor | Open |
| Q2 | Apply for SNOMED CT via India NRC and which other countries? | Data governance | Open |
| Q3 | Buy MedDRA for the safety package? | PV lead | Open |
| Q4 | Apply for NICE syndication? | Sponsor + legal | Open |
| Q5 | Which deployment model first, SaaS or VPC? | IT / CISO | Open |
| Q6 | Pilot customer and its CTMS/EDC/eTMF vendors? | Product | Open |
| Q7 | Shared mailbox for API registrations and User-Agent contact | Programme manager | Open; blocks MCP-0.1 |
| Q8 | Accept Cloudflare Pages + Render Free instead of Vercel? | Programme manager | Open |
| Q9 | InfoSec approval for vendors and allowed data classes | IT / CISO | Open |
| Q10 | LLM route and pinned model | Architecture lead | Open; blocks S3 |
| Q11 | Second pod / additional headcount for the POC | Stage lead | Open |

## Local decision logs

Repository-specific decisions live in each repository's `DECISIONS.md`:
`clinical-intelligence-backend`, `clinical-intelligence-frontend`,
`clinical-intelligence-mcp`, `clinical-intelligence-project-tracker`.

## Template

```markdown
| ID | Date | Decision | Status | Rationale |
|---|---|---|---|---|
| A12 | YYYY-MM-DD | What was decided | Accepted / Proposed / Superseded | Why, and what it replaces |
```
