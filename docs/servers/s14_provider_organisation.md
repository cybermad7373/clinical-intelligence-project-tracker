# s14 · Provider, investigator and organisation

**What it is:** identifies and profiles investigators, sites and organisations: identity, specialty, publications, grants, payments, exclusions.
**Who uses it:** Feasibility Director (P1), Medical Affairs (P4: KOLs), Clinical Ops (P7).
**Business questions:** "Who are experienced HFpEF investigators in Texas?" · "Is this investigator on any exclusion list?" · "Industry payments to this KOL?"
**Wave:** 4.

## Sources
<!-- SOURCES:START -->
| Source | What it gives us | Tier | Base URL | Key? | Test |
|---|---|---|---|---|---|
| [CMS NPPES NPI Registry](https://npiregistry.cms.hhs.gov/api-page) | Every US provider (NPI), specialty taxonomy, practice address. | **T1** Build now | `https://npiregistry.cms.hhs.gov/api` | ✅ No key  | ✅ live 200 |
| [CMS Provider Data Catalog](https://data.cms.gov/provider-data/docs) | Hospital quality, clinician directory, facility affiliations. | **T1** Build now | `https://data.cms.gov/provider-data/api/1` | ✅ No key  | ✅ live 200 |
| [CMS Data API (data.cms.gov)](https://data.cms.gov/api-docs) | Medicare utilisation by provider/service (patient-volume proxy). Dataset ids from data.json catalogue. | **T1** Build now | `https://data.cms.gov/data-api/v1` | ✅ No key  | ✅ live 200 |
| [CMS Open Payments](https://openpaymentsdata.cms.gov/about/api) | Industry payments to US physicians/teaching hospitals. | **T1** Build now | `https://openpaymentsdata.cms.gov/api/1` | ✅ No key  | ✅ live 200 |
| [ORCID Public API](https://info.orcid.org/documentation/features/public-api/) | Researcher identity, employment, works. Anonymous read works; free client token raises limits. | **T1** Build now | `https://pub.orcid.org/v3.0` | 🟡 Free key recommended [how](../03-base-urls-and-api-keys.md#cred-orcid) | ✅ live 200 |
| [ROR](https://ror.readme.io/) | Canonical research-organisation IDs and hierarchy. | **T1** Build now | `https://api.ror.org/v2` | ✅ No key  | ✅ live 200 |
| [OIG LEIE exclusion list](https://oig.hhs.gov/exclusions/exclusions_list.asp) | US excluded individuals/entities (monthly CSV). | **T3** Bulk / local index | `https://oig.hhs.gov/exclusions` | ✅ No key (download)  | ✅ live 200 |
| [SAM.gov Exclusions API](https://open.gsa.gov/api/exclusions-api/) | US federal exclusion records. Free api.data.gov key via SAM.gov account. | **T2** Build now + free key | `https://api.sam.gov/entity-information/v4/exclusions` | 🔑 Free key/account required [how](../03-base-urls-and-api-keys.md#cred-sam) | ❌ 404 not-found |
| [FDA debarment list](https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/compliance-actions-and-activities/fda-debarment-list-drug-product-applications) | Debarred persons (single HTML table). | **T3** Bulk / local index | `https://www.fda.gov` | ✅ No key (download)  | ✅ live 200 |
| [FDA Data Dashboard (inspections)](https://datadashboard.fda.gov/oii/api/index.htm) | Inspection classifications incl. clinical investigators (BIMO). Free key on request. | **T2** Build now + free key | `https://datadashboard.fda.gov/oii/api` | 🔑 Free key/account required [how](../03-base-urls-and-api-keys.md#cred-fda-dashboard) | ✅ live 200 |
| [HRSA data warehouse](https://data.hrsa.gov/data/download) | US facility types and shortage-area designations (downloads). | **T3** Bulk / local index | `https://data.hrsa.gov` | ✅ No key (download)  | ✅ live 200 |
<!-- SOURCES:END -->

## Tools to build

### Phase 1: atomic tools
| Tool | Does | Calls |
|---|---|---|
| `search_npi_providers` / `get_provider_profile` | US providers by name, specialty, location | NPPES |
| `get_hospital_profile` | Hospital quality, affiliations | CMS Provider Data Catalog |
| `get_medicare_utilisation` | Service volumes (patient-volume proxy) | CMS Data API |
| `get_open_payments` | Industry payments | Open Payments |
| `get_orcid_profile` | Verified works, employment | ORCID |
| `resolve_organisation` | Canonical org ID and hierarchy | ROR |
| `check_exclusion_lists` | OIG LEIE + SAM + FDA debarment | Local LEIE load, SAM API (key), debarment table |
| `get_inspection_history` | FDA inspection classifications | FDA Data Dashboard (key) |

### Phase 2
`link_investigator_identities` (NPI ↔ ORCID ↔ OpenAlex ↔ CT.gov officials), `investigator_360_dossier`, `investigator_trial_experience` (+s01), `kol_ranking` (+s02), `site_competition_at_address`.

## Not included and why
Most identity sources are US-only (NPPES, CMS, Open Payments, exclusions). Outside the US we rely on ORCID, ROR, OpenAlex and CT.gov site/official names. **No equivalent public registry exists for Indian investigators.**

## Build notes
- CMS and Open Payments block bare User-Agents (403). Send `CIP/1.0 (mailto:…)`.
- Open Payments is transparency context, never a judgement about a person.
