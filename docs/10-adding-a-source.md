# 10 · Adding a new source in ≤ 5 engineering days

| Day | Step | Output |
|---|---|---|
| 1 | Read the source's docs and **terms**. Can we call it, cache it, use it commercially? If terms forbid bots → tier X, stop | Decision note |
| 1 | Add a row to `registry/sources.yaml` (id, server, base_url, docs_url, auth, what, probe, tier, route, rate_limit, note); key needed → add to `registry/credentials.yaml` | Registry rows |
| 1 | `python scripts/probe_endpoints.py --only <id>` | Probe green (or 401 = key needed) |
| 2 | Write `servers/<sNN>/adapters/<id>.py`: paging, error mapping, canonical schema | Adapter + recorded fixtures |
| 3 | Add or extend tools in `tools/`; declare in `manifest.yaml` | Tools with schemas |
| 4 | Tests: unit on fixtures, contract, live probe; `DERIVED.md` if derived | CI green |
| 5 | Update the server page in `CIP/docs/servers/`; run `python scripts/build_docs.py` (from `clinical-intelligence-mcp/`); review; set registry `status: active` | Source visible to planner |

## Rules

- Tools are task-shaped. No raw HTTP passthrough tools.
- Stay within 8–15 LLM-visible tools per server; prefer extending a tool's parameters over adding a new tool.
- Never commit secrets. Add new env vars to `.env.example`.
- Never edit generated parts by hand: `docs/03-…`, `docs/04-…`, `docs/servers/README.md`, `SOURCES` blocks in `docs/servers/sNN_*.md`, `SUMMARY` block in `docs/README.md`.
- If the source needs a key: add it to `registry/credentials.yaml` (steps, env var, how to send, verify command) and to `.env.example`. Docs 03 then shows it automatically.
- All documentation goes in the CIP root `docs/` folder. No docs inside `clinical-intelligence-mcp/`.
- Scraping needs a documented terms check in the PR description.
- Free-only rule (D16): set `cost: free` only if the source needs no payment for our use, including commercial use. Paid or commercial-licence sources get `cost: paid` and stay disabled. See [11 §7](11-deployment-architecture.md#7-what-cannot-be-done-for-free-under-any-setup).
- Bulk (T3) sources need `max_mb`; the load job refuses to exceed it (500 MB free database).
