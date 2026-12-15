# Full Task Backlog

> Total: **68 tasks** · **216 points** · **41% complete** (updated `2026-12-15 13:43 UTC`)

## S0 · Foundations & onboarding (`2026-12-01` → `2026-12-12`)

| ID | Task | Repo | Owner | Reviewer | Pts | Planned | Status | % | Actual End | Depends On | Deliverable | Notes |
| :--- | :--- | :---: | :--- | :--- | :---: | :--- | :--- | :---: | :---: | :--- | :--- | :--- |
| `FE-0.1` | Scaffold React 18 + TypeScript + Vite repo; ESLint, Prettier, folder structure | Frontend | Ruthravarshan | Gopikasri | 3 | `2026-12-01` → `2026-12-12` | 🟢 Done | 100% | `2026-12-15` | — | Runnable app on dev branch | Merged on dev (PR #1, 63c5e65). |
| `FE-0.2` | Pick UI kit; wireframe Search, Publication detail and Assistant screens | Frontend | Ruthravarshan | Gopikasri | 3 | `2026-12-01` → `2026-12-12` | 🟢 Done | 100% | `2026-12-15` | — | Wireframes reviewed by team | Merged on dev (PR #1, 63c5e65; PR #4, b6d99a7). |
| `FE-0.3` | Frontend CI: lint, type-check, Vitest on every PR | Frontend | Ruthravarshan | Gopikasri | 2 | `2026-12-01` → `2026-12-12` | 🟢 Done | 100% | `2026-12-15` | FE-0.1 | Green CI badge | Frontend CI (.github/workflows/ci.yml) active on dev. |
| `BE-0.1` | Scaffold FastAPI repo: pyproject, ruff, mypy, pytest, Dockerfile | Backend | Gopikasri | Dharshini | 3 | `2026-12-01` → `2026-12-12` | 🟢 Done | 100% | `2026-12-15` | — | Runnable /docs page locally | FastAPI scaffold, pyproject, ruff, mypy, pytest, Dockerfile, /api/v1/health merged (PR #3, 3db1c48). |
| `BE-0.2` | Backend CI: lint, tests, Docker build on every PR | Backend | Gopikasri | Dharshini | 2 | `2026-12-01` → `2026-12-12` | ⚪ Not started | 0% | `—` | BE-0.1 | Green CI badge | — |
| `MCP-0.1` | Register NCBI API key with shared contact email (Q7); add to .env.example | MCP | Gopikasri | Dharshini | 1 | `2026-12-01` → `2026-12-12` | ⚪ Not started | 0% | `—` | — | Key stored in GitHub secrets | — |
| `MCP-0.4` | Spike: call PubMed esearch/efetch with httpx; save sample responses as fixtures | MCP | Gopikasri | Dharshini | 2 | `2026-12-01` → `2026-12-12` | ⚪ Not started | 0% | `—` | — | fixtures/ folder + notes | — |
| `MCP-0.2` | Scaffold MCP repo: shared/, servers/, registry/ (merge temp/first into dev) | MCP | Dharshini | Gopikasri | 3 | `2026-12-01` → `2026-12-12` | 🟢 Done | 100% | `2026-12-15` | — | Repo layout per docs/01 section 6 | shared/, servers/, registry/ scaffold merged (PR #3, e0021c4). |
| `MCP-0.3` | MCP CI: lint, tests; nightly probe workflow (probe_endpoints.py) | MCP | Dharshini | Gopikasri | 2 | `2026-12-01` → `2026-12-12` | 🔵 In progress | 50% | `—` | MCP-0.2 | Green CI + nightly run | CI workflow (.github/workflows/ci.yml) active on dev; nightly probe workflow pending. |
| `BE-0.3` | Spike: hello-world FastMCP server called from a Python client | Backend | Dharshini | Gopikasri | 2 | `2026-12-01` → `2026-12-12` | ⚪ Not started | 0% | `—` | — | Demo + short README note | — |
| `OPS-0.1` | Branch protection, PR template, CODEOWNERS in all 3 repos | MCP | Dharshini | Gopikasri | 1 | `2026-12-01` → `2026-12-12` | 🔵 In progress | 80% | `—` | — | Rules active on main and dev | Branch rulesets (repo-rulesets.json) & PR templates active on all 3 repos; CODEOWNERS pending. |

## S1 · Contracts & walking skeleton (`2026-12-14` → `2026-12-26`)

| ID | Task | Repo | Owner | Reviewer | Pts | Planned | Status | % | Actual End | Depends On | Deliverable | Notes |
| :--- | :--- | :---: | :--- | :--- | :---: | :--- | :--- | :---: | :---: | :--- | :--- | :--- |
| `FE-1.1` | App shell: layout, routing (Home, Search, Assistant, About), theme | Frontend | Ruthravarshan | Gopikasri | 3 | `2026-12-14` → `2026-12-26` | 🟢 Done | 100% | `2026-12-15` | FE-0.1 | Navigable shell | AppShell, routing, CommandPalette, theme/scope/density merged (PR #4, PR #8). |
| `FE-1.2` | API client with VITE_API_BASE_URL; health call; 'Waking the server' state after 5 s | Frontend | Ruthravarshan | Gopikasri | 3 | `2026-12-14` → `2026-12-26` | 🟢 Done | 100% | `2026-12-15` | BE-1.1 | Status widget on Home | API client, HealthStatusWidget, 5s cold-start state merged (PR #4). |
| `FE-1.3` | Review and sign off OpenAPI draft with backend | Frontend | Ruthravarshan | Gopikasri | 1 | `2026-12-14` → `2026-12-26` | ⚪ Not started | 0% | `—` | BE-1.2 | Signed-off contract | — |
| `BE-1.1` | /api/v1/health and /api/v1/version; pydantic-settings config; CORS | Backend | Gopikasri | Dharshini | 2 | `2026-12-14` → `2026-12-26` | 🔵 In progress | 60% | `—` | BE-0.1 | Endpoints live locally | /api/v1/health, pydantic-settings config, CORS merged (PR #3); /api/v1/version pending. |
| `BE-1.2` | OpenAPI draft for literature search and chat endpoints | Backend | Gopikasri | Dharshini | 2 | `2026-12-14` → `2026-12-26` | ⚪ Not started | 0% | `—` | — | openapi.yaml shared | — |
| `MCP-1.1` | cip-contracts v0.1: Provenance, ToolEnvelope, Publication (Pydantic) | MCP | Gopikasri | Dharshini | 3 | `2026-12-14` → `2026-12-26` | ⚪ Not started | 0% | `—` | — | Installable package | — |
| `BE-1.3` | RFC 7807 error handler + trace_id middleware | Backend | Gopikasri | Dharshini | 2 | `2026-12-14` → `2026-12-26` | ⚪ Not started | 0% | `—` | BE-1.1 | Errors return problem+json | — |
| `MCP-1.2` | shared/http_client: async httpx, UA with contact, timeouts, retries on 429/5xx | MCP | Dharshini | Gopikasri | 3 | `2026-12-14` → `2026-12-26` | 🟢 Done | 100% | `2026-12-15` | MCP-0.2 | Unit tests green | shared/http_client async httpx, retries, circuit breaker merged (PR #4, 2fcd6da). |
| `MCP-1.3` | shared/provenance: envelope builder + SHA-256 payload hash | MCP | Dharshini | Gopikasri | 2 | `2026-12-14` → `2026-12-26` | 🟢 Done | 100% | `2026-12-15` | MCP-1.1 | Unit tests green | shared/provenance envelope builder & sha256_parts merged (PR #5, PR #7). |
| `MCP-1.4` | s02_literature skeleton: FastMCP app, health tool, manifest.yaml | MCP | Dharshini | Gopikasri | 2 | `2026-12-14` → `2026-12-26` | 🟢 Done | 100% | `2026-12-15` | MCP-0.2 | Server starts; health tool OK | s02_literature skeleton, health tool, manifest.yaml, tests merged (PR #3, PR #5). |
| `BE-1.4` | Backend MCP client, in-process transport: discover s02, call health | Backend | Dharshini | Gopikasri | 2 | `2026-12-14` → `2026-12-26` | ⚪ Not started | 0% | `—` | MCP-1.4 | /api/v1/health shows s02 OK | — |

## S2 · PubMed MCP server v1 (`2026-12-28` → `2027-01-15`)

| ID | Task | Repo | Owner | Reviewer | Pts | Planned | Status | % | Actual End | Depends On | Deliverable | Notes |
| :--- | :--- | :---: | :--- | :--- | :---: | :--- | :--- | :---: | :---: | :--- | :--- | :--- |
| `FE-2.1` | Literature search page: query, date range, publication type, result list, paging | Frontend | Ruthravarshan | Gopikasri | 5 | `2026-12-28` → `2027-01-15` | 🟢 Done | 100% | `2026-12-15` | BE-2.1 | Search page on real API | SearchPage, filters, paging, tests merged (PR #4, b6d99a7). |
| `FE-2.2` | Publication detail drawer: abstract, authors, MeSH, PMID/DOI links, 'Not reported' | Frontend | Ruthravarshan | Gopikasri | 3 | `2026-12-28` → `2027-01-15` | 🟢 Done | 100% | `2026-12-15` | FE-2.1 | Drawer component + tests | PublicationDrawer + NotReported fallbacks merged (PR #4). |
| `FE-2.3` | Mock API (MSW) generated from OpenAPI so UI work is never blocked | Frontend | Ruthravarshan | Gopikasri | 2 | `2026-12-28` → `2027-01-15` | 🟢 Done | 100% | `2026-12-15` | FE-1.3 | Mocks for all S2 endpoints | MSW handlers & fixtures merged (PR #4). |
| `MCP-2.1` | Tool search_pubmed (esearch + esummary): filters, paging | MCP | Gopikasri | Dharshini | 5 | `2026-12-28` → `2027-01-15` | 🟢 Done | 100% | `2026-12-15` | MCP-1.2 | Tool + fixture tests | search_pubmed ESearch/ESummary adapter & offline fixture tests merged (PR #7, 26fc353). |
| `MCP-2.2` | shared/rate_limit: token bucket from registry (3 req/s anon, 10 with key) | MCP | Gopikasri | Dharshini | 2 | `2026-12-28` → `2027-01-15` | 🟢 Done | 100% | `2026-12-15` | MCP-1.2 | Unit tests green | shared/rate_limit token bucket merged (PR #6, 7448f19). |
| `BE-2.1` | POST /api/v1/tools/{server}/{tool}/run + GET /api/v1/explore/literature (no LLM) | Backend | Gopikasri | Dharshini | 3 | `2026-12-28` → `2027-01-15` | ⚪ Not started | 0% | `—` | BE-2.2 | Endpoints + tests | — |
| `MCP-2.3` | Tool get_publication (efetch XML parse + PMC ID Converter) | MCP | Dharshini | Gopikasri | 5 | `2026-12-28` → `2027-01-15` | ⚪ Not started | 0% | `—` | MCP-1.2 | Tool + fixture tests | — |
| `MCP-2.4` | Recorded-fixture (respx) + contract tests for both tools | MCP | Dharshini | Gopikasri | 3 | `2026-12-28` → `2027-01-15` | ⚪ Not started | 0% | `—` | MCP-2.1 | Tests in CI | — |
| `BE-2.2` | Backend tool registry: load manifest, validate args (JSON Schema), map failures to partial=true | Backend | Dharshini | Gopikasri | 2 | `2026-12-28` → `2027-01-15` | ⚪ Not started | 0% | `—` | BE-1.4 | Registry module + tests | — |

## S3 · AI assistant on PubMed (`2027-01-18` → `2027-02-05`)

| ID | Task | Repo | Owner | Reviewer | Pts | Planned | Status | % | Actual End | Depends On | Deliverable | Notes |
| :--- | :--- | :---: | :--- | :--- | :---: | :--- | :--- | :---: | :---: | :--- | :--- | :--- |
| `FE-3.1` | Assistant chat page; SSE client for stage, token, citation, done, error events | Frontend | Ruthravarshan | Gopikasri | 5 | `2027-01-18` → `2027-02-05` | 🟢 Done | 100% | `2026-12-15` | BE-3.3 | Streaming chat UI | AssistantPage + SSE client merged (PR #4). |
| `FE-3.2` | Citation chips [ref:PMID] open the publication drawer; trace panel of tool calls | Frontend | Ruthravarshan | Gopikasri | 3 | `2027-01-18` → `2027-02-05` | 🟢 Done | 100% | `2026-12-15` | FE-3.1 | Clickable citations | CitationText, TracePanel, ArtifactCanvas merged (PR #4) & tested (PR #9). |
| `FE-3.3` | Badges: AI synthesis, Source verbatim, Not reported; partial-source warning banner | Frontend | Ruthravarshan | Gopikasri | 2 | `2027-01-18` → `2027-02-05` | 🟢 Done | 100% | `2026-12-15` | FE-3.1 | Badge components | HonestyBadge, NotReported, PartialSourceBanner merged (PR #4) & tested (PR #9). |
| `BE-3.1` | LLMProvider interface + one provider adapter with pinned model (after Q10) | Backend | Gopikasri | Dharshini | 3 | `2027-01-18` → `2027-02-05` | ⚪ Not started | 0% | `—` | — | Adapter + tests with fake LLM | — |
| `BE-3.2` | Planner v1: intent → single-MCP route; picks PubMed tool + args via structured output | Backend | Gopikasri | Dharshini | 4 | `2027-01-18` → `2027-02-05` | ⚪ Not started | 0% | `—` | BE-3.1 | Planner + 20 test prompts | — |
| `MCP-3.1` | Tool get_fulltext (BioC PMC, open-access only) | MCP | Gopikasri | Dharshini | 3 | `2027-01-18` → `2027-02-05` | ⚪ Not started | 0% | `—` | MCP-2.3 | Tool + fixture tests | — |
| `BE-3.3` | SSE endpoint POST /api/v1/conversations/{id}/messages (stage, plan, trace, token, citation, done) | Backend | Dharshini | Gopikasri | 4 | `2027-01-18` → `2027-02-05` | ⚪ Not started | 0% | `—` | BE-1.3 | Streaming endpoint | — |
| `BE-3.4` | Citation-locked synthesis: [ref:PMID] per claim; strip unresolved; wrap evidence as untrusted | Backend | Dharshini | Gopikasri | 3 | `2027-01-18` → `2027-02-05` | ⚪ Not started | 0% | `—` | BE-3.1 | Synthesis module + tests | — |
| `MCP-3.2` | Tools convert_ids + get_citation_metrics (iCite) | MCP | Dharshini | Gopikasri | 3 | `2027-01-18` → `2027-02-05` | ⚪ Not started | 0% | `—` | MCP-1.2 | Tools + fixture tests | — |

## S4 · MVP hardening & deploy (v0.1) (`2027-02-08` → `2027-02-19`)

| ID | Task | Repo | Owner | Reviewer | Pts | Planned | Status | % | Actual End | Depends On | Deliverable | Notes |
| :--- | :--- | :---: | :--- | :--- | :---: | :--- | :--- | :---: | :---: | :--- | :--- | :--- |
| `FE-4.1` | Deploy to Cloudflare Pages; per-environment config | Frontend | Ruthravarshan | Gopikasri | 2 | `2027-02-08` → `2027-02-19` | 🔵 In progress | 70% | `—` | — | Public staging URL | Cloudflare Pages workflow & config merged (PR #6, ce8610f); awaiting secrets & live staging URL. |
| `FE-4.2` | Playwright E2E (search, chat) + axe accessibility checks | Frontend | Ruthravarshan | Gopikasri | 3 | `2027-02-08` → `2027-02-19` | 🟢 Done | 100% | `2026-12-15` | — | Tests in CI | Playwright E2E + axe a11y checks merged (PR #5, PR #6). |
| `FE-4.3` | Polish loading, empty and error states; write demo script | Frontend | Ruthravarshan | Gopikasri | 2 | `2027-02-08` → `2027-02-19` | 🟢 Done | 100% | `2026-12-15` | — | Demo-ready UI | Empty/loading/error states, ErrorBoundary, RouteMeta, demo script merged (PR #7, PR #8). |
| `BE-4.1` | Harden Dockerfile; deploy backend to Render Free with MCP in-process | Backend | Gopikasri | Dharshini | 3 | `2027-02-08` → `2027-02-19` | ⚪ Not started | 0% | `—` | — | Live backend URL | — |
| `MCP-4.1` | Golden eval set: 30 PubMed questions with expected PMIDs + eval script | MCP | Gopikasri | Dharshini | 3 | `2027-02-08` → `2027-02-19` | ⚪ Not started | 0% | `—` | — | Eval report | — |
| `BE-4.2` | Structured JSON logs + OpenTelemetry span per tool call | Backend | Gopikasri | Dharshini | 1 | `2027-02-08` → `2027-02-19` | ⚪ Not started | 0% | `—` | — | Logs show trace_id per call | — |
| `MCP-4.2` | shared/cache: in-process TTL cache (Upstash adapter optional) | MCP | Dharshini | Gopikasri | 2 | `2027-02-08` → `2027-02-19` | ⚪ Not started | 0% | `—` | — | Cache hit on repeat query | — |
| `BE-4.3` | Audit log v1: append-only tool_execution table in Supabase cip-app | Backend | Dharshini | Gopikasri | 3 | `2027-02-08` → `2027-02-19` | ⚪ Not started | 0% | `—` | — | Rows written per tool call | — |
| `MCP-4.3` | Update docs/servers/s02_literature.md, run build_docs.py, write v0.1 release notes | MCP | Dharshini | Gopikasri | 2 | `2027-02-08` → `2027-02-19` | ⚪ Not started | 0% | `—` | — | Docs + release notes | — |

## S5 · Multiple MCP servers (`2027-02-22` → `2027-04-02`)

| ID | Task | Repo | Owner | Reviewer | Pts | Planned | Status | % | Actual End | Depends On | Deliverable | Notes |
| :--- | :--- | :---: | :--- | :--- | :---: | :--- | :--- | :---: | :---: | :--- | :--- | :--- |
| `FE-5.1` | Trials explorer page: search, filters, trial card | Frontend | Ruthravarshan | Gopikasri | 5 | `2027-02-22` → `2027-04-02` | 🟢 Done | 100% | `2026-12-15` | MCP-5.1 | Trials page on real API | TrialsPage + MSW mocks + Vitest/axe tests on feat/fe-s5-s6-complete-ui (9d1e22a); PR to dev pending. |
| `FE-5.2` | Multi-source answer view: sources grouped by server; ConflictBanner | Frontend | Ruthravarshan | Gopikasri | 5 | `2027-02-22` → `2027-04-02` | 🟢 Done | 100% | `2026-12-15` | BE-5.1 | Multi-source UI | ConflictBanner + MultiSourceCitations + conflict SSE event on feat/fe-s5-s6-complete-ui (9d1e22a); PR to dev pending. |
| `FE-5.3` | Server status page from /api/v1/servers | Frontend | Ruthravarshan | Gopikasri | 3 | `2027-02-22` → `2027-04-02` | 🟢 Done | 100% | `2026-12-15` | BE-5.2 | Status page | ServersPage (/api/v1/servers) + MSW mocks + tests on feat/fe-s5-s6-complete-ui (9d1e22a); PR to dev pending. |
| `MCP-5.1` | s01 trial registry server: search_trials, get_trial (ClinicalTrials.gov v2) | MCP | Gopikasri | Dharshini | 8 | `2027-02-22` → `2027-04-02` | ⚪ Not started | 0% | `—` | — | Server + tests | — |
| `BE-5.1` | Multi-MCP planner: async DAG, parallel calls, per-tool timeout, partial results | Backend | Gopikasri | Dharshini | 6 | `2027-02-22` → `2027-04-02` | ⚪ Not started | 0% | `—` | — | Executor + tests | — |
| `BE-5.2` | GET /api/v1/servers discovery endpoint | Backend | Gopikasri | Dharshini | 2 | `2027-02-22` → `2027-04-02` | ⚪ Not started | 0% | `—` | — | Endpoint + tests | — |
| `MCP-5.2` | s08 terminology server: resolve_concept (MeSH, RxNav) | MCP | Dharshini | Gopikasri | 8 | `2027-02-22` → `2027-04-02` | ⚪ Not started | 0% | `—` | — | Server + tests | — |
| `MCP-5.3` | Registry loader: sources.yaml → runtime policy; status != active is invisible | MCP | Dharshini | Gopikasri | 3 | `2027-02-22` → `2027-04-02` | ⚪ Not started | 0% | `—` | — | Loader + tests | — |
| `BE-5.3` | Entity-resolution step: call s08 before s01/s02 | Backend | Dharshini | Gopikasri | 3 | `2027-02-22` → `2027-04-02` | ⚪ Not started | 0% | `—` | MCP-5.2 | Pipeline step + tests | — |
| `BE-5.4` | CIP_MCP_TRANSPORT switch (inproc or http) with one HTTP-mode test | Backend | Dharshini | Gopikasri | 2 | `2027-02-22` → `2027-04-02` | ⚪ Not started | 0% | `—` | — | Config flag + test | — |

## S6 · Multiple tools & integrations (`2027-04-05` → `2027-05-14`)

| ID | Task | Repo | Owner | Reviewer | Pts | Planned | Status | % | Actual End | Depends On | Deliverable | Notes |
| :--- | :--- | :---: | :--- | :--- | :---: | :--- | :--- | :---: | :---: | :--- | :--- | :--- |
| `FE-6.1` | OIDC login (PKCE), user menu, protected routes | Frontend | Ruthravarshan | Gopikasri | 5 | `2027-04-05` → `2027-05-14` | 🔵 In progress | 90% | `—` | BE-6.3 | Login flow | OIDC PKCE client, UserMenu, ProtectedRoute on feat/fe-s5-s6-complete-ui (9d1e22a); awaiting IDP config & PR merge. |
| `FE-6.2` | Conversation history list + resume (Last-Event-ID) | Frontend | Ruthravarshan | Gopikasri | 3 | `2027-04-05` → `2027-05-14` | 🟢 Done | 100% | `2026-12-15` | BE-6.2 | History sidebar | HistoryPage + Last-Event-ID resume in AssistantPage on feat/fe-s5-s6-complete-ui (9d1e22a); PR to dev pending. |
| `FE-6.3` | Export answer (Markdown/PDF) + Drug profile page | Frontend | Ruthravarshan | Gopikasri | 5 | `2027-04-05` → `2027-05-14` | 🟢 Done | 100% | `2026-12-15` | MCP-6.2 | Export + drug page | Markdown/Print-PDF export + DrugsPage (FAERS PRR + disclaimer) on feat/fe-s5-s6-complete-ui (9d1e22a); PR to dev pending. |
| `MCP-6.1` | s02 expansion: search_epmc, resolve_doi (Crossref), get_oa_locations (Unpaywall) | MCP | Gopikasri | Dharshini | 6 | `2027-04-05` → `2027-05-14` | ⚪ Not started | 0% | `—` | — | 3 tools + tests | — |
| `BE-6.1` | Composite workflow trial_publication_linkage (s01 + s02) in backend workflow engine | Backend | Gopikasri | Dharshini | 5 | `2027-04-05` → `2027-05-14` | ⚪ Not started | 0% | `—` | — | Workflow + tests | — |
| `BE-6.2` | Conversation persistence in Supabase + resume | Backend | Gopikasri | Dharshini | 3 | `2027-04-05` → `2027-05-14` | ⚪ Not started | 0% | `—` | — | Tables + endpoints | — |
| `MCP-6.2` | s04 drug server: normalize_drug (RxNorm), get_label (DailyMed), adverse events (openFDA) + server-side disclaimer | MCP | Dharshini | Gopikasri | 8 | `2027-04-05` → `2027-05-14` | ⚪ Not started | 0% | `—` | — | Server + tests | — |
| `BE-6.3` | OIDC token validation + tenant context on every request | Backend | Dharshini | Gopikasri | 3 | `2027-04-05` → `2027-05-14` | ⚪ Not started | 0% | `—` | — | Auth middleware + tests | — |
| `MCP-6.3` | Nightly live probe + drift alert for all active sources | MCP | Dharshini | Gopikasri | 3 | `2027-04-05` → `2027-05-14` | ⚪ Not started | 0% | `—` | — | Nightly report | — |
