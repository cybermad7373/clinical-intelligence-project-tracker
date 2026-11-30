# s15 · Scientific datasets and imaging

**What it is:** finds public omics, proteomics, imaging and single-cell datasets for validation cohorts. Metadata only.
**Who uses it:** Translational Scientist (P6), Clinical Data Scientist (P8).
**Business questions:** "Public RNA-seq datasets for lupus nephritis with >50 samples?" · "CT imaging collections for NSCLC?" · "TCGA mutation frequency of KRAS G12C in lung?"
**Wave:** 4.

## Sources
<!-- SOURCES:START -->
| Source | What it gives us | Tier | Base URL | Key? | Test |
|---|---|---|---|---|---|
| [NCBI GEO / SRA / dbGaP (E-utilities)](https://www.ncbi.nlm.nih.gov/geo/info/geo_paccess.html) | Omics dataset metadata (expression, sequencing). | **T1** Build now | `https://eutils.ncbi.nlm.nih.gov/entrez/eutils` | 🟡 Free key recommended [how](../03-base-urls-and-api-keys.md#cred-ncbi) | ✅ live 200 |
| [ENA Portal API](https://www.ebi.ac.uk/ena/portal/api/) | Sequencing studies, samples, runs. | **T1** Build now | `https://www.ebi.ac.uk/ena/portal/api` | ✅ No key  | ⚪ blocked from probe host, re-run on your network |
| [BioStudies / ArrayExpress](https://www.ebi.ac.uk/biostudies/help) | Functional genomics and imaging study records. | **T1** Build now | `https://www.ebi.ac.uk/biostudies/api/v1` | ✅ No key  | ⚪ blocked from probe host, re-run on your network |
| [Expression Atlas](https://www.ebi.ac.uk/gxa/help/index.html) | Baseline and differential expression experiments. | **T1** Build now | `https://www.ebi.ac.uk/gxa` | ✅ No key  | ⚪ blocked from probe host, re-run on your network |
| [PRIDE Archive](https://www.ebi.ac.uk/pride/ws/archive/v2/swagger-ui.html) | Proteomics datasets (PXD). | **T1** Build now | `https://www.ebi.ac.uk/pride/ws/archive/v2` | ✅ No key  | ⚪ blocked from probe host, re-run on your network |
| [TCIA NBIA API](https://wiki.cancerimagingarchive.net/display/Public/TCIA+Programmatic+Interface+REST+API+Guides) | Cancer imaging collections, modalities, series metadata. | **T1** Build now | `https://services.cancerimagingarchive.net/nbia-api/services/v1` | ✅ No key  | ✅ web-fetch (probe host blocked) |
| [NCI Imaging Data Commons API](https://learn.canceridc.dev/) | Harmonised public cancer imaging metadata. | **T1** Build now | `https://api.imaging.datacommons.cancer.gov/v2` | ✅ No key  | ✅ live 200 |
| [NCI Genomic Data Commons](https://docs.gdc.cancer.gov/API/Users_Guide/Getting_Started/) | Cancer genomics projects, cases, mutations (open tier). | **T1** Build now | `https://api.gdc.cancer.gov` | ✅ No key  | ✅ live 200 |
| [cBioPortal](https://docs.cbioportal.org/web-api-and-clients/) | Cancer genomics cohorts with clinical annotation. | **T1** Build now | `https://www.cbioportal.org/api` | ✅ No key  | ✅ live 200 |
| [European Genome-phenome Archive metadata](https://ega-archive.org/) | Controlled-access study/dataset metadata (data itself needs DAC approval). | **T1** Build now | `https://metadata.ega-archive.org` | ✅ No key  | ✅ live 206 |
| [CZ CELLxGENE Discover](https://api.cellxgene.cziscience.com/curation/ui/) | Single-cell datasets and collections. | **T1** Build now | `https://api.cellxgene.cziscience.com/curation/v1` | ✅ No key  | ✅ web-fetch (probe host blocked) |
| [Human Cell Atlas (Azul)](https://data.humancellatlas.org/apis) | Single-cell project catalogue. | **T1** Build now | `https://service.azul.data.humancellatlas.org` | ✅ No key  | ✅ live 200 |
<!-- SOURCES:END -->

## Tools to build

### Phase 1: atomic tools
| Tool | Does | Calls |
|---|---|---|
| `search_omics_datasets` | Expression/sequencing datasets | GEO (E-utilities), ENA, BioStudies, Expression Atlas |
| `search_proteomics_projects` | Proteomics datasets | PRIDE |
| `search_imaging_collections` / `get_imaging_series_metadata` | Imaging collections and series | TCIA, IDC v3 |
| `search_cancer_genomics_cohorts` | Projects, cases, mutation frequencies | GDC, cBioPortal |
| `search_single_cell_datasets` | Single-cell collections | CELLxGENE, HCA Azul |
| `get_controlled_dataset_metadata` | Controlled-access study info + access route | EGA |

### Phase 2
`discover_validation_cohorts`, `link_dataset_to_publication` (+s02), `modality_coverage_matrix`, `cohort_power_estimator`.

## Build notes
- IDC v2 is retired (410): use v3.
- Never download pixel or sequence data through the MCP. Return links and access procedure.
