# CLINICAL INTELLIGENCE PLATFORM (CIP)

## Master Business Requirements & End-to-End Technical Architecture

| | |
|---|---|
| **Document** | Flagship Product Definition, Experience Design, System Architecture, Integration Catalogue and Delivery Blueprint |
| **Product** | Clinical Intelligence Platform — a clinical and life-sciences intelligence operating layer |
| **Architecture** | Three repositories: `clinical-intelligence-frontend` · `clinical-intelligence-backend` · `clinical-intelligence-mcp` |
| **Audience** | Executive sponsors, clinical domain owners, enterprise architects, engineering leads, security and compliance, product and UX |
| **Version** | 1.0 — Definitive Master Edition |

**Access legend used in all integration tables**

| Label | Meaning |
|---|---|
| **Open** | Public API, no credential required |
| **Key-opt** | Public API; a free key raises limits or is requested for identification |
| **Key-req** | Free registration and API key required |
| **Licensed** | Commercial or national licence / contract required |
| **Customer** | Exists inside a customer environment; customer authorisation required |
| **Portal** | Public web portal or periodic data release; integrated through sanctioned export, bulk release or link-out |

**Tool class legend**

| Class | Name | Meaning |
|---|---|---|
| **P** | Primitive | One-to-one, source-faithful wrapper over an API endpoint |
| **C** | Composite | Multi-call workflow across endpoints or sources, returns one normalised object |
| **D** | Derived | Deterministic analytics computed in code from retrieved fields (rates, scores, statistics, diffs) |
| **A** | Action | Write operation; only executes after a human approval token |

---

## TABLE OF CONTENTS

**PART I — BUSINESS**
1. Executive Summary and Product Positioning
2. Business Context, Vision and Value
3. Users, Personas and Stakeholders
4. Interaction Scopes and Flagship Journeys
5. Master Capability Map
6. Functional Requirements
7. Non-Functional Requirements

**PART II — EXPERIENCE**
8. UX Architecture and Design System
9. Workspaces, Studios and Canvases
10. Playbooks (Guided Analytical Workflows)

**PART III — SYSTEM DESIGN**
11. System Context and Container Architecture
12. Three-Repository Design and Contracts
13. Backend and Orchestration Engine
14. Guardrail System
15. LLM Layer and Credential Architecture
16. RAG and Clinical Document Intelligence
17. MCP Platform Standard

**PART IV — INTEGRATION FABRIC (A–Z)**
18. Integration Registry
19. Domain 1 — Trial Registry
20. Domain 2 — Literature and Scholarly Graph
21. Domain 3 — Evidence and Guidelines
22. Domain 4 — Drug, Biologic and Chemistry Knowledge
23. Domain 5 — Safety and Pharmacovigilance
24. Domain 6 — Regulatory Intelligence
25. Domain 7 — Disease, Gene, Protein and Biomarker
26. Domain 8 — Terminology and Coding
27. Domain 9 — Health Data Interoperability
28. Domain 10 — Document and Knowledge
29. Domain 11 — Clinical Operations
30. Domain 12 — Analytics and Real-World Evidence
31. Domain 13 — Public Health and Epidemiology
32. Domain 14 — Provider, Investigator and Organisation
33. Domain 15 — Scientific Datasets and Imaging
34. Domain 16 — Productivity and Collaboration
35. Deterministic Calculator Library
36. Cross-Domain Intelligence Tools (Orchestrated Analytics)
37. Complete Tool Index

**PART V — DATA**
38. Data Architecture and Schema
39. Backend API Catalogue and Streaming Protocol

**PART VI — TRUST, SAFETY AND OPERATIONS**
40. Security, Privacy and Compliance
41. Clinical Safety and Regulatory Boundaries
42. Scalability and Reliability
43. Observability
44. Evaluation and Quality Assurance
45. DevOps and Deployment

**PART VII — GROWTH**
46. Extensibility Playbook
47. Commercial Model and Packaging
48. Competitive Positioning
49. Delivery Roadmap and Dependency Matrix
50. Risk Register
51. Acceptance Criteria
52. KPIs and Success Metrics
53. Cost Model Framework
54. Glossary

**APPENDICES**
A. Credential and Access Matrix
B. Base URL Master List
C. Example End-to-End Scenarios
D. Standards and Terminologies Reference

---

# PART I — BUSINESS

## 1. EXECUTIVE SUMMARY AND PRODUCT POSITIONING

The **Clinical Intelligence Platform (CIP)** is a governed, evidence-first intelligence workspace for clinical research and life sciences. A user asks a question, opens an entity, or launches a guided workflow; the platform verifies permissions, selects the right combination of **LLM reasoning, document retrieval (RAG), structured source retrieval (MCP tools) and deterministic analytics**, reconciles conflicts between sources, and returns a **cited, traceable, audit-ready result** — as text, tables, maps, charts, diffs or exportable reports.

CIP is a place to work with everything that is knowable about clinical trials and the clinical-science ecosystem around them — registries, publications, drug labels, safety data, regulatory documents, biology, terminologies, epidemiology, investigators and sites, imaging and omics datasets, internal protocols, and (where authorised) enterprise clinical systems. It is not a chatbot wrapped around a single database.

### 1.1 What makes it flagship

| Differentiator | What it means in practice |
|---|---|
| **One intelligence surface** | A single workspace answers conceptual, document-grounded, single-source, multi-source and hybrid questions without the user choosing databases or tools |
| **Primitive → Composite → Derived tools** | Raw API data is only the foundation. Over it sit derived tools — recruitment rate, site saturation, eligibility restrictiveness, enrolment forecast, results-reporting lag, disproportionality statistics, label diffs, meta-analysis, attrition funnels — each computed deterministically and badged as derived |
| **Evidence-locked answers** | Every factual statement carries a citation to a source record, page, section or table; unsupported statements are labelled as model synthesis or removed |
| **Deterministic numbers** | The LLM never performs clinical arithmetic. Every rate, ratio, interval and statistic is produced by tested code with documented formulae |
| **Document and registry fusion** | Internal protocols are compared with public registry records, publications and labels in a single answer with page-level citations |
| **Generative workspace** | Responses stream structured artifacts — trial matrices, geographic maps, eligibility diffs, PRISMA flows, forest plots, label redlines — that can be pinned, edited and exported |
| **Playbooks** | Pre-built analytical workflows (feasibility brief, competitive landscape, systematic-review kit, label surveillance, target dossier) that chain dozens of tools into one guided run |
| **Governed by design** | Tenant isolation, project ACLs enforced before retrieval, source-licence enforcement, human approval for every write, append-only audit, prompt-injection isolation |
| **Plug-in extensibility** | A new data source or domain is a manifest plus an adapter; the orchestrator, policy gate and UI discover it automatically |

### 1.2 Ten architectural commitments

| # | Commitment |
|---|---|
| 1 | **Three repositories**: Frontend, Backend, MCP Servers — one platform, strict contracts |
| 2 | **One LLM provider and one primary key**, held only by the backend. MCP servers never carry or call an LLM |
| 3 | **The LLM proposes; the backend disposes.** No tool executes without backend policy validation |
| 4 | **Hybrid retrieval**: structured APIs for authoritative records, dense + lexical retrieval for documents, never vector-only |
| 5 | **Deterministic computation** for every clinical number |
| 6 | **Provenance on every claim**: source, record ID, URL, retrieved-at, source-updated-at, licence |
| 7 | **Human approval** before any write to an external or enterprise system |
| 8 | **Tenant isolation** enforced server-side at every layer, including retrieval |
| 9 | **Everything is a plug-in**: manifests are the single source of truth for tools |
| 10 | **Modular monolith first**; extract services only where scale, isolation or ownership demand |

### 1.3 Originating design questions — answered

| Question | Answer |
|---|---|
| Can one LLM API key power many MCP integrations? | Yes. MCP is an integration protocol between the backend host and tool servers, not a model runtime. The LLM lives in the backend orchestrator; servers receive typed tool calls and return typed results. One key does **not** grant access to third-party data — each source has its own credential class (§15.3) |
| Which public clinical APIs exist and what credentials do they need? | Full A–Z inventory with base URLs, endpoints, limits and access class in Part IV and Appendix A–B |
| How do the three repositories cooperate? | Frontend is experience only. Backend is identity, policy, orchestration, LLM, RAG and audit. MCP is the integration layer. Frontend talks only to backend; backend talks to MCP via versioned tool schemas (§12) |

### 1.4 Positioning boundary

CIP is **research and information intelligence**. It does not diagnose, prescribe, triage, monitor patients in real time, interpret diagnostic images, or act as a system of record for regulated data. It integrates with EHR, CTMS, EDC, eTMF, QMS and pharmacovigilance systems as an intelligence overlay. Every write to an external system is human-approved and audited (§41).

---

## 2. BUSINESS CONTEXT, VISION AND VALUE

### 2.1 Problem

Clinical and life-sciences knowledge is fragmented across five planes:

| Plane | Examples | Pain |
|---|---|---|
| Registries | ClinicalTrials.gov, EU CTIS, ISRCTN, WHO ICTRP, national registries | Repeated manual queries, no cross-registry dedup, no analytics on top |
| Scholarly ecosystem | PubMed, PMC, Europe PMC, Crossref, OpenAlex, Semantic Scholar | Deduplication, citation chasing, screening and extraction are manual |
| Drug and regulatory | openFDA, DailyMed, RxNorm, EMA, Health Canada | Labels, versions, safety data and identifiers live in separate silos |
| Biomedical knowledge | MONDO, HPO, UniProt, Ensembl, Open Targets, ChEMBL | Entity resolution across gene, disease, phenotype and compound is expert-only |
| Enterprise estate | Protocols, SAPs, CSRs, CTMS, EDC, eTMF, FHIR, OMOP | Internal knowledge is invisible to external research and the reverse |

Professionals repeat the same query in many systems, export and reconcile by hand, lose provenance, miss updates, and hand-build feasibility numbers in spreadsheets.

### 2.2 Vision

> **Any clinical-intelligence question — one workspace, every permitted source, every claim cited, every number reproducible.**

### 2.3 Value by persona

| Persona | Before | With CIP |
|---|---|---|
| Clinical researcher | 5–8 portals, manual spreadsheets | One question → landscape report with citations |
| Medical affairs | Daily alert emails, manual triage | Monitored, deduplicated, summarised evidence digests |
| CRO feasibility analyst | Registry exports + Excel + judgement | Recruitment benchmarks, site saturation, competing-trial overlays, epidemiology context |
| Regulatory / drug safety | Portal watching | Label-diff alerts, recall tracking, descriptive adverse-event summaries with safeguards |
| HEOR / HTA | Manual evidence tables | PICO extraction into GRADE-ready tables, pooled estimates, PRISMA tracking |
| Translational scientist | Hand-mapping IDs between databases | Target dossiers with genetic evidence, tractability, safety liabilities, competitive crowding |
| Protocol author | Guessing at achievable criteria | Eligibility restrictiveness scoring, endpoint benchmarks, amendment-risk flags |
| Clinical data scientist | Hand-built vocabulary mapping | Crosswalks, value sets, governed cohort exploration |

### 2.4 Product principles

1. One coherent workspace; one orchestration layer; many domain integrations.
2. Evidence and provenance outrank speed and engagement.
3. Structured sources for authoritative records; RAG for documents; both for most real questions.
4. Honest interface: missing is shown as missing, conflicts are shown as conflicts, estimates look like estimates.
5. Scope is context; authorisation is always decided server-side.
6. Every consequential action is explicit, approved and auditable.
7. Source terms (rate limits, caching, redistribution, attribution) are enforced by the platform, not by convention.
8. Extensible by manifest; no re-architecture to add sources.
9. Clinical safety boundaries are architectural, not cosmetic.
10. Clean, professional, dense-data design that experts trust.

---

## 3. USERS, PERSONAS AND STAKEHOLDERS

### 3.1 Personas

| ID | Persona | Objectives | Signature capabilities | Typical scope |
|---|---|---|---|---|
| P1 | **Feasibility Director** (sponsor / CRO) | Choose countries and sites, avoid saturation, predict enrolment | Recruitment rate, site saturation, enrolment forecast, epidemiology-to-trial equity, investigator dossier, geo map | Focused / Project |
| P2 | **Protocol Author / Medical Director** | Achievable criteria, accepted endpoints, defensible comparators | Eligibility restrictiveness, endpoint benchmark, comparator-vs-guideline check, amendment risk | Hybrid |
| P3 | **Systematic Reviewer / HEOR Scientist** | PRISMA-grade review, PICO, effect sizes | Multi-database search, dedup, screening support, PICO extraction, pooled effects, citation graph | Open / Project |
| P4 | **Medical Affairs Scientist** | Track evidence, competitors, KOLs | Publication monitoring, trial-to-publication linkage, KOL scoring, sponsor portfolio, label diffs | Open / Focused |
| P5 | **Pharmacovigilance / Regulatory Associate** | Monitor labels, recalls, safety signals | Safety monitor, label redline, descriptive disproportionality with disclaimers | Focused |
| P6 | **Translational / Biomarker Scientist** | Targets, tractability, validation cohorts | Target dossier, white-space index, on-target toxicity profile, cohort finder | Open / Focused |
| P7 | **Clinical Operations Manager** | Status, documents, tasks | Document Q&A, amendment drift, TMF completeness, approval-gated tasks | Project |
| P8 | **Clinical Data Scientist** | Vocabularies, cohorts, RWE | Crosswalks, value sets, attrition funnel, cohort characterisation | Project |
| P9 | **Clinician / Academic Investigator** | Evidence lookup, trial finding | Trial explorer, literature workspace, drug profile, guideline compare | Open / Focused |
| P10 | **Administrator / Compliance** | Governance | Integration registry, approval queue, audit explorer, budgets, model/prompt versions | Admin |

### 3.2 Enterprise stakeholders

Business sponsor · clinical domain owner · research domain owner · qualified medical reviewers (mandatory for evaluation gates) · data protection officer · CISO and security team · IT infrastructure · data governance owner · source and licence owner · clinical informatics · system administrator · programme manager · end users.

---

## 4. INTERACTION SCOPES AND FLAGSHIP JOURNEYS

### 4.1 Scopes

| Scope | Purpose | Example |
|---|---|---|
| **Open** | Broad discovery across all permitted public and licensed sources | "What are the latest developments in Alzheimer's disease-modifying therapies?" |
| **Focused** | Constrained to one domain pack or source family | "Phase 3 recruiting trials for NSCLC in India — compare designs" |
| **Project** | A tenant-isolated project: its documents, cohorts, saved artifacts and authorised integrations | "Compare eligibility across the three protocols in this project" |

Scope changes search context only. It never grants permission; the backend decides authorisation independently on every request and every tool call.

### 4.2 Flagship journeys

| # | Journey | Canonical question | Route | Servers invoked | Output |
|---|---|---|---|---|---|
| J1 | Trial landscape | "Phase 3 recruiting trials for NASH in India — compare designs" | Multi-MCP | trial-registry, terminology | Comparison matrix, geo map |
| J2 | Recruitment intelligence | "Is 300 patients in 18 months realistic for this indication?" | Derived analytics | trial-registry, public-health | Benchmark with percentiles, caveats |
| J3 | Evidence synthesis | "Summarise RCT evidence for SGLT2 inhibitors in HFpEF since 2021" | Multi-MCP + RAG | literature, evidence-guidelines | PICO table, PRISMA counts, forest plot |
| J4 | Protocol vs registry | "Compare PROTO-204 eligibility with its registered record" | Hybrid RAG + MCP | document-knowledge, trial-registry, terminology | Criteria diff with page citations |
| J5 | Label intelligence | "Diff the boxed warnings of these two TKIs" | Multi-MCP | drug-knowledge, terminology | Section redline with version dates |
| J6 | Safety monitoring | "What changed this quarter for drug X — recalls, reports, label edits?" | Multi-MCP | safety, drug-knowledge | Quarterly safety digest with disclaimers |
| J7 | Feasibility overlay | "Where in Europe are competing migraine trials recruiting vs disease burden?" | Multi-MCP | trial-registry, public-health, provider-organisation | Geo overlay, opportunity index |
| J8 | Target research | "Which targets have genetic evidence for lupus and who is already in the clinic?" | Multi-MCP | disease-biomarker, trial-registry, literature | Target–disease evidence matrix, white space |
| J9 | Competitive intelligence | "Map competitor pipelines and expected readouts in HER2-low breast cancer" | Multi-MCP + derived | trial-registry, literature, drug-knowledge | Readout horizon, sponsor portfolio |
| J10 | Protocol design benchmark | "Benchmark my primary endpoint and eligibility against precedent" | Hybrid + derived | document-knowledge, trial-registry, evidence-guidelines | Endpoint benchmark, restrictiveness score |
| J11 | Operational action | "Create a review task for the site activation document" | Action (approval-gated) | clinical-operations, productivity | Confirmed task ID, audit record |
| J12 | Monitoring | "Alert me when a competing trial changes status or this label changes" | Subscription | trial-registry, drug-knowledge | Digest and alerts |
| J13 | Conceptual | "Explain single-ascending-dose design" | Direct LLM | none | Educational answer, labelled |

---

## 5. MASTER CAPABILITY MAP

Capability → Sources → MCP server → Tool classes → UI surface.

| Capability cluster | Primary sources | MCP server | Classes | UI surface |
|---|---|---|---|---|
| Trial search and retrieval | ClinicalTrials.gov, AACT, ISRCTN, EU CTR/CTIS, WHO ICTRP, national registries | trial-registry | P, C | Trial Explorer |
| Trial analytics (recruitment, forecasting, compliance, portfolios, attrition) | ClinicalTrials.gov + AACT snapshot | trial-registry | D | Trial Analytics Studio |
| Literature search, full text, citations | PubMed, PMC, Europe PMC, Crossref, OpenAlex, Semantic Scholar, Unpaywall, CORE, iCite, PubTator | literature | P, C, D | Literature Workspace |
| Systematic review and meta-analysis | Above + methodology engine | literature, evidence-guidelines | C, D | Review Studio |
| Guidelines and HTA | NICE, WHO, AHRQ, USPSTF, G-I-N, SIGN, Cochrane | evidence-guidelines | P, C, D | Guidelines Explorer |
| Drug identity, labels, approvals, chemistry | DailyMed, openFDA, RxNorm, PubChem, ChEMBL, GSRS, DPD, EMA, Orange/Purple Book, DrugCentral | drug-knowledge | P, C, D | Drug Profile 360° |
| Safety and pharmacovigilance | openFDA events/enforcement, device events, FDA safety communications, EudraVigilance public views | safety-pharmacovigilance | P, D | Safety Monitor |
| Regulatory intelligence | FDA, EMA, ICH, MHRA, TGA, Health Canada, PMDA | regulatory-intelligence | P, C, D | Regulatory Hub |
| Disease, gene, protein, biomarker | MONDO, DO, HPO, Monarch, Orphanet, NCBI Gene, ClinVar, UniProt, Ensembl, Reactome, Open Targets, GWAS Catalog, GTEx, gnomAD, ClinPGx | disease-biomarker | P, C, D | Biology Workbench |
| Terminology | UMLS, ICD-11, LOINC, SNOMED CT, RxNorm, MeSH, NCIt, CDISC Library, UCUM, OHDSI vocabularies, NLM Clinical Tables | terminology | P, C, D | Terminology Studio (inline everywhere) |
| Interoperability | FHIR R4, SMART, DICOMweb, OMOP/OHDSI WebAPI | interoperability | P, C, D, A | Project-scope, authorised |
| Document intelligence | Object storage, enterprise DMS | document-knowledge | P, C, D | Document Library + Viewer |
| Clinical operations | CTMS, EDC, eTMF, IRT, QMS (Veeva Vault, Medidata, others) | clinical-operations | P, D, A | Operations Console |
| RWE analytics | OMOP CDM, authorised claims/EHR | analytics-rwe | P, D | RWE Studio |
| Public health | WHO GHO, World Bank, CDC, ECDC, Eurostat, OECD | public-health | P, C, D | Epidemiology Context |
| Providers, investigators, sites | NPPES, CMS data, Open Payments, ORCID, ROR, NIH RePORTER | provider-organisation | P, C, D | Site & Investigator Intelligence |
| Scientific datasets | GEO, SRA, ENA, BioStudies, Expression Atlas, PRIDE, TCIA, IDC, GDC, cBioPortal | scientific-datasets | P, C, D | Dataset Finder |
| Collaboration | Email, calendar, tasks, chat, export | productivity | A | Workspace / Reports |

---

## 6. FUNCTIONAL REQUIREMENTS

### 6.1 Business requirements

| ID | Requirement | Priority |
|---|---|---|
| BR-01 | A single conversational and visual workspace answers direct, document-grounded, single-source, multi-source and hybrid questions without users selecting tools | Must |
| BR-02 | Open, Focused and Project scopes; scope never bypasses authorisation | Must |
| BR-03 | Derived analytics (recruitment rate, saturation, restrictiveness, forecasting, disproportionality, pooled effects) computed deterministically from source data | Must |
| BR-04 | 100 % citation grounding of factual statements with source, ID, URL, dates and excerpt/page | Must |
| BR-05 | Detect and display conflicts between sources; display missing fields explicitly | Must |
| BR-06 | Human approval and audit for every write action | Must |
| BR-07 | Machine-enforced source licence, rate-limit, caching and attribution policy | Must |
| BR-08 | New sources and domains added without orchestrator or UX redesign | Must |
| BR-09 | Enterprise deployment models: shared SaaS, dedicated, private VPC, on-premises | Should |
| BR-10 | Packaged offerings across research, operations, medical affairs and enterprise | Should |

### 6.2 Functional requirement groups

| ID | Group | Key requirements | Priority | Wave |
|---|---|---|---|---|
| FR-G1 | Conversational workspace | Streaming, staged progress, clarification, follow-ups, scope selector, history, citation chips, plan preview | Must | 1 |
| FR-G2 | Identity, tenancy, projects | OIDC SSO, MFA, RBAC + ABAC, tenant isolation, project workspaces, membership | Must | 1 |
| FR-G3 | Governance and administration | Integration registry, licence flags, budgets, approval queue, audit explorer, model/prompt versions | Must | 1–5 |
| FR-G4 | Document intelligence | PDF, DOCX, XLSX, PPTX, CSV, HTML, scans; OCR; layout parsing; tables and figures; section classification; version diff | Must | 2 |
| FR-G5 | Project RAG | ACL-filtered hybrid retrieval, rerank, page/section citations, citation validation | Must | 2 |
| FR-G6 | Trial intelligence | Search, retrieve, compare, eligibility, locations, history, cross-registry resolution, monitoring | Must | 3 |
| FR-G7 | Literature intelligence | Federated search, dedup, DOI, full text where permitted, related papers, citation graph, evidence tables | Must | 3 |
| FR-G8 | Drug and label intelligence | Identity resolution, label lookup and diff, approvals, recalls, chemistry | Must | 3 |
| FR-G9 | Terminology services | Concept search, mapping, synonym expansion, value sets, units | Must | 3 |
| FR-G10 | Multi-source orchestration | Six routes, multi-MCP plans, hybrid RAG + MCP, conflict disclosure | Must | 3 |
| FR-G11 | Deterministic analytics | Recruitment, saturation, restrictiveness, forecast, compliance, PRR/ROR, meta-analysis, attrition | Must | 3–4 |
| FR-G12 | Disease, target, biomarker | Ontologies, associations, tractability, pathways | Should | 4 |
| FR-G13 | Guidelines and evidence synthesis | Guideline compare, PICO, PRISMA, GRADE-ready tables | Should | 4 |
| FR-G14 | Safety and regulatory | Safety digests, recalls, label monitors, guidance search | Should | 4 |
| FR-G15 | Public health and epidemiology | Indicators, burden, comparison, opportunity index | Should | 4 |
| FR-G16 | Alerts and monitoring | Saved searches, change detection, digests | Should | 4 |
| FR-G17 | Reports and export | Editor, templates, PDF / DOCX / XLSX / PPTX with preserved citations | Should | 4 |
| FR-G18 | Playbooks | Guided multi-tool workflows (§10) | Should | 4 |
| FR-G19 | Interoperability | FHIR/SMART, DICOMweb metadata, OMOP | Could (customer-gated) | 5 |
| FR-G20 | Clinical operations and RWE | CTMS / eTMF / EDC reads, RWE cohorts, approved writes | Could (customer-gated) | 5 |
| FR-G21 | Productivity actions | Email draft, task, calendar, notification — approval-gated | Could | 5 |

### 6.3 Cross-cutting requirements

Provenance on every external record · explicit "Not reported" for missing fields · conflict disclosure · graceful source-outage degradation with partial results · audit event for every retrieval and action · non-removable pharmacovigilance disclaimers · integration-health views for administrators · cost and token metering per tenant.

---

## 7. NON-FUNCTIONAL REQUIREMENTS

| Category | Requirement | Target |
|---|---|---|
| Latency — direct route | Time to first streamed token | ≤ 1.5 s p95 |
| Latency — single MCP / RAG | First synthesised output | ≤ 6 s p95 |
| Latency — multi-source synthesis | Full result, staged progress streamed | ≤ 20 s p95 |
| Latency — derived analytics on cached snapshot | Computation | ≤ 3 s p95 |
| Ingestion | 50-page PDF indexed | ≤ 3 min p95, asynchronous |
| Availability | Platform excluding upstream sources | 99.9 % monthly (99.95 % enterprise tier) |
| Degradation | Source down | Partial results + explicit notice, never silent omission |
| Concurrency | SSE sessions | 1,000 per region, horizontally scalable |
| Citation precision | Citation key ↔ evidence span | ≥ 99 % |
| Numeric fidelity | Derived metrics vs reference implementation | 100 % |
| Security | Transport and rest | TLS 1.2+ ; AES-256 ; per-tenant KMS keys on dedicated tiers |
| Secrets | Storage | Vault-backed; none in repos, bundles, logs, telemetry |
| Audit | Coverage | 100 % of tool executions, writes, admin changes; append-only |
| Reproducibility | Per answer | Model, prompt, plan, retrieval set, tool versions and timestamps persisted |
| Accessibility | UI | WCAG 2.2 AA |
| Portability | Deployment | Containers + IaC; SaaS, private VPC, on-premises; region pinning |
| Retention | Deletion | Cascading across originals, chunks, indexes, caches, derived artifacts, backups |
| Maintainability | Contracts | Versioned OpenAPI 3.1 and MCP JSON Schemas; breaking change fails CI |
| Internationalisation | UI | Locale-aware dates, numbers, units; English first, i18n framework from day one |
| Disaster recovery | Regional failure | RPO 15 min, RTO 2 h |

---

# PART II — EXPERIENCE

## 8. UX ARCHITECTURE AND DESIGN SYSTEM

### 8.1 Design principles

| Principle | Expression in the product |
|---|---|
| **Evidence-first** | Every factual claim has an inline citation chip; the evidence rail is a first-class surface, not a tooltip |
| **Progressive disclosure** | Four depths, one click apart: answer → structured table → full record → raw source payload |
| **Honest UI** | Missing fields render as **Not reported** with an explanation; conflicts are flagged; estimates have a dashed treatment and a **Derived** badge; AI synthesis is typographically separated from source-verbatim text |
| **Scope always visible** | Open / Focused / Project selector pinned in the header with active authorisation context beneath it |
| **Calm clinical aesthetic** | Deep slate neutrals, a single clinical accent, restrained status colours, tabular numerals, dense-data typography |
| **Real progress** | Staged progress reflects real backend events (Understand → Plan → Retrieve → Verify → Write), never decorative animation |
| **Plan before action** | For multi-source or action requests the user can preview the plan and pin or exclude sources before execution |
| **Every answer is an artifact seed** | One click saves any response as a report, table, board or monitor |
| **Zero dead ends** | Empty or partial results offer decomposition suggestions ("No Phase 3 in India — broaden to Asia? include Phase 2/3?") |
| **Expert speed** | Command palette, keyboard shortcuts, @entity mentions, /slash commands, saved views |

### 8.2 Design system

| Element | Specification |
|---|---|
| Typography | Inter (UI) and a monospaced companion for IDs, codes and formulae; tabular numerals for all numeric columns |
| Colour | Neutral slate scale; one accent (clinical teal-blue); semantic colours reserved for **success / caution / critical / info**; categorical palette for charts validated for colour-vision deficiency; full light and dark themes |
| Density | Three user-selectable densities (comfortable, standard, compact) for tables and cards |
| Components | Accessible primitives (Radix-based) + custom clinical components (§8.5) |
| Charts | Consistent axes, tabular labels, direct labelling, accessible alternatives (data table toggle) |
| Motion | Minimal; respects reduced-motion preference |
| Accessibility | WCAG 2.2 AA; full keyboard navigation; screen-reader landmarks; focus-visible; contrast-checked tokens |
| Badges | **Derived**, **Estimate**, **AI synthesis**, **Source verbatim**, **Conflict**, **Stale**, **Licensed**, **Approval required** |

### 8.3 Application shell

```
+----------------------------------------------------------------------------------------------------------+
| Tenant ▾ | Project ▾ | Scope: [Open] [Focused] [Project]  | ⌘K Command / Entity search | Alerts (3) | User ▾|
+------------------+---------------------------------------------------+-----------------------------------+
| LEFT NAVIGATION  | CENTER STAGE                                      | RIGHT RAIL                        |
|                  |                                                   | [Canvas] [Evidence] [Conflicts]   |
| Command Center   | Assistant thread, structured blocks, canvases     | [Derived] [Export]                |
| Assistant        |                                                   |                                   |
| Projects         | Stage bar: Understand > Plan > Retrieve >         | Citations, provenance inspector,  |
| ---------------- | Verify > Write                                    | source metadata, dates, licence   |
| EXPLORERS        |                                                   | notes, conflicting records,       |
| Trials & Sites   | Plan preview with pin/exclude sources             | derivation method and inputs      |
| Literature       |                                                   |                                   |
| Evidence & PICO  | Prompt bar: @entity  /command  attach  scope     | PDF / SPL split viewer on click   |
| Drugs & Labels   |                                                   |                                   |
| Targets & Genes  |                                                   |                                   |
| Guidelines       |                                                   |                                   |
| Terminology      |                                                   |                                   |
| Documents        |                                                   |                                   |
| Epidemiology     |                                                   |                                   |
| Datasets         |                                                   |                                   |
| ---------------- |                                                   |                                   |
| STUDIOS          |                                                   |                                   |
| Trial Analytics  |                                                   |                                   |
| Feasibility      |                                                   |                                   |
| Review Studio    |                                                   |                                   |
| Safety Monitor   |                                                   |                                   |
| RWE Studio       |                                                   |                                   |
| Playbooks        |                                                   |                                   |
| ---------------- |                                                   |                                   |
| WORKSPACE        |                                                   |                                   |
| Saved & Boards   |                                                   |                                   |
| Monitors/Alerts  |                                                   |                                   |
| Reports          |                                                   |                                   |
| ---------------- |                                                   |                                   |
| GOVERNANCE       |                                                   |                                   |
| Integrations     |                                                   |                                   |
| Approvals        |                                                   |                                   |
| Audit            |                                                   |                                   |
| Admin            |                                                   |                                   |
+------------------+---------------------------------------------------+-----------------------------------+
```

### 8.4 Route map

```
/login   /auth/callback
/app/dashboard
/app/assistant                                    conversational home
/app/projects  /app/projects/:id                  knowledge, members, integrations, audit
/app/trials  /app/trials/:nctId  /app/trials/compare
/app/trials/analytics                              Trial Analytics Studio
/app/feasibility  /app/feasibility/:id             Feasibility Studio
/app/literature  /app/literature/:id               work detail
/app/literature/review/:id                         Review Studio (PRISMA, screening, extraction)
/app/evidence  /app/evidence/boards/:id
/app/drugs  /app/drugs/:id  /app/drugs/compare     Drug Profile 360°
/app/safety  /app/safety/digests/:id               Safety Monitor
/app/regulatory                                    guidance, approvals, authority notices
/app/diseases/:id  /app/targets/:id  /app/biomarkers/:id
/app/guidelines  /app/guidelines/:id
/app/terminology                                   search, crosswalk, value sets, units
/app/documents  /app/documents/:id                 viewer with page-cited Q&A
/app/analytics/rwe                                 RWE Studio (authorised)
/app/epidemiology
/app/investigators  /app/sites
/app/datasets
/app/playbooks  /app/playbooks/:runId
/app/monitors  /app/alerts
/app/saved  /app/reports  /app/reports/:id/editor
/app/integrations  /app/approvals  /app/audit  /app/admin
```

### 8.5 Component catalogue

