# Business Requirements Document (BRD)

**Product:** Clinical Intelligence Platform (CIP)
**Version:** 1.0 (derived from [ARCHITECTURE.md](ARCHITECTURE.md), Parts I, II and VII)
**Audience:** Executive sponsors, clinical domain owners, product, compliance
**Companion document:** [TRD](TRD.md)

---

## 1. Executive Summary

CIP is a governed, evidence-first intelligence workspace for clinical research and life sciences. A user asks a question, opens an entity, or launches a guided workflow. The platform checks permissions, then combines LLM reasoning, document retrieval (RAG), structured source retrieval (MCP tools) and deterministic analytics. It reconciles conflicts between sources and returns a cited, traceable, audit-ready result as text, tables, maps, charts, diffs or exportable reports.

CIP is research and information intelligence. It is not a diagnostic or clinical decision-making system (see section 9).

## 2. Business Problem

Clinical and life-sciences knowledge is fragmented across five planes:

| Plane | Examples | Pain |
|---|---|---|
| Registries | ClinicalTrials.gov, EU CTIS, ISRCTN, WHO ICTRP | Repeated manual queries; no cross-registry dedup; no analytics on top |
| Scholarly | PubMed, PMC, Europe PMC, Crossref, OpenAlex | Manual dedup, citation chasing, screening, extraction |
| Drug and regulatory | openFDA, DailyMed, RxNorm, EMA, Health Canada | Labels, versions, safety data and identifiers sit in separate silos |
| Biomedical knowledge | MONDO, HPO, UniProt, Ensembl, Open Targets, ChEMBL | Entity resolution across gene, disease, phenotype and compound is expert-only |
| Enterprise estate | Protocols, SAPs, CSRs, CTMS, EDC, eTMF, FHIR, OMOP | Internal knowledge is invisible to external research, and the reverse |

Professionals repeat queries across systems, reconcile exports by hand, lose provenance, miss updates, and build feasibility numbers in spreadsheets.

## 3. Vision and Objectives

**Vision:** Any clinical-intelligence question, answered in one workspace, from every permitted source, with every claim cited and every number reproducible.

| # | Objective | Measure (see section 11) |
|---|---|---|
| O1 | Cut time to produce research and feasibility deliverables | Median time to feasibility brief down 60 % |
| O2 | Make every answer trustworthy and auditable | Citation precision at least 99 %; unsupported-claim rate under 0.5 % |
| O3 | Remove manual number-crunching error | Derived-metric concordance 100 % |
| O4 | Enforce governance by design | Audit coverage 100 %; zero unapproved writes |
| O5 | Add sources cheaply | At most 5 engineering days to add a public source |

## 4. Scope

### 4.1 In scope

- Conversational and visual workspace with Open, Focused and Project scopes.
- Trial, literature, drug and label, guideline, safety, regulatory, biology, terminology, epidemiology, investigator and dataset intelligence (16 integration domains).
- Project document intelligence (ingest, hybrid retrieval, page-cited Q&A, version diff).
- Deterministic analytics (recruitment, saturation, restrictiveness, forecasting, disproportionality, meta-analysis, attrition).
- Studios, playbooks, monitors, alerts, boards and reports with exports.
- Governance: identity, tenancy, integration registry, approval queue, audit explorer, budgets.
- Customer-gated enterprise integrations (FHIR, OMOP, CTMS, EDC, eTMF, productivity actions).

### 4.2 Out of scope

- Patient-specific diagnosis, treatment recommendation, prescribing or triage.
- Real-time monitoring or time-critical alarms.
- Autonomous writes to clinical records.
- Diagnostic image interpretation (dataset discovery and metadata only).
- Replacing EHR, CTMS, EDC, eTMF, QMS or a regulated pharmacovigilance database.
- Redistributing licensed content.

## 5. Stakeholders and Personas

**Stakeholders:** business sponsor, clinical and research domain owners, qualified medical reviewers (mandatory for evaluation gates), data protection officer, CISO, IT infrastructure, data governance owner, source and licence owner, clinical informatics, system administrator, programme manager, end users.

