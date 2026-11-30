# 11 · Deployment architecture: free-only profile (P0) with a no-rewrite path to scale (P1)

Status: **Accepted for Wave 0–2** · Date: 2026-11-30 (rev 2: free-only) · Supersedes, for Profile P0 only: ARCHITECTURE §11.2 data fabric, §42, §45.2–45.4; TRD §2, §12, §15 (Infrastructure).
Confidence tags: [Certain] verified against vendor docs on 2026-11-30 · [Likely] strong inference or third-party source · [Guessing] needs confirmation.
Rule for this profile: **₹0 / $0 spend. Every service below is on a free plan whose terms allow organisational use.**

---

## 0. Verdict first

| # | Finding |
|---|---|
| F1 | **Vercel cannot be used for free for this project.** The Hobby plan is restricted to non-commercial, personal use [Certain]; a Hexaware project is organisational use. The only compliant Vercel option is Pro (paid). So in a free-only profile, Vercel is **replaced**, not tuned. |
| F2 | Free, organisational-use-compatible replacement: **Cloudflare Pages** (frontend) + **Render Free web service** (backend with MCP tools in-process, Docker) + **Supabase Free** ×2 (database, storage, queues, cron) + **Upstash Free** (cache, rate limits) + **GitHub Actions** (CI and heavy jobs). [Likely: Cloudflare and Netlify free tiers carry no commercial-use restriction; Supabase free permits commercial use per third-party sources; Render free limits are behavioural, not licence-based] |
| F3 | Because the backend is a plain Docker/ASGI app, the same image later runs on Vercel Pro, a Hexaware VM or Kubernetes. Nothing in code is tied to Render or Supabase (§1). |
| F4 | Free means **cold starts and pauses**: Render Free spins down after 15 min idle and takes about a minute to wake [Certain]; Supabase Free pauses after 7 days of low activity and has no backups [Certain]. Acceptable for build, demo and internal pilot; not for anything with an uptime promise. |
| F5 | Some things cannot be had for free at all. See §7 before promising anything to a stakeholder. |
| F6 | P0 holds **public data and synthetic documents only** until Hexaware InfoSec approves the vendors (Q9). |

---

## 1. The rule that keeps it scalable and under your control

**Ports and adapters. Business code never imports a vendor SDK.** Each infrastructure concern sits behind an interface in `shared/` (MCP repo) and `app/core/` (backend); `CIP_PROFILE=p0|p1` picks the adapter set. Moving off free tiers is a config and deploy change, not a rewrite.

| Port | P0 free adapter | P1 scale adapter (paid or Hexaware-hosted) | Move when |
|---|---|---|---|
| `Runtime` (ASGI app, Docker image) | Render Free web service | Hexaware VM, Vercel Pro, or Kubernetes | Cold starts unacceptable; > 750 instance-hours/month needed |
| `StaticHosting` | Cloudflare Pages (or Netlify Free) | Same, or CDN of choice | — |
| `McpTransport` | `inproc`: tool servers imported into the backend process | `http`: 3 separate deployables (public / tenant / write) with mTLS | Second always-on service affordable; tenant or write tools go live |
| `RelationalStore` | Supabase Free, pooler port 6543 | Supabase Pro / managed or Hexaware Postgres | DB > 400 MB; backups needed |
| `VectorIndex` | pgvector HNSW, `halfvec` | Same on bigger Postgres | > ~1M chunks |
| `LexicalSearch` | Postgres FTS (`tsvector` + GIN + `pg_trgm` + synonym table), RRF in SQL | OpenSearch | Lexical-recall eval fails |
| `Cache` / `RateLimiter` | Upstash Free + in-process fallback | Redis / Valkey | > 500K commands/month |
| `Queue` | Supabase Queues (pgmq) | Same, or a broker | — |
| `Scheduler` | Supabase `pg_cron` + `pg_net`; GitHub Actions `schedule` | K8s CronJobs | — |
| `Worker` (heavy jobs) | GitHub Actions runners | Worker pods | Minutes allowance exhausted; data must stay in network |
| `ObjectStore` | Supabase Storage (1 GB) | S3-compatible | > 1 GB |
| `SecretStore` | Render env vars (backend), GitHub Actions secrets (jobs), Supabase Vault (per-tenant) | Vault / KMS | Enterprise tenants |
| `AuditSink` | Insert-only table + hash chain + nightly export | WORM store | Regulated customer |
| `Embedder` | Small open model on CPU via ONNX (e.g. a bge-small-class model through `fastembed`) in GitHub Actions for ingestion and in the backend for queries [Likely] | Provider or GPU-hosted model | Retrieval eval fails |
| `LLMProvider` | See §7 row L1: no free option is both private and production-grade | Hexaware-sanctioned endpoint | Q10 |
| `IdentityVerifier` | OIDC JWT verification in backend (Entra ID or Supabase Auth) | Same | — |