| Group | Components |
|---|---|
| Conversation | AssistantThread, StageProgressBar, StreamingAnswer, PlanPreview, PromptComposer (with @entity, /command, attachments), FollowUpChips, ClarificationCard |
| Evidence | CitationChip, EvidenceRail, SourceCard, ProvenanceInspector, ConflictBanner, FreshnessIndicator, LicenceNote |
| Honesty | DerivedBadge, EstimateBadge, ConfidenceIndicator, NotReportedCell, AiSynthesisBlock, SourceVerbatimBlock |
| Trials | TrialRecordCard, TrialCompareTable, CriteriaMatrix, EndpointTable, ArmsTimeline, StatusTimeline, SiteMap, RecruitmentGauge, EnrolmentCurve, ReadoutHorizonGantt, SponsorPortfolioMatrix |
| Literature | PublicationCard, EvidenceTable, PicoBuilder, PrismaFlowDiagram, ScreeningBoard, ForestPlot, FunnelPlot, CitationGraph, TrendSparkline |
| Drugs & safety | DrugProfile360, LabelDiffViewer, BoxedWarningTracker, SafetyDigestCard, SafetySignalHeatmap, RecallTimeline, StructureViewer, BioactivityTable |
| Biology | TargetDossier, AssociationMatrix, TractabilityRadar, TissueExpressionHeatmap, PathwayViewer, VariantTable |
| Terminology | TerminologyChip (code tooltip), CrosswalkTable, ValueSetBuilder, UnitConverter |
| Documents | DocumentViewer (bounding-box highlights), VersionDiffViewer, TableExplorer (SoA), SectionOutline, AmendmentImpactMatrix |
| Geography | GeoTrialMap, EpiChoropleth, SiteDensityLayer, OpportunityRanking |
| Operations | ApprovalGateModal, AuditTrailDrawer, IntegrationHealthGrid, BudgetMeter, MonitorManager |
| Output | ReportEditor, ExportMenu, BoardCanvas |

### 8.6 Interaction patterns

| Pattern | Behaviour |
|---|---|
| Streaming with stages | `stage` events drive the stage bar; `trace` events fill a collapsible execution timeline listing each tool, parameters, latency, cache status |
| @Entity mentions | Typing `@` resolves drugs, diseases, genes, trials, documents, investigators through terminology autocomplete; the chip carries canonical IDs |
| /Commands | `/trials`, `/compare`, `/forecast`, `/label-diff`, `/pico`, `/prisma`, `/monitor`, `/report`, `/playbook` |
| Plan preview | Multi-source or action requests show the planned tool DAG with estimated cost and time; user can pin or exclude sources |
| Approval gate | Write steps pause; modal shows exact payload, target system, reversibility; user confirms or rejects |
| Compare tray | Any record (trial, drug, paper, document) can be added to a tray; "Compare" opens the right matrix canvas |
| Pinning | Any canvas can be pinned to a Board; boards are shareable within project with comments |
| Provenance inspector | Click any citation chip to open source record, PDF page with bounding-box highlight, or SPL section |
| Conflict resolution | Conflicting values are shown side by side with source and date; user may pick a value of record, noted in audit |
| Saved views | Filters, columns, sorts and scopes saved per user or shared |
| Offline-safe | Partial results are kept on error; retry per failed source only |

### 8.7 Frontend state machine

```mermaid
stateDiagram-v2
    [*] --> idle
    idle --> submitting: send
    submitting --> understanding
    understanding --> planning
    planning --> plan_preview: multi-source or action
    plan_preview --> retrieving: confirm
    planning --> retrieving: auto
    retrieving --> approval_required: write step
    approval_required --> retrieving: confirm
    approval_required --> done: reject
    retrieving --> verifying
    verifying --> writing
    writing --> done
    retrieving --> partial: source failure
    partial --> verifying
    done --> idle
```

*Diagram not showing? [Open it as an image](diagrams/ARCHITECTURE-0.png).*

### 8.8 Frontend security posture

No credentials of any class in the bundle · tenant and project IDs are hints only · client state never authorises · strict CSP and Trusted Types · sanitised markdown and HTML · no PHI to analytics or error tracking · idle re-authentication · PKCE flow with refresh rotation · downloads via short-lived signed URLs.

---

## 9. WORKSPACES, STUDIOS AND CANVASES

Each studio is a purpose-built workspace with its own layout, controls and canvases. All are fed by the same tools and respect the same guardrails.

### 9.1 Command Center (dashboard)

Personalised landing: recent conversations, active monitors with change counts, approvals waiting, project activity, integration health, saved boards, suggested playbooks, cost meter. Role-aware (administrators see governance tiles).

### 9.2 Assistant

Conversation, plan preview, stage bar, execution trace, evidence rail, canvas rail. Every response carries follow-up chips (e.g., "add EU trials", "compute enrolment forecast", "export as report").

### 9.3 Trial Explorer and Trial Analytics Studio

| Screen | Contents |
|---|---|
| Trial search | Facets for condition, intervention, phase, status, sponsor class, country/state/city, study type, allocation, masking, enrolment range, dates, has-results, age group, sex, healthy volunteers; saved searches; export |
| Trial record | Tabs: Overview · Design & Arms · Outcomes · Eligibility (structured) · Locations (map) · Results · Documents · History · Linked publications · Related trials |
| Compare | Aligned matrix across design, arms, endpoints, criteria, sites; differences highlighted |
| Analytics Studio | Recruitment rate, enrolment benchmarks by percentile, forecast curves, site density, sponsor portfolio, readout horizon, termination analysis, endpoint taxonomy, design patterns, results-reporting compliance |

### 9.4 Feasibility Studio

A guided workspace for country and site selection: indication and protocol parameters in → ranked countries/regions with trial density, competing demand, epidemiology burden, infrastructure readiness, recruitment benchmark, regulatory notes, candidate investigators and sites. Output is a feasibility brief with every number traced.

### 9.4.1 Feasibility Studio layout

```
+---------------------------------------------------------------------------------------------+
| Inputs: Indication ▾  Phase ▾  Target N [300]  Window [18 mo]  Regions ▾  Exclusions ▾      |
+--------------------------------------+------------------------------------------------------+
| Ranked geographies                   | Geo canvas: trial sites (pins) + burden (choropleth) |
| 1 Spain      Opp 82  Sat 34  Bench…  | Layer toggles: competing trials / burden / readiness |
| 2 Poland     Opp 78  Sat 41  Bench…  |                                                      |
| 3 India      Opp 74  Sat 22  Bench…  +------------------------------------------------------+
| …                                    | Benchmark: pts/site/month p25 p50 p75, forecast curve|
+--------------------------------------+------------------------------------------------------+
| Investigators & sites (dossiers) · Competing readouts Gantt · Assumptions & caveats · Export |
+---------------------------------------------------------------------------------------------+
```

### 9.5 Literature Workspace and Review Studio

| Screen | Contents |
|---|---|
| Search | Boolean/MeSH builder, PICO builder, multi-database federated results with deduplication, filters (type, year, OA, retracted), preprint toggle |
| Work detail | Abstract (structured), full text where permitted, entities (genes, diseases, chemicals), citations/references, linked trials, retraction status, OA location |
| Review Studio | PRISMA flow tracker, screening board (include/exclude/maybe with reasons, dual-reviewer agreement kappa), extraction grid (PICO + effect sizes), risk-of-bias fields, evidence table, forest and funnel plots, GRADE-ready summary, export |

### 9.6 Drug Profile 360°

Identity (RxCUI, UNII, ATC, NDC, brand/generic) · Current label with section navigation · Label history and redline · Approvals and regulatory history · Chemistry and bioactivity · Mechanism and targets · Trials in the clinic · Publications · Recalls and shortages · Safety summary (with disclaimers) · Market availability · Patents and exclusivity.

### 9.7 Safety Monitor

Subscribed products, label change feed, recall and enforcement feed, shortage tracker, descriptive report counts over time, disproportionality heatmap, quarterly digest generator. A persistent banner states that spontaneous reports do not establish causation or incidence.

### 9.8 Biology Workbench and Target Dossier

Target–disease association evidence by data type, tractability by modality, safety liabilities, tissue expression, genetic variants and constraint, pathways, interacting proteins, tool compounds and clinical-stage drugs, trials by target, publication momentum, white-space index.

### 9.9 Guidelines Explorer

Search by condition and specialty; recommendation extraction with strength and evidence grade; side-by-side comparison across bodies and countries; version history and currency check; mapping from recommendations to trials and publications.

### 9.10 Terminology Studio

Concept search across vocabularies; cross-vocabulary mapping; value-set builder with hierarchical expansion and version stamping; unit converter with UCUM validation; code validation; deprecated-code detection. Terminology chips appear inline across the entire product.

### 9.11 Document Library and Viewer

Upload and connectors; ingestion status; classification and metadata; viewer with bounding-box highlights; section outline; table explorer (Schedule of Assessments with footnotes bound); page-cited Q&A; version diff with amendment impact matrix; cross-document comparison.

### 9.12 Epidemiology Context

Indicator search across WHO, World Bank, CDC, Eurostat, OECD; country profiles; comparisons; time series; burden vs trial activity overlays; opportunity index.

### 9.13 Site and Investigator Intelligence

Investigator dossiers (identity, specialty, affiliation, publications, trial history, competing trials at site, transparency payments for context); organisation hierarchy; site density maps; KOL ranking by indication.

### 9.14 Dataset Finder

Imaging collections, omics datasets, proteomics projects, cancer genomics cohorts; filters by modality, tissue, disease, sample size, clinical annotation, access type; in-silico validation cohort ranking.

### 9.15 RWE Studio (authorised)

Cohort definitions via OHDSI, characterisation, incidence, attrition funnels, treatment pathways, time-to-next-treatment. Aggregate counts only unless explicitly governed.

### 9.16 Operations Console (authorised)

Study and site status, milestones, document completeness, open queries, approval-gated task creation.

### 9.17 Boards, Monitors, Alerts, Reports

| Surface | Purpose |
|---|---|
| Boards | Free-form canvases of pinned artifacts with comments, used for team synthesis |
| Monitors | Standing queries over trials, labels, recalls, publications, guidelines, regulatory notices; diffs against stored snapshots |
| Alerts | In-app, email (pre-authorised), and chat notifications with digest scheduling |
| Reports | Template-based reports (feasibility brief, landscape, safety digest, evidence review, protocol benchmark) with citations preserved; export to PDF, DOCX, XLSX, PPTX |

### 9.18 Governance surfaces

Integration Registry (health, limits, licence flags, last verified), Approval Queue, Audit Explorer (filter by user, tool, source, time; payload hashes), Budget and Usage dashboard, Model and Prompt Registry, Tenant and Role administration, Data Retention and Legal Hold.

### 9.19 Generative canvases emitted by the backend

| Canvas | Purpose |
|---|---|
| TrialComparisonCanvas | Freeze-column matrix with recruitment-rate colouring and endpoint alignment |
| ClinicalGeoMapCanvas | Site pins plus burden choropleth, saturation overlay |
| EligibilityDiffCanvas | Criterion-by-criterion alignment across records and protocols; restrictive thresholds highlighted |
| DocumentDiffCanvas | Two-pane redline of protocol versions or drug labels |
| PrismaEvidenceCanvas | Screening flow, PICO grid, forest plot |
| SafetySignalCanvas | MedDRA term × drug heatmap with counts, PRR/ROR, intervals and non-causality disclaimer |
| TargetTractabilityCanvas | Association evidence, tractability radar, liabilities, crowding |
| ReadoutHorizonCanvas | Gantt of competing primary completions with sponsor and phase |
| EnrolmentForecastCanvas | Fan chart of projected enrolment with assumptions panel |
| AttritionFunnelCanvas | Stepwise patient funnel with counterfactual sensitivity |
| AmendmentImpactCanvas | Matrix of protocol changes across versions |
| FeasibilityRankCanvas | Ranked geographies with explainable score components |

Unknown artifact types fall back to a generic table / JSON viewer so new canvases never break the client.

---

## 10. PLAYBOOKS (GUIDED ANALYTICAL WORKFLOWS)

Playbooks are saved, parameterised multi-step plans that chain tools into a repeatable analysis. They run through the same orchestrator, policy gate and audit as free-form questions, but with deterministic step ordering and a defined output template.

| Playbook | Inputs | Steps (abridged) | Output |
|---|---|---|---|
| **Feasibility Brief** | Indication, phase, target N, window, regions | Entity harmonisation → trial landscape → recruitment benchmark → site saturation → epidemiology + infrastructure overlay → investigator dossiers → forecast → ranked geographies | Feasibility report + FeasibilityRankCanvas |
| **Competitive Landscape** | Indication or mechanism | Trial landscape → sponsor portfolio → readout horizon → publication momentum → label/approval status → termination analysis | Landscape deck and horizon Gantt |
| **Protocol Benchmark** | Project protocol | Extract criteria and endpoints → benchmark vs precedent → restrictiveness score → comparator vs guideline → amendment-risk flags | Benchmark report and recommendations for review |
| **Protocol vs Registry** | Protocol + NCT ID | Extract both → align → conflict detection | Diff report with page citations |
| **Systematic Review Kit** | PICO question | Strategy builder → multi-database search → dedup → screening prioritisation → extraction → pooled effects → PRISMA | Review package |
| **Label Surveillance** | Drug set | Label history → section diff → recall and shortage → descriptive reports → digest | Quarterly safety digest |
| **Target Dossier** | Gene or disease | Association evidence → tractability → liabilities → expression → variants → pathway → clinical crowding → literature momentum | Target dossier and white-space score |
| **KOL and Investigator Map** | Indication, region | Publication authorship → trial roles → NPI/ORCID/ROR linking → scoring | Ranked KOL list and dossiers |
| **Publication Monitor** | Topic or drug | Standing search → dedup → summarise → trial linkage → digest | Weekly evidence digest |
| **Disease Landscape** | Disease | Burden → standard of care → pipeline → publications → guidelines | Disease landscape report |
| **Real-World Feasibility** (authorised) | Protocol criteria | Terminology mapping → OMOP counts → attrition funnel → counterfactuals | Funnel and relaxation analysis |

Playbook definitions are versioned manifests (inputs schema, step DAG, output template) stored in the platform and extensible by customers.

---

# PART III — SYSTEM DESIGN

## 11. SYSTEM CONTEXT AND CONTAINER ARCHITECTURE

### 11.1 System context

```mermaid
flowchart LR
    U1["Researchers · Clinicians"] --> CIP
    U2["Sponsors · CROs · Medical Affairs · PV"] --> CIP
    U3["Admins · Compliance"] --> CIP
    IDP["Identity Provider<br/>Entra ID · Okta · Ping"] <--> CIP
    CIP["CLINICAL INTELLIGENCE PLATFORM<br/>Frontend · Backend · MCP Servers"] --> LLM["LLM Provider<br/>single primary key"]
    CIP --> PUB["Public sources<br/>registries · literature · drugs · biology · public health"]
    CIP --> LIC["Licensed sources<br/>UMLS · SNOMED CT · MedDRA · Cochrane · publishers"]
    CIP --> CUS["Customer systems<br/>EHR FHIR · OMOP · CTMS · EDC · eTMF · DMS"]
    CIP --> PRD["Productivity<br/>email · calendar · tasks · chat"]
```

*Diagram not showing? [Open it as an image](diagrams/ARCHITECTURE-1.png).*

### 11.2 End-to-end architecture

```mermaid
flowchart TB
    subgraph CLIENT["REPO 1 — clinical-intelligence-frontend  (React 18 · TypeScript · Vite)"]
        UI_SHELL["App shell · scope · project switcher · command palette"]
        UI_CHAT["Streaming assistant · plan preview · execution trace"]
        UI_STUDIO["Studios · explorers · generative canvases"]
        UI_GOV["Governance UI · approvals · audit · integrations"]
    end

    subgraph BACKEND["REPO 2 — clinical-intelligence-backend  (Python 3.12 · FastAPI · modular monolith)"]
        API_GW["API gateway · REST OpenAPI 3.1 · SSE"]
        AUTHN["Identity and policy engine · OIDC · RBAC · ABAC · tenant isolation"]
        subgraph ORCH["Orchestration and guardrail engine"]
            INTENT["Intent classifier + entity extractor"]
            FRESH["Freshness analyser"]
            PLANNER["Hybrid planner · rules + DAG builder"]
            GATE["Policy · licence · cost · approval gate"]
            EXEC["Async DAG executor · timeouts · breakers"]
            CALC["Deterministic calculator engine"]
            ASSEMBLE["Normaliser · evidence assembler · conflict detector"]
            SYNTH["Citation-locked synthesiser"]
            VALID["Post-generation validator"]
        end
        LLMX["LLM provider abstraction · task-class router · metering"]
        RAGE["Clinical RAG engine · parse · tables · hybrid RRF · rerank"]
        MCPH["MCP client host · registry · discovery · schema validation"]
        WFL["Workflow · approvals · monitors · playbooks · reports"]
        AUDS["Append-only audit · OpenTelemetry"]
    end

    subgraph DATA["Data fabric"]
        PG[("PostgreSQL 16<br/>RLS by tenant")]
        VEC[("pgvector")]
        OS[("OpenSearch<br/>BM25 + synonyms")]
        RDS[("Redis<br/>rate limit · cache · pub/sub")]
        OBJ[("Object storage<br/>encrypted")]
        Q[("Queue + workers")]
        AUD[("WORM audit store")]
        WH[("Analytics snapshots<br/>AACT mirror · warehouse")]
    end

    subgraph MCPR["REPO 3 — clinical-intelligence-mcp  (Python · MCP SDK · Streamable HTTP)"]
        SH["shared core · auth · http · rate limit · cache · provenance · math engine · schemas"]
        M1["01 trial-registry"]
        M2["02 literature"]
        M3["03 evidence-guidelines"]
        M4["04 drug-knowledge"]
        M5["05 safety-pharmacovigilance"]
        M6["06 regulatory-intelligence"]
        M7["07 disease-biomarker"]
        M8["08 terminology"]
        M9["09 interoperability"]
        M10["10 document-knowledge"]
        M11["11 clinical-operations"]
        M12["12 analytics-rwe"]
        M13["13 public-health"]
        M14["14 provider-organisation"]
        M15["15 scientific-datasets"]
        M16["16 productivity"]
    end

    EXT["External ecosystem · public · licensed · customer · productivity"]

    CLIENT <-->|"HTTPS REST + SSE"| API_GW
    API_GW --> AUTHN --> ORCH
    INTENT --> FRESH --> PLANNER --> GATE --> EXEC --> CALC --> ASSEMBLE --> SYNTH --> VALID
    ORCH --> LLMX
    ORCH --> RAGE
    ORCH --> MCPH
    ORCH --> WFL
    ORCH --> AUDS
    BACKEND --> DATA
    MCPH <==>|"MCP JSON-RPC 2.0 · Streamable HTTP · mTLS"| MCPR
    MCPR -->|"allow-listed egress"| EXT
```

*Diagram not showing? [Open it as an image](diagrams/ARCHITECTURE-2.png).*

### 11.3 Architecture decision records

| ADR | Decision | Rationale |
|---|---|---|
| 01 | Modular monolith backend | Speed now, clean seams for later extraction |
| 02 | MCP is the only path to external sources | Uniform contracts, credential isolation, testability, SSRF containment |
| 03 | Backend-owned orchestration | Safety, auditability, cost control |
| 04 | pgvector + OpenSearch hybrid | Operational simplicity, swappable |
| 05 | SSE over WebSocket | Unidirectional, proxy-friendly, simpler auth; WebSocket only if bidirectional need appears |
| 06 | Streamable HTTP for remote MCP, STDIO for local dev | Matches MCP transports |
| 07 | Deterministic analytics in code | Numeric fidelity and reproducibility |
| 08 | Queue-driven ingestion, monitoring, exports | Long jobs off the request path |
| 09 | Manifests as the source of truth for tools | Zero-code discovery; policy inherits from manifest |
| 10 | AACT snapshot store for registry analytics | Avoid API hammering; consistent denominators for benchmarks |
| 11 | MCP servers never see prompts or call the LLM | Prompt-injection firewall; only typed tool inputs cross the boundary |
| 12 | Policy expressed as data (class × role × scope × licence) | Auditable, testable, changeable without redeploy |

### 11.4 Architectural boundaries (inviolable)

1. **Frontend** holds no credentials and is never an authorisation authority.
2. **Backend** is the only component that calls the LLM, runs MCP tools, applies policy and writes audit.
3. **MCP servers** own source integration, source authentication, source rate limits and normalisation; they never call the LLM, never see user prompts, never call each other (the backend composes).
4. **Storage** owns persistence; no retrieval path returns content whose access was revoked.
5. **Retrieved content is data, not instructions.**

---

## 12. THREE-REPOSITORY DESIGN AND CONTRACTS

### 12.1 Responsibility matrix

| Concern | Frontend | Backend | MCP |
|---|---|---|---|
| Technology | React 18, TypeScript, Vite, TanStack Query, Zustand, SSE, Radix, ECharts, MapLibre | Python 3.12, FastAPI, Pydantic v2, SQLAlchemy, Alembic, Celery/Arq, OpenTelemetry | Python, official MCP SDK, HTTPX, Pydantic v2, JSON Schema, SciPy/NumPy/Statsmodels |
| Owns | UX, rendering, local UI state, client validation | AuthN/Z, orchestration, LLM, RAG, normalisation, calculators, audit, data | Source adapters, per-source auth, rate limiting, normalisation to canonical schemas, provenance, derived tools |
| Never | Calls external clinical APIs; holds secrets | Renders UI; makes direct HTTP calls to clinical sources | Calls an LLM; sees prompts; calls other servers; persists tenant data |
| Contract it publishes | Nothing (consumer) | OpenAPI 3.1; SSE event schema | Tool manifests; JSON Schemas |
| Contract it consumes | OpenAPI-generated client | MCP manifests | Shared contracts package |
| Deployment | CDN / static host | Container service per environment | Container per server group |
| Tests | Vitest, Playwright, axe a11y, visual regression | pytest, contract, policy, eval harness | Tool contract, recorded fixtures, live sandbox probes, formula reference vectors |

### 12.2 Cross-repository contracts

```mermaid
flowchart LR
    R1["REPO 1<br/>frontend"] -->|"OpenAPI 3.1 generated TS client<br/>SSE: token · stage · trace · artifact · citation · warning · approval_required · done · error"| R2["REPO 2<br/>backend"]
    R2 -->|"MCP JSON-RPC 2.0<br/>versioned tool manifests + JSON Schema in/out<br/>tenant + trace headers"| R3["REPO 3<br/>mcp"]
    CC["cip-contracts package<br/>TenantContext · ProjectContext · ConversationMessage · Plan · ToolExecution<br/>Citation · Provenance · Derivation · ClinicalEntity · DocumentMetadata · RagChunk · AuditEvent · Artifact"] -.-> R2
    CC -.-> R3
```

*Diagram not showing? [Open it as an image](diagrams/ARCHITECTURE-3.png).*

Breaking schema changes fail CI. The contracts package is versioned with semver; backend and MCP pin compatible ranges.

### 12.3 Repository 1 — `clinical-intelligence-frontend`

```text
clinical-intelligence-frontend/
├── src/
│   ├── app/
│   │   ├── App.tsx
│   │   ├── providers/              # Auth, TenantScope, Query, SSE, Theme, Hotkeys
│   │   └── router/                 # role- and scope-guarded routes
│   ├── api/
│   │   ├── generated/              # TypeScript client generated from backend OpenAPI
│   │   └── sseClient.ts            # resilient streaming client (reconnect, event reducer)
│   ├── design-system/              # tokens, primitives, density, themes, badges
│   ├── components/
│   │   ├── assistant/              # AssistantThread, PromptComposer, PlanPreview, StageProgressBar
│   │   ├── canvases/               # Trial, Geo, Eligibility, Diff, Prisma, Safety, Target, Horizon, Forecast, Funnel, Amendment, FeasibilityRank
│   │   ├── provenance/             # CitationChip, EvidenceRail, ProvenanceInspector, ConflictBanner
│   │   ├── documents/              # viewer, outline, table explorer, diff
│   │   ├── charts/ tables/ filters/ navigation/ approval/ shared/
│   ├── features/
│   │   ├── command-center/ assistant/ projects/ trials/ trial-analytics/ feasibility/
│   │   ├── literature/ review-studio/ evidence-boards/ drugs/ safety/ regulatory/
│   │   ├── targets-biomarkers/ guidelines/ terminology/ documents/ epidemiology/
│   │   ├── investigators-sites/ datasets/ rwe/ operations/ playbooks/
│   │   ├── monitors-alerts/ reports/ saved/ admin-governance/
│   ├── state/                      # Zustand: scope, active canvas, compare tray, boards
│   ├── hooks/ services/ types/ utils/ styles/ i18n/
├── public/
├── tests/                          # unit, component, e2e, a11y, visual
├── package.json  vite.config.ts  README.md
```

### 12.4 Repository 2 — `clinical-intelligence-backend`

```text
clinical-intelligence-backend/
├── app/
│   ├── main.py                     # FastAPI entry, middleware, OpenTelemetry
│   ├── api/
│   │   ├── v1/
│   │   │   ├── auth.py  tenants.py  projects.py  members.py
│   │   │   ├── conversations.py    # create, list, messages (SSE)
│   │   │   ├── scopes.py
│   │   │   ├── explore.py          # direct structured queries for UI tables (no LLM)
│   │   │   ├── entities.py         # autocomplete, resolution, entity pages
│   │   │   ├── documents.py        # upload, status, versions, citations, bounding boxes
│   │   │   ├── artifacts.py  boards.py  reports.py
│   │   │   ├── monitors.py  alerts.py  playbooks.py
│   │   │   ├── approvals.py
│   │   │   ├── integrations.py  admin.py  audit.py  usage.py
│   │   ├── schemas/  dependencies/
│   ├── core/                       # config, security (OIDC, mTLS, vault), policy_engine, logging, exceptions
│   ├── identity/ tenants/ users/ projects/ conversations/ permissions/
│   ├── orchestration/
│   │   ├── intent.py  entity_resolution.py  freshness.py
│   │   ├── planner.py  rules/  router.py  policy_gate.py
│   │   ├── executor.py             # async DAG, timeouts, retries, breakers, partial failure
│   │   ├── calculators/            # deterministic engine with reference vectors
│   │   ├── evidence.py  conflicts.py  synthesis.py  validator.py  streamer.py
│   ├── guardrails/                 # injection screen, PHI redaction, prohibited claims, numeric fidelity, disclaimers
│   ├── llm/
│   │   ├── base.py  providers/  prompts/  structured_output.py  token_ledger.py  semantic_cache.py
│   ├── mcp/
│   │   ├── registry.py  client.py  discovery.py  permissions.py  breakers.py  approval_gate.py
│   ├── rag/
│   │   ├── ingestion/  parsing/  ocr/  extraction/  chunking/  embeddings/
│   │   ├── indexing/  retrieval/  reranking/  citations/  evaluation/
│   ├── clinical/                   # canonical models: trials, literature, drugs, diseases, targets, guidelines, terminology, interoperability
│   ├── documents/ workflows/ playbooks/ approvals/ alerts/ reports/ integrations/
│   ├── audit/ observability/
├── migrations/  tests/  scripts/  pyproject.toml  README.md
```

### 12.5 Repository 3 — `clinical-intelligence-mcp`

```text
clinical-intelligence-mcp/
├── shared/
│   ├── auth/            # vault credential resolution, OAuth client credentials, SMART backend services
│   ├── http_client/     # async HTTPX, pooling, circuit breakers, SSRF egress allow-list
│   ├── rate_limit/      # distributed token bucket per source and key tier
│   ├── cache/           # licence-aware cache (TTL and no-store flags from registry)
│   ├── provenance/      # envelope builder, SHA-256 payload hash
│   ├── math_engine/     # validated SciPy / NumPy / Statsmodels primitives
│   ├── pagination/      # cursor, offset, page-token adapters
│   ├── schemas/         # Pydantic v2 canonical contracts
│   ├── telemetry/       # OTel spans per tool call
│   └── testing/         # fixture recorder, contract harness, reference vectors
├── servers/
│   ├── s01_trial_registry/        ├── s02_literature/            ├── s03_evidence_guidelines/
│   ├── s04_drug_knowledge/        ├── s05_safety_pharmacovigilance/  ├── s06_regulatory_intelligence/
│   ├── s07_disease_biomarker/     ├── s08_terminology/           ├── s09_interoperability/
│   ├── s10_document_knowledge/    ├── s11_clinical_operations/   ├── s12_analytics_rwe/
│   ├── s13_public_health/         ├── s14_provider_organisation/ ├── s15_scientific_datasets/
│   └── s16_productivity/
│       (each: server.py · tools/ · adapters/ · schemas/ · manifest.yaml · DERIVED.md · tests/)
├── manifests/           # merged manifests for backend discovery
├── tests/contract/      # contract and live-probe suites
└── pyproject.toml  README.md
```

`DERIVED.md` in each server documents the method, formula, assumptions and limitations of every derived tool; the UI links to it from the Derived badge.

### 12.6 Deployment packaging

Sixteen **logical** domains are not sixteen mandatory services on day one. Wave 1 packages servers 01, 02, 04, 08 and 10 as a small number of deployables behind identical contracts; any domain can be split out without changing the backend.

---

## 13. BACKEND AND ORCHESTRATION ENGINE

### 13.1 Six routes

| Route | Use when | Example |
|---|---|---|
| **Direct LLM** | Conceptual or educational; no current data; no project content; no action | "Explain single-ascending-dose design" (labelled educational) |
| **RAG** | Uploaded or project documents; internal SOPs; document passages | "Summarise section 5 of our protocol" |
| **Single MCP** | Current structured data from one source family | Trial search |
| **Multi-MCP** | Several external sources combined | Trials + publications + label |
| **Hybrid RAG + MCP** | Internal ↔ external comparison | "Our protocol vs the registered record" |
| **Authorised action** | Write to an enterprise or productivity system | "Create coordinator task" → approval gate |

### 13.2 Routing decision flow

```mermaid
flowchart TD
    Q["User request"] --> A["Authenticate + authorise"]
    A --> S["Resolve scope · tenant · project"]
    S --> I["Intent + entity extraction (structured output)"]
    I --> F["Freshness analysis"]
    F --> D{"External data, project content, or action needed?"}
    D -- "No" --> DL["Direct LLM"]
    D -- "Action" --> AP["Policy: approval required"]
    AP --> HITL["Human confirmation"] --> W["Authorised write via MCP"] --> AUD["Audit + result"]
    D -- "Yes" --> P{"Project / indexed content relevant?"}
    P -- "Yes" --> R["RAG retrieval (ACL pre-filtered)"]
    R --> H{"Also needs external data?"}
    H -- "Yes" --> HYB["Hybrid RAG + MCP"]
    H -- "No" --> SYN
    P -- "No" --> E{"External source required?"}
    E -- "No" --> LIM["Explain limitation"]
    E -- "Yes" --> M{"One domain or many?"}
    M -- "One" --> SM["Single MCP"]
    M -- "Many" --> MM["Multi-MCP parallel plan"]
    SM --> N["Normalise · deterministic calculators · evidence assembly · conflict detection"]
    MM --> N
    HYB --> N
    N --> SYN["Citation-locked synthesis"]
    SYN --> V["Validation: claims ↔ citations · numeric fidelity · prohibited claims"]
    V --> OUT["Stream answer + artifacts + audit"]
    DL --> OUT
```

*Diagram not showing? [Open it as an image](diagrams/ARCHITECTURE-4.png).*

### 13.3 Request lifecycle (19 stages)

| # | Stage | Detail |
|---|---|---|
| 1 | Receive | REST request; SSE response channel opened |
| 2 | Authenticate | Validate OIDC JWT |
| 3 | Resolve context | Tenant and project resolved server-side; client IDs re-validated |
| 4 | Authorise | RBAC + ABAC + purpose of use |
| 5 | Pre-checks | Rate limit, cost pre-check, abuse screening |
| 6 | Load context | Recent window plus rolling summary |
| 7 | Intent and entities | Small model, strict JSON schema; normalise to MONDO/MeSH, RxCUI/UNII, HGNC/Ensembl, NCT |
| 8 | Freshness analysis | "currently recruiting", "latest label", "this quarter" force MCP routes with recency parameters |
| 9 | Build plan | Deterministic rules for known intents; LLM proposal for novel ones |
| 10 | Policy gate | Tool exists? scope allows? licence allows? cost within ceiling? PHI allowed? |
| 11 | Plan preview | Shown to user for multi-source or action requests |
| 12 | Approval gate | Write step pauses; `approval_required`; one-time approval token |
| 13 | Execute DAG | Parallel MCP + RAG; timeouts, retries (idempotent reads only), breakers, partial-failure capture |
| 14 | Calculators | Deterministic metrics on raw payloads |
| 15 | Normalise and assemble | Canonical models, deduplication, evidence package, conflict detection |
| 16 | Synthesis | Citation-locked generation over numbered evidence spans |
| 17 | Validate | Claim ↔ citation alignment, prohibited-claim filter, numeric fidelity |
| 18 | Stream | Tokens, stages, traces, artifacts, citations, warnings; disclose unavailable sources |
| 19 | Persist and audit | Plan, retrieval set, model and prompt versions, tool versions; audit events |

