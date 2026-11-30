# s11 · Clinical operations

**What it is:** read-first connectors to the customer's CTMS, EDC, eTMF and work-management tools; approved write actions.
**Who uses it:** Clinical Operations Manager (P7).
**Business questions:** "Which sites are behind on enrolment?" · "How complete is our TMF?" · "Create a review task for the site activation document."
**Wave:** 5 (customer-gated). Nothing to build until the first customer names its systems.

## Sources (all T5)
| System | Typical interface |
|---|---|
| CTMS | Veeva Vault CTMS REST, Oracle Clinical One, Medidata |
| EDC | Medidata Rave Web Services (ODM), Veeva EDC, REDCap `POST /api/`, Castor, OpenClinica |
| eTMF | Veeva Vault eTMF |
| Work management | Jira REST v3, ServiceNow Table API, Asana, Smartsheet |

**Can we test now?** Only REDCap (self-install a free instance for dev, with an institutional licence) and Jira/ServiceNow developer instances. Vendor sandboxes need the customer's contract.

## Tools to build
Read: `get_study_status`, `get_site_status`, `get_enrolment_status`, `get_etmf_artifact_status`, `get_edc_query_metrics`, `get_protocol_deviation_summary`.
Derived: `enrolment_vs_plan_variance`, `tmf_completeness_score`, `query_ageing_analysis`, `milestone_slippage_risk`.
Write (class A, approval token bound to payload hash): `create_followup_action`, `assign_document_review`, `update_workflow_status`.

## Build approach
One adapter interface (`StudyStatusProvider`, `DocumentStatusProvider`…) with a vendor adapter per customer. Tools never change; adapters do.
