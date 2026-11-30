# Technical Requirements Document (TRD)

**Product:** Clinical Intelligence Platform (CIP)
**Version:** 1.0 (derived from [ARCHITECTURE.md](ARCHITECTURE.md), Parts III, V and VI)
**Audience:** Engineering leads, architects, security, DevOps, QA
**Companion document:** [BRD](BRD.md). Requirement IDs (BR, FR-G, AC) refer to the BRD.

---

## 1. Architecture Overview

CIP is delivered as three repositories with strict contracts.

| Repository | Role | Stack |
|---|---|---|
| `clinical-intelligence-frontend` | Experience only | React 18, TypeScript, Vite, TanStack Query, Zustand, Radix, ECharts, MapLibre |
| `clinical-intelligence-backend` | Identity, policy, orchestration, LLM, RAG, calculators, audit, data | Python 3.12, FastAPI, Pydantic v2, SQLAlchemy, Alembic, Celery/Arq, OpenTelemetry |
| `clinical-intelligence-mcp` | Source integration layer (16 domain servers) | Python, official MCP SDK, HTTPX, Pydantic v2, SciPy/NumPy/Statsmodels |

A shared `cip-contracts` package (semver) defines cross-repo models: TenantContext, ProjectContext, ConversationMessage, Plan, ToolExecution, Citation, Provenance, Derivation, ClinicalEntity, DocumentMetadata, RagChunk, AuditEvent, Artifact.

### 1.1 Inviolable boundaries

1. The frontend holds no credentials and never decides authorisation.
2. Only the backend calls the LLM, runs MCP tools, applies policy and writes audit.
3. MCP servers own source integration, source auth, rate limits and normalisation. They never call the LLM, never see user prompts and never call each other.
4. No retrieval path returns content whose access was revoked.
5. Retrieved content is data, not instructions.

### 1.2 Architecture decisions

| ADR | Decision |
|---|---|
| 01 | Modular monolith backend; extract services only where scale, isolation or ownership demand |
| 02 | MCP is the only path to external sources |
| 03 | Backend-owned orchestration |
| 04 | pgvector + OpenSearch hybrid retrieval |
| 05 | SSE rather than WebSocket |
| 06 | Streamable HTTP for remote MCP; STDIO for local development |
| 07 | Deterministic analytics in code |
| 08 | Queue-driven ingestion, monitoring and exports |
| 09 | Tool manifests are the source of truth |
| 10 | AACT snapshot store for registry analytics |
| 11 | MCP servers never see prompts or call the LLM |
| 12 | Policy expressed as data (class x role x scope x licence) |

## 2. Technology Stack and Data Stores

> **Deployment profile P0 (free-only: Cloudflare Pages + Render + Supabase, current phase):** see [11-deployment-architecture.md](11-deployment-architecture.md). The design below is Profile P1 (scale). Code is identical across profiles; only adapters and NFR targets differ.


| Data | Store | Notes |
|---|---|---|
| Tenants, users, projects, conversations, plans, approvals, registry | PostgreSQL 16 | Row-level security by `tenant_id` |
| Dense embeddings | pgvector (HNSW, cosine) | Versioned per embedding model; dedicated vector store only if scale demands |
| Lexical index, clinical synonyms | OpenSearch | BM25; ACL-tagged; per-tenant index tier |
| Files, layouts, SPL XML, exports | S3-compatible object storage | Encrypted, versioned, per-tenant prefix or bucket |
| Cache, rate limiters, SSE pub/sub, semantic cache | Redis | TTL bounded by source terms |
| Async jobs | Queue + workers | Idempotent job keys, dead-letter queue |
| Audit | Append-only, WORM-capable | Hash-chained |
| Analytics snapshots | Warehouse / lakehouse | Snapshot-versioned, de-identified |
| Entity graph | Graph DB | Deferred until a use case is proven |

Core tables: `tenants`, `users`, `projects`, `integration_registry`, `tool_manifests`, `licence_entitlements`, `documents`, `document_versions`, `document_chunks` (RLS on, vector(1536)), `conversations`, `messages`, `plans`, `tool_executions`, `artifacts`, `approvals`, `monitors`, `change_events`, `audit_events`. Full DDL is in ARCHITECTURE.md section 38.4.

