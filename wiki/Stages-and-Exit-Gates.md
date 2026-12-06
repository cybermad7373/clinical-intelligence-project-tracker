# Stages & Exit Gates (`S0`–`S6`)

> Generated `2026-12-06 10:20 UTC` from `data/stages.json` and `data/tasks.json`.

| Stage | Name | Progress | Points | Tasks Done | Gate Status |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **S0** | Foundations and onboarding | `████░░░░░░` 39% | 9.3 / 24 | 2 / 11 | Open |
| **S1** | Contracts and walking skeleton | `██░░░░░░░░` 17% | 4.2 / 25 | 0 / 11 | Open |
| **S2** | PubMed MCP server v1 | `░░░░░░░░░░` 0% | 0.0 / 30 | 0 / 9 | Open |
| **S3** | AI assistant on PubMed | `░░░░░░░░░░` 0% | 0.0 / 30 | 0 / 9 | Open |
| **S4** | MVP hardening and deploy (v0.1) | `░░░░░░░░░░` 0% | 0.0 / 21 | 0 / 9 | Open |
| **S5** | Multiple MCP servers | `░░░░░░░░░░` 0% | 0.0 / 45 | 0 / 10 | Open |
| **S6** | Complete POC add-on | `░░░░░░░░░░` 0% | 0.0 / 191 | 0 / 37 | Open |

## S0 — Foundations and onboarding

- **Goal:** All 3 repos scaffolded with CI; everyone can run each repo locally; PubMed API key obtained.
- **Exit Gate:** CI green on dev in all 3 repos; NCBI key and shared contact email in .env.example; each person demoed a hello-world in their area.
- **Gate Status:** `Open`
- **Progress:** **39%** (9.3 / 24 pts · 2 / 11 tasks done)

| ID | Repo | Task | Owner | Reviewer | Pts | Status | % | Deliverable |
| :--- | :---: | :--- | :--- | :--- | :---: | :--- | :---: | :--- |
| `FE-0.1` | Frontend | Scaffold React 18 + TypeScript + Vite repo; ESLint, Prettier, folder structure | Ruthravarshan | Gopikasri | 3 | 🟢 Done | 100% | Runnable app on dev branch |
| `FE-0.2` | Frontend | Pick UI kit; wireframe Search, Publication detail and Assistant screens | Ruthravarshan | Gopikasri | 3 | 🔵 In progress | 70% | Wireframes reviewed by team |
| `FE-0.3` | Frontend | Frontend CI: lint, type-check, Vitest on every PR | Ruthravarshan | Gopikasri | 2 | 🟢 Done | 100% | Green CI badge |
| `BE-0.1` | Backend | Scaffold FastAPI repo: pyproject, ruff, mypy, pytest, Dockerfile | Gopikasri | Dharshini | 3 | 🔵 In progress | 25% | Runnable /docs page locally |
| `BE-0.2` | Backend | Backend CI: lint, tests, Docker build on every PR | Gopikasri | Dharshini | 2 | ⚪ Not started | 0% | Green CI badge |
| `MCP-0.1` | MCP | Register NCBI API key with shared contact email (Q7); add to .env.example | Gopikasri | Dharshini | 1 | ⚪ Not started | 0% | Key stored in GitHub secrets |
| `MCP-0.4` | MCP | Spike: call PubMed esearch/efetch with httpx; save sample responses as fixtures | Gopikasri | Dharshini | 2 | ⚪ Not started | 0% | fixtures/ folder + notes |
| `MCP-0.2` | MCP | Scaffold MCP repo: shared/, servers/, registry/ (merge temp/first into dev) | Dharshini | Gopikasri | 3 | 🔵 In progress | 30% | Repo layout per docs/01 section 6 |
| `MCP-0.3` | MCP | MCP CI: lint, tests; nightly probe workflow (probe_endpoints.py) | Dharshini | Gopikasri | 2 | ⚪ Not started | 0% | Green CI + nightly run |
| `BE-0.3` | Backend | Spike: hello-world FastMCP server called from a Python client | Dharshini | Gopikasri | 2 | ⚪ Not started | 0% | Demo + short README note |
| `OPS-0.1` | MCP | Branch protection, PR template, CODEOWNERS in all 3 repos | Dharshini | Gopikasri | 1 | 🔵 In progress | 60% | Rules active on main and dev |

## S1 — Contracts and walking skeleton

