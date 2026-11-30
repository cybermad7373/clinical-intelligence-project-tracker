# 05 · Business value: who gets what

## 1. Servers in plain words

| Server | In one sentence | Main users |
|---|---|---|
| s01 Trials | "Every relevant trial, compared and benchmarked" | Feasibility, Protocol, Medical Affairs, Clin Ops |
| s02 Literature | "Every relevant paper, deduplicated, with citations and full text where legal" | Reviewers, Medical Affairs, Scientists |
| s03 Guidelines | "What guidelines and HTA bodies recommend, and on what evidence" | Protocol, HEOR, Medical Affairs |
| s04 Drugs | "One identity for every drug, with its label, history and approvals" | Medical Affairs, Regulatory, PV |
| s05 Safety | "What is being reported, recalled or communicated about a product" | PV, Regulatory |
| s06 Regulatory | "Which rules and guidance apply, and what changed" | Regulatory, Protocol |
| s07 Biology | "Is this target worth pursuing, and who else is on it?" | Translational, Medical Affairs |
| s08 Terminology | "Same thing, same code, everywhere" | Data Scientists (and every other server) |
| s09 Interop | "How many matching patients do we actually have?" | Data Scientists, Feasibility |
| s10 Documents | "Ask our own protocols and reports, with page citations" | Everyone inside a project |
| s11 Clin Ops | "Where is my study, and what needs action?" | Clin Ops |
| s12 RWE | "What does real-world data say?" | HEOR, Data Scientists |
| s13 Public health | "Where is the disease, and can the health system run a trial?" | Feasibility, Medical Affairs |
| s14 Providers | "Who should run this study, and are they clean?" | Feasibility, Medical Affairs |
| s15 Datasets | "Which public datasets can validate our hypothesis?" | Translational, Data Scientists |
| s16 Actions | "Send it, schedule it, assign it, with approval" | Everyone |

## 2. Flagship journeys: can we deliver them?

| # | Journey (BRD §8) | Servers | Deliverable now? | Gap |
|---|---|---|---|---|
| J1 | Trial landscape | s01, s08, s13 | ✅ Yes | CTRI-only trials need ICTRP |
| J2 | Recruitment intelligence | s01 (AACT) | ✅ Yes (needs AACT account) | — |
| J3 | Evidence synthesis | s02, s03, s08 | ✅ Yes | Guideline coverage partial |
| J4 | Protocol vs registry | s10, s01 | ✅ Yes | — |
| J5 | Label diff | s04 | ✅ US yes; EU via EPAR documents | — |
| J6 | Safety monitoring | s05, s04 | ✅ US-led | No EU spontaneous data |
| J7 | Feasibility overlay | s01, s13, s14 | ✅ Yes | Burden via WHO/OWID, not GBD |
| J8 | Target research | s07, s04, s01 | ✅ Yes | — |
| J9 | Competitive intelligence | s01, s04, s06, s02 | ✅ Yes | — |
| J10 | Protocol design benchmark | s01, s10, s08 (CDISC) | ✅ Yes (CDISC key) | — |
| J11 | Operational action | s16, s11 | ⏳ Customer-gated | Needs a pilot customer |
| J12 | Monitoring | all read servers | ✅ Yes | — |
| J13 | Conceptual | LLM only | ✅ Yes | — |

**11 of 13 journeys are deliverable with public sources and free keys.**

## 3. Value by persona

| Persona | Pain today | What CIP does | Measured by (BRD §11) |
|---|---|---|---|
| P1 Feasibility Director | Spreadsheets from 5 sites, no benchmark | Country ranking, enrolment benchmark, saturation, investigator shortlist | Time to feasibility brief −60 % |
| P2 Protocol Author | Restrictive criteria found after screen failures | Endpoint and eligibility benchmark vs precedent; registry-protocol conflicts | Fewer amendments |
| P3 Reviewer / HEOR | Manual dedup and screening | Federated search, dedup, PICO tables, meta-analysis | Hours per review |
| P4 Medical Affairs | Tracking competitors across sites | Competitive landscape, readout calendar, KOL map, publication monitor | Coverage, alert latency |
| P5 PV / Regulatory | Checking FDA/EMA/MHRA pages by hand | Safety digests, recalls, label change alerts, guidance tracking | Time to detect change |
| P6 Translational | Expert-only entity resolution | Target dossier, genetic evidence, validation datasets | Time to target dossier |
| P7 Clin Ops | Status in 4 systems | One status view, actions with approval (customer-gated) | Time to action |
| P8 Data Scientist | Code mapping by hand | Crosswalks, value sets, criteria-to-codes, cohort counts | Mapping time |
| P9 Investigator | Search fatigue | Evidence lookup, trial finder | CSAT |
| P10 Admin | No audit | Registry, licence flags, audit trail | Audit coverage 100 % |

## 4. Package mapping (BRD §12)

| Package | Servers |
|---|---|
| CIP Research | s01, s02, s03, s04, s07, s08, s13, s15 |
| CIP Clinical Operations | Research + s10, s11, s14 |
| CIP Medical & Safety | Research + s05, s06 (+ MedDRA licence) |
| CIP Enterprise | All 16 + s09, s12, s16 |