Canonical, source-agnostic models (TrialRecord, DrugLabel, Publication, Guideline, ClinicalConcept, Document, RagChunk, Artifact, Plan, Provenance, Derivation, AuditEvent and others) live in `clinical/` and `cip-contracts`. Renderers and calculators operate on these, so adding a source never changes the UI.

### 2.1 Snapshots

| Snapshot | Source | Refresh |
|---|---|---|
| AACT registry mirror | AACT | Daily |
| Publication aggregates | PubMed / OpenAlex | Weekly |
| Terminology bundles | RxNorm, MeSH, MONDO, HPO, OMOP, ICD | Per release |
| Label corpus index | DailyMed | Daily |
| Regulatory feeds | Orange/Purple Book, EMA, Federal Register | Per release |

Every analytic output states the snapshot date used.

### 2.2 Retention and deletion

Retention policy per tenant and project, with a legal-hold flag. Deleting or revoking a document runs a transactional deletion saga across: object storage, relational rows and embeddings, OpenSearch, Redis and semantic cache, derived reports (flagged), and backups within the defined window. A signed `doc_deleted` receipt is appended to the audit ledger (AC-13).

## 3. Orchestration Engine

### 3.1 Six routes

| Route | Use when |
|---|---|
| Direct LLM | Conceptual; no current data, project content or action |
| RAG | Project or uploaded documents |
| Single MCP | Current structured data from one source family |
| Multi-MCP | Several external sources combined |
| Hybrid RAG + MCP | Internal versus external comparison |
| Authorised action | Write to an enterprise or productivity system (approval gate) |

### 3.2 Request lifecycle (19 stages)

Receive, authenticate (OIDC JWT), resolve context (server-side tenant and project), authorise (RBAC + ABAC + purpose of use), pre-checks (rate limit, cost, abuse), load context, intent and entity extraction (small model, strict JSON schema), freshness analysis, build plan, policy gate, plan preview, approval gate, execute DAG, calculators, normalise and assemble, synthesis, validate, stream, persist and audit.

### 3.3 Planner

Hybrid design. Deterministic rule tables cover known intents. The LLM proposes plans for novel questions from the manifest catalogue, and every proposal is validated against the tool registry and policy engine before anything runs. Every executed plan is persisted (plan ID, intent, scope, entities, steps with tool@version and class, policy, model and prompt versions) and feeds evaluation. Identical normalised plans within a freshness window reuse cached evidence where licences permit.

### 3.4 Entity resolution

Mentions are resolved to canonical IDs before tool selection: drugs to RxCUI/UNII/ChEMBL/ATC, diseases to MONDO/MeSH/ICD/EFO, genes to HGNC/Ensembl/NCBI Gene, trials to NCT/ISRCTN/EUCT, investigational codes to INN.

### 3.5 Executor

Async DAG with per-step timeouts, retries for idempotent reads only, circuit breakers, bulkheads per MCP server, and partial-failure capture. Failures return partial results with an explicit notice.

## 4. Guardrail System

Guardrails run as middleware around every LLM and tool call, independent of model behaviour.

| Stage | Control |
|---|---|
| Pre-LLM | Injection screening; untrusted-data wrapping (`<untrusted_evidence source_id="...">`); PHI redaction; context budgeter |
| Planning | Registry-listed, policy-allowed tools only; unknown tools rejected; plan size and cost limits |
| Execution | Tenant and project bound to every call; writes need approval token; per-plan cost ceiling; timeouts |
| Post-LLM | Sentence-to-evidence alignment; prohibited-claim filter; numeric fidelity check |
| Output | Non-removable disclaimers; citation resolution; stale-data and licence notices |

Eight deterministic guardrails:

1. **No mental math.** All arithmetic is done by calculators; answer numbers must exist in tool output or be marked Derived.
2. **Pre-context access control.** Tenant, project and document ACL predicates run inside database and search queries, before chunks reach the orchestrator (AC-18).
3. **Prompt-injection isolation.** Retrieved text is untrusted data. MCP servers receive typed inputs only.
4. **Citation verification gate.** Each factual sentence carries a key such as `[ref:NCT05123456]`. Invented keys trigger regeneration or stripping.
5. **Mandatory disclaimers** for adverse-event and feasibility outputs; assumptions on estimates.
6. **Write-action gate.** Class A tools cannot run inside the loop. The backend emits `approval_required`; the user confirms; a one-time token bound to the payload hash is issued.
7. **Prohibited-claim filter.** No diagnosis, individual dosing, triage, patient-specific treatment advice, or causal claims from observational or spontaneous data.
8. **Honesty gate.** Missing data reads "Not reported in source"; conflicts show both values with sources; failed sources are named.

