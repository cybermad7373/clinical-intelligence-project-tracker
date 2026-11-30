# 09 · Shared library (`shared/`): rules every server follows

No server talks to the network, a cache or a secret store except through these modules.

| Module | Responsibility | Non-negotiable rules |
|---|---|---|
| `http_client/` | Async `httpx` client per source | UA `CIP/<ver> (mailto:<CIP_CONTACT_EMAIL>)` · timeouts from registry · retry 429/5xx with jittered backoff (max 3) · honour `Retry-After` · circuit breaker per host · egress allow-list = registry `base_url` hosts only |
| `rate_limit/` | Distributed token bucket per source and key tier (Upstash Redis in P0; in-process fallback when the free quota runs out) | Limits from registry; never exceed documented limits |
| `cache/` | Response cache | TTL from registry; `no-store` for licensed content; per-tenant namespace for T5 |
| `auth/` | Credentials | Read from env (Render / Actions) or Supabase Vault in P0, Vault/KMS in P1; OAuth2 client credentials with token refresh; SMART backend JWT; never log secrets |
| `provenance/` | Envelope builder | Fills source, record ID, URL, retrieved_at, source_updated_at, licence class, SHA-256 of payload |
| `pagination/` | Paging adapters | cursor (Europe PMC, OpenAlex, Crossref) · pageToken (CT.gov) · offset (openFDA `skip`, NPPES) · bulk |
| `schemas/` | Canonical Pydantic v2 models | `TrialRecord`, `Publication`, `DrugLabel`, `DrugIdentity`, `SafetyCount`, `Concept`, `Indicator`, `Provider`, `Dataset` |
| `math_engine/` | Validated statistics | PRR/ROR + CIs, Wilson intervals, Poisson–Gamma forecast, meta-analysis, KM; each with reference vectors |
| `telemetry/` | OpenTelemetry | One span per tool call: server, tool, source, latency, status, cache hit, tenant |
| `testing/` | Test kit | Fixture recorder/replayer, contract harness, drift probe (reuses `scripts/probe_endpoints.py`) |

## Profiles and adapters

`CIP_PROFILE=p0|p1` selects adapters for `cache`, `rate_limit`, `auth` (secret source) and the transport (`CIP_MCP_TRANSPORT=inproc|http`). Servers never import a vendor SDK directly. Full table: [11 §1](11-deployment-architecture.md#1-the-rule-that-keeps-it-scalable-and-under-your-control).

## Error contract (map every upstream failure to one of these)

`SourceUnavailable` · `RateLimited` · `NotFound` · `Unauthorized` · `TermsViolation` · `InvalidInput` · `Partial`

## Known upstream quirks (from the live probe)

| Host | Quirk | Handling |
|---|---|---|
| `pmc.ncbi.nlm.nih.gov` | 403 for Python `requests`, 200 for `httpx` | `httpx` only |
| `pmc.ncbi.nlm.nih.gov` ID converter | 403 without `tool` + `email` | Always add both |
| `data.cms.gov`, `openpaymentsdata.cms.gov`, `wonder.cdc.gov` | 403 for bare User-Agent | UA with contact |
| `data.uspreventiveservicestaskforce.org` | 200 without key but content is a "key required" notice | Validate content |
| `api.semanticscholar.org` | 429 on shared pool | Key + backoff |
| `api.imaging.datacommons.cancer.gov` | v2 returns 410 | Use v3 |
| `euclinicaltrials.eu/ctis-public-api` | Undocumented | Nightly contract test |
