# 02 · Feasibility: what is possible, what is not, and why

Tested 2026-11-30. Full evidence per endpoint: [04-endpoint-test-results.md](04-endpoint-test-results.md). Base URL and key for every source: [03-base-urls-and-api-keys.md](03-base-urls-and-api-keys.md).

## 1. Tier definitions

| Tier | Meaning | Action |
|---|---|---|
| **T1** | Open API, tested OK | Build now |
| **T2** | API works, free key/account needed | Register this week, build now with key from vault |
| **T3** | No usable live API, but official bulk download or small static index | Build a scheduled load job + local index |
| **T4** | Needs a paid licence, fee or agreement | Business decision; adapter built behind a flag |
| **T5** | Customer's own system | Adapter interface now, vendor adapter per customer |
| **X** | No lawful or stable machine access | Deep link only. Not scraped. |

## 2. Verdict by server

| Server | Possible now (T1+T2+T3) | Blocked (T4) | Not built (X) | Verdict |
|---|---|---|---|---|
| s01 Trial registry | CT.gov, CT.gov stats, AACT, ISRCTN, EU CTIS, EU CTR snapshot | WHO ICTRP files | CTRI, DRKS, jRCT, ChiCTR, ANZCTR live | **Build.** Global coverage good; India-only trials need ICTRP |
| s02 Literature | 15 of 16 | — | PMC OA service (retired, replaced) | **Build.** Strongest domain |
| s03 Evidence & guidelines | PubMed guideline/SR filters, Cochrane abstracts, AHRQ (Bookshelf), USPSTF, WHO IRIS, HTAIn, CDA-AMC | NICE API | G-I-N, PROSPERO | **Build, with stated coverage** |
| s04 Drug knowledge | 20 of 21 | DrugBank | — | **Build.** US/EU/CA complete |
| s05 Safety | openFDA (6 endpoints), MedWatch RSS, Canada Vigilance | MedDRA, VigiBase | EudraVigilance, Yellow Card | **Build, US-led; EU gap stated** |
| s06 Regulatory | FDA guidance, Federal Register, GOV.UK (MHRA), EMA docs, ICH, CDSCO | — | TGA, PMDA, MHRA Products | **Build** |
| s07 Disease & biomarker | 19 of 20 | DisGeNET | — | **Build.** Excellent open coverage |
| s08 Terminology | Clinical Tables, MeSH, NCIt, RxNav, UCUM, tx.fhir.org, UMLS, ICD-11, LOINC, CDISC, Athena | SNOMED CT (licence; free for India via NRC) | — | **Build.** Apply for UMLS day 1 |
| s09 Interoperability | All dev sandboxes | — | — | **Build against sandboxes; live per customer (T5)** |
| s10 Documents | Internal upload pipeline | — | — | **Build** (Wave 2) |
| s11 Clinical ops | — | — | — | **T5 only.** Build interface; adapters per customer |
| s12 Analytics & RWE | Snapshot analytics | Licensed RWD | — | **Partly now; customer data T5** |
| s13 Public health | GHO, World Bank, CDC, WONDER, Eurostat, OECD, UN WPP, OWID, ECDC files | IHME GBD (commercial) | — | **Build** |
| s14 Providers | NPPES, CMS, Open Payments, ORCID, ROR, LEIE, SAM, FDA debarment/inspections, HRSA | — | — | **Build. US-only identity; no Indian equivalent** |
| s15 Datasets | All 12 | — | — | **Build** |
| s16 Productivity | — | — | — | **T5 only**, approval-gated |

## 3. What is NOT possible, and the honest reason

| Source | Why not | Impact | Substitute |
|---|---|---|---|
| CTRI (India) | No API, captcha. Bypassing a captcha is not acceptable | Domestic Indian trials missing | WHO ICTRP weekly files (paid) |
| DRKS, jRCT, ChiCTR, ANZCTR | Portals only | Country-only trials missing | ICTRP (paid); deep links |
| WHO ICTRP live | Web service limited to agreed partners; crawling service unavailable | Same as above | Weekly CSV under institutional fee |
| PMC OA Web Service | Retired by NCBI in 2026 | None | OAI-PMH + BioC + PMC Article Datasets |
| G-I-N | Paid membership, no API | Some international guidelines | NICE (licensed), WHO, USPSTF, PubMed |
| PROSPERO | No API | Can't auto-check duplicate SR protocols | Deep link |
| EudraVigilance (adrreports.eu) | BI dashboard only | No EU spontaneous-report statistics | FAERS + Canada Vigilance; state the gap |
| WHO VigiAccess | Interactive app | No global ADR counts | VigiBase via UMC (paid) |
| MHRA Yellow Card iDAPs | PDF/interactive | No UK ADR counts | MHRA alerts via GOV.UK |
| TGA, PMDA, MHRA Products | Portals | Lookup is manual | Deep links |
| RxNav drug interactions | API withdrawn by NLM | No interaction checker | Label interaction text; DrugBank (paid) |
| SNOMED public browser | Not an API; terms forbid | — | Self-hosted Snowstorm with licence |

## 4. Things that look possible but are risky

| Item | Risk | Mitigation |
|---|---|---|
| EU CTIS JSON backend | Undocumented; can change without notice | Daily contract test, link-out fallback, `partial=true` |
| tx.fhir.org | Community server, no SLA | Dev only; self-host for production |
| Semantic Scholar, gnomAD, NCBI | Tight anonymous rate limits | Keys + caching + per-host token bucket |
| OpenAlex | Free key required since Feb 2026; usage-based budget ($1/day free), list queries cost credits | Key; prefer singleton lookups and `group_by`; bulk needs → free CC0 snapshot |
| CMS, Open Payments, CDC | Akamai bot filtering on User-Agent | Always send `CIP/1.0 (mailto:…)` |
| openFDA, FAERS | US data; not incidence | Mandatory disclaimer |
| IHME GBD | Free licence is non-commercial only | Use GHO/OWID unless an IHME agreement is signed |
| HTAIn, CDA-AMC, CDSCO scraping | Page structure changes | Small index, weekly job, failure alert, respect robots.txt |

## 5. Rules for anything downloaded or scraped (T3)

Respect `robots.txt` and site terms · identify with a contact UA · ≤ 1 request/second · cache · store snapshot date · if terms forbid bots, the source becomes **X**, no exceptions.
