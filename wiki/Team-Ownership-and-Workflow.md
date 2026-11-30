# Team Ownership & Ways of Working

## Rules of Engagement

1. **Definition of Done:** Merged to `dev` with tests passing and the deliverable demonstrable.
2. **Blocked Rule:** Set status to `Blocked` the same day a blocker appears and state the reason + owner in `Notes` / comments.
3. **Scoring Formula:** `Overall % = Σ(points × completion) ÷ Σ(points)`. `Done` = 100%, `Not started` = 0%, `In progress` / `Blocked` = `% complete`.
4. **3-Repo Boundaries:** Frontend never holds secrets or calls clinical APIs; Backend is the sole LLM/MCP/audit/DB orchestrator; MCP servers never call LLMs or persist tenant data.
5. **Profile P0 (Free-Only):** Only free services and public/synthetic data until InfoSec sign-off (`Q9`) and LLM route approval (`Q10`).

## Workload Summary

| Team Member | Primary Focus | Tasks | Points | Earned | % Complete |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Ruthravarshan** | Frontend (`React 18 + Vite`), UI kits, E2E/a11y, Cloudflare Pages, cross-reviews | 21 | 68 | 0.0 | 0% |
| **Gopikasri** | MCP Servers (`s01–s16`), `shared/http_client`, `cip-contracts`, PubMed/Trials/Drug tools | 23 | 74 | 0.0 | 0% |
| **Dharshini** | Backend (`FastAPI`), SSE streaming, LLM planner, Citation lock, OIDC, Render deploy | 24 | 74 | 0.0 | 0% |

## Ruthravarshan (0 / 21 done · 0%)

| ID | Stage | Repo | Task | Pts | Due | Status | % | Deliverable |
| :--- | :---: | :---: | :--- | :---: | :---: | :--- | :---: | :--- |
| `FE-0.1` | S0 | Frontend | Scaffold React 18 + TypeScript + Vite repo; ESLint, Prettier, folder structure | 3 | `2026-12-12` | ⚪ Not started | 0% | Runnable app on dev branch |
| `FE-0.2` | S0 | Frontend | Pick UI kit; wireframe Search, Publication detail and Assistant screens | 3 | `2026-12-12` | ⚪ Not started | 0% | Wireframes reviewed by team |
| `FE-0.3` | S0 | Frontend | Frontend CI: lint, type-check, Vitest on every PR | 2 | `2026-12-12` | ⚪ Not started | 0% | Green CI badge |
| `FE-1.1` | S1 | Frontend | App shell: layout, routing (Home, Search, Assistant, About), theme | 3 | `2026-12-26` | ⚪ Not started | 0% | Navigable shell |
| `FE-1.2` | S1 | Frontend | API client with VITE_API_BASE_URL; health call; 'Waking the server' state after 5 s | 3 | `2026-12-26` | ⚪ Not started | 0% | Status widget on Home |
| `FE-1.3` | S1 | Frontend | Review and sign off OpenAPI draft with backend | 1 | `2026-12-26` | ⚪ Not started | 0% | Signed-off contract |
| `FE-2.1` | S2 | Frontend | Literature search page: query, date range, publication type, result list, paging | 5 | `2027-01-15` | ⚪ Not started | 0% | Search page on real API |
| `FE-2.2` | S2 | Frontend | Publication detail drawer: abstract, authors, MeSH, PMID/DOI links, 'Not reported' | 3 | `2027-01-15` | ⚪ Not started | 0% | Drawer component + tests |
| `FE-2.3` | S2 | Frontend | Mock API (MSW) generated from OpenAPI so UI work is never blocked | 2 | `2027-01-15` | ⚪ Not started | 0% | Mocks for all S2 endpoints |
| `FE-3.1` | S3 | Frontend | Assistant chat page; SSE client for stage, token, citation, done, error events | 5 | `2027-02-05` | ⚪ Not started | 0% | Streaming chat UI |
| `FE-3.2` | S3 | Frontend | Citation chips [ref:PMID] open the publication drawer; trace panel of tool calls | 3 | `2027-02-05` | ⚪ Not started | 0% | Clickable citations |
| `FE-3.3` | S3 | Frontend | Badges: AI synthesis, Source verbatim, Not reported; partial-source warning banner | 2 | `2027-02-05` | ⚪ Not started | 0% | Badge components |
| `FE-4.1` | S4 | Frontend | Deploy to Cloudflare Pages; per-environment config | 2 | `2027-02-19` | ⚪ Not started | 0% | Public staging URL |
| `FE-4.2` | S4 | Frontend | Playwright E2E (search, chat) + axe accessibility checks | 3 | `2027-02-19` | ⚪ Not started | 0% | Tests in CI |
| `FE-4.3` | S4 | Frontend | Polish loading, empty and error states; write demo script | 2 | `2027-02-19` | ⚪ Not started | 0% | Demo-ready UI |
| `FE-5.1` | S5 | Frontend | Trials explorer page: search, filters, trial card | 5 | `2027-04-02` | ⚪ Not started | 0% | Trials page on real API |
| `FE-5.2` | S5 | Frontend | Multi-source answer view: sources grouped by server; ConflictBanner | 5 | `2027-04-02` | ⚪ Not started | 0% | Multi-source UI |
| `FE-5.3` | S5 | Frontend | Server status page from /api/v1/servers | 3 | `2027-04-02` | ⚪ Not started | 0% | Status page |
| `FE-6.1` | S6 | Frontend | OIDC login (PKCE), user menu, protected routes | 5 | `2027-05-14` | ⚪ Not started | 0% | Login flow |
| `FE-6.2` | S6 | Frontend | Conversation history list + resume (Last-Event-ID) | 3 | `2027-05-14` | ⚪ Not started | 0% | History sidebar |
| `FE-6.3` | S6 | Frontend | Export answer (Markdown/PDF) + Drug profile page | 5 | `2027-05-14` | ⚪ Not started | 0% | Export + drug page |