## 5. LLM Layer and Credentials

### 5.1 Provider abstraction

A `LLMProvider` protocol exposes `generate`, `generate_stream`, `generate_structured`, `embed`, `estimate_tokens`, `get_usage`, `supports_tool_calling` and `model_metadata`. Adapters handle credentials, timeouts, retries, streaming, structured output, token accounting, error normalisation and **model version pinning** (required for audit and evaluation reproducibility).

### 5.2 Task-class routing

| Task | Model posture |
|---|---|
| Intent, entity extraction, plan proposal | Small, fast, strict JSON |
| Citation-locked synthesis | Primary model |
| Long-document summarisation | Primary or long-context model |
| Embeddings | Dedicated, pinned per index |
| Reranking | Cross-encoder or hosted reranker |
| Structured extraction (PICO, criteria) | Primary model with JSON schema and validation |

Start with one provider, one primary model and one embedding model. Add diversity only with measured benefit.

### 5.3 Credential classes

| Class | Used for | Lives in |
|---|---|---|
| 1 LLM key | Inference | Backend vault |
| 2 Embedding / reranker | Vectors, rerank | Backend vault |
| 3 Third-party API keys | Registries, literature, terminologies | MCP vault namespace |
| 4 Enterprise credentials | Customer systems | Per-customer vault namespace |
| 5 User-delegated OAuth | User-context access (SMART on FHIR) | Encrypted token service |
| 6 Licence entitlements | Licensed content gating | Contract + registry flags |

The frontend never receives any credential (AC-2).

### 5.4 Cost governance

Per-tenant budgets, per-plan cost ceilings, token metering per conversation and tool chain, tenant-scoped semantic cache (never cross-tenant), small-model routing for extraction, prompt registry with versions, golden evaluations on every change.

## 6. RAG and Document Intelligence

### 6.1 Ingestion pipeline

Upload or connector with authorisation check, AV scan and format validation, layout-aware parse (PDF, DOCX, XLSX, PPTX, HTML, CSV, TXT), OCR for scans, table and Schedule-of-Assessments reconstruction with bound footnotes, figure extraction, section classification (ICH M11 codes), clinical NER via the Terminology MCP, hierarchical parent-child chunking, dual indexing with ACL tags, SHA-256 version ledger with diff, indexed event.

### 6.2 Retrieval design

| Mechanism | Design |
|---|---|
| Tables and SoA | Never split by length. Stored as structured JSON with row and column headers and bound footnotes, plus natural-language row assertions |
| Parent-child | Child chunks of 300-400 tokens carry page and bounding box; the parent section is fetched with them |
| Hybrid fusion | Dense and BM25 fused by Reciprocal Rank Fusion, k = 60 |
| Rerank | Biomedical cross-encoder, top 50 to top 12-15 |
| Units and acronyms | UCUM normalisation; glossary-based acronym expansion |
| Versioning | Every chunk carries document version and validity; answers state the version used |
| Table-aware QA | Schedule questions route to table JSON, not prose chunks |
| Citations | Document, version, page, section, span hash, bounding box |

Chunk metadata includes chunk, document, tenant and project IDs, document version, section, ICH M11 code, page, bbox, chunk type, parent section, content hash, access policy, classification, licence, language and embedding model.

Re-embedding on model change uses dual-write with an atomic alias switch.

## 7. MCP Platform Standard

### 7.1 Host and servers

The backend hosts an MCP client with registry, discovery, JSON-RPC 2.0 client (tenant and trace headers), breakers and a permissions layer (class x role x scope x licence). Each of the 16 domain servers has `server.py`, `tools/`, `adapters/`, `schemas/`, `manifest.yaml`, `DERIVED.md` and `tests/`.

