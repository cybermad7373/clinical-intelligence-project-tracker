# s10 · Document and knowledge (project RAG)

**What it is:** ingests the customer's own documents (protocols, SAPs, CSRs, ICFs, slides) and answers questions with page-level citations.
**Who uses it:** Protocol Author (P2), Clinical Ops (P7), every persona inside a Project scope.
**Business questions:** "Compare PROTO-204 eligibility with its registered record" · "What changed between protocol v3 and v4?" · "Extract the schedule of assessments."
**Wave:** 2.

## Sources
No public endpoint. **Internal + customer (T5).**

| Source | Interface | Tier |
|---|---|---|
| Uploaded files | Platform object storage (S3-compatible, per-tenant prefix) | Internal |
| Microsoft 365 / SharePoint | Microsoft Graph `https://graph.microsoft.com/v1.0` | T5 |
| Veeva Vault (eTMF, RIM, QualityDocs) | `https://{vault}.veevavault.com/api/{version}` | T5 |
| Box, Google Drive, Egnyte | Vendor REST | T5 |

## Tools to build
| Tool | Does |
|---|---|
| `ingest_document` | Upload → OCR → section/table extraction → chunk → embed (async) |
| `search_project_documents` | ACL-filtered hybrid search (BM25 + vector + rerank) |
| `retrieve_passages` | Passages with document, version, page, section |
| `extract_sections` / `extract_tables` | Structured parts of a document |
| `extract_soa` | Schedule of assessments table |
| `extract_criteria_from_protocol` | Inclusion/exclusion as structured list |
| `compare_document_versions` | Redline with page refs |
| `align_protocol_to_registry` | Field-level conflicts vs s01 record |

## Build notes
- Access filter runs **before** retrieval results reach the LLM (AC-18). Revocation must purge all indexes (AC-13).
- Connectors are per-tenant config; nothing is shared across tenants.
