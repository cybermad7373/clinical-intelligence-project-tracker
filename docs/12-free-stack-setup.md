# 12 · Free stack setup runbook (Profile P0)

Sets up everything in [11-deployment-architecture](11-deployment-architecture.md) at $0. Do the steps in order; each ends with a check.
Owner: platform engineer. Time: about one day once accounts are approved.
Confidence tags: [Certain] vendor docs checked 2026-11-30 · [Likely] · [Guessing].

> **Before you start:** Q8 (replace Vercel) and Q9 (InfoSec approval for Cloudflare, Render, Supabase, Upstash) in [07](07-decisions-and-open-questions.md) must be answered. Use a **shared Hexaware mailbox** (Q7) as the owner of every account, never a personal email, so access survives people leaving.

---

## 0. Accounts and who owns them

| Service | Plan | Account owner | Second admin |
|---|---|---|---|
| GitHub (Hexaware org) | Existing org | Org admin | — |
| Supabase | Free | CIP shared mailbox | Tech lead |
| Render | Free (Hobby workspace) | CIP shared mailbox | Tech lead |
| Cloudflare | Free | CIP shared mailbox | Tech lead |
| Upstash | Free | CIP shared mailbox | Tech lead |

Turn on MFA for every account. Never enter a payment card on any of them: without a card, nothing can bill you by accident. [Likely for all five]

---

## 1. Repositories

Three private repos in the Hexaware GitHub org (ARCH §12): `clinical-intelligence-frontend`, `clinical-intelligence-backend`, `clinical-intelligence-mcp`.

- Backend installs the MCP repo as a package (`pip install` from the private Git URL, pinned tag), so P0 runs tools in-process (`CIP_MCP_TRANSPORT=inproc`).
- Branch protection on `main`: PR + green CI required.
- Ask the org admin to approve the **Render** and **Cloudflare Pages** GitHub apps for these three repos only. [Guessing that approval is needed]

Check: all three repos exist; CI workflow runs on a test PR.

---

## 2. Supabase (two projects)

### 2.1 Create
1. Create organisation `cip` on the Free plan.
2. Create project **`cip-app`**, region **South Asia (Mumbai)**. Save the database password in the team password manager.
3. Create project **`cip-reference`**, same region.

The free plan allows two active projects of 500 MB each; they pause after 7 days of low activity; no automatic backups. [Certain]

### 2.2 Extensions (SQL editor, both projects unless noted)
```sql
create extension if not exists vector;        -- pgvector (halfvec type included)
create extension if not exists pg_trgm;       -- fuzzy names
create extension if not exists pg_cron;       -- cip-app only
create extension if not exists pg_net;        -- cip-app only
create extension if not exists pgmq;          -- cip-app only (Supabase Queues)
-- supabase_vault is enabled by default on new projects [Likely]
```

### 2.3 Application role and tenant isolation (`cip-app`)
```sql
create role cip_app login password '<from password manager>' noinherit;
-- no BYPASSRLS, not a superuser
grant usage on schema public to cip_app;
alter default privileges in schema public grant select, insert, update, delete on tables to cip_app;

-- pattern for every tenant table (repeat per table from ARCH §38.4)
alter table projects enable row level security;
alter table projects force row level security;
create policy tenant_isolation on projects
  using (tenant_id = current_setting('app.tenant_id')::uuid)
  with check (tenant_id = current_setting('app.tenant_id')::uuid);
```
The backend runs `SET LOCAL app.tenant_id = '<uuid>'` at the start of every transaction. The `service_role` key is used only by migrations and jobs, never by request handling.

### 2.4 Audit table is insert-only
```sql
revoke update, delete, truncate on audit_events from public, cip_app;
create or replace function audit_no_change() returns trigger language plpgsql as
$$ begin raise exception 'audit_events is append-only'; end $$;
create trigger audit_events_immutable before update or delete on audit_events
  for each row execute function audit_no_change();
```

### 2.5 Lock the auto-generated Data API
The frontend never reads Supabase directly (ARCH §11.4). In **Project Settings → Data API**, remove application schemas from the exposed list (or disable the Data API). Keep RLS on regardless.

### 2.6 Connection strings
Use the **transaction pooler** string (port **6543**) for the backend; disable prepared statements in the driver (`psycopg`: `prepare_threshold=None`). Use the **direct/session** string only for migrations and `pg_dump`. [Likely]