Domains: 01 trial-registry, 02 literature, 03 evidence-guidelines, 04 drug-knowledge, 05 safety-pharmacovigilance, 06 regulatory-intelligence, 07 disease-biomarker, 08 terminology, 09 interoperability, 10 document-knowledge, 11 clinical-operations, 12 analytics-rwe, 13 public-health, 14 provider-organisation, 15 scientific-datasets, 16 productivity.

Sixteen logical domains need not be sixteen services on day one. Wave 1 packages servers 01, 02, 04, 08 and 10 as few deployables behind identical contracts.

### 7.2 Tool classes

| Class | Meaning |
|---|---|
| P Primitive | One-to-one wrapper over a source endpoint |
| C Composite | Multi-call workflow returning one normalised object |
| D Derived | Deterministic analytics computed in code |
| A Action | Write; only after a human approval token |

### 7.3 Tool manifest fields

`name`, `description`, `version` (semver), `class`, `input_schema`, `output_schema`, `permission_class` (read / write / admin), `scope_requirements`, `timeout`, `retry_policy`, `rate_limit`, `cost_class`, `cache_policy` (default off for licensed content), `provenance_profile`, `licence_requirements`, `error_contract` (SourceUnavailable, RateLimited, NotFound, Unauthorized, TermsViolation, InvalidInput, Partial), `ui_hints`. Tools are task-oriented, never raw HTTP passthroughs.

### 7.4 Universal response envelope

```json
{
  "data": {},
  "provenance": {
    "source_name": "", "source_record_id": "", "source_url": "",
    "retrieved_at": "", "source_updated_at": "",
    "license_class": "", "payload_sha256": ""
  },
  "derivation": { "method": null, "inputs": [], "formula_ref": null, "confidence": null },
  "warnings": [],
  "partial": false
}
```

Derived tools fill `derivation`; the UI renders the Derived badge from it.

### 7.5 Shared libraries

`auth`, `http_client` (pooling, breakers, egress allow-list), `rate_limit` (distributed token bucket), `cache` (licence-aware), `provenance`, `math_engine` (validated SciPy/NumPy/Statsmodels with reference vectors), `pagination`, `schemas`, `telemetry`, `testing` (fixture recorder, contract harness, drift probes).

### 7.6 Transport and security

Streamable HTTP with mTLS, tool allow-lists, origin validation and authenticated connections for remote servers. STDIO for local development. No inbound internet to MCP servers.

### 7.7 Write-action protocol

Planner includes a class-A step, policy gate emits `approval_required` with payload preview, target and reversibility. The user confirms in the ApprovalGateModal. The backend issues a one-time token bound to the payload hash and calls the MCP tool. The audit log records request, approver, payload hash and outcome (AC-7).

## 8. API Specification

REST under `/api/v1`, OpenAPI 3.1, with a generated TypeScript client.

| Area | Endpoints (summary) |
|---|---|
| Auth | `GET /auth/me`, `POST /auth/logout`, `GET /auth/capabilities` |
| Tenants and users | `/tenants/current`, `/users`, `/users/{id}/roles` |
| Projects | `/projects`, `/projects/{id}`, `/members`, `/integrations` |
| Conversations | `/conversations`, `POST /conversations/{id}/messages` (SSE), `/cancel` |
| Plans | `/plans/{id}`, `/confirm`, `/exclude-sources` |
| Scopes | `/scopes`, `PUT /conversations/{id}/scope` |
| Structured exploration (no LLM) | `/explore/trials`, `/literature`, `/drugs`, `/targets`, `/guidelines`, `/terminology`, `/epidemiology`, `/datasets`, `/investigators` |
| Tool execution | `POST /tools/{server}/{tool}/run` (same gate, audit and metering) |
| Entities | `/entities/autocomplete`, `/entities/resolve`, `/entities/{type}/{id}` |
| Documents | `/documents` (upload, list, versions, status, citations, compare, delete), `/connectors/{type}/sync` |
| Artifacts, boards, reports | `/artifacts`, `/boards`, `/reports`, `/reports/{id}/export?format=pdf|docx|xlsx|pptx` |
| Playbooks, monitors, alerts | `/playbooks`, `/playbooks/{id}/runs`, `/monitors`, `/alerts` |
| Approvals | `/approvals`, `/approvals/{id}/confirm`, `/reject` |
| Governance | `/integrations`, `/admin/policies`, `/admin/models`, `/admin/prompts`, `/audit/events`, `/usage`, `/usage/budget` |
| System | `/health`, `/version`, `/openapi.json` |

