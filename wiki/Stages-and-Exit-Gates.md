# Stages & Exit Gates (`S0`–`S6`)

> Generated `2026-11-30 13:09 UTC` from `data/stages.json` and `data/tasks.json`.

| Stage | Name | Window | Progress | Points | Tasks Done | Gate Status | Sign-off |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **S0** | Foundations & onboarding | `2026-12-01` → `2026-12-12` | `░░░░░░░░░░` 0% | 0.0 / 24 | 0 / 11 | Open | `—` |
| **S1** | Contracts & walking skeleton | `2026-12-14` → `2026-12-26` | `░░░░░░░░░░` 0% | 0.0 / 25 | 0 / 11 | Open | `—` |
| **S2** | PubMed MCP server v1 | `2026-12-28` → `2027-01-15` | `░░░░░░░░░░` 0% | 0.0 / 30 | 0 / 9 | Open | `—` |
| **S3** | AI assistant on PubMed | `2027-01-18` → `2027-02-05` | `░░░░░░░░░░` 0% | 0.0 / 30 | 0 / 9 | Open | `—` |
| **S4** | MVP hardening & deploy (v0.1) | `2027-02-08` → `2027-02-19` | `░░░░░░░░░░` 0% | 0.0 / 21 | 0 / 9 | Open | `—` |
| **S5** | Multiple MCP servers | `2027-02-22` → `2027-04-02` | `░░░░░░░░░░` 0% | 0.0 / 45 | 0 / 10 | Open | `—` |
| **S6** | Multiple tools & integrations | `2027-04-05` → `2027-05-14` | `░░░░░░░░░░` 0% | 0.0 / 41 | 0 / 9 | Open | `—` |

## S0 — Foundations & onboarding

- **Window:** `2026-12-01` to `2026-12-12`
- **Goal:** All 3 repos scaffolded with CI; everyone can run each repo locally; PubMed API key obtained.
- **Exit Gate:** CI green on dev in all 3 repos; NCBI key + contact email in .env.example; each person demoed a hello-world in their area.
- **Gate Status:** `Open`
- **Progress:** **0%** (0.0 / 24 pts · 0 / 11 tasks done)

| ID | Repo | Task | Owner | Reviewer | Pts | Due | Status | % | Deliverable |
| :--- | :---: | :--- | :--- | :--- | :---: | :---: | :--- | :---: | :--- |
| `FE-0.1` | Frontend | Scaffold React 18 + TypeScript + Vite repo; ESLint, Prettier, folder structure | Ruthravarshan | Gopikasri | 3 | `2026-12-12` | ⚪ Not started | 0% | Runnable app on dev branch |
| `FE-0.2` | Frontend | Pick UI kit; wireframe Search, Publication detail and Assistant screens | Ruthravarshan | Gopikasri | 3 | `2026-12-12` | ⚪ Not started | 0% | Wireframes reviewed by team |
| `FE-0.3` | Frontend | Frontend CI: lint, type-check, Vitest on every PR | Ruthravarshan | Gopikasri | 2 | `2026-12-12` | ⚪ Not started | 0% | Green CI badge |
| `BE-0.1` | Backend | Scaffold FastAPI repo: pyproject, ruff, mypy, pytest, Dockerfile | Gopikasri | Dharshini | 3 | `2026-12-12` | ⚪ Not started | 0% | Runnable /docs page locally |
| `BE-0.2` | Backend | Backend CI: lint, tests, Docker build on every PR | Gopikasri | Dharshini | 2 | `2026-12-12` | ⚪ Not started | 0% | Green CI badge |
| `MCP-0.1` | MCP | Register NCBI API key with shared contact email (Q7); add to .env.example | Gopikasri | Dharshini | 1 | `2026-12-12` | ⚪ Not started | 0% | Key stored in GitHub secrets |
| `MCP-0.4` | MCP | Spike: call PubMed esearch/efetch with httpx; save sample responses as fixtures | Gopikasri | Dharshini | 2 | `2026-12-12` | ⚪ Not started | 0% | fixtures/ folder + notes |
| `MCP-0.2` | MCP | Scaffold MCP repo: shared/, servers/, registry/ (merge temp/first into dev) | Dharshini | Gopikasri | 3 | `2026-12-12` | ⚪ Not started | 0% | Repo layout per docs/01 section 6 |
| `MCP-0.3` | MCP | MCP CI: lint, tests; nightly probe workflow (probe_endpoints.py) | Dharshini | Gopikasri | 2 | `2026-12-12` | ⚪ Not started | 0% | Green CI + nightly run |
| `BE-0.3` | Backend | Spike: hello-world FastMCP server called from a Python client | Dharshini | Gopikasri | 2 | `2026-12-12` | ⚪ Not started | 0% | Demo + short README note |
| `OPS-0.1` | MCP | Branch protection, PR template, CODEOWNERS in all 3 repos | Dharshini | Gopikasri | 1 | `2026-12-12` | ⚪ Not started | 0% | Rules active on main and dev |

