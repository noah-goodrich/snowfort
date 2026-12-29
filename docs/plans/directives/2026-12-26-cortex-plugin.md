# Snowfort as a Cortex Code plugin

Approved by Noah on 2026-12-26. Status: not started.

## Goal

Make an agent the front door to Snowfort. The Python engine stays the only thing that decides a grade; the model explains and ranks findings.

## Before starting

- Done 2026-12-29: PR #29 merged and this branch updated from `main`.
- Done 2026-12-29: PR #31 fixed the 11 rules that queried columns Snowflake does not have, and PR #30 fixed key-pair sign-in.
- Background: PR #28, `docs/research/2026-12-24-snowfort-native-overlap/recommendation.md`. That recommendation is stamped contested. Its citations were fact-checked and corrected before the merge.

## Phase 1: one plugin for Cortex Code CLI and Desktop

Acceptance criteria:

1. `cortex plugin install noah-goodrich/snowfort` works on a clean setup, and `cortex plugin validate` passes.
2. The three skills become two, audit and remediation planning. Each has a clear `name` and `description` in its front matter.
3. If `snowfort` is not installed, the skill gives the exact install command.
4. A cold scan finishes inside Cortex Code's command time limit.
5. The plugin and the CLI report the same violations for the same account.
6. The planning skill writes fix SQL and never runs it.

Known facts:

- Cortex Code reads the manifest from `.cortex-plugin/plugin.json` or `.claude-plugin/plugin.json`. Its `skills` field accepts a list of directories, so skills can stay under `packages/snowfort-audit/`.
- Current skills live in `packages/snowfort-audit/.cortex/skills/`. `snowarch-audit/` is an outdated copy that registers under the name `snowfort-audit`. `snowfort-audit/` is the current text but has no front matter.
- `make sync-agent-docs` overwrites `snowfort-audit/SKILL.md` from `.agent/instructions.md`. Fix or remove that target, or it will undo the new front matter.
- `snowfort-audit-interactive` can run fix SQL today. Criterion 6 removes that.
- `snowfort audit scan` does not read named connections from `connections.toml`. Without an account and user it stops at a prompt, which an agent cannot answer, so the skill must pass them.
- A one-worker scan of a small account with `--cortex` took about 4 minutes on 2026-12-29.

To verify first:

- The command time limit. A research reviewer cited 2 minutes by default and 10 at most; the skill docs put a cold scan at 2 to 5 minutes.
- Whether installing from GitHub finds a manifest at the repository root when the package sits in a subfolder.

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
