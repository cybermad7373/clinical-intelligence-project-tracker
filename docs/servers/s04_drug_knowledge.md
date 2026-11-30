# s04 · Drug, biologic and chemistry knowledge

**What it is:** resolves any drug name to standard IDs and returns labels, label history, approvals, products, classes, chemistry and bioactivity.
**Who uses it:** Medical Affairs (P4), PV/Regulatory (P5), Translational (P6), Protocol Author (P2).
**Business questions:** "Diff the boxed warnings of these two TKIs" · "When was X approved and for what?" · "What is its mechanism and target?" · "Which biosimilars exist?"
**Wave:** 3.

## Sources
<!-- SOURCES:START -->
| Source | What it gives us | Tier | Base URL | Key? | Test |
|---|---|---|---|---|---|
| [openFDA drug label](https://open.fda.gov/apis/drug/label/) | US prescribing information as JSON sections (boxed warning, indications, dosing, AEs). | **T1** Build now | `https://api.fda.gov/drug/label.json` | 🟡 Free key recommended [how](../03-base-urls-and-api-keys.md#cred-openfda) | ✅ live 200 |
| [openFDA Drugs@FDA](https://open.fda.gov/apis/drug/drugsfda/) | NDA/ANDA/BLA applications, submissions, approval dates. | **T1** Build now | `https://api.fda.gov/drug/drugsfda.json` | 🟡 Free key recommended [how](../03-base-urls-and-api-keys.md#cred-openfda) | ✅ live 200 |
| [openFDA NDC directory](https://open.fda.gov/apis/drug/ndc/) | National Drug Codes, labeler, form, route, strength. | **T1** Build now | `https://api.fda.gov/drug/ndc.json` | 🟡 Free key recommended [how](../03-base-urls-and-api-keys.md#cred-openfda) | ✅ live 200 |
| [openFDA drug shortages](https://open.fda.gov/apis/drug/drugshortages/) | Current and resolved US drug shortages. | **T1** Build now | `https://api.fda.gov/drug/shortages.json` | 🟡 Free key recommended [how](../03-base-urls-and-api-keys.md#cred-openfda) | ✅ live 200 |
| [openFDA substance / UNII](https://open.fda.gov/apis/other/substance/) | Substance records and UNII identifiers. | **T1** Build now | `https://api.fda.gov/other/substance.json` | 🟡 Free key recommended [how](../03-base-urls-and-api-keys.md#cred-openfda) | ✅ live 200 |
| [DailyMed web services](https://dailymed.nlm.nih.gov/dailymed/app-support-web-services.cfm) | Official current and historical label (SPL) documents; default for label diffs. | **T1** Build now | `https://dailymed.nlm.nih.gov/dailymed/services/v2` | ✅ No key  | ✅ live 200 |
| [RxNorm / RxNav / RxClass](https://lhncbc.nlm.nih.gov/RxNav/APIs/) | Normalises any drug name to RxCUI; ingredients, brands, ATC/EPC/MoA classes. | **T1** Build now | `https://rxnav.nlm.nih.gov/REST` | ✅ No key  | ✅ live 200 |
| [RxClass](https://lhncbc.nlm.nih.gov/RxNav/APIs/RxClassAPIs.html) | Drug class membership (ATC, EPC, MoA, MeSH PA). | **T1** Build now | `https://rxnav.nlm.nih.gov/REST/rxclass` | ✅ No key  | ✅ live 200 |
| [PubChem PUG REST](https://pubchem.ncbi.nlm.nih.gov/docs/pug-rest) | Chemical structure, properties, synonyms, bioassays. 5 req/s. | **T1** Build now | `https://pubchem.ncbi.nlm.nih.gov/rest/pug` | ✅ No key  | ✅ live 200 |
| [PubChem PUG-View](https://pubchem.ncbi.nlm.nih.gov/docs/pug-view) | Curated annotations (pharmacology, MoA, safety) per compound. | **T1** Build now | `https://pubchem.ncbi.nlm.nih.gov/rest/pug_view` | ✅ No key  | ✅ live 200 |
| [ChEMBL](https://chembl.gitbook.io/chembl-interface-documentation/web-services) | Bioactivity, mechanisms, targets, max clinical phase, drug indications. | **T1** Build now | `https://www.ebi.ac.uk/chembl/api/data` | ✅ No key  | ✅ web-fetch (probe host blocked) |
| [GSRS (NCATS substance registry)](https://gsrs.ncats.nih.gov/) | Authoritative substance identity (UNII), names, codes, relationships. | **T1** Build now | `https://gsrs.ncats.nih.gov/ginas/app/api/v1` | ✅ No key  | ✅ live 200 |
| [DrugCentral](https://drugcentral.org/download) | Drug-target, indications, ATC, pharmacologic action. Postgres dump download (CC BY-SA). | **T3** Bulk / local index | `https://drugcentral.org` | ✅ No key (download)  | ✅ live 200 |
| [IUPHAR/BPS Guide to Pharmacology](https://www.guidetopharmacology.org/webServices.jsp) | Curated target-ligand affinities and selectivity. | **T2** Build now + free key | `https://www.guidetopharmacology.org/services` | 🔑 Free key/account required [how](../03-base-urls-and-api-keys.md#cred-gtopdb) | 🔑 401 key/login needed (confirmed) |
| [DrugBank](https://docs.drugbank.com/) | Interactions, ADMET, pathways. Commercial licence. | **T4** Licence or fee first | `https://api.drugbank.com` | 💼 Licence / fee [how](../03-base-urls-and-api-keys.md#cred-drugbank) | ⚪ blocked from probe host, re-run on your network |
| [Health Canada Drug Product Database](https://health-products.canada.ca/api/documentation/dpd-documentation-en.html) | Canadian marketed drugs, ingredients, status, companies. | **T1** Build now | `https://health-products.canada.ca/api/drug` | ✅ No key  | ✅ web-fetch (probe host blocked) |
| [EMA medicines JSON reports](https://www.ema.europa.eu/en/about-us/about-website/download-website-data-json-data-format) | EU authorised medicines, EPARs, orphan designations, shortages as downloadable JSON (refreshed twice daily). | **T3** Bulk / local index | `https://www.ema.europa.eu` | ✅ No key (download)  | ✅ web-fetch (probe host blocked) |
| [FDA Orange Book data files](https://www.fda.gov/drugs/drug-approvals-and-databases/orange-book-data-files) | Patents, exclusivity, therapeutic equivalence (monthly zip). | **T3** Bulk / local index | `https://www.fda.gov/drugs/drug-approvals-and-databases/orange-book-data-files` | ✅ No key (download)  | ✅ live 200 |
| [FDA Purple Book](https://purplebooksearch.fda.gov/downloads) | Licensed biologics, reference products, biosimilars/interchangeables (monthly CSV). | **T3** Bulk / local index | `https://purplebooksearch.fda.gov` | ✅ No key (download)  | ✅ live 200 |
| [AccessGUDID](https://accessgudid.nlm.nih.gov/resources/developers) | Medical-device identifiers (UDI-DI) and attributes. | **T1** Build now | `https://accessgudid.nlm.nih.gov/api/v3` | ✅ No key  | ✅ live 200 |
| [PatentsView](https://search.patentsview.org/docs/) | US patent search (free key). | **T2** Build now + free key | `https://search.patentsview.org/api/v1` | 🔑 Free key/account required [how](../03-base-urls-and-api-keys.md#cred-patentsview) | ⚪ blocked from probe host, re-run on your network |
<!-- SOURCES:END -->

## Tools to build

### Phase 1: atomic tools
| Tool | Does | Calls |
|---|---|---|
| `resolve_drug` | Name/brand/NDC → RxCUI, ingredients, brands, UNII, ChEMBL ID | RxNav, GSRS, ChEMBL |
| `get_drug_label` | Current US label, by section | DailyMed SPL, openFDA label |
| `get_label_history` | All label versions with dates | DailyMed `/spls/{setid}/history` |
| `get_approval_history` | NDA/BLA submissions and dates | openFDA Drugs@FDA |
| `get_ndc_info` | Product/package details | openFDA NDC |
| `get_drug_classes` | ATC, EPC, MoA | RxClass |
| `get_compound_profile` | Structure, properties, synonyms | PubChem |
| `get_bioactivity_profile` | Targets, mechanism, max phase | ChEMBL |
| `get_shortages` | US shortage status | openFDA shortages |
| `canada_drug_lookup` | Canadian product + status | Health Canada DPD |
| `get_eu_medicine` | EU authorisation, EPAR, orphan status | Local index of EMA JSON files |
| `get_patent_exclusivity` | Orange Book patents/exclusivity | Local Orange Book load |

### Phase 2
`label_version_diff`, `boxed_warning_tracker`, `approval_timeline`, `market_availability_matrix` (US/EU/CA), `biosimilar_landscape` (Purple Book), `drug_to_trials` (+s01), `drug_to_targets` (+s07), `class_label_mining`.

## Not included and why
| Item | Reason | Instead |
|---|---|---|
| Drug-drug interaction checker | RxNav interaction API withdrawn; DrugBank is licensed | Label `drug_interactions` section text only; DrugBank if licensed (T4) |
| PMDA (Japan) | Portal only | Link-out |

## Build notes
- openFDA: free key (240/min, 120k/day). Every response carries the openFDA disclaimer; keep it.
- DailyMed is the source of truth for label text and history. openFDA label is a convenience index.
- IUPHAR now needs a key (confirmed 401). PatentsView needs a key.
- EMA JSON: 18 files, refreshed 06:00 and 18:00 CET. Download twice daily, diff, index.
