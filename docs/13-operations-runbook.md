# 13 · Operations runbook (Profile P0, free stack)

How to keep the free stack running: watch quotas, back up and restore, handle outages, and know when free is no longer enough.
Setup is in [12](12-free-stack-setup.md); design in [11](11-deployment-architecture.md).
Confidence tags: [Certain] vendor docs checked 2026-11-30 · [Likely] · [Guessing].

---

## 1. Weekly 10-minute check (every Monday)

| # | Look at | Where | OK when |
|---|---|---|---|
| 1 | `cip-app` and `cip-reference` database size | Supabase → Project → Usage | < 350 MB each |
| 2 | Supabase Storage used | Supabase → Usage | < 800 MB |
| 3 | Render instance-hours used this month | Render → Workspace → Billing/Usage | On track for < 750 h |
| 4 | Upstash commands this month | Upstash → Database → Usage | < 350K |
| 5 | Last nightly backup artifact | GitHub → backend → Actions → `nightly-backup` | Exists, < 26 h old |
| 6 | Last probe run | `nightly-probe` | No new `UNREACHABLE` on T1 sources |
| 7 | Failed queue messages | `select count(*) from pgmq.q_jobs where read_ct > 3;` | 0 |
| 8 | GitHub Actions minutes used | Org → Settings → Billing | Within the org allowance [Guessing on Hexaware's allowance] |

Record the numbers in a one-line entry in the team channel. Two weeks of growth tell you when you will hit a limit.

---

## 2. Quotas: limits, alerts, what happens, what to do

| Resource | Free limit | Alert at | What happens at the limit | Action |
|---|---|---|---|---|
| Supabase DB size (per project) | 500 MB [Certain] | 350 MB | Project can be restricted under the fair-use policy [Likely] | Ingestion stops itself at 450 MB. Delete old embeddings, drop unused T3 columns, `VACUUM FULL` the largest tables, then review section 6 |
| Supabase Storage | 1 GB [Certain] | 800 MB | Uploads fail | Delete superseded document versions; keep originals only for active projects |
| Supabase inactivity | Pauses after 7 days low activity [Certain] | — | Project offline until resumed | Nightly jobs prevent it. If paused: dashboard → **Restore project**, then check `cron.job` is still scheduled |
| Render instance-hours | 750 per workspace per month [Certain] | 600 | Free services suspended until next month [Likely] | Find what is waking the service (Render logs: request paths). Usual cause: something polling the API. Never add an uptime pinger |
| Render cold start | Sleeps after 15 min idle, ~1 min wake [Certain] | — | First user waits | Expected. UI shows a waking state. Not an incident |
| Upstash commands | 500K per month [Certain] | 350K | Commands rejected | Backend switches automatically to in-process rate limits and no shared cache; responses are slower and limits are per instance. Check for a cache key in a hot loop |
| Upstash data | 250 MB [Certain] | 200 MB | Writes fail | Shorten TTLs in the registry `cache` field |
| Source API quotas | Per `sources.yaml` `rate_limit` | 80 % of daily quota | Source returns 429 | Tool returns `partial=true` with a warning; never retry past `Retry-After` |

Free means a limit is a wall, not a bill. That is the point: nothing on this list can charge money because no card is on file.

---

## 3. Backups and restore

**What exists:** an encrypted `pg_dump` of both projects every night from GitHub Actions, plus the day's audit export. **RPO 24 h.** Supabase Free has no automatic backups and no point-in-time recovery. [Certain]

Artifact retention is limited by GitHub settings (default 90 days for artifacts [Likely]). Keep the latest 30 dumps.

### 3.1 Monthly restore drill (`restore-drill.yml`)
1. Workflow starts a throwaway `postgres` service container inside the Actions runner (free, no extra project).
2. Downloads and decrypts last night's dump, runs `pg_restore`.
3. Compares row counts of `tenants`, `projects`, `documents`, `document_chunks`, `audit_events` with numbers recorded at dump time.
4. Verifies the audit hash chain end to end.
5. Fails the workflow on any mismatch.

### 3.2 Real restore (data loss or corruption)
1. Stop writes: set `CIP_READ_ONLY=true` on Render and redeploy.
2. Pick the dump to restore (latest before the incident).
3. Restore into the affected project via the direct connection string (from Actions or a machine whose network allows port 5432).
4. Re-run `migrate.yml` to make sure the schema is current.
5. Re-run the restore-drill checks against the live project.
6. Set `CIP_READ_ONLY=false`. Tell users what window of data was lost (up to 24 h).

---

## 4. Incidents

| Symptom | Likely cause | Steps |
|---|---|---|
| Every API call takes ~1 min, then works | Render cold start | None. Expected on free |
| API returns 503 for hours | Render hours exhausted or service suspended | Check Render usage (section 2). If exhausted, service returns next month; shorten by switching on `CIP_READ_ONLY` and posting a notice |
| API errors mention database connection | Supabase paused or pooler limit | Restore project in dashboard; check the pooler URL uses port 6543 and prepared statements are off |
| Answers missing one source, with a warning | Upstream outage or 429 | Expected behaviour (`partial=true`). Check the probe history for that source |
| Many sources fail at once | Network egress or a shared-library bug | Re-run `nightly-probe` manually from Actions; compare with the last green run |
| Queue messages stuck | Backend asleep and `jobs-tick` not firing | `select * from cron.job_run_details order by start_time desc limit 5;` then check `net._http_response` for errors |
| Audit chain check fails | Tampering or a bug in the writer | Treat as a security incident: freeze writes, keep the dump, inform the security lead |
| Secret leaked | Key in a log or commit | Rotate at the provider, update Render/Actions/Vault, redeploy, purge the commit with the repo admin |

---

## 5. Routine changes

| Task | How |
|---|---|
| Rotate a key | Create the new key at the provider → update Render env var / Actions secret / Supabase Vault → redeploy → revoke the old key |
| Add a source | [10-adding-a-source](10-adding-a-source.md). Under the free-only rule, the registry row must have `cost: free` |
| Schema change | Alembic migration, expand-then-contract; run `migrate.yml` |
| Change embedding model | New `halfvec(N)` column, re-embed in `ingest.yml`, switch reads, drop the old column. Check DB size first: two columns side by side double the space |
| Change region | Not possible in place on Supabase; dump, create new project, restore, switch URLs |

---

## 6. When free is no longer enough

Move one adapter at a time (doc 11 §1). Each move is a decision row in [07](07-decisions-and-open-questions.md) because it ends the free-only rule for that component.

| Signal (two weeks in a row) | Component to move first | Cheapest exit |
|---|---|---|
| DB > 400 MB after clean-up | `RelationalStore` | Supabase Pro, or a Hexaware-hosted Postgres |
| Users complain about the 1-minute wake | `Runtime` | Render paid instance, Vercel Pro, or a Hexaware VM with the same Docker image |
| Render hours > 650 | `Runtime` | Same as above |
| Upstash > 400K commands | `Cache` | Upstash pay-as-you-go, or Redis next to the backend on a Hexaware VM |
| Need for backups better than 24 h | `RelationalStore` | Supabase Pro (daily backups) [Certain] |
| First client-confidential document | Everything in scope of Q9 | Only after InfoSec approval and, usually, paid tiers with a DPA |

A Hexaware-owned VM is free *to the project* but not a free cloud tier: it needs IT to provision and patch it. It is the cheapest way to get always-on compute, India residency and full control at once.
