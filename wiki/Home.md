# Clinical Intelligence Platform — Project Wiki

Welcome to the central engineering and delivery wiki for **CIP (Clinical Intelligence Platform)**.  
This repository replaces ADO / Jira by keeping **GitHub Issues**, the **Web Tracker UI**, **Excel (`exports/CIP_Project_Tracker.xlsx`)**, **Wiki**, and **Platform Documentation (`docs/`)** synchronized in one place.

> **Last synced:** `2026-12-09 04:51 UTC` · **Active Stage:** `S0` — Foundations and onboarding · Gate: _Open_

### Overall Progress

| Overall % | Points Earned | Tasks Done | In Progress | Blocked |
| :---: | :---: | :---: | :---: | :---: |
| **10%** `█░░░░░░░░░░░░░` | **37.6 / 366** | **7 / 96** | 10 | 0 |

### Progress by Team Member

| Owner | Progress | % | Points (Earned / Total) | Done | In Progress | Blocked |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Ruthravarshan** | `█████░░░░░░░` | 40% | 35.4 / 89 | 7 / 27 | 7 | 0 |
| **Gopikasri** | `░░░░░░░░░░░░` | 1% | 0.8 / 133 | 0 / 32 | 1 | 0 |
| **Dharshini** | `░░░░░░░░░░░░` | 1% | 1.5 / 144 | 0 / 37 | 2 | 0 |

### Delivery Stages (`S0`–`S6`)