## Gopikasri (0 / 23 done · 0%)

| ID | Stage | Repo | Task | Pts | Due | Status | % | Deliverable |
| :--- | :---: | :---: | :--- | :---: | :---: | :--- | :---: | :--- |
| `BE-0.1` | S0 | Backend | Scaffold FastAPI repo: pyproject, ruff, mypy, pytest, Dockerfile | 3 | `2026-12-12` | ⚪ Not started | 0% | Runnable /docs page locally |
| `BE-0.2` | S0 | Backend | Backend CI: lint, tests, Docker build on every PR | 2 | `2026-12-12` | ⚪ Not started | 0% | Green CI badge |
| `MCP-0.1` | S0 | MCP | Register NCBI API key with shared contact email (Q7); add to .env.example | 1 | `2026-12-12` | ⚪ Not started | 0% | Key stored in GitHub secrets |
| `MCP-0.4` | S0 | MCP | Spike: call PubMed esearch/efetch with httpx; save sample responses as fixtures | 2 | `2026-12-12` | ⚪ Not started | 0% | fixtures/ folder + notes |
| `BE-1.1` | S1 | Backend | /api/v1/health and /api/v1/version; pydantic-settings config; CORS | 2 | `2026-12-26` | ⚪ Not started | 0% | Endpoints live locally |
| `BE-1.2` | S1 | Backend | OpenAPI draft for literature search and chat endpoints | 2 | `2026-12-26` | ⚪ Not started | 0% | openapi.yaml shared |
| `MCP-1.1` | S1 | MCP | cip-contracts v0.1: Provenance, ToolEnvelope, Publication (Pydantic) | 3 | `2026-12-26` | ⚪ Not started | 0% | Installable package |
| `BE-1.3` | S1 | Backend | RFC 7807 error handler + trace_id middleware | 2 | `2026-12-26` | ⚪ Not started | 0% | Errors return problem+json |
| `MCP-2.1` | S2 | MCP | Tool search_pubmed (esearch + esummary): filters, paging | 5 | `2027-01-15` | ⚪ Not started | 0% | Tool + fixture tests |
| `MCP-2.2` | S2 | MCP | shared/rate_limit: token bucket from registry (3 req/s anon, 10 with key) | 2 | `2027-01-15` | ⚪ Not started | 0% | Unit tests green |
| `BE-2.1` | S2 | Backend | POST /api/v1/tools/{server}/{tool}/run + GET /api/v1/explore/literature (no LLM) | 3 | `2027-01-15` | ⚪ Not started | 0% | Endpoints + tests |
| `BE-3.1` | S3 | Backend | LLMProvider interface + one provider adapter with pinned model (after Q10) | 3 | `2027-02-05` | ⚪ Not started | 0% | Adapter + tests with fake LLM |
| `BE-3.2` | S3 | Backend | Planner v1: intent → single-MCP route; picks PubMed tool + args via structured output | 4 | `2027-02-05` | ⚪ Not started | 0% | Planner + 20 test prompts |
| `MCP-3.1` | S3 | MCP | Tool get_fulltext (BioC PMC, open-access only) | 3 | `2027-02-05` | ⚪ Not started | 0% | Tool + fixture tests |
| `BE-4.1` | S4 | Backend | Harden Dockerfile; deploy backend to Render Free with MCP in-process | 3 | `2027-02-19` | ⚪ Not started | 0% | Live backend URL |
| `MCP-4.1` | S4 | MCP | Golden eval set: 30 PubMed questions with expected PMIDs + eval script | 3 | `2027-02-19` | ⚪ Not started | 0% | Eval report |
| `BE-4.2` | S4 | Backend | Structured JSON logs + OpenTelemetry span per tool call | 1 | `2027-02-19` | ⚪ Not started | 0% | Logs show trace_id per call |
| `MCP-5.1` | S5 | MCP | s01 trial registry server: search_trials, get_trial (ClinicalTrials.gov v2) | 8 | `2027-04-02` | ⚪ Not started | 0% | Server + tests |
| `BE-5.1` | S5 | Backend | Multi-MCP planner: async DAG, parallel calls, per-tool timeout, partial results | 6 | `2027-04-02` | ⚪ Not started | 0% | Executor + tests |
| `BE-5.2` | S5 | Backend | GET /api/v1/servers discovery endpoint | 2 | `2027-04-02` | ⚪ Not started | 0% | Endpoint + tests |
| `MCP-6.1` | S6 | MCP | s02 expansion: search_epmc, resolve_doi (Crossref), get_oa_locations (Unpaywall) | 6 | `2027-05-14` | ⚪ Not started | 0% | 3 tools + tests |
| `BE-6.1` | S6 | Backend | Composite workflow trial_publication_linkage (s01 + s02) in backend workflow engine | 5 | `2027-05-14` | ⚪ Not started | 0% | Workflow + tests |
| `BE-6.2` | S6 | Backend | Conversation persistence in Supabase + resume | 3 | `2027-05-14` | ⚪ Not started | 0% | Tables + endpoints |