## S1 — Contracts & walking skeleton

- **Window:** `2026-12-14` to `2026-12-26`
- **Goal:** A request travels Frontend → Backend → MCP (health tool) → back, with the agreed contracts.
- **Exit Gate:** Frontend shows 'Backend OK, s02 OK'; cip-contracts v0.1 published; OpenAPI draft agreed by all 3.
- **Gate Status:** `Open`
- **Progress:** **0%** (0.0 / 25 pts · 0 / 11 tasks done)

| ID | Repo | Task | Owner | Reviewer | Pts | Due | Status | % | Deliverable |
| :--- | :---: | :--- | :--- | :--- | :---: | :---: | :--- | :---: | :--- |
| `FE-1.1` | Frontend | App shell: layout, routing (Home, Search, Assistant, About), theme | Ruthravarshan | Gopikasri | 3 | `2026-12-26` | ⚪ Not started | 0% | Navigable shell |
| `FE-1.2` | Frontend | API client with VITE_API_BASE_URL; health call; 'Waking the server' state after 5 s | Ruthravarshan | Gopikasri | 3 | `2026-12-26` | ⚪ Not started | 0% | Status widget on Home |
| `FE-1.3` | Frontend | Review and sign off OpenAPI draft with backend | Ruthravarshan | Gopikasri | 1 | `2026-12-26` | ⚪ Not started | 0% | Signed-off contract |
| `BE-1.1` | Backend | /api/v1/health and /api/v1/version; pydantic-settings config; CORS | Gopikasri | Dharshini | 2 | `2026-12-26` | ⚪ Not started | 0% | Endpoints live locally |
| `BE-1.2` | Backend | OpenAPI draft for literature search and chat endpoints | Gopikasri | Dharshini | 2 | `2026-12-26` | ⚪ Not started | 0% | openapi.yaml shared |
| `MCP-1.1` | MCP | cip-contracts v0.1: Provenance, ToolEnvelope, Publication (Pydantic) | Gopikasri | Dharshini | 3 | `2026-12-26` | ⚪ Not started | 0% | Installable package |
| `BE-1.3` | Backend | RFC 7807 error handler + trace_id middleware | Gopikasri | Dharshini | 2 | `2026-12-26` | ⚪ Not started | 0% | Errors return problem+json |
| `MCP-1.2` | MCP | shared/http_client: async httpx, UA with contact, timeouts, retries on 429/5xx | Dharshini | Gopikasri | 3 | `2026-12-26` | ⚪ Not started | 0% | Unit tests green |
| `MCP-1.3` | MCP | shared/provenance: envelope builder + SHA-256 payload hash | Dharshini | Gopikasri | 2 | `2026-12-26` | ⚪ Not started | 0% | Unit tests green |
| `MCP-1.4` | MCP | s02_literature skeleton: FastMCP app, health tool, manifest.yaml | Dharshini | Gopikasri | 2 | `2026-12-26` | ⚪ Not started | 0% | Server starts; health tool OK |
| `BE-1.4` | Backend | Backend MCP client, in-process transport: discover s02, call health | Dharshini | Gopikasri | 2 | `2026-12-26` | ⚪ Not started | 0% | /api/v1/health shows s02 OK |

## S2 — PubMed MCP server v1

- **Window:** `2026-12-28` to `2027-01-15`
- **Goal:** Working PubMed tools (search, get record) callable from the UI without AI.
- **Exit Gate:** search_pubmed + get_publication pass fixture & contract tests; Literature search page works against real backend.
- **Gate Status:** `Open`
- **Progress:** **0%** (0.0 / 30 pts · 0 / 9 tasks done)