| Stage | Name | Progress | % | Points | Done / Tasks | Gate Status |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: |
| **S0** | [Foundations and onboarding](wiki/Stages-and-Exit-Gates.md#s0) | `████░░░░░░` | 39% | 9.3 / 24 | 2 / 11 | Open |
| **S1** | [Contracts and walking skeleton](wiki/Stages-and-Exit-Gates.md#s1) | `██░░░░░░░░` | 24% | 6.0 / 25 | 2 / 11 | Open |
| **S2** | [PubMed MCP server v1](wiki/Stages-and-Exit-Gates.md#s2) | `███░░░░░░░` | 29% | 8.8 / 30 | 1 / 9 | Open |
| **S3** | [AI assistant on PubMed](wiki/Stages-and-Exit-Gates.md#s3) | `███░░░░░░░` | 31% | 9.2 / 30 | 2 / 9 | Open |
| **S4** | [MVP hardening and deploy (v0.1)](wiki/Stages-and-Exit-Gates.md#s4) | `██░░░░░░░░` | 20% | 4.2 / 21 | 0 / 9 | Open |
| **S5** | [Multiple MCP servers](wiki/Stages-and-Exit-Gates.md#s5) | `░░░░░░░░░░` | 0% | 0.0 / 45 | 0 / 10 | Open |
| **S6** | [Complete POC add-on](wiki/Stages-and-Exit-Gates.md#s6) | `░░░░░░░░░░` | 0% | 0.0 / 191 | 0 / 37 | Open |

### Needs Attention (Blocked)

_Nothing is currently blocked._

### Open Decisions & Risks (15 open / 15 total)

| # | Type | Item | Blocks | Owner | Status |
| :---: | :---: | :--- | :--- | :--- | :---: |
| **Q7** | Decision | Shared team mailbox for API registrations and User-Agent contact | MCP-0.1 | Programme manager | Open |
| **Q8** | Decision | Sign-off on Cloudflare Pages + Render Free instead of Vercel | FE-4.1, BE-4.1 | Programme manager | Open |
| **Q10** | Decision | LLM route and pinned model (free Gemini tier is public-data-only) | BE-3.1, BE-3.2, all of S3 | Architecture lead | Open |
| **Q9** | Decision | InfoSec approval of cloud vendors and allowed data classes | BE-4.3; any non-public data | IT / CISO | Open |
| **IDP** | Decision | Identity provider for OIDC login | FE-6.1, BE-6.3 | IT | Open |
| **R1** | Risk | Freshers underestimate tasks; work slips (mitigation: weekly re-plan, cut scope not quality) | All stages | Gopikasri + Dharshini | Open |
| **R2** | Risk | Frontend waits for endpoints (mitigation: MSW mock API, FE-2.3) | FE-2.x, FE-3.x | Ruthravarshan | Open |
| **R3** | Risk | Corporate proxy blocks PubMed / Postgres ports (mitigation: CA bundle; run jobs in GitHub Actions) | S0-S2 | Dharshini | Open |
| **R4** | Risk | NCBI rate limit 429 (mitigation: API key, rate limiter, cache) | MCP-2.x | Gopikasri | Open |
| **R5** | Risk | LLM invents citations (mitigation: citation lock BE-3.4 + golden eval MCP-4.1) | S3-S4 | Dharshini | Open |
| **R6** | Risk | One person away for a week (mitigation: cross-repo work, PR test notes) | Any | All | Open |
| **R7** | Risk | POC breadth is underestimated across 16 servers (mitigation: 2-3 tools per server, WIP=1, explicit POC cut line) | S6, all POC servers | Gopikasri + Dharshini | Open |
| **R8** | Risk | Source quotas, keys or terms block POC tools (mitigation: fixtures/synthetic fallback, Tier X link-out, key register) | MCP-6.x | Gopikasri | Open |
| **R9** | Risk | s16 write actions execute unintentionally (mitigation: one-time payload-hash token, simulated adapters, audit, no auto-execute) | MCP-6.15, BE-6.7 | Dharshini | Open |
| **R10** | Risk | Scope drifts from POC to production (mitigation: full tool catalogues, licensed sources and certification remain out of POC scope) | S6 | Stage lead | Open |

### Recent Activity

- `2026-12-06 12:00` **Plan migration** on `FE-0.1`: Status: Done (100%). Merged scaffold (PR #1). Tracker status corrected; no calendar dates retained.
- `2026-12-06 12:00` **Plan migration** on `FE-0.2`: Status: In progress (70%). Wireframe pages and drawer merged; UI kit review still open.
- `2026-12-06 12:00` **Plan migration** on `FE-0.3`: Status: Done (100%). CI workflow merged and active on dev.
- `2026-12-06 12:00` **Plan migration** on `FE-1.1`: Status: In progress (60%). App shell, routes and theme exist; S1 route polish remains.
- `2026-12-06 12:00` **Plan migration** on `FE-1.2`: Status: In progress (80%). PR #2 CI green; status widget not merged yet.
- `2026-12-06 12:00` **Plan migration** on `BE-0.1`: Status: In progress (25%). Directory structure merged; source files are still empty placeholders.
- `2026-12-06 12:00` **Plan migration** on `MCP-0.2`: Status: In progress (30%). Structure merged with placeholders; shared/, registry/ and probe are still missing.
- `2026-12-06 12:00` **Plan migration** on `OPS-0.1`: Status: In progress (60%). Rulesets active on all three repos; CODEOWNERS not verified.

---

## Detailed Wiki Pages

| Page | What's Inside |
| :--- | :--- |
| **[Stages & Exit Gates](Stages-and-Exit-Gates)** | Stage-by-stage progression (`S0`–`S6`), goals, exit criteria, gate sign-off status, and task breakdown |
| **[Full Task Backlog](Task-Backlog)** | Complete 96-task (366-point) delivery backlog grouped by stage |
| **[Team Ownership & Workflow](Team-Ownership-and-Workflow)** | Per-person task queues (`Ruthravarshan`, `Gopikasri`, `Dharshini`), Definition of Done, branching & PR rules |
| **[Risks & Decisions](Risks-and-Decisions)** | Open architectural/IT decisions (`Q7`–`Q11`, `IDP`) and project risks (`R1`–`R10`) with mitigations |
| **[Excel & GitHub Sync Guide](Excel-and-GitHub-Sync-Guide)** | Exact SOP for updating tasks via Excel, Web UI, or GitHub Issues without conflicts |
| **[Architecture & Docs Index](Architecture-and-Docs-Index)** | Map to BRD, TRD, Architecture, 16 MCP Server Specs (`s01`–`s16`), Deployment, and Team Guide |
