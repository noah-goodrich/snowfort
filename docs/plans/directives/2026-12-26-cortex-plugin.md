# Snowfort as a Cortex Code plugin

Approved by Noah on 2026-12-26. Status: Phase 1 in progress since 2026-12-30.

## Goal

Make an agent the front door to Snowfort. The Python engine stays the only thing that decides a grade; the model explains and ranks findings.

## Before starting

- Done 2026-12-29: PR #29 merged and this branch updated from `main`.
- Done 2026-12-29: PR #31 fixed the 11 rules that queried columns Snowflake does not have, and PR #30 fixed key-pair sign-in.
- Background: PR #28, `docs/research/2026-12-24-snowfort-native-overlap/recommendation.md`. That recommendation is stamped contested. Its citations were fact-checked and corrected before the merge.

## Phase 1: one plugin for Cortex Code CLI and Desktop

Acceptance criteria:

1. With the manifest at the repo root (`.cortex-plugin/plugin.json`), `cortex plugin install noah-goodrich/snowfort` works on a clean setup, and `cortex plugin validate` passes.
2. The three skills become two, audit and remediation planning. Each has a clear `name` and `description` in its front matter.
3. If `snowfort` is not installed, the skill gives the exact install command.
4. The audit skill runs the scan with `timeout_ms: 900000` and the default 4 workers, and a cold scan of the test account finishes. If a user's `bashMaxTimeoutMs` caps it lower, the skill reruns it with `run_in_background: true`.
5. The plugin and the CLI report the same violations for the same account.
6. The planning skill writes fix SQL and never runs it.

Known facts:

- Cortex Code reads the manifest from `.cortex-plugin/plugin.json` or `.claude-plugin/plugin.json`. Its `skills` field accepts a list of directories, so skills can stay under `packages/snowfort-audit/`.
- Done 2026-12-30: the manifest, the two skills and the removal of `make sync-agent-docs`. `cortex plugin validate` passes, and an install from a local clone into an empty `SNOWFLAKE_HOME` registers both skills. Criteria 4 and 5 still need an interactive scan.
- The grade is only in `.snowfort/audit_results.json`. `--manifest` prints findings without it, so the audit skill reads the file.
- Password plus MFA sign-in always stops for a passcode. `OAUTH_AUTHORIZATION_CODE`, `externalbrowser` and `snowflake_jwt` work for an agent. `externalbrowser` fails with code 390190 on an account without SAML single sign-on, which includes the test account.
- On a first scan, `snowfort` also asks about account layout, but only when stdout is a terminal. The skill pipes stdout to avoid it.
- `snowfort audit scan` does not read named connections from `connections.toml`. Without an account and user it stops at a prompt, which an agent cannot answer, so the skill must pass them.
- A one-worker scan of a small account with `--cortex` took about 4 minutes on 2026-12-29.
- Cortex Code CLI 1.2.70 stops a foreground command after 120 s by default. `timeout_ms` raises that to at most 60 minutes. Background commands have no limit. Desktop is not checked.
- `cortex exec` is refused on the test account ("not available for subscription/trial accounts"), so criteria 4 and 5 need an interactive session.
- The installer checks only the folder it is given and never searches subfolders. A root install copies the whole repo. A manifest in `packages/snowfort-audit/` works only with `cortex plugin install noah-goodrich/snowfort/packages/snowfort-audit`.
- To test an install without pushing, set `SNOWFLAKE_HOME` to an empty folder and use git's `url.<local>.insteadOf` to redirect the GitHub URL to a local clone.

## Phase 2: test for Snowsight and CoWork

Time-boxed test, not a feature. Neither surface has a local machine to run `snowfort` on, and Snowsight does not support plugins.

- Run a few rules as a stored procedure, covering both `SHOW` commands and `ACCOUNT_USAGE` views.
- Pass: the violations match the CLI for the same rules and account. Then plan a Snowsight skill and a Cortex Agent skill for CoWork.
- Fail: stop at the plugin and record why.

## Out of scope

- Native App, MCP server, new TUI or Streamlit work.
- Letting the model decide a grade.
- Running fix SQL.
- The rule pruning proposed in PR #28.

## Later: discovery

- Pull request to `Snowflake-Labs/coco-skills`.
- Official plugin marketplace listing. No documented way to submit was found.