- **Goal:** A request travels Frontend -> Backend -> MCP (health tool) -> back, with the agreed contracts.
- **Exit Gate:** Frontend shows Backend OK and s02 OK; cip-contracts v0.1 published; OpenAPI draft agreed by all 3.
- **Gate Status:** `Open`
- **Progress:** **17%** (4.2 / 25 pts · 0 / 11 tasks done)

| ID | Repo | Task | Owner | Reviewer | Pts | Status | % | Deliverable |
| :--- | :---: | :--- | :--- | :--- | :---: | :--- | :---: | :--- |
| `FE-1.1` | Frontend | App shell: layout, routing (Home, Search, Assistant, About), theme | Ruthravarshan | Gopikasri | 3 | 🔵 In progress | 60% | Navigable shell |
| `FE-1.2` | Frontend | API client with VITE_API_BASE_URL; health call; 'Waking the server' state after 5 s | Ruthravarshan | Gopikasri | 3 | 🔵 In progress | 80% | Status widget on Home |
| `FE-1.3` | Frontend | Review and sign off OpenAPI draft with backend | Ruthravarshan | Gopikasri | 1 | ⚪ Not started | 0% | Signed-off contract |
| `BE-1.1` | Backend | /api/v1/health and /api/v1/version; pydantic-settings config; CORS | Gopikasri | Dharshini | 2 | ⚪ Not started | 0% | Endpoints live locally |
| `BE-1.2` | Backend | OpenAPI draft for literature search and chat endpoints | Gopikasri | Dharshini | 2 | ⚪ Not started | 0% | openapi.yaml shared |
| `MCP-1.1` | MCP | cip-contracts v0.1: Provenance, ToolEnvelope, Publication (Pydantic) | Gopikasri | Dharshini | 3 | ⚪ Not started | 0% | Installable package |
| `BE-1.3` | Backend | RFC 7807 error handler + trace_id middleware | Gopikasri | Dharshini | 2 | ⚪ Not started | 0% | Errors return problem+json |
| `MCP-1.2` | MCP | shared/http_client: async httpx, UA with contact, timeouts, retries on 429/5xx | Dharshini | Gopikasri | 3 | ⚪ Not started | 0% | Unit tests green |
| `MCP-1.3` | MCP | shared/provenance: envelope builder + SHA-256 payload hash | Dharshini | Gopikasri | 2 | ⚪ Not started | 0% | Unit tests green |
| `MCP-1.4` | MCP | s02_literature skeleton: FastMCP app, health tool, manifest.yaml | Dharshini | Gopikasri | 2 | ⚪ Not started | 0% | Server starts; health tool OK |
| `BE-1.4` | Backend | Backend MCP client, in-process transport: discover s02, call health | Dharshini | Gopikasri | 2 | ⚪ Not started | 0% | /api/v1/health shows s02 OK |

## S2 — PubMed MCP server v1

- **Goal:** Working PubMed tools (search, get record) callable from the UI without AI.
- **Exit Gate:** search_pubmed and get_publication pass fixture and contract tests; Literature search page works against the real backend.
- **Gate Status:** `Open`
- **Progress:** **0%** (0.0 / 30 pts · 0 / 9 tasks done)

| ID | Repo | Task | Owner | Reviewer | Pts | Status | % | Deliverable |
| :--- | :---: | :--- | :--- | :--- | :---: | :--- | :---: | :--- |
| `FE-2.1` | Frontend | Literature search page: query, date range, publication type, result list, paging | Ruthravarshan | Gopikasri | 5 | ⚪ Not started | 0% | Search page on real API |
| `FE-2.2` | Frontend | Publication detail drawer: abstract, authors, MeSH, PMID/DOI links, 'Not reported' | Ruthravarshan | Gopikasri | 3 | ⚪ Not started | 0% | Drawer component + tests |
| `FE-2.3` | Frontend | Mock API (MSW) generated from OpenAPI so UI work is never blocked | Ruthravarshan | Gopikasri | 2 | ⚪ Not started | 0% | Mocks for all S2 endpoints |
| `MCP-2.1` | MCP | Tool search_pubmed (esearch + esummary): filters, paging | Gopikasri | Dharshini | 5 | ⚪ Not started | 0% | Tool + fixture tests |
| `MCP-2.2` | MCP | shared/rate_limit: token bucket from registry (3 req/s anon, 10 with key) | Gopikasri | Dharshini | 2 | ⚪ Not started | 0% | Unit tests green |
| `BE-2.1` | Backend | POST /api/v1/tools/{server}/{tool}/run + GET /api/v1/explore/literature (no LLM) | Gopikasri | Dharshini | 3 | ⚪ Not started | 0% | Endpoints + tests |
| `MCP-2.3` | MCP | Tool get_publication (efetch XML parse + PMC ID Converter) | Dharshini | Gopikasri | 5 | ⚪ Not started | 0% | Tool + fixture tests |
| `MCP-2.4` | MCP | Recorded-fixture (respx) + contract tests for both tools | Dharshini | Gopikasri | 3 | ⚪ Not started | 0% | Tests in CI |
| `BE-2.2` | Backend | Backend tool registry: load manifest, validate args (JSON Schema), map failures to partial=true | Dharshini | Gopikasri | 2 | ⚪ Not started | 0% | Registry module + tests |

