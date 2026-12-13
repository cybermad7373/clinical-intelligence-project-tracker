# Full Task Backlog

> Total: **96 tasks** · **366 points** · **10% complete** (updated `2026-12-13 10:30 UTC`)

## S0 · Foundations and onboarding

| ID | Task | Repo | Owner | Reviewer | Pts | Status | % | Depends On | Deliverable | Notes |
| :--- | :--- | :---: | :--- | :--- | :---: | :--- | :---: | :--- | :--- | :--- |
| `FE-0.1` | Scaffold React 18 + TypeScript + Vite repo; ESLint, Prettier, folder structure | Frontend | Ruthravarshan | Gopikasri | 3 | 🟢 Done | 100% | — | Runnable app on dev branch | Merged scaffold (PR #1). Tracker status corrected; no calendar dates retained. |
| `FE-0.2` | Pick UI kit; wireframe Search, Publication detail and Assistant screens | Frontend | Ruthravarshan | Gopikasri | 3 | 🔵 In progress | 70% | — | Wireframes reviewed by team | Wireframe pages and drawer merged; UI kit review still open. |
| `FE-0.3` | Frontend CI: lint, type-check, Vitest on every PR | Frontend | Ruthravarshan | Gopikasri | 2 | 🟢 Done | 100% | FE-0.1 | Green CI badge | CI workflow merged and active on dev. |
| `BE-0.1` | Scaffold FastAPI repo: pyproject, ruff, mypy, pytest, Dockerfile | Backend | Gopikasri | Dharshini | 3 | 🔵 In progress | 25% | — | Runnable /docs page locally | Directory structure merged; source files are still empty placeholders. |
| `BE-0.2` | Backend CI: lint, tests, Docker build on every PR | Backend | Gopikasri | Dharshini | 2 | ⚪ Not started | 0% | BE-0.1 | Green CI badge | — |
| `MCP-0.1` | Register NCBI API key with shared contact email (Q7); add to .env.example | MCP | Gopikasri | Dharshini | 1 | ⚪ Not started | 0% | — | Key stored in GitHub secrets | — |
| `MCP-0.4` | Spike: call PubMed esearch/efetch with httpx; save sample responses as fixtures | MCP | Gopikasri | Dharshini | 2 | ⚪ Not started | 0% | — | fixtures/ folder + notes | — |
| `MCP-0.2` | Scaffold MCP repo: shared/, servers/, registry/ (merge temp/first into dev) | MCP | Dharshini | Gopikasri | 3 | 🔵 In progress | 30% | — | Repo layout per docs/01 section 6 | Structure merged with placeholders; shared/, registry/ and probe are still missing. |
| `MCP-0.3` | MCP CI: lint, tests; nightly probe workflow (probe_endpoints.py) | MCP | Dharshini | Gopikasri | 2 | ⚪ Not started | 0% | MCP-0.2 | Green CI + nightly run | — |
| `BE-0.3` | Spike: hello-world FastMCP server called from a Python client | Backend | Dharshini | Gopikasri | 2 | ⚪ Not started | 0% | — | Demo + short README note | — |
| `OPS-0.1` | Branch protection, PR template, CODEOWNERS in all 3 repos | MCP | Dharshini | Gopikasri | 1 | 🔵 In progress | 60% | — | Rules active on main and dev | Rulesets active on all three repos: main needs 1 approving review (stale approvals dismissed on push) and no direct pushes; dev allows direct pushes from any member with force-push/deletion blocked (A13); CODEOWNERS not verified. |

## S1 · Contracts and walking skeleton

| ID | Task | Repo | Owner | Reviewer | Pts | Status | % | Depends On | Deliverable | Notes |
| :--- | :--- | :---: | :--- | :--- | :---: | :--- | :---: | :--- | :--- | :--- |
| `FE-1.1` | App shell: layout, routing (Home, Search, Assistant, About), theme | Frontend | Ruthravarshan | Gopikasri | 3 | 🟢 Done | 100% | FE-0.1 | Navigable shell | App shell, routing, theme, command palette and 404 merged in S1-S3 core (PR #4). |
| `FE-1.2` | API client with VITE_API_BASE_URL; health call; 'Waking the server' state after 5 s | Frontend | Ruthravarshan | Gopikasri | 3 | 🟢 Done | 100% | BE-1.1 | Status widget on Home | API client, 5 s cold-start detection and Home health widget merged via PR #4. |
| `FE-1.3` | Review and sign off OpenAPI draft with backend | Frontend | Ruthravarshan | Gopikasri | 1 | ⚪ Not started | 0% | BE-1.2 | Signed-off contract | — |
| `BE-1.1` | /api/v1/health and /api/v1/version; pydantic-settings config; CORS | Backend | Gopikasri | Dharshini | 2 | ⚪ Not started | 0% | BE-0.1 | Endpoints live locally | — |
| `BE-1.2` | OpenAPI draft for literature search and chat endpoints | Backend | Gopikasri | Dharshini | 2 | ⚪ Not started | 0% | — | openapi.yaml shared | — |
| `MCP-1.1` | cip-contracts v0.1: Provenance, ToolEnvelope, Publication (Pydantic) | MCP | Gopikasri | Dharshini | 3 | ⚪ Not started | 0% | — | Installable package | — |
| `BE-1.3` | RFC 7807 error handler + trace_id middleware | Backend | Gopikasri | Dharshini | 2 | ⚪ Not started | 0% | BE-1.1 | Errors return problem+json | — |
| `MCP-1.2` | shared/http_client: async httpx, UA with contact, timeouts, retries on 429/5xx | MCP | Dharshini | Gopikasri | 3 | ⚪ Not started | 0% | MCP-0.2 | Unit tests green | — |
| `MCP-1.3` | shared/provenance: envelope builder + SHA-256 payload hash | MCP | Dharshini | Gopikasri | 2 | ⚪ Not started | 0% | MCP-1.1 | Unit tests green | — |
| `MCP-1.4` | s02_literature skeleton: FastMCP app, health tool, manifest.yaml | MCP | Dharshini | Gopikasri | 2 | ⚪ Not started | 0% | MCP-0.2 | Server starts; health tool OK | — |
| `BE-1.4` | Backend MCP client, in-process transport: discover s02, call health | Backend | Dharshini | Gopikasri | 2 | ⚪ Not started | 0% | MCP-1.4 | /api/v1/health shows s02 OK | — |

## S2 · PubMed MCP server v1

| ID | Task | Repo | Owner | Reviewer | Pts | Status | % | Depends On | Deliverable | Notes |
| :--- | :--- | :---: | :--- | :--- | :---: | :--- | :---: | :--- | :--- | :--- |
| `FE-2.1` | Literature search page: query, date range, publication type, result list, paging | Frontend | Ruthravarshan | Gopikasri | 5 | 🔵 In progress | 80% | BE-2.1 | Search page on real API | Search page with filters, paging and empty/error states merged against MSW; real API wiring awaits BE-2.1. |
| `FE-2.2` | Publication detail drawer: abstract, authors, MeSH, PMID/DOI links, 'Not reported' | Frontend | Ruthravarshan | Gopikasri | 3 | 🟢 Done | 100% | FE-2.1 | Drawer component + tests | Publication drawer with provenance, Not reported fallbacks and tests merged. |
| `FE-2.3` | Mock API (MSW) generated from OpenAPI so UI work is never blocked | Frontend | Ruthravarshan | Gopikasri | 2 | 🔵 In progress | 90% | FE-1.3 | Mocks for all S2 endpoints | MSW handlers cover health, search, publication and assistant endpoints; OpenAPI-generated mocks await FE-1.3. |
| `MCP-2.1` | Tool search_pubmed (esearch + esummary): filters, paging | MCP | Gopikasri | Dharshini | 5 | ⚪ Not started | 0% | MCP-1.2 | Tool + fixture tests | — |
| `MCP-2.2` | shared/rate_limit: token bucket from registry (3 req/s anon, 10 with key) | MCP | Gopikasri | Dharshini | 2 | ⚪ Not started | 0% | MCP-1.2 | Unit tests green | — |
| `BE-2.1` | POST /api/v1/tools/{server}/{tool}/run + GET /api/v1/explore/literature (no LLM) | Backend | Gopikasri | Dharshini | 3 | ⚪ Not started | 0% | BE-2.2 | Endpoints + tests | — |
| `MCP-2.3` | Tool get_publication (efetch XML parse + PMC ID Converter) | MCP | Dharshini | Gopikasri | 5 | ⚪ Not started | 0% | MCP-1.2 | Tool + fixture tests | — |
| `MCP-2.4` | Recorded-fixture (respx) + contract tests for both tools | MCP | Dharshini | Gopikasri | 3 | ⚪ Not started | 0% | MCP-2.1 | Tests in CI | — |
| `BE-2.2` | Backend tool registry: load manifest, validate args (JSON Schema), map failures to partial=true | Backend | Dharshini | Gopikasri | 2 | ⚪ Not started | 0% | BE-1.4 | Registry module + tests | — |

## S3 · AI assistant on PubMed

| ID | Task | Repo | Owner | Reviewer | Pts | Status | % | Depends On | Deliverable | Notes |
| :--- | :--- | :---: | :--- | :--- | :---: | :--- | :---: | :--- | :--- | :--- |
| `FE-3.1` | Assistant chat page; SSE client for stage, token, citation, done, error events | Frontend | Ruthravarshan | Gopikasri | 5 | 🔵 In progress | 85% | BE-3.3 | Streaming chat UI | Assistant SSE page and client merged against MSW; live streaming awaits BE-3.3. |
| `FE-3.2` | Citation chips [ref:PMID] open the publication drawer; trace panel of tool calls | Frontend | Ruthravarshan | Gopikasri | 3 | 🟢 Done | 100% | FE-3.1 | Clickable citations | Citation chips open the publication drawer; trace panel merged with tests. |
| `FE-3.3` | Badges: AI synthesis, Source verbatim, Not reported; partial-source warning banner | Frontend | Ruthravarshan | Gopikasri | 2 | 🟢 Done | 100% | FE-3.1 | Badge components | Honesty badges, Not reported fallback and partial-source banner merged with tests. |
| `BE-3.1` | LLMProvider interface + one provider adapter with pinned model (after Q10) | Backend | Gopikasri | Dharshini | 3 | ⚪ Not started | 0% | — | Adapter + tests with fake LLM | — |
| `BE-3.2` | Planner v1: intent → single-MCP route; picks PubMed tool + args via structured output | Backend | Gopikasri | Dharshini | 4 | ⚪ Not started | 0% | BE-3.1 | Planner + 20 test prompts | — |
| `MCP-3.1` | Tool get_fulltext (BioC PMC, open-access only) | MCP | Gopikasri | Dharshini | 3 | ⚪ Not started | 0% | MCP-2.3 | Tool + fixture tests | — |
| `BE-3.3` | SSE endpoint POST /api/v1/conversations/{id}/messages (stage, plan, trace, token, citation, done) | Backend | Dharshini | Gopikasri | 4 | ⚪ Not started | 0% | BE-1.3 | Streaming endpoint | — |
| `BE-3.4` | Citation-locked synthesis: [ref:PMID] per claim; strip unresolved; wrap evidence as untrusted | Backend | Dharshini | Gopikasri | 3 | ⚪ Not started | 0% | BE-3.1 | Synthesis module + tests | — |
| `MCP-3.2` | Tools convert_ids + get_citation_metrics (iCite) | MCP | Dharshini | Gopikasri | 3 | ⚪ Not started | 0% | MCP-1.2 | Tools + fixture tests | — |

## S4 · MVP hardening and deploy (v0.1)

| ID | Task | Repo | Owner | Reviewer | Pts | Status | % | Depends On | Deliverable | Notes |
| :--- | :--- | :---: | :--- | :--- | :---: | :--- | :---: | :--- | :--- | :--- |
| `FE-4.1` | Deploy to Cloudflare Pages; per-environment config | Frontend | Ruthravarshan | Gopikasri | 2 | 🔵 In progress | 50% | — | Public staging URL | Cloudflare Pages config, redirects, headers script and deploy workflow on feat/fe-4.1-cloudflare-pages; staging URL pending merge. |
| `FE-4.2` | Playwright E2E (search, chat) + axe accessibility checks | Frontend | Ruthravarshan | Gopikasri | 3 | 🔵 In progress | 80% | — | Tests in CI | Playwright search/assistant specs and axe checks with e2e CI workflow on feat/fe-4.2-playwright-axe; pending merge. |
| `FE-4.3` | Polish loading, empty and error states; write demo script | Frontend | Ruthravarshan | Gopikasri | 2 | 🔵 In progress | 40% | — | Demo-ready UI | Loading, empty and error states implemented; demo script pending. |
| `BE-4.1` | Harden Dockerfile; deploy backend to Render Free with MCP in-process | Backend | Gopikasri | Dharshini | 3 | ⚪ Not started | 0% | — | Live backend URL | — |
| `MCP-4.1` | Golden eval set: 30 PubMed questions with expected PMIDs + eval script | MCP | Gopikasri | Dharshini | 3 | ⚪ Not started | 0% | — | Eval report | — |
| `BE-4.2` | Structured JSON logs + OpenTelemetry span per tool call | Backend | Gopikasri | Dharshini | 1 | ⚪ Not started | 0% | — | Logs show trace_id per call | — |
| `MCP-4.2` | shared/cache: in-process TTL cache (Upstash adapter optional) | MCP | Dharshini | Gopikasri | 2 | ⚪ Not started | 0% | — | Cache hit on repeat query | — |
| `BE-4.3` | Audit log v1: append-only tool_execution table in Supabase cip-app | Backend | Dharshini | Gopikasri | 3 | ⚪ Not started | 0% | — | Rows written per tool call | — |
| `MCP-4.3` | Update docs/servers/s02_literature.md, run build_docs.py, write v0.1 release notes | MCP | Dharshini | Gopikasri | 2 | ⚪ Not started | 0% | — | Docs + release notes | — |

## S5 · Multiple MCP servers

| ID | Task | Repo | Owner | Reviewer | Pts | Status | % | Depends On | Deliverable | Notes |
| :--- | :--- | :---: | :--- | :--- | :---: | :--- | :---: | :--- | :--- | :--- |
| `FE-5.1` | Trials explorer page: search, filters, trial card | Frontend | Ruthravarshan | Gopikasri | 5 | ⚪ Not started | 0% | MCP-5.1 | Trials page on real API | — |
| `FE-5.2` | Multi-source answer view: sources grouped by server; ConflictBanner | Frontend | Ruthravarshan | Gopikasri | 5 | ⚪ Not started | 0% | BE-5.1 | Multi-source UI | — |
| `FE-5.3` | Server status page from /api/v1/servers | Frontend | Ruthravarshan | Gopikasri | 3 | ⚪ Not started | 0% | BE-5.2 | Status page | — |
| `MCP-5.1` | s01 trial registry server: search_trials, get_trial (ClinicalTrials.gov v2) | MCP | Gopikasri | Dharshini | 8 | ⚪ Not started | 0% | — | Server + tests | — |
| `BE-5.1` | Multi-MCP planner: async DAG, parallel calls, per-tool timeout, partial results | Backend | Gopikasri | Dharshini | 6 | ⚪ Not started | 0% | — | Executor + tests | — |
| `BE-5.2` | GET /api/v1/servers discovery endpoint | Backend | Gopikasri | Dharshini | 2 | ⚪ Not started | 0% | — | Endpoint + tests | — |
| `MCP-5.2` | s08 terminology server: resolve_concept (MeSH, RxNav) | MCP | Dharshini | Gopikasri | 8 | ⚪ Not started | 0% | — | Server + tests | — |
| `MCP-5.3` | Registry loader: sources.yaml → runtime policy; status != active is invisible | MCP | Dharshini | Gopikasri | 3 | ⚪ Not started | 0% | — | Loader + tests | — |
| `BE-5.3` | Entity-resolution step: call s08 before s01/s02 | Backend | Dharshini | Gopikasri | 3 | ⚪ Not started | 0% | MCP-5.2 | Pipeline step + tests | — |
| `BE-5.4` | CIP_MCP_TRANSPORT switch (inproc or http) with one HTTP-mode test | Backend | Dharshini | Gopikasri | 2 | ⚪ Not started | 0% | — | Config flag + test | — |

## S6 · Complete POC add-on

| ID | Task | Repo | Owner | Reviewer | Pts | Status | % | Depends On | Deliverable | Notes |
| :--- | :--- | :---: | :--- | :--- | :---: | :--- | :---: | :--- | :--- | :--- |
| `FE-6.1` | OIDC login (PKCE), user menu, protected routes | Frontend | Ruthravarshan | Gopikasri | 5 | ⚪ Not started | 0% | BE-6.3 | Login flow | — |
| `FE-6.2` | Conversation history list + resume (Last-Event-ID) | Frontend | Ruthravarshan | Gopikasri | 3 | ⚪ Not started | 0% | BE-6.2 | History sidebar | — |
| `FE-6.3` | Export answer (Markdown/PDF) + Drug profile page | Frontend | Ruthravarshan | Gopikasri | 5 | ⚪ Not started | 0% | MCP-6.2 | Export + drug page | — |
| `MCP-6.1` | s02 expansion: search_epmc, resolve_doi (Crossref), get_oa_locations (Unpaywall) | MCP | Gopikasri | Dharshini | 6 | ⚪ Not started | 0% | — | 3 tools + tests | — |
| `BE-6.1` | Composite workflow trial_publication_linkage (s01 + s02) in backend workflow engine | Backend | Gopikasri | Dharshini | 5 | ⚪ Not started | 0% | — | Workflow + tests | — |
| `BE-6.2` | Conversation persistence in Supabase + resume | Backend | Gopikasri | Dharshini | 3 | ⚪ Not started | 0% | — | Tables + endpoints | — |
| `MCP-6.2` | s04 drug server: normalize_drug (RxNorm), get_label (DailyMed), adverse events (openFDA) + server-side disclaimer | MCP | Dharshini | Gopikasri | 8 | ⚪ Not started | 0% | — | Server + tests | — |
| `BE-6.3` | OIDC token validation + tenant context on every request | Backend | Dharshini | Gopikasri | 3 | ⚪ Not started | 0% | — | Auth middleware + tests | — |
| `MCP-6.3` | Nightly live probe + drift alert for all active sources | MCP | Dharshini | Gopikasri | 3 | ⚪ Not started | 0% | — | Nightly report | — |
| `MCP-6.4` | POC s03 evidence and guidelines: search_guidelines, search_systematic_reviews, search_uspstf | MCP | Gopikasri | Dharshini | 8 | ⚪ Not started | 0% | MCP-5.3, MCP-2.1 | Server + 3 tools + fixture tests + source coverage note | POC increment. USPSTF key gate; NICE and Cochrane full text stay link-out. |
| `MCP-6.5` | POC s05 safety: search_faers, faers_count_summary, get_recalls with non-removable disclaimer | MCP | Dharshini | Gopikasri | 8 | ⚪ Not started | 0% | MCP-1.2 | Server + 3 tools + disclaimer + fixture tests | POC increment. Spontaneous reports do not establish causation or incidence. |
| `MCP-6.6` | POC s06 regulatory: search_fda_guidance, get_federal_register_notices, search_mhra_publications | MCP | Gopikasri | Dharshini | 8 | ⚪ Not started | 0% | MCP-5.3 | Server + 3 tools + fixture tests | POC increment. FDA static guidance JSON, Federal Register API, GOV.UK search API. |
| `MCP-6.7` | POC s07 disease and biomarker: resolve_disease, resolve_gene, get_target_disease_association | MCP | Gopikasri | Dharshini | 8 | ⚪ Not started | 0% | MCP-1.2 | Server + 3 tools + fixture tests | POC increment. OLS4/Monarch, Ensembl/NCBI, Open Targets. |
| `MCP-6.8` | POC s09 interoperability: validate_fhir_capability, search_fhir_resources, aggregate_count_query | MCP | Dharshini | Gopikasri | 8 | ⚪ Not started | 0% | MCP-1.2 | Server + 3 tools + aggregate-only tests | POC increment. HAPI R4 synthetic sandbox; aggregate only; small-cell suppression. |
| `MCP-6.9` | POC s10 document knowledge: ingest_document, search_project_documents, retrieve_passages | MCP | Dharshini | Gopikasri | 8 | ⚪ Not started | 0% | MCP-1.2 | Server + 3 tools + page-citation fixtures | POC increment. Synthetic protocol only; access filter runs before retrieval. |
| `MCP-6.10` | POC s11 clinical operations: get_study_status, get_site_status, get_enrolment_status | MCP | Dharshini | Gopikasri | 8 | ⚪ Not started | 0% | MCP-5.3 | Server + 3 tools + synthetic adapter tests | POC increment. REDCap/Jira dev sandbox or synthetic adapter; read-only. |
| `MCP-6.11` | POC s12 analytics and RWE: trial_landscape_analytics, publication_trend_analytics | MCP | Dharshini | Gopikasri | 8 | ⚪ Not started | 0% | MCP-5.3, MCP-2.1 | Server + 2 tools + aggregate tests | POC increment. Snapshot analytics only; aggregate-only output. |
| `MCP-6.12` | POC s13 public health: search_indicators, get_indicator_series, get_health_system_capacity | MCP | Gopikasri | Dharshini | 8 | ⚪ Not started | 0% | MCP-1.2 | Server + 3 tools + fixture tests | POC increment. WHO GHO, World Bank, OECD. |
| `MCP-6.13` | POC s14 provider and organisation: search_npi_providers, get_provider_profile, get_open_payments | MCP | Gopikasri | Dharshini | 8 | ⚪ Not started | 0% | MCP-1.2 | Server + 3 tools + transparency badge | POC increment. NPPES, CMS and Open Payments; transparency context only. |
| `MCP-6.14` | POC s15 datasets and imaging: search_omics_datasets, search_imaging_collections, search_cancer_genomics_cohorts | MCP | Gopikasri | Dharshini | 8 | ⚪ Not started | 0% | MCP-1.2 | Server + 3 tools + metadata tests | POC increment. Metadata only; never download pixels or sequences. |
| `MCP-6.15` | POC s16 productivity actions: draft_email, create_task, send_email behind approval token | MCP | Dharshini | Gopikasri | 8 | ⚪ Not started | 0% | MCP-5.3 | Server + 3 tools + approval-token tests | POC increment. Simulated adapters; no real external writes; payload hash approval. |
| `MCP-6.16` | POC manifests and docs for all 16 servers: schemas, source terms, disclaimers, registry entries | MCP | Dharshini | Gopikasri | 3 | ⚪ Not started | 0% | MCP-5.3 | 16 manifests + registry entries + tool docs | POC increment. Every active POC server visible; Tier X remains link-out only. |
| `BE-6.4` | POC multi-server orchestration: register 16 manifests, route by capability, per-server timeout, partial results | Backend | Gopikasri | Dharshini | 5 | ⚪ Not started | 0% | MCP-5.3 | Capability routing + timeout + partial envelope tests | POC increment. One failing server does not fail the whole answer. |
| `BE-6.5` | POC evidence envelope v2: provenance, citation resolution, honesty badges and source-term flags | Backend | Dharshini | Gopikasri | 3 | ⚪ Not started | 0% | MCP-1.3 | Provenance/citation/honesty tests | POC increment. Applies to all 16 servers; unresolved citations are stripped. |
| `BE-6.6` | POC s10 RAG path: ingest, ACL check before retrieval, page/section citations, revocation purge hook | Backend | Dharshini | Gopikasri | 5 | ⚪ Not started | 0% | MCP-6.9 | Ingest/ACL/retrieve/citation tests | POC increment. Synthetic protocol only; revoked content never reaches retrieval. |
| `BE-6.7` | POC s16 write approval: payload preview, SHA-256 token, audit row, refuse changed payload | Backend | Gopikasri | Dharshini | 3 | ⚪ Not started | 0% | MCP-6.15 | Preview + token + audit + refusal tests | POC increment. No auto-execute; one-time token bound to the exact payload. |
| `BE-6.8` | POC evaluation harness: per-server golden questions, citation resolution, partial/warning paths | Backend | Dharshini | Gopikasri | 3 | ⚪ Not started | 0% | BE-6.5 | Per-server golden set + report | POC increment. Run in CI with fixtures; live smoke stays opt-in. |
| `BE-6.9` | POC synthetic demo tenant: seed and reset data for s10, s11 and s12 | Backend | Gopikasri | Dharshini | 3 | ⚪ Not started | 0% | BE-6.4 | Synthetic seed pack + reset script | POC increment. Labelled synthetic; no PHI; reproducible demo state. |
| `FE-6.4` | POC multi-server answer surface: sources grouped by server, server badges, partial warning, honesty badges | Frontend | Ruthravarshan | Gopikasri | 5 | ⚪ Not started | 0% | BE-6.4, BE-6.5 | Grouped sources + partial warning + badge components | POC increment. Keep partial state; retry only the failed server. |
| `FE-6.5` | POC server catalogue and status page: 16 servers, POC tools, sources, live/error/terms state | Frontend | Ruthravarshan | Gopikasri | 3 | ⚪ Not started | 0% | MCP-6.16, BE-5.2 | 16-server catalogue with POC depth and limitations | POC increment. Shows what is live, link-out only, or out of POC scope. |
| `FE-6.6` | POC record explorer: generic manifest-driven view plus trial, drug, safety, guideline, disease and public-health cards | Frontend | Ruthravarshan | Gopikasri | 5 | ⚪ Not started | 0% | BE-6.4 | Record explorer + server-specific cards | POC increment. Missing fields render Not reported; no fabricated values. |
| `FE-6.7` | POC approval UI for s16: payload preview, approve/cancel, token status and audit trail | Frontend | Ruthravarshan | Gopikasri | 3 | ⚪ Not started | 0% | BE-6.7 | Approval drawer + audit trail | POC increment. No auto-execute; changed payload invalidates the approval. |
| `FE-6.8` | POC workbench: seeded question per server and side-by-side source comparison | Frontend | Ruthravarshan | Gopikasri | 3 | ⚪ Not started | 0% | FE-6.4 | Seeded questions + side-by-side source view | POC increment. One reproducible question per server for the demo. |
| `FE-6.9` | POC accessibility and responsive pass for all new POC screens | Frontend | Ruthravarshan | Gopikasri | 2 | ⚪ Not started | 0% | FE-6.4 | axe/Playwright checks + fixes | POC increment. Covers catalogue, explorer, answer surface and approval drawer. |
| `OPS-6.1` | POC test matrix: 16-server side-by-side checklist, fixtures and allowed live smoke | Ops | Dharshini | Gopikasri | 3 | ⚪ Not started | 0% | MCP-6.16 | 16-server checklist + smoke report | POC increment. Each server proves 2-3 tools and a UI path. |
| `OPS-6.2` | POC demo pack: 16-server scripted questions, expected sources, synthetic data and recording | Ops | Dharshini | Gopikasri | 3 | ⚪ Not started | 0% | FE-6.8 | Scripted demo + expected sources + recording | POC increment. Includes a known-limitations slide and retry path. |
| `OPS-6.3` | POC security and privacy gate: no PHI or secrets in logs, Tier X link-out, SSRF allow-list, writes disabled by default | Ops | Dharshini | Gopikasri | 2 | ⚪ Not started | 0% | BE-6.7 | Privacy/security checklist + sign-off | POC increment. Synthetic/public data only until Q9 approval. |
