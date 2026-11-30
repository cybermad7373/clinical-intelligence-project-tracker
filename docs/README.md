# CIP · documentation

The MCP layer of the **Clinical Intelligence Platform (CIP)**: 16 domain MCP servers that give an AI assistant governed, cited access to clinical-trial, literature, drug, safety, regulatory, biology, terminology, public-health, provider and dataset sources, plus customer systems.

The code lives in [`../clinical-intelligence-mcp/`](../clinical-intelligence-mcp/) (Repository 3 of 3 in [ARCHITECTURE §12](ARCHITECTURE.md)).
**All CIP documentation, including every MCP doc, lives in this root `docs/` folder.** Code folders contain no docs.

---

## The answer in one minute

<!-- SUMMARY:START -->
| | |
|---|---|
| Sources assessed | **145** public sources plus customer-system categories, across 16 servers |
| Tested live (2026-11-30) | **101** answered correctly · **6** confirmed key/login required · **1** rate-limited (key fixes) · **3** failed for a known reason · **34** blocked by the test machine's network, not an API verdict |
| **Build now (T1)** | **94** sources: open APIs, no paperwork |
| **Build now + free key (T2)** | **13** sources: register this week |
| **Bulk download / local index (T3)** | **17** sources: scheduled load jobs |
| **Licence or fee first (T4)** | **8** sources: business decision needed |
| **Not built (X)** | **13** sources: no lawful or stable machine access; link-out only |
| Customer systems (T5) | FHIR, OMOP, DICOMweb, CTMS, EDC, eTMF, M365, Veeva: adapters switched on per customer |
<!-- SUMMARY:END -->

**Three things to know before you build:**

1. **India coverage gap.** CTRI has no API and a captcha. Trials registered only in CTRI are invisible unless we buy WHO ICTRP weekly files (institutional yearly fee). Decide in Wave 0 ([07](07-decisions-and-open-questions.md), Q1).
2. **EU safety gap.** EudraVigilance and VigiAccess have no machine interface. Safety answers are US-led (FAERS) plus Canada and UK alerts. Every PV answer says so.
3. **Guidelines are the thinnest domain.** NICE needs a licence; G-I-N is paid. We cover WHO, USPSTF (key), AHRQ, Cochrane abstracts and PubMed guideline filters.

---

## Read in this order

| # | Doc | Answers |
|---|---|---|
| – | [BRD](BRD.md) | Business requirements: problem, personas, journeys, success metrics |
| – | [TRD](TRD.md) | Technical requirements: routes, guardrails, MCP standard, NFRs |
| – | [Architecture](ARCHITECTURE.md) | Full end-to-end architecture (source of the BRD/TRD) |
| 01 | [Approach](01-approach.md) | How the collective MCP is designed, deployed and coded |
| 02 | [Feasibility](02-feasibility.md) | What is possible, what is not, and why, per server |
| 03 | [Base URLs and API keys](03-base-urls-and-api-keys.md) | Every source's base URL, whether it needs a key, **how to create the key**, env var, rate limit |
| 04 | [Endpoint test results](04-endpoint-test-results.md) | Live test of every endpoint |
| 05 | [Business value](05-business-value.md) | Which business user gets what, journey by journey |
| 06 | [Build plan](06-build-plan.md) | Waves, order, definition of done |
| 07 | [Decisions and open questions](07-decisions-and-open-questions.md) | What is decided; the few questions still open |
| 08 | [Glossary](08-glossary.md) | Every acronym in plain words |
| 09 | [Shared library](09-shared-library.md) | Rules for HTTP client, cache, auth, envelope; upstream quirks |
| 10 | [Adding a source](10-adding-a-source.md) | How to add a new source in ≤ 5 days |
| 11 | [Deployment architecture](11-deployment-architecture.md) | Free-only profile (P0), what cannot be free, path to scale (P1) |
| 12 | [Free stack setup](12-free-stack-setup.md) | Step-by-step setup: Supabase, Upstash, Render, Cloudflare Pages, GitHub Actions, env vars |
| 13 | [Operations runbook](13-operations-runbook.md) | Weekly checks, quotas, backups and restore, incidents, when to leave free tiers |
| – | [Servers](servers/README.md) | One page per server (s01–s16): purpose, users, sources, tools, gaps, gotchas |

