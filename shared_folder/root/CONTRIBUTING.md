# CONTRIBUTING.md - CIP contribution rules

This file is the short, human-facing version of the workflow. Agents must also
read `AGENTS.md` and the repository `AGENTS.md`.

## Branch model

| Branch | Purpose |
|---|---|
| `main` | Released code only; protected |
| `dev` | Integration; always builds; PR target |
| `feat/<TASK-ID>-<slug>` | One task, branched from `dev` |

Allowed prefixes: `feat/`, `fix/`, `hotfix/`, `chore/`, `docs/`, `refactor/`,
`test/`, `ci/`, `perf/`. One task, one branch, one PR.

## Commits

Use a clear prefix and a short imperative summary:

- `feat: add search_pubmed tool`
- `fix: return partial envelope on PubMed timeout`
- `docs: update MCP setup steps`
- `test: add negative tenant access cases`
- `chore: bump dependencies`

Keep commits focused. Do not mix formatting-only changes with behaviour changes.
Never commit secrets, `.env`, caches, `node_modules`, `.venv`, `dist` or generated
artefacts that the build owns.

## Pull requests

1. PR title starts with the task ID: `MCP-2.1: add search_pubmed tool`.
2. Target `dev`, not `main`.
3. Keep it under about 400 changed lines.
4. Describe what changed, why, how to test and the contract impact. Add
   screenshots for UI changes.
5. Link the tracker task or GitHub issue.
6. One approval from the owner or designated reviewer. Frontend API changes also
   need Gopikasri. If the owner wrote the PR, the other engineer approves.
7. Green CI before merge.

No direct pushes to `dev` or `main` for code. Markdown-only setup files may be
pushed directly during S0 when the owner explicitly asks.

## Review checklist

- [ ] The change stays inside the repository's responsibility (TRD section 1.1).
- [ ] No secrets, credentials, PHI or customer data in the diff.
- [ ] No direct clinical source calls outside MCP.
- [ ] Contract changes are versioned and the consumer is updated or flagged.
- [ ] Tests cover the new behaviour, including failure and partial paths.
- [ ] Missing data renders "Not reported"; a failed source returns
      `partial: true` and a warning.
- [ ] Docs are updated; generated files were rebuilt, not hand-edited.
- [ ] The tracker is updated with status and the PR link.

## Definition of done

- Merged to `dev` with green CI.
- Unit tests for logic; recorded-fixture tests for external calls.
- Contract updated and approved if changed.
- No secrets; environment names documented in `.env.example`.
- PR description complete; UI screenshot attached where relevant.
- Tracker status Done, actual end date and PR link recorded.

## Documentation

- Product and architecture docs: root `docs/`.
- MCP and delivery docs: `clinical-intelligence-project-tracker/docs/`.
- Operating files in repositories: `README.md`, `AGENTS.md`, `CLAUDE.md`,
  `DEVELOPMENT.md`, `PROGRESS.md`, `DECISIONS.md`, `HANDOFF.md`.
- Update `PROGRESS.md` and `HANDOFF.md` at the end of a session.
