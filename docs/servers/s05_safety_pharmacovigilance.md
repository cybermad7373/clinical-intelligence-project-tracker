# s05 · Safety and pharmacovigilance (research support)

**What it is:** descriptive safety intelligence: spontaneous reports, recalls, safety communications, disproportionality screening.
**Who uses it:** PV / Regulatory Associate (P5), Medical Affairs (P4).
**Business questions:** "What changed this quarter for drug X?" · "Top reported reactions for X vs its class?" · "Any recalls or safety alerts?"
**Wave:** 4.

> **Non-removable notice on every output:** Spontaneous reports do not establish causation or incidence. Disproportionality statistics are screening signals that need qualified review. This is not a regulated pharmacovigilance system.

## Sources
<!-- SOURCES:START -->
| Source | What it gives us | Tier | Base URL | Key? | Test |
|---|---|---|---|---|---|
| [openFDA drug adverse events (FAERS)](https://open.fda.gov/apis/drug/event/) | US spontaneous adverse-event reports; count= aggregation powers PRR/ROR. | **T1** Build now | `https://api.fda.gov/drug/event.json` | 🟡 Free key recommended [how](../03-base-urls-and-api-keys.md#cred-openfda) | ✅ live 200 |
| [openFDA drug recalls](https://open.fda.gov/apis/drug/enforcement/) | Drug recall enforcement reports (class I/II/III). | **T1** Build now | `https://api.fda.gov/drug/enforcement.json` | 🟡 Free key recommended [how](../03-base-urls-and-api-keys.md#cred-openfda) | ✅ live 200 |
| [openFDA device events (MAUDE)](https://open.fda.gov/apis/device/event/) | Device malfunction / injury / death reports. | **T1** Build now | `https://api.fda.gov/device/event.json` | 🟡 Free key recommended [how](../03-base-urls-and-api-keys.md#cred-openfda) | ✅ live 200 |
| [openFDA device recalls + enforcement](https://open.fda.gov/apis/device/recall/) | Device recalls. | **T1** Build now | `https://api.fda.gov/device/recall.json` | 🟡 Free key recommended [how](../03-base-urls-and-api-keys.md#cred-openfda) | ✅ live 200 |
| [openFDA 510(k) / PMA / classification / UDI](https://open.fda.gov/apis/device/) | Device clearances, approvals, product codes. | **T1** Build now | `https://api.fda.gov/device` | 🟡 Free key recommended [how](../03-base-urls-and-api-keys.md#cred-openfda) | ✅ live 200 |
| [openFDA food/supplement events + recalls](https://open.fda.gov/apis/food/) | Food and dietary-supplement adverse events and recalls. | **T1** Build now | `https://api.fda.gov/food` | 🟡 Free key recommended [how](../03-base-urls-and-api-keys.md#cred-openfda) | ✅ live 200 |
| [FDA Drug Safety Communications](https://www.fda.gov/about-fda/contact-fda/stay-informed/rss-feeds) | FDA safety announcements. Use the official RSS feed, not page scraping. | **T1** Build now | `https://www.fda.gov/drugs/drug-safety-and-availability/drug-safety-communications` | ✅ No key  | ✅ live 200 |
| [EudraVigilance public (adrreports.eu)](https://www.adrreports.eu/) | EU spontaneous ADR dashboards. Interactive BI; no machine interface. | **X** Not built (link-out) | `https://www.adrreports.eu` | 🔗 Not called (link-out)  | ⚪ blocked from probe host, re-run on your network |
| [WHO VigiAccess](https://www.vigiaccess.org/) | WHO global ADR summaries. Terms forbid automated extraction. | **T4** Licence or fee first | `https://www.vigiaccess.org` | 💼 Licence / fee [how](../03-base-urls-and-api-keys.md#cred-vigibase) | ✅ live 200 |
| [Canada Vigilance data extract](https://www.canada.ca/en/health-canada/services/drugs-health-products/medeffect-canada/adverse-reaction-database/canada-vigilance-online-database-data-extract.html) | Full Canadian adverse reaction database as downloadable extract. | **T3** Bulk / local index | `https://www.canada.ca` | ✅ No key (download)  | ⚪ blocked from probe host, re-run on your network |
| [MHRA Yellow Card iDAPs](https://yellowcard.mhra.gov.uk/idaps) | UK interactive drug analysis profiles (PDF/interactive). | **X** Not built (link-out) | `https://yellowcard.mhra.gov.uk` | 🔗 Not called (link-out)  | ⚪ blocked from probe host, re-run on your network |
| [MedDRA](https://www.meddra.org/subscription) | Adverse-event terminology (PT/SOC/SMQ). Subscription (free for regulators/academia, paid for industry). | **T4** Licence or fee first | `https://www.meddra.org` | 💼 Licence / fee [how](../03-base-urls-and-api-keys.md#cred-meddra) | ✅ live 200 |
<!-- SOURCES:END -->

## Tools to build

### Phase 1: atomic tools
| Tool | Does | Calls |
|---|---|---|
| `search_faers` | Case-level reports with filters | openFDA `/drug/event` |
| `faers_count_summary` | Counts by reaction, outcome, age, sex, country | openFDA `count=` |
| `get_recalls` | Drug, device, food recalls | openFDA enforcement / recall |
| `get_device_events` | MAUDE reports | openFDA `/device/event` |
| `get_device_clearances` | 510(k), PMA, classification | openFDA device |
| `get_safety_communications` | FDA MedWatch alerts + MHRA drug safety updates | MedWatch RSS, GOV.UK search API |
| `get_trial_adverse_events` | Controlled-trial AE tables | s01 `get_trial_results` |

### Phase 2
`disproportionality_signal` (PRR, ROR with CIs, in math engine), `faers_time_series`, `label_safety_change_detector` (+s04 label history), `signal_digest`, `trial_vs_spontaneous_comparison`, `canada_vigilance_lookup` (after bulk load).

## Not included and why
| Item | Reason | Instead |
|---|---|---|
| EudraVigilance (adrreports.eu) | Dashboard only, no machine interface | Stated gap: EU signals not covered |
| WHO VigiAccess | Interactive app, not an API | VigiBase extract via UMC agreement (T4) |
| MHRA Yellow Card iDAPs | Interactive/PDF | Link-out |
| MedDRA hierarchy (SOC/HLT/SMQ) | Licence | FAERS PT strings as text until licensed (T4) |

## Build notes
- openFDA `count=` on `.exact` fields is the backbone of every statistic; cap queries, cache 24 h.
- FAERS is US-centric. Say so on every answer.