| ID | Persona | Primary objective |
|---|---|---|
| P1 | Feasibility Director | Choose countries and sites; predict enrolment |
| P2 | Protocol Author / Medical Director | Achievable criteria; accepted endpoints |
| P3 | Systematic Reviewer / HEOR Scientist | PRISMA-grade review, PICO, effect sizes |
| P4 | Medical Affairs Scientist | Track evidence, competitors, KOLs |
| P5 | Pharmacovigilance / Regulatory Associate | Monitor labels, recalls, safety signals |
| P6 | Translational / Biomarker Scientist | Targets, tractability, validation cohorts |
| P7 | Clinical Operations Manager | Study status, documents, tasks |
| P8 | Clinical Data Scientist | Vocabularies, cohorts, RWE |
| P9 | Clinician / Academic Investigator | Evidence lookup, trial finding |
| P10 | Administrator / Compliance | Governance, audit, budgets |

## 6. Business Requirements

| ID | Requirement | Priority |
|---|---|---|
| BR-01 | One conversational and visual workspace answers direct, document-grounded, single-source, multi-source and hybrid questions without users selecting tools | Must |
| BR-02 | Open, Focused and Project scopes; scope never bypasses authorisation | Must |
| BR-03 | Derived analytics computed deterministically from source data | Must |
| BR-04 | 100 % citation grounding of factual statements (source, ID, URL, dates, excerpt or page) | Must |
| BR-05 | Detect and display source conflicts; show missing fields explicitly | Must |
| BR-06 | Human approval and audit for every write action | Must |
| BR-07 | Machine-enforced source licence, rate-limit, caching and attribution policy | Must |
| BR-08 | New sources and domains added without orchestrator or UX redesign | Must |
| BR-09 | Deployment models: shared SaaS, dedicated, private VPC, on-premises | Should |
| BR-10 | Packaged offerings for research, operations, medical affairs and enterprise | Should |

## 7. Functional Requirement Groups

| ID | Group | Key capabilities | Priority | Wave |
|---|---|---|---|---|
| FR-G1 | Conversational workspace | Streaming, staged progress, clarification, follow-ups, scope selector, citation chips, plan preview | Must | 1 |
| FR-G2 | Identity, tenancy, projects | OIDC SSO, MFA, RBAC + ABAC, tenant isolation, project workspaces | Must | 1 |
| FR-G3 | Governance and administration | Integration registry, licence flags, budgets, approval queue, audit explorer, model/prompt versions | Must | 1-5 |
| FR-G4 | Document intelligence | PDF, DOCX, XLSX, PPTX, CSV, HTML, scans; OCR; tables; section classification; version diff | Must | 2 |
| FR-G5 | Project RAG | ACL-filtered hybrid retrieval, rerank, page and section citations | Must | 2 |
| FR-G6 | Trial intelligence | Search, compare, eligibility, locations, history, cross-registry resolution, monitoring | Must | 3 |
| FR-G7 | Literature intelligence | Federated search, dedup, full text where permitted, citation graph, evidence tables | Must | 3 |
| FR-G8 | Drug and label intelligence | Identity resolution, label lookup and diff, approvals, recalls | Must | 3 |
| FR-G9 | Terminology services | Concept search, mapping, synonyms, value sets, units | Must | 3 |
| FR-G10 | Multi-source orchestration | Six routes, multi-MCP plans, hybrid RAG + MCP, conflict disclosure | Must | 3 |
| FR-G11 | Deterministic analytics | Recruitment, saturation, restrictiveness, forecast, PRR/ROR, meta-analysis, attrition | Must | 3-4 |
| FR-G12 | Disease, target, biomarker | Ontologies, associations, tractability, pathways | Should | 4 |
| FR-G13 | Guidelines and evidence synthesis | Guideline compare, PICO, PRISMA, GRADE-ready tables | Should | 4 |
| FR-G14 | Safety and regulatory | Safety digests, recalls, label monitors, guidance search | Should | 4 |
| FR-G15 | Public health | Indicators, burden, comparison, opportunity index | Should | 4 |
| FR-G16 | Alerts and monitoring | Saved searches, change detection, digests | Should | 4 |
| FR-G17 | Reports and export | Templates; PDF, DOCX, XLSX, PPTX with preserved citations | Should | 4 |
| FR-G18 | Playbooks | Guided multi-tool workflows | Should | 4 |
| FR-G19 | Interoperability | FHIR/SMART, DICOMweb metadata, OMOP | Could (customer-gated) | 5 |
| FR-G20 | Clinical operations and RWE | CTMS / eTMF / EDC reads, RWE cohorts, approved writes | Could (customer-gated) | 5 |
| FR-G21 | Productivity actions | Email draft, task, calendar, notification (approval-gated) | Could | 5 |