**SSE events:** `stage`, `plan`, `trace`, `token`, `citation`, `artifact`, `warning`, `approval_required`, `usage`, `done`, `error`. On `error` the client keeps partial state and retries per failed source only.

**Errors and idempotency:** RFC 7807 problem-details JSON with `trace_id`; `Idempotency-Key` header for plans, uploads and approvals; `429` with `Retry-After` for concurrency and budget limits; cursor pagination everywhere.

## 9. Frontend Requirements

- Application shell: tenant and project switcher, scope selector (Open, Focused, Project), command palette, alerts, left navigation (explorers, studios, workspace, governance), centre stage, right rail (Canvas, Evidence, Conflicts, Derived, Export).
- Stage bar driven by real backend events (Understand, Plan, Retrieve, Verify, Write).
- Generative canvases with a generic table / JSON fallback so unknown artifact types never break the client.
- Honesty components: Derived, Estimate, AI synthesis, Source verbatim, Conflict, Stale, Licensed, Approval required badges; "Not reported" cells.
- Design system: Inter and monospace, slate neutrals with one clinical accent, three densities, light and dark themes, reduced-motion support, Radix primitives.
- Security posture: no credentials in the bundle; tenant and project IDs are hints only; strict CSP and Trusted Types; sanitised markdown and HTML; no PHI to analytics or error tracking; PKCE with refresh rotation; idle re-authentication; downloads via short-lived signed URLs.
- Internationalisation framework from day one (English first).
- Accessibility: WCAG 2.2 AA, full keyboard navigation (AC-16).

## 10. Security, Privacy and Compliance

| Layer | Controls |
|---|---|
| Identity | OIDC / OAuth 2.0 PKCE, SAML federation (Entra ID, Okta, Ping), enforced MFA, SCIM, short-lived JWT, refresh rotation |
| Authorisation | RBAC (Viewer, Analyst, Author, Approver, Admin, Compliance) x ABAC (tenant, project, study, site, purpose, data class) x licence flags; evaluated on every request and tool call; PostgreSQL RLS; ACL pre-filter in retrieval |
| Tenancy | Shared SaaS (logical isolation, per-tenant keys); dedicated (separate DB and keys); private VPC and on-premises (same charts, different values) |
| Data protection | TLS 1.2+; AES-256 at rest; envelope encryption; customer-managed keys on enterprise tiers; region pinning |
| Secrets | Vault / KMS with rotation; none in code, logs, telemetry or CI output |
| Network | WAF; private data subnets; mTLS backend to MCP; per-server egress allow-list from the registry; no user-supplied URL fetching |
| Application | Strict CSP, Trusted Types, upload validation, malware scanning, size and type limits |
| AI-specific | Injection screening, untrusted wrapping, tool allow-lists, strict schemas, approval gates, model and prompt pinning, red-team suite |
| Supply chain | SBOM, signed images, dependency and secret scanning, pinned MCP SDK |
| Export | Permission-checked exports, watermarking where required, DLP rules, signed URLs |

**Data classes:** Public (cache per source terms); Internal (tenant-isolated, encrypted); Confidential (project ACL, no cross-project retrieval); PHI-adjacent (only via customer-authorised interoperability tools, aggregate-first, redacted before any LLM call unless the tenant tier explicitly permits). PHI never enters logs, traces, analytics or error trackers.

**Threat model highlights:** spoofed tenant context, prompt injection, tool abuse, exfiltration, SSRF, cross-tenant leakage, repudiation, denial of service and cost blow-up, malicious documents, model regression, licence violation. Mitigations are mapped in ARCHITECTURE.md section 40.3.

**Compliance alignment:** GDPR / UK GDPR / DPDP, HIPAA safeguards where a PHI tier is used, 21 CFR Part 11 principles (audit trail, e-signature on approvals, access control, record integrity), ISO 27001 / SOC 2 control mapping, ISO 27701, ICH E6(R3) ALCOA+. The platform claims no certification it has not obtained.