Rules that protect control:
1. No vendor-proprietary runtime SDKs in business code. FastAPI and FastMCP stay plain ASGI; one Dockerfile.
2. The frontend never talks to Supabase data APIs; only to the backend (ARCH §11.4 boundary 1). Lock down PostgREST for application schemas.
3. Everything is in code: `render.yaml`, Cloudflare Pages config, SQL migrations, GitHub Actions. No click-only setup.

---

## 2. P0 free topology

```mermaid
flowchart TB
    U["Users (browser on Hexaware network)"] -->|HTTPS| FE
    FE["Cloudflare Pages<br/>React + Vite static build"] -->|"REST + SSE"| BE
    subgraph RENDER["Render Free web service (Docker, Singapore region)"]
        BE["cip-backend: FastAPI<br/>orchestrator, guardrails, RAG, calculators"]
        MCP["MCP tool servers in-process<br/>s01 s02 s03 s04 s05 s06 s07 s08 s13 s14 s15<br/>(same manifests and envelope)"]
        BE --- MCP
    end
    subgraph SUPA["Supabase Free (ap-south-1, Mumbai)"]
        DB1[("cip-app<br/>tenants, chats, plans, audit,<br/>chunks: pgvector + FTS, pgmq, pg_cron")]
        DB2[("cip-reference<br/>T3 bulk data, benchmark aggregates<br/>public data only")]
        ST[("Storage, private buckets")]
    end
    BE --> DB1
    BE --> ST
    MCP --> DB2
    MCP --> RD[("Upstash Free<br/>cache + rate limits")]
    MCP -->|"allow-listed egress"| EXT["Public clinical APIs"]
    MCP --> AACT[("AACT public Postgres<br/>free account, read-only")]
    BE --> LLM["LLM endpoint (Q10, see §7)"]
    DB1 -->|"pg_cron + pg_net"| BE
    subgraph GH["GitHub Actions (Hexaware org)"]
        CI["CI: lint, tests, contract, evals, image build"]
        JOBS["Jobs: T3 loads, PDF parse/OCR, embeddings,<br/>nightly pg_dump + audit export, endpoint probes"]
    end
    JOBS --> DB1
    JOBS --> DB2
    JOBS --> ST
```

*Diagram not showing? [Open it as an image](diagrams/11-deployment-architecture-0.png).*

Why MCP is in-process in P0: Render gives 750 free instance-hours per workspace per month [Certain], which is about one always-on service. Running the tool servers inside the backend keeps you on one service. The tool servers remain separate packages with their own manifests, so switching to separate HTTP deployables is a config change (`CIP_MCP_TRANSPORT=http`).

Why two Supabase projects: the free plan allows two active projects of 500 MB each [Certain]. Tenant data and public reference data are separated, which doubles capacity and keeps tenant data out of the public-data load jobs.

Region note: Render offers Singapore as the nearest region [Likely]; Supabase can be in Mumbai. Pin both and record in `tenants.region`. If data must stay in India, Render is a gap (§7 row H3).

---

## 3. Component decisions (P0 free)

### 3.1 Frontend
Vite static build on Cloudflare Pages (free static hosting). Only `VITE_API_BASE_URL` and the OIDC client ID are public.

### 3.2 Backend on Render Free
- One Docker image: FastAPI + in-process MCP servers. Same image is the P1 artefact.
- Cold start: after 15 idle minutes the service sleeps and the next request waits about a minute [Certain]. The frontend shows a "waking up" state on the first call. **Do not run a keep-awake pinger**: Render describes that as abuse of the free tier [Certain], and it would also burn the 750 hours.
- Filesystem is ephemeral [Certain]: nothing is written to local disk except temp files.
- SSE: the request handler streams directly; every event is also written to `message_events` so clients resume with `Last-Event-ID`.
- DB: Supabase transaction pooler (port 6543), prepared statements disabled (`psycopg`: `prepare_threshold=None`) [Likely]. Backend runs as a non-superuser role and sets `SET LOCAL app.tenant_id` per transaction for RLS.
- Memory is small on the free instance [Guessing ~512 MB]: SciPy/statsmodels load lazily, only inside derived tools; PDF parsing and OCR never run here.

