# s06 · Regulatory intelligence

**What it is:** regulatory guidance, notices and agency updates (FDA, EMA, MHRA, ICH, CDSCO) in one searchable place.
**Who uses it:** Regulatory Associate (P5), Protocol Author (P2), Medical Affairs (P4).
**Business questions:** "Which FDA guidances apply to decentralised trials?" · "Any FDA advisory committee meetings next month?" · "What does ICH E6(R3) require here?"
**Wave:** 3 (basics) → 4.

## Sources
<!-- SOURCES:START -->
| Source | What it gives us | Tier | Base URL | Key? | Test |
|---|---|---|---|---|---|
| [FDA guidance documents (datatable JSON)](https://www.fda.gov/regulatory-information/search-fda-guidance-documents) | All FDA guidance with dates, topics, status. The search page loads a static JSON file. | **T1** Build now | `https://www.fda.gov/regulatory-information/search-fda-guidance-documents` | ✅ No key  | ✅ live 200 |
| [Federal Register API](https://www.federalregister.gov/developers/documentation/api/v1) | FDA rules, notices, advisory committee meetings, dockets. | **T1** Build now | `https://www.federalregister.gov/api/v1` | ✅ No key  | ✅ live 200 |
| [ICH guidelines](https://www.ich.org/page/ich-guidelines) | ICH E/Q/S/M guideline index and PDFs (changes a few times a year). | **T3** Bulk / local index | `https://www.ich.org` | ✅ No key (download)  | ✅ live 200 |
| [GOV.UK search API (MHRA content)](https://docs.publishing.service.gov.uk/repos/search-api.html) | MHRA guidance, drug safety updates, alerts published on GOV.UK. | **T1** Build now | `https://www.gov.uk/api` | ✅ No key  | ✅ web-fetch (probe host blocked) |
| [MHRA Products (SmPC/PIL)](https://products.mhra.gov.uk/) | UK SmPCs and leaflets. Search portal. | **X** Not built (link-out) | `https://products.mhra.gov.uk` | 🔗 Not called (link-out)  | ⚪ blocked from probe host, re-run on your network |
| [TGA (Australia)](https://www.tga.gov.au/resources/artg) | Australian register (ARTG), safety alerts. | **X** Not built (link-out) | `https://www.tga.gov.au` | 🔗 Not called (link-out)  | ⚪ blocked from probe host, re-run on your network |
| [CDSCO (India)](https://cdsco.gov.in/) | Indian approvals, SEC minutes, notices (PDF lists). | **T3** Bulk / local index | `https://cdsco.gov.in` | ✅ No key (download)  | ⚪ blocked from probe host, re-run on your network |
| [PMDA (Japan)](https://www.pmda.go.jp/english/) | Japanese approvals and review reports (English subset). | **X** Not built (link-out) | `https://www.pmda.go.jp/english` | 🔗 Not called (link-out)  | ⚪ blocked from probe host, re-run on your network |
<!-- SOURCES:END -->

## Tools to build

### Phase 1: atomic tools
| Tool | Does | Calls |
|---|---|---|
| `search_fda_guidance` | FDA guidance by topic, status, date | FDA static guidance JSON (daily load) |
| `get_federal_register_notices` | FDA rules, notices, advisory meetings | Federal Register API |
| `search_ema_documents` | EMA scientific guidelines, EPARs, referrals, PIPs | Local index of EMA JSON files |
| `search_mhra_publications` | MHRA guidance, alerts, drug safety updates | GOV.UK search API |
| `get_ich_guideline` | ICH guideline metadata + PDF text | Curated ICH catalogue |
| `search_cdsco_notices` | CDSCO approvals, SEC minutes | Local scraped index |

### Phase 2
`track_regulatory_updates` (monitor), `regulatory_timeline_for_product` (+s04), `compare_regulatory_requirements` (LLM + citations), `check_protocol_ich_m11_compliance` (+s10).

## Not included and why
| Item | Reason | Instead |
|---|---|---|
| TGA, PMDA, MHRA Products | Portals, no API | Link-out |
| NMPA (China) | Portal, language | Out of scope |

## Build notes
- FDA guidance list is a static JSON file behind the search page; load daily, diff, ingest new PDFs into s10.
- ICH changes a few times a year: a hand-curated JSON catalogue is cheaper and safer than scraping.
