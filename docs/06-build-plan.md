# 06 · Build plan

Aligned to BRD §14 waves. Wave 0 starts 2026-12-01. The MCP team (2 backend engineers + data/search engineer) owns this repo.

## Wave 0 · Foundations (weeks 1–4)

| Week | Do | Done when |
|---|---|---|
| 1 | Submit every request in [03-base-urls-and-api-keys](03-base-urls-and-api-keys.md) Part B (B1–B3). Log decisions for ICTRP, SNOMED, MedDRA, NICE. Run `python scripts/probe_endpoints.py` from corporate network | All requests submitted; probe report shared |
| 1 | Set up the free stack per [12-free-stack-setup](12-free-stack-setup.md) (after Q8, Q9) | Go-live checklist §9 of doc 12 ticked except data loads |
| 1–2 | `shared/`: http_client, rate_limit, cache, provenance, schemas, telemetry, testing | Unit tests green; UA + contact enforced |
| 2–3 | Registry loader (`sources.yaml` → runtime policy); manifest format; CI (lint, tests, contract, nightly probe) | A source with `status != active` is invisible |
| 3–4 | Skeleton for all 16 servers (FastMCP app, health tool, manifest) | Backend discovers 16 servers |

## Wave 1 · Conversational core (weeks 5–12)

| Server | Scope | Definition of done |
|---|---|---|
| s01 | CT.gov search/record/results/stats, ISRCTN, CTIS, deeplinks | J1 in staging; CTIS contract test nightly |
| s02 | PubMed, Europe PMC, Crossref, OpenAlex, iCite, Unpaywall, BioC, PubTator | Federated search deduplicates by DOI/PMID |
| s08 | Clinical Tables, MeSH, NCIt, RxNav, UCUM, tx.fhir.org; UMLS + ICD-11 (WHO hosted API in P0; local container in P1) when keys arrive | Entity resolution used by s01/s02 |

## Wave 2 · Documents (weeks 13–20)
s10 ingestion, retrieval, citations, version diff. J4 document side.

## Wave 3 · Multi-source and derived (weeks 21–30)
s04 complete (incl. EMA JSON, Orange/Purple Book loads); s06 basics; AACT snapshot + `benchmark_enrollment`, `forecast_enrollment`, `site_saturation_index`; label diff. J2, J4, J5, J9.

## Wave 4 · Breadth (weeks 31–40)
s05, s07, s03, s13, s14, s15; T3 jobs (WHO IRIS, HTAIn, CDA-AMC, CDSCO, LEIE, Canada Vigilance, ECDC, Orphadata, Athena). Monitors and digests. J3, J6, J7, J8, J12.

## Wave 5 · Enterprise (customer-gated)
s09 against customer FHIR/OMOP; s11 adapters for the pilot customer's CTMS/EDC/eTMF; s12 on customer OMOP; s16 actions with approval tokens. J11.

## Definition of done: every server

- [ ] Every source has a registry row with `tier`, `status=active`, `last_verified_at`
- [ ] Tools declared in `manifest.yaml` with all TRD §7.3 fields
- [ ] Every response uses the envelope with provenance and SHA-256
- [ ] Missing fields return "Not reported"; source outage returns `partial=true` + warning
- [ ] Rate limits from registry enforced; cache honours licence flags
- [ ] Recorded-fixture tests + contract tests + live probe in nightly CI
- [ ] `DERIVED.md` written and reference vectors pass (if derived tools)
- [ ] Disclaimers present where mandated (s05, feasibility outputs)
- [ ] Server page in `CIP/docs/servers/` updated; generated tables refreshed (`python scripts/build_docs.py`)
- [ ] Every credential the server uses is in `registry/credentials.yaml` and `.env.example`
- [ ] Runs in-process under `CIP_PROFILE=p0` within the Render free instance memory; heavy work moved to GitHub Actions
- [ ] Every source it uses has `cost: free` in the registry (free-only rule), or is disabled

## Sizing (indicative) [Guessing]

| Work | Effort |
|---|---|
| T1 adapter + 1–3 tools | 1–2 engineer-days |
| T3 loader + index + adapter | 3–5 engineer-days |
| T5 vendor adapter | 5–15 engineer-days per vendor |
| Derived tool with reference vectors | 2–5 engineer-days + statistician review |
