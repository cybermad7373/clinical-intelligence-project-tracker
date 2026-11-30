# s01 · Trial registry

**What it is:** one place to search, read, compare and benchmark clinical trials across registries.
**Who uses it:** Feasibility Director (P1), Protocol Author (P2), Medical Affairs (P4), Clinical Ops (P7), Investigators (P9).
**Business questions:** "Which Phase 3 NASH trials are recruiting in India?" · "Is 300 patients in 18 months realistic?" · "What did competitors change in their protocol?" · "Who reads out in the next 12 months?"
**Wave:** 1 (search, record) → 3 (benchmarks on AACT).

## Sources
<!-- SOURCES:START -->
| Source | What it gives us | Tier | Base URL | Key? | Test |
|---|---|---|---|---|---|
| [ClinicalTrials.gov API v2](https://clinicaltrials.gov/data-api/api) | US and global trial registry; every registered study with design, eligibility, sites, results. | **T1** Build now | `https://clinicaltrials.gov/api/v2` | ✅ No key  | ✅ live 200 |
| [ClinicalTrials.gov field statistics](https://clinicaltrials.gov/data-api/api) | Registry-wide value distributions for any field (phase, status, etc.). Denominators for benchmarks. | **T1** Build now | `https://clinicaltrials.gov/api/v2/stats` | ✅ No key  | ✅ live 200 |
| [AACT (CTTI) database + flat files](https://aact.ctti-clinicaltrials.org/documentation) | Whole ClinicalTrials.gov as a relational Postgres DB, refreshed daily. Used for benchmarks. | **T2** Build now + free key | `https://aact.ctti-clinicaltrials.org` | 🔑 Free key/account required [how](../03-base-urls-and-api-keys.md#cred-aact) | ✅ live 200 |
| [ISRCTN registry API](https://www.isrctn.com/page/api) | UK-led primary registry (WHO primary). XML records. | **T1** Build now | `https://www.isrctn.com/api` | ✅ No key  | ✅ web-fetch (probe host blocked) |
| [EU CTIS public search](https://euclinicaltrials.eu/) | EU Clinical Trials Information System (all EU trials since 2023). Public portal; JSON backend is undocumented. | **T1** Build now | `https://euclinicaltrials.eu/ctis-public-api` | ✅ No key  | ✅ live 200 |
| [EU Clinical Trials Register (EudraCT, legacy)](https://www.clinicaltrialsregister.eu/) | Legacy EU trials (pre-CTIS). Search page with text download. | **T3** Bulk / local index | `https://www.clinicaltrialsregister.eu` | ✅ No key (download)  | ✅ live 200 |
| [WHO ICTRP](https://www.who.int/clinical-trials-registry-platform) | WHO aggregator of 17+ national registries (incl. CTRI, ChiCTR, jRCT, DRKS, ANZCTR). | **T4** Licence or fee first | `https://trialsearch.who.int` | 💼 Licence / fee [how](../03-base-urls-and-api-keys.md#cred-ictrp) | ⚪ blocked from probe host, re-run on your network |
| [CTRI (India)](https://ctri.nic.in/) | Clinical Trials Registry - India. Portal with captcha; no API. | **X** Not built (link-out) | `https://ctri.nic.in` | 🔗 Link-out now; data only via licence [how](../03-base-urls-and-api-keys.md#cred-ictrp) | ⚪ blocked from probe host, re-run on your network |
| [DRKS (Germany)](https://drks.de/) | German primary registry. | **X** Not built (link-out) | `https://drks.de` | 🔗 Link-out now; data only via licence [how](../03-base-urls-and-api-keys.md#cred-ictrp) | ⚪ blocked from probe host, re-run on your network |
| [ANZCTR (Australia/NZ)](https://www.anzctr.org.au/) | Australia/NZ primary registry. | **X** Not built (link-out) | `https://www.anzctr.org.au` | 🔗 Link-out now; data only via licence [how](../03-base-urls-and-api-keys.md#cred-ictrp) | ⚪ blocked from probe host, re-run on your network |
| [jRCT (Japan)](https://jrct.niph.go.jp/) | Japan primary registry. | **X** Not built (link-out) | `https://jrct.niph.go.jp` | 🔗 Link-out now; data only via licence [how](../03-base-urls-and-api-keys.md#cred-ictrp) | ⚪ blocked from probe host, re-run on your network |
| [ChiCTR (China)](https://www.chictr.org.cn/) | China primary registry. | **X** Not built (link-out) | `https://www.chictr.org.cn` | 🔗 Link-out now; data only via licence [how](../03-base-urls-and-api-keys.md#cred-ictrp) | ⚪ blocked from probe host, re-run on your network |
<!-- SOURCES:END -->

## Tools to build

### Phase 1: atomic tools (exposed to the LLM)
| Tool | Does | Calls |
|---|---|---|
| `search_trials` | Query by condition, drug, sponsor, phase, status, country, dates; returns records + total + next page | CT.gov `GET /studies` |
| `count_trials` | Total only, for quick sizing | `/studies?countTotal=true&pageSize=0` |
| `search_trials_geo` | Trials near a lat/lon within a radius | `filter.geo=distance(lat,lon,r)` |
| `get_trial_record` | Full canonical record for an NCT ID | `/studies/{nctId}` |
| `get_trial_results` | Participant flow, baseline, outcomes, adverse events | `resultsSection` |
| `get_study_documents` | Protocol / SAP / ICF links | `documentSection` |
| `get_field_value_stats` | Registry-wide distribution of a field | `/stats/field/values` |
| `isrctn_search` / `isrctn_get` | UK/ISRCTN trials, normalised | ISRCTN API (XML) |
| `ctis_search` / `ctis_get` | EU CTIS trials (EU CT numbers) | CTIS public JSON (`POST /search`, `GET /retrieve/{ct}`) |
| `registry_deeplink` | Any registry ID → canonical URL (CTRI, DRKS, jRCT, ChiCTR, ANZCTR…) | URL rules, no call |

### Phase 2: composite and derived (inputs all buildable)
`cross_registry_resolve`, `compare_trials`, `find_similar_trials`, `trial_publication_linkage` (+s02), `trial_drug_linkage` (+s04), `get_trial_history` (snapshot diff), `compute_recruitment_metrics`, `benchmark_enrollment` and `forecast_enrollment` (AACT snapshot), `site_saturation_index`, `readout_horizon`, `termination_analysis`, `endpoint_benchmark`, `results_reporting_compliance`, `sponsor_portfolio_analysis`. Formula for each goes in `DERIVED.md`.

## Not included and why
| Item | Reason | What we do instead |
|---|---|---|
| CTRI, DRKS, jRCT, ChiCTR, ANZCTR live search | No API; CTRI has a captcha | Deep links now. Full coverage only via WHO ICTRP weekly files (paid, T4). |
| WHO ICTRP live search | Web service for agreed partners only; weekly CSV is an institutional yearly fee | Decision needed: buy ICTRP files (recommended if India coverage matters). |
| EU CTR (EudraCT) live | Legacy, frozen | One-time snapshot load. |

**Uncomfortable truth for an India-focused product:** without ICTRP, any trial registered only in CTRI is invisible. CT.gov covers India sites of multinational trials, not purely domestic ones.

## Build notes
- CT.gov v2: `pageSize` ≤ 1000, page with `pageToken`. Stamp every answer with `/version` `dataTimestamp`.
- CTIS backend is undocumented: run a daily contract test; on failure fall back to link-out and set `partial=true`.
- Benchmarks must run on the AACT snapshot, never by paging the live API (reproducibility + rate limits).
