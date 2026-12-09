# Clinical Intelligence Platform — Project Tracker

> **Single source of truth for CIP delivery, tasks, Excel sync, and documentation.**  
> Maintained in GitHub (`data/*.json` ↔ `exports/CIP_Project_Tracker.xlsx` ↔ Web UI ↔ GitHub Issues ↔ Wiki) — no ADO or Jira required.

| Resource | Link |
| :--- | :--- |
| **Live Web Tracker UI** | [Open CIP Tracker (GitHub Pages)](https://cybermad7373.github.io/clinical-intelligence-project-tracker/) |
| **Team Guide (Interactive Docs)** | [Open Team Guide](https://cybermad7373.github.io/clinical-intelligence-project-tracker/docs/team-guide/) |
| **Excel Workbook (Two-Way Synced)** | [exports/CIP_Project_Tracker.xlsx](exports/CIP_Project_Tracker.xlsx) |
| **Detailed Project Wiki** | [wiki/Home.md](wiki/Home.md) · [GitHub Wiki Tab](https://github.com/cybermad7373/clinical-intelligence-project-tracker/wiki) |
| **All Platform Documentation** | [docs/README.md](docs/README.md) · [BRD](docs/BRD.md) · [TRD](docs/TRD.md) · [Architecture](docs/ARCHITECTURE.md) |

---

## Live Project Dashboard

<!-- DASHBOARD:START -->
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
<!-- DASHBOARD:END -->

---

## How Everything Stays in Sync

```text
  Web UI (GitHub Pages + PAT) ──┐
                                ├──▶ data/tasks.json ──(GitHub Action)──▶ exports/CIP_Project_Tracker.xlsx
  GitHub Issues (optional) ─────┘          ▲     │                                  │
                                           │     └──────(GitHub Action)──▶ README.md Dashboard & wiki/*.md
                                           └────────────(import_xlsx.py)────────────┘
```

1. **Edit in Excel ([exports/CIP_Project_Tracker.xlsx](exports/CIP_Project_Tracker.xlsx)):** Pull `dev`, edit the yellow cells on `Tasks` / `Stages` / `Risks & Decisions`, save, and push to `dev`. GitHub Actions runs `scripts/import_xlsx.py` → updates `data/*.json` → recalculates Excel formulas → updates this `README.md` dashboard, `wiki/`, and `plan.js`. `main` publishes the live site.
2. **Edit in the Web UI ([GitHub Pages](https://cybermad7373.github.io/clinical-intelligence-project-tracker/)):** Click **GitHub Sync** in the top bar once to connect your repo-scoped GitHub PAT (saved only in your browser). Edits commit straight to `data/tasks.json` and `data/comments.json`, automatically rebuilding Excel, `README.md`, and `wiki/`.
3. **Edit in GitHub Issues:** Issues labeled/closed in GitHub automatically sync back to `data/tasks.json`, Excel, and the dashboard.

No view uses planned, actual or due dates. Status is overall points-weighted completion only.

---

## Repository Structure

```text
clinical-intelligence-project-tracker/
├── index.html                          # Live tracker web app (GitHub Pages + direct GitHub API sync)
├── README.md                           # Auto-updated project dashboard (this file)
├── data/
│   ├── tasks.json                      # Canonical 96-task plan (366 points, S0–S6)
│   ├── stages.json                     # Stage goals, exit gates & sign-off status
│   ├── risks.json                      # Decisions (Q7–Q11, IDP) & Risks (R1–R10)
│   └── comments.json                   # Persistent task comments & status change history
├── exports/
│   └── CIP_Project_Tracker.xlsx        # Two-way synced Excel workbook with Dashboard formulas
├── wiki/                               # Detailed markdown Wiki pages (auto-synced from data/*.json)
├── docs/                               # Full CIP documentation (BRD, TRD, Architecture, MCP specs, Team Guide)
├── scripts/
│   ├── build_xlsx.py                   # data/*.json -> exports/CIP_Project_Tracker.xlsx
│   ├── import_xlsx.py                  # exports/CIP_Project_Tracker.xlsx -> data/*.json
│   ├── build_docs.py                   # data/*.json -> README.md dashboard + wiki/*.md
│   ├── build_team_guide_plan.py        # data/*.json -> docs/team-guide/data/plan.js
│   └── sync_github_issues.py           # Two-way sync between data/tasks.json and GitHub Issues
└── .github/
    ├── workflows/                      # sync-tracker.yml, sync-issues.yml, deploy-pages.yml
    ├── ISSUE_TEMPLATE/task.yml
    └── pull_request_template.md
```

## Quick Local Commands

```bash
pip install openpyxl httpx

# After editing Excel locally -> update JSON, Excel, README, Wiki and plan.js:
python scripts/import_xlsx.py
python scripts/build_xlsx.py
python scripts/build_docs.py
python scripts/build_team_guide_plan.py

# Serve the Web UI locally:
python -m http.server 8000
```