## S3 — AI assistant on PubMed

- **Goal:** User asks a question in plain English and gets a streamed, PMID-cited answer.
- **Exit Gate:** 10 demo questions answered with resolvable [ref:PMID] citations; SSE stream renders in the UI; no uncited claims.
- **Gate Status:** `Open`
- **Progress:** **0%** (0.0 / 30 pts · 0 / 9 tasks done)

| ID | Repo | Task | Owner | Reviewer | Pts | Status | % | Deliverable |
| :--- | :---: | :--- | :--- | :--- | :---: | :--- | :---: | :--- |
| `FE-3.1` | Frontend | Assistant chat page; SSE client for stage, token, citation, done, error events | Ruthravarshan | Gopikasri | 5 | ⚪ Not started | 0% | Streaming chat UI |
| `FE-3.2` | Frontend | Citation chips [ref:PMID] open the publication drawer; trace panel of tool calls | Ruthravarshan | Gopikasri | 3 | ⚪ Not started | 0% | Clickable citations |
| `FE-3.3` | Frontend | Badges: AI synthesis, Source verbatim, Not reported; partial-source warning banner | Ruthravarshan | Gopikasri | 2 | ⚪ Not started | 0% | Badge components |
| `BE-3.1` | Backend | LLMProvider interface + one provider adapter with pinned model (after Q10) | Gopikasri | Dharshini | 3 | ⚪ Not started | 0% | Adapter + tests with fake LLM |
| `BE-3.2` | Backend | Planner v1: intent → single-MCP route; picks PubMed tool + args via structured output | Gopikasri | Dharshini | 4 | ⚪ Not started | 0% | Planner + 20 test prompts |
| `MCP-3.1` | MCP | Tool get_fulltext (BioC PMC, open-access only) | Gopikasri | Dharshini | 3 | ⚪ Not started | 0% | Tool + fixture tests |
| `BE-3.3` | Backend | SSE endpoint POST /api/v1/conversations/{id}/messages (stage, plan, trace, token, citation, done) | Dharshini | Gopikasri | 4 | ⚪ Not started | 0% | Streaming endpoint |
| `BE-3.4` | Backend | Citation-locked synthesis: [ref:PMID] per claim; strip unresolved; wrap evidence as untrusted | Dharshini | Gopikasri | 3 | ⚪ Not started | 0% | Synthesis module + tests |
| `MCP-3.2` | MCP | Tools convert_ids + get_citation_metrics (iCite) | Dharshini | Gopikasri | 3 | ⚪ Not started | 0% | Tools + fixture tests |

## S4 — MVP hardening and deploy (v0.1)

- **Goal:** v0.1 PubMed slice deployed on the free stack and demoed to stakeholders.
- **Exit Gate:** Frontend on Cloudflare Pages, backend on Render; golden eval set >= 80% PMID hit rate; E2E and a11y tests green; release notes.
- **Gate Status:** `Open`
- **Progress:** **0%** (0.0 / 21 pts · 0 / 9 tasks done)

