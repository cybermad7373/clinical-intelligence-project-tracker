# Excel, Web UI & GitHub Sync Guide

This repository maintains **one canonical dataset** (`data/tasks.json`, `data/stages.json`, `data/risks.json`, `data/comments.json`) and keeps all views synchronized automatically via GitHub Actions.

---

## 1. Editing via Excel (`exports/CIP_Project_Tracker.xlsx`)

1. Run `git pull origin dev` **before** opening the workbook (Excel files are binary — pulling first prevents merge conflicts).
2. Open `exports/CIP_Project_Tracker.xlsx` and edit only the **yellow cells**:
   - **Tasks tab:** `Owner`, `Reviewer`, `Status`, `% complete`, `Depends on`, `Deliverable`, `Notes` (or add a new row with a unique `ID` + `Stage`).
   - **Stages tab:** `Gate status`.
   - **Risks & Decisions tab:** `Status`, `Notes`.
3. Save and close Excel, then commit and push `exports/CIP_Project_Tracker.xlsx` to `dev`.
4. GitHub Actions (`sync-tracker.yml`) detects that `.xlsx` changed and automatically:
   - Runs `python scripts/import_xlsx.py` → updates `data/*.json`
   - Runs `python scripts/build_xlsx.py` (with LibreOffice recalculation) → refreshes Dashboard formulas
   - Runs `python scripts/build_docs.py` → updates `README.md` dashboard & `wiki/*.md`
   - Runs `python scripts/build_team_guide_plan.py` → updates `docs/team-guide/data/plan.js`
   - Commits the synced updates with `[skip ci]` (preventing infinite loops).

---

## 2. Editing via the Web Tracker UI ([GitHub Pages](https://cybermad7373.github.io/clinical-intelligence-project-tracker/))

1. Open [https://cybermad7373.github.io/clinical-intelligence-project-tracker/](https://cybermad7373.github.io/clinical-intelligence-project-tracker/).
2. Click **GitHub Sync** in the top navigation bar and paste a fine-grained GitHub PAT with `Contents: Read and write` permission on `cybermad7373/clinical-intelligence-project-tracker`. The token is stored **only in your browser's `localStorage`**.
3. Drag cards on the **Board**, update percentages/owners/comments in the task drawer, or update stage gates/risks on **Stages & Risks**.
4. Click **Sync to GitHub** (or enable auto-commit) to push `data/*.json` directly to `dev`.
5. GitHub Actions immediately rebuilds `exports/CIP_Project_Tracker.xlsx`, `README.md`, `wiki/` and `plan.js`.

---

## 3. Editing via GitHub Issues

- On every push to `data/tasks.json`, `.github/workflows/sync-issues.yml` creates/updates one GitHub Issue per task (`FE-0.1: ...`) with labels `stage:*`, `repo:*`, `owner:*`, `status:*`.
- Closing or reopening an Issue (including via PR `Closes #12`) or changing its `status:*` / `owner:*` label automatically updates `data/tasks.json`, rebuilds Excel, and refreshes `README.md` and `wiki/`.

---

## 4. Initializing the GitHub Wiki Tab (One-Time Setup)

GitHub only creates the underlying `.wiki.git` repository after the first Wiki page is created in the browser:
1. Open **https://github.com/cybermad7373/clinical-intelligence-project-tracker/wiki** and click **Create the first page** → **Save Page**.
2. From then on, `sync-tracker.yml` automatically mirrors `wiki/*.md` into the GitHub Wiki tab on every push!