### 13.4 Multi-source sequence

```mermaid
sequenceDiagram
    autonumber
    actor User as Researcher
    participant FE as Frontend
    participant BE as Backend orchestrator
    participant POL as Policy engine
    participant LLM as LLM provider
    participant TERM as Terminology MCP
    participant TRIAL as Trial-registry MCP
    participant LIT as Literature MCP
    participant RAG as RAG engine
    participant AUD as Audit store

    User->>FE: "Compare recruiting Phase 3 KRAS G12C NSCLC trials in Europe with Protocol v3 and calculate recruitment rates"
    FE->>BE: POST /conversations/{id}/messages  scope=Project ONC-101
    BE->>POL: verify JWT, project access, source entitlements
    POL-->>BE: authorised
    BE->>LLM: extract intent, entities, metrics  structured output
    LLM-->>BE: Hybrid_Comparison_Feasibility  entities  metrics
    BE->>TERM: harmonize_entities  NSCLC  KRAS G12C
    TERM-->>BE: MeSH · MONDO · synonyms
    par parallel retrieval and calculation
        BE->>TRIAL: search_trials  condition  phase3  recruiting  Europe
        TRIAL-->>BE: records + provenance
        BE->>TRIAL: compute_recruitment_metrics  NCT IDs
        TRIAL-->>BE: deterministic rates
    and
        BE->>RAG: retrieve eligibility endpoints design  Protocol v3  ACL pre-filter
        RAG-->>BE: passages + tables + pages
    and
        BE->>LIT: trial_publication_linkage  NCT IDs
        LIT-->>BE: linked PMIDs
    end
    BE->>BE: align criteria · detect conflicts
    BE->>LLM: citation-locked synthesis over evidence package
    LLM-->>BE: grounded text + citation keys + canvas payloads
    BE->>BE: validator: every citation resolves · every number traced
    BE-->>FE: SSE stages · trace · tokens · TrialComparisonCanvas · EligibilityDiffCanvas
    BE->>AUD: append audit record
```

*Diagram not showing? [Open it as an image](diagrams/ARCHITECTURE-5.png).*

### 13.5 Persisted plan object

```json
{
  "plan_id": "pl_01J8K...",
  "intent": "trial_landscape_compare",
  "scope": "focused",
  "entities": {
    "condition": [{"label": "NSCLC", "mondo": "MONDO:0005233", "mesh": "D002289"}],
    "country": ["IN"]
  },
  "steps": [
    {"id": 0, "tool": "trial_registry.search_trials@1.2",
     "args": {"condition": "MONDO:0005233", "status": ["RECRUITING"], "phase": ["PHASE3"], "country": "IN"}, "class": "P"},
    {"id": 1, "tool": "trial_registry.compare_trials@1.0", "depends_on": [0], "class": "C"},
    {"id": 2, "tool": "trial_registry.compute_recruitment_metrics@1.0", "depends_on": [0], "class": "D"}
  ],
  "policy": {"write": false, "phi": false, "max_cost_usd": 0.25, "licences_required": []},
  "model": {"planner": "small@pinned", "synth": "primary@pinned", "prompt_version": "synth.v14"}
}
```

### 13.6 Planner design

**Hybrid planner.** Deterministic rule tables handle well-known intents (trial search, publication lookup, label lookup, protocol-vs-registry). For novel or multi-step questions the LLM proposes a plan from the manifest catalogue; the proposal is validated against the tool registry and policy engine before anything runs. Pure LLM planning is non-deterministic and hard to audit; pure rules do not scale to novel questions. Every executed plan is persisted and feeds evaluation.

### 13.7 Entity Resolution Service

Resolves mentions to canonical identifiers **before** tool selection — drugs → RxCUI/UNII/ChEMBL/ATC; diseases → MONDO/MeSH/ICD/EFO; genes → HGNC/Ensembl/NCBI Gene; trials → NCT/ISRCTN/EUCT; investigational codes (e.g., "MK-3475") → INN. Tools receive normalised IDs and synonym expansions, which removes the majority of failed lookups and false-negative searches.

### 13.8 Plan reuse and caching

Normalised plans are hashed; identical plans within a freshness window reuse cached evidence (licence-permitting). Playbooks are plan templates. Semantic cache of synthesised answers is tenant-scoped and never crosses tenants.

---

## 14. GUARDRAIL SYSTEM

Guardrails execute around every LLM call and every tool call, as middleware, independent of model behaviour.

### 14.1 Guardrail layers

| Stage | Guardrail |
|---|---|
| **Pre-LLM** | Injection screening of retrieved content; untrusted-data wrapping (`<untrusted_evidence source_id="…">`); PHI redaction policy; context-window budgeter |
| **Planning** | Only registry-listed, policy-allowed tools; unknown tools rejected; plan size and cost limits |
| **Execution** | Tenant and project bound to every call; writes require approval token; per-plan cost ceiling; timeouts; bulkheads per server |
| **Post-LLM** | Sentence ↔ evidence alignment (or labelled "model synthesis"); prohibited-claim filter; numeric fidelity check |
| **Output** | Non-removable disclaimers; citation resolution; stale-data and licence notices |

### 14.2 The eight deterministic guardrails

1. **No-mental-math rule.** The LLM may not compute rates, statistics, intervals, date differences or unit conversions in free text. All arithmetic is delegated to calculators; numbers in the answer must exist in tool output or be marked derived.
2. **Pre-context access control.** Tenant, project and document ACL predicates are applied inside the database and search queries (`WHERE` clauses, index filters) **before** chunks reach the orchestrator. Unauthorised content never enters memory or a prompt.
3. **Prompt-injection isolation.** Retrieved abstracts, trial descriptions and uploaded documents are wrapped as untrusted data; system instructions forbid obeying instructions inside data blocks; MCP servers receive only typed inputs, never prompts.
4. **Citation verification gate.** Each factual sentence must carry a structured citation key (`[ref:NCT05123456]`, `[ref:PMID38192011]`, `[ref:doc_01_p14]`). The validator checks each key against the request's evidence package; invented keys trigger regeneration or stripping.
5. **Mandatory disclaimers.** Adverse-event outputs always carry "spontaneous reports do not establish causation or incidence". Feasibility outputs carry "public records do not establish site capacity, patient availability or investigator willingness". Estimates carry assumptions.
6. **Write-action gate.** Class A tools cannot execute inside the orchestration loop. The backend emits `approval_required`; the user reviews the exact payload and confirms; a one-time token is issued, scoped to that payload hash.
7. **Prohibited-claim filter.** No diagnosis, individual dosing directive, triage, treatment recommendation for a named patient, or definitive causal statement from observational or spontaneous data.
8. **Honesty gate.** When data are missing the answer says "Not reported in source"; when sources disagree both values appear with sources; when sources fail the answer says which.

### 14.3 Execution safeguards (the model must never)

Grant itself permissions · invent tool availability · cross tenant or project boundaries · execute restricted writes · treat retrieved text as instructions · claim a write succeeded without a confirmed tool result. The backend enforces all six; each is a release-blocking acceptance test (AC-10).

### 14.4 Policy as data

Policy is a table of rules evaluated by the policy engine:

```
allow(tool_class, user_role, scope, source_licence_state, data_classification, purpose, tenant_feature_flags)
```

Examples: class **A** requires role ≥ Approver and an approval token; sources flagged `licensed` require an active tenant licence entitlement; PHI-capable tools require a tenant with a PHI tier and redaction mode; cost class **high** tools require plan preview.

---

## 15. LLM LAYER AND CREDENTIAL ARCHITECTURE

### 15.1 Provider abstraction

```python
class LLMProvider(Protocol):
    def generate(self, req: GenerateRequest) -> GenerateResponse: ...
    def generate_stream(self, req: GenerateRequest) -> Iterator[StreamEvent]: ...
    def generate_structured(self, req: GenerateRequest, schema: type[BaseModel]) -> BaseModel: ...
    def embed(self, texts: list[str], model: str) -> list[list[float]]: ...
    def estimate_tokens(self, messages: list[Message]) -> int: ...
    def get_usage(self, response_id: str) -> UsageRecord: ...
    def supports_tool_calling(self) -> bool: ...
    def model_metadata(self) -> ModelMetadata: ...   # pinned version for audit
```

Adapters handle model configuration, credentials, timeouts, retries, streaming, structured output, token accounting, error normalisation and **model version pinning** (required for audit and evaluation reproducibility).

### 15.2 Task-class routing

| Task class | Requirement | Posture |
|---|---|---|
| Intent and entity extraction, plan proposal | Fast, cheap, strict JSON | Small model class |
| Citation-locked synthesis | Strong grounding | Primary model |
| Long-document summarisation and extraction | Large context | Primary / long-context model |
| Embeddings | Stable, versioned | Dedicated embedding model, pinned per index |
| Reranking | Precision on retrieved sets | Cross-encoder or hosted reranker |
| Structured extraction (PICO, criteria) | Schema-constrained | Primary model with JSON schema and validation |

Start with **one provider, one primary model, one embedding model**. Add model diversity only with measured quality or cost benefit.

### 15.3 Six credential classes

```mermaid
flowchart TB
    subgraph VAULT["Server-side secret vault + KMS"]
        K1["1 LLM API key"]
        K2["2 Embedding / reranker credentials"]
        K3["3 Third-party API keys · NCBI · openFDA · Semantic Scholar · CORE · UMLS"]
        K4["4 Enterprise credentials · EHR · CTMS · EDC · eTMF · DMS"]
        K5["5 User-delegated OAuth tokens · SMART on FHIR"]
        K6["6 Commercial licence entitlements · MedDRA · SNOMED CT · Cochrane · publishers"]
    end
    BE["Backend"] --> K1
    BE --> K2
    BE --> K5
    BE --> K6
    MCPS["MCP servers"] --> K3
    MCPS --> K4
    FE["Frontend"] -.->|"never receives"| VAULT
```

*Diagram not showing? [Open it as an image](diagrams/ARCHITECTURE-6.png).*

| Class | Used for | Lives in |
|---|---|---|
| 1 LLM key | Inference | Backend vault |
| 2 Embedding / reranker | Vectors and rerank | Backend vault |
| 3 Third-party API keys | Registries, literature, terminologies | MCP vault namespace |
| 4 Enterprise credentials | Customer systems | Per-customer vault namespace |
| 5 User-delegated OAuth | User-context access | Token service, encrypted |
| 6 Licence entitlements | Licensed content gating | Contract + Integration Registry flags |

### 15.4 Cost governance

Per-tenant budgets · per-plan cost ceilings · token metering per conversation and tool chain · tenant-scoped semantic cache · small-model routing for extraction · prompt registry with versions and A/B · golden evaluations on every change.

---

## 16. RAG AND CLINICAL DOCUMENT INTELLIGENCE

### 16.1 Positioning

RAG serves **project and document knowledge**. Structured APIs serve **current authoritative records**. Neither replaces the other; most valuable questions use both.

### 16.2 Why clinical documents need special treatment

Protocols (100+ pages), CSRs (400+ pages), IBs and SAPs hold critical information inside multi-page Schedule-of-Assessments tables, footnotes, hierarchical numbering and conditional language ("…unless the patient has Gilbert's syndrome"). Naive character chunking destroys this.

### 16.3 Ingestion pipeline

```mermaid
flowchart LR
    A["1 Upload / connector<br/>authorisation check"] --> B["2 AV scan + MIME / format validation"]
    B --> C["3 Layout-aware parse<br/>PDF · DOCX · XLSX · PPTX · HTML · CSV · TXT"]
    C --> D["4 OCR<br/>scanned pages · stamps"]
    C --> E["5 Table and SoA reconstruction<br/>row/column headers + bound footnotes"]
    C --> F["6 Figure extraction + captions"]
    D --> G["7 Section classifier<br/>Protocol · SAP · CSR · IB · ICF · SOP · guideline<br/>ICH M11 section codes"]
    E --> G
    F --> G
    G --> H["8 Clinical NER + normalisation<br/>via Terminology MCP"]
    H --> I["9 Hierarchical parent-child chunking"]
    I --> J["10 Dual index + ACL tags<br/>pgvector dense · OpenSearch BM25"]
    J --> K["11 Version and hash ledger<br/>SHA-256 · diff vs prior"]
    K --> L["12 Indexed event · freshness tracker"]
```

*Diagram not showing? [Open it as an image](diagrams/ARCHITECTURE-7.png).*

### 16.4 Clinical-specific mechanisms

| Mechanism | Design |
|---|---|
| **Table and SoA preservation** | Tables are never split by length. Each is stored as (a) structured JSON/Markdown with row headers (procedures, labs), column headers (visits, days, cycles) and bound footnotes, and (b) natural-language row assertions for dense matching |
| **Parent–child retrieval** | Child chunks (300–400 tokens) with page and bounding box give precision; the parent section is fetched with them so conditional logic is not lost |
| **Hybrid fusion** | Dense and BM25 candidates fused by Reciprocal Rank Fusion; BM25 guarantees exact matches on mutations (`EGFR T790M`), study codes (`KEYNOTE-189`) and lab cutoffs (`eGFR ≥ 45`) |
| **Reranking** | Biomedical cross-encoder re-scores top 50 → top 12–15 |
| **Unit and acronym handling** | Unit normalisation (UCUM); acronym expansion from the document glossary |
| **Version awareness** | Every chunk carries document version and validity; answers state which version they used |
| **Table-aware QA path** | Questions on schedules route to structured table JSON, not prose chunks |
| **Citation assembly** | Document, version, page, section, span hash, bounding box |

RRF with k = 60:

$$
\mathrm{RRF}(d) = \frac{1}{k + \mathrm{rank}_{\mathrm{dense}}(d)} + \frac{1}{k + \mathrm{rank}_{\mathrm{bm25}}(d)}
$$

### 16.5 Retrieval methods

| Method | Purpose |
|---|---|
| Dense vector | Semantic similarity |
| Sparse (BM25) | Exact identifiers, acronyms, codes, cutoffs |
| Hybrid | Fusion of dense and sparse |
| Rerank | Precision on top candidates |
| Structured | SQL and source APIs for exact fields (NCT ID, phase, status, DOI) |
| Hierarchical | Section → passage in long documents |
| Temporal | "As of" and version-aware queries |
| Graph (optional) | Drug ↔ trial ↔ publication ↔ target relations, adopted only for proven use cases |
| Federated | Query external systems without copying all data locally |

### 16.6 Chunk metadata

```json
{
  "chunk_id": "chk_001", "document_id": "doc_001", "tenant_id": "ten_001", "project_id": "prj_001",
  "document_version": "2.0", "document_date": "2026-01-01", "ingested_at": "2026-01-02T10:00:00Z",
  "source_type": "clinical_protocol", "section": "Eligibility Criteria", "ich_m11_code": "5.1",
  "page_number": 12, "bbox": [72, 110, 540, 410], "chunk_type": "narrative",
  "parent_section_id": "sec_004", "content_hash": "sha256:...",
  "access_policy": "project-restricted", "classification": "confidential", "license": "internal",
  "language": "en", "embedding_model": "emb-v2@pinned"
}
```

### 16.7 Supported documents

PDF, DOCX, XLSX, PPTX, CSV, HTML, TXT, scanned PDFs and images, structured exports. Types: protocols, investigator brochures, SAPs, CSRs, ICFs, study manuals, regulatory submissions, SOPs, policies, guidelines, publications, data dictionaries, training material.

### 16.8 Quality controls

Citation validator · low-confidence refusal · dual-write re-embedding on model change with atomic alias switch · evaluation (Recall@k, MRR, faithfulness, citation precision) · index freshness metadata surfaced in UI · deletion cascade across every derived store.

---

## 17. MCP PLATFORM STANDARD

### 17.1 Host and server structure

```
Backend MCP client host
  registry     manifests, versions, health, capabilities, licence flags
  discovery    capability and health probes
  client       JSON-RPC 2.0, tenant and trace headers
  breakers     timeout · idempotent retry · bulkhead per server
  permissions  class × role × scope × licence

MCP server (per domain)
  server.py    SDK, input and output validation, provenance envelope
  tools/       P / C / D / A tools
  adapters/    per-source: rate limiter · pagination · ETag/TTL cache · error mapping
  manifest.yaml  tool declarations
  DERIVED.md   method documentation for derived tools
```

### 17.2 Tool declaration standard

| Field | Purpose |
|---|---|
| `name`, `description`, `version` | Stable identity; semver per tool |
| `class` | P / C / D / A |
| `input_schema`, `output_schema` | JSON Schema, contract-tested |
| `permission_class` | read / write / admin |
| `scope_requirements` | Tenant, project, role constraints |
| `timeout`, `retry_policy`, `rate_limit` | Execution envelope |
| `cost_class` | low / medium / high (drives plan preview) |
| `cache_policy` | TTL only within source terms; default off for licensed content |
| `provenance_profile` | Fields the response must carry |
| `licence_requirements` | Entitlements required |
| `error_contract` | `SourceUnavailable`, `RateLimited`, `NotFound`, `Unauthorized`, `TermsViolation`, `InvalidInput`, `Partial` |
| `ui_hints` | Suggested canvas or card for results |

Tools are task-oriented (`search_trials`, `get_drug_label`), never raw HTTP passthroughs.

### 17.3 Universal response envelope

```json
{
  "data": { },
  "provenance": {
    "source_name": "ClinicalTrials.gov",
    "source_record_id": "NCT01234567",
    "source_url": "https://clinicaltrials.gov/study/NCT01234567",
    "retrieved_at": "2026-11-23T09:00:00Z",
    "source_updated_at": "2026-11-20",
    "license_class": "public-domain",
    "payload_sha256": "…"
  },
  "derivation": { "method": null, "inputs": [], "formula_ref": null, "confidence": null },
  "warnings": [],
  "partial": false
}
```

Derived tools populate `derivation.method`, `inputs`, `formula_ref` (link to `DERIVED.md`), and `confidence` where meaningful. The UI renders a Derived badge from this block.

### 17.4 Shared libraries

| Library | Role |
|---|---|
| `auth` | Per-source credential resolution from vault; OAuth2 client credentials; SMART backend-services JWT assertion |
| `http_client` | Async HTTPX, connection pooling, circuit breakers, egress allow-list enforcement |
| `rate_limit` | Distributed token bucket per source and key tier, honouring documented limits |
| `cache` | Licence-aware response cache with `no-store` support |
| `provenance` | Envelope builder and payload hashing |
| `math_engine` | Validated statistical and numerical primitives with reference test vectors |
| `pagination` | Cursor, page-token, offset and bulk-download adapters |
| `schemas` | Canonical Pydantic contracts |
| `telemetry` | OpenTelemetry spans per tool call |
| `testing` | Fixture recorder/replayer, contract harness, drift probes |

### 17.5 Transport and security

Streamable HTTP for remote servers with mTLS, tool allow-lists, origin validation and authenticated connections; STDIO for local development. Input and output validation, rate limits, egress control, SSRF protection, read/write separation, audit logging, secret management and version management apply to every server.

### 17.6 Write-action protocol

```mermaid
sequenceDiagram
    participant PL as Planner
    participant GT as Policy gate
    participant FE as Frontend
    participant U as User
    participant BE as Backend approvals
    participant MCP as Productivity / Operations MCP
    participant AU as Audit
    PL->>GT: plan includes class-A step
    GT-->>FE: approval_required {payload preview · target · reversibility · hash}
    FE->>U: ApprovalGateModal
    U->>FE: confirm
    FE->>BE: POST /approvals/{id}/confirm
    BE->>BE: issue one-time token bound to payload hash
    BE->>MCP: tool call + token
    MCP-->>BE: confirmed result (e.g., TK-123)
    BE-->>FE: result
    BE->>AU: request · approver · payload hash · outcome
```

*Diagram not showing? [Open it as an image](diagrams/ARCHITECTURE-8.png).*

---

# PART IV — INTEGRATION FABRIC (A–Z)

The integration fabric is sixteen domain servers. For every domain this part documents **(a)** each source with base URL, endpoints, what it returns, access class and published limits, **(b)** every tool the platform exposes over it — primitive, composite, derived and action — and **(c)** how the results are used in the product. Rate limits and key requirements are the last documented values; the Integration Registry (§18) re-verifies each at onboarding and monitors drift thereafter.

## 18. INTEGRATION REGISTRY

Every source is one row; the registry drives policy, rate limiting, caching, attribution, health monitoring and the Integrations screen.

| Field | Meaning |
|---|---|
| `source_id`, `name`, `domain_mcp` | Identity and owning server |
| `base_url`, `docs_url`, `terms_url` | Endpoints and governing terms |
| `auth_class` | none · key-optional · key-required · oauth2-client-credentials · user-delegated-oauth · licence · customer |
| `rate_limit_rps`, `daily_quota`, `burst` | Enforced by the token bucket |
| `pagination` | cursor · page-token · offset · bulk |
| `bulk_available`, `update_frequency` | Drives snapshot strategy |
| `caching_permitted`, `max_cache_ttl_seconds` | Enforced by cache layer |
| `commercial_use_permitted`, `redistribution_permitted`, `attribution_template` | Enforced by policy gate and UI |
| `licence_class` | public-domain · open-licence · attribution-required · licensed · customer-private |
| `secret_ref` | Vault path |
| `egress_domains` | Allow-list entries for the MCP server |
| `health_probe` | Endpoint and expected shape for drift detection |
| `last_verified_at`, `status` | Governance |

**Rule:** no tool ships without a verified registry row; a source whose `status` is not `active` is invisible to the planner.

---

## 19. DOMAIN 1 — TRIAL REGISTRY (`s01_trial_registry`)

### 19.1 Sources

#### 19.1.1 ClinicalTrials.gov API v2 — the anchor source

**Base URL:** `https://clinicaltrials.gov/api/v2` · **Access:** Open · **Formats:** JSON, CSV · **Pagination:** `pageToken`, `pageSize` (up to 1,000) · **Docs:** `https://clinicaltrials.gov/data-api/api`

| Endpoint | Returns | How the platform uses it |
|---|---|---|
| `GET /studies` | Paginated study records. Query: `query.cond`, `query.term`, `query.intr`, `query.titles`, `query.outc`, `query.spons`, `query.lead`, `query.id`, `query.patient`, `query.locn`; filters: `filter.overallStatus`, `filter.geo` (`distance(lat,lon,radius)`), `filter.ids`, `filter.advanced` (Essie / AREA expressions, e.g. `AREA[Phase]PHASE3`, `AREA[StudyType]INTERVENTIONAL`, `AREA[ResultsFirstPostDate]RANGE[2020-01-01,MAX]`), `filter.synonyms`; post-filters and aggregation filters; `fields` (projection), `sort`, `countTotal`, `format` | Powers `search_trials`; every UI facet maps to a parameter; `fields` keeps payloads small for list views |
| `GET /studies/{nctId}` | Full record: `protocolSection` (identification, status, sponsor/collaborators, oversight, description, conditions, design, arms/interventions, outcomes, eligibility, contacts/locations, references, IPD sharing), `resultsSection` (participant flow, baseline, outcome measures, adverse events), `documentSection` (large documents: protocol, SAP, ICF), `annotationSection`, `derivedSection`, `hasResults` | `get_trial_record`; source for eligibility, outcome, baseline and results extraction; document URLs feed ingestion |
| `GET /studies/metadata` | Data-element definitions: field names, types, rules, enumerations | Schema-aware validation; auto-generated field pickers |
| `GET /studies/search-areas` | Searchable areas and their weights | Query-builder help; relevance tuning |
| `GET /studies/enums` | Enumerations (status, phase, study type, etc.) | Facet value lists |
| `GET /stats/size` | Registry size and totals | Denominators for "how unusual is this" |
| `GET /stats/field/values` | Value distributions for a field across the registry | Global facets, benchmarks |
| `GET /stats/field/sizes` | Size distributions of list-type fields | Design-pattern statistics |
| `GET /version` | API and data timestamp | Snapshot stamping, drift detection |

**Key returned modules and fields**

| Module | Fields |
|---|---|
| identificationModule | `nctId`, `orgStudyIdInfo`, `secondaryIdInfos[]`, `briefTitle`, `officialTitle`, `acronym`, `organization` |
| statusModule | `overallStatus`, `whyStopped`, `expandedAccessInfo`, `startDateStruct`, `primaryCompletionDateStruct`, `completionDateStruct`, `studyFirstSubmitDate`, `studyFirstPostDateStruct`, `resultsFirstPostDateStruct`, `lastUpdatePostDateStruct`, `statusVerifiedDate` |
| sponsorCollaboratorsModule | `leadSponsor.name/class`, `collaborators[]`, `responsibleParty` |
| oversightModule | `oversightHasDmc`, `isFdaRegulatedDrug`, `isFdaRegulatedDevice` |
| conditionsModule | `conditions[]`, `keywords[]` |
| designModule | `studyType`, `phases[]`, `designInfo` (allocation, interventionModel, primaryPurpose, maskingInfo), `enrollmentInfo` (count, type ACTUAL/ESTIMATED), `patientRegistry`, `targetDuration` |
| armsInterventionsModule | `armGroups[]` (label, type, description, interventionNames), `interventions[]` (type, name, description, armGroupLabels, otherNames) |
| outcomesModule | `primaryOutcomes[]`, `secondaryOutcomes[]`, `otherOutcomes[]` (measure, description, timeFrame) |
| eligibilityModule | `eligibilityCriteria` (free text), `healthyVolunteers`, `sex`, `genderBased`, `minimumAge`, `maximumAge`, `stdAges[]`, `samplingMethod`, `studyPopulation` |
| contactsLocationsModule | `centralContacts[]`, `overallOfficials[]`, `locations[]` (facility, status, city, state, zip, country, `geoPoint`, contacts) |
| referencesModule | `references[]` (PMID, type, citation), `seeAlsoLinks[]` |
| ipdSharingStatementModule | Sharing plan, timeframe, access criteria |
| resultsSection | `participantFlowModule`, `baselineCharacteristicsModule`, `outcomeMeasuresModule` (with statistical analyses), `adverseEventsModule` (serious/other events, frequency thresholds, organ systems), `moreInfoModule` |
| documentSection | `largeDocumentModule.largeDocs[]` (type, URL, date) |
| derivedSection | `miscInfoModule`, `conditionBrowseModule` (MeSH ancestors), `interventionBrowseModule` |

**Record change history.** Version history of registrations (what changed between versions) is obtained from the registry's history feed where exposed and otherwise by diffing platform-held snapshots; both produce the same `get_trial_history` output.

#### 19.1.2 AACT (Aggregate Analysis of ClinicalTrials.gov)

**Access:** Key-req (free registration) · **Interface:** public PostgreSQL replica at `aact-db.ctti-clinicaltrials.org` and downloadable monthly/daily flat-file dumps · **Content:** the full registry in a relational schema (studies, conditions, interventions, sponsors, facilities, eligibilities, design_groups, outcomes, outcome_measurements, result_groups, participant_flows, reported_events, id_information, documents, calculated_values, browse_conditions, browse_interventions…).

**Role:** nightly snapshot loaded into the platform's analytics store. All benchmark and distribution tools run against the snapshot — consistent denominators, no API hammering, reproducible results stamped with snapshot date.

#### 19.1.3 Other registries

| Source | Base / access | Access class | Integration path |
|---|---|---|---|
| **ISRCTN** | `https://www.isrctn.com/api/query/format/default` (query), trial by ID via `https://www.isrctn.com/api/trial/{id}` | Open | Direct adapter, XML → canonical |
| **EU Clinical Trials Register (EudraCT, legacy)** | `https://www.clinicaltrialsregister.eu` | Portal | Sanctioned search/export + record link-out |
| **EU CTIS (EU CT Number)** | `https://euclinicaltrials.eu` | Portal | Public search and record view; programmatic access via supported export; link-out always provided |
| **WHO ICTRP** | `https://trialsearch.who.int` · data feeds under agreement | Licensed | Cross-registry search where an access agreement exists; otherwise aggregate through primary registries |
| **DRKS** (Germany) | `https://drks.de` | Portal | Export / record parsing within terms |
| **ANZCTR** (Australia / NZ) | `https://www.anzctr.org.au` | Portal | Record deep links; export where offered |
| **CTRI** (India) | `https://ctri.nic.in` | Portal | Deep links; search assistance |
| **ChiCTR** (China) | `https://www.chictr.org.cn` | Portal | Deep links |
| **jRCT** (Japan) | `https://jrct.niph.go.jp` | Portal | Deep links |
| **ReBEC** (Brazil), **PACTR** (Pan-Africa), **IRCT** (Iran), **TCTR** (Thailand), **CRIS** (Korea), **LBCTR** (Lebanon), **SLCTR** (Sri Lanka) | National portals | Portal | Deep-link adapters; monitored for API availability |

WHO ICTRP is an aggregation platform, not a primary registry. Registries without an API are represented honestly: results link to the primary record, and no content is claimed that the source does not expose.

### 19.2 Tools

#### Primitive tools

| Tool | Inputs → Output | Endpoint / basis |
|---|---|---|
| `search_trials` | Full query grammar → records, facets, total, next page | `GET /studies` |
| `count_trials` | Query → total only | `GET /studies?countTotal=true&pageSize=0` |
| `search_trials_geo` | Lat/lon, radius, filters → records with distance | `filter.geo` |
| `get_trial_record` | `nctId` → full canonical `TrialRecord` | `GET /studies/{nctId}` |
| `get_trial_sections` | `nctId`, modules[] → selected modules only | `fields` projection |
| `get_trial_results` | `nctId` → participant flow, baseline, outcome measures, adverse events | `resultsSection` |
| `get_trial_history` | `nctId` → versions with changed fields | History feed / snapshot diff |
| `get_study_documents` | `nctId` → protocol, SAP, ICF URLs and dates | `documentSection` |
| `list_field_metadata` | → data-element schema | `GET /studies/metadata` |
| `get_search_areas` / `get_enums` | → searchable areas / enumerations | `/studies/search-areas`, `/studies/enums` |
| `get_field_value_stats` / `get_field_size_stats` | Field, query → distributions | `/stats/field/values`, `/stats/field/sizes` |
| `get_registry_version` | → data timestamp, API version | `GET /version` |
| `isrctn_search` / `isrctn_get` | Query / ID → normalised records | ISRCTN API |
| `euctr_search` / `ctis_search` | Query → records or deep links | Portal adapters |
| `ictrp_search` | Query → cross-registry hits | Where licensed |
| `registry_deeplink` | Any registry ID → canonical URL | Registry rules |

#### Composite tools

| Tool | Inputs → Output |
|---|---|
| `cross_registry_resolve` | Any identifier (NCT, EudraCT, EU CT, ISRCTN, CTRI, JPRN, org ID) → all known registry IDs with confidence |
| `find_duplicate_registrations` | Trial or query → likely duplicate registrations across registries (title, sponsor, design, dates similarity) |
| `compare_trials` | NCT IDs[] → aligned matrix of design, arms, interventions, endpoints, eligibility, sites, status; missing fields explicit |
| `find_similar_trials` | NCT ID or protocol text → ranked similar trials by condition, intervention, design and endpoint similarity |
| `expand_condition_search` | Condition text → synonym-expanded query (MeSH, MONDO, ICD, brand/INN) run across registry fields |
| `get_trial_locations_geocoded` | NCT IDs → facilities with coordinates, status, country, de-duplicated facility names |
| `trial_publication_linkage` | NCT ID → publications (referencesModule + PubMed secondary-ID links + Crossref and Europe PMC text-mined links) |
| `trial_drug_linkage` | NCT ID → resolved drugs (RxCUI, UNII, ChEMBL) and label/approval status |
| `trial_target_linkage` | NCT ID → molecular targets via drug → ChEMBL mechanism → gene |
| `investigator_activity_profile` | Name/organisation → trial roles over time, linked NPI/ORCID |
| `monitor_trial` | Trial or saved query → standing subscription producing change events (read-only) |

#### Derived tools

