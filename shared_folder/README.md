# CIP agent setup files (share + copy)

This folder makes the CIP workspace agent-ready. It is the distribution point for
root-level operating files. The per-repository files have been pushed to each
repository and the root files are installed at `D:\CIP` (see the table below).
Keep this folder as the tracked source when a root rule changes.

The workspace root `D:\CIP` is **not** a git repository, so root-level files are
copied manually. The three code repositories and the tracker are git
repositories; their files live on a branch and must not be copied by hand unless
you are repairing a clone.

Last updated: 2026-12-04

## Placement map

### Root files: copy from `shared_folder/root/` to `D:\CIP\`

| File | Purpose |
|---|---|
| `README.md` | Workspace overview and start-here index (updated version of the current root README) |
| `AGENTS.md` | Cross-repo agent orchestrator. Read first. Wins on boundaries and sequencing |
| `CLAUDE.md` | Claude Code shim that imports `AGENTS.md` |
| `DEVELOPMENT.md` | Workspace setup, data plane, branch/PR rules, verification |
| `CONTRIBUTING.md` | Branch naming, commits, PRs, review, definition of done |
| `SECURITY.md` | Secrets, PHI, boundaries, vulnerability reporting, agent security rules |
| `PROGRESS.md` | Cross-repo status snapshot and S0 board |
| `DECISIONS.md` | Platform decisions (D1-D22), open questions (Q1-Q10), new operating decisions |
| `HANDOFF.md` | Current handoff: state, next actions, blockers, gotchas |
| `repo-rulesets.json` | Reference export of the live GitHub rulesets for the three code repositories. Keep it here; do not copy it into `D:\CIP` |

### Repository files: already on the branch

| Repository | Branch | Files added |
|---|---|---|
| `clinical-intelligence-backend` | `dev` | `README.md`, `AGENTS.md`, `CLAUDE.md`, `DEVELOPMENT.md`, `PROGRESS.md`, `DECISIONS.md`, `HANDOFF.md`, `.github/pull_request_template.md` |
| `clinical-intelligence-frontend` | `dev` | `AGENTS.md`, `CLAUDE.md`, `DEVELOPMENT.md`, `PROGRESS.md`, `DECISIONS.md`, `HANDOFF.md`, `.github/pull_request_template.md` (existing `README.md` kept) |
| `clinical-intelligence-mcp` | `dev` | `README.md`, `AGENTS.md`, `CLAUDE.md`, `DEVELOPMENT.md`, `PROGRESS.md`, `DECISIONS.md`, `HANDOFF.md`, `.github/pull_request_template.md` |
| `clinical-intelligence-project-tracker` | `main` | `AGENTS.md`, `CLAUDE.md`, `DEVELOPMENT.md`, `PROGRESS.md`, `DECISIONS.md`, `HANDOFF.md`, this `shared_folder/` |

The tracker uses `main` because its GitHub Pages site, workflows and generated
README dashboard are built from `main`. It has no `dev` branch.

Note: the live ruleset on `dev` and `main` for the three code repositories
requires a pull request with one approving review before merging, and direct
pushes are blocked. Push a short `docs/<task>-agent-setup` branch and open a PR
instead. Do not force push.

## How to copy the root files (Windows PowerShell)

Run from the workspace root:

```powershell
$src = "D:\CIP\clinical-intelligence-project-tracker\shared_folder\root"
$dst = "D:\CIP"

Copy-Item "$src\AGENTS.md"       "$dst\AGENTS.md"
Copy-Item "$src\CLAUDE.md"       "$dst\CLAUDE.md"
Copy-Item "$src\DEVELOPMENT.md"  "$dst\DEVELOPMENT.md"
Copy-Item "$src\CONTRIBUTING.md" "$dst\CONTRIBUTING.md"
Copy-Item "$src\SECURITY.md"     "$dst\SECURITY.md"
Copy-Item "$src\PROGRESS.md"     "$dst\PROGRESS.md"
Copy-Item "$src\DECISIONS.md"    "$dst\DECISIONS.md"
Copy-Item "$src\HANDOFF.md"      "$dst\HANDOFF.md"
```

`README.md`: diff before copying. The copy is the current root README plus the new
"Start here" section, tracker row and current-state notes:

```powershell
Compare-Object (Get-Content "$dst\README.md") (Get-Content "$src\README.md")
Copy-Item "$src\README.md" "$dst\README.md"
```

## How the hierarchy works

1. An agent opened at `D:\CIP` reads the root `AGENTS.md` and is routed to a repo.
2. An agent opened inside a repo reads the nearest `AGENTS.md` first, then the
   root file if it needs cross-repo context.
3. `CLAUDE.md` exists only because Claude Code looks for that filename. It imports
   `AGENTS.md`; do not maintain a second copy of the rules.
4. `PROGRESS.md` says **where we are**. `DECISIONS.md` says **why**. `HANDOFF.md`
   says **what the next session must do**. `DEVELOPMENT.md` says **how to run it**.
5. The tracker (`data/tasks.json` and GitHub Issues) remains the task source of
   truth. `PROGRESS.md` is a snapshot and must always cite task IDs.

## Maintenance rules

- Update `PROGRESS.md` and `HANDOFF.md` at the end of every working session.
- Add a row to `DECISIONS.md` when a decision changes; never rewrite history,
  supersede the old row.
- Do not put secrets, tokens, PHI or customer data in any of these files.
- Keep product and architecture documentation in `D:\CIP\docs\`. These files are
  operating instructions, not product docs (see the D14 carve-out in
  `DECISIONS.md`).
- Do not hand-edit generated files: tracker `README.md` and `wiki/`, the Excel
  export, or generated MCP docs. Use their build scripts.