## Dharshini (0 / 24 done · 0%)

| ID | Stage | Repo | Task | Pts | Due | Status | % | Deliverable |
| :--- | :---: | :---: | :--- | :---: | :---: | :--- | :---: | :--- |
| `MCP-0.2` | S0 | MCP | Scaffold MCP repo: shared/, servers/, registry/ (merge temp/first into dev) | 3 | `2026-12-12` | ⚪ Not started | 0% | Repo layout per docs/01 section 6 |
| `MCP-0.3` | S0 | MCP | MCP CI: lint, tests; nightly probe workflow (probe_endpoints.py) | 2 | `2026-12-12` | ⚪ Not started | 0% | Green CI + nightly run |
| `BE-0.3` | S0 | Backend | Spike: hello-world FastMCP server called from a Python client | 2 | `2026-12-12` | ⚪ Not started | 0% | Demo + short README note |
| `OPS-0.1` | S0 | MCP | Branch protection, PR template, CODEOWNERS in all 3 repos | 1 | `2026-12-12` | ⚪ Not started | 0% | Rules active on main and dev |
| `MCP-1.2` | S1 | MCP | shared/http_client: async httpx, UA with contact, timeouts, retries on 429/5xx | 3 | `2026-12-26` | ⚪ Not started | 0% | Unit tests green |
| `MCP-1.3` | S1 | MCP | shared/provenance: envelope builder + SHA-256 payload hash | 2 | `2026-12-26` | ⚪ Not started | 0% | Unit tests green |
| `MCP-1.4` | S1 | MCP | s02_literature skeleton: FastMCP app, health tool, manifest.yaml | 2 | `2026-12-26` | ⚪ Not started | 0% | Server starts; health tool OK |
| `BE-1.4` | S1 | Backend | Backend MCP client, in-process transport: discover s02, call health | 2 | `2026-12-26` | ⚪ Not started | 0% | /api/v1/health shows s02 OK |
| `MCP-2.3` | S2 | MCP | Tool get_publication (efetch XML parse + PMC ID Converter) | 5 | `2027-01-15` | ⚪ Not started | 0% | Tool + fixture tests |
| `MCP-2.4` | S2 | MCP | Recorded-fixture (respx) + contract tests for both tools | 3 | `2027-01-15` | ⚪ Not started | 0% | Tests in CI |
| `BE-2.2` | S2 | Backend | Backend tool registry: load manifest, validate args (JSON Schema), map failures to partial=true | 2 | `2027-01-15` | ⚪ Not started | 0% | Registry module + tests |
| `BE-3.3` | S3 | Backend | SSE endpoint POST /api/v1/conversations/{id}/messages (stage, plan, trace, token, citation, done) | 4 | `2027-02-05` | ⚪ Not started | 0% | Streaming endpoint |
| `BE-3.4` | S3 | Backend | Citation-locked synthesis: [ref:PMID] per claim; strip unresolved; wrap evidence as untrusted | 3 | `2027-02-05` | ⚪ Not started | 0% | Synthesis module + tests |
| `MCP-3.2` | S3 | MCP | Tools convert_ids + get_citation_metrics (iCite) | 3 | `2027-02-05` | ⚪ Not started | 0% | Tools + fixture tests |
| `MCP-4.2` | S4 | MCP | shared/cache: in-process TTL cache (Upstash adapter optional) | 2 | `2027-02-19` | ⚪ Not started | 0% | Cache hit on repeat query |
| `BE-4.3` | S4 | Backend | Audit log v1: append-only tool_execution table in Supabase cip-app | 3 | `2027-02-19` | ⚪ Not started | 0% | Rows written per tool call |
| `MCP-4.3` | S4 | MCP | Update docs/servers/s02_literature.md, run build_docs.py, write v0.1 release notes | 2 | `2027-02-19` | ⚪ Not started | 0% | Docs + release notes |
| `MCP-5.2` | S5 | MCP | s08 terminology server: resolve_concept (MeSH, RxNav) | 8 | `2027-04-02` | ⚪ Not started | 0% | Server + tests |
| `MCP-5.3` | S5 | MCP | Registry loader: sources.yaml → runtime policy; status != active is invisible | 3 | `2027-04-02` | ⚪ Not started | 0% | Loader + tests |
| `BE-5.3` | S5 | Backend | Entity-resolution step: call s08 before s01/s02 | 3 | `2027-04-02` | ⚪ Not started | 0% | Pipeline step + tests |
| `BE-5.4` | S5 | Backend | CIP_MCP_TRANSPORT switch (inproc or http) with one HTTP-mode test | 2 | `2027-04-02` | ⚪ Not started | 0% | Config flag + test |
| `MCP-6.2` | S6 | MCP | s04 drug server: normalize_drug (RxNorm), get_label (DailyMed), adverse events (openFDA) + server-side disclaimer | 8 | `2027-05-14` | ⚪ Not started | 0% | Server + tests |
| `BE-6.3` | S6 | Backend | OIDC token validation + tenant context on every request | 3 | `2027-05-14` | ⚪ Not started | 0% | Auth middleware + tests |
| `MCP-6.3` | S6 | MCP | Nightly live probe + drift alert for all active sources | 3 | `2027-05-14` | ⚪ Not started | 0% | Nightly report |
