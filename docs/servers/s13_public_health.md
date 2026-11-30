# s13 · Public health and epidemiology

**What it is:** country and region indicators: disease burden, mortality, population, health-system capacity.
**Who uses it:** Feasibility Director (P1), Medical Affairs (P4), HEOR (P3).
**Business questions:** "Where is migraine burden high but trial activity low?" · "Hospital beds and physicians per 1,000 in India vs Brazil?" · "Population aged 50-70 in these states?"
**Wave:** 4.

## Sources
<!-- SOURCES:START -->
| Source | What it gives us | Tier | Base URL | Key? | Test |
|---|---|---|---|---|---|
| [WHO GHO OData](https://www.who.int/data/gho/info/gho-odata-api) | 2,000+ WHO indicators by country/year/sex. | **T1** Build now | `https://ghoapi.azureedge.net/api` | ✅ No key  | ✅ web-fetch (probe host blocked) |
| [World Bank Indicators](https://datahelpdesk.worldbank.org/knowledgebase/topics/125589) | Population, health spend, beds, physicians per country. | **T1** Build now | `https://api.worldbank.org/v2` | ✅ No key  | ✅ live 200 |
| [CDC Open Data (Socrata)](https://dev.socrata.com/) | US state/county surveillance, PLACES, chronic disease indicators. | **T1** Build now | `https://data.cdc.gov/resource` | 🟡 Free key recommended [how](../03-base-urls-and-api-keys.md#cred-socrata) | ✅ live 200 |
| [CDC WONDER](https://wonder.cdc.gov/wonder/help/wonder-api.html) | US mortality/natality queries via XML POST. National-level data only through API. | **T1** Build now | `https://wonder.cdc.gov/controller/datarequest` | ✅ No key  | ✅ live 200 |
| [ECDC data downloads](https://www.ecdc.europa.eu/en/data) | EU communicable-disease datasets (CSV/XLSX downloads); Surveillance Atlas is interactive only. | **T3** Bulk / local index | `https://www.ecdc.europa.eu` | ✅ No key (download)  | ⚪ blocked from probe host, re-run on your network |
| [Eurostat dissemination API](https://wikis.ec.europa.eu/display/EUROSTATHELP/API+Statistics+-+data+query) | EU hospital resources, causes of death, health expenditure (JSON-stat). | **T1** Build now | `https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0` | ✅ No key  | ✅ web-fetch (probe host blocked) |
| [OECD SDMX](https://gitlab.algobank.oecd.org/public-documentation/dotstat-migration/-/raw/main/OECD_Data_API_documentation.pdf) | Health-system indicators for OECD countries. | **T1** Build now | `https://sdmx.oecd.org/public/rest` | ✅ No key  | ✅ live 200 |
| [UN World Population Prospects API](https://population.un.org/dataportal/about/dataapi) | Population by age/sex and projections. Free bearer token on request. | **T1** Build now | `https://population.un.org/dataportalapi/api/v1` | 🟡 Free key recommended [how](../03-base-urls-and-api-keys.md#cred-unwpp) | ✅ live 200 |
| [Our World in Data grapher](https://docs.owid.io/projects/etl/api/) | Curated long-run health series (CC BY) as CSV/JSON. | **T1** Build now | `https://ourworldindata.org/grapher` | ✅ No key  | ✅ live 200 |
| [IHME Global Burden of Disease](https://www.healthdata.org/data-tools-practices/data-practices/ihme-free-charge-non-commercial-user-agreement) | DALYs, prevalence, deaths by cause. Free for non-commercial only; commercial use needs IHME agreement. | **T4** Licence or fee first | `https://vizhub.healthdata.org/gbd-results` | 💼 Licence / fee [how](../03-base-urls-and-api-keys.md#cred-ihme) | ✅ live 200 |
<!-- SOURCES:END -->

## Tools to build

### Phase 1: atomic tools
| Tool | Does | Calls |
|---|---|---|
| `search_indicators` | Find indicator codes by text | WHO GHO `/Indicator`, World Bank `/indicator` |
| `get_indicator_series` | Values by country/year/sex | WHO GHO OData, World Bank |
| `get_population_structure` | Population by age/sex, projections | UN WPP |
| `get_health_system_capacity` | Beds, physicians, spend | World Bank, OECD, Eurostat |
| `query_cdc_dataset` | US state/county surveillance | CDC Socrata |
| `query_cdc_wonder` | US mortality/natality | CDC WONDER XML |
| `get_eurostat_health` | EU health statistics | Eurostat JSON-stat |
| `get_owid_series` | Curated long-run series | Our World in Data |

### Phase 2
`get_country_health_profile`, `compare_indicators`, `age_standardise_rate`, `eligible_population_estimator`, `epi_to_trial_equity_index` (+s01).

## Not included and why
| Item | Reason | Instead |
|---|---|---|
| IHME GBD for a commercial product | Free licence is non-commercial only | WHO GHO + OWID; IHME agreement if needed (T4) |
| ECDC Surveillance Atlas | Interactive only | ECDC CSV downloads (T3) |

## Build notes
- GHO uses OData: `$filter=SpatialDim eq 'IND'`. Encode the `$`.
- CDC WONDER API returns national-level data only (sub-national is web-only).
