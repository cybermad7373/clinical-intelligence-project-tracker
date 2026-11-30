# s12 · Analytics and real-world evidence

**What it is:** aggregate analytics on data the customer controls (OMOP CDM, claims, EHR extracts) plus our own snapshots (AACT, literature index).
**Who uses it:** Clinical Data Scientist (P8), HEOR (P3), Feasibility (P1).
**Business questions:** "Incidence of X in our data?" · "Treatment pathways after first-line?" · "Kaplan-Meier for this cohort?"
**Wave:** 5 for customer data; Wave 3 for snapshot analytics.

## Sources
| Source | Tier |
|---|---|
| Customer OMOP CDM (SQL / OHDSI WebAPI) | T5 |
| Licensed claims / EHR datasets | T4/T5 |
| Platform snapshots: AACT, publication index | Internal (built in s01/s02) |

## Tools to build
Now (on snapshots): `trial_landscape_analytics`, `publication_trend_analytics`.
Customer-gated: `get_cohort_summary`, `get_incidence_prevalence`, `get_treatment_pathways`, `kaplan_meier_survival`, `hazard_ratio_estimate`, `cohort_comparison`, `small_cell_suppression` (always on).

## Rule
Aggregate-only by default. Small cells (< 11, configurable) are suppressed before anything leaves the server.