### 2.7 Job trigger that does not keep Render awake
Call the backend **only when the queue has work**. Calling it every minute regardless would keep the free service awake all month, which Render treats as abuse of the free tier.
```sql
select pgmq.create('jobs');

-- store the job token in Vault once
select vault.create_secret('<random 32-byte token>', 'jobs_token');

select cron.schedule('jobs-tick', '* * * * *', $$
  select net.http_post(
    url     := 'https://<cip-backend>.onrender.com/internal/jobs/tick',
    headers := jsonb_build_object('Authorization', 'Bearer ' ||
               (select decrypted_secret from vault.decrypted_secrets where name = 'jobs_token')),
    body    := '{}'::jsonb)
  where exists (select 1 from pgmq.q_jobs where vt <= now());
$$);
```

Check: `select * from cron.job;` shows `jobs-tick`; enqueue a test message with `select pgmq.send('jobs','{"type":"ping"}');` and see one request in Render logs.

---

## 3. Upstash (cache and rate limits)

1. Create a Redis database, **Regional**, region nearest to Render (Singapore) or Mumbai, TLS on.
2. Copy the `rediss://` URL into `CIP_UPSTASH_REDIS_URL`.

Free plan: 250 MB, 500K commands per month. [Certain] The code falls back to in-process limits when the quota runs out (doc 13 §2).

Check: `redis-cli --tls -u $CIP_UPSTASH_REDIS_URL ping` returns `PONG` (run from a network that allows port 6379, not necessarily the Hexaware LAN).

---

## 4. Render (backend + in-process MCP tools)

### 4.1 Blueprint in the backend repo
`render.yaml` at the repo root:
```yaml
services:
  - type: web
    name: cip-backend
    runtime: docker
    plan: free
    region: singapore
    healthCheckPath: /healthz
    autoDeploy: true
    envVars:
      - key: CIP_PROFILE
        value: p0
      - key: CIP_MCP_TRANSPORT
        value: inproc
      - key: CIP_APP_DB_URL
        sync: false          # secret, entered in dashboard
      - key: CIP_REFERENCE_DB_URL
        sync: false
      - key: CIP_UPSTASH_REDIS_URL
        sync: false
      - key: CIP_JOBS_TOKEN
        sync: false
      # plus every key in §6 marked "Render"
```
[Likely: field names per Render Blueprint spec; verify in the dashboard preview before applying]

### 4.2 Dockerfile rules
- `python:3.12-slim`, non-root user, `uvicorn app.main:app --host 0.0.0.0 --port $PORT`.
- Only runtime dependencies. No Tesseract, no PDF OCR libraries (those run in GitHub Actions).
- Heavy maths imports (`scipy`, `statsmodels`) happen inside derived-tool functions, not at module import, to keep memory and cold start low.
- Write nothing to local disk except `/tmp`; the filesystem is wiped on every restart. [Certain]

### 4.3 Create
Render dashboard → **New → Blueprint** → select `clinical-intelligence-backend` → apply. Enter secret values.

Free web services sleep after 15 minutes with no traffic and take about a minute to wake; the workspace gets 750 free instance-hours a month. [Certain] **Do not set up an uptime pinger.**

Check: `https://<cip-backend>.onrender.com/healthz` returns `200` (first call may take ~1 minute).

---

## 5. Cloudflare Pages (frontend)

1. Workers & Pages → Create → Pages → connect `clinical-intelligence-frontend`.
2. Framework preset **Vite**; build command `npm run build`; output directory `dist`.
3. Environment variables: `VITE_API_BASE_URL=https://<cip-backend>.onrender.com`, `VITE_OIDC_CLIENT_ID=…`, `VITE_OIDC_AUTHORITY=…`. Nothing secret goes here.
4. In the backend set `CIP_ALLOWED_ORIGINS=https://<project>.pages.dev`.
5. The frontend shows a "Waking the server, about a minute" state when the first API call takes longer than 5 seconds.

Check: the site loads; the browser network tab shows calls only to the backend, never to `supabase.co`.

---

## 6. Environment variables (infrastructure)

Source-API keys are in [03](03-base-urls-and-api-keys.md) and `registry/credentials.yaml`; this table covers only platform settings. All names are also in `clinical-intelligence-mcp/.env.example`.

