# Clinical Intelligence Platform — Project Wiki

Welcome to the central engineering and delivery wiki for **CIP (Clinical Intelligence Platform)**.  
This repository replaces ADO / Jira by keeping **GitHub Issues**, the **Web Tracker UI**, **Excel (`exports/CIP_Project_Tracker.xlsx`)**, **Wiki**, and **Platform Documentation (`docs/`)** synchronized in one place.

> **Last synced:** `2026-12-03 19:48 UTC` (as of `2026-12-03`) · **Active Stage:** `S0` — Foundations & onboarding (`2026-12-01` → `2026-12-12`) · Gate: _Open_

### Overall Progress

| Overall % | Points Earned | Tasks Done | In Progress | Blocked | Overdue |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **0%** `░░░░░░░░░░░░░░` | **0.0 / 216** | **0 / 68** | 0 | 0 | 0 |

### Progress by Team Member

| Owner | Progress | % | Points (Earned / Total) | Done | In Progress | Blocked |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Ruthravarshan** | `░░░░░░░░░░░░` | 0% | 0.0 / 68 | 0 / 21 | 0 | 0 |
| **Gopikasri** | `░░░░░░░░░░░░` | 0% | 0.0 / 74 | 0 / 23 | 0 | 0 |
| **Dharshini** | `░░░░░░░░░░░░` | 0% | 0.0 / 74 | 0 / 24 | 0 | 0 |

### Delivery Stages (`S0`–`S6`)

| Stage | Name | Dates | Progress | % | Points | Done / Tasks | Gate Status |
| :---: | :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **S0** | [Foundations & onboarding](wiki/Stages-and-Exit-Gates.md#s0) | `2026-12-01` → `2026-12-12` | `░░░░░░░░░░` | 0% | 0.0 / 24 | 0 / 11 | Open |
| **S1** | [Contracts & walking skeleton](wiki/Stages-and-Exit-Gates.md#s1) | `2026-12-14` → `2026-12-26` | `░░░░░░░░░░` | 0% | 0.0 / 25 | 0 / 11 | Open |
| **S2** | [PubMed MCP server v1](wiki/Stages-and-Exit-Gates.md#s2) | `2026-12-28` → `2027-01-15` | `░░░░░░░░░░` | 0% | 0.0 / 30 | 0 / 9 | Open |
| **S3** | [AI assistant on PubMed](wiki/Stages-and-Exit-Gates.md#s3) | `2027-01-18` → `2027-02-05` | `░░░░░░░░░░` | 0% | 0.0 / 30 | 0 / 9 | Open |
| **S4** | [MVP hardening & deploy (v0.1)](wiki/Stages-and-Exit-Gates.md#s4) | `2027-02-08` → `2027-02-19` | `░░░░░░░░░░` | 0% | 0.0 / 21 | 0 / 9 | Open |
| **S5** | [Multiple MCP servers](wiki/Stages-and-Exit-Gates.md#s5) | `2027-02-22` → `2027-04-02` | `░░░░░░░░░░` | 0% | 0.0 / 45 | 0 / 10 | Open |
| **S6** | [Multiple tools & integrations](wiki/Stages-and-Exit-Gates.md#s6) | `2027-04-05` → `2027-05-14` | `░░░░░░░░░░` | 0% | 0.0 / 41 | 0 / 9 | Open |

### Needs Attention (Blocked / Overdue)

_Nothing is currently blocked or overdue._

### Open Decisions & Risks (11 open / 11 total)

| # | Type | Item | Blocks | Owner | Needed By | Status |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| **Q7** | Decision | Shared team mailbox for API registrations and User-Agent contact | MCP-0.1 | Programme manager | `2026-12-05` | Open |
| **Q8** | Decision | Sign-off on Cloudflare Pages + Render Free instead of Vercel | FE-4.1, BE-4.1 | Programme manager | `2026-12-12` | Open |
| **Q10** | Decision | LLM route and pinned model (free Gemini tier is public-data-only) | BE-3.1, BE-3.2, all of S3 | Architecture lead | `2027-01-15` | Open |
| **Q9** | Decision | InfoSec approval of cloud vendors and allowed data classes | BE-4.3; any non-public data | IT / CISO | `2027-02-05` | Open |
| **IDP** | Decision | Identity provider for OIDC login | FE-6.1, BE-6.3 | IT | `2027-03-15` | Open |
| **R1** | Risk | Freshers underestimate tasks; stages slip (mitigation: weekly re-plan, cut scope not quality) | All stages | Gopikasri + Dharshini | `—` | Open |
| **R2** | Risk | Frontend waits for endpoints (mitigation: MSW mock API, FE-2.3) | FE-2.x, FE-3.x | Ruthravarshan | `—` | Open |
| **R3** | Risk | Corporate proxy blocks PubMed / Postgres ports (mitigation: CA bundle; run jobs in GitHub Actions) | S0-S2 | Dharshini | `—` | Open |
| **R4** | Risk | NCBI rate limit 429 (mitigation: API key, rate limiter, cache) | MCP-2.x | Gopikasri | `—` | Open |
| **R5** | Risk | LLM invents citations (mitigation: citation lock BE-3.4 + golden eval MCP-4.1) | S3-S4 | Dharshini | `—` | Open |
| **R6** | Risk | One person away for a week (mitigation: cross-repo work, PR test notes) | Any | All | `—` | Open |

---

## Detailed Wiki Pages

| Page | What's Inside |
| :--- | :--- |
| **[Stages & Exit Gates](Stages-and-Exit-Gates)** | Stage-by-stage schedule (`S0`–`S6`), goals, exit criteria, gate sign-off status, and task breakdown |
| **[Full Task Backlog](Task-Backlog)** | Complete 68-task (216-point) delivery backlog grouped by stage |
| **[Team Ownership & Workflow](Team-Ownership-and-Workflow)** | Per-person task queues (`Ruthravarshan`, `Gopikasri`, `Dharshini`), Definition of Done, branching & PR rules |
| **[Risks & Decisions](Risks-and-Decisions)** | Open architectural/IT decisions (`Q7`–`Q10`, `IDP`) and project risks (`R1`–`R6`) with mitigations |
| **[Excel & GitHub Sync Guide](Excel-and-GitHub-Sync-Guide)** | Exact SOP for updating tasks via Excel, Web UI, or GitHub Issues without conflicts |
| **[Architecture & Docs Index](Architecture-and-Docs-Index)** | Map to BRD, TRD, Architecture, 16 MCP Server Specs (`s01`–`s16`), Deployment, and Team Guide |
