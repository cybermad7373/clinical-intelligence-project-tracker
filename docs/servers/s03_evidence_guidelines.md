# s03 · Evidence and guidelines

**What it is:** finds clinical guidelines, preventive-care recommendations, systematic reviews and HTA reports, and links recommendations to the evidence behind them.
**Who uses it:** Protocol Author (P2: comparator = standard of care?), HEOR (P3), Medical Affairs (P4), Investigators (P9).
**Business questions:** "What do guidelines say is first-line for X?" · "Which Cochrane reviews exist on this question?" · "Has an HTA body assessed this drug?"
**Wave:** 4.

## Sources
<!-- SOURCES:START -->
| Source | What it gives us | Tier | Base URL | Key? | Test |
|---|---|---|---|---|---|
| [NICE syndication API](https://www.nice.org.uk/re-using-our-content/content-syndication) | NICE guidance metadata and recommendations (UK). Requires application + licence agreement. | **T4** Licence or fee first | `https://api.nice.org.uk/services` | 💼 Licence / fee [how](../03-base-urls-and-api-keys.md#cred-nice) | ⚪ blocked from probe host, re-run on your network |
| [WHO IRIS (OAI-PMH)](https://iris.who.int/) | WHO publications repository incl. guidelines; harvestable via OAI-PMH. | **T3** Bulk / local index | `https://iris.who.int` | ✅ No key (download)  | ⚪ blocked from probe host, re-run on your network |
| [USPSTF Prevention TaskForce API](https://www.uspreventiveservicestaskforce.org/apps/api.jsp) | US preventive-service recommendations by age/sex/risk. Free key on request. | **T2** Build now + free key | `https://data.uspreventiveservicestaskforce.org/api` | 🔑 Free key/account required [how](../03-base-urls-and-api-keys.md#cred-uspstf) | 🔑 202 key/login needed (confirmed) |
| [AHRQ / CDS Connect](https://cds.ahrq.gov/cdsconnect) | Evidence reports and clinical decision-support artefacts. No general API. | **T1** Build now | `https://www.ncbi.nlm.nih.gov/books` | 🟡 Free key recommended [how](../03-base-urls-and-api-keys.md#cred-ncbi) | ✅ live 200 |
| [Cochrane Library](https://www.cochranelibrary.com/) | Systematic reviews. Full text subscription; abstracts reachable through PubMed/Europe PMC. | **T1** Build now | `https://www.cochranelibrary.com` | 💼 Licence / fee [how](../03-base-urls-and-api-keys.md#cred-ncbi) | ✅ live 200 |
| [Guidelines International Network library](https://g-i-n.net/) | International guideline index. Member-only; no API. | **X** Not built (link-out) | `https://g-i-n.net` | 🔗 Not called (link-out)  | ⚪ blocked from probe host, re-run on your network |
| [PROSPERO](https://www.crd.york.ac.uk/prospero/) | Registry of systematic-review protocols. No public API. | **X** Not built (link-out) | `https://www.crd.york.ac.uk/prospero` | 🔗 Not called (link-out)  | ⚪ blocked from probe host, re-run on your network |
| [HTAIn (India HTA)](https://htain.dhr.gov.in/) | Indian health technology assessment reports (PDFs). | **T3** Bulk / local index | `https://htain.dhr.gov.in` | ✅ No key (download)  | ⚪ blocked from probe host, re-run on your network |
| [CDA-AMC (formerly CADTH)](https://www.cda-amc.ca/) | Canadian HTA reports and reimbursement recommendations. | **T3** Bulk / local index | `https://www.cda-amc.ca` | ✅ No key (download)  | ⚪ blocked from probe host, re-run on your network |
<!-- SOURCES:END -->

## Tools to build

### Phase 1: atomic tools
| Tool | Does | Calls |
|---|---|---|
| `search_guidelines` | Guidelines by condition (PubMed `Practice Guideline[pt]` + WHO IRIS index) | E-utilities, local WHO IRIS index |
| `search_systematic_reviews` | Cochrane + other SR/MA abstracts | E-utilities (`Cochrane Database Syst Rev[jour]`, `systematic review[pt]`) |
| `search_ahrq_reports` | AHRQ evidence reports | NCBI Bookshelf (`db=books`) |
| `search_uspstf` | US preventive recommendations by age/sex/risk | USPSTF API (key) |
| `search_hta_reports` | HTAIn, CDA-AMC report index | Local scraped index |

### Phase 2
`map_recommendation_to_publications`, `compare_guidelines` (LLM extraction + citations), `evidence_table_builder`, `calculate_meta_analysis` (math engine), `prisma_flow_tracker`.

## Not included and why
| Item | Reason | Instead |
|---|---|---|
| NICE API | Application + syndication licence; commercial use is chargeable | Link-out + PubMed guideline filter until licensed (T4) |
| Cochrane full text | Subscription | Abstracts via PubMed/Europe PMC |
| G-I-N library | Paid membership, no API | Replaced by sources above |
| PROSPERO | No API | Deep link |
| MAGICapp, society guidelines (ESC, ASCO…) | Licensed / customer | Customer-gated later |

## Build notes
- USPSTF returns HTTP 200 without a key but swaps content for a "key required" notice. Validate content, not status.
- Guideline coverage is the weakest domain. Tell users which bodies are covered on every answer.