| ID | Repo | Task | Owner | Reviewer | Pts | Status | % | Deliverable |
| :--- | :---: | :--- | :--- | :--- | :---: | :--- | :---: | :--- |
| `FE-4.1` | Frontend | Deploy to Cloudflare Pages; per-environment config | Ruthravarshan | Gopikasri | 2 | ⚪ Not started | 0% | Public staging URL |
| `FE-4.2` | Frontend | Playwright E2E (search, chat) + axe accessibility checks | Ruthravarshan | Gopikasri | 3 | ⚪ Not started | 0% | Tests in CI |
| `FE-4.3` | Frontend | Polish loading, empty and error states; write demo script | Ruthravarshan | Gopikasri | 2 | ⚪ Not started | 0% | Demo-ready UI |
| `BE-4.1` | Backend | Harden Dockerfile; deploy backend to Render Free with MCP in-process | Gopikasri | Dharshini | 3 | ⚪ Not started | 0% | Live backend URL |
| `MCP-4.1` | MCP | Golden eval set: 30 PubMed questions with expected PMIDs + eval script | Gopikasri | Dharshini | 3 | ⚪ Not started | 0% | Eval report |
| `BE-4.2` | Backend | Structured JSON logs + OpenTelemetry span per tool call | Gopikasri | Dharshini | 1 | ⚪ Not started | 0% | Logs show trace_id per call |
| `MCP-4.2` | MCP | shared/cache: in-process TTL cache (Upstash adapter optional) | Dharshini | Gopikasri | 2 | ⚪ Not started | 0% | Cache hit on repeat query |
| `BE-4.3` | Backend | Audit log v1: append-only tool_execution table in Supabase cip-app | Dharshini | Gopikasri | 3 | ⚪ Not started | 0% | Rows written per tool call |
| `MCP-4.3` | MCP | Update docs/servers/s02_literature.md, run build_docs.py, write v0.1 release notes | Dharshini | Gopikasri | 2 | ⚪ Not started | 0% | Docs + release notes |

## S5 — Multiple MCP servers

- **Goal:** Add s01 trials and s08 terminology; backend plans across several servers in parallel.
- **Exit Gate:** Question needing trials and literature answered with sources from both; one server down returns a partial answer with a warning.
- **Gate Status:** `Open`
- **Progress:** **0%** (0.0 / 45 pts · 0 / 10 tasks done)

| ID | Repo | Task | Owner | Reviewer | Pts | Status | % | Deliverable |
| :--- | :---: | :--- | :--- | :--- | :---: | :--- | :---: | :--- |
| `FE-5.1` | Frontend | Trials explorer page: search, filters, trial card | Ruthravarshan | Gopikasri | 5 | ⚪ Not started | 0% | Trials page on real API |
| `FE-5.2` | Frontend | Multi-source answer view: sources grouped by server; ConflictBanner | Ruthravarshan | Gopikasri | 5 | ⚪ Not started | 0% | Multi-source UI |
| `FE-5.3` | Frontend | Server status page from /api/v1/servers | Ruthravarshan | Gopikasri | 3 | ⚪ Not started | 0% | Status page |
| `MCP-5.1` | MCP | s01 trial registry server: search_trials, get_trial (ClinicalTrials.gov v2) | Gopikasri | Dharshini | 8 | ⚪ Not started | 0% | Server + tests |
| `BE-5.1` | Backend | Multi-MCP planner: async DAG, parallel calls, per-tool timeout, partial results | Gopikasri | Dharshini | 6 | ⚪ Not started | 0% | Executor + tests |
| `BE-5.2` | Backend | GET /api/v1/servers discovery endpoint | Gopikasri | Dharshini | 2 | ⚪ Not started | 0% | Endpoint + tests |
| `MCP-5.2` | MCP | s08 terminology server: resolve_concept (MeSH, RxNav) | Dharshini | Gopikasri | 8 | ⚪ Not started | 0% | Server + tests |
| `MCP-5.3` | MCP | Registry loader: sources.yaml → runtime policy; status != active is invisible | Dharshini | Gopikasri | 3 | ⚪ Not started | 0% | Loader + tests |
| `BE-5.3` | Backend | Entity-resolution step: call s08 before s01/s02 | Dharshini | Gopikasri | 3 | ⚪ Not started | 0% | Pipeline step + tests |
| `BE-5.4` | Backend | CIP_MCP_TRANSPORT switch (inproc or http) with one HTTP-mode test | Dharshini | Gopikasri | 2 | ⚪ Not started | 0% | Config flag + test |

## S6 — Complete POC add-on

- **Goal:** All 16 servers have a 2-3 tool POC, a manifest, a seeded backend path, a UI surface and a side-by-side test.
- **Exit Gate:** Every POC server increment passes fixture tests and allowed live smoke; citations resolve or are clearly marked; s16 write actions require approval; known limitations are documented.
- **Gate Status:** `Open`
- **Progress:** **0%** (0.0 / 191 pts · 0 / 37 tasks done)