### 3.3 Data
| Store | P0 implementation | Guard |
|---|---|---|
| `cip-app` | Core schema (ARCH §38.4). `document_chunks.embedding` = `halfvec(N)`, N from embedding config (not hard-coded 1536) | Alert at 350 MB, stop ingestion at 450 MB |
| Lexical | `tsvector` generated column + GIN, `pg_trgm`, `clinical_synonyms`, RRF SQL function | — |
| `cip-reference` | T3 bulk sources, only columns tools need; benchmark aggregates | `max_mb` per source in `sources.yaml` |
| AACT | Query AACT's public Postgres directly; store only aggregates stamped with AACT load date (keeps D7) | — |
| Storage | Private buckets per tenant prefix; signed URLs ≤ 10 min | 1 GB |
| Cache | Upstash Free: 250 MB, 500K commands/month [Certain]; in-process fallback | Alert at 70 % |

### 3.4 Jobs
- Supabase `pg_cron` + `pg_net` call a signed `/internal/jobs/tick` on the backend for short jobs (this also wakes Render only when there is real work).
- GitHub Actions runs heavy jobs: T3 loads, PDF parsing (`pypdf`/`pdfplumber`, permissive licences), OCR (Tesseract), embeddings, nightly `pg_dump` of both projects (encrypted artifact), audit export, `scripts/probe_endpoints.py`. The nightly probes and dumps are real database activity, which also stops Supabase pausing.
- Keep repos private. Actions minutes on private repos are limited by the org's plan [Guessing on Hexaware's allowance]; check before scheduling OCR at volume.

### 3.5 Secrets and identity
- Render env vars: LLM, embedding and third-party API keys (credential classes 1–3).
- GitHub Actions secrets: DB URLs and keys used by jobs.
- Supabase Vault: per-tenant credentials (classes 4–5), Wave 5 only.
- Identity: backend verifies OIDC tokens. Entra ID app registration is free if Hexaware uses Entra [Guessing]. Supabase SAML SSO is not on the free plan [Likely]; OIDC verification in the backend avoids needing it.

### 3.6 Audit
Insert-only `audit_events` (REVOKE UPDATE/DELETE, blocking trigger, `prev_hash`/`hash`), nightly export to Storage and an Actions artifact. Tamper-evident, not tamper-proof.

---

## 4. Hexaware environment compatibility

| Concern | Handling |
|---|---|
| Corporate proxy / SSL inspection | Affects local dev and probes only. `httpx` honours `HTTPS_PROXY`; set `SSL_CERT_FILE` to the corporate CA bundle. Never disable TLS verification. Probe status `0` = proxy, not API |
| Blocked DB ports locally | Use Supabase SQL editor / CLI over HTTPS from laptops; runtime DB traffic goes from Render and Actions |
| Source code | Private repos in Hexaware's GitHub org; Render and Cloudflare GitHub apps need org-admin approval [Guessing] |
| Vendor approval | Cloudflare, Render, Supabase, Upstash, LLM vendor process data outside Hexaware: InfoSec approval before non-public data (Q9) |

---

## 5. Cost

All rows are $0. The moment any row needs a paid plan, record it in 07 as a decision.

| Service | Free allowance used | First paid step (for reference only) |
|---|---|---|
| Cloudflare Pages | Static hosting | — |
| Render | 1 web service, 750 h/month, sleeps after 15 min | Starter instance (no sleep) |
| Supabase | 2 projects × 500 MB, 1 GB storage | Pro |
| Upstash | 500K commands/month | Pay-as-you-go |
| GitHub Actions | Org allowance | — |
| Vercel | **Not used** (Hobby is non-commercial) | Pro |

---

## 6. NFRs by profile

| NFR | P0 free | P1 (original TRD §11) |
|---|---|---|
| Availability | Best effort; ~1 min wake after 15 min idle | 99.9 % |
| Concurrent users | Tens | 1,000 SSE sessions/region |
| First token (warm) | ≤ 3 s p95 | 1.5 s p95 |
| Multi-source | ≤ 30 s p95 (warm) | 20 s p95 |
| RPO / RTO | 24 h (nightly dump) / 1 day | 15 min / 2 h |
| Data allowed | Public + synthetic | Per tenant agreement |
| Audit | Tamper-evident | WORM |

---

## 7. What cannot be done for free, under any setup

These are hard limits. Workarounds listed are partial; none removes the limit.

### 7.1 Hosting and operations
| # | Cannot be free | Why | Best free substitute |
|---|---|---|---|
| H1 | Using **Vercel** for this project | Hobby is non-commercial, personal use only [Certain] | Cloudflare Pages + Render Free |
| H2 | **Always-on, no cold start** backend | Every free compute tier sleeps, caps hours or bans commercial use [Likely] | Accept ~1 min wake; or a Hexaware-owned VM (free to the project, not a free cloud tier) |
| H3 | Guaranteed **India data residency** for compute on a free tier | Render Free's nearest region is Singapore [Likely] | Hexaware VM in India |
| H4 | **Automatic backups, point-in-time recovery, RPO 15 min / RTO 2 h** | Not on Supabase Free [Certain] | Nightly `pg_dump` via Actions (RPO 24 h) |
| H5 | **Uptime SLA (99.9 %), multi-region DR** | No free plan offers an SLA [Likely] | None |
| H6 | **Private networking / mTLS** between services | Not on free tiers [Likely] | In-process tools (P0); signed call tokens if split |
| H7 | **WORM (immutable) audit storage** | Object-lock storage is paid [Likely] | Hash-chained insert-only table |
| H8 | **SAML SSO, SOC 2 report, HIPAA BAA** from the vendors | Paid tiers only [Likely] | OIDC verification in backend; no PHI in P0 |
| H9 | Scale beyond 500 MB DB ×2, 1 GB files, 500K cache commands/month | Free quotas [Certain] | Size budgets and alerts (§3.3) |

