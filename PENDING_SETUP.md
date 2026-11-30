# Pending GitHub Setup & Push Checklist

Everything for the CIP project tracker, two-way Excel sync, live `README.md` dashboard, `wiki/`, `docs/`, and Web UI (`index.html`) is built and committed locally on `main`, **pending push access to `https://github.com/cybermad7373/clinical-intelligence-project-tracker`**.

## 1. Blocker Encountered

Running `git push -u origin main` from `c:\Users\2000171723\Documents\CIP\cip-project-tracker` failed with:

```text
remote: Permission to cybermad7373/clinical-intelligence-project-tracker.git denied to Ruthravarshan.
fatal: unable to access 'https://github.com/cybermad7373/clinical-intelligence-project-tracker.git/': The requested URL returned error: 403
```

Local Windows Git credentials are authenticated as `Ruthravarshan`, while the target repository belongs to `cybermad7373`.

## 2. User Actions Needed Before Re-Triggering the Agent

1. **Grant push permission:**
   - Either add `Ruthravarshan` as a **Collaborator** (`Write` or `Admin`) in `https://github.com/cybermad7373/clinical-intelligence-project-tracker/settings/access`, **or** sign Git Credential Manager in as `cybermad7373`.
2. **(Optional, can be done right after push) Enable GitHub Pages:**
   - In **Settings → Pages → Build and deployment → Source**, choose **GitHub Actions**.
3. **(Optional, can be done right after push) Initialize GitHub Wiki:**
   - Open the **Wiki** tab on GitHub and click **Create the first page** → **Save Page** once so `github.repository.wiki.git` is created.

## 3. Automated Steps for the Next Agent Run

Once push permission is granted and the user re-triggers the agent:

1. Push local `main` to `origin`:
   ```powershell
   git -C c:\Users\2000171723\Documents\CIP\cip-project-tracker push -u origin main
   ```
2. Verify all three GitHub Actions workflows succeed on GitHub:
   - `.github/workflows/sync-tracker.yml` (recalculates `exports/CIP_Project_Tracker.xlsx` via LibreOffice, updates `README.md` & `wiki/`, and mirrors `wiki/*.md` to `.wiki.git` if initialized)
   - `.github/workflows/sync-issues.yml` (creates initial GitHub Issues for `data/tasks.json`)
   - `.github/workflows/deploy-pages.yml` (publishes `https://cybermad7373.github.io/clinical-intelligence-project-tracker/` and `.../docs/team-guide/`)
3. If the Wiki tab was initialized after the first push, push `wiki/*.md` or trigger `sync-tracker.yml` via `workflow_dispatch` so all 8 Wiki pages appear on GitHub.
4. Remove or archive this `PENDING_SETUP.md` file once verified.