| ID | Repo | Task | Owner | Reviewer | Pts | Due | Status | % | Deliverable |
| :--- | :---: | :--- | :--- | :--- | :---: | :---: | :--- | :---: | :--- |
| `FE-2.1` | Frontend | Literature search page: query, date range, publication type, result list, paging | Ruthravarshan | Gopikasri | 5 | `2027-01-15` | ⚪ Not started | 0% | Search page on real API |
| `FE-2.2` | Frontend | Publication detail drawer: abstract, authors, MeSH, PMID/DOI links, 'Not reported' | Ruthravarshan | Gopikasri | 3 | `2027-01-15` | ⚪ Not started | 0% | Drawer component + tests |
| `FE-2.3` | Frontend | Mock API (MSW) generated from OpenAPI so UI work is never blocked | Ruthravarshan | Gopikasri | 2 | `2027-01-15` | ⚪ Not started | 0% | Mocks for all S2 endpoints |
| `MCP-2.1` | MCP | Tool search_pubmed (esearch + esummary): filters, paging | Gopikasri | Dharshini | 5 | `2027-01-15` | ⚪ Not started | 0% | Tool + fixture tests |
| `MCP-2.2` | MCP | shared/rate_limit: token bucket from registry (3 req/s anon, 10 with key) | Gopikasri | Dharshini | 2 | `2027-01-15` | ⚪ Not started | 0% | Unit tests green |
| `BE-2.1` | Backend | POST /api/v1/tools/{server}/{tool}/run + GET /api/v1/explore/literature (no LLM) | Gopikasri | Dharshini | 3 | `2027-01-15` | ⚪ Not started | 0% | Endpoints + tests |
| `MCP-2.3` | MCP | Tool get_publication (efetch XML parse + PMC ID Converter) | Dharshini | Gopikasri | 5 | `2027-01-15` | ⚪ Not started | 0% | Tool + fixture tests |
| `MCP-2.4` | MCP | Recorded-fixture (respx) + contract tests for both tools | Dharshini | Gopikasri | 3 | `2027-01-15` | ⚪ Not started | 0% | Tests in CI |
| `BE-2.2` | Backend | Backend tool registry: load manifest, validate args (JSON Schema), map failures to partial=true | Dharshini | Gopikasri | 2 | `2027-01-15` | ⚪ Not started | 0% | Registry module + tests |

## S3 — AI assistant on PubMed

- **Window:** `2027-01-18` to `2027-02-05`
- **Goal:** User asks a question in plain English and gets a streamed, PMID-cited answer.
- **Exit Gate:** 10 demo questions answered with resolvable [ref:PMID] citations; SSE stream renders in UI; no uncited claims.
- **Gate Status:** `Open`
- **Progress:** **0%** (0.0 / 30 pts · 0 / 9 tasks done)

| ID | Repo | Task | Owner | Reviewer | Pts | Due | Status | % | Deliverable |
| :--- | :---: | :--- | :--- | :--- | :---: | :---: | :--- | :---: | :--- |
| `FE-3.1` | Frontend | Assistant chat page; SSE client for stage, token, citation, done, error events | Ruthravarshan | Gopikasri | 5 | `2027-02-05` | ⚪ Not started | 0% | Streaming chat UI |
| `FE-3.2` | Frontend | Citation chips [ref:PMID] open the publication drawer; trace panel of tool calls | Ruthravarshan | Gopikasri | 3 | `2027-02-05` | ⚪ Not started | 0% | Clickable citations |
| `FE-3.3` | Frontend | Badges: AI synthesis, Source verbatim, Not reported; partial-source warning banner | Ruthravarshan | Gopikasri | 2 | `2027-02-05` | ⚪ Not started | 0% | Badge components |
| `BE-3.1` | Backend | LLMProvider interface + one provider adapter with pinned model (after Q10) | Gopikasri | Dharshini | 3 | `2027-02-05` | ⚪ Not started | 0% | Adapter + tests with fake LLM |
| `BE-3.2` | Backend | Planner v1: intent → single-MCP route; picks PubMed tool + args via structured output | Gopikasri | Dharshini | 4 | `2027-02-05` | ⚪ Not started | 0% | Planner + 20 test prompts |
| `MCP-3.1` | MCP | Tool get_fulltext (BioC PMC, open-access only) | Gopikasri | Dharshini | 3 | `2027-02-05` | ⚪ Not started | 0% | Tool + fixture tests |
| `BE-3.3` | Backend | SSE endpoint POST /api/v1/conversations/{id}/messages (stage, plan, trace, token, citation, done) | Dharshini | Gopikasri | 4 | `2027-02-05` | ⚪ Not started | 0% | Streaming endpoint |
| `BE-3.4` | Backend | Citation-locked synthesis: [ref:PMID] per claim; strip unresolved; wrap evidence as untrusted | Dharshini | Gopikasri | 3 | `2027-02-05` | ⚪ Not started | 0% | Synthesis module + tests |
| `MCP-3.2` | MCP | Tools convert_ids + get_citation_metrics (iCite) | Dharshini | Gopikasri | 3 | `2027-02-05` | ⚪ Not started | 0% | Tools + fixture tests |