### 7.2 LLM
| # | Cannot be free | Why | Best free substitute |
|---|---|---|---|
| L1 | An LLM that is **free, private, and production-grade** at the same time | Gemini's free tier uses submitted content to improve Google products and allows human review [Certain]. GitHub Models free usage is rate-limited and meant for experimentation [Certain], and is reported closed to new customers since 2026-06-16 [Likely] | (a) Gemini free tier for **public-data questions only, no client text**; (b) open-weight model on a Hexaware machine (free to the project, needs hardware); (c) a Hexaware enterprise endpoint if one exists [Guessing] |

### 7.3 Data sources (from `registry/sources.yaml`)
| # | Source | Status |
|---|---|---|
| D1 | WHO ICTRP weekly files | Institutional yearly fee. Only route to CTRI/DRKS/jRCT/ChiCTR/ANZCTR bulk data |
| D2 | MedDRA | Paid licence |
| D3 | DrugBank (commercial use) | Paid licence |
| D4 | DisGeNET (commercial use) | Paid licence |
| D5 | NICE syndication (commercial use) | Licence application, fees likely for commercial use [Likely] |
| D6 | IHME GBD (commercial use) | Licence [Likely] |
| D7 | Cochrane full text, publisher full text, G-I-N | Subscription / membership |
| D8 | Customer systems: CTMS, EDC, eTMF, OMOP data (s09, s11, s12) | Vendor or customer licences; Wave 5 cannot be built free |
| — | SNOMED CT | **Free for India** via the national release centre (licence application, no fee) |
| — | UMLS, LOINC, ICD-11 API, CDISC Library, ORCID, NCBI, openFDA keys | Free (registration only) |
| — | CTRI, DRKS, jRCT, ChiCTR, ANZCTR, TGA, PMDA, MHRA portals (tier X) | No API. Link-out only; scraping is excluded by D8 |

---

## 8. Changes to existing decisions

| Ref | Change |
|---|---|
| D1 (3 deployables) | P0: one deployable with tools in-process; 3 deployables in P1 |
| D9 (ICD-11 local container) | Deferred to P1; P0 uses WHO's hosted ICD API (free OAuth) |
| D6 | Holds, in `cip-reference`, with per-source size budgets |
| D7 | Satisfied by querying AACT + date-stamped aggregates |
| ADR-04 | P0: pgvector + Postgres FTS; OpenSearch only if eval fails |
| ADR-06 | P0: in-process; P1: Streamable HTTP + mTLS |

---

## 9. Changes needed in `clinical-intelligence-mcp`

Only the registry, probe and doc scripts exist today, so these are cheap now.

1. `pyproject.toml`: pin `mcp>=1.10`; keep `stats` extra lazy-loaded; add `fastembed` to an `embed` extra. [Likely]
2. Add `transport/inproc.py` (direct call into tool functions with the same schema validation and envelope) and `apps/public.py` (HTTP mount for P1).
3. `shared/`: ports from §1 with `p0` and `p1` adapters; `CIP_PROFILE` selects.
4. `registry/sources.yaml`: add `max_mb` for T3 sources; `profile: p1` for ICD-11 local and self-hosted terminology; `cost: free|paid` so paid sources stay disabled under a free-only rule.
5. `.env.example`: add `CIP_PROFILE`, `CIP_MCP_TRANSPORT`, `CIP_REFERENCE_DB_URL`, `CIP_UPSTASH_REDIS_URL`, `CIP_AACT_HOST`; mark `CIP_ICD11_BASE_URL` as P1.
6. `scripts/probe_endpoints.py`: document `SSL_CERT_FILE` for the Hexaware proxy.

## 10. Setup and operations
Step-by-step setup: [12-free-stack-setup](12-free-stack-setup.md). Running it: [13-operations-runbook](13-operations-runbook.md).

## 11. Open decisions (see 07)
Q8 Accept replacing Vercel with Cloudflare Pages + Render for free-only · Q9 InfoSec approval for vendors and data classes · Q10 LLM route given §7 row L1.
