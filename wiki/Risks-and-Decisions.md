# Risks & Decisions Register

> Last updated `2026-11-30 13:09 UTC` from `data/risks.json`.

## Decisions (`Q7`–`Q10`, `IDP`)

| ID | Decision Item | Blocks | Owner | Needed By | Status | Notes |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- |
| **Q7** | Shared team mailbox for API registrations and User-Agent contact | MCP-0.1 | Programme manager | `2026-12-05` | Open | — |
| **Q8** | Sign-off on Cloudflare Pages + Render Free instead of Vercel | FE-4.1, BE-4.1 | Programme manager | `2026-12-12` | Open | — |
| **Q10** | LLM route and pinned model (free Gemini tier is public-data-only) | BE-3.1, BE-3.2, all of S3 | Architecture lead | `2027-01-15` | Open | — |
| **Q9** | InfoSec approval of cloud vendors and allowed data classes | BE-4.3; any non-public data | IT / CISO | `2027-02-05` | Open | — |
| **IDP** | Identity provider for OIDC login | FE-6.1, BE-6.3 | IT | `2027-03-15` | Open | — |

## Delivery & Technical Risks (`R1`–`R6`)

| ID | Risk & Mitigation | Blocks | Owner | Status | Notes |
| :---: | :--- | :--- | :--- | :---: | :--- |
| **R1** | Freshers underestimate tasks; stages slip (mitigation: weekly re-plan, cut scope not quality) | All stages | Gopikasri + Dharshini | Open | — |
| **R2** | Frontend waits for endpoints (mitigation: MSW mock API, FE-2.3) | FE-2.x, FE-3.x | Ruthravarshan | Open | — |
| **R3** | Corporate proxy blocks PubMed / Postgres ports (mitigation: CA bundle; run jobs in GitHub Actions) | S0-S2 | Dharshini | Open | — |
| **R4** | NCBI rate limit 429 (mitigation: API key, rate limiter, cache) | MCP-2.x | Gopikasri | Open | — |
| **R5** | LLM invents citations (mitigation: citation lock BE-3.4 + golden eval MCP-4.1) | S3-S4 | Dharshini | Open | — |
| **R6** | One person away for a week (mitigation: cross-repo work, PR test notes) | Any | All | Open | — |
