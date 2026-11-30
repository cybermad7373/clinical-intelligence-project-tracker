# s09 · Health data interoperability (FHIR, DICOMweb, OMOP)

**What it is:** read-only connectors to a customer's FHIR server, PACS (DICOMweb metadata) and OHDSI/OMOP WebAPI. Aggregate counts by default.
**Who uses it:** Clinical Data Scientist (P8), Feasibility Director (P1: "how many eligible patients do we actually have?").
**Business questions:** "How many patients match these criteria in our network?" · "Which imaging studies exist for this cohort?"
**Wave:** 5 (customer-gated). Build and test now against public sandboxes; switch base URL per customer.

## Sources
<!-- SOURCES:START -->
| Source | What it gives us | Tier | Base URL | Key? | Test |
|---|---|---|---|---|---|
| [HAPI public FHIR R4 sandbox](https://hapi.fhir.org/) | Public test FHIR server for development of FHIR tools (synthetic data only). | **T1** Build now | `https://hapi.fhir.org/baseR4` | ✅ No key  | ✅ live 200 |
| [SMART Health IT sandbox](https://docs.smarthealthit.org/) | SMART App Launch / backend-services test environment. | **T1** Build now | `https://launch.smarthealthit.org` | ✅ No key  | ✅ live 200 |
| [OHDSI ATLAS demo WebAPI](https://github.com/OHDSI/WebAPI) | Demo OMOP WebAPI for developing OMOP tools before a customer instance exists. | **T1** Build now | `https://atlas-demo.ohdsi.org/WebAPI` | ✅ No key  | ✅ live 200 |
| [Orthanc public DICOMweb demo](https://orthanc.uclouvain.be/) | Public DICOMweb (QIDO-RS) endpoint to develop metadata tools. | **T1** Build now | `https://orthanc.uclouvain.be/demo/dicom-web` | ✅ No key  | ⚪ blocked from probe host, re-run on your network |
<!-- SOURCES:END -->

Real production targets are **customer systems (T5)**: `https://{customer}/baseR4`, `https://{pacs}/dicomweb`, `https://{customer}/WebAPI`. Auth: SMART Backend Services (signed JWT), OAuth2, or customer IdP.

## Tools to build
| Tool | Does | Calls |
|---|---|---|
| `validate_fhir_capability` | What the server supports | `GET /metadata` |
| `search_fhir_resources` / `read_fhir_resource` | Read Patient, Condition, Observation, MedicationRequest… | FHIR R4 search/read |
| `aggregate_count_query` | Counts only, small-cell suppressed | FHIR `_summary=count` |
| `dicom_search_studies` / `dicom_get_metadata` | Imaging metadata (no pixels, no interpretation) | QIDO-RS / WADO-RS metadata |
| `omop_search_vocabulary` | OMOP concepts | WebAPI `/vocabulary` |
| `omop_get_cohort_results` / `omop_characterize_cohort` | Cohort counts and characteristics | WebAPI |
| `cohort_feasibility_count` (derived) | Criteria → codes (s08) → counts | FHIR or OMOP |

Write tools (`omop_create_cohort_definition`, `omop_generate_cohort`) are class A: approval token required.

## Build notes
- Sandboxes contain synthetic data only. Never point dev at a real tenant.
- Default to aggregate output; patient-level output needs an explicit, audited permission.