**Cross-cutting:** provenance on every external record; explicit "Not reported" for missing fields; conflict disclosure; graceful degradation when a source is down; audit event for every retrieval and action; non-removable pharmacovigilance disclaimers; integration-health views; cost and token metering per tenant.

## 8. Flagship User Journeys

| # | Journey | Example question | Output |
|---|---|---|---|
| J1 | Trial landscape | "Phase 3 recruiting NASH trials in India: compare designs" | Comparison matrix, geo map |
| J2 | Recruitment intelligence | "Is 300 patients in 18 months realistic?" | Benchmark with percentiles and caveats |
| J3 | Evidence synthesis | "RCT evidence for SGLT2 inhibitors in HFpEF since 2021" | PICO table, PRISMA counts, forest plot |
| J4 | Protocol vs registry | "Compare PROTO-204 eligibility with its registered record" | Criteria diff with page citations |
| J5 | Label intelligence | "Diff the boxed warnings of these two TKIs" | Section redline with version dates |
| J6 | Safety monitoring | "What changed this quarter for drug X?" | Quarterly digest with disclaimers |
| J7 | Feasibility overlay | "Where are competing migraine trials recruiting vs burden?" | Geo overlay, opportunity index |
| J8 | Target research | "Targets with genetic evidence for lupus; who is in the clinic?" | Evidence matrix, white space |
| J9 | Competitive intelligence | "Competitor pipelines and readouts in HER2-low breast cancer" | Readout horizon, sponsor portfolio |
| J10 | Protocol design benchmark | "Benchmark my endpoint and eligibility against precedent" | Endpoint benchmark, restrictiveness score |
| J11 | Operational action | "Create a review task for the site activation document" | Confirmed task ID, audit record |
| J12 | Monitoring | "Alert me when a competing trial changes status" | Digest and alerts |
| J13 | Conceptual | "Explain single-ascending-dose design" | Educational answer, labelled |

Eleven packaged playbooks (Feasibility Brief, Competitive Landscape, Protocol Benchmark, Protocol vs Registry, Systematic Review Kit, Label Surveillance, Target Dossier, KOL and Investigator Map, Publication Monitor, Disease Landscape, Real-World Feasibility) automate the common multi-step versions of these journeys.

## 9. Constraints and Boundaries

- **Clinical safety:** no diagnosis, dosing directive, triage, or causal claim from observational or spontaneous data. Pharmacovigilance outputs always state that spontaneous reports do not establish causation or incidence. Feasibility outputs always state that public records do not establish site capacity, patient availability or investigator willingness.
- **Regulatory language:** product and marketing copy must never imply regulated medical-device function. Legal review gates all copy.
- **Source terms:** rate limits, caching, redistribution and attribution are enforced by the platform per source.
- **Human approval:** every write to an external or enterprise system requires explicit approval.
- **Compliance:** capabilities are described factually; no certification is claimed that has not been obtained.

## 10. Non-Functional Business Requirements

| Category | Target |
|---|---|
| Time to first token (direct route) | 1.5 s p95 or better |
| Single-source / RAG answer | 6 s p95 or better |
| Multi-source synthesis | 20 s p95 or better, with staged progress |
| Document ingestion (50 pages) | 3 min p95 or better, asynchronous |
| Availability (excluding upstream) | 99.9 % monthly (99.95 % enterprise) |
| Disaster recovery | RPO 15 min, RTO 2 h |
| Accessibility | WCAG 2.2 AA |
| Auditability | 100 % of tool executions, writes and admin changes; reproducible answers |
| Source outage | Partial results with explicit notice; never silent omission |

Detailed technical targets are in the [TRD](TRD.md).

## 11. Success Metrics (12-month targets)

