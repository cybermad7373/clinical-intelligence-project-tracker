# 01 · Approach: how the collective MCP is built

## 1. What "collective MCP" means here

One repository, **16 domain servers**, one shared library, one registry. The backend's MCP client (Repository 2) discovers servers from their manifests and plans which tools to call. The LLM never sees an API; it sees task-shaped tools such as `search_trials` or `get_drug_label`.

```mermaid
flowchart LR
  U[Business user] --> FE[CIP frontend]
  FE --> BE[Backend orchestrator<br/>planner · guardrails · audit]
  BE -->|MCP / Streamable HTTP + mTLS| G1
  BE --> G2
  BE --> G3
  subgraph G1[Deployable A: public-knowledge, read-only]
    s01[s01 trials] & s02[s02 literature] & s03[s03 guidelines] & s04[s04 drugs] & s05[s05 safety] & s06[s06 regulatory] & s07[s07 biology] & s08[s08 terminology] & s13[s13 public health] & s14[s14 providers] & s15[s15 datasets]
  end
  subgraph G2[Deployable B: tenant-data, read-only, per tenant]
    s09[s09 FHIR/OMOP/DICOM] & s10[s10 documents] & s11[s11 clinical ops reads] & s12[s12 RWE]
  end
  subgraph G3[Deployable C: actions, write]
    s16[s16 productivity] & s11w[s11 write tools]
  end
  G1 --> PUB[(Public APIs + local indexes)]
  G2 --> CUST[(Customer systems)]
  G3 --> CUST
```

*Diagram not showing? [Open it as an image](diagrams/01-approach-0.png).*

> **P0 (free-only profile):** all public-read servers run in-process inside the backend (`CIP_MCP_TRANSPORT=inproc`); Deployables B and C are not deployed until Wave 5. The 3-deployable split below is Profile P1. See [11](11-deployment-architecture.md).

**Decision: 16 logical servers, 3 deployables.** Grouping by *risk*, not by topic:

| Deployable | Servers | Why grouped |
|---|---|---|
| A · public-knowledge | s01–s08, s13–s15 | Same risk: public data, read-only, shared across tenants, cacheable |
| B · tenant-data | s09–s12 | Customer data: per-tenant credentials, row-level isolation, never cached across tenants |
| C · actions | s16 + s11 write tools | Only place that writes; approval token enforced; smallest attack surface |

Any server can later be split into its own service without the backend changing (ARCHITECTURE §12.6).

## 2. Stack

| Layer | Choice | Why |
|---|---|---|
| Language | Python 3.12 | Matches backend, scientific libs (SciPy/statsmodels) for derived tools |
| MCP | Official MCP Python SDK (FastMCP), Streamable HTTP; STDIO for local dev | Standard, supported |
| HTTP | `httpx` (async) | Tested: PMC blocks `requests`, accepts `httpx` |
| Schemas | Pydantic v2 | Input/output validation, JSON Schema for manifests |
| Cache | Redis: Upstash Free in P0, in-process fallback (TTL per registry row) | Licence-aware: `no-store` for licensed content |
| Local indexes (T3) | Postgres + full-text (pgvector where semantic) | One engine for AACT, EMA JSON, Orange Book, LEIE, Athena |
| Jobs | Scheduled workers (Celery/Arq or cloud scheduler) | Bulk loads and drift probes |
| Telemetry | OpenTelemetry span per tool call | Audit + cost |

## 3. How each tier is built

| Tier | Build pattern | Runtime dependency |
|---|---|---|
| **T1** open API | `adapters/<source>.py` → canonical schema → tool | Live call, cached |
| **T2** free key | Same as T1 + secret from vault (`CIP_<SOURCE>_KEY`) | Live call |
| **T3** bulk / index | `jobs/<source>_load.py` downloads on schedule → Postgres → adapter reads local DB | None at query time (fast, reproducible, stamped with snapshot date) |
| **T4** licence | Procure → then T1/T2/T3 pattern. Adapter exists behind a feature flag; `status != active` keeps it invisible to the planner | Per licence terms |
| **T5** customer | Adapter **interface** + one vendor adapter per customer; base URL and auth per tenant | Customer system |
| **X** | `registry_deeplink` only. Never scraped | None |

## 4. Rules every tool follows

1. **Task-shaped, not HTTP passthrough.** `get_label_history(setid)`, not `dailymed_get(path)`.
2. **8–15 tools per server visible to the LLM.** Tool-selection accuracy drops as lists grow. Composite and derived tools are added only when a journey needs them.
3. **Universal response envelope** (TRD §7.4): `data`, `provenance` (source, record ID, URL, retrieved_at, source_updated_at, licence class, SHA-256), `derivation` (method, inputs, formula ref), `warnings`, `partial`.
4. **Missing is explicit.** A missing field returns `"Not reported"`, never a guess.
5. **Source down = partial result + notice**, never silent omission (AC-5).
6. **Derived numbers are deterministic** (math engine, reference test vectors) and documented in the server's `DERIVED.md`.
7. **Mandatory disclaimers** are added by the server, not the LLM (PV and feasibility outputs).
8. **Writes need an approval token** bound to the payload hash (s16, s11 writes, s09 cohort creation).

## 5. Shared library contract (see [09-shared-library.md](09-shared-library.md))

`http_client` (UA with contact, retries with jitter, circuit breaker, egress allow-list from registry) · `rate_limit` (token bucket per source from registry) · `cache` (TTL from registry, `no-store` for licensed) · `auth` (vault, OAuth2 client credentials, SMART backend JWT) · `provenance` (envelope + hash) · `pagination` (cursor, pageToken, offset, bulk) · `schemas` (canonical TrialRecord, Publication, DrugLabel, Concept…) · `math_engine` · `telemetry` · `testing` (recorded fixtures, contract tests, drift probes).

## 6. Each server code folder (same everywhere)

```text
servers/s04_drug_knowledge/
├── server.py        # FastMCP app; registers tools
├── tools/           # one module per tool group
├── adapters/        # one module per source (rate limit, paging, error mapping)
├── jobs/            # T3 bulk loaders (if any)
├── schemas/         # Pydantic models
├── manifest.yaml    # tool declarations (TRD §7.3 fields)
├── DERIVED.md       # formula, assumptions, limits of each derived tool
└── tests/           # unit, recorded-fixture, contract, live-probe
```

Documentation for each server is **not** in its code folder: it lives in the CIP root [docs/servers/sNN_*.md](servers/README.md) (one page per server). Base URLs and keys for every source: [03-base-urls-and-api-keys.md](03-base-urls-and-api-keys.md).

## 7. Testing ladder

| Level | What | When |
|---|---|---|
| Unit | Adapter parsing on recorded fixtures | Every commit |
| Contract | Tool input/output schema vs manifest | Every commit |
| Live probe | `scripts/probe_endpoints.py` | Nightly; alerts on drift |
| Reference vectors | Derived tools vs hand-checked results | Every commit |
| Journey E2E | J1–J13 scripted scenarios through the backend | Per release |

## 8. Cross-domain workflows

Cross-server analytics (`drug_evidence_dossier`, `feasibility_geography_ranking`, …, ARCHITECTURE §36) live in the **backend workflow engine**, not in an MCP server. Reason: they need the planner, guardrails and audit across several servers. No separate "workflows MCP" in Phase 1.