## S4 — MVP hardening & deploy (v0.1)

- **Window:** `2027-02-08` to `2027-02-19`
- **Goal:** v0.1 deployed on the free stack and demoed to stakeholders.
- **Exit Gate:** Frontend on Cloudflare Pages, backend on Render; golden eval set ≥ 80% PMID hit rate; E2E + a11y tests green; release notes.
- **Gate Status:** `Open`
- **Progress:** **0%** (0.0 / 21 pts · 0 / 9 tasks done)

| ID | Repo | Task | Owner | Reviewer | Pts | Due | Status | % | Deliverable |
| :--- | :---: | :--- | :--- | :--- | :---: | :---: | :--- | :---: | :--- |
| `FE-4.1` | Frontend | Deploy to Cloudflare Pages; per-environment config | Ruthravarshan | Gopikasri | 2 | `2027-02-19` | ⚪ Not started | 0% | Public staging URL |
| `FE-4.2` | Frontend | Playwright E2E (search, chat) + axe accessibility checks | Ruthravarshan | Gopikasri | 3 | `2027-02-19` | ⚪ Not started | 0% | Tests in CI |
| `FE-4.3` | Frontend | Polish loading, empty and error states; write demo script | Ruthravarshan | Gopikasri | 2 | `2027-02-19` | ⚪ Not started | 0% | Demo-ready UI |
| `BE-4.1` | Backend | Harden Dockerfile; deploy backend to Render Free with MCP in-process | Gopikasri | Dharshini | 3 | `2027-02-19` | ⚪ Not started | 0% | Live backend URL |
| `MCP-4.1` | MCP | Golden eval set: 30 PubMed questions with expected PMIDs + eval script | Gopikasri | Dharshini | 3 | `2027-02-19` | ⚪ Not started | 0% | Eval report |
| `BE-4.2` | Backend | Structured JSON logs + OpenTelemetry span per tool call | Gopikasri | Dharshini | 1 | `2027-02-19` | ⚪ Not started | 0% | Logs show trace_id per call |
| `MCP-4.2` | MCP | shared/cache: in-process TTL cache (Upstash adapter optional) | Dharshini | Gopikasri | 2 | `2027-02-19` | ⚪ Not started | 0% | Cache hit on repeat query |
| `BE-4.3` | Backend | Audit log v1: append-only tool_execution table in Supabase cip-app | Dharshini | Gopikasri | 3 | `2027-02-19` | ⚪ Not started | 0% | Rows written per tool call |
| `MCP-4.3` | MCP | Update docs/servers/s02_literature.md, run build_docs.py, write v0.1 release notes | Dharshini | Gopikasri | 2 | `2027-02-19` | ⚪ Not started | 0% | Docs + release notes |

## S5 — Multiple MCP servers

- **Window:** `2027-02-22` to `2027-04-02`
- **Goal:** Add s01 trials and s08 terminology; backend plans across several servers in parallel.
- **Exit Gate:** Question needing trials + literature answered with sources from both; one server down → partial answer with warning.
- **Gate Status:** `Open`
- **Progress:** **0%** (0.0 / 45 pts · 0 / 10 tasks done)