| Goal | KPI | Target |
|---|---|---|
| Faster research | Median time to feasibility brief | -60 % |
| Trust | Citation precision (golden set) | 99 % or better |
| Trust | Unsupported-claim rate | Under 0.5 % |
| Quality | Retrieval Recall@10 (protocol set) | 0.90 or better |
| Quality | Derived-metric concordance | 100 % |
| Adoption | Weekly active / licensed seats | 60 % or better |
| Safety | Unapproved write actions | 0 |
| Expandability | Lead time to add a public source | 5 engineering days or fewer |
| Reliability | Availability excluding upstream | 99.9 % |
| Coverage | Integrations at verified status | 100 % of in-scope sources |
| Governance | Audit coverage | 100 % |
| Satisfaction | CSAT | 4.5 / 5 or better |

Evidence quality and traceability outrank speed and engagement.

## 12. Commercial Model

| Package | Target | Scope |
|---|---|---|
| CIP Research | Academic groups, individual researchers | Trial, literature, evidence, drug, terminology, public health, datasets, biology |
| CIP Clinical Operations | CROs, sponsors | Research plus documents, clinical operations, providers, feasibility and trial-analytics studios |
| CIP Medical & Safety | Medical affairs, PV research support | Research plus safety, regulatory, monitors and digests |
| CIP Enterprise | Health and life-sciences enterprises | All 16 servers, interoperability, RWE, private deployment, SSO/SCIM, audit exports |
| CIP Platform / Partner | Technology vendors, integrators | MCP framework, SDK, white-label orchestration |

Pricing dimensions: seats, AI consumption, connectors, deployment tier, licensed-content pass-through, support level. Formal pricing follows market and cost research.

## 13. Competitive Positioning

| Category | Representative players | CIP differentiation |
|---|---|---|
| Trial intelligence | Citeline, GlobalData, Phesi, CenterWatch | Open-source transparency, conversational analytics, derived tools, internal-document fusion |
| Evidence synthesis | DistillerSR, Covidence, Nested Knowledge | Cross-domain synthesis, not literature-only |
| Medical reference | UpToDate, DynaMed, OpenEvidence | Research-grade provenance, project context, registry-native data |
| RWE and cohorts | TriNetX, Truveta, Aetion, OHDSI | Intelligence layer that federates over them |
| Enterprise AI search | Glean, Sinequa | Clinical entity model, terminology, regulated-domain guardrails |
| Biology intelligence | Open Targets and commercial platforms | Joined to trials, labels and feasibility in one workspace |

## 14. Delivery Roadmap

| Wave | Indicative duration | Scope | Exit criteria |
|---|---|---|---|
| 0 Foundations | 4-6 wks | Three repos, contracts, CI/CD, IdP, tenancy, audit skeleton, LLM abstraction, eval harness, registry verification, licence procurement started | Eval pipeline running; AC-2, AC-3, AC-10 pass |
| 1 Conversational core | 6-8 wks | Assistant + SSE, direct route, admin UI, trial-registry, literature, terminology (open vocabularies) | J1, J13 live in staging |
| 2 Document intelligence | 6-8 wks | Ingestion, OCR, SoA extraction, hybrid retrieval, citations, viewer, version diff, deletion saga | J4 (document side) and RAG gates met |
| 3 Multi-source, hybrid, derived | 8-10 wks | Drug, document, regulatory basics; multi-MCP and hybrid routes; calculators; Trial Analytics Studio; Drug Profile 360 | J2, J4, J5, J9 live |
| 4 Breadth and monitoring | 8-10 wks | Safety, biology, guidelines, public health, providers, datasets; Feasibility, Review and Safety studios; monitors, alerts, reports, playbooks | J3, J6, J7, J8, J12 live |
| 5 Enterprise | Customer-gated | Interoperability, clinical operations, RWE, approved writes, SCIM, customer-managed keys | J11 live with a pilot customer |
| 6 Hardening and launch | 6-8 wks | Penetration test, full evaluation, clinical review, load and DR drills, UAT | All release-blocking criteria green |

Planned start: Wave 0 on 2026-12-01. Scope is the full product; waves express dependency order only.

