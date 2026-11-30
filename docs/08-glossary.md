# 08 · Glossary

| Term | Plain meaning |
|---|---|
| **MCP** | Model Context Protocol: a standard way for an AI assistant to call tools. Each "MCP server" exposes a set of tools. |
| **Tool** | One task an MCP server can do, e.g. `search_trials`. Has input/output schemas. |
| **Tool class P / C / D / A** | Primitive (one source call), Composite (several calls, one server), Derived (computes a number with a documented formula), Action (writes; needs approval) |
| **Envelope** | Standard wrapper on every tool answer: data + provenance + derivation + warnings + partial flag |
| **Provenance** | Where a fact came from: source, record ID, URL, retrieval time, licence, hash |
| **Registry** | `registry/sources.yaml`: one row per source with tier, auth, limits, probe |
| **Tier T1–T5, X** | Feasibility class of a source (see [02-feasibility](02-feasibility.md)) |
| **Probe** | Automated live test of an endpoint |
| **Link-out / deeplink** | We show a link to the source record instead of its content |
| **Snapshot** | A dated copy of a dataset loaded into our DB (e.g. AACT nightly) |
| **AACT** | Relational database copy of ClinicalTrials.gov run by CTTI |
| **ICTRP** | WHO's platform that aggregates national trial registries |
| **CTIS** | EU Clinical Trials Information System (EU trials since 2023) |
| **CTRI** | Clinical Trials Registry – India |
| **E-utilities** | NCBI's API for PubMed, PMC, Gene, ClinVar, etc. |
| **OA** | Open access (legally free full text) |
| **SPL** | Structured Product Labeling: the official US drug-label format (DailyMed) |
| **RxCUI** | RxNorm's identifier for a drug concept |
| **UNII** | FDA unique ingredient identifier |
| **FAERS** | FDA Adverse Event Reporting System (spontaneous reports) |
| **MAUDE** | FDA device adverse event database |
| **PRR / ROR** | Proportional reporting ratio / reporting odds ratio: screening statistics for safety signals, not proof of risk |
| **MedDRA** | Licensed adverse-event terminology (PT = preferred term, SOC = organ class, SMQ = standard query) |
| **UMLS** | NLM's hub that maps many medical vocabularies to one concept ID (CUI) |
| **SNOMED CT** | Clinical terminology for diagnoses, findings, procedures (licensed per country) |
| **ICD-11** | WHO disease classification |
| **LOINC** | Codes for lab tests and observations |
| **UCUM** | Standard codes for units (mg/dL) |
| **CDISC (SDTM, CDASH, ADaM)** | Data standards for clinical trial submissions |
| **OMOP CDM / OHDSI** | Common data model for real-world data and the tools around it (ATLAS, WebAPI, Athena) |
| **FHIR** | HL7 standard API for health records |
| **SMART Backend Services** | OAuth2 flow for server-to-server FHIR access with signed JWT |
| **DICOMweb (QIDO/WADO)** | Web API for medical images; we use metadata only |
| **HTA** | Health technology assessment (cost-effectiveness reviews by NICE, CDA-AMC, HTAIn…) |
| **KOL** | Key opinion leader |
| **NPI / NPPES** | US provider ID and its registry |
| **LEIE / SAM** | US exclusion lists for providers and contractors |
| **ROR / ORCID** | Global IDs for organisations / researchers |
| **Small-cell suppression** | Hide counts below a threshold (e.g. < 11) to protect privacy |
| **P0 / P1** | Deployment profiles. P0 = free-only stack (Cloudflare Pages, Render Free, Supabase Free, Upstash Free, GitHub Actions). P1 = scale stack (containers, paid or Hexaware-hosted). Same code ([11](11-deployment-architecture.md)) |
| **Port / adapter** | A port is an interface (e.g. `Cache`); an adapter is one implementation (e.g. Upstash). Swapping adapters moves CIP between P0 and P1 without code changes |
| **In-process MCP** | Tool servers imported into the backend and called directly, instead of over HTTP. Used in P0 to stay within one free service |
| **Cold start** | Delay while a sleeping free service wakes (Render: about one minute after 15 idle minutes) |
| **Pooler** | Supabase's connection pooler (port 6543), needed so many short requests share few database connections |
| **pgmq / pg_cron / pg_net** | Postgres extensions for a job queue, scheduled jobs, and outgoing HTTP calls |
| **halfvec** | pgvector type storing embeddings at half size, to fit the 500 MB free database |
| **FTS / RRF** | Postgres full-text search; Reciprocal Rank Fusion, which merges keyword and vector results into one ranking |
| **RPO / RTO** | Maximum data you can lose / maximum time to recover. P0: 24 h / 1 day |