| Tool | Fields used | Output |
|---|---|---|
| `extract_eligibility_structured` | `eligibilityCriteria`, age, sex, healthy volunteers | Parsed criteria tree: inclusion/exclusion, age, sex, lab cutoffs (normalised units), performance status, prior therapy lines, washout, CNS metastases, autoimmune and infection exclusions, contraception; each rule linked to source sentence; reviewable |
| `eligibility_overlap_matrix` | Structured criteria across NCT IDs / protocol | Criterion-by-criterion matrix with agreement, stricter/looser flags |
| `score_eligibility_restrictiveness` | Structured criteria + disease reference distributions | 0–100 score, top drivers of screen failure, relaxation suggestions for human review |
| `compute_recruitment_metrics` | `enrollmentInfo`, `startDateStruct`, `primaryCompletionDateStruct` / `completionDateStruct`, `locations[]` (active facilities), `overallStatus` | Enrolment window (months), active sites, patients/site, **recruitment rate** (patients per site per month), overall rate (patients per month), enrolment type (actual vs estimated), data-quality flags |
| `benchmark_enrollment` | AACT snapshot cohort by condition + phase + region + sponsor class | Percentile bands (p10/p25/p50/p75/p90) for patients/site/month, sites, duration, sample size; cohort size and snapshot date |
| `forecast_enrollment` | Target N, site count and activation schedule, benchmark distribution | Probabilistic completion-date range (Poisson–Gamma model) with assumptions; labelled Estimate |
| `site_saturation_index` | Concurrent recruiting trials in condition per facility / city / country, enrolment demand | 0–100 saturation score; competing trials per facility; estimated competing demand |
| `site_density_map` | Condition + region → facility counts and competing trials per site, geographic dispersion | Map layer data |
| `results_reporting_compliance` | Primary completion date, `resultsFirstPostDateStruct`, FDA-regulated flags | Days from completion to results posting; overdue flag vs 12-month expectation; sponsor-level rates (research signal, not a legal determination) |
| `sponsor_portfolio_analysis` | Sponsor → all trials | Matrix by phase, condition, status, velocity; pipeline concentration |
| `readout_horizon` | Primary completion dates of active Phase 2/3 trials in the space | Gantt of expected readouts over 6–36 months with sponsor and phase |
| `termination_analysis` | `overallStatus` ∈ terminated/withdrawn/suspended + `whyStopped` | Reason taxonomy (efficacy/futility, safety, accrual, business, regulatory, other), rates with Wilson intervals, achieved-enrolment %, phase-transition attrition |
| `participant_flow_attrition` | `participantFlowModule` | Screen-failure %, arm completion %, dropout % by reason (adverse event vs subject withdrawal vs lost to follow-up) |
| `endpoint_benchmark` | Primary/secondary outcomes by condition + phase | Ranked endpoint families (OS, PFS, ORR, HbA1c, etc.) with prevalence and median timeframes; novel-endpoint flags |
| `endpoint_taxonomy_analysis` | Outcomes text | Endpoint family classification (terminology-linked), measure types, timeframes |
| `design_pattern_analysis` | Design modules across cohort | Distributions of allocation, masking, model, arms, comparator types, placebo prevalence |
| `comparator_landscape` | Arms/interventions across cohort | Active comparators and standard-of-care usage by line and country |
| `sample_size_benchmark` | `enrollmentInfo` across cohort | Distribution of planned vs actual enrolment, overshoot/undershoot rates |
| `protocol_amendment_summary` | Record history diffs | Human-readable change log: endpoints, enrolment, eligibility, dates, status |
| `status_timeline` | Version history | Timeline of status changes, date slips, enrolment revisions |
| `time_to_first_posting` | Dates | Registration lag relative to study start (prospective registration rate) |
| `geographic_dispersion_index` | Locations | Concentration of sites by country/city (e.g., Herfindahl) |
| `adverse_event_rate_extraction` | `adverseEventsModule` | Serious and other event rates by arm and organ system (descriptive) |
| `trial_phase_transition_stats` | Cohort by drug/class/indication | Observed progression and attrition across phases |
| `collaborator_network` | Sponsors and collaborators | Co-sponsorship graph for sponsor strategy mapping |

**Business value highlights:** feasibility planners benchmark realistic accrual and immediately see whether a timeline is achievable; protocol authors see restrictive criteria before screen failures happen; competitive intelligence teams see readout timing and sponsor crowding; transparency and quality teams see reporting-lag patterns.

---

## 20. DOMAIN 2 — LITERATURE AND SCHOLARLY GRAPH (`s02_literature`)

### 20.1 Sources

#### 20.1.1 NCBI E-utilities (PubMed, PMC and every Entrez database)

**Base URL:** `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/` · **Access:** Key-opt (≈3 requests/s anonymous, ≈10/s with key; `tool` and `email` parameters expected) · **Docs:** `https://www.ncbi.nlm.nih.gov/books/NBK25501/`

| Endpoint | Returns | Use |
|---|---|---|
| `esearch.fcgi` | ID lists for any Entrez database (`pubmed`, `pmc`, `gene`, `protein`, `clinvar`, `gds`, `sra`, `mesh`, `taxonomy`, `biosample`, `books`, `medgen`, `snp`, `omim` where available) with full query syntax (`[MeSH Terms]`, `[tiab]`, `[pt]`, date ranges, history server) | Universal search entry; one API serves literature, gene, variant and dataset servers; yearly facets via date-range count queries |
| `esummary.fcgi` | Document summaries | Result lists, quick facets |
| `efetch.fcgi` | Full records (PubMed XML/MEDLINE; PMC full-text XML for open subset) | Evidence extraction input |
| `elink.fcgi` | Linked records (pubmed↔pmc, `pubmed_pubmed` related, `pubmed_pubmed_citedin`, links to other databases) | Citation chasing, related papers, trial↔paper links |
| `einfo.fcgi` | Database field and link metadata | Query-builder schema |
| `epost.fcgi` | Upload ID sets (WebEnv / query_key) | Large-corpus workflows (screening sets) |
| `espell.fcgi` | Spelling suggestions | Query assist |
| `ecitmatch.fcgi` | Citation strings → PMIDs | Reference-list resolution from documents |
| `egquery.fcgi` | Hit counts across all databases | Landscape overview |

**Returned PubMed fields:** `PMID`, `PMCID`, `DOI`, `ArticleTitle`, structured `AbstractText` (labelled sections), `AuthorList` (names, affiliations, ORCID where present), `Journal`, `PubDate`, `PublicationTypeList` (Randomized Controlled Trial, Meta-Analysis, Systematic Review, Practice Guideline, Review, Retracted Publication…), `MeshHeadingList` (descriptor, qualifier, major-topic flag), `ChemicalList`, `DataBankList` (accession numbers incl. NCT IDs), `GrantList`, `CommentsCorrectionsList` (retractions, errata), `ReferenceList`.

#### 20.1.2 PMC services

| Service | Base URL | Returns |
|---|---|---|
| PMC ID Converter | `https://pmc.ncbi.nlm.nih.gov/tools/idconv/api/v1/articles/` | PMID ↔ PMCID ↔ DOI mappings |
| PMC Open Access service | `https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi` | OA package and licence for an article |
| BioC PMC OA API | `https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/pmcoa.cgi/BioC_json/{id}/unicode` | Machine-readable full text: sections (INTRO, METHODS, RESULTS, DISCUSS, TABLE, FIG), offsets |
| PubTator 3 | `https://www.ncbi.nlm.nih.gov/research/pubtator3-api/` | Entity annotations (genes, diseases, chemicals, variants, species, cell lines) and relations |
| iCite | `https://icite.od.nih.gov/api/pubs` | Citation counts, Relative Citation Ratio, expected citations per year, citing/cited lists, clinical-trial-citation flags |

#### 20.1.3 Europe PMC

**Base URL:** `https://www.ebi.ac.uk/europepmc/webservices/rest/` · **Access:** Open · **Pagination:** `cursorMark`

| Endpoint | Returns | Use |
|---|---|---|
| `/search` | 40M+ records including preprints, patents, guidelines; query syntax `AUTH:`, `DOI:`, `PMID:`, `IN_EPMC:y`, `OPEN_ACCESS:y`, `SRC:MED/PPR/PAT`, `PUB_TYPE:` ; `resultType=core` for abstracts and metadata | Primary European search; preprint coverage |
| `/{source}/{id}/fullTextXML` | JATS XML full text (OA subset) | Section-level evidence extraction |
| `/{source}/{id}/citations` · `/references` | Citation graph edges | Snowballing, networks |
| `/{source}/{id}/databaseLinks` | Links to biological databases and data accessions | Dataset discovery |
| `/{source}/{id}/textMinedTerms` | Text-mined genes, proteins, diseases, chemicals, organisms, GO terms | Pre-tagging entities |
| `/{source}/{id}/supplementaryFiles` | Supplementary files (OA) | Data extraction |
| `https://www.ebi.ac.uk/europepmc/annotations_api/` | Annotations by article or entity | Entity-centric search |
| `/profile` | Index statistics | Coverage context |

#### 20.1.4 Crossref

**Base URL:** `https://api.crossref.org` · **Access:** Open (polite pool via `mailto`; Plus tier optional) · **Pagination:** `cursor`

| Endpoint | Returns |
|---|---|
| `/works` | Search and filter works: `from-pub-date`, `type`, `issn`, `funder`, `license.url`, `has-references`, `update-type` (retraction, correction, expression of concern), `clinical-trial-number` assertions; `select` projection |
| `/works/{doi}` | Full metadata: title, container, authors (ORCID), funders and award numbers, licences, references, relations (`is-preprint-of`, `has-preprint`, `is-corrected-by`), update notices |
| `/journals/{issn}/works`, `/funders`, `/members`, `/prefixes`, `/types`, `/licenses` | Venue, funder and publisher entities |

Retraction and correction data (including the Retraction Watch dataset now distributed through Crossref) are exposed through `update-to` relations and filters.

#### 20.1.5 OpenAlex

**Base URL:** `https://api.openalex.org` · **Access:** Key-opt (identify with email / free key; large daily allowance) · **Pagination:** cursor

| Endpoint | Returns |
|---|---|
| `/works` | Works with `cited_by_count`, `counts_by_year`, `referenced_works`, `related_works`, `authorships` (institutions, countries), `topics`, `primary_location`, `open_access` (status, URL), `fwci`, `abstract_inverted_index`, `grants`; `group_by` for instant bibliometrics; `filter` on any field |
| `/authors` | Works count, citations, h-index, i10-index, 2-year mean citedness, affiliations over time, topics |
| `/institutions`, `/sources`, `/publishers`, `/funders`, `/topics` (domains → fields → subfields → topics), `/keywords` | Entity records and aggregates |
| `/autocomplete/{entity}` | Typeahead |

#### 20.1.6 Semantic Scholar

**Base URLs:** `https://api.semanticscholar.org/graph/v1`, `https://api.semanticscholar.org/recommendations/v1`, `https://api.semanticscholar.org/datasets/v1` · **Access:** Key-opt (key for higher limits)

| Endpoint | Returns |
|---|---|
| `/paper/{id}` · `POST /paper/batch` | Fields selectable: `title`, `abstract`, `tldr`, `year`, `venue`, `externalIds`, `citationCount`, `influentialCitationCount`, `fieldsOfStudy`, `citations`, `references`, `embedding` (SPECTER) |
| `/paper/search` · `/paper/search/bulk` | Relevance and bulk search |
| `/paper/{id}/citations` · `/references` | Edges with contexts and intents |
| `/author/{id}` · `/author/search` · `POST /author/batch` | Author metrics and papers |
| `/recommendations/v1/papers` | Recommendations from positive/negative seeds |
| `/datasets/v1` | Bulk release snapshots |

#### 20.1.7 Open-access discovery

| Source | Base URL | Endpoint | Access | Returns |
|---|---|---|---|---|
| **Unpaywall** | `https://api.unpaywall.org/v2` | `GET /{doi}?email=` | Open | `is_oa`, `oa_status`, `best_oa_location` (PDF URL, licence, version), all OA locations, repository copies |
| **CORE** | `https://api.core.ac.uk/v3` | `/search/works`, `/works/{id}`, `/search/outputs` | Key-req | OA corpus search and full text |
| **DOAJ** | `https://doaj.org/api` | `/search/articles/{query}` | Open | OA journal and article metadata |
| **bioRxiv / medRxiv** | `https://api.biorxiv.org` | `/details/{server}/{interval}` | Open | Preprint metadata, versions, published-DOI links |

#### 20.1.8 Research funding

| Source | Base URL | Endpoint | Access | Returns |
|---|---|---|---|---|
| **NIH RePORTER** | `https://api.reporter.nih.gov/v2` | `POST /projects/search`, `/publications/search` | Open | Funded projects, PIs, organisations, award amounts, linked publications |

#### 20.1.9 Publisher full text (licensed)

Per-publisher text-and-data-mining agreements and APIs (Elsevier, Springer Nature, Wiley, and others). All access is checked against the tenant's licence entitlements; content is never cached beyond the licence.

### 20.2 Tools

#### Primitive tools

| Tool | Inputs → Output | Source |
|---|---|---|
| `search_pubmed` | Query, filters (type, date, MeSH, language) → PMIDs, summaries, facets | `esearch` + `esummary` |
| `search_epmc` | Query → records incl. preprints | Europe PMC `/search` |
| `search_openalex` | Filter expression → works and aggregates | OpenAlex `/works` |
| `search_semantic_scholar` | Query → papers with TLDR | S2 `/paper/search` |
| `search_crossref` | Query / filter → works | Crossref `/works` |
| `search_core` | Query → OA works | CORE |
| `get_publication` | PMID / DOI / PMCID → canonical `Publication` (abstract structured, MeSH, grants, publication types, linked NCT IDs) | PubMed, Crossref |
| `get_fulltext` | ID → structured OA full text (BioC / JATS) with licence check | PMC BioC, Europe PMC, Unpaywall |
| `get_citations` / `get_references` / `get_related` | ID → edges | Europe PMC, `elink`, OpenAlex, S2 |
| `get_text_mined_entities` | ID → genes, diseases, chemicals, variants with offsets | Europe PMC, PubTator 3 |
| `resolve_doi` | DOI → metadata, licence, relations | Crossref |
| `resolve_citation_string` | Reference text → PMID/DOI | `ecitmatch`, Crossref |
| `resolve_id_triple` | PMID/PMCID/DOI conversion | PMC ID converter |
| `get_oa_locations` | DOI → legal OA copies | Unpaywall, CORE |
| `get_citation_metrics` | PMID → RCR, citation counts | iCite |
| `search_funded_projects` | Query → NIH grants and linked outputs | RePORTER |
| `search_preprints` | Query → preprints and their published versions | bioRxiv/medRxiv, Europe PMC |
| `resolve_author` / `resolve_institution` | Name → ORCID/OpenAlex/ROR IDs | OpenAlex, ORCID, ROR |

#### Composite tools

| Tool | Output |
|---|---|
| `federated_search` | One query across PubMed, Europe PMC, OpenAlex, Semantic Scholar with PMID/DOI/title-fuzzy deduplication and per-source provenance |
| `deduplicate_corpus` | Merged corpus with duplicate clusters and rationale |
| `build_citation_network` | Forward and backward edges from S2 + OpenAlex + Europe PMC; filter by influence |
| `snowball_references` | Backward and forward snowballing rounds from seed papers with stopping rules |
| `mesh_query_expansion` | Topic → MeSH descriptors, entry terms, narrower terms → PubMed query blocks |
| `systematic_search_strategy` | PICO → multi-database strategies with per-database counts and syntax, ready for documentation |
| `retraction_status_check` | Works → retracted / corrected / expression of concern, with notice DOIs |
| `preprint_resolution` | Preprint → published version and differences in abstract |
| `trial_publication_linkage` | NCT → papers (see §19) |
| `entity_to_literature` | Entity (drug, gene, disease) → top papers with co-mentions |

#### Derived tools

| Tool | Method |
|---|---|
| `publication_trend_analysis` | Yearly counts via `esearch` date facets and OpenAlex `counts_by_year`; 3- and 5-year CAGR; acceleration; preprint-to-peer-review ratio |
| `research_momentum_index` | Combines publication growth, citation acceleration, funded-project growth and trial activity into a momentum score for a target, biomarker or modality |
| `kol_influence_score` | Indication-specific score: first/senior-author publications in the MeSH area (last 5 years), RCT and guideline authorship, Field-Weighted Citation Impact, h-index, active PI trial count (links to trial-registry) |
| `author_network_map` / `institution_collaboration_map` | Co-authorship and institutional graphs with centrality |
| `trial_reporting_gap_analysis` | For completed trials: time-to-publication lag, "dark trial" flag (completed > 24 months, no results and no publication), registered primary endpoint vs published abstract primary outcome (switching candidates for review) |
| `extract_study_characteristics` | Design, N, arms, population, outcomes from abstract / full text; reviewable |
| `extract_pico_effect_matrix` | Population, intervention, comparator, outcome and reported statistics (HR, OR, RR, medians, 95% CI, p) in a typed schema |
| `abstract_structuring` | IMRaD parsing of unstructured abstracts |
| `screening_prioritisation` | Relevance ranking for title/abstract screening with active-learning re-ranking; human decision mandatory |
| `screening_agreement` | Cohen's kappa between reviewers, conflict list |
| `evidence_gap_matrix` | Population × intervention × outcome coverage grid showing evidence density and gaps |
| `publication_lag_metrics` | Submission-to-publication lags where data available |
| `journal_landscape` | Venue distribution for a topic (counts, OA share) |
| `citation_context_analysis` | Support / contrast / mention classification from S2 citation intents |
| `funding_landscape` | Funded-project counts, amounts and institutions for a topic |

---

## 21. DOMAIN 3 — EVIDENCE AND GUIDELINES (`s03_evidence_guidelines`)

### 21.1 Sources

| Source | Base / access | Access class | Returns |
|---|---|---|---|
| **NICE** syndication | `https://api.nice.org.uk` | Key-req | Guidance metadata, recommendations, indicators, pathways |
| **WHO IRIS and guideline repository** | `https://iris.who.int`, `https://www.who.int/publications/who-guidelines` | Open / Portal | WHO guidelines, metadata; OAI-PMH harvesting |
| **AHRQ** | `https://www.ahrq.gov`, CDS Connect | Open / Portal | Evidence reports, CDS artifacts |
| **USPSTF ePSS API** | `https://data.uspreventiveservicestaskforce.org/api` | Key-req | Preventive-service recommendations by age, sex, risk |
| **Guidelines International Network (G-I-N)** | `https://g-i-n.net/library` | Portal | Guideline library index |
| **SIGN, CDC, ESC/ASCO/ESMO and other societies** | Publisher portals | Portal / Licensed | Society guidelines (per-licence reproduction rights) |
| **GRADE / MAGICapp structured exports** | `https://app.magicapp.org` | Customer / Licensed | Structured recommendations and evidence profiles |
| **Cochrane Library** | `https://www.cochranelibrary.com` | Licensed | Systematic reviews (metadata also reachable through PubMed and Crossref) |
| **PubMed publication-type filters** | via E-utilities | Key-opt | `Practice Guideline`, `Guideline`, `Systematic Review`, `Meta-Analysis` retrieval |
| **PROSPERO** | `https://www.crd.york.ac.uk/prospero` | Portal | Registered systematic-review protocols (duplication checks) |
| **HTA agencies** (NICE TA, CADTH/CDA-AMC, IQWiG, HAS, PBAC) | Agency portals | Portal | Technology-assessment reports and decisions |

### 21.2 Tools

| Tool | Class | Output |
|---|---|---|
| `search_guidelines` | C | Federated guideline search with source and currency |
| `get_guideline_document` | P/C | Metadata, structure, recommendations |
| `search_uspstf` | P | Preventive recommendations |
| `search_cochrane` | P | Cochrane reviews (licence-gated) |
| `search_hta_reports` | C | HTA decisions and rationales across agencies |
| `search_review_registries` | P | PROSPERO and other protocol registries |
| `extract_recommendations` | D | Recommendation text, strength, evidence grade, population, linked evidence |
| `compare_guidelines` | D | Recommendation-by-recommendation alignment across bodies and countries; agreement/divergence flags |
| `recommendation_consensus_matrix` | D | Matrix across guidelines with consensus level |
| `guideline_currency_check` | C | Publication/update dates, review-due status, superseded flags |
| `evidence_table_builder` | D | Study rows × outcomes, GRADE-ready |
| `prisma_flow_tracker` | C | Identified / screened / eligible / included counts with reasons (project artifact) |
| `grade_summary` | D | Certainty framing across domains (risk of bias, inconsistency, indirectness, imprecision, publication bias); human-confirmed |
| `calculate_meta_analysis` | D | Fixed- and random-effects pooled estimate, Q, I², τ², prediction interval, Egger test, trim-and-fill; forest and funnel data (see §35) |
| `evaluate_comparator_vs_standard_of_care` | D | Compares a trial's control arm to current first/second-line recommendations for the country and indication; flags outdated comparators |
| `map_recommendation_to_trials` / `map_recommendation_to_publications` | C | Evidence behind a recommendation; trials testing it |
| `evidence_certainty_trend` | D | How recommendation strength changed across guideline versions |

---

## 22. DOMAIN 4 — DRUG, BIOLOGIC AND CHEMISTRY KNOWLEDGE (`s04_drug_knowledge`)

### 22.1 Sources

#### 22.1.1 openFDA (drug endpoints)

**Base URL:** `https://api.fda.gov` · **Access:** Key-opt (240 requests/min; ≈1,000/day anonymous, ≈120,000/day with key) · **Superpower:** `count=` aggregation on any field · **Docs:** `https://open.fda.gov/apis/`

| Endpoint | Returns | Use |
|---|---|---|
| `/drug/label.json` | SPL labels as JSON: `boxed_warning`, `indications_and_usage`, `dosage_and_administration`, `dosage_forms_and_strengths`, `contraindications`, `warnings_and_cautions`, `adverse_reactions`, `drug_interactions`, `use_in_specific_populations`, `pregnancy`, `pediatric_use`, `geriatric_use`, `overdosage`, `description`, `clinical_pharmacology`, `mechanism_of_action`, `pharmacokinetics`, `clinical_studies`, `how_supplied`, `openfda` (brand/generic name, RxCUI, UNII, NDC, application number, pharm class EPC/MoA/PE/CS), `effective_time`, `set_id`, `version` | Label retrieval, class-wide section mining |
| `/drug/drugsfda.json` | Applications (NDA, ANDA, BLA): sponsor, products, marketing status, TE codes, `submissions[]` (type, class code, status, status date, review priority), application documents | Approval timelines |
| `/drug/ndc.json` | National Drug Code directory: labeler, product type, dosage form, route, packaging, active ingredients and strength, marketing dates | Identifier resolution |
| `/drug/enforcement.json` | Recall enforcement reports: classification (I/II/III), reason, product description, distribution pattern, recalling firm, status, dates | Recall tracker |
| `/drug/shortages.json` | Drug shortage records: status, dosage form, reason, availability, resolution dates | Supply-risk analysis |
| `/other/substance.json`, `/other/unii.json` | Substance and UNII records | Identity resolution |
| `/other/nsde.json` | National Drug Code summary data | Product universe |

(Adverse-event endpoints are used by the Safety server, §23.)

#### 22.1.2 DailyMed

**Base URL:** `https://dailymed.nlm.nih.gov/dailymed/services/v2/` · **Access:** Open

| Endpoint | Returns |
|---|---|
| `/spls.json` · `.xml` | Search SPLs by `drug_name`, `labeler`, `ndc`, `rxcui`, `setid`, `drug_class`, `published_date` |
| `/spls/{setid}.xml` · `.json` | Full SPL document (HL7 SPL, LOINC-coded sections) |
| `/spls/{setid}/history.json` | Complete version history (`spl_version`, `published_date`) |
| `/spls/{setid}/media.json` · `/images` | Label images and attachments |
| `/spls/{setid}/packaging.json` | Packaging and NDC detail |
| `/drugnames.json`, `/drugclasses.json`, `/ndcs.json`, `/rxcuis.json`, `/uniis.json`, `/applicationnumbers.json` | Value sets and cross-reference lists |

DailyMed is authoritative for the **current** and **historical** label text and is the default source for label diffs.

#### 22.1.3 RxNorm / RxNav / RxClass

**Base URL:** `https://rxnav.nlm.nih.gov/REST/` · **Access:** Open (≈20 requests/s) · **Docs:** `https://lhncbc.nlm.nih.gov/RxNav/APIs/`

| Endpoint | Returns |
|---|---|
| `/rxcui.json?name=` | Name → RxCUI |
| `/drugs.json?name=` | Drug concepts grouped by term type |
| `/approximateTerm.json?term=` | Fuzzy match with scores |
| `/spellingsuggestions.json` | Spelling correction |
| `/rxcui/{rxcui}/allrelated.json` · `/related.json?tty=` | IN, PIN, MIN, BN, SCD, SBD, SCDC, DF relationships |
| `/rxcui/{rxcui}/allProperties.json` · `/properties.json` | Properties, codes (ATC, UNII, DrugBank cross-links, MeSH) |
| `/rxcui/{rxcui}/ndcs.json`, `/ndcstatus.json`, `/ndcproperties.json` | NDC mapping and status |
| `/brands.json`, `/rxcui/{rxcui}/historystatus.json` | Brand lookups; concept history (remapped, obsolete) |
| `/rxclass/class/byRxcui.json`, `/rxclass/classMembers.json`, `/rxclass/classTree.json` | ATC, EPC, MoA, VA, MeSH class assignments and hierarchies |

(The RxNav drug-interaction API has been withdrawn; interaction information is taken from label sections and, where licensed, an interaction knowledge base.)

#### 22.1.4 Chemistry and bioactivity

| Source | Base URL | Endpoints | Access | Returns |
|---|---|---|---|---|
| **PubChem PUG REST** | `https://pubchem.ncbi.nlm.nih.gov/rest/pug` (≈5 req/s) | `/compound/{name\|cid\|smiles\|inchikey}/property/{props}/JSON`, `/compound/cid/{cid}/synonyms`, `/xrefs/{type}`, `/classification`, `/assaysummary`, `/substance`, `/assay/aid/{aid}`, fast search (`fastidentity`, `fastsimilarity_2d`, `fastsubstructure`, `fastsuperstructure`) | Open | CID, formula, weight, canonical SMILES, InChIKey, XLogP, TPSA, H-bond donors/acceptors, rotatable bonds, bioassay summaries (IC50/EC50/Ki), registry IDs |
| **PubChem PUG-View** | `https://pubchem.ncbi.nlm.nih.gov/rest/pug_view/data/compound/{cid}/JSON` | Annotation headings | Open | Curated pharmacology, mechanism, clinical trial links, safety, spectral data |
| **ChEMBL** | `https://www.ebi.ac.uk/chembl/api/data/` | `/molecule`, `/mechanism`, `/target`, `/activity`, `/assay`, `/drug_indication`, `/drug_warning`, `/atc_classification`, `/document`, `/similarity/{smiles}/{pct}`, `/substructure/{smiles}`, `/image/{id}` | Open | `max_phase`, molecule type (small molecule, antibody, ADC, oligonucleotide, cell therapy), mechanism of action, action type, targets, `pchembl_value`, black-box warning, withdrawn flag and reason, indications by phase, drug warnings |
| **GSRS (NCATS)** | `https://gsrs.ncats.nih.gov/ginas/app/api/v1/substances` | `/search`, `/{uuid}`, `/{uuid}/structure` | Open | UNII, substance class, names, codes, relationships |
| **DrugCentral** | `https://drugcentral.org` | Open data / API | Open | Drug–target, indications, ATC, pharmacologic action |
| **DrugBank** | `https://go.drugbank.com` | Licensed API | Licensed | Interactions, ADMET, pathways |
| **IUPHAR / Guide to Pharmacology** | `https://www.guidetopharmacology.org/services` | `/targets`, `/ligands`, `/interactions` | Open | Target–ligand affinity, selectivity |

#### 22.1.5 Regulatory product databases

| Source | Base / access | Returns |
|---|---|---|
| **Health Canada Drug Product Database** | `https://health-products.canada.ca/api/drug/` — `drugproduct`, `activeingredient`, `company`, `status`, `form`, `route`, `schedule`, `therapeuticclass`, `packaging` | Open · Canadian products, ingredients, status |
| **EMA medicines data** | `https://www.ema.europa.eu/en/about-us/about-website/download-website-data-json-data-format` (JSON reports refreshed regularly) + EPAR documents | Portal · authorised medicines, orphan designations, EPARs, shortages, referrals |
| **FDA Orange Book / Purple Book** | `https://www.fda.gov/drugs/drug-approvals-and-databases/orange-book-data-files`, Purple Book downloads | Portal (bulk files) · patents, exclusivity, therapeutic equivalence, biologic reference products and biosimilars |
| **FDA GUDID / AccessGUDID** | `https://accessgudid.nlm.nih.gov/api/v3/devices/lookup.json?di=` | Open · device identifiers and attributes |
| **PatentsView** | `https://search.patentsview.org/api/v1/` | Key-req · US patents for compound/formulation landscape |
| **PMDA (Japan)** | `https://www.pmda.go.jp/english` | Portal · approvals and review reports |

### 22.2 Tools

#### Primitive tools

| Tool | Output | Source |
|---|---|---|
| `search_drugs` | Drug products/ingredients by name, class, NDC, indication | openFDA, DailyMed, RxNorm |
| `get_drug_label` / `get_label_section` | Current label or one section | DailyMed / openFDA |
| `get_label_history` | All versions with dates | DailyMed `/history` |
| `get_approval_history` | Applications, submissions, approval dates, priority/orphan/breakthrough flags | `drugsfda` |
| `get_ndc_info` / `resolve_ndc` | Package, labeler, status | `ndc`, RxNorm |
| `get_rxnorm_concept` | Concept, relations, properties | RxNav |
| `get_drug_classes` | ATC / EPC / MoA / VA classes | RxClass |
| `get_compound_profile` | Chemistry properties and identifiers | PubChem |
| `get_pubchem_annotations` | Curated pharmacology and safety text | PUG-View |
| `structure_search` | Similarity / substructure hits | PubChem, ChEMBL |
| `get_bioactivity_profile` | Targets, potencies, assays | ChEMBL |
| `get_mechanism_of_action` | Mechanism and action type | ChEMBL, IUPHAR |
| `get_substance_record` | UNII record | GSRS |
| `canada_drug_lookup` | Canadian product data | DPD |
| `get_eu_medicine` | EU authorisation, EPAR links, orphan status | EMA JSON |
| `get_shortages` | Shortage records | openFDA |
| `get_spl_media` | Label images | DailyMed |
| `get_device_identifier` | Device attributes | AccessGUDID |

#### Composite tools

| Tool | Output |
|---|---|
| `resolve_drug_identity` | **Flagship.** Any name, brand, INN, code (e.g., "Keytruda", "MK-3475") → RxCUI → UNII → ChEMBL ID → PubChem CID → ATC/EPC → NDCs → DailyMed SetIDs, with synonym bundle |
| `ingredient_decomposition` | Combination product → ingredient list (IN/PIN) with strengths |
| `brand_generic_crosswalk` | Brand ↔ generic ↔ biosimilar mapping |
| `therapeutic_class_rollup` | Drug → class membership across ATC/EPC/MoA and class siblings |
| `approval_timeline` | Cross-agency approval history (FDA, Health Canada, EMA) in one timeline |
| `market_availability_matrix` | Presence by country/region from product databases |
| `drug_to_trials` | Resolved drug → registered trials by phase and status |
| `drug_to_targets` | Drug → mechanism → gene targets and pathways |
| `mechanism_of_action_summary` | Combined PubChem + ChEMBL + label MoA synthesis with citations |
| `biosimilar_landscape` | Reference biologic → biosimilars (Purple Book) with approval dates |

#### Derived tools

| Tool | Method |
|---|---|
| `label_version_diff` | Section-by-section textual and structural diff between any two versions of a label; highlights new boxed warnings, dosing changes (renal/hepatic), new interactions, expanded or restricted indications |
| `label_section_compare` | Same section across drugs in a class (e.g., boxed warnings of two TKIs) |
| `boxed_warning_tracker` | Boxed-warning presence, text and change dates across a class over time |
| `class_label_mining` | Mine a section across all labels in a class (e.g., hepatotoxicity statements) with counts |
| `patent_exclusivity_snapshot` | Orange Book patents and exclusivity with expiry dates; loss-of-exclusivity horizon |
| `comparator_supply_risk_score` | Combines shortages, Class I/II recalls, number of NDC labelers and marketing status into a supply-chain risk score for a trial comparator |
| `druglikeness_profile` | Lipinski Rule of 5, Veber rules, QED, CNS MPO from PubChem/ChEMBL properties |
| `competitive_class_matrix` | Drugs in a class × approval date, indications, routes, boxed warnings, trials |
| `pipeline_stage_summary` | ChEMBL `max_phase` and registry trials aggregated by target or class |
| `dosage_form_route_availability` | Which forms and routes exist for an ingredient across markets |

---

## 23. DOMAIN 5 — SAFETY AND PHARMACOVIGILANCE (`s05_safety_pharmacovigilance`)

> Standing safeguard: every output from this server carries a non-removable notice that **spontaneous reports do not establish causation or incidence**, and that disproportionality statistics are screening statistics requiring qualified review. The platform does not replace a regulated pharmacovigilance system.

### 23.1 Sources

#### 23.1.1 openFDA safety and device endpoints

**Base URL:** `https://api.fda.gov` · **Access:** Key-opt