| ID | Repo | Task | Owner | Reviewer | Pts | Due | Status | % | Deliverable |
| :--- | :---: | :--- | :--- | :--- | :---: | :---: | :--- | :---: | :--- |
| `FE-5.1` | Frontend | Trials explorer page: search, filters, trial card | Ruthravarshan | Gopikasri | 5 | `2027-04-02` | ⚪ Not started | 0% | Trials page on real API |
| `FE-5.2` | Frontend | Multi-source answer view: sources grouped by server; ConflictBanner | Ruthravarshan | Gopikasri | 5 | `2027-04-02` | ⚪ Not started | 0% | Multi-source UI |
| `FE-5.3` | Frontend | Server status page from /api/v1/servers | Ruthravarshan | Gopikasri | 3 | `2027-04-02` | ⚪ Not started | 0% | Status page |
| `MCP-5.1` | MCP | s01 trial registry server: search_trials, get_trial (ClinicalTrials.gov v2) | Gopikasri | Dharshini | 8 | `2027-04-02` | ⚪ Not started | 0% | Server + tests |
| `BE-5.1` | Backend | Multi-MCP planner: async DAG, parallel calls, per-tool timeout, partial results | Gopikasri | Dharshini | 6 | `2027-04-02` | ⚪ Not started | 0% | Executor + tests |
| `BE-5.2` | Backend | GET /api/v1/servers discovery endpoint | Gopikasri | Dharshini | 2 | `2027-04-02` | ⚪ Not started | 0% | Endpoint + tests |
| `MCP-5.2` | MCP | s08 terminology server: resolve_concept (MeSH, RxNav) | Dharshini | Gopikasri | 8 | `2027-04-02` | ⚪ Not started | 0% | Server + tests |
| `MCP-5.3` | MCP | Registry loader: sources.yaml → runtime policy; status != active is invisible | Dharshini | Gopikasri | 3 | `2027-04-02` | ⚪ Not started | 0% | Loader + tests |
| `BE-5.3` | Backend | Entity-resolution step: call s08 before s01/s02 | Dharshini | Gopikasri | 3 | `2027-04-02` | ⚪ Not started | 0% | Pipeline step + tests |
| `BE-5.4` | Backend | CIP_MCP_TRANSPORT switch (inproc or http) with one HTTP-mode test | Dharshini | Gopikasri | 2 | `2027-04-02` | ⚪ Not started | 0% | Config flag + test |

## S6 — Multiple tools & integrations

- **Window:** `2027-04-05` to `2027-05-14`
- **Goal:** More literature tools, s04 drug server, a composite workflow, login and saved conversations.
- **Exit Gate:** trial_publication_linkage workflow live; s04 with server-side disclaimer; OIDC login; conversation resume works.
- **Gate Status:** `Open`
- **Progress:** **0%** (0.0 / 41 pts · 0 / 9 tasks done)

| ID | Repo | Task | Owner | Reviewer | Pts | Due | Status | % | Deliverable |
| :--- | :---: | :--- | :--- | :--- | :---: | :---: | :--- | :---: | :--- |
| `FE-6.1` | Frontend | OIDC login (PKCE), user menu, protected routes | Ruthravarshan | Gopikasri | 5 | `2027-05-14` | ⚪ Not started | 0% | Login flow |
| `FE-6.2` | Frontend | Conversation history list + resume (Last-Event-ID) | Ruthravarshan | Gopikasri | 3 | `2027-05-14` | ⚪ Not started | 0% | History sidebar |
| `FE-6.3` | Frontend | Export answer (Markdown/PDF) + Drug profile page | Ruthravarshan | Gopikasri | 5 | `2027-05-14` | ⚪ Not started | 0% | Export + drug page |
| `MCP-6.1` | MCP | s02 expansion: search_epmc, resolve_doi (Crossref), get_oa_locations (Unpaywall) | Gopikasri | Dharshini | 6 | `2027-05-14` | ⚪ Not started | 0% | 3 tools + tests |
| `BE-6.1` | Backend | Composite workflow trial_publication_linkage (s01 + s02) in backend workflow engine | Gopikasri | Dharshini | 5 | `2027-05-14` | ⚪ Not started | 0% | Workflow + tests |
| `BE-6.2` | Backend | Conversation persistence in Supabase + resume | Gopikasri | Dharshini | 3 | `2027-05-14` | ⚪ Not started | 0% | Tables + endpoints |
| `MCP-6.2` | MCP | s04 drug server: normalize_drug (RxNorm), get_label (DailyMed), adverse events (openFDA) + server-side disclaimer | Dharshini | Gopikasri | 8 | `2027-05-14` | ⚪ Not started | 0% | Server + tests |
| `BE-6.3` | Backend | OIDC token validation + tenant context on every request | Dharshini | Gopikasri | 3 | `2027-05-14` | ⚪ Not started | 0% | Auth middleware + tests |
| `MCP-6.3` | MCP | Nightly live probe + drift alert for all active sources | Dharshini | Gopikasri | 3 | `2027-05-14` | ⚪ Not started | 0% | Nightly report |