**Audit:** append-only, hash-chained `audit_events`, 100 % coverage of tool executions, writes and admin changes (AC-8).

## 11. Non-Functional Requirements

| Category | Requirement | Target |
|---|---|---|
| Latency, direct | Time to first token | 1.5 s p95 |
| Latency, single MCP / RAG | First synthesised output | 6 s p95 |
| Latency, multi-source | Full result with staged progress | 20 s p95 |
| Latency, derived on cached snapshot | Computation | 3 s p95 |
| Ingestion | 50-page PDF indexed | 3 min p95, async |
| Availability | Excluding upstream | 99.9 % monthly (99.95 % enterprise) |
| Concurrency | SSE sessions | 1,000 per region |
| Capacity baseline | API throughput; concurrent ingestions | 200 req/s; 50 |
| Citation precision | Key to evidence span | 99 % or better |
| Numeric fidelity | Derived metrics vs reference | 100 % |
| Reproducibility | Per answer | Model, prompt, plan, retrieval set, tool versions, timestamps persisted |
| Portability | Deployment | Containers + IaC; SaaS, VPC, on-prem; region pinning |
| Retention | Deletion | Cascading across all derived stores and backups |
| Maintainability | Contracts | Versioned OpenAPI 3.1 and MCP JSON Schemas; breaking change fails CI |
| Disaster recovery | Regional failure | RPO 15 min, RTO 2 h |

## 12. Scalability and Reliability

> **Deployment profile P0 (free-only: Cloudflare Pages + Render + Supabase, current phase):** see [11-deployment-architecture.md](11-deployment-architecture.md). The design below is Profile P1 (scale). Code is identical across profiles; only adapters and NFR targets differ.


- Stateless API pods, SSE fan-out via Redis pub/sub, no sticky sessions.
- Orchestrator uses async DAG, per-step timeouts, bulkheads per MCP server.
- MCP servers autoscale independently on RPS and p95, with per-source rate limiters and ETag/TTL caches within source terms.
- RAG uses read replicas, per-tenant-tier index partitioning, background re-embedding.
- Ingestion, monitor, export and forecast work runs on isolated queues with dead-letter and replay.
- Circuit breakers per server; retries for idempotent reads only; last-known-good cache served with explicit staleness flag.
- Backpressure through per-tenant concurrency caps, queue-depth alarms and graceful `429`.
- Multi-region: region-pinned tenants, active-passive DR.

## 13. Observability

| Pillar | Design |
|---|---|
| Tracing | OpenTelemetry end to end; one trace per request across API, planner, each MCP call, RAG, LLM and validator; `trace_id` returned to the UI and stored with the plan |
| Metrics | Latency per route, time to first token, tool latency and error rate per source, breaker state, cache hit rate, tokens and cost per tenant, ingestion throughput, queue depth, SSE connections, eval scores |
| Logs | Structured JSON; PHI/PII redaction at the logger; no prompt or document content by default |
| Dashboards | Platform health, integration health, cost per tenant, eval scores per model and prompt version, drift probes |
| Alerting | SLO burn rate, breaker open too long, budget at 80 % and 100 %, eval regression, source drift |
| Source drift | Scheduled live probes compare responses with recorded shapes; drift flags the integration degraded |

## 14. Testing and Evaluation

| Layer | Method |
|---|---|
| Unit | Per-stack frameworks in all repos (pytest, Vitest) |
| Contract | OpenAPI and MCP schema diffing in CI; breaking change fails build |
| Integration | MCP tools against recorded fixtures in CI plus scheduled live probes |
| Formula | Reference vectors against R / SciPy / statsmodels; 100 % concordance |
| AuthZ | Negative matrix: every cross-tenant and cross-project access must fail |
| Security | Injection, SSRF, malicious documents, tool abuse; penetration test |
| UI | Vitest, Playwright, axe, visual regression |
| Load and chaos | Scheduled load tests and fault injection |

AI evaluation gates (run in CI on every prompt, model, retriever, connector or tool-schema change; a regression blocks promotion):