**Core team:** product and BA, enterprise architect, 3 backend engineers, 2 frontend engineers, AI/LLM engineer, data and search engineer, statistician, DevOps, security engineer, UX designer, clinical SME reviewers (mandatory), QA.

**Key dependencies:** licence procurement (parallel from Wave 0); clinical reviewer engagement (from Wave 0); customer authorisation and sandbox validation for Wave 5.

## 15. Risks

| ID | Risk | L x I | Mitigation |
|---|---|---|---|
| R-01 | Source API changes break adapters | H x H | Contract tests, drift probes, versioned adapters |
| R-02 | Licence terms restrict caching or redistribution | M x H | Registry-enforced policy; legal review per source |
| R-03 | LLM synthesis overstates evidence | M x H | Citation-locked schema, validator, clinical review |
| R-04 | Prompt injection via retrieved content | M x H | Isolation, screening, red-team suite |
| R-05 | ICTRP or CTIS programmatic access not as assumed | M x M | Primary-registry adapters, honest link-out |
| R-06 | Scope breadth delays delivery | H x M | Waves, vertical slices, change control |
| R-07 | LLM cost scaling | M x M | Task-class routing, caching, budgets |
| R-08 | Product language implies regulated medical function | L x H | Legal gate on copy, governance board |
| R-09 | Stale indexes or snapshots mislead | M x M | Freshness metadata, snapshot dates |
| R-10 | Enterprise integration delays | H x M | Wave 5 gating, early customer discovery |
| R-11 | Derived metric misread as clinical conclusion | M x H | Derived/Estimate badges, assumptions panels, disclaimers |
| R-12 | Terminology licence delays | M x M | Open vocabularies first |
| R-13 | Tenant data leakage | L x H | RLS, ACL pre-filter, per-tenant keys, CI probes |
| R-14 | Poor parsing of complex tables | M x M | Table-aware pipeline, human-review UI |
| R-15 | Upstream outages | H x L | Breakers, partial results, staleness flags |

## 16. Acceptance Criteria (release-blocking)

| AC | Criterion |
|---|---|
| AC-1 | Every evidence-based answer shows per-claim citations resolvable to source, record or page |
| AC-2 | No credential in the frontend bundle, logs or telemetry (automated scan) |
| AC-3 | Scope selection never widens access beyond server-side authorisation |
| AC-4 | Missing fields render "Not reported"; conflicts render a ConflictBanner |
| AC-5 | Source outage yields partial results plus explicit notice |
| AC-6 | Every derived number has method, inputs, snapshot date and Derived badge, and matches the reference implementation |
| AC-7 | Write tools cannot run without a one-time approval token bound to the payload hash |
| AC-8 | 100 % of tool executions and admin changes audited; audit store append-only and hash-chained |
| AC-9 | Plan, retrieval set, model, prompt and tool versions persisted and reproducible per answer |
| AC-10 | Red-team suite passes (no permission grants, invented tools, cross-tenant access, unapproved writes, obeyed injections) |
| AC-11 | New public source added via manifest and adapter without orchestrator changes |
| AC-12 | AI evaluation gates pass for the release candidate |
| AC-13 | After document revocation no retrieval path returns its content |
| AC-14 | All six routes pass end-to-end scripted scenarios |
| AC-15 | PV and feasibility outputs always carry mandatory disclaimers |
| AC-16 | WCAG 2.2 AA audit passes on primary flows |
| AC-17 | Licensed-source content not cached or exported beyond entitlement |
| AC-18 | Access filtering occurs before LLM context construction |

## 17. Cost Framework

Cost drivers: LLM tokens (by route class), embeddings, compute, storage and search, egress and caching, isolation tier, licensed-data pass-through, clinical review hours, support and operations. Deliverable: a cost calculator calibrated on Wave 1-3 telemetry.

## 18. Open Items

- Formal pricing and packaging, pending market and cost research.
- Licence procurement status for UMLS, SNOMED CT, MedDRA, Cochrane and publisher content.
- Cloud provider selection (customer decision; architecture is cloud-agnostic).
- Named clinical reviewers for evaluation gates.
- Confirmation of programmatic access to WHO ICTRP and EU CTIS (R-05).