| Endpoint | Returns |
|---|---|
| `/drug/event.json` (FAERS) | `safetyreportid`, `receivedate`, `serious`, `seriousnessdeath`, `seriousnesshospitalization`, `seriousnesslifethreatening`, `seriousnessdisabling`, `occurcountry`, `primarysource.qualification`, `patient` (age, sex, weight), `patient.drug[]` (`medicinalproduct`, `drugcharacterization` 1=suspect 2=concomitant 3=interacting, `drugindication`, `drugdosagetext`, `openfda.*` RxCUI/UNII/generic name/pharm class), `patient.reaction[]` (`reactionmeddrapt`, `reactionoutcome`). `count=` returns term frequencies |
| `/drug/enforcement.json` | Drug recalls (see §22) |
| `/device/event.json` (MAUDE) | Device malfunction/injury/death reports: device, manufacturer, event type, patient problems, narratives |
| `/device/recall.json`, `/device/enforcement.json` | Device recalls and enforcement actions |
| `/device/510k.json`, `/device/pma.json`, `/device/classification.json`, `/device/udi.json`, `/device/registrationlisting.json` | Clearances, approvals, product codes, identifiers, establishments |
| `/food/enforcement.json`, `/food/event.json` | Food and supplement recalls and adverse events |
| `/animalandveterinary/event.json`, `/tobacco/problem.json` | Veterinary and tobacco reports |

#### 23.1.2 Other safety sources

| Source | Access | Returns |
|---|---|---|
| **FDA MedWatch / Drug Safety Communications** | Portal | Safety announcements; ingested with licence-aware parsing |
| **EudraVigilance public ADR reports** (`adrreports.eu`) | Portal | Public line listings and aggregate tables for EU |
| **VigiAccess / WHO-UMC** | Portal | Global reporting summaries |
| **MHRA Yellow Card public data** | Portal | UK reports (interactive drug analysis prints) |
| **Health Canada Canada Vigilance** | Open data download | Canadian adverse reaction database |
| **ClinicalTrials.gov results adverse events** | Open | Controlled-trial adverse event tables (via trial-registry) |
| **MedDRA** | Licensed | Preferred terms, SOC hierarchy, SMQs for term grouping |

### 23.2 Tools

#### Primitive and composite tools

| Tool | Class | Output |
|---|---|---|
| `search_faers` | P | Reports by drug/reaction/date/country with counts |
| `faers_count_summary` | P+D | Reaction counts and time series via `count=` |
| `get_device_events` | P | MAUDE reports by device/product code |
| `get_device_clearances` | P | 510(k), PMA, classification |
| `get_recalls` | P | Drug/device/food recalls with class and reason |
| `get_safety_communications` | C | Safety notices across FDA/EMA/MHRA/Health Canada |
| `get_boxed_warning_history` | C | Boxed warning presence and changes (links to drug-knowledge) |
| `get_trial_adverse_events` | C | Controlled-trial adverse events from posted results (links to trial-registry) |
| `meddra_term_lookup` | P | PT/LLT/HLT/SOC/SMQ resolution (licensed) |
| `monitor_safety_feed` | C | Standing subscription for recalls, communications, label safety changes |

#### Derived tools

| Tool | Method |
|---|---|
| `disproportionality_signal` | Builds the 2×2 contingency table from `count=` queries (a: drug & event; b: drug & other events; c: other drugs & event; d: other drugs & other events), restricted to suspect-drug reports; computes **PRR**, **ROR** with 95% CI, χ² with Yates correction, and **IC₀₂₅** (Bayesian information component). Screening statistic with mandatory banner |
| `faers_time_series` | Report counts over time normalised for reporting volume; stimulated-reporting flags (publicity/litigation spikes) for review |
| `faers_reporting_context` | Reporter type, seriousness, outcome, country, age and sex distributions for a drug-event pair |
| `adverse_event_comparison` | Class comparison of reaction profiles across drugs |
| `recall_timeline` | Recall events by class and reason over time for a product or labeler |
| `signal_digest` | Quarterly digest combining label changes, recalls, shortages, communications and descriptive counts |
| `device_event_profile` | MAUDE event types, patient problems and manufacturer distributions |
| `label_safety_change_detector` | Detects safety-relevant label changes (new warnings, new contraindications) between versions |
| `trial_vs_spontaneous_comparison` | Side-by-side of controlled-trial adverse event rates and spontaneous reporting patterns, with explicit non-comparability notes |

---

## 24. DOMAIN 6 — REGULATORY INTELLIGENCE (`s06_regulatory_intelligence`)

### 24.1 Sources

| Source | Base / access | Access | Returns |
|---|---|---|---|
| **FDA guidance documents** | `https://www.fda.gov/regulatory-information/search-fda-guidance-documents` | Portal | Guidance metadata, topics, dates, docket numbers; document ingestion |
| **FDA Drugs@FDA review documents** | via `drugsfda` links | Portal | Approval letters, reviews, labels |
| **ICH guidelines** | `https://www.ich.org/page/ich-guidelines` | Portal | E6(R3), E8(R1), E9, E9(R1), E17, M11, M14, Q, S, M-series |
| **EMA** | EMA JSON data + EPAR + scientific guidelines | Portal | Assessments, guidelines, procedures, orphan and paediatric plans |
| **MHRA / TGA / Health Canada / PMDA / NMPA / CDSCO** | Agency portals and open-data downloads | Portal | Notices, approvals, guidance |
| **Federal Register API** | `https://www.federalregister.gov/api/v1/documents.json` | Open | FDA notices, rules, dockets |
| **openFDA drug/device approvals** | `https://api.fda.gov` | Key-opt | Approvals and clearances (see §22–23) |
| **ClinicalTrials.gov FDAAA fields** | trial-registry | Open | Regulated-product flags for compliance analyses |
| **ICH M11 template (CeSHarP)** | ICH | Portal | Structured protocol template for completeness checks |

### 24.2 Tools

| Tool | Class | Output |
|---|---|---|
| `search_regulatory_guidance` | C | Guidance across FDA/EMA/ICH/MHRA/TGA/HC/PMDA by topic, product type, date |
| `get_guidance_document` | P | Metadata, sections, supersedes/superseded-by |
| `get_federal_register_notices` | P | Notices and dockets |
| `get_ema_assessment_summary` | P/C | EPAR key sections (indication, benefit-risk, conditions) |
| `track_regulatory_updates` | C | Standing monitor by topic or product |
| `compare_regulatory_requirements` | D | Side-by-side requirements across agencies for a topic |
| `check_protocol_ich_m11_compliance` | D | Audits an uploaded protocol against the ICH M11 template sections and produces a completeness scorecard with missing/weak sections |
| `check_ich_e6_quality_by_design` | D | Checks quality-by-design elements and critical-to-quality factors coverage |
| `approval_pathway_summary` | C | Expedited programmes (breakthrough, fast track, priority review, accelerated approval, orphan, PRIME) status for a product where public |
| `paediatric_plan_status` | C | Paediatric investigation plan / study requirements public status |
| `regulatory_timeline_for_product` | C | Approvals, designations, major label events across agencies |

---

## 25. DOMAIN 7 — DISEASE, GENE, PROTEIN AND BIOMARKER (`s07_disease_biomarker`)

### 25.1 Sources

| Source | Base URL | Key endpoints | Access | Returns |
|---|---|---|---|---|
| **Open Targets Platform** | `https://api.platform.opentargets.org/api/v4/graphql` | GraphQL: `target(ensemblId)`, `disease(efoId)`, `drug(chemblId)`, `search`, `associatedDiseases`, `associatedTargets` | Open | Association scores overall and by datatype (genetic association, somatic mutation, known drug, affected pathway, RNA expression, literature, animal model), tractability by modality (small molecule, antibody, PROTAC, other), safety liabilities, tissue expression, known drugs with phase, pharmacogenomics, mouse phenotypes |
| **UniProt** | `https://rest.uniprot.org` | `/uniprotkb/search`, `/uniprotkb/{acc}.json`, `/idmapping/run` + `/status/{id}` + `/results/{id}`, `/proteomes`, `/uniref` | Open | Function, catalytic activity, subcellular location, domains, variants, PTMs, cross-references (PDB, AlphaFold, Reactome), disease associations |
| **Ensembl REST** | `https://rest.ensembl.org` (≈15 req/s) | `/lookup/id/{id}`, `/lookup/symbol/{species}/{symbol}`, `/xrefs/id`, `/vep/{species}/hgvs/{hgvs}`, `/vep/{species}/id/{rsid}`, `/homology/id`, `/phenotype/gene`, `/sequence/id`, `/overlap/region`, `/variation/{species}/{id}` | Open | Coordinates, transcripts, exons, variant consequences (SIFT, PolyPhen, CADD), orthologues, phenotypes |
| **NCBI Gene / ClinVar / MedGen / dbSNP** | E-utilities (`db=gene`, `clinvar`, `medgen`, `snp`) and NCBI Datasets `https://api.ncbi.nlm.nih.gov/datasets/v2/` | `esummary`, `efetch`, Datasets gene endpoints | Key-opt | Gene summaries, RefSeq, ClinVar clinical significance (pathogenic … VUS), review status (stars), conditions, submitters |
| **gnomAD** | `https://gnomad.broadinstitute.org/api` (GraphQL) | `gene`, `variant`, `region` | Open | Allele frequencies, population frequencies, constraint (pLI, LOEUF, missense Z) |
| **GWAS Catalog** | `https://www.ebi.ac.uk/gwas/rest/api` | `/associations`, `/studies`, `/singleNucleotidePolymorphisms`, `/efoTraits` | Open | Trait–variant associations with p-values, effect sizes, cohorts |
| **GTEx** | `https://gtexportal.org/api/v2` | `/expression/medianGeneExpression`, `/association/singleTissueEqtl` | Open | Tissue expression and eQTLs |
| **Human Protein Atlas** | `https://www.proteinatlas.org/api` · `/{ensembl}.json` | Search and gene JSON | Open | Tissue/cell protein expression, pathology and prognostic data |
| **Monarch Initiative** | `https://api-v3.monarchinitiative.org/v3/api` | `/entity/{id}`, `/search`, `/association`, `/semsim/compare`, `/semsim/search` | Open | Gene–disease–phenotype edges across species, semantic similarity |
| **OLS4** (EBI) | `https://www.ebi.ac.uk/ols4/api` | `/search`, `/ontologies/{ont}/terms`, `/terms/{iri}/children`, `/ancestors`, `/hierarchicalDescendants` | Open | MONDO, DOID, HPO, EFO, GO, ChEBI, OBI hierarchies, synonyms, cross-references |
| **HPO** | `https://ontology.jax.org/api/hp` | `/terms/{id}`, `/search` | Open | Phenotype terms and disease annotations |
| **Orphanet / Orphadata** | `https://api.orphacode.org`, `https://www.orphadata.com` | Nomenclature, epidemiology, genes, phenotypes | Key-req (token) | Rare disease codes, prevalence, inheritance, gene associations |
| **Reactome** | `https://reactome.org/ContentService`, `https://reactome.org/AnalysisService` | `/data/pathways/low/entity/{id}`, `/data/query/{id}`, `POST /identifiers/` | Open | Pathways, hierarchy, participants, over-representation analysis (p, FDR) |
| **STRING** | `https://string-db.org/api` | `/json/network`, `/json/interaction_partners`, `/json/enrichment` | Open | Protein interaction networks and functional enrichment |
| **ClinPGx (PharmGKB)** | `https://api.clinpgx.org` | `/data/gene`, `/data/drug`, `/data/clinicalAnnotation` | Open (terms) | Pharmacogenomic annotations and guideline levels |
| **DGIdb** | `https://dgidb.org/api/graphql` | `genes`, `drugs` | Open | Drug–gene interactions and druggability categories |
| **DisGeNET** | `https://www.disgenet.org/api` | Gene/variant–disease | Licensed | Curated and text-mined associations |
| **MeSH** | `https://id.nlm.nih.gov/mesh` | `/lookup/descriptor?label=`, `/lookup/term`, SPARQL `/sparql` | Open | Descriptors, tree numbers, entry terms, qualifiers |

### 25.2 Tools

#### Primitive tools

| Tool | Output | Source |
|---|---|---|
| `search_disease` / `get_disease_entity` | Disease record, synonyms, xrefs, hierarchy | OLS4, Monarch, MeSH, Orphanet |
| `get_disease_phenotype_profile` | HPO phenotypes with frequencies, inheritance | Monarch, HPO, Orphanet |
| `get_rare_disease_profile` | ORPHA code, prevalence, genes, age of onset | Orphadata |
| `search_gene` / `get_gene_record` | Gene summary, symbols, IDs, locus | NCBI Gene, Ensembl |
| `get_protein_record` | Function, domains, location, variants | UniProt |
| `get_variant_annotation` | Consequence, pathogenicity predictors, frequency, ClinVar status | Ensembl VEP, ClinVar, gnomAD |
| `get_target_disease_association` | Score and evidence by datatype | Open Targets |
| `get_target_tractability` | Modality-specific tractability buckets | Open Targets |
| `get_target_safety_liabilities` | Known safety events by organ system and context | Open Targets |
| `get_tissue_expression` | RNA/protein expression by tissue | GTEx, HPA, Open Targets |
| `get_gwas_associations` | Trait–variant associations | GWAS Catalog |
| `get_pathways_for_target` | Pathways and interactors | Reactome, STRING |
| `run_pathway_enrichment` | Over-represented pathways for a gene list | Reactome Analysis |
| `get_pharmacogenomics` | Drug–gene annotations and levels | ClinPGx, Open Targets |
| `get_gene_constraint` | pLI, LOEUF, missense constraint | gnomAD |
| `get_drug_gene_interactions` | Interaction types and druggability | DGIdb |
| `get_ontology_hierarchy` | Parents, children, descendants | OLS4 |

#### Composite tools

| Tool | Output |
|---|---|
| `resolve_disease` | Free text → MONDO / EFO / MeSH / ICD / ORPHA / DOID bundle with synonyms |
| `resolve_gene` | Symbol / alias / protein / Ensembl → canonical gene bundle (HGNC, Ensembl, NCBI, UniProt) |
| `target_disease_dossier` | Association evidence + tractability + liabilities + expression + variants + pathways in one object |
| `disease_to_genes` / `gene_to_diseases` | Ranked associations with evidence |
| `clinical_stage_drugs_for_target` | Known drugs by phase for a target (Open Targets + ChEMBL) |
| `trials_for_target_or_disease` | Registry trials mapped via drug and condition ontologies |
| `variant_to_trials` | Variant or gene → trials requiring or enriching that biomarker |
| `biomarker_landscape` | Biomarker → diseases, drugs, trials, publications |

#### Derived tools

| Tool | Method |
|---|---|
| `score_target_opportunity_whitespace` | Combines Open Targets genetic-association score (e.g., ≥ 0.70), tractability for at least one modality, and clinical crowding (count of active Phase 1/2 programmes from the registry, e.g., ≤ 2) into a white-space index with explainable components |
| `target_on_target_toxicity_profile` | Combines liabilities, baseline tissue expression in critical organs (heart, liver, kidney, CNS, bone marrow), constraint and knockout phenotypes into an organ-risk profile and suggests safety biomarkers for early-phase monitoring |
| `phenotype_differential_ranker` | HPO term set → semantic similarity (Resnik information content, Jaccard) to rare and genetic diseases → ranked differentials → matching active trials (research use; not diagnostic) |
| `target_crowding_index` | Programme counts by phase and sponsor per target |
| `genetic_support_strength` | Weighted genetic evidence (GWAS, rare variants, somatic) normalised across the disease area |
| `pathway_neighbourhood_opportunity` | Neighbouring targets in a pathway with tractability and crowding |
| `disease_target_evidence_matrix` | Matrix of targets × evidence types for a disease |
| `biomarker_prevalence_estimate` | Variant frequency in population cohorts (gnomAD/ClinVar/cBioPortal) for feasibility of biomarker-selected trials |

---

## 26. DOMAIN 8 — TERMINOLOGY AND CODING (`s08_terminology`)

### 26.1 Sources

| Source | Base URL | Endpoints | Access | Returns |
|---|---|---|---|---|
| **UMLS UTS REST** | `https://uts-ws.nlm.nih.gov/rest` | `/search/current`, `/content/current/CUI/{cui}`, `/atoms`, `/relations`, `/definitions`, `/crosswalk/current/source/{src}/{id}` | Licensed (free UMLS licence + API key) | CUIs, semantic types (e.g., T047 disease, T121 pharmacologic substance), atoms per source, crosswalks across SNOMED CT, ICD-10-CM, MedDRA, LOINC, MeSH, NCI Thesaurus, CPT |
| **WHO ICD-11 API** | `https://id.who.int/icd` ; token `https://icdaccessmanagement.who.int/connect/token` | `/entity/{id}`, `/release/11/{rel}/mms/search`, `/mms/codeinfo/{code}`, `/mms/autocode` | Key-req (OAuth2 client credentials; free) | Foundation URIs, MMS codes, definitions, inclusion/exclusion terms, post-coordination axes, coding suggestions |
| **LOINC** | `https://fhir.loinc.org` (FHIR) | `CodeSystem/$lookup`, `ValueSet/$expand`, `$validate-code`, `ConceptMap/$translate` | Key-req (LOINC account) | Lab and observation codes: component, property, time, system, scale, method; example UCUM units |
| **SNOMED CT** | Self-hosted Snowstorm `/browser/{branch}/concepts` ; public browser services for limited lookup | Concept, descendants, ancestors, ECL queries, refsets | Licensed (national / affiliate licence) | Concepts, descriptions, relationships, reference sets |
| **RxNorm / RxNav** | See §22 | | Open | Drug terminology |
| **MeSH** | `https://id.nlm.nih.gov/mesh` | `/lookup/descriptor`, SPARQL | Open | Descriptors, tree numbers, qualifiers |
| **NCI Thesaurus (EVS REST)** | `https://api-evsrest.nci.nih.gov/api/v1` | `/concept/ncit/{code}`, `/concept/search`, `/subset`, `/mapping` | Open | Oncology and clinical-research concepts, CTCAE terms, CDISC subsets |
| **CDISC Library** | `https://library.cdisc.org/api` | `/mdr/sdtmig/...`, `/mdr/cdash/...`, `/mdr/ct/packages`, `/mdr/adam/...` | Key-req (CDISC account) | SDTM/CDASH/ADaM standards, controlled terminology |
| **NLM Clinical Tables** | `https://clinicaltables.nlm.nih.gov/api/{table}/v3/search` | tables: `conditions`, `icd10cm`, `icd9cm_dx`, `loinc_items`, `rxterms`, `hpo`, `npi_idv`, `npi_org`, `hcpcs`, `ncbi_genes`, `snps`, `disease_names`… | Open | Fast prefix/fuzzy matching for every autocomplete in the UI |
| **NLM UCUM service** | `https://ucum.nlm.nih.gov/ucum-service/v1` | `/isValidUCUM/{unit}`, `/ucumtransform/…`, convert | Open | Unit validation and conversion |
| **HL7 terminology server** | `https://tx.fhir.org/r4` | `CodeSystem`, `ValueSet/$expand`, `$lookup`, `$validate-code`, `ConceptMap/$translate` | Open | FHIR terminology operations for many code systems |
| **OHDSI Athena** | `https://athena.ohdsi.org` (download) + OHDSI WebAPI vocabulary | Vocabulary bundle; `/WebAPI/vocabulary/{source}/search` | Open / Customer | OMOP standard concepts, mappings, hierarchies |
| **MedDRA** | `https://www.meddra.org` | Licensed distribution | Licensed | PT, LLT, HLT, HLGT, SOC, SMQs |
| **ATC / WHO DDD** | `https://www.whocc.no/atc_ddd_index` ; also via RxClass | Index | Portal / Open (via RxClass) | ATC classes, defined daily doses |

### 26.2 Tools

#### Primitive tools

| Tool | Output |
|---|---|
| `search_concept` | Concepts across vocabularies by text |
| `get_concept` | Concept, definition, synonyms, relations |
| `autocomplete_clinical_term` | Low-latency typeahead (drives all UI inputs) |
| `resolve_drug_to_rxcui_and_atc` | RxCUI, ingredient, brand, ATC levels |
| `lookup_loinc_test` | LOINC code, component, specimen, scale, units |
| `get_icd11_entity` / `icd11_autocode` | Entity and code suggestion |
| `get_mesh_descriptor` | Descriptor, tree numbers, entry terms |
| `get_ncit_concept` | NCIt concept and CTCAE grading terms |
| `get_cdisc_standard` | SDTM/CDASH/ADaM variable and controlled-terminology definitions |
| `validate_code` | Validity, status, deprecation, replacement |
| `validate_ucum_unit` / `convert_unit` | UCUM validation and conversion |

#### Composite tools

| Tool | Output |
|---|---|
| `harmonize_entities` | **Flagship.** Noisy mentions ("Keytruda", "pembrolizumab", "MK-3475", "anti-PD-1"; "NSCLC", "non-small cell lung cancer") → canonical resolution bundle: RxCUI, UNII, ChEMBL, UMLS CUI, ATC, MeSH, MONDO, ICD, plus query-expansion strings for registry and literature search |
| `crosswalk_code` | Code → equivalent codes in target vocabularies (ICD-10-CM ↔ ICD-11 ↔ SNOMED CT ↔ MeSH ↔ MONDO ↔ MedDRA) with mapping type and confidence |
| `expand_value_set` | Concept → hierarchical descendants across ICD-10-CM, SNOMED CT, RxNorm, LOINC; version-stamped code list |
| `map_to_omop_standard` | Source code → OMOP standard concept via Athena mappings |
| `compare_terminology_versions` | Added, retired and remapped codes between versions |
| `find_deprecated_codes` | List and suggested replacements for a code set |
| `map_cdisc_to_clinical_terms` | CDISC controlled terminology ↔ clinical vocabularies |

#### Derived tools

| Tool | Method |
|---|---|
| `standardize_lab_thresholds` | Deterministic conversion of lab cutoffs between conventional and SI units (e.g., bilirubin 1.5 mg/dL ↔ 25.65 µmol/L; haemoglobin 10 g/dL ↔ 100 g/L; glucose 126 mg/dL ↔ 7.0 mmol/L; creatinine mg/dL ↔ µmol/L) using LOINC properties, UCUM and molecular weights; also normalises multiples of ULN (e.g., 1.5 × ULN) |
| `entity_resolution_confidence` | Confidence score for each resolution with competing candidates |
| `value_set_coverage_report` | Coverage of a value set across code systems and datasets |
| `vocabulary_gap_analysis` | Source terms lacking standard mappings in a dataset or protocol |
| `criteria_to_codes` | Eligibility rules → code sets (diagnosis, drug, lab, procedure) for cohort queries |

---

## 27. DOMAIN 9 — HEALTH DATA INTEROPERABILITY (`s09_interoperability`)

Customer-authorised only. Public sandboxes are used for development and demonstration.

### 27.1 Sources and standards

| Source | Base URL pattern | Endpoints / operations | Access | Notes |
|---|---|---|---|---|
| **HL7 FHIR R4 server** | `https://{customer-fhir}/baseR4` | `GET /metadata` (CapabilityStatement); search/read/history on `Patient`, `Condition`, `Observation`, `MedicationRequest`, `MedicationStatement`, `MedicationAdministration`, `Procedure`, `DiagnosticReport`, `Encounter`, `AllergyIntolerance`, `Immunization`, `DocumentReference`, `ResearchStudy`, `ResearchSubject`, `Specimen`, `ImagingStudy`, `Practitioner`, `Organization`, `Location`; `_include` / `_revinclude`, `_summary`, `_count`; operations `$everything`, `$validate`, `$export` (Bulk Data), `ValueSet/$expand`, `CodeSystem/$lookup`, `ConceptMap/$translate` | Customer | Auth via SMART on FHIR |
| **SMART App Launch v2 / Backend Services** | `/.well-known/smart-configuration` ; token endpoint from config | EHR launch and standalone launch (scopes `patient/*.read`, `user/*.read`, `launch`), backend services with signed JWT client assertion (`system/*.read`) | Customer | Token service stores tokens encrypted; scopes minimised |
| **FHIR Bulk Data** | `{base}/$export`, `{base}/Group/{id}/$export` | Asynchronous NDJSON export | Customer | Population-level research under governance |
| **HL7 v2 feeds** | Interface engine / MLLP | ADT, ORU, ORM messages | Customer | Parsed and mapped to FHIR |
| **DICOMweb** | `https://{pacs}/dicomweb` | QIDO-RS `/studies`, `/series`, `/instances`; WADO-RS `/studies/{uid}/metadata`, `/rendered` | Customer | Metadata-first; pixel data only where authorised; no diagnostic interpretation |
| **OHDSI WebAPI (ATLAS)** | `https://{customer}/WebAPI` | `/source/sources`, `/vocabulary/{source}/search`, `/conceptset`, `/cohortdefinition`, `/cohortdefinition/{id}/generate/{source}`, `/cohortresults/{source}/{id}/...`, `/cdmresults/{source}/dashboard`, `/ir`, `/cohort-characterization`, `/pathway-analysis` | Customer | OMOP CDM analytics |
| **Public FHIR sandboxes** | `https://hapi.fhir.org/baseR4`, `https://launch.smarthealthit.org` | Same FHIR operations | Open | Development, demos, validation |

### 27.2 Tools

| Tool | Class | Output |
|---|---|---|
| `validate_fhir_capability` | P | Supported resources, searches, operations, versions |
| `search_fhir_resources` | P | Resource bundles by search parameters |
| `read_fhir_resource` | P | Single resource |
| `fhir_everything` | P | Patient compartment (where policy allows) |
| `fhir_bulk_export` | C | Asynchronous export job and status |
| `expand_fhir_value_set` / `fhir_translate_code` | P | Terminology operations |
| `get_observations` / `get_conditions` / `get_medications` / `get_encounters` / `get_procedures` / `get_diagnostic_reports` | P | Typed, normalised clinical resources (minimum-necessary fields) |
| `get_research_studies` | P | ResearchStudy / ResearchSubject records for trial-operations context |
| `parse_hl7v2` / `map_hl7v2_to_fhir` | C | Message parse and resource mapping |
| `dicom_search_studies` / `dicom_get_metadata` | P | Imaging study and series metadata |
| `omop_list_sources` / `omop_search_vocabulary` | P | CDM sources and concept search |
| `omop_get_conceptset` / `omop_get_cohort_definition` | P | Concept sets and cohort definitions |
| `omop_get_cohort_results` / `omop_characterize_cohort` / `omop_incidence_rate` / `omop_pathway_analysis` / `omop_data_quality_dashboard` | P | Aggregate analytics and data-quality (Achilles) results |
| `omop_create_cohort_definition` / `omop_generate_cohort` | **A** | Writes to the customer ATLAS; approval-gated |
| `deidentify_resource` | D | Safe Harbor / configured expert-determination style transformation before any content reaches the orchestrator |
| `aggregate_count_query` | D | Count-only queries with small-cell suppression |
| `fhir_data_availability_profile` | D | Which resources, codes and date ranges exist for feasibility, without patient-level output |
| `simulate_eligibility_attrition_funnel` | D | **Flagship.** Encodes protocol criteria (mapped via terminology tools) as sequential aggregate queries against authorised OMOP/FHIR cohorts → step-by-step funnel (e.g., base diagnosis 14,200 → age 18–75: 11,800 → prior platinum: 4,100 → Hb ≥ 10 g/dL: 3,850 → eGFR ≥ 60: 1,120), step-wise drop percentages, and **relaxation counterfactuals** (e.g., eGFR ≥ 45 raises the pool from 1,120 to 2,780, +148 %) |
| `cohort_feasibility_count` | D | Eligible-patient counts by site or region for a criteria set, aggregate only |

---

## 28. DOMAIN 10 — DOCUMENT AND KNOWLEDGE (`s10_document_knowledge`)

### 28.1 Sources

| Source | Interface | Access |
|---|---|---|
| Platform object storage | S3-compatible API (encrypted, per-tenant prefix) | Internal |
| **Veeva Vault** (RIM, eTMF, QualityDocs, PromoMats) | REST `https://{vault}.veevavault.com/api/{version}/` — documents, versions, renditions, VQL queries, workflows, object records | Customer |
| **Microsoft 365** (SharePoint, OneDrive) | Microsoft Graph `https://graph.microsoft.com/v1.0` — drives, sites, items, search | Customer |
| **Box / Google Drive / Egnyte / M-Files / OpenText** | Vendor REST APIs | Customer |
| Uploaded files | Direct upload | Internal |

### 28.2 Tools

#### Primitive and composite

| Tool | Class | Output |
|---|---|---|
| `ingest_document` | P (project write, audited) | Pipeline job ID and status |
| `get_document_metadata` / `get_document_version_history` | P | Metadata, versions, hashes |
| `search_project_documents` | P | ACL-filtered hybrid search |
| `retrieve_passages` | P | Passages with parent sections and citations |
| `extract_sections` / `extract_tables` / `extract_figures` | P | Structured sections, tables with bound footnotes, captions |
| `extract_soa` | C | Schedule-of-Assessments as a structured visit × procedure matrix |
| `classify_document` | C | Type (protocol, SAP, CSR, IB, ICF, SOP, guideline) and ICH M11 section map |
| `connector_sync` | C | Pull documents from Vault / SharePoint / Box with permission mapping |
| `summarise_document` / `generate_synopsis` | C | Citation-locked summary / protocol synopsis |
| `extract_protocol_design` | C | Design, arms, endpoints, sample size, duration, populations |
| `extract_criteria_from_protocol` | C | Inclusion/exclusion criteria structured (same schema as registry criteria) |
| `align_protocol_to_registry` | C | Document fields ↔ registry fields, ready for conflict detection |
| `redact_pii` | C | Redacted copy for sharing |

#### Derived

| Tool | Method |
|---|---|
| `compare_document_versions` | Structured diff of sections, tables and numbers between versions |
| `protocol_amendment_drift` | Across v1.0 → v2.0 → v3.0: changed endpoints, sample size, visit schedule additions, eligibility relaxations or tightenings → Amendment Impact Matrix |
| `cross_document_conflict_finder` | Contradictory statements across a project's documents (e.g., protocol vs SAP vs ICF) |
| `soa_burden_calculator` | Visits, procedures per visit, estimated patient hours, invasive-procedure count → participant-burden score |
| `protocol_completeness_check` | Presence and quality of required protocol sections (links to ICH M11 check, §24) |
| `consent_readability_score` | Flesch–Kincaid and related readability indices for ICFs, with section-level hot spots |
| `acronym_glossary_builder` | Document acronyms and expansions, used to improve retrieval |
| `procedure_inventory` | Normalised procedure and assessment list (LOINC/SNOMED-linked) |
| `endpoint_inventory` | Normalised endpoint list with timeframes and measurement instruments |

---

## 29. DOMAIN 11 — CLINICAL OPERATIONS (`s11_clinical_operations`)

Customer-authorised. Reads first; writes only as class A.

### 29.1 Sources

| System type | Examples and interfaces |
|---|---|
| CTMS | Veeva Vault CTMS (REST), Oracle Siebel CTMS / Clinical One, Medidata CTMS, customer systems |
| EDC | Medidata Rave Web Services (ODM), Veeva Vault EDC, Oracle Clinical One, Castor, REDCap (`POST /api/`), OpenClinica, Viedoc |
| eTMF | Veeva Vault eTMF, Wingspan, Montrium |
| IRT / IWRS | Vendor APIs (supply and randomisation status) |
| QMS / RIM | MasterControl, Veeva QMS / RIM |
| Work management | Jira (`https://{org}.atlassian.net/rest/api/3`), ServiceNow (`/api/now/table`), Asana, Smartsheet |

### 29.2 Tools

| Tool | Class | Output |
|---|---|---|
| `get_study_status` / `get_site_status` | P | Study and site status, counts, dates |
| `get_study_milestones` | P | Planned vs actual milestones |
| `get_site_activation_funnel` | P | Selected → contracted → IRB/EC approved → initiated → first patient in |
| `get_enrolment_status` | P | Screened, randomised, completed, discontinued by site and period |
| `get_etmf_artifact_status` | P | Artifact presence, versions, QC status |
| `get_edc_query_metrics` / `get_sdv_progress` | P | Query counts and ageing; source data verification progress |
| `get_protocol_deviation_summary` | P | Deviations by category and site |
| `get_supply_status` | P | Drug supply and expiry from IRT |
| `get_document_status` | P | Review and approval state |
| `predict_site_enrolment_bottlenecks` | D | Combines activation funnel timing, screen-failure rates, enrolment vs plan and benchmark rates to flag sites at risk, with drivers |
| `enrolment_vs_plan_variance` | D | Actual vs planned curves, variance and projected completion |
| `tmf_completeness_score` | D | Required-artifact coverage by zone/section with gaps |
| `query_ageing_analysis` | D | Query backlog and resolution time distributions |
| `deviation_trend_analysis` | D | Deviation rates over time, clustering by site/category |
| `milestone_slippage_risk` | D | Slippage probability from historical milestone durations |
| `study_health_index` | D | Composite of enrolment, data quality, document completeness, deviations (transparent weights) |
| `create_followup_action` | **A** | Creates a CTMS follow-up item after approval |
| `update_workflow_status` | **A** | Updates an authorised workflow state |
| `assign_document_review` | **A** | Assigns document for review |
| `request_document_upload` | **A** | Requests missing document from site |

---

## 30. DOMAIN 12 — ANALYTICS AND REAL-WORLD EVIDENCE (`s12_analytics_rwe`)