| Variable | Where it is set | Example / note |
|---|---|---|
| `CIP_PROFILE` | Render, Actions | `p0` |
| `CIP_MCP_TRANSPORT` | Render | `inproc` (P0) · `http` (P1) |
| `CIP_APP_DB_URL` | Render, Actions | `cip-app` pooler URL, port 6543 |
| `CIP_APP_DB_DIRECT_URL` | Actions only | Direct URL for migrations and `pg_dump` |
| `CIP_REFERENCE_DB_URL` | Render, Actions | `cip-reference` pooler URL |
| `CIP_REFERENCE_DB_DIRECT_URL` | Actions only | For bulk loads and dumps |
| `CIP_UPSTASH_REDIS_URL` | Render | `rediss://…` |
| `CIP_JOBS_TOKEN` | Render, Supabase Vault | Same random value both sides |
| `CIP_ALLOWED_ORIGINS` | Render | Cloudflare Pages URL(s) |
| `CIP_OIDC_ISSUER`, `CIP_OIDC_AUDIENCE` | Render | Entra ID tenant/app or Supabase Auth |
| `CIP_LLM_PROVIDER`, `CIP_LLM_MODEL`, `CIP_LLM_API_KEY` | Render | Per Q10; keep empty until decided |
| `CIP_EMBED_MODEL`, `CIP_EMBED_DIM` | Render, Actions | Must match the `halfvec(N)` column |
| `CIP_AACT_HOST`, `CIP_AACT_USER`, `CIP_AACT_PASSWORD` | Render | AACT free account |
| `CIP_BACKUP_PASSPHRASE` | Actions only | Encrypts nightly dumps |
| `CIP_CONTACT_EMAIL`, `CIP_USER_AGENT` | Render, Actions | Shared mailbox (Q7) |

Rules: secrets never in the repo, never in frontend variables, never printed in CI logs.

---

## 7. GitHub Actions workflows

| Workflow | Repo | Trigger | Does |
|---|---|---|---|
| `ci.yml` | all three | PR, push to `main` | Lint, type check, unit, contract, formula tests; Docker build (backend) |
| `migrate.yml` | backend | Manual, after merge | Alembic upgrade against both projects via direct URLs |
| `nightly-backup.yml` | backend | `cron: '30 20 * * *'` (02:00 IST) | `pg_dump` both projects (client version ≥ server), encrypt with `CIP_BACKUP_PASSPHRASE`, upload as artifact; export the day's `audit_events` |
| `nightly-probe.yml` | mcp | `cron: '45 21 * * *'` | `python scripts/probe_endpoints.py`; write summary row to `cip-reference` |
| `t3-load.yml` | mcp | Weekly + manual, input `source_id` | Download, trim to needed columns, load into `cip-reference`; refuse if over the source's `max_mb` |
| `ingest.yml` | backend | `repository_dispatch` from backend + manual | Parse PDFs (`pypdf`/`pdfplumber`), OCR (Tesseract), chunk, embed, write chunks |
| `restore-drill.yml` | backend | Monthly | Restore last dump into a throwaway Postgres service container in the runner; run row-count checks (doc 13 §3) |

The nightly backup and probe jobs are real database activity, so the Supabase projects do not pause.

Check: run each workflow once with `workflow_dispatch`; all green.

---

## 8. Hexaware network notes for developers

| Symptom on a Hexaware laptop | Fix |
|---|---|
| `SSL: CERTIFICATE_VERIFY_FAILED` from Python | Set `SSL_CERT_FILE` (and `REQUESTS_CA_BUNDLE`) to the corporate root CA bundle. Never turn off verification |
| Probe shows status `0` for many hosts | The proxy blocked them. Re-run from GitHub Actions (`nightly-probe.yml`), which is the source of truth |
| `psql` to Supabase/AACT times out | Ports 5432/6543 may be blocked. Use the Supabase SQL editor or run the step in Actions |
| `npm`/`pip` install fails | Configure the corporate proxy (`HTTPS_PROXY`) and CA for npm (`cafile`) and pip (`cert`) |

---

## 9. Go-live checklist (P0)

- [ ] Q8, Q9 answered; Q10 answered or LLM disabled
- [ ] Two Supabase projects in Mumbai; extensions on; `cip_app` role; RLS forced on every tenant table
- [ ] Data API locked; frontend makes no `supabase.co` calls
- [ ] Audit table append-only (try an UPDATE: it must fail)
- [ ] Render service healthy; no uptime pinger
- [ ] Cloudflare Pages live; CORS limited to its URL
- [ ] All seven workflows green once; first backup artifact exists; restore drill passed
- [ ] Only public data and synthetic documents loaded (D22)
- [ ] Quota alerts from doc 13 §2 configured
