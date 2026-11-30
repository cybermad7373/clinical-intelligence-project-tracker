# s07 · Disease, gene, protein and biomarker

**What it is:** resolves diseases, genes, variants and proteins, and returns target-disease evidence, tractability, pathways, expression and pharmacogenomics.
**Who uses it:** Translational / Biomarker Scientist (P6), Medical Affairs (P4), Clinical Data Scientist (P8).
**Business questions:** "Targets with genetic evidence for lupus, and who is in the clinic?" · "Is this variant pathogenic?" · "Where is this gene expressed?"
**Wave:** 4.

## Sources
<!-- SOURCES:START -->
| Source | What it gives us | Tier | Base URL | Key? | Test |
|---|---|---|---|---|---|
| [Open Targets Platform GraphQL](https://platform-docs.opentargets.org/data-access/graphql-api) | Target-disease association scores by evidence type, tractability, known drugs. | **T1** Build now | `https://api.platform.opentargets.org/api/v4/graphql` | ✅ No key  | ✅ live 200 |
| [UniProt REST](https://www.uniprot.org/help/api) | Protein function, domains, variants, disease, cross-refs. | **T1** Build now | `https://rest.uniprot.org` | ✅ No key  | ✅ live 200 |
| [Ensembl REST](https://rest.ensembl.org/) | Gene coordinates, transcripts, VEP variant consequences, orthologues. 15 req/s. | **T1** Build now | `https://rest.ensembl.org` | ✅ No key  | ✅ live 200 |
| [NCBI Datasets v2 (gene)](https://www.ncbi.nlm.nih.gov/datasets/docs/v2/api/) | Gene summaries, RefSeq, orthologs. | **T1** Build now | `https://api.ncbi.nlm.nih.gov/datasets/v2` | 🟡 Free key recommended [how](../03-base-urls-and-api-keys.md#cred-ncbi) | ✅ live 200 |
| [ClinVar (via E-utilities)](https://www.ncbi.nlm.nih.gov/clinvar/docs/maintenance_use/) | Variant clinical significance and review status. | **T1** Build now | `https://eutils.ncbi.nlm.nih.gov/entrez/eutils` | 🟡 Free key recommended [how](../03-base-urls-and-api-keys.md#cred-ncbi) | ✅ live 200 |
| [gnomAD GraphQL](https://gnomad.broadinstitute.org/help) | Population allele frequencies and gene constraint (pLI, LOEUF). | **T1** Build now | `https://gnomad.broadinstitute.org/api` | ✅ No key  | ✅ live 200 |
| [GWAS Catalog REST](https://www.ebi.ac.uk/gwas/rest/docs/api) | Published trait-variant associations. | **T1** Build now | `https://www.ebi.ac.uk/gwas/rest/api` | ✅ No key  | ⚪ blocked from probe host, re-run on your network |
| [GTEx Portal API v2](https://gtexportal.org/api/v2/redoc) | Tissue gene expression and eQTLs. | **T1** Build now | `https://gtexportal.org/api/v2` | ✅ No key  | ✅ live 200 |
| [Human Protein Atlas](https://www.proteinatlas.org/about/help/dataaccess) | Tissue/cell protein expression and prognostic data. | **T1** Build now | `https://www.proteinatlas.org` | ✅ No key  | ✅ live 200 |
| [Monarch Initiative v3](https://api-v3.monarchinitiative.org/v3/docs) | Gene-disease-phenotype graph, semantic similarity. | **T1** Build now | `https://api-v3.monarchinitiative.org/v3/api` | ✅ No key  | ✅ live 200 |
| [EBI OLS4 (MONDO, EFO, DOID, GO, ChEBI)](https://www.ebi.ac.uk/ols4/help) | Ontology search, hierarchies, synonyms, cross-references. | **T1** Build now | `https://www.ebi.ac.uk/ols4/api` | ✅ No key  | ⚪ blocked from probe host, re-run on your network |
| [HPO (JAX ontology API)](https://ontology.jax.org/api/hp/docs) | Human phenotype terms and annotations. | **T1** Build now | `https://ontology.jax.org/api/hp` | ✅ No key  | ✅ live 200 |
| [Orphanet ORPHAcode API](https://api.orphacode.org/) | Rare-disease nomenclature, ICD mappings. Free; send apiKey header (any identifier). | **T1** Build now | `https://api.orphacode.org` | 🔑 Free key/account required [how](../03-base-urls-and-api-keys.md#cred-orphacode) | ✅ live 200 |
| [Orphadata scientific knowledge files](https://www.orphadata.com/orphanet-scientific-knowledge-files/) | Rare-disease prevalence, genes, phenotypes as XML/JSON downloads (CC BY 4.0). | **T3** Bulk / local index | `https://www.orphadata.com` | ✅ No key (download)  | ⚪ blocked from probe host, re-run on your network |
| [Reactome Content + Analysis](https://reactome.org/dev/content-service) | Pathways, participants, over-representation analysis. | **T1** Build now | `https://reactome.org/ContentService` | ✅ No key  | ✅ live 200 |
| [STRING](https://string-db.org/help/api/) | Protein interaction networks and enrichment. | **T1** Build now | `https://string-db.org/api` | ✅ No key  | ✅ live 200 |
| [ClinPGx (PharmGKB)](https://api.clinpgx.org/) | Pharmacogenomic gene-drug annotations and guideline levels. | **T1** Build now | `https://api.clinpgx.org/v1` | ✅ No key  | ✅ live 200 |
| [DGIdb GraphQL](https://dgidb.org/api) | Drug-gene interactions and druggability categories. | **T1** Build now | `https://dgidb.org/api/graphql` | ✅ No key  | ✅ live 200 |
| [DisGeNET](https://disgenet.com/) | Gene/variant-disease associations. Commercial licence (academic tier limited). | **T4** Licence or fee first | `https://api.disgenet.com` | 💼 Licence / fee [how](../03-base-urls-and-api-keys.md#cred-disgenet) | ⚪ blocked from probe host, re-run on your network |
| [MeSH RDF lookup](https://id.nlm.nih.gov/mesh/) | MeSH descriptors, tree numbers, entry terms. Shared with terminology server. | **T1** Build now | `https://id.nlm.nih.gov/mesh` | ✅ No key  | ✅ live 200 |
<!-- SOURCES:END -->

## Tools to build

### Phase 1: atomic tools
| Tool | Does | Calls |
|---|---|---|
| `resolve_disease` | Text → MONDO/EFO/DOID/Orphanet IDs + synonyms | OLS4, Monarch, ORPHAcode |
| `resolve_gene` | Symbol → Ensembl/NCBI/UniProt IDs | Ensembl, NCBI Datasets |
| `get_target_disease_association` | Evidence scores by datatype | Open Targets GraphQL |
| `get_target_tractability` | Tractability and known drugs | Open Targets |
| `get_protein_record` | Function, domains, variants | UniProt |
| `get_variant_annotation` | Clinical significance, frequency, consequence | ClinVar, gnomAD, Ensembl VEP |
| `get_disease_phenotype_profile` | HPO phenotypes for a disease | HPO, Monarch |
| `get_tissue_expression` | RNA/protein by tissue | GTEx, Human Protein Atlas |
| `get_pathways_for_target` | Pathways and enrichment | Reactome, STRING |
| `get_gwas_associations` | Trait-variant hits | GWAS Catalog |
| `get_pharmacogenomics` | Gene-drug PGx levels | ClinPGx |
| `get_drug_gene_interactions` | Druggability, interactions | DGIdb |

### Phase 2
`target_disease_dossier`, `clinical_stage_drugs_for_target` (+s04 ChEMBL), `trials_for_target_or_disease` (+s01), `genetic_support_strength`, `target_crowding_index`, `score_target_opportunity_whitespace`.

## Not included and why
| Item | Reason | Instead |
|---|---|---|
| DisGeNET | Commercial licence | Open Targets + Monarch + GWAS cover most of it |

## Build notes
- gnomAD GraphQL has a low rate limit: cache aggressively.
- Ensembl 15 req/s; send `Content-Type: application/json`.
- Orphadata files (CC BY 4.0) give prevalence and inheritance; load monthly.