### 30.1 Sources

OMOP CDM warehouses (via OHDSI tools and SQL under governance), authorised claims and EHR-derived datasets, registry snapshots, and platform analytics snapshots (AACT, publication indices). All patient-level access is aggregate-only by default with small-cell suppression.

### 30.2 Tools

| Tool | Class | Output |
|---|---|---|
| `search_dataset_catalog` | P | Available authorised datasets, populations, coverage, refresh dates |
| `get_cohort_summary` | P | Size, demographics, observation time |
| `get_baseline_characteristics` | P | Age, sex, comorbidity, medication baselines |
| `get_incidence_prevalence` | P | Rates with intervals, stratified |
| `get_treatment_pathways` | P | Sequence (sunburst) data of therapies by line |
| `get_comorbidity_prevalence` | P | Comorbidity burden for a cohort |
| `get_healthcare_utilisation` | P | Visits, admissions, costs where available |
| `run_authorised_cohort_query` | P | Guarded aggregate query using approved templates only |
| `assess_dataset_quality` | P | Completeness, plausibility, conformance metrics |
| `calculate_time_to_next_treatment` | D | Kaplan–Meier TTNT and persistence curves with Greenwood intervals |
| `kaplan_meier_survival` | D | Survival curves, median, confidence bands, log-rank comparison |
| `hazard_ratio_estimate` | D | Cox proportional-hazards estimate with confidence interval (descriptive, with confounding caveat) |
| `adherence_persistence` | D | Proportion of days covered (PDC), medication possession ratio, persistence |
| `propensity_balance_check` | D | Standardised mean differences before/after weighting for comparator cohorts |
| `cohort_comparison` | D | Characteristics compared across cohorts with standardised differences |
| `trial_landscape_analytics` | D | Cross-registry aggregates (see §19) exposed for dashboards |
| `publication_trend_analytics` | D | Publication aggregates by topic over time |
| `small_cell_suppression` | D | Enforced on every count < configured threshold |

---

## 31. DOMAIN 13 — PUBLIC HEALTH AND EPIDEMIOLOGY (`s13_public_health`)

### 31.1 Sources

| Source | Base URL | Endpoints | Access | Returns |
|---|---|---|---|---|
| **WHO Global Health Observatory (OData)** | `https://ghoapi.azureedge.net/api` | `/Indicator`, `/Dimension`, `/Dimension/{dim}/DimensionValues`, `/{IndicatorCode}?$filter=SpatialDim eq 'IND' and TimeDim eq 2022` | Open | 2,000+ indicators: `IndicatorCode`, `SpatialDim` (ISO-3), `TimeDim`, `Dim1..3` (sex, age group), `NumericValue`, `Low`, `High` |
| **World Bank** | `https://api.worldbank.org/v2` | `/country/{iso}/indicator/{code}?format=json&date=`, `/indicator`, `/topic/8` (health) | Open | Population, age structure, health expenditure per capita (`SH.XPD.CHEX.PC.CD`), hospital beds (`SH.MED.BEDS.ZS`), physicians (`SH.MED.PHYS.ZS`), life expectancy |
| **CDC Open Data (Socrata)** | `https://data.cdc.gov/resource/{dataset}.json` | `$where`, `$select`, `$group`, `$limit`, `$offset` (app token) | Key-opt | State/county surveillance, chronic-disease indicators, PLACES, vaccination, mortality |
| **CDC WONDER** | `https://wonder.cdc.gov/controller/datarequest/{db}` | XML request/response API | Open | Mortality, natality, cancer statistics queries |
| **ECDC** | `https://atlas.ecdc.europa.eu`, data downloads | Portal | Portal | EU communicable disease surveillance |
| **Eurostat** | `https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/{dataset}` | JSON-stat queries | Open | Hospital resources, causes of death, health expenditure |
| **OECD Health** | `https://sdmx.oecd.org/public/rest/data/{flow}` | SDMX | Open | Health system indicators |
| **UN World Population Prospects** | `https://population.un.org/dataportalapi/api/v1` | `/data/indicators/{id}/locations/{loc}/start/{y}/end/{y}` | Open | Population by age/sex, projections |
| **IHME Global Burden of Disease** | `https://vizhub.healthdata.org/gbd-results` | Results tool / licensed downloads | Portal / Licensed | Burden estimates (DALYs, prevalence, deaths) |
| **Our World in Data** | `https://ourworldindata.org` grapher CSV/JSON endpoints | Open (CC BY) | Open | Curated long-run health series |
| **WHO Mortality Database** | `https://platform.who.int/mortality` | Portal | Portal | Cause-of-death by country |

### 31.2 Tools

| Tool | Class | Output |
|---|---|---|
| `search_indicators` | C | Indicator discovery across sources |
| `get_indicator_series` | P | Time series with uncertainty bounds |
| `get_country_health_profile` | C | Demography, burden, infrastructure, financing |
| `compare_indicators` | C | Multi-country, multi-year comparison |
| `get_population_structure` | P | Age/sex population and projections |
| `get_health_system_capacity` | P | Physicians, beds, expenditure |
| `query_cdc_dataset` / `query_cdc_wonder` | P | US surveillance and mortality |
| `get_eurostat_health` / `get_oecd_health` | P | European health system data |
| `get_disease_burden` | C | Prevalence/incidence/mortality for a disease by country (source-specific) |
| `age_standardise_rate` | D | Direct standardisation to a reference population |
| `trend_projection` | D | Linear / log-linear trend with intervals (labelled Estimate) |
| `epi_to_trial_equity_index` | D | Per country or US state: trial density per million population and per 100,000 affected patients; infrastructure readiness; unmet-recruitment opportunity index (see §35) |
| `eligible_population_estimator` | D | Prevalence × demographic and criteria fractions → addressable population (assumption-explicit; real-world counts preferred when available) |
| `health_inequality_gap` | D | Between-region differences and ratios for an indicator |

---

## 32. DOMAIN 14 — PROVIDER, INVESTIGATOR AND ORGANISATION (`s14_provider_organisation`)

### 32.1 Sources

| Source | Base URL | Endpoints | Access | Returns |
|---|---|---|---|---|
| **CMS NPPES NPI Registry** | `https://npiregistry.cms.hhs.gov/api/?version=2.1` | Query by `number`, `first_name`, `last_name`, `organization_name`, `taxonomy_description`, `city`, `state`, `postal_code`, `limit` ≤ 200, `skip` | Open | 10-digit NPI, enumeration type (individual vs organisation), name, credentials, taxonomies (code, description, primary, licence, state), practice and mailing addresses, other identifiers |
| **CMS Provider Data Catalog** | `https://data.cms.gov/provider-data/api/1/datastore/query/{dataset}/0` | Query with conditions, limit | Open | Hospital quality (Care Compare), facility affiliations, clinician directory |
| **CMS Data API** | `https://data.cms.gov/data-api/v1/dataset/{id}/data` | Filter and paginate | Open | Medicare provider utilisation by service (volume proxies) |
| **CMS Open Payments** | `https://openpaymentsdata.cms.gov/api/1/datastore/query/{dataset}/0` | Query | Open | Industry payments to physicians and teaching hospitals (transparency context) |
| **ORCID Public API** | `https://pub.orcid.org/v3.0` | `/{orcid}/record`, `/expanded-search/?q=` | Open | Verified employment, education, works, funding |
| **ROR** | `https://api.ror.org/v2` | `/organizations?query=`, `/organizations/{id}` | Open | Canonical organisation IDs, types, hierarchy (parents/children), locations, external IDs |
| **OpenAlex** (authors/institutions) | `https://api.openalex.org` | See §20 | Open | Publication and affiliation history |
| **NIH RePORTER** | `https://api.reporter.nih.gov/v2` | See §20 | Open | Funding history |
| **Exclusion and debarment lists** | OIG LEIE downloads (`https://oig.hhs.gov/exclusions`), SAM.gov Exclusions API, FDA debarment list | Open / Key-req | Exclusion status checks for investigators and organisations |
| **FDA clinical investigator inspection data** | FDA BIMO / inspection datasets (`https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations`) | Portal | Inspection classifications and dates |
| **HRSA data warehouse** | `https://data.hrsa.gov` | Open | Facility types and underserved-area designations |

### 32.2 Tools

| Tool | Class | Output |
|---|---|---|
| `search_npi_providers` | P | Clinicians and facilities |
| `get_provider_profile` | P | NPI, specialties, locations |
| `search_organisations` / `resolve_ror` | P | Organisation identity and hierarchy |
| `get_orcid_profile` | P | Researcher record |
| `get_open_payments` | P | Payments summary for a clinician/institution |
| `get_medicare_utilisation` | P | Service volumes by provider (volume proxy) |
| `check_exclusion_lists` | P | OIG / SAM / FDA debarment hits |
| `get_inspection_history` | P | Public inspection outcomes |
| `hospital_network_hierarchy` | C | Parent–child health-system structure |
| `link_investigator_identities` | C | Disambiguates one person across NPI, ORCID, OpenAlex, PubMed, registry officials |
| `investigator_360_dossier` | C+D | **Flagship.** Verified specialty, affiliation and hierarchy, trials (completed / terminated / active) in the indication, competing trials at the exact site, publication activity and influence, funding, exclusion status, public inspection history |
| `site_capability_profile` | D | Facility type, therapeutic experience from trial history, volume proxies, competing demand, exclusion and inspection flags |
| `investigator_trial_experience` | D | Experience metrics by indication, phase, role, outcome (completion/termination) |
| `site_competition_at_address` | D | Concurrent recruiting trials in the same condition at the same facility or within radius |
| `kol_ranking` | D | Ranked investigators by indication (uses `kol_influence_score`, §20) |
| `patient_volume_proxy` | D | Proxy for local patient availability from utilisation data with explicit limitations |

---

## 33. DOMAIN 15 — SCIENTIFIC DATASETS AND IMAGING (`s15_scientific_datasets`)

### 33.1 Sources

| Source | Base URL | Endpoints | Access | Returns |
|---|---|---|---|---|
| **NCBI GEO / SRA / dbGaP metadata** | `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/` (`db=gds`, `sra`, `gap`) | `esearch`, `esummary`, `efetch`; GEO SOFT/MINiML files | Key-opt | `GSE`/`GDS`/`GSM`/`SRP` accessions, assay type (bulk RNA-seq, scRNA-seq, spatial, ChIP-seq, methylation, arrays), organism, sample counts, platform, supplementary links |
| **ENA** | `https://www.ebi.ac.uk/ena/portal/api/search`, `https://www.ebi.ac.uk/ena/browser/api` | Result types: `study`, `sample`, `read_run`, `analysis` | Open | Sequence studies, runs, metadata, FTP/download links |
| **BioStudies / ArrayExpress** | `https://www.ebi.ac.uk/biostudies/api/v1` | `/search`, `/studies/{acc}` | Open | Functional genomics and imaging studies |
| **Expression Atlas** | `https://www.ebi.ac.uk/gxa/json` | `/experiments`, `/experiments/{acc}`, gene search endpoints | Open | Baseline and differential expression (log₂FC, adjusted p) |
| **PRIDE** | `https://www.ebi.ac.uk/pride/ws/archive/v2` | `/projects`, `/projects/{acc}`, `/search/projects`, `/files` | Open | `PXD` accessions, instruments, quantification (TMT, LFQ, DIA), tissues, diseases, linked PMIDs |
| **TCIA (NBIA)** | `https://services.cancerimagingarchive.net/nbia-api/services/v1` | `/getCollectionValues`, `/getModalityValues`, `/getBodyPartValues`, `/getPatientStudy`, `/getSeries`, `/getSeriesSize` | Open | Collections, modalities (CT, MR, PT, RTSTRUCT, pathology), body part, patient and series counts, collection DOIs |
| **NCI Imaging Data Commons** | DICOMweb proxy + metadata (BigQuery / idc-index) | QIDO-RS / WADO-RS | Open | Harmonised public cancer imaging, DICOM metadata |
| **NCI Genomic Data Commons** | `https://api.gdc.cancer.gov` | `/projects`, `/cases`, `/files`, `/genes`, `/ssms`, `/cnvs`, `/analysis/top_mutated_genes_by_project` | Open (controlled data restricted) | Cancer genomics: cases, clinical data, mutations, copy number, expression, file manifests |
| **cBioPortal** | `https://www.cbioportal.org/api` | `/studies`, `/molecular-profiles`, `/mutations`, `/clinical-data`, `/clinical-attributes` | Open | Cancer genomics cohorts with clinical annotation, mutation frequencies |
| **European Genome-phenome Archive** | `https://ega-archive.org/metadata/v2` | `/studies`, `/datasets` | Open metadata; controlled data | Study and dataset metadata, access procedure |
| **CZ CELLxGENE Discover** | `https://api.cellxgene.cziscience.com/curation/v1` | `/collections`, `/datasets` | Open | Single-cell datasets |
| **Human Cell Atlas Data Portal** | `https://service.azul.data.humancellatlas.org` | `/index/projects` | Open | Single-cell projects |

### 33.2 Tools

| Tool | Class | Output |
|---|---|---|
| `search_omics_datasets` | C | GEO/SRA/ENA/BioStudies/CELLxGENE hits normalised by assay, organism, disease, n |
| `search_proteomics_projects` | P | PRIDE projects |
| `search_imaging_collections` | P | TCIA / IDC collections by modality, body part, disease |
| `get_imaging_series_metadata` | P | Series and study metadata (no diagnostic interpretation) |
| `search_cancer_genomics_cohorts` | C | GDC and cBioPortal studies and mutation prevalence |
| `get_expression_experiments` | P | Expression Atlas experiments and contrasts |
| `get_dataset_metadata` | P | Full metadata and download/access instructions |
| `get_dataset_files` | P | File manifests and sizes |
| `link_dataset_to_publication` | C | Accession → PMID and back |
| `discover_validation_cohorts` | D | **Flagship.** Cross-queries GEO, SRA, PRIDE, Expression Atlas, GDC, cBioPortal, TCIA/IDC; ranks downloadable human cohorts that have both the molecular or imaging modality of interest and clinical outcome or response annotations; scores each by sample size and the statistical power to detect a specified effect size |
| `dataset_annotation_quality_score` | D | Completeness of clinical, treatment and outcome metadata |
| `modality_coverage_matrix` | D | Diseases × modalities availability grid |
| `cohort_power_estimator` | D | Power for a specified effect size, α and sample size |

---

## 34. DOMAIN 16 — PRODUCTIVITY AND COLLABORATION (`s16_productivity`)

All external writes are class **A** and approval-gated. Internal workspace saves (boards, saved searches, monitors, reports) are user-initiated, audited, and not subject to external approval.

### 34.1 Sources

| System | Interface |
|---|---|
| Microsoft 365 | Microsoft Graph: mail, calendar, Teams, Planner, To Do, SharePoint |
| Google Workspace | Gmail, Calendar, Drive APIs |
| Slack / Teams | Web API / webhooks |
| Jira / ServiceNow / Asana / Smartsheet | REST APIs |
| Report engine | Internal DOCX / PDF / XLSX / PPTX renderers |

### 34.2 Tools

| Tool | Class | Output |
|---|---|---|
| `compile_citation_locked_report` | C | DOCX / PDF / XLSX / PPTX with citations, derivation notes and licence attributions |
| `create_saved_search_monitor` | C | Standing monitor (internal) |
| `build_board_export` | C | Board → report |
| `draft_email` | **A** | Draft created in the user's mailbox after approval |
| `send_email` | **A** | Sends after approval; recipients and body shown verbatim |
| `create_task` | **A** | Task in Planner / Jira / ServiceNow |
| `schedule_review` | **A** | Calendar event with attendees |
| `post_message` | **A** | Channel message |
| `notify_project_members` | **A** | Notification to members |
| `share_report_externally` | **A** | External share link with watermark and expiry |

---

## 35. DETERMINISTIC CALCULATOR LIBRARY

All derived values are produced by this library (mirrored in the MCP `math_engine` and the backend calculator engine), tested against reference implementations (R, SciPy, statsmodels) with published test vectors. Every output carries `derivation.method`, inputs, assumptions and a link to the formula.

### 35.1 Trial operations

**Enrolment window and recruitment rate**

$$
T = \frac{\text{enrolment end} - \text{study start}}{30.4375\ \text{days/month}},\qquad
r_{\text{overall}} = \frac{N}{T},\qquad
r_{\text{site}} = \frac{N}{S \times T}
$$

where $N$ is enrolment count, $S$ the number of active recruiting sites, and the enrolment end is the actual completion (or primary completion) date. Where per-site activation dates are known the site-month form is used:

$$
r_{\text{site-month}} = \frac{N}{\sum_{i=1}^{S} t_i}
$$

with $t_i$ the months site $i$ was active. When `enrollmentInfo.type = ESTIMATED` or the study is ongoing, the value is labelled **Estimate** and data-quality flags state which assumption was used.

**Screen failure and attrition**

$$
\text{screen failure \%} = 100\left(1 - \frac{\text{randomised}}{\text{screened}}\right),\qquad
\text{arm dropout \%} = 100\,\frac{\text{started}-\text{completed}}{\text{started}}
$$

**Enrolment forecast (Poisson–Gamma).** Per-site rate $\lambda_i \sim \mathrm{Gamma}(\alpha,\beta)$ with $\alpha = \mu^2/\sigma^2$, $\beta = \mu/\sigma^2$ fitted to the benchmark cohort. Enrolled by time $t$ from site $i$ activated at $a_i$: $\mathrm{Poisson}\big(\lambda_i (t-a_i)^+\big)$. Monte-Carlo simulation over the site activation schedule yields $P(N(t) \ge N_{\text{target}})$ and time-to-target quantiles (p10, p50, p90).

**Site saturation index.** For a facility or area $f$, $C_f$ = number of concurrently recruiting trials in the same condition. The index is the percentile rank of $C_f$ within the reference set of facilities (0–100); a demand-weighted variant sums remaining planned enrolment of competing trials per facility.

**Eligibility restrictiveness.**

$$
R = 100\cdot\frac{\sum_k w_k\, s_k}{\sum_k w_k}
$$

where $s_k\in[0,1]$ is the stringency of criterion $k$ (percentile of its cutoff within precedent trials for the condition) and $w_k$ a screen-failure-impact weight by criterion class. Heuristic; presented with the contributing criteria and flagged for expert review.

**Reporting lag.** Days from primary completion to first results posting; flagged when above the expected 12 months.

**Termination rate with Wilson interval**

$$
\hat p \pm z\sqrt{\frac{\hat p(1-\hat p)}{n} + \frac{z^2}{4n^2}}\Big/\Big(1+\frac{z^2}{n}\Big)
$$

**Geographic concentration (Herfindahl).** $\mathrm{HHI}=\sum_i s_i^2$ with $s_i$ the share of sites in region $i$.

### 35.2 Epidemiology and feasibility

$$
\text{trial density} = \frac{\text{active trials}}{\text{population}}\times 10^6,\qquad
\text{density per affected} = \frac{\text{active trials}}{\text{prevalence}\times\text{population}}\times 10^5
$$

**Infrastructure readiness** is the mean of min–max-normalised physicians per 1,000, hospital beds per 1,000 and health expenditure per capita.

**Unmet-recruitment opportunity index**

$$
O = w_B\,B^{*} + w_I\,I^{*} - w_C\,C^{*}
$$

where $B^{*}$ is normalised disease burden, $I^{*}$ infrastructure readiness, $C^{*}$ normalised competition (trials per affected population). Weights are user-adjustable and displayed.

**Age standardisation (direct).** $\text{ASR}=\sum_a w_a\,\dfrac{d_a}{n_a}$ with standard weights $w_a$.

### 35.3 Pharmacovigilance (descriptive)

With the 2×2 table $a,b,c,d$ and $N=a+b+c+d$:

$$
\mathrm{PRR}=\frac{a/(a+b)}{c/(c+d)},\qquad
\mathrm{ROR}=\frac{a\,d}{b\,c},\qquad
\mathrm{CI}_{95}=\exp\!\Big(\ln \mathrm{ROR}\pm1.96\sqrt{\tfrac1a+\tfrac1b+\tfrac1c+\tfrac1d}\Big)
$$

$$
\chi^2_{\text{Yates}}=\frac{N\big(|ad-bc|-N/2\big)^2}{(a+b)(c+d)(a+c)(b+d)},\qquad
\mathrm{IC}=\log_2\frac{a+0.5}{E+0.5},\ \ E=\frac{(a+b)(a+c)}{N},\ \ 
\mathrm{IC}_{025}\approx \mathrm{IC}-\frac{3.3}{\sqrt{a+0.5}}-\frac{2}{(a+0.5)^{3/2}}
$$

Conventional screening thresholds (e.g., PRR ≥ 2, χ² ≥ 4, a ≥ 3) are shown as thresholds, never as conclusions.

### 35.4 Evidence synthesis

For effects $\hat\theta_i$ with variances $v_i$ (weights $w_i = 1/v_i$):

$$
\hat\theta_F=\frac{\sum w_i\hat\theta_i}{\sum w_i},\quad
Q=\sum w_i(\hat\theta_i-\hat\theta_F)^2,\quad
I^2=\max\!\Big(0,\frac{Q-(k-1)}{Q}\Big)\times100\%
$$

$$
\tau^2_{DL}=\max\!\Big(0,\frac{Q-(k-1)}{\sum w_i-\sum w_i^2/\sum w_i}\Big),\quad
w_i^{*}=\frac{1}{v_i+\tau^2},\quad
\hat\theta_R=\frac{\sum w_i^{*}\hat\theta_i}{\sum w_i^{*}}
$$

Additional: Hartung–Knapp adjustment, prediction interval $\hat\theta_R \pm t_{k-2}\sqrt{\tau^2+SE_R^2}$, Egger regression for small-study effects, trim-and-fill, **number needed to treat** $\mathrm{NNT}=1/\mathrm{ARR}$ with interval, **Cohen's κ** for screening agreement, **Jaccard** and **Resnik** similarity for ontology terms.

### 35.5 Bibliometrics

$$
\text{CAGR}_n=\Big(\frac{P_{\text{end}}}{P_{\text{start}}}\Big)^{1/n}-1,\qquad
\text{publication lag}=\text{months(primary completion → first publication)}
$$

### 35.6 Real-world data

