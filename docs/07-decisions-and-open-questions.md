# 07 · Decisions and open questions

## Decisions taken (do not reopen without new information)

| # | Decision | Reason |
|---|---|---|
| D1 | 16 logical servers, 3 deployables grouped by risk (public read, tenant read, write) | Security boundary matches risk; fewer services to run (ARCH §12.6) |
| D2 | 8–15 LLM-visible tools per server; composite/derived added per journey | Tool-selection accuracy falls as tool lists grow |
| D3 | Cross-server workflows live in the backend, not a separate MCP | They need planner, guardrails and audit |
| D4 | Python + official MCP SDK + `httpx` | PMC blocks `requests`; architecture specifies HTTPX |
| D5 | Full User-Agent with contact on every call | CMS/CDC return 403 to bare UAs |
| D6 | Bulk sources (T3) are loaded into Postgres and queried locally | Reproducible, fast, no rate-limit risk |
| D7 | Benchmarks run on AACT snapshot only | Same denominator every time; stamped date |
| D8 | No captcha bypass, no scraping against robots.txt or terms | Legal and reputational risk; source becomes X |
| D9 | ICD-11 runs as WHO's local container | No runtime dependency on WHO |
| D10 | tx.fhir.org dev only; production terminology self-hosted | No SLA |
| D11 | PMC OA Web Service replaced by OAI-PMH + BioC + PMC Article Datasets | Service retired |
| D12 | PV outputs carry a server-side, non-removable disclaimer | BRD §9, AC-15 |
| D13 | Licensed adapters built behind flags, invisible until `status=active` | No accidental use before licence |
| D14 | All documentation lives in the CIP root `docs/` folder (next to BRD/TRD/Architecture); no docs inside `clinical-intelligence-mcp/` | One place to read; no drift |
| D15 | `registry/sources.yaml` + `registry/credentials.yaml` are the single source of truth; docs 03/04 and server tables are generated | Base URLs, keys and test status cannot disagree across docs |
| D16 | Free-only rule for P0: Cloudflare Pages + Render Free (Docker) + Supabase Free ×2 + Upstash Free + GitHub Actions. Vercel not used (Hobby is non-commercial). Ports/adapters via `CIP_PROFILE`; no vendor SDK in business code | $0 and licence-compliant; scale by swapping adapters ([11](11-deployment-architecture.md)) |
| D17 | Two Supabase projects: `cip-app` (tenant data) and `cip-reference` (public bulk data) | Doubles free capacity; public-read MCP never holds tenant DB credentials |
| D18 | P0 search = pgvector (halfvec) + Postgres FTS with RRF; OpenSearch only if lexical-recall eval fails | No extra service; fits free tier |
| D19 | P0 runs MCP tool servers in-process in the backend (`CIP_MCP_TRANSPORT=inproc`); 3 HTTP deployables with mTLS in P1 | Render Free gives ~one always-on service (750 h/month) |
| D20 | Heavy and long jobs (T3 loads, OCR, embeddings, backups, probes) run on GitHub Actions; short jobs via pgmq + pg_cron → backend | Free compute sleeps and has small memory |
| D21 | AACT queried directly; only date-stamped aggregates stored | 500 MB DB limit; keeps D7 |
| D22 | P0 holds public data and synthetic documents only | Vendors not yet approved by InfoSec |

## Open questions (owner, needed by)

| # | Question | Why it matters | Owner | By |
|---|---|---|---|---|
| Q1 | Buy WHO ICTRP weekly files? | Only route to CTRI/DRKS/jRCT/ChiCTR/ANZCTR data; India coverage | Sponsor | End of Wave 0 |
| Q2 | Apply for SNOMED CT via India NRC (and which other countries)? | Clinical coding and value sets | Data governance | Wave 0 |
| Q3 | Buy MedDRA for the Medical & Safety package? | AE hierarchy, SMQs | PV lead | Before Wave 4 |
| Q4 | Apply for NICE syndication? | UK guidance content | Sponsor + legal | Before Wave 4 |
| Q5 | Which deployment model first (SaaS / VPC)? | Egress allow-list and secrets setup | IT / CISO | Wave 0 |
| Q6 | Pilot customer and its CTMS/EDC/eTMF vendors? | s11 adapters cannot start without it | Product | Before Wave 5 |
| Q7 | Contact email (shared mailbox) for all API registrations | Every API asks for one ([03 Part B1](03-base-urls-and-api-keys.md#cred-contact-email)) | Programme manager | Week 1 |
| Q8 | Accept Cloudflare Pages + Render Free instead of Vercel for the free-only profile? (Vercel is free only for non-commercial personal use) | Licence compliance at $0 | Programme manager | Week 1 |
| Q9 | InfoSec approval for Vercel, Supabase, Upstash and the LLM vendor; which data classes allowed | Gates any non-public data in P0 | IT / CISO | Before Wave 2 |
| Q10 | LLM route: no option is free, private and production-grade together (doc 11 §7 L1). Pick: Gemini free for public-data-only, self-hosted open model on Hexaware hardware, or a Hexaware enterprise endpoint | Fixes vector dimension, privacy posture | Architecture lead | Week 2 |

Anything not listed here is decided by the docs in this repo.
