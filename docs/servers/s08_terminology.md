# s08 · Terminology and coding

**What it is:** the translation layer. Finds concepts, maps codes between vocabularies, validates codes and units. Every other server uses it for entity resolution.
**Who uses it:** Clinical Data Scientist (P8), Protocol Author (P2), and every other server.
**Business questions:** "ICD-10 and SNOMED codes for type 2 diabetes with CKD?" · "Is mg/dL valid UCUM and what is it in mmol/L?" · "Which CDISC SDTM domain holds this?"
**Wave:** 1 (open vocabularies) → 3 (licensed ones as keys arrive).

## Sources
<!-- SOURCES:START -->
| Source | What it gives us | Tier | Base URL | Key? | Test |
|---|---|---|---|---|---|
| [UMLS UTS REST](https://documentation.uts.nlm.nih.gov/rest/home.html) | Concept hub mapping SNOMED, ICD-10-CM, MeSH, LOINC, RxNorm, NCIt. Free licence + API key. | **T2** Build now + free key | `https://uts-ws.nlm.nih.gov/rest` | 🔑 Free key/account required [how](../03-base-urls-and-api-keys.md#cred-umls) | 🔑 401 key/login needed (confirmed) |
| [WHO ICD-11 API](https://icd.who.int/icdapi) | ICD-11 MMS codes, search, autocode. Free OAuth2 client credentials. | **T2** Build now + free key | `https://id.who.int/icd` | 🔑 Free key/account required [how](../03-base-urls-and-api-keys.md#cred-icd11) | ⚪ blocked from probe host, re-run on your network |
| [LOINC FHIR terminology server](https://loinc.org/fhir/) | Lab/observation codes. Free LOINC account (basic auth). | **T2** Build now + free key | `https://fhir.loinc.org` | 🔑 Free key/account required [how](../03-base-urls-and-api-keys.md#cred-loinc) | 🔑 401 key/login needed (confirmed) |
| [SNOMED CT (public browser / Snowstorm)](https://github.com/IHTSDO/snowstorm) | Clinical terminology. Public browser is not for programmatic use; self-host Snowstorm with India NRC release. | **T4** Licence or fee first | `https://browser.ihtsdotools.org/snowstorm/snomed-ct` | 💼 Licence / fee [how](../03-base-urls-and-api-keys.md#cred-snomed) | ❌ 405 wrong-method |
| [NCI EVS REST (NCIt)](https://api-evsrest.nci.nih.gov/swagger-ui/index.html) | NCI Thesaurus, CTCAE, CDISC controlled terminology subsets. | **T1** Build now | `https://api-evsrest.nci.nih.gov/api/v1` | ✅ No key  | ✅ live 200 |
| [CDISC Library API](https://www.cdisc.org/cdisc-library/api-documentation) | SDTM, CDASH, ADaM standards and CT packages. Free key for CDISC members / open CT. | **T2** Build now + free key | `https://api.library.cdisc.org/api` | 🔑 Free key/account required [how](../03-base-urls-and-api-keys.md#cred-cdisc) | 🔑 401 key/login needed (confirmed) |
| [NLM Clinical Tables](https://clinicaltables.nlm.nih.gov/) | Fast autocomplete for conditions, ICD-10-CM, LOINC items, RxTerms, HPO, NPI, genes. | **T1** Build now | `https://clinicaltables.nlm.nih.gov/api` | ✅ No key  | ✅ live 200 |
| [NLM UCUM service](https://ucum.nlm.nih.gov/ucum-service.html) | Unit validation/conversion. Library (@lhncbc/ucum-lhc or ucumvert) preferred for zero-latency. | **T1** Build now | `https://ucum.nlm.nih.gov/ucum-service/v1` | ✅ No key  | ✅ live 200 |
| [HL7 tx.fhir.org](https://tx.fhir.org/) | Public FHIR terminology server ($lookup, $expand, $validate-code). Dev/test use; not production SLA. | **T1** Build now | `https://tx.fhir.org/r4` | ✅ No key  | ✅ live 200 |
| [OHDSI Athena vocabularies](https://athena.ohdsi.org/) | OMOP standard vocabularies bundle (login + download); load locally. | **T3** Bulk / local index | `https://athena.ohdsi.org` | 🔑 Free key/account required [how](../03-base-urls-and-api-keys.md#cred-athena) | 🔑 403 key/login needed (confirmed) |
<!-- SOURCES:END -->

## Tools to build

### Phase 1: atomic tools (open, no key)
| Tool | Does | Calls |
|---|---|---|
| `autocomplete_clinical_term` | Fast typeahead for conditions, ICD-10-CM, LOINC, RxTerms, HPO | NLM Clinical Tables |
| `get_mesh_descriptor` | MeSH descriptor, tree, entry terms | MeSH RDF lookup |
| `get_ncit_concept` | NCIt, CTCAE, CDISC CT subsets | NCI EVS |
| `resolve_drug_to_rxcui_and_atc` | Drug → RxCUI + ATC | RxNav / RxClass |
| `fhir_lookup` / `fhir_validate_code` | Lookup/validate across many code systems | tx.fhir.org (dev) |
| `validate_ucum_unit` / `convert_unit` | Unit check and conversion | Local UCUM library |

### Phase 1b: as soon as free keys arrive (T2)
`search_concept` + `crosswalk_code` (UMLS), `get_icd11_entity` + `icd11_autocode` (self-hosted WHO ICD-API container), `lookup_loinc_test` (LOINC FHIR), `get_cdisc_standard` (CDISC Library).

### Phase 2
`harmonize_entities`, `expand_value_set`, `map_to_omop_standard` (Athena vocab loaded locally), `criteria_to_codes`, `find_deprecated_codes`.

## Not included and why
| Item | Reason | Instead |
|---|---|---|
| SNOMED CT via public browser | Browser is not an API and terms forbid it | Self-host Snowstorm with an affiliate licence (free in member countries incl. India) |
| MedDRA | Subscription | See s05 |

## Build notes
- UMLS approval takes days: apply in week 1.
- ICD-11: P0 uses WHO's hosted ICD API (free OAuth client credentials). P1 runs WHO's ICD-API Docker container locally, removing the runtime dependency on WHO.
- tx.fhir.org has no SLA: dev/test only. Production FHIR terminology = self-hosted (Snowstorm / HAPI with loaded code systems).