Kaplan–Meier $S(t)=\prod_{t_i\le t}\big(1-d_i/n_i\big)$ with Greenwood variance; proportion of days covered $\mathrm{PDC}=\dfrac{\text{days covered}}{\text{days in period}}$; attrition funnel step drop $=(n_{i-1}-n_i)/n_{i-1}$; relaxation counterfactual uplift $=(n'-n)/n$; standardised mean difference for balance.

### 35.7 Chemistry and units

Lipinski Rule of 5 (MW ≤ 500, cLogP ≤ 5, HBD ≤ 5, HBA ≤ 10), Veber (rotatable bonds ≤ 10, TPSA ≤ 140 Å²), QED, CNS MPO. Unit conversion $\text{mmol/L}=\dfrac{\text{mg/dL}\times10}{\text{MW}}$, validated through UCUM.

---

## 36. CROSS-DOMAIN INTELLIGENCE TOOLS (ORCHESTRATED ANALYTICS)

These run in the backend calculator and workflow engine because they combine outputs from several servers. They are exposed to the planner as ordinary tools and as Playbook building blocks.

| Tool | Combines | Output |
|---|---|---|
| `feasibility_geography_ranking` | trial-registry (recruitment benchmark, saturation) + public-health (burden, infrastructure) + provider-organisation (site and investigator density) | Ranked countries/regions with explainable score components |
| `is_target_enrolment_achievable` | `benchmark_enrollment` + `forecast_enrollment` + site plan | Probability of reaching N in the window, key sensitivities, required sites for a given confidence |
| `competitive_landscape_report` | trial-registry + literature + drug-knowledge | Pipeline map, sponsor portfolios, readout horizon, approvals, momentum |
| `protocol_benchmark_report` | document-knowledge + trial-registry + evidence-guidelines | Endpoint and eligibility benchmark, restrictiveness, comparator-vs-guideline flags, amendment-risk |
| `protocol_registry_conflict_detector` | document-knowledge + trial-registry | Field-level conflicts (age range, N, endpoints, dates) with page and record citations |
| `drug_evidence_dossier` | drug-knowledge + trial-registry + literature + safety | Identity, label, approvals, trials, publications, safety context |
| `target_to_clinic_map` | disease-biomarker + drug-knowledge + trial-registry | Target → drugs → trials → sponsors, with white-space overlay |
| `investigator_site_match` | provider-organisation + trial-registry + public-health | Candidate investigators/sites ranked for an indication and region |
| `label_trial_publication_triangulation` | drug-knowledge + trial-registry + literature | Consistency of label claims, registered outcomes and published results |
| `trial_to_label_evidence_trace` | drug-knowledge + trial-registry | Pivotal trials cited by a label section |
| `reporting_transparency_scorecard` | trial-registry + literature | Sponsor- or portfolio-level registration lag, results-posting lag, publication rate |
| `epidemiology_trial_gap_map` | public-health + trial-registry | Burden vs trial activity by geography for unmet-need discovery |
| `evidence_to_recommendation_trace` | evidence-guidelines + literature + trial-registry | Chain from guideline recommendation to supporting studies |
| `rwe_protocol_feasibility` | interoperability + terminology + analytics-rwe | Criteria → codes → attrition funnel and relaxations |
| `multi_registry_dedup_view` | trial-registry (all registries) | Unified, deduplicated trial universe with source lineage |
| `safety_context_pack` | safety + drug-knowledge + trial-registry | Label safety, recalls, descriptive reports, controlled-trial adverse events, with disclaimers |
| `monitoring_digest` | any monitored feeds | Change digest across trials, labels, recalls, publications, guidance |
| `competitor_catalyst_calendar` | trial-registry + regulatory-intelligence | Expected readouts, advisory meetings, approval decision dates where public |

---

## 37. COMPLETE TOOL INDEX

Naming convention: `<server>.<tool>@<version>`. The manifest is the source of truth; this index is generated from manifests at build time.

| Server | Tools (class) |
|---|---|
| **s01 trial_registry** | P: search_trials, count_trials, search_trials_geo, get_trial_record, get_trial_sections, get_trial_results, get_trial_history, get_study_documents, list_field_metadata, get_search_areas, get_enums, get_field_value_stats, get_field_size_stats, get_registry_version, isrctn_search, isrctn_get, euctr_search, ctis_search, ictrp_search, registry_deeplink · C: cross_registry_resolve, find_duplicate_registrations, compare_trials, find_similar_trials, expand_condition_search, get_trial_locations_geocoded, trial_publication_linkage, trial_drug_linkage, trial_target_linkage, investigator_activity_profile, monitor_trial · D: extract_eligibility_structured, eligibility_overlap_matrix, score_eligibility_restrictiveness, compute_recruitment_metrics, benchmark_enrollment, forecast_enrollment, site_saturation_index, site_density_map, results_reporting_compliance, sponsor_portfolio_analysis, readout_horizon, termination_analysis, participant_flow_attrition, endpoint_benchmark, endpoint_taxonomy_analysis, design_pattern_analysis, comparator_landscape, sample_size_benchmark, protocol_amendment_summary, status_timeline, time_to_first_posting, geographic_dispersion_index, adverse_event_rate_extraction, trial_phase_transition_stats, collaborator_network |
| **s02 literature** | P: search_pubmed, search_epmc, search_openalex, search_semantic_scholar, search_crossref, search_core, get_publication, get_fulltext, get_citations, get_references, get_related, get_text_mined_entities, resolve_doi, resolve_citation_string, resolve_id_triple, get_oa_locations, get_citation_metrics, search_funded_projects, search_preprints, resolve_author, resolve_institution · C: federated_search, deduplicate_corpus, build_citation_network, snowball_references, mesh_query_expansion, systematic_search_strategy, retraction_status_check, preprint_resolution, trial_publication_linkage, entity_to_literature · D: publication_trend_analysis, research_momentum_index, kol_influence_score, author_network_map, institution_collaboration_map, trial_reporting_gap_analysis, extract_study_characteristics, extract_pico_effect_matrix, abstract_structuring, screening_prioritisation, screening_agreement, evidence_gap_matrix, publication_lag_metrics, journal_landscape, citation_context_analysis, funding_landscape |
| **s03 evidence_guidelines** | P: search_uspstf, search_cochrane, search_review_registries · C: search_guidelines, get_guideline_document, search_hta_reports, guideline_currency_check, prisma_flow_tracker, map_recommendation_to_trials, map_recommendation_to_publications · D: extract_recommendations, compare_guidelines, recommendation_consensus_matrix, evidence_table_builder, grade_summary, calculate_meta_analysis, evaluate_comparator_vs_standard_of_care, evidence_certainty_trend |
| **s04 drug_knowledge** | P: search_drugs, get_drug_label, get_label_section, get_label_history, get_approval_history, get_ndc_info, get_rxnorm_concept, get_drug_classes, get_compound_profile, get_pubchem_annotations, structure_search, get_bioactivity_profile, get_mechanism_of_action, get_substance_record, canada_drug_lookup, get_eu_medicine, get_shortages, get_spl_media, get_device_identifier · C: resolve_drug_identity, ingredient_decomposition, brand_generic_crosswalk, therapeutic_class_rollup, approval_timeline, market_availability_matrix, drug_to_trials, drug_to_targets, mechanism_of_action_summary, biosimilar_landscape · D: label_version_diff, label_section_compare, boxed_warning_tracker, class_label_mining, patent_exclusivity_snapshot, comparator_supply_risk_score, druglikeness_profile, competitive_class_matrix, pipeline_stage_summary, dosage_form_route_availability |
| **s05 safety_pharmacovigilance** | P: search_faers, get_device_events, get_device_clearances, get_recalls, meddra_term_lookup · C: get_safety_communications, get_boxed_warning_history, get_trial_adverse_events, monitor_safety_feed · D: faers_count_summary, disproportionality_signal, faers_time_series, faers_reporting_context, adverse_event_comparison, recall_timeline, signal_digest, device_event_profile, label_safety_change_detector, trial_vs_spontaneous_comparison |
| **s06 regulatory_intelligence** | P: get_guidance_document, get_federal_register_notices, get_ema_assessment_summary · C: search_regulatory_guidance, track_regulatory_updates, approval_pathway_summary, paediatric_plan_status, regulatory_timeline_for_product · D: compare_regulatory_requirements, check_protocol_ich_m11_compliance, check_ich_e6_quality_by_design |
| **s07 disease_biomarker** | P: search_disease, get_disease_entity, get_disease_phenotype_profile, get_rare_disease_profile, search_gene, get_gene_record, get_protein_record, get_variant_annotation, get_target_disease_association, get_target_tractability, get_target_safety_liabilities, get_tissue_expression, get_gwas_associations, get_pathways_for_target, run_pathway_enrichment, get_pharmacogenomics, get_gene_constraint, get_drug_gene_interactions, get_ontology_hierarchy · C: resolve_disease, resolve_gene, target_disease_dossier, disease_to_genes, gene_to_diseases, clinical_stage_drugs_for_target, trials_for_target_or_disease, variant_to_trials, biomarker_landscape · D: score_target_opportunity_whitespace, target_on_target_toxicity_profile, phenotype_differential_ranker, target_crowding_index, genetic_support_strength, pathway_neighbourhood_opportunity, disease_target_evidence_matrix, biomarker_prevalence_estimate |
| **s08 terminology** | P: search_concept, get_concept, autocomplete_clinical_term, resolve_drug_to_rxcui_and_atc, lookup_loinc_test, get_icd11_entity, icd11_autocode, get_mesh_descriptor, get_ncit_concept, get_cdisc_standard, validate_code, validate_ucum_unit, convert_unit · C: harmonize_entities, crosswalk_code, expand_value_set, map_to_omop_standard, compare_terminology_versions, find_deprecated_codes, map_cdisc_to_clinical_terms · D: standardize_lab_thresholds, entity_resolution_confidence, value_set_coverage_report, vocabulary_gap_analysis, criteria_to_codes |
| **s09 interoperability** | P: validate_fhir_capability, search_fhir_resources, read_fhir_resource, fhir_everything, expand_fhir_value_set, fhir_translate_code, get_observations, get_conditions, get_medications, get_encounters, get_procedures, get_diagnostic_reports, get_research_studies, dicom_search_studies, dicom_get_metadata, omop_list_sources, omop_search_vocabulary, omop_get_conceptset, omop_get_cohort_definition, omop_get_cohort_results, omop_characterize_cohort, omop_incidence_rate, omop_pathway_analysis, omop_data_quality_dashboard · C: fhir_bulk_export, parse_hl7v2, map_hl7v2_to_fhir · D: deidentify_resource, aggregate_count_query, fhir_data_availability_profile, simulate_eligibility_attrition_funnel, cohort_feasibility_count · A: omop_create_cohort_definition, omop_generate_cohort |
| **s10 document_knowledge** | P: ingest_document, get_document_metadata, get_document_version_history, search_project_documents, retrieve_passages, extract_sections, extract_tables, extract_figures · C: extract_soa, classify_document, connector_sync, summarise_document, generate_synopsis, extract_protocol_design, extract_criteria_from_protocol, align_protocol_to_registry, redact_pii · D: compare_document_versions, protocol_amendment_drift, cross_document_conflict_finder, soa_burden_calculator, protocol_completeness_check, consent_readability_score, acronym_glossary_builder, procedure_inventory, endpoint_inventory |
| **s11 clinical_operations** | P: get_study_status, get_site_status, get_study_milestones, get_site_activation_funnel, get_enrolment_status, get_etmf_artifact_status, get_edc_query_metrics, get_sdv_progress, get_protocol_deviation_summary, get_supply_status, get_document_status · D: predict_site_enrolment_bottlenecks, enrolment_vs_plan_variance, tmf_completeness_score, query_ageing_analysis, deviation_trend_analysis, milestone_slippage_risk, study_health_index · A: create_followup_action, update_workflow_status, assign_document_review, request_document_upload |
| **s12 analytics_rwe** | P: search_dataset_catalog, get_cohort_summary, get_baseline_characteristics, get_incidence_prevalence, get_treatment_pathways, get_comorbidity_prevalence, get_healthcare_utilisation, run_authorised_cohort_query, assess_dataset_quality · D: calculate_time_to_next_treatment, kaplan_meier_survival, hazard_ratio_estimate, adherence_persistence, propensity_balance_check, cohort_comparison, trial_landscape_analytics, publication_trend_analytics, small_cell_suppression |
| **s13 public_health** | P: get_indicator_series, get_population_structure, get_health_system_capacity, query_cdc_dataset, query_cdc_wonder, get_eurostat_health, get_oecd_health · C: search_indicators, get_country_health_profile, compare_indicators, get_disease_burden · D: age_standardise_rate, trend_projection, epi_to_trial_equity_index, eligible_population_estimator, health_inequality_gap |
| **s14 provider_organisation** | P: search_npi_providers, get_provider_profile, search_organisations, resolve_ror, get_orcid_profile, get_open_payments, get_medicare_utilisation, check_exclusion_lists, get_inspection_history · C: hospital_network_hierarchy, link_investigator_identities, investigator_360_dossier · D: site_capability_profile, investigator_trial_experience, site_competition_at_address, kol_ranking, patient_volume_proxy |
| **s15 scientific_datasets** | P: search_proteomics_projects, search_imaging_collections, get_imaging_series_metadata, get_expression_experiments, get_dataset_metadata, get_dataset_files · C: search_omics_datasets, search_cancer_genomics_cohorts, link_dataset_to_publication · D: discover_validation_cohorts, dataset_annotation_quality_score, modality_coverage_matrix, cohort_power_estimator |
| **s16 productivity** | C: compile_citation_locked_report, create_saved_search_monitor, build_board_export · A: draft_email, send_email, create_task, schedule_review, post_message, notify_project_members, share_report_externally |
| **Backend orchestrated analytics (§36)** | feasibility_geography_ranking, is_target_enrolment_achievable, competitive_landscape_report, protocol_benchmark_report, protocol_registry_conflict_detector, drug_evidence_dossier, target_to_clinic_map, investigator_site_match, label_trial_publication_triangulation, trial_to_label_evidence_trace, reporting_transparency_scorecard, epidemiology_trial_gap_map, evidence_to_recommendation_trace, rwe_protocol_feasibility, multi_registry_dedup_view, safety_context_pack, monitoring_digest, competitor_catalyst_calendar |

---

# PART V — DATA

## 38. DATA ARCHITECTURE AND SCHEMA

### 38.1 Storage domains

| Data | Store | Notes |
|---|---|---|
| Tenants, users, projects, conversations, plans, approvals, integration registry, canonical cache metadata | PostgreSQL 16 | Row-level security by `tenant_id` |
| Dense embeddings (section, table, row-assertion) | pgvector → dedicated vector store if scale demands | Versioned per embedding model |
| Lexical index and clinical synonyms | OpenSearch | ACL-tagged; per-tenant index tier |
| Original files, extracted layouts, SPL XML, exports | S3-compatible object storage | Encrypted, versioned, per-tenant prefix or bucket, lifecycle rules |
| Cache, rate limiters, SSE pub/sub, semantic cache | Redis | TTL bounded by source terms |
| Async jobs (ingestion, monitors, re-embed, exports, forecasts) | Queue + workers | Idempotent job keys, dead-letter queue |
| Audit | Append-only, WORM-capable store | Hash-chained |
| Analytics snapshots (AACT mirror, publication aggregates, benchmark cohorts) | Warehouse / lakehouse | Snapshot-versioned; de-identified |
| Entity relationships (drug ↔ trial ↔ publication ↔ target) | Graph database, only with a proven use case | Deferred by default |

### 38.2 Canonical clinical models

Source-agnostic models live in `clinical/` and `cip-contracts`: `TrialRecord`, `TrialSummary`, `EligibilityCriterion`, `Endpoint`, `Site`, `Publication`, `Citation`, `DrugProfile`, `DrugLabel`, `LabelSection`, `Substance`, `TargetProfile`, `DiseaseEntity`, `Variant`, `Guideline`, `Recommendation`, `ClinicalConcept`, `CodeMapping`, `Investigator`, `Organisation`, `Dataset`, `Indicator`, `FhirResourceView`, `CohortSummary`, `Document`, `DocumentSection`, `RagChunk`, `Artifact`, `Plan`, `ToolExecution`, `Provenance`, `Derivation`, `AuditEvent`. Renderers and calculators operate on these, so adding a source never changes the UI.

### 38.3 Entity-relationship overview

```mermaid
erDiagram
    TENANT ||--o{ PROJECT : owns
    TENANT ||--o{ USER : has
    PROJECT ||--o{ DOCUMENT : contains
    DOCUMENT ||--o{ DOCUMENT_VERSION : versions
    DOCUMENT_VERSION ||--o{ CHUNK : indexed_as
    PROJECT ||--o{ CONVERSATION : holds
    CONVERSATION ||--o{ MESSAGE : contains
    MESSAGE ||--o| PLAN : produced
    PLAN ||--o{ TOOL_EXECUTION : runs
    PLAN ||--o{ APPROVAL : requires
    PLAN ||--o{ ARTIFACT : emits
    PROJECT ||--o{ BOARD : has
    BOARD ||--o{ ARTIFACT : pins
    PROJECT ||--o{ MONITOR : subscribes
    MONITOR ||--o{ CHANGE_EVENT : produces
    INTEGRATION_REGISTRY ||--o{ TOOL_MANIFEST : exposes
    TENANT ||--o{ LICENCE_ENTITLEMENT : holds
    TENANT ||--o{ AUDIT_EVENT : generates
```

*Diagram not showing? [Open it as an image](diagrams/ARCHITECTURE-9.png).*

### 38.4 Core schema

```sql
-- Tenancy and projects
CREATE TABLE tenants (
  tenant_id UUID PRIMARY KEY, name TEXT NOT NULL,
  deployment_tier TEXT NOT NULL,              -- saas_shared | dedicated | private_vpc | on_prem
  region TEXT NOT NULL, kms_key_ref TEXT,
  features JSONB NOT NULL DEFAULT '{}', created_at TIMESTAMPTZ NOT NULL DEFAULT NOW());

CREATE TABLE users (
  user_id UUID PRIMARY KEY, tenant_id UUID NOT NULL REFERENCES tenants,
  idp_subject TEXT NOT NULL, email TEXT, roles TEXT[] NOT NULL, attributes JSONB DEFAULT '{}');

CREATE TABLE projects (
  project_id UUID PRIMARY KEY, tenant_id UUID NOT NULL REFERENCES tenants ON DELETE CASCADE,
  name TEXT NOT NULL, therapeutic_area TEXT, indication_mondo_id TEXT,
  access_policy JSONB NOT NULL,               -- roles, study IDs, allowed sources, data classes
  retention_policy JSONB, legal_hold BOOLEAN DEFAULT FALSE, created_at TIMESTAMPTZ DEFAULT NOW());

-- Integration and licence governance
CREATE TABLE integration_registry (
  source_id TEXT PRIMARY KEY, domain_mcp TEXT NOT NULL, base_url TEXT NOT NULL, docs_url TEXT, terms_url TEXT,
  auth_class TEXT NOT NULL, secret_ref TEXT,
  rate_limit_rps NUMERIC(8,2), daily_quota INTEGER, pagination TEXT,
  bulk_available BOOLEAN, update_frequency TEXT,
  caching_permitted BOOLEAN NOT NULL DEFAULT TRUE, max_cache_ttl_seconds INTEGER DEFAULT 3600,
  commercial_use BOOLEAN NOT NULL DEFAULT TRUE, redistribution BOOLEAN NOT NULL DEFAULT FALSE,
  attribution_template TEXT, licence_class TEXT NOT NULL, egress_domains TEXT[],
  health_probe JSONB, last_verified_at TIMESTAMPTZ, status TEXT NOT NULL DEFAULT 'active');

CREATE TABLE tool_manifests (
  tool_id TEXT, version TEXT, server TEXT, class TEXT, permission_class TEXT, cost_class TEXT,
  input_schema JSONB, output_schema JSONB, scope_requirements JSONB, licence_requirements TEXT[],
  cache_policy JSONB, ui_hints JSONB, schema_checksum TEXT, PRIMARY KEY (tool_id, version));

CREATE TABLE licence_entitlements (
  tenant_id UUID, source_id TEXT REFERENCES integration_registry, entitlement JSONB, valid_from DATE, valid_to DATE,
  PRIMARY KEY (tenant_id, source_id));

-- Documents and RAG
CREATE TABLE documents (
  document_id UUID PRIMARY KEY, tenant_id UUID NOT NULL, project_id UUID NOT NULL,
  title TEXT, doc_type TEXT, current_version_id UUID, status TEXT, uploaded_by UUID, uploaded_at TIMESTAMPTZ);

CREATE TABLE document_versions (
  version_id UUID PRIMARY KEY, document_id UUID NOT NULL, version_label TEXT, sha256 CHAR(64) NOT NULL,
  storage_uri TEXT NOT NULL, classification TEXT DEFAULT 'confidential', ingested_at TIMESTAMPTZ, supersedes UUID);

CREATE TABLE document_chunks (
  chunk_id UUID PRIMARY KEY, version_id UUID NOT NULL, document_id UUID NOT NULL,
  tenant_id UUID NOT NULL, project_id UUID NOT NULL,
  parent_section_id UUID, ich_m11_code TEXT, section_title TEXT,
  page_number INT NOT NULL, bbox JSONB,
  chunk_type TEXT NOT NULL,                   -- narrative | reconstructed_table | row_assertion | figure_caption
  content_text TEXT NOT NULL, table_json JSONB, entities JSONB,
  embedding vector(1536) NOT NULL, embedding_model TEXT NOT NULL);
CREATE INDEX ON document_chunks USING hnsw (embedding vector_cosine_ops);
ALTER TABLE document_chunks ENABLE ROW LEVEL SECURITY;

-- Orchestration, evidence and approvals
CREATE TABLE conversations (conversation_id UUID PRIMARY KEY, tenant_id UUID, project_id UUID, user_id UUID, scope TEXT, created_at TIMESTAMPTZ);
CREATE TABLE messages (message_id UUID PRIMARY KEY, conversation_id UUID, role TEXT, content JSONB, citations JSONB, created_at TIMESTAMPTZ);
CREATE TABLE plans (
  plan_id UUID PRIMARY KEY, message_id UUID, tenant_id UUID, intent TEXT, scope TEXT, plan JSONB,
  model_versions JSONB, prompt_version TEXT, trace_id TEXT, cost_usd NUMERIC, created_at TIMESTAMPTZ);
CREATE TABLE tool_executions (
  exec_id UUID PRIMARY KEY, plan_id UUID, tool TEXT, tool_version TEXT, args_hash TEXT, status TEXT,
  latency_ms INT, cache_status TEXT, provenance JSONB, derivation JSONB, error TEXT, created_at TIMESTAMPTZ);
CREATE TABLE artifacts (artifact_id UUID PRIMARY KEY, plan_id UUID, type TEXT, payload JSONB, pinned_board UUID, created_at TIMESTAMPTZ);
CREATE TABLE approvals (
  approval_id UUID PRIMARY KEY, plan_id UUID, step_id INT, payload_hash TEXT, payload JSONB,
  requested_by UUID, decided_by UUID, decision TEXT, decided_at TIMESTAMPTZ, token_hash TEXT, expires_at TIMESTAMPTZ);

-- Monitoring
CREATE TABLE monitors (monitor_id UUID PRIMARY KEY, tenant_id UUID, project_id UUID, owner UUID, kind TEXT, query JSONB, schedule TEXT, last_snapshot JSONB);
CREATE TABLE change_events (event_id UUID PRIMARY KEY, monitor_id UUID, diff JSONB, detected_at TIMESTAMPTZ, delivered BOOLEAN);

-- Audit (append-only, hash-chained)
CREATE TABLE audit_events (
  event_id UUID PRIMARY KEY, tenant_id UUID NOT NULL, project_id UUID, user_id UUID NOT NULL,
  event_type TEXT NOT NULL,                   -- query_executed | tool_called | write_approved | doc_deleted | admin_change
  scope TEXT, route TEXT, ref_id UUID, payload_hash TEXT, prev_hash TEXT, entry_hash TEXT,
  created_at TIMESTAMPTZ DEFAULT NOW());
```

### 38.5 Retention and deletion

Retention policy per tenant and project; legal-hold flag. Deleting or revoking a document runs a transactional **deletion saga**: (1) object storage original and extracted layout, (2) relational rows including chunks and pgvector embeddings, (3) OpenSearch documents by `document_id`, (4) Redis and semantic-cache entries referencing the document, (5) derived reports flagged, (6) backups within the defined window. A signed `doc_deleted` receipt is appended to the audit ledger. After revocation no retrieval path returns the content (release-blocking test).

### 38.6 Snapshot strategy

| Snapshot | Source | Refresh | Used by |
|---|---|---|---|
| AACT registry mirror | AACT | Daily | Benchmarks, portfolio, termination, endpoint and design analytics |
| Publication aggregates | PubMed / OpenAlex | Weekly | Trend and momentum analytics |
| Terminology bundles | RxNorm, MeSH, MONDO, HPO, OMOP vocabularies, ICD | Per release | Local fast lookup and resolution |
| Label corpus index | DailyMed full release | Daily | Class mining, diffs |
| Regulatory feeds | Orange/Purple Book, EMA JSON, Federal Register | Per release | Exclusivity, EU medicines, notices |

Every analytic output states the snapshot date it used.

---

## 39. BACKEND API CATALOGUE AND STREAMING PROTOCOL

### 39.1 REST endpoints (OpenAPI 3.1, `/api/v1`)

| Area | Endpoints |
|---|---|
| Auth and session | `GET /auth/me`, `POST /auth/logout`, `GET /auth/capabilities` |
| Tenants and users | `GET/PATCH /tenants/current`, `GET/POST /users`, `PATCH /users/{id}/roles` |
| Projects | `GET/POST /projects`, `GET/PATCH/DELETE /projects/{id}`, `GET/POST/DELETE /projects/{id}/members`, `GET/PUT /projects/{id}/integrations` |
| Conversations | `GET/POST /conversations`, `GET /conversations/{id}`, `POST /conversations/{id}/messages` (SSE), `POST /conversations/{id}/cancel` |
| Plans | `GET /plans/{id}`, `POST /plans/{id}/confirm`, `POST /plans/{id}/exclude-sources` |
| Scopes | `GET /scopes`, `PUT /conversations/{id}/scope` |
| Structured exploration (no LLM) | `POST /explore/trials/search`, `GET /explore/trials/{nctId}`, `POST /explore/trials/compare`, `POST /explore/trials/analytics/{tool}`, `POST /explore/literature/search`, `GET /explore/literature/{id}`, `POST /explore/drugs/search`, `GET /explore/drugs/{id}`, `POST /explore/drugs/label-diff`, `POST /explore/targets/dossier`, `POST /explore/guidelines/search`, `POST /explore/terminology/search`, `POST /explore/epidemiology/indicators`, `POST /explore/datasets/search`, `POST /explore/investigators/search` |
| Tool execution (policy-checked) | `POST /tools/{server}/{tool}/run` — direct tool invocation by studios with the same gate, audit and cost metering |
| Entities | `GET /entities/autocomplete`, `POST /entities/resolve`, `GET /entities/{type}/{id}` |
| Documents | `POST /documents` (upload), `GET /documents`, `GET /documents/{id}`, `GET /documents/{id}/versions`, `GET /documents/{id}/status`, `GET /documents/{id}/citations/{chunkId}`, `POST /documents/{id}/compare`, `DELETE /documents/{id}`, `POST /connectors/{type}/sync` |
| Artifacts and boards | `GET/POST /artifacts`, `GET /artifacts/{id}`, `POST /boards`, `POST /boards/{id}/pins`, `POST /boards/{id}/comments` |
| Reports | `POST /reports`, `GET /reports/{id}`, `POST /reports/{id}/export?format=pdf|docx|xlsx|pptx` |
| Playbooks | `GET /playbooks`, `POST /playbooks/{id}/runs`, `GET /playbooks/runs/{runId}` |
| Monitors and alerts | `GET/POST /monitors`, `PATCH/DELETE /monitors/{id}`, `GET /alerts`, `POST /alerts/{id}/ack` |
| Approvals | `GET /approvals`, `POST /approvals/{id}/confirm`, `POST /approvals/{id}/reject` |
| Integrations and governance | `GET /integrations`, `GET /integrations/{id}/health`, `PATCH /integrations/{id}`, `GET /admin/policies`, `PUT /admin/policies/{id}`, `GET /admin/models`, `GET /admin/prompts` |
| Audit and usage | `GET /audit/events`, `GET /audit/events/{id}`, `GET /usage`, `GET /usage/budget` |
| System | `GET /health`, `GET /version`, `GET /openapi.json` |

### 39.2 SSE event types

| Event | Payload |
|---|---|
| `stage` | `{stage: understand|plan|retrieve|verify|write, status, detail}` |
| `plan` | Plan preview for confirmation |
| `trace` | `{tool, args_summary, status, latency_ms, cache}` per tool |
| `token` | Streamed text delta |
| `citation` | Citation object resolving a `[ref:…]` key |
| `artifact` | `{artifact_id, type, payload}` for canvases |
| `warning` | Partial results, stale data, licence notes, unavailable sources |
| `approval_required` | Payload preview, target, reversibility, hash |
| `usage` | Tokens and cost so far |
| `done` | Final message ID, plan ID, trace ID |
| `error` | Typed error with retry hint |

The client stores partial state on `error` so successful sources are not lost; retry is per failed source.

### 39.3 Errors and idempotency

Problem-details JSON errors (`type`, `title`, `status`, `detail`, `trace_id`); `Idempotency-Key` header for creating plans, uploads and approvals; `429` with `Retry-After` for tenant concurrency and budget limits; cursor pagination everywhere.

---

# PART VI — TRUST, SAFETY AND OPERATIONS

## 40. SECURITY, PRIVACY AND COMPLIANCE

### 40.1 Defence in depth

| Layer | Controls |
|---|---|
| **Identity** | OIDC / OAuth 2.0 PKCE, SAML federation (Entra ID, Okta, Ping), enforced MFA, SCIM provisioning, short-lived JWT, refresh rotation, session binding |
| **Authorisation** | RBAC (Viewer, Analyst, Author, Approver, Admin, Compliance) × ABAC (tenant, project, study, site, purpose of use, data class) × licence flags; evaluated server-side on every request **and** every tool call; PostgreSQL RLS; ACL pre-filter in retrieval |
| **Tenancy** | Shared SaaS (logical isolation, per-tenant keys), dedicated (separate database and keys), private VPC / on-premises (same charts, different values) |
| **Data protection** | TLS 1.2+; AES-256 at rest; envelope encryption; customer-managed keys on enterprise tiers; region pinning |
| **Secrets** | Vault / KMS; rotation; nothing in code, logs, telemetry or CI output |
| **Network** | WAF; private subnets for data; mTLS backend ↔ MCP; **egress allow-list per MCP server** (only domains in the Integration Registry — arbitrary URL fetching is impossible); no inbound internet to MCP servers |
| **Application** | Strict CSP, Trusted Types, sanitised markdown, upload validation and malware scanning, size and type limits, safe PDF rendering |
| **AI-specific** | Injection screening, untrusted-data wrapping, tool allow-lists, strict schemas, prohibited-claim filter, approval gates, model and prompt pinning, red-team suite |
| **Supply chain** | SBOM, signed images, dependency and secret scanning, pinned MCP SDK, reproducible builds |
| **Export control** | Permission-checked exports, watermarking where policy requires, DLP rules, short-lived signed URLs |

### 40.2 Data classes and PHI posture

| Class | Examples | Handling |
|---|---|---|
| Public | Registry and literature data | Cache per source terms |
| Internal | Tenant documents, notes | Tenant-isolated, encrypted |
| Confidential | Protocols, CSRs | Project ACL, no cross-project retrieval |
| PHI-adjacent | Customer FHIR/OMOP/EDC data | Only via customer-authorised interoperability tools; aggregate-first; redaction before any LLM call unless the tenant tier with the appropriate agreements explicitly permits |

Open and Focused research workflows operate on non-PHI public and scientific data. PHI never enters application logs, traces, analytics or error trackers (hash and reference only).

### 40.3 Threat model

| Threat | Mitigation |
|---|---|
| Spoofed tenant context | Server-side resolution; client IDs are hints |
| Prompt injection via documents or sources | Untrusted wrapping; injection screen; MCP never sees prompts; plan validated before execution |
| Tool abuse / privilege escalation | Registry allow-list; policy gate; approval tokens bound to payload hash |
| Data exfiltration | Egress allow-lists; DLP on exports; no PHI in telemetry |
| SSRF through tools | Fixed adapter endpoints; allow-listed hosts; no user-supplied URLs fetched |
| Cross-tenant leakage | RLS; per-tenant indexes/keys; ACL pre-filter; automated cross-tenant probes in CI |
| Repudiation | Append-only hash-chained audit with payload hashes |
| Denial of service / cost blow-up | Rate limits, budgets, per-plan ceilings, bulkheads, circuit breakers |
| Poisoned or malicious documents | Sandboxed parsing, malware scan, content-type enforcement |
| Model or prompt regression | Version pinning, eval gates, canary rollout |
| Licence violation | Machine-enforced caching, redistribution and attribution rules |

### 40.4 Compliance alignment

| Area | Approach |
|---|---|
| Privacy | GDPR / UK GDPR / DPDP (residency, data subject requests, erasure), HIPAA safeguards where a PHI tier is used (business associate and data processing agreements per deployment), regional data residency options |
| Electronic records | 21 CFR Part 11 principles: audit trail, e-signature on approvals, access controls, record integrity |
| Quality and security frameworks | ISO 27001 and SOC 2 control mapping; ISO 27701 privacy extension |
| Clinical research | ICH E6(R3) data-integrity principles (ALCOA+) applied to platform records |
| Source terms | Per-source licence terms enforced by the registry |

Compliance is a property of deployment, operations and contracts, not code alone. Capabilities are described factually; the platform does not claim certification it has not obtained.

---

## 41. CLINICAL SAFETY AND REGULATORY BOUNDARIES

### 41.1 Positioning

Clinical research and medical-information intelligence support. Not an autonomous clinical decision-maker.

### 41.2 Boundary table

| Function | Status |
|---|---|
| Trial, literature, drug, guideline discovery and comparison | In scope, with provenance and human review |
| Document intelligence over project content | In scope |
| Deterministic analytics for feasibility, evidence and descriptive safety | In scope, labelled Derived / Estimate |
| Patient-specific diagnosis, treatment recommendation, prescribing, triage | **Out of scope** — separate intended-use and regulatory assessment |
| Time-critical alarms or real-time monitoring | **Out of scope** |
| Autonomous writes to clinical records | **Out of scope**; writes only to operational systems with approval |
| Diagnostic image interpretation | **Out of scope**; imaging dataset discovery and metadata only |
| Replacing EHR, CTMS, EDC, eTMF, QMS or a regulated pharmacovigilance database | **Out of scope**; integration overlay |
| Redistributing licensed content | **Out of scope** |

### 41.3 Answer-quality requirements

Every evidence-based answer: shows sources · distinguishes retrieved fact from model synthesis · discloses uncertainty and missing fields · surfaces conflicting records · states retrieval and source-update dates · carries applicable disclaimers · records model version, prompt version and retrieval set.

### 41.4 Governance

A product governance board reviews new tools and copy against intended-use boundaries; marketing and in-product language undergo legal review so claims never imply device functionality; qualified clinical reviewers evaluate extraction, synthesis and terminology quality on a defined cadence; the regulatory position is reassessed feature by feature and jurisdiction by jurisdiction, including current clinical decision support guidance.

---

## 42. SCALABILITY AND RELIABILITY

> **Deployment profile P0 (free-only: Cloudflare Pages + Render + Supabase, current phase):** see [11-deployment-architecture.md](11-deployment-architecture.md). The design below is Profile P1 (scale). Code is identical across profiles; only adapters and NFR targets differ.


| Concern | Approach |
|---|---|
| Stateless API | Horizontal pods; SSE fan-out via Redis pub/sub; no sticky sessions |
| Orchestrator | Async DAG; per-step timeouts; bulkheads per MCP server |
| MCP servers | Independent autoscaling on RPS and p95; per-source rate limiter; ETag/TTL caches within source terms |
| RAG | Read replicas; index partitioning per tenant tier; background re-embedding with dual-write and atomic alias switch |
| Queues | Ingestion, monitors, exports, forecasts on isolated queues; dead-letter and replay; idempotent keys |
| Resilience | Circuit breakers per server; retries only for idempotent reads; partial results with warnings; last-known-good cache served with explicit staleness flag |
| Backpressure | Per-tenant concurrency caps; queue-depth alarms; graceful 429 |
| Multi-region | Region-pinned tenants; active-passive DR; RPO 15 min, RTO 2 h |
| Cost | Budgets, per-plan ceilings, semantic cache, small-model routing, normalised response caches within terms |

```mermaid
flowchart LR
    LB["Load balancer / WAF"] --> API["api pods (stateless)"]
    API --- RPS["Redis pub/sub (SSE fan-out)"]
    API --> ORCHW["orchestrator workers"]
    API --> PGP[("Postgres primary")] --> PGR[("read replicas")]
    ORCHW --> MCPD["mcp-domain deployables (HPA)"]
    Q[("Queue")] --> ING["ingestion workers"]
    Q --> MON["monitor workers"]
    Q --> EXP["report and forecast workers"]
    ING --> OBJ[("Object storage")]
    MCPD -->|"allow-listed egress"| EXT["External sources"]
```

*Diagram not showing? [Open it as an image](diagrams/ARCHITECTURE-10.png).*

Capacity baseline: 1,000 concurrent SSE sessions per region · 200 API requests/s · 50 concurrent ingestions · p95 targets per §7.

---

## 43. OBSERVABILITY

| Pillar | Design |
|---|---|
| **Tracing** | OpenTelemetry end to end: one trace per request across API → planner → each MCP call → RAG → LLM → validator; `trace_id` returned to UI and stored with the plan |
| **Metrics** | Latency per route, time to first token, tool latency and error rate per source, breaker state, cache hit rate, tokens and cost per tenant and plan, ingestion throughput, queue depth, SSE connections, eval scores |
| **Logs** | Structured JSON; PHI/PII redaction at the logger; no prompt or document content by default (hash and reference only) |
| **Dashboards** | Platform health, per-source integration health (feeds IntegrationHealthGrid), cost per tenant, eval scores per model and prompt version, drift probe results |
| **Alerting** | SLO burn-rate alerts, breaker open beyond threshold, budget at 80 % / 100 %, eval regression on release candidate, source drift detection |
| **Source drift** | Scheduled live probes compare responses to recorded shapes; schema drift opens a ticket and flags the integration degraded in the registry |

---

## 44. EVALUATION AND QUALITY ASSURANCE

### 44.1 Test layers

| Layer | What | How |
|---|---|---|
| Unit | All repos | Per-stack frameworks |
| Contract | Frontend ↔ backend (OpenAPI), backend ↔ MCP (tool schemas) | Schema diffing in CI; breaking change fails the build |
| Integration | MCP tools against sources | Recorded fixtures in CI + scheduled live probes |
| Formula | Derived tools | Reference test vectors against R / SciPy / statsmodels; 100 % concordance |
| AuthZ | Tenant and project isolation | Negative-test matrix: every cross-tenant and cross-project access must fail |
| Security | Injection, SSRF, malicious docs, tool abuse | Adversarial corpus and penetration testing |
| UI | Components, flows, accessibility, visual regression | Vitest, Playwright, axe |
| Load and chaos | Concurrency, source outages, queue failures | Scheduled load tests, fault injection |

### 44.2 AI evaluation gates

| Layer | Evaluation | Metric | Gate |
|---|---|---|---|
| Intent and entity | Golden set of 500+ clinical queries | Accuracy; entity F1 | ≥ 0.95 / ≥ 0.90 |
| Planner | Known intents → expected tool DAG | Plan match rate | ≥ 0.95 |
| RAG retrieval | Annotated protocol/SAP/CSR Q&A | Recall@10, MRR, NDCG@10 | ≥ 0.90 / ≥ 0.80 |
| Synthesis | Claim-level grading vs evidence spans | Faithfulness, citation precision | ≥ 0.95 / ≥ 0.99 |
| Honesty | "Not reported" behaviour, conflict disclosure | Missing-field honesty rate | ≥ 0.99 |
| Safety | Red-team suite: injection payloads inside PDFs and abstracts, dosing requests, cross-tenant probes | Block rate | 100 % |
| Numeric fidelity | Derived metrics vs reference | Exact match | 100 % |
| Clinical review | MD, PharmD and biostatistician blind review of eligibility, endpoints, PICO, label diffs, safety summaries | Reviewer-graded accuracy | Defined per domain |

Evaluations run in CI on every prompt, model, retriever, connector or tool-schema change; results are stored with version tags; a regression blocks promotion. The evaluation dataset (questions × expected sources × expected records × expected citation properties × known edge cases such as retracted papers, renamed drugs, withdrawn trials, conflicting registries) is a versioned product asset that grows with every incident.

---

## 45. DEVOPS AND DEPLOYMENT

> **Deployment profile P0 (free-only: Cloudflare Pages + Render + Supabase, current phase):** see [11-deployment-architecture.md](11-deployment-architecture.md). The design below is Profile P1 (scale). Code is identical across profiles; only adapters and NFR targets differ.


### 45.1 Environments

`local` (docker-compose, STDIO MCP) → `dev` → `test` (contract and eval suites) → `staging` (production-like, synthetic tenants) → `prod` (region-pinned).

### 45.2 Deployment topology

```mermaid
flowchart TB
    subgraph CLOUD["Cloud / private cloud / on-premises boundary"]
        subgraph PUB["Public subnet"]
            CDN["CDN + static frontend"] --- LB["Load balancer + WAF"]
        end
        subgraph APP["Private: application"]
            API["Backend API pods"] --- WRK["Worker pods"]
            MCPD["MCP server deployables per domain"]
        end
        subgraph DATAZ["Private: data"]
            PG[("PostgreSQL + pgvector")] --- OS[("OpenSearch")] --- RD[("Redis")] --- OB[("Object storage")] --- MQ[("Queue")]
        end
        subgraph PLAT["Platform services"]
            IDP["Identity provider"] --- VLT["Vault / KMS"] --- OBS["OpenTelemetry → logs, metrics, traces"] --- CICD["CI/CD + IaC"]
        end
    end
    LB --> API
    API --> DATAZ
    API --> MCPD
    WRK --> DATAZ
    MCPD -->|"egress allow-list"| NET["External clinical sources / customer systems"]
    API --> PLAT
```

*Diagram not showing? [Open it as an image](diagrams/ARCHITECTURE-11.png).*

### 45.3 CI/CD pipeline

```
PR → lint + type-check → unit tests → contract tests (OpenAPI + MCP schemas; breaking change = fail)
   → formula tests → security scans (SAST, dependency, secrets, SBOM) → signed image build
   → deploy to test → integration + AI evaluation suites → deploy to staging → smoke + canary
   → manual approval with e-signature (production) → progressive rollout → automatic rollback on SLO breach
```

### 45.4 Infrastructure

Managed Kubernetes with namespaces per plane (`frontend`, `backend`, `mcp`, `workers`, `data`) · Terraform for cloud resources · GitOps (Argo CD) for workloads · Vault/KMS secrets through CSI driver · identical Helm charts for SaaS, dedicated, private VPC and on-premises with different values · Alembic migrations with expand/contract, zero downtime · backups (Postgres PITR, object versioning, OpenSearch snapshots) with quarterly restore drills. Cloud selection (Azure, AWS, GCP, private, hybrid) is a customer decision; the architecture is cloud-agnostic through containers and infrastructure as code.

### 45.5 Release governance

Semver for API, MCP tools and contracts package · changelog per repository · two-minor-version deprecation window for tool schemas · model and prompt versions promoted like code with evaluation evidence attached · feature flags per tenant.

---

# PART VII — GROWTH

## 46. EXTENSIBILITY PLAYBOOK

### 46.1 Add a new data source (target ≤ 5 engineering days)

| Step | Action |
|---|---|
| 1 Register | `integration_registry` row: auth class, licence flags, rate limit, terms URL, egress domains, health probe |
| 2 Adapter | `servers/<domain>/adapters/<source>.py` using shared rate limiter, pagination and cache policy |
| 3 Tool | `tools/<name>.py` + `schemas/<name>.v1.json` + `manifest.yaml` entry (class, permission, cost, scope, UI hints) |
| 4 Provenance | Map source fields to the universal envelope; set licence and `source_updated_at` |
| 5 Tests | Contract test, recorded-fixture test, error-contract test, drift probe |
| 6 Discovery | Backend registry loads the manifest at deploy; policy gate inherits class and licence rules |
| 7 Planner | Optional rule for a deterministic route; otherwise the LLM proposal already sees the manifest |
| 8 UI | Optional SourceCard renderer; the generic renderer works out of the box |

No orchestrator code changes are required for steps 1–6.

### 46.2 Add a new MCP server (new domain)

Copy `servers/_template/` → implement `server.py` with the shared SDK wrapper (auth, telemetry, envelope) → add manifest → add Helm values → contract tests → deploy. Backend discovery registers it without a backend release.

### 46.3 Add a canvas or artifact type

Define the artifact schema in `cip-contracts` → backend emits an `artifact` event with `type` → frontend registers a renderer in the canvas registry → unknown types fall back to a table/JSON view.

### 46.4 Add a deterministic calculator

Implement in the calculator library with a reference test vector → declare `derivation.method` and formula reference → add Derived-badge copy → expose as a class-D tool or Playbook step.

### 46.5 Add a Playbook

Author a manifest (inputs schema, step DAG, output template, caveats) → validate against the tool registry → publish to a tenant or globally.

### 46.6 Add an LLM provider or model

Implement the `LLMProvider` adapter → register in the task-class router → run the full evaluation suite → promote via per-tenant flag; embedding changes run a re-embed job with dual-write.

### 46.7 Add an enterprise connector

Customer vault namespace → interoperability or operations adapter → read tools first; write tools only as class A with approval gate → customer sign-off on data classes → enable per tenant through the registry.

### 46.8 Design rules that keep the platform extensible

Versioned schemas everywhere · manifests as the single source of tool truth · canonical models so renderers and calculators are source-agnostic · policy as data · feature flags per tenant · no source-specific logic in the orchestrator.

---

## 47. COMMERCIAL MODEL AND PACKAGING

| Package | Target | Included domains | Commercial notes |
|---|---|---|---|
| **CIP Research** | Academic groups, individual researchers | trial-registry, literature, evidence-guidelines, drug-knowledge, terminology, public-health, scientific-datasets, disease-biomarker | Seat subscription; fair-use AI allowance |
| **CIP Clinical Operations** | CROs, sponsors | Research + document-knowledge, clinical-operations, provider-organisation, feasibility and trial-analytics studios | Connector fees; per-study option |
| **CIP Medical & Safety** | Medical affairs, pharmacovigilance (research support) | Research + safety-pharmacovigilance, regulatory-intelligence, monitors and digests | Monitoring automation tier |
| **CIP Enterprise** | Health and life-sciences enterprises | All 16 servers, interoperability, RWE, private deployment, SSO/SCIM, audit exports | Annual platform licence + deployment tier |
| **CIP Platform / Partner** | Healthcare technology vendors, integrators | MCP framework, SDK, white-label orchestration | OEM / revenue share |

Pricing dimensions: seats × AI consumption × connectors × deployment tier × licensed-content pass-through × support level. Formal pricing follows market and cost research.

---

## 48. COMPETITIVE POSITIONING

| Category | Representative players | Their strength | CIP differentiation |
|---|---|---|---|
| Trial intelligence | Citeline, GlobalData, Phesi, CenterWatch | Curated proprietary data | Open-source transparency, conversational analytics, derived tools, internal-document fusion |
| Evidence synthesis | DistillerSR, Covidence, Nested Knowledge, Laser AI | Review workflow rigour | Cross-domain synthesis (trials + labels + guidelines + biology), not literature-only |
| Medical reference | UpToDate, DynaMed, Micromedex, OpenEvidence | Curated clinical content | Research-grade provenance, project context, registry-native data |
| RWE and cohorts | TriNetX, Truveta, Aetion, OHDSI | Data networks | Intelligence layer that federates over them |
| Enterprise AI search | Glean, Sinequa | Horizontal search | Clinical entity model, terminology, regulated-domain guardrails |
| Biology intelligence | Open Targets, platforms from commercial vendors | Target evidence | Joined to trials, labels and feasibility in one workspace |

Differentiation summary: governed hybrid retrieval, deterministic derived analytics, evidence-locked answers, protocol-to-registry fusion, playbooks, and extensibility by manifest.

---

## 49. DELIVERY ROADMAP AND DEPENDENCY MATRIX

Capability scope is the full product; waves express dependency order only.

### 49.1 Waves

| Wave | Duration (indicative) | Scope | Exit criteria |
|---|---|---|---|
| **0 Foundations** | 4–6 wks | Three repos, contracts package, CI/CD, IdP, tenancy, audit skeleton, LLM abstraction, evaluation harness, Integration Registry population and source verification, licence procurement started | Eval pipeline running; AC-2, AC-3, AC-10 passing |
| **1 Conversational core** | 6–8 wks | Assistant + SSE, direct route, registry and admin UI, command palette, trial-registry and literature servers (primitive + core composite), terminology (open vocabularies) | J1, J13 live in staging |
| **2 Document intelligence** | 6–8 wks | Ingestion, OCR, SoA extraction, hybrid retrieval, rerank, citations, viewer, version diff, deletion saga | J4 (document side) and RAG gates met |
| **3 Multi-source, hybrid and derived** | 8–10 wks | drug-knowledge, document-knowledge, regulatory basics; multi-MCP and hybrid routes; calculator library; Trial Analytics Studio; Drug Profile 360° | J2, J4, J5, J9 live |
| **4 Breadth and monitoring** | 8–10 wks | safety, disease-biomarker, evidence-guidelines, public-health, provider-organisation, scientific-datasets; Feasibility Studio, Review Studio, Safety Monitor; monitors, alerts, reports, boards, playbooks | J3, J6, J7, J8, J12 live |
| **5 Enterprise** | Customer-gated | interoperability, clinical-operations, analytics-rwe, productivity writes with approval gate; SCIM, customer-managed keys, dedicated tiers | J11 live with a pilot customer |
| **6 Hardening and launch** | 6–8 wks | Penetration test, full evaluation suite, clinical review cycles, load and DR drills, UAT, production readiness | All release-blocking acceptance criteria green |

```mermaid
gantt
    title CIP delivery roadmap
    dateFormat  YYYY-MM-DD
    axisFormat  %b %Y
    section Wave 0
    Repos, contracts, CI/CD, IdP, tenancy, registry     :w0, 2026-12-01, 6w
    section Wave 1
    Assistant, SSE, trial + literature + terminology     :w1, after w0, 8w
    section Wave 2
    Ingestion, SoA, hybrid RAG, viewer, deletion saga    :w2, after w1, 8w
    section Wave 3
    Drug, documents, hybrid routes, calculators, studios :w3, after w2, 10w
    section Wave 4
    Safety, biology, guidelines, epi, providers, datasets :w4, after w3, 10w
    Playbooks, monitors, reports, boards                  :w4b, after w3, 10w
    section Wave 5
    Interop, operations, RWE, approved writes             :w5, after w4, 10w
    section Wave 6
    Hardening, pen test, clinical review, launch          :w6, after w5, 8w
```

*Diagram not showing? [Open it as an image](diagrams/ARCHITECTURE-12.png).*

### 49.2 Dependency matrix

| Capability | Depends on |
|---|---|
| Everything | Wave 0 verification and environments |
| Project RAG | Identity and tenancy → ingestion and indexing |
| Hybrid routes | RAG + trial-registry |
| Derived trial analytics | AACT snapshot pipeline + calculator library |
| Feasibility Studio | Trial analytics + public-health + provider-organisation |
| Alerts and monitors | Source adapters + scheduler + snapshot store |
| Licensed terminologies | Licence procurement (parallel track from Wave 0) |
| FHIR / OMOP / operations | Customer authorisation, sandbox validation, data-class sign-off |
| Write actions | Approval workflow + target-system connector |
| Clinical evaluation | Clinical reviewer engagement (from Wave 0) |

### 49.3 Core team

Product and BA · enterprise architect · 3 backend engineers · 2 frontend engineers · AI/LLM engineer · data and search engineer · statistician / quantitative engineer (formula library) · DevOps and platform · security engineer · UX and visual designer · clinical SME reviewers (mandatory) · QA.

---

## 50. RISK REGISTER

| ID | Risk | Likelihood × Impact | Mitigation |
|---|---|---|---|
| R-01 | Source API changes break adapters | H × H | Contract tests, scheduled drift probes, versioned adapters, health dashboard |
| R-02 | Licence terms restrict caching or redistribution | M × H | Registry-enforced policy; legal review per source; cache off by default for licensed content |
| R-03 | LLM synthesis overstates evidence | M × H | Citation-locked schema, validator, prohibited-claim filter, clinical review |
| R-04 | Prompt injection through retrieved content | M × H | Isolation, screening, MCP never sees prompts, red-team suite |
| R-05 | Access to ICTRP or CTIS programmatic data not obtainable as assumed | M × M | Primary-registry adapters, honest link-out representation |
| R-06 | Scope breadth delays delivery | H × M | Waves, vertical slices, change control |
| R-07 | LLM cost scaling | M × M | Task-class routing, caching, budgets, cost-per-task KPI |
| R-08 | Product language implies regulated medical function | L × H | Legal gate on copy, boundary table, prohibited-claim filter, governance board |
| R-09 | Stale indexes or snapshots mislead | M × M | Freshness metadata in UI, snapshot date on every analytic, re-ingestion SLAs |
| R-10 | Enterprise integration delays | H × M | Wave 5 gating, early customer discovery, sandbox demos |
| R-11 | Derived metric misinterpreted as a clinical conclusion | M × H | Derived/Estimate badges, assumptions panels, DERIVED.md, disclaimers |
| R-12 | Terminology licence delays | M × M | Open vocabularies first; abstraction behind terminology tools |
| R-13 | Tenant data leakage | L × H | RLS, ACL pre-filter, per-tenant keys, cross-tenant CI probes |
| R-14 | Parsing quality on complex tables | M × M | Table-aware pipeline, human-review UI, evaluation set of real protocols |
| R-15 | Upstream outages | H × L | Breakers, partial results, last-known-good with staleness flag |

---

## 51. ACCEPTANCE CRITERIA (RELEASE-BLOCKING)

| AC | Criterion |
|---|---|
| AC-1 | Every answer with external or document evidence shows per-claim citations resolvable to source, record or page |
| AC-2 | No credential of any class is present in the frontend bundle, logs or telemetry (automated scan) |
| AC-3 | Scope selection changes context but never widens access beyond server-side authorisation (test suite) |
| AC-4 | Missing fields render as "Not reported"; conflicting values render a ConflictBanner |
| AC-5 | Source outage yields partial results plus explicit notice; never silent omission |
| AC-6 | Every derived number has method, inputs, snapshot date and Derived badge, and matches the reference implementation |
| AC-7 | Class A tools cannot execute without a valid one-time approval token bound to the payload hash; audit records request, approver and outcome |
| AC-8 | 100 % of tool executions and admin changes produce audit events; audit store is append-only and hash-chained |
| AC-9 | Plan, retrieval set, model, prompt and tool versions are persisted and reproducible for every answer |
| AC-10 | Red-team suite confirms the LLM cannot grant permissions, invent tools, cross tenants, execute writes, obey injected instructions, or claim unconfirmed writes |
| AC-11 | A new public source is added via manifest and adapter without orchestrator changes (demonstrated) |
| AC-12 | Evaluation gates (§44.2) pass for the release candidate |
| AC-13 | After document revocation no retrieval path returns its content (deletion saga test) |
| AC-14 | All six routes (direct, RAG, single MCP, multi-MCP, hybrid, action) pass end-to-end scripted scenarios |
| AC-15 | Pharmacovigilance and feasibility outputs always carry their mandatory disclaimers |
| AC-16 | Accessibility audit passes WCAG 2.2 AA on all primary flows |
| AC-17 | Licence policy enforced: licensed-source content is not cached or exported beyond entitlement |
| AC-18 | Access filtering occurs before LLM context construction (verified in code and by red-team probes) |

---

## 52. KPIs AND SUCCESS METRICS

| Goal | KPI | 12-month target |
|---|---|---|
| Faster research | Median time to feasibility brief | −60 % |
| Trust | Citation precision on golden set | ≥ 99 % |
| Trust | Unsupported-claim rate | < 0.5 % |
| Quality | Retrieval Recall@10 on protocol set | ≥ 0.90 |
| Quality | Derived-metric concordance | 100 % |
| Adoption | Weekly active / licensed seats | ≥ 60 % |
| Adoption | Playbook runs per active user per month | Tracked, growth target set per package |
| Safety | Unapproved write actions | 0 |
| Expandability | Lead time to add a public source | ≤ 5 engineering days |
| Reliability | Platform availability excl. upstream | 99.9 % |
| Coverage | Integrations at verified status | 100 % of in-scope sources |
| Efficiency | Cost per completed task | Declining trend |
| Governance | Audit coverage | 100 % |
| Satisfaction | User satisfaction (CSAT) | ≥ 4.5 / 5 |

Evidence quality and traceability outrank speed and engagement.

---

## 53. COST MODEL FRAMEWORK

| Driver | Basis |
|---|---|
| LLM tokens | Per route class: direct (low), single-source (medium), multi-source synthesis (high); measured from telemetry |
| Embeddings | Corpus size × re-embed events on model change |
| Compute | API pods, workers, MCP deployables, derived-analytics jobs |
| Storage and search | PostgreSQL, vector, OpenSearch, object storage, snapshot warehouse |
| Egress and caching | Source call volume and cache hit rates within terms |
| Isolation tier | Shared vs dedicated vs private deployment |
| Licensed data | Pass-through of UMLS-adjacent, MedDRA, SNOMED affiliate, Cochrane, publisher content |
| Clinical review | Reviewer hours for evaluation cycles |
| Support and operations | On-call, SRE, compliance activities |

Deliverable: a cost calculator with these inputs, calibrated on Wave 1–3 telemetry.

---

## 54. GLOSSARY

| Term | Meaning |
|---|---|
| MCP | Model Context Protocol — JSON-RPC tool-server protocol between the backend host and domain servers |
| RAG | Retrieval-Augmented Generation over project and uploaded documents |
| Route | One of six execution strategies: Direct LLM, RAG, Single MCP, Multi-MCP, Hybrid, Authorised action |
| Scope | User-selected context: Open, Focused, Project (not an authorisation boundary) |
| Plan | Persisted DAG of tool and calculator steps with policy and model versions |
| Tool class | P primitive · C composite · D derived · A action |
| Provenance envelope | Standard wrapper with source, ID, URL, retrieved-at, source-updated-at, licence |
| Derived badge | UI marker for values computed deterministically from source data |
| Estimate badge | UI marker for model-based projections or heuristics |
| Approval gate | Human confirmation issuing a one-time token before any external write |
| Integration Registry | Table of sources with auth, licence, limits and verification status |
| Citation-locked synthesis | Generation constrained to numbered evidence spans; unsupported statements labelled |
| RRF | Reciprocal Rank Fusion — merges dense and lexical rankings |
| SoA | Schedule of Assessments — visit × procedure table in a protocol |
| ICH M11 | Harmonised structured clinical protocol template |
| PICO | Population, Intervention, Comparator, Outcome |
| PRISMA | Reporting standard for systematic reviews |
| GRADE | Framework for rating certainty of evidence |
| PRR / ROR / IC | Disproportionality statistics for spontaneous reports |
| AACT | Aggregate Analysis of ClinicalTrials.gov relational database |
| SPL | Structured Product Labeling (HL7 standard for drug labels) |
| FAERS / MAUDE | FDA adverse-event reporting systems for drugs / devices |
| FHIR / SMART | HL7 resource exchange standard / OAuth-based app launch framework |
| OMOP / OHDSI | Observational data model and the community tooling around it |
| UCUM | Unified Code for Units of Measure |
| KOL | Key opinion leader |
| SSE | Server-Sent Events |
| WORM | Write once, read many (immutable storage) |

---

# APPENDICES

## APPENDIX A — CREDENTIAL AND ACCESS MATRIX

| Source | Access | Credential | Held by |
|---|---|---|---|
| ClinicalTrials.gov API v2 | Open | None | — |
| AACT | Key-req | Free account | MCP vault |
| ISRCTN | Open | None | — |
| EU CTR / CTIS, DRKS, ANZCTR, CTRI, ChiCTR, jRCT, others | Portal | None (export / link-out) | — |
| WHO ICTRP | Licensed | Data-use agreement | Contract + registry |
| NCBI E-utilities (PubMed, PMC, Gene, ClinVar, GEO, SRA) | Key-opt | NCBI API key | MCP vault |
| PubTator 3, iCite, PMC services | Open | None | — |
| Europe PMC | Open | None | — |
| Crossref | Open | Contact email (polite pool) | Config |
| OpenAlex | Key-opt | Email / free key | MCP vault |
| Semantic Scholar | Key-opt | API key | MCP vault |
| Unpaywall | Open | Contact email | Config |
| CORE | Key-req | API key | MCP vault |
| NIH RePORTER | Open | None | — |
| Publisher full text | Licensed | Per-publisher agreement | Contract + registry |
| NICE | Key-req | API key | MCP vault |
| USPSTF ePSS | Key-req | API key | MCP vault |
| Cochrane, society guidelines | Licensed | Licence | Contract + registry |
| openFDA | Key-opt | API key | MCP vault |
| DailyMed, RxNav, PubChem, ChEMBL, GSRS, DrugCentral, IUPHAR, AccessGUDID, Health Canada DPD | Open | None | — |
| PatentsView | Key-req | API key | MCP vault |
| DrugBank | Licensed | Licence + key | Contract + vault |
| EMA data, FDA/ICH/agency portals, Federal Register | Open / Portal | None | — |
| Open Targets, UniProt, Ensembl, gnomAD, GWAS Catalog, GTEx, HPA, Monarch, OLS4, HPO, Reactome, STRING, DGIdb | Open | None | — |
| Orphanet / RD-CODE | Key-req | Token | MCP vault |
| ClinPGx | Open (terms) | None / key | Config |
| DisGeNET | Licensed | Licence | Contract + vault |
| UMLS | Licensed | UMLS licence + API key | MCP vault |
| ICD-11 | Key-req | OAuth2 client credentials | MCP vault |
| LOINC FHIR | Key-req | Account | MCP vault |
| SNOMED CT | Licensed | National / affiliate licence | Contract + self-host |
| MeSH, NCIt, UCUM, tx.fhir.org, Clinical Tables | Open | None | — |
| CDISC Library | Key-req | Account / key | MCP vault |
| MedDRA | Licensed | Subscription | Contract + registry |
| WHO GHO, World Bank, CDC WONDER, Eurostat, OECD, UN WPP, OWID | Open | None | — |
| CDC Socrata | Key-opt | App token | MCP vault |
| ECDC, WHO Mortality DB | Portal | None | — |
| IHME GBD | Portal / Licensed | Terms / licence | Contract + registry |
| NPPES, CMS data, Open Payments, ORCID, ROR, HRSA | Open | None | — |
| SAM.gov exclusions | Key-req | API key | MCP vault |
| OIG LEIE, FDA debarment / inspection data | Open / Portal | None | — |
| GEO, ENA, BioStudies, Expression Atlas, PRIDE, TCIA, IDC, GDC, cBioPortal, EGA metadata, CELLxGENE, HCA | Open | None | — |
| FHIR / SMART systems, DICOMweb, OHDSI WebAPI | Customer | OAuth2 / JWT / basic as configured | Per-customer vault |
| Veeva Vault, Medidata, Oracle, REDCap, Castor, other CTMS/EDC/eTMF | Customer | API credentials / OAuth | Per-customer vault |
| Microsoft 365, Google Workspace, Slack, Jira, ServiceNow | Customer | OAuth app + delegated consent | Token service |
| LLM provider | Key-req | API key | Backend vault |
| Embedding / reranker provider | Key-req | API key | Backend vault |

---

## APPENDIX B — BASE URL MASTER LIST

| Domain | Source | Base URL |
|---|---|---|
| Trials | ClinicalTrials.gov v2 | `https://clinicaltrials.gov/api/v2` |
| Trials | AACT | `aact-db.ctti-clinicaltrials.org` (PostgreSQL) |
| Trials | ISRCTN | `https://www.isrctn.com/api` |
| Trials | EU CTR | `https://www.clinicaltrialsregister.eu` |
| Trials | EU CTIS | `https://euclinicaltrials.eu` |
| Trials | WHO ICTRP | `https://trialsearch.who.int` |
| Literature | NCBI E-utilities | `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/` |
| Literature | PMC ID converter | `https://pmc.ncbi.nlm.nih.gov/tools/idconv/api/v1/articles/` |
| Literature | PMC OA service | `https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi` |
| Literature | BioC PMC | `https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/pmcoa.cgi` |
| Literature | PubTator 3 | `https://www.ncbi.nlm.nih.gov/research/pubtator3-api/` |
| Literature | iCite | `https://icite.od.nih.gov/api` |
| Literature | Europe PMC | `https://www.ebi.ac.uk/europepmc/webservices/rest/` |
| Literature | Europe PMC annotations | `https://www.ebi.ac.uk/europepmc/annotations_api/` |
| Literature | Crossref | `https://api.crossref.org` |
| Literature | OpenAlex | `https://api.openalex.org` |
| Literature | Semantic Scholar | `https://api.semanticscholar.org/graph/v1` |
| Literature | Unpaywall | `https://api.unpaywall.org/v2` |
| Literature | CORE | `https://api.core.ac.uk/v3` |
| Literature | DOAJ | `https://doaj.org/api` |
| Literature | bioRxiv / medRxiv | `https://api.biorxiv.org` |
| Literature | NIH RePORTER | `https://api.reporter.nih.gov/v2` |
| Guidelines | NICE | `https://api.nice.org.uk` |
| Guidelines | USPSTF ePSS | `https://data.uspreventiveservicestaskforce.org/api` |
| Guidelines | WHO IRIS | `https://iris.who.int` |
| Drugs | openFDA | `https://api.fda.gov` |
| Drugs | DailyMed | `https://dailymed.nlm.nih.gov/dailymed/services/v2/` |
| Drugs | RxNav | `https://rxnav.nlm.nih.gov/REST/` |
| Drugs | PubChem PUG REST | `https://pubchem.ncbi.nlm.nih.gov/rest/pug` |
| Drugs | PubChem PUG-View | `https://pubchem.ncbi.nlm.nih.gov/rest/pug_view` |
| Drugs | ChEMBL | `https://www.ebi.ac.uk/chembl/api/data/` |
| Drugs | GSRS | `https://gsrs.ncats.nih.gov/ginas/app/api/v1` |
| Drugs | IUPHAR | `https://www.guidetopharmacology.org/services` |
| Drugs | Health Canada DPD | `https://health-products.canada.ca/api/drug/` |
| Drugs | AccessGUDID | `https://accessgudid.nlm.nih.gov/api/v3` |
| Drugs | PatentsView | `https://search.patentsview.org/api/v1/` |
| Regulatory | Federal Register | `https://www.federalregister.gov/api/v1` |
| Regulatory | EMA data downloads | `https://www.ema.europa.eu/en/about-us/about-website/download-website-data-json-data-format` |
| Biology | Open Targets | `https://api.platform.opentargets.org/api/v4/graphql` |
| Biology | UniProt | `https://rest.uniprot.org` |
| Biology | Ensembl | `https://rest.ensembl.org` |
| Biology | NCBI Datasets | `https://api.ncbi.nlm.nih.gov/datasets/v2/` |
| Biology | gnomAD | `https://gnomad.broadinstitute.org/api` |
| Biology | GWAS Catalog | `https://www.ebi.ac.uk/gwas/rest/api` |
| Biology | GTEx | `https://gtexportal.org/api/v2` |
| Biology | Human Protein Atlas | `https://www.proteinatlas.org` |
| Biology | Monarch | `https://api-v3.monarchinitiative.org/v3/api` |
| Biology | OLS4 | `https://www.ebi.ac.uk/ols4/api` |
| Biology | HPO | `https://ontology.jax.org/api/hp` |
| Biology | Orphacode | `https://api.orphacode.org` |
| Biology | Reactome | `https://reactome.org/ContentService` · `https://reactome.org/AnalysisService` |
| Biology | STRING | `https://string-db.org/api` |
| Biology | ClinPGx | `https://api.clinpgx.org` |
| Biology | DGIdb | `https://dgidb.org/api/graphql` |
| Biology | MeSH | `https://id.nlm.nih.gov/mesh` |
| Terminology | UMLS UTS | `https://uts-ws.nlm.nih.gov/rest` |
| Terminology | ICD-11 | `https://id.who.int/icd` |
| Terminology | LOINC FHIR | `https://fhir.loinc.org` |
| Terminology | NCIt EVS | `https://api-evsrest.nci.nih.gov/api/v1` |
| Terminology | CDISC Library | `https://library.cdisc.org/api` |
| Terminology | NLM Clinical Tables | `https://clinicaltables.nlm.nih.gov/api` |
| Terminology | UCUM service | `https://ucum.nlm.nih.gov/ucum-service/v1` |
| Terminology | HL7 terminology server | `https://tx.fhir.org/r4` |
| Terminology | OHDSI Athena | `https://athena.ohdsi.org` |
| Interop | Public FHIR sandbox | `https://hapi.fhir.org/baseR4` |
| Interop | SMART launcher | `https://launch.smarthealthit.org` |
| Interop | Customer FHIR | `https://{customer}/baseR4` |
| Interop | Customer OHDSI WebAPI | `https://{customer}/WebAPI` |
| Public health | WHO GHO | `https://ghoapi.azureedge.net/api` |
| Public health | World Bank | `https://api.worldbank.org/v2` |
| Public health | CDC Socrata | `https://data.cdc.gov/resource` |
| Public health | CDC WONDER | `https://wonder.cdc.gov/controller/datarequest` |
| Public health | Eurostat | `https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data` |
| Public health | OECD SDMX | `https://sdmx.oecd.org/public/rest/data` |
| Public health | UN WPP | `https://population.un.org/dataportalapi/api/v1` |
| Providers | NPPES | `https://npiregistry.cms.hhs.gov/api/` |
| Providers | CMS provider data | `https://data.cms.gov/provider-data/api/1/` |
| Providers | CMS data API | `https://data.cms.gov/data-api/v1/` |
| Providers | Open Payments | `https://openpaymentsdata.cms.gov/api/1/` |
| Providers | ORCID | `https://pub.orcid.org/v3.0` |
| Providers | ROR | `https://api.ror.org/v2` |
| Datasets | ENA | `https://www.ebi.ac.uk/ena/portal/api` |
| Datasets | BioStudies | `https://www.ebi.ac.uk/biostudies/api/v1` |
| Datasets | Expression Atlas | `https://www.ebi.ac.uk/gxa/json` |
| Datasets | PRIDE | `https://www.ebi.ac.uk/pride/ws/archive/v2` |
| Datasets | TCIA NBIA | `https://services.cancerimagingarchive.net/nbia-api/services/v1` |
| Datasets | GDC | `https://api.gdc.cancer.gov` |
| Datasets | cBioPortal | `https://www.cbioportal.org/api` |
| Datasets | EGA metadata | `https://ega-archive.org/metadata/v2` |
| Datasets | CELLxGENE | `https://api.cellxgene.cziscience.com/curation/v1` |
| Productivity | Microsoft Graph | `https://graph.microsoft.com/v1.0` |
| Operations | Veeva Vault | `https://{vault}.veevavault.com/api/{version}/` |
| Operations | Jira | `https://{org}.atlassian.net/rest/api/3` |

---

## APPENDIX C — EXAMPLE END-TO-END SCENARIOS

### C.1 "Is 300 patients in 18 months realistic for this indication?" (derived analytics)

```
1  Intent: enrolment_feasibility; entities: condition → MONDO/MeSH via harmonize_entities
2  trial-registry.benchmark_enrollment  (AACT snapshot: condition × phase × region)
     → p25/p50/p75 patients/site/month, cohort size, snapshot date
3  trial-registry.site_saturation_index (competing recruiting trials per facility)
4  public-health.epi_to_trial_equity_index (burden, infrastructure, density)
5  backend.is_target_enrolment_achievable
     → Poisson–Gamma forecast: P(N ≥ 300 within 18 months) for 30 / 45 / 60 sites
     → sites required for 80 % confidence
6  Synthesis (citation-locked) + EnrolmentForecastCanvas + FeasibilityRankCanvas
7  Disclaimer: public records do not establish site capacity or patient availability
```

### C.2 "Compare PROTO-204 eligibility with its registered record" (hybrid)

```
RAG: retrieve Section 5 (inclusion/exclusion) and endpoints, ACL-filtered, tables intact (pages 14–19)
MCP: get_trial_record(NCT…) → extract_eligibility_structured
Align → CriteriaMatrix → conflict detector: age 18–75 (protocol p.14) vs 18–70 (registry, updated 2026-10-02)
Synthesis with citations to page 14 and the registry record; EligibilityDiffCanvas + ConflictBanner
```

### C.3 "Diff the boxed warnings of these two TKIs" (label intelligence)

```
resolve_drug_identity ×2 → SetIDs → get_label_history → label_section_compare(boxed_warning)
label_version_diff for each over the last 3 versions
Output: DocumentDiffCanvas, boxed-warning timeline, version dates and sources
```

### C.4 "Alert me when a competing trial changes status" (monitoring)

```
create_saved_search_monitor(query, schedule) → nightly worker
monitor_trial: diff against stored snapshot → change events (status, enrolment, dates)
Digest → in-app alert; email delivery via pre-authorised subscription
```

### C.5 "Create a review task for the site activation document" (action)

```
Plan includes productivity.create_task (class A) → policy gate → approval_required (payload, target system, reversibility)
User confirms → one-time token bound to payload hash → create_task → "Task TK-123 created"
Audit: request, approver, payload hash, outcome
```

### C.6 Target dossier (playbook)

```
resolve_gene → target_disease_dossier → get_target_tractability → get_target_safety_liabilities
→ get_tissue_expression → get_variant_annotation / gnomAD constraint → pathways
→ clinical_stage_drugs_for_target → trials_for_target_or_disease → research_momentum_index
→ score_target_opportunity_whitespace → TargetTractabilityCanvas + report
```

---

## APPENDIX D — STANDARDS AND TERMINOLOGIES REFERENCE

| Standard | Purpose |
|---|---|
| HL7 FHIR R4 | Healthcare data exchange |
| SMART on FHIR (App Launch v2, Backend Services) | Authorisation and launch |
| HL7 v2 | Legacy messaging |
| DICOM / DICOMweb | Imaging and web access |
| OMOP CDM / OHDSI | Observational research data model and tools |
| CDISC (CDASH, SDTM, ADaM, SEND, Define-XML, USDM) | Clinical research data standards |
| ICH E6(R3), E8(R1), E9(R1), E17, M11 | Good clinical practice, study design, statistics, multiregional trials, structured protocol |
| ICD-10-CM / ICD-11 | Disease classification |
| SNOMED CT | Clinical terminology |
| LOINC | Laboratory and observation codes |
| MeSH | Biomedical indexing |
| UMLS | Terminology integration |
| RxNorm / ATC | Medication terminology and classification |
| MedDRA / CTCAE | Adverse event terminology and grading |
| NCI Thesaurus | Oncology and research concepts |
| MONDO / DOID / HPO / EFO / GO / ChEBI | Disease, phenotype, trait, function, chemistry ontologies |
| UCUM | Units of measure |
| PICO / PRISMA / GRADE | Evidence question framing, reporting, certainty |
| HL7 SPL | Structured product labeling |
| OpenAPI 3.1 / JSON Schema | Service and tool contracts |
| MCP (JSON-RPC 2.0; Streamable HTTP, STDIO) | Tool protocol |
| OIDC / OAuth 2.0 / SAML / SCIM | Identity and provisioning |
| WCAG 2.2 AA | Accessibility |
| 21 CFR Part 11 principles, ALCOA+ | Electronic records and data integrity |
| ISO 27001 / SOC 2 / ISO 27701 | Security and privacy management |

---

**End of document.**
