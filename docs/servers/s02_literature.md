# s02 · Literature and scholarly graph

**What it is:** federated search, full text (where open), citations and bibliometrics across PubMed, Europe PMC, Crossref, OpenAlex and Semantic Scholar.
**Who uses it:** Systematic Reviewer / HEOR (P3), Medical Affairs (P4), Translational Scientist (P6), Investigators (P9).
**Business questions:** "RCT evidence for SGLT2 inhibitors in HFpEF since 2021" · "Which papers came out of trial NCT…?" · "Who are the top-cited authors in this indication?" · "Is this paper retracted?"
**Wave:** 1.

## Sources
<!-- SOURCES:START -->
| Source | What it gives us | Tier | Base URL | Key? | Test |
|---|---|---|---|---|---|
| [NCBI E-utilities (PubMed and all Entrez DBs)](https://www.ncbi.nlm.nih.gov/books/NBK25501/) | Search/fetch PubMed, PMC, Gene, ClinVar, MeSH, GEO, SRA. 3 req/s anonymous, 10 req/s with free key. | **T1** Build now | `https://eutils.ncbi.nlm.nih.gov/entrez/eutils` | 🟡 Free key recommended [how](../03-base-urls-and-api-keys.md#cred-contact-email) | ✅ live 200 |
| [PMC ID Converter](https://pmc.ncbi.nlm.nih.gov/tools/id-converter-api/) | Converts PMID / PMCID / DOI into each other. | **T1** Build now | `https://pmc.ncbi.nlm.nih.gov/tools/idconv/api/v1/articles/` | 🟡 Free key recommended [how](../03-base-urls-and-api-keys.md#cred-contact-email) | ✅ live 200 |
| [PMC Open Access service](https://pmc.ncbi.nlm.nih.gov/tools/oa-service/) | Tells whether a PMC article is in the OA subset and where its package/licence is. | **X** Not built (link-out) | `https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi` | 🔗 Not called (link-out)  | ❌ 404 not-found |
| [PMC OAI-PMH](https://pmc.ncbi.nlm.nih.gov/tools/oai/) | Harvest PMC metadata and OA full text (replacement for the retired OA Web Service). | **T1** Build now | `https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/` | ✅ No key  | ✅ live 200 |
| [BioC PMC full text](https://www.ncbi.nlm.nih.gov/research/bionlp/APIs/BioC-PMC/) | Machine-readable full text of OA articles split by section (methods, results, tables). | **T1** Build now | `https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/pmcoa.cgi` | ✅ No key  | ✅ live 200 |
| [PubTator 3](https://www.ncbi.nlm.nih.gov/research/pubtator3/api) | Pre-computed gene/disease/chemical/variant tags and relations for PubMed articles. | **T1** Build now | `https://www.ncbi.nlm.nih.gov/research/pubtator3-api` | ✅ No key  | ✅ live 200 |
| [NIH iCite](https://icite.od.nih.gov/api) | Citation counts and Relative Citation Ratio per PMID; clinical-citation flags. | **T1** Build now | `https://icite.od.nih.gov/api` | ✅ No key  | ✅ live 200 |
| [Europe PMC REST](https://europepmc.org/RestfulWebService) | 40M+ records incl. preprints, full text (OA), citations, text-mined terms. | **T1** Build now | `https://www.ebi.ac.uk/europepmc/webservices/rest` | ✅ No key  | ⚪ blocked from probe host, re-run on your network |
| [Crossref REST](https://api.crossref.org/swagger-ui/index.html) | DOI metadata, funders, licences, retractions/corrections (incl. Retraction Watch). | **T1** Build now | `https://api.crossref.org` | ✉️ Contact email only [how](../03-base-urls-and-api-keys.md#cred-contact-email) | ✅ live 200 |
| [OpenAlex](https://docs.openalex.org/) | Open scholarly graph; works, authors, institutions, citations, instant group-by bibliometrics. | **T2** Build now + free key | `https://api.openalex.org` | 🔑 Free key/account required [how](../03-base-urls-and-api-keys.md#cred-openalex) | ✅ live 200 |
| [Semantic Scholar Graph API](https://api.semanticscholar.org/api-docs/) | Papers, TLDRs, influential citations, recommendations. Shared anonymous pool is throttled. | **T2** Build now + free key | `https://api.semanticscholar.org/graph/v1` | 🔑 Free key/account required [how](../03-base-urls-and-api-keys.md#cred-semanticscholar) | 🟡 429 on shared pool (key fixes) |
| [Unpaywall](https://unpaywall.org/products/api) | Legal open-access PDF location for any DOI. Needs a real contact email parameter. | **T1** Build now | `https://api.unpaywall.org/v2` | ✉️ Contact email only [how](../03-base-urls-and-api-keys.md#cred-contact-email) | ✅ live 200 |
| [CORE](https://api.core.ac.uk/docs/v3) | Aggregated OA repository full text. | **T2** Build now + free key | `https://api.core.ac.uk/v3` | 🔑 Free key/account required [how](../03-base-urls-and-api-keys.md#cred-core) | ⚪ blocked from probe host, re-run on your network |
| [DOAJ](https://doaj.org/api/docs) | Directory of OA journals and articles. | **T1** Build now | `https://doaj.org/api` | ✅ No key  | ✅ live 200 |
| [bioRxiv / medRxiv API](https://api.biorxiv.org/) | Preprint metadata, versions and published-DOI links. | **T1** Build now | `https://api.biorxiv.org` | ✅ No key  | ✅ live 200 |
| [NIH RePORTER](https://api.reporter.nih.gov/) | NIH-funded projects, PIs, amounts, linked publications. POST only. | **T1** Build now | `https://api.reporter.nih.gov/v2` | ✅ No key  | ✅ live 200 |
<!-- SOURCES:END -->

## Tools to build

### Phase 1: atomic tools
| Tool | Does | Calls |
|---|---|---|
| `search_pubmed` | Full PubMed query syntax, filters by publication type/date | E-utilities `esearch` + `esummary` |
| `get_publication` | Abstract, MeSH, authors, IDs for PMID/DOI | `efetch` + PMC ID Converter |
| `get_fulltext` | Section-split OA full text | BioC PMC → Europe PMC `fullTextXML` |
| `search_epmc` | Europe PMC incl. preprints | Europe PMC `/search` |
| `get_citations` / `get_references` | Citation edges | Europe PMC, OpenAlex |
| `get_citation_metrics` | Citations, RCR | iCite, OpenAlex |
| `resolve_doi` | DOI metadata, funders, retraction/correction status | Crossref `/works/{doi}` |
| `get_oa_locations` | Legal OA PDF link | Unpaywall |
| `get_text_mined_entities` | Genes, diseases, chemicals in a paper | PubTator 3 |
| `search_preprints` | bioRxiv/medRxiv by date window | bioRxiv API |
| `search_funded_projects` | NIH grants, PIs, linked papers | NIH RePORTER |

### Phase 2: composite and derived
`federated_search` (dedup by DOI/PMID), `retraction_status_check`, `snowball_references`, `mesh_query_expansion` (+s08), `trial_publication_linkage` (+s01), `publication_trend_analysis`, `kol_influence_score`, `extract_pico_effect_matrix` (LLM + validator), `evidence_gap_matrix`.

## Not included and why
| Item | Reason | Instead |
|---|---|---|
| PMC OA Web Service | Retired by NCBI in 2026 | PMC OAI-PMH, BioC, PMC Article Datasets |
| Publisher TDM full text (Elsevier, Springer, Wiley) | Per-tenant licence | Customer-gated connector later (T4/T5) |
| Semantic Scholar without key | Shared pool returns 429 | Free key before go-live |

## Build notes
- NCBI: always send `tool`, `email`, and `api_key` (10 req/s). PMC host blocks the Python `requests` library: use `httpx`.
- Crossref: add `mailto=` for the polite pool. Unpaywall: real email required.
- OpenAlex: free key **required** since Feb 2026 ($1/day budget). Singleton lookups are free; list/search queries cost credits.
- Europe PMC paging: `cursorMark`, not page numbers.