## Folder layout

```text
CIP/
├── README.md
├── docs/                         # ALL documentation (this folder)
│   ├── BRD.md · TRD.md · ARCHITECTURE.md · _source-notes/
│   ├── README.md                 # this index
│   ├── 01 … 10 *.md              # MCP layer docs
│   ├── 11 … 13 *.md              # deployment: architecture, setup, operations
│   ├── diagrams/                 # PNG copy of every Mermaid diagram
│   └── servers/sNN_*.md          # one page per MCP server
├── clinical-intelligence-frontend/  # repo 1 (React + Vite) · deploys to Cloudflare Pages
├── clinical-intelligence-backend/   # repo 2 (FastAPI) · deploys to Render Free (Docker)
└── clinical-intelligence-mcp/    # repo 3 (no docs inside) · files below are on branch temp/first
    ├── README.md                 # pointer to ../docs/
    ├── registry/
    │   ├── sources.yaml          # every source: base URL, tier, route, auth, rate limit, probe
    │   ├── credentials.yaml      # every key/account/licence: steps, env vars, how to send, verify
    │   └── probe_results.json    # last live test
    ├── scripts/
    │   ├── probe_endpoints.py    # live-test every endpoint
    │   └── build_docs.py         # regenerates docs 03, 04, servers index, summary IN THIS FOLDER
    ├── .env.example              # every credential name the servers read (infra vars: docs/12 §6)
    └── pyproject.toml
```

Code folders (`clinical-intelligence-mcp/shared/`, `clinical-intelligence-mcp/servers/sNN_*/`) are created in Wave 0; their layout is in [01-approach §6](01-approach.md#6-each-server-code-folder-same-everywhere).

## Quick start (Windows)

```bash
cd clinical-intelligence-mcp
python -m venv .venv
.venv\Scripts\activate             # macOS/Linux: source .venv/bin/activate
pip install httpx pyyaml
copy .env.example .env             # macOS/Linux: cp
python scripts\probe_endpoints.py  # live-test every endpoint from YOUR network
python scripts\build_docs.py       # regenerate the generated docs
```

Run the probe from the corporate network on day 1. Rows marked "blocked from probe host" were blocked by the sandbox that produced this repo, not by the APIs.

## Viewing diagrams

Diagrams are Mermaid code blocks. They render on GitHub/GitLab and in VS Code with the "Markdown Preview Mermaid Support" extension (`bierner.markdown-mermaid`). Plain Notepad or the default Windows preview shows raw code. Every diagram also has a PNG copy in [`diagrams/`](diagrams/), linked under each diagram. After editing a diagram, regenerate its PNG with `npx @mermaid-js/mermaid-cli -i in.mmd -o diagrams/<file>-<n>.png -s 2 -b white`.

## Team guide and tracker

- **Team guide (HTML):** open [`team-guide/index.html`](team-guide/index.html) with VS Code Live Server (or any browser). Interactive architecture, functional flow, delivery plan, platform catalogue (all 16 servers), per-person tasks. Online copy: https://cybermad7373.github.io/clinical-intelligence-project-tracker/docs/team-guide/
- **Get started with PubMed v0.1:** [`team-guide/get-started-pubmed.html`](team-guide/get-started-pubmed.html). Online copy: https://cybermad7373.github.io/clinical-intelligence-project-tracker/docs/team-guide/get-started-pubmed.html
- **Project tracker:** live, shared: https://cybermad7373.github.io/clinical-intelligence-project-tracker/. Repo: [`../cip-project-tracker/`](../cip-project-tracker/README.md) (baseline plan, Excel export, GitHub issue sync).
- Guide data is generated: `team-guide/data/catalogue.js` from `docs/servers/*.md`, `team-guide/data/plan.js` from `cip-project-tracker/data/*.json`.
