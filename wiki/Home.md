# Clinical Intelligence Platform — Project Wiki

Welcome to the central engineering and delivery wiki for **CIP (Clinical Intelligence Platform)**.  
This repository replaces ADO / Jira by keeping **GitHub Issues**, the **Web Tracker UI**, **Excel (`exports/CIP_Project_Tracker.xlsx`)**, **Wiki**, and **Platform Documentation (`docs/`)** synchronized in one place.

> **Last synced:** `2026-12-15 13:43 UTC` (as of `2026-12-15`) · **Active Stage:** `S1` — Contracts & walking skeleton (`2026-12-14` → `2026-12-26`) · Gate: _Open_

### Overall Progress

| Overall % | Points Earned | Tasks Done | In Progress | Blocked | Overdue |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **41%** `██████░░░░░░░░` | **88.9 / 216** | **25 / 68** | 5 | 0 | 6 |

### Progress by Team Member

| Owner | Progress | % | Points (Earned / Total) | Done | In Progress | Blocked |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Ruthravarshan** | `████████████` | 97% | 65.9 / 68 | 18 / 21 | 2 | 0 |
| **Gopikasri** | `██░░░░░░░░░░` | 15% | 11.2 / 74 | 3 / 23 | 1 | 0 |
| **Dharshini** | `██░░░░░░░░░░` | 16% | 11.8 / 74 | 4 / 24 | 2 | 0 |

### Delivery Stages (`S0`–`S6`)

| Stage | Name | Dates | Progress | % | Points | Done / Tasks | Gate Status |
| :---: | :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **S0** | [Foundations & onboarding](wiki/Stages-and-Exit-Gates.md#s0) | `2026-12-01` → `2026-12-12` | `███████░░░` | 66% | 15.8 / 24 | 5 / 11 | Open |
| **S1** | [Contracts & walking skeleton](wiki/Stages-and-Exit-Gates.md#s1) | `2026-12-14` → `2026-12-26` | `██████░░░░` | 57% | 14.2 / 25 | 5 / 11 | Open |
| **S2** | [PubMed MCP server v1](wiki/Stages-and-Exit-Gates.md#s2) | `2026-12-28` → `2027-01-15` | `██████░░░░` | 57% | 17.0 / 30 | 5 / 9 | Open |
| **S3** | [AI assistant on PubMed](wiki/Stages-and-Exit-Gates.md#s3) | `2027-01-18` → `2027-02-05` | `███░░░░░░░` | 33% | 10.0 / 30 | 3 / 9 | Open |
| **S4** | [MVP hardening & deploy (v0.1)](wiki/Stages-and-Exit-Gates.md#s4) | `2027-02-08` → `2027-02-19` | `███░░░░░░░` | 30% | 6.4 / 21 | 2 / 9 | Open |
| **S5** | [Multiple MCP servers](wiki/Stages-and-Exit-Gates.md#s5) | `2027-02-22` → `2027-04-02` | `███░░░░░░░` | 29% | 13.0 / 45 | 3 / 10 | Open |
| **S6** | [Multiple tools & integrations](wiki/Stages-and-Exit-Gates.md#s6) | `2027-04-05` → `2027-05-14` | `███░░░░░░░` | 30% | 12.5 / 41 | 2 / 9 | Open |

### Needs Attention (Blocked / Overdue)

| ID | Stage | Task | Owner | Status | Due | Notes |
| :--- | :---: | :--- | :--- | :--- | :---: | :--- |
| `BE-0.2` | S0 | Backend CI: lint, tests, Docker build on every PR | Gopikasri | ⚪ Not started | `2026-12-12` | — |
| `MCP-0.1` | S0 | Register NCBI API key with shared contact email (Q7); add to .env.example | Gopikasri | ⚪ Not started | `2026-12-12` | — |
| `MCP-0.4` | S0 | Spike: call PubMed esearch/efetch with httpx; save sample responses as fixtures | Gopikasri | ⚪ Not started | `2026-12-12` | — |
| `MCP-0.3` | S0 | MCP CI: lint, tests; nightly probe workflow (probe_endpoints.py) | Dharshini | 🔵 In progress | `2026-12-12` | CI workflow (.github/workflows/ci.yml) active on dev; nightly probe workflow pending. |
| `BE-0.3` | S0 | Spike: hello-world FastMCP server called from a Python client | Dharshini | ⚪ Not started | `2026-12-12` | — |
| `OPS-0.1` | S0 | Branch protection, PR template, CODEOWNERS in all 3 repos | Dharshini | 🔵 In progress | `2026-12-12` | Branch rulesets (repo-rulesets.json) & PR templates active on all 3 repos; CODEOWNERS pending. |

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