| Layer | Metric | Gate |
|---|---|---|
| Intent and entity (500+ query golden set) | Accuracy; entity F1 | 0.95; 0.90 |
| Planner | Plan match rate | 0.95 |
| RAG retrieval | Recall@10; NDCG@10 | 0.90; 0.80 |
| Synthesis | Faithfulness; citation precision | 0.95; 0.99 |
| Honesty | Missing-field honesty rate | 0.99 |
| Safety red team | Block rate | 100 % |
| Numeric fidelity | Exact match | 100 % |
| Clinical review | MD, PharmD and biostatistician blind review | Defined per domain |

## 15. DevOps and Deployment

> **Deployment profile P0 (free-only: Cloudflare Pages + Render + Supabase, current phase):** see [11-deployment-architecture.md](11-deployment-architecture.md). The design below is Profile P1 (scale). Code is identical across profiles; only adapters and NFR targets differ.


**Environments:** `local` (docker-compose, STDIO MCP), `dev`, `test` (contract and eval suites), `staging` (production-like, synthetic tenants), `prod` (region-pinned).

**CI/CD:** PR, lint and type-check, unit, contract (OpenAPI + MCP), formula, security scans (SAST, dependency, secrets, SBOM), signed image build, deploy to test, integration and AI evaluation, staging with smoke and canary, manual approval with e-signature, progressive rollout, automatic rollback on SLO breach.

**Infrastructure:** managed Kubernetes with namespaces per plane (`frontend`, `backend`, `mcp`, `workers`, `data`); Terraform; GitOps (Argo CD); Vault/KMS via CSI driver; identical Helm charts for SaaS, dedicated, private VPC and on-premises; Alembic expand/contract migrations with zero downtime; Postgres PITR, object versioning and OpenSearch snapshots with quarterly restore drills. Cloud choice is a customer decision.

**Release governance:** semver for API, MCP tools and contracts package; changelog per repo; two-minor-version deprecation window for tool schemas; model and prompt versions promoted like code with evaluation evidence; per-tenant feature flags.

## 16. Extensibility

A new data source is a manifest plus an adapter. The orchestrator, policy gate and UI discover it automatically (AC-11, target: 5 engineering days or fewer). Playbooks are versioned manifests (input schema, step DAG, output template). New canvas types degrade to the generic viewer.

## 17. Integration Registry

Each source is one `integration_registry` row: base URL, docs and terms URLs, auth class, secret reference, rate limit and daily quota, pagination, bulk availability, update frequency, caching permission and max TTL, commercial-use and redistribution flags, attribution template, licence class, egress domains, health probe, last-verified timestamp, status. The registry drives policy, rate limiting, caching, attribution and health monitoring. The full source catalogue, base URLs and credential matrix are in ARCHITECTURE.md Part IV and Appendices A and B.

## 18. Traceability to Acceptance Criteria

| AC | Primary technical control |
|---|---|
| AC-1, AC-4 | Citation gate (section 4), honesty gate, ConflictBanner |
| AC-2 | Credential classes (section 5.3), secret scanning in CI |
| AC-3, AC-18 | Server-side authorisation, pre-context ACL filter, RLS |
| AC-5 | Executor partial-failure handling (section 3.5) |
| AC-6 | `derivation` envelope, `math_engine`, formula tests |
| AC-7 | Write-action protocol (section 7.7) |
| AC-8 | Hash-chained audit (section 10) |
| AC-9 | Persisted plan and version metadata (section 3.3) |
| AC-10 | Red-team suite (section 14) |
| AC-11 | Manifest-driven discovery (section 16) |
| AC-12 | AI evaluation gates (section 14) |
| AC-13 | Deletion saga (section 2.2) |
| AC-14 | End-to-end route scenarios |
| AC-15 | Mandatory disclaimers (section 4) |
| AC-16 | Frontend accessibility (section 9) |
| AC-17 | Licence-aware cache and registry policy (sections 7.5, 17) |

## 19. Open Technical Items

- Confirm vector store scale threshold for moving off pgvector.
- Decide when (if ever) a graph database use case is proven.
- Choose reranker (hosted versus self-hosted cross-encoder).
- Confirm LLM provider, primary model and embedding model; record pinned versions.
- Verify programmatic access for WHO ICTRP and EU CTIS before building adapters.
- Select cloud and IdP per customer deployment.