| ID | Repo | Task | Owner | Reviewer | Pts | Status | % | Deliverable |
| :--- | :---: | :--- | :--- | :--- | :---: | :--- | :---: | :--- |
| `FE-6.1` | Frontend | OIDC login (PKCE), user menu, protected routes | Ruthravarshan | Gopikasri | 5 | ⚪ Not started | 0% | Login flow |
| `FE-6.2` | Frontend | Conversation history list + resume (Last-Event-ID) | Ruthravarshan | Gopikasri | 3 | ⚪ Not started | 0% | History sidebar |
| `FE-6.3` | Frontend | Export answer (Markdown/PDF) + Drug profile page | Ruthravarshan | Gopikasri | 5 | ⚪ Not started | 0% | Export + drug page |
| `MCP-6.1` | MCP | s02 expansion: search_epmc, resolve_doi (Crossref), get_oa_locations (Unpaywall) | Gopikasri | Dharshini | 6 | ⚪ Not started | 0% | 3 tools + tests |
| `BE-6.1` | Backend | Composite workflow trial_publication_linkage (s01 + s02) in backend workflow engine | Gopikasri | Dharshini | 5 | ⚪ Not started | 0% | Workflow + tests |
| `BE-6.2` | Backend | Conversation persistence in Supabase + resume | Gopikasri | Dharshini | 3 | ⚪ Not started | 0% | Tables + endpoints |
| `MCP-6.2` | MCP | s04 drug server: normalize_drug (RxNorm), get_label (DailyMed), adverse events (openFDA) + server-side disclaimer | Dharshini | Gopikasri | 8 | ⚪ Not started | 0% | Server + tests |
| `BE-6.3` | Backend | OIDC token validation + tenant context on every request | Dharshini | Gopikasri | 3 | ⚪ Not started | 0% | Auth middleware + tests |
| `MCP-6.3` | MCP | Nightly live probe + drift alert for all active sources | Dharshini | Gopikasri | 3 | ⚪ Not started | 0% | Nightly report |
| `MCP-6.4` | MCP | POC s03 evidence and guidelines: search_guidelines, search_systematic_reviews, search_uspstf | Gopikasri | Dharshini | 8 | ⚪ Not started | 0% | Server + 3 tools + fixture tests + source coverage note |
| `MCP-6.5` | MCP | POC s05 safety: search_faers, faers_count_summary, get_recalls with non-removable disclaimer | Dharshini | Gopikasri | 8 | ⚪ Not started | 0% | Server + 3 tools + disclaimer + fixture tests |
| `MCP-6.6` | MCP | POC s06 regulatory: search_fda_guidance, get_federal_register_notices, search_mhra_publications | Gopikasri | Dharshini | 8 | ⚪ Not started | 0% | Server + 3 tools + fixture tests |
| `MCP-6.7` | MCP | POC s07 disease and biomarker: resolve_disease, resolve_gene, get_target_disease_association | Gopikasri | Dharshini | 8 | ⚪ Not started | 0% | Server + 3 tools + fixture tests |
| `MCP-6.8` | MCP | POC s09 interoperability: validate_fhir_capability, search_fhir_resources, aggregate_count_query | Dharshini | Gopikasri | 8 | ⚪ Not started | 0% | Server + 3 tools + aggregate-only tests |
| `MCP-6.9` | MCP | POC s10 document knowledge: ingest_document, search_project_documents, retrieve_passages | Dharshini | Gopikasri | 8 | ⚪ Not started | 0% | Server + 3 tools + page-citation fixtures |
| `MCP-6.10` | MCP | POC s11 clinical operations: get_study_status, get_site_status, get_enrolment_status | Dharshini | Gopikasri | 8 | ⚪ Not started | 0% | Server + 3 tools + synthetic adapter tests |
| `MCP-6.11` | MCP | POC s12 analytics and RWE: trial_landscape_analytics, publication_trend_analytics | Dharshini | Gopikasri | 8 | ⚪ Not started | 0% | Server + 2 tools + aggregate tests |
| `MCP-6.12` | MCP | POC s13 public health: search_indicators, get_indicator_series, get_health_system_capacity | Gopikasri | Dharshini | 8 | ⚪ Not started | 0% | Server + 3 tools + fixture tests |
| `MCP-6.13` | MCP | POC s14 provider and organisation: search_npi_providers, get_provider_profile, get_open_payments | Gopikasri | Dharshini | 8 | ⚪ Not started | 0% | Server + 3 tools + transparency badge |
| `MCP-6.14` | MCP | POC s15 datasets and imaging: search_omics_datasets, search_imaging_collections, search_cancer_genomics_cohorts | Gopikasri | Dharshini | 8 | ⚪ Not started | 0% | Server + 3 tools + metadata tests |
| `MCP-6.15` | MCP | POC s16 productivity actions: draft_email, create_task, send_email behind approval token | Dharshini | Gopikasri | 8 | ⚪ Not started | 0% | Server + 3 tools + approval-token tests |
| `MCP-6.16` | MCP | POC manifests and docs for all 16 servers: schemas, source terms, disclaimers, registry entries | Dharshini | Gopikasri | 3 | ⚪ Not started | 0% | 16 manifests + registry entries + tool docs |
| `BE-6.4` | Backend | POC multi-server orchestration: register 16 manifests, route by capability, per-server timeout, partial results | Gopikasri | Dharshini | 5 | ⚪ Not started | 0% | Capability routing + timeout + partial envelope tests |
| `BE-6.5` | Backend | POC evidence envelope v2: provenance, citation resolution, honesty badges and source-term flags | Dharshini | Gopikasri | 3 | ⚪ Not started | 0% | Provenance/citation/honesty tests |
| `BE-6.6` | Backend | POC s10 RAG path: ingest, ACL check before retrieval, page/section citations, revocation purge hook | Dharshini | Gopikasri | 5 | ⚪ Not started | 0% | Ingest/ACL/retrieve/citation tests |
| `BE-6.7` | Backend | POC s16 write approval: payload preview, SHA-256 token, audit row, refuse changed payload | Gopikasri | Dharshini | 3 | ⚪ Not started | 0% | Preview + token + audit + refusal tests |
| `BE-6.8` | Backend | POC evaluation harness: per-server golden questions, citation resolution, partial/warning paths | Dharshini | Gopikasri | 3 | ⚪ Not started | 0% | Per-server golden set + report |
| `BE-6.9` | Backend | POC synthetic demo tenant: seed and reset data for s10, s11 and s12 | Gopikasri | Dharshini | 3 | ⚪ Not started | 0% | Synthetic seed pack + reset script |
| `FE-6.4` | Frontend | POC multi-server answer surface: sources grouped by server, server badges, partial warning, honesty badges | Ruthravarshan | Gopikasri | 5 | ⚪ Not started | 0% | Grouped sources + partial warning + badge components |
| `FE-6.5` | Frontend | POC server catalogue and status page: 16 servers, POC tools, sources, live/error/terms state | Ruthravarshan | Gopikasri | 3 | ⚪ Not started | 0% | 16-server catalogue with POC depth and limitations |
| `FE-6.6` | Frontend | POC record explorer: generic manifest-driven view plus trial, drug, safety, guideline, disease and public-health cards | Ruthravarshan | Gopikasri | 5 | ⚪ Not started | 0% | Record explorer + server-specific cards |
| `FE-6.7` | Frontend | POC approval UI for s16: payload preview, approve/cancel, token status and audit trail | Ruthravarshan | Gopikasri | 3 | ⚪ Not started | 0% | Approval drawer + audit trail |
| `FE-6.8` | Frontend | POC workbench: seeded question per server and side-by-side source comparison | Ruthravarshan | Gopikasri | 3 | ⚪ Not started | 0% | Seeded questions + side-by-side source view |
| `FE-6.9` | Frontend | POC accessibility and responsive pass for all new POC screens | Ruthravarshan | Gopikasri | 2 | ⚪ Not started | 0% | axe/Playwright checks + fixes |
| `OPS-6.1` | Ops | POC test matrix: 16-server side-by-side checklist, fixtures and allowed live smoke | Dharshini | Gopikasri | 3 | ⚪ Not started | 0% | 16-server checklist + smoke report |
| `OPS-6.2` | Ops | POC demo pack: 16-server scripted questions, expected sources, synthetic data and recording | Dharshini | Gopikasri | 3 | ⚪ Not started | 0% | Scripted demo + expected sources + recording |
| `OPS-6.3` | Ops | POC security and privacy gate: no PHI or secrets in logs, Tier X link-out, SSRF allow-list, writes disabled by default | Dharshini | Gopikasri | 2 | ⚪ Not started | 0% | Privacy/security checklist + sign-off |
