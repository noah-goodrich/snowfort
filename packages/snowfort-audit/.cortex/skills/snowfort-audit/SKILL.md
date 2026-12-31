---
name: snowfort-audit
description: Audit a whole Snowflake account for security, cost, performance, reliability, operations and governance problems, and grade it against the Well-Architected Framework (WAF) with the snowfort CLI. Use when the user asks to audit, review, health-check, grade or score an account, run snowfort, check WAF compliance, or explain a snowfort finding or rule ID such as SEC_003 or COST_001. To plan fixes, use snowfort-remediation-plan.
---

# Snowfort audit

Run the `snowfort` CLI against a live account, then explain what it found.

## Rules

- The CLI is the only grader. Report its score, grade and severities exactly as written. Never add, drop, re-score or re-rate a finding, even when you disagree with one. Say that you disagree instead.
- This skill only reads. Do not run any SQL that changes the account.
- If a scan fails or some rules errored, say so. Never fill the gap with your own checks and call it a Snowfort result.

## 1. Check that snowfort is installed

```bash
command -v snowfort && snowfort --version
```

You need 1.2.0 or later. If `--version` is not recognised, the copy is older than that. Check the version only with this command: `pipx list` can show a different copy from the one that runs.

If snowfort is missing, give the user this command and stop until it is installed. If it is too old, give them the same command with `--force` after `install`.

```bash
pipx install "snowfort-audit>=1.2.0"
```

If they do not have `pipx`, use `python3 -m pip install "snowfort-audit>=1.2.0"`. It needs Python 3.10 or later. Versions before 1.2.0 cannot sign in with a key pair, and several of their rules query columns that Snowflake does not have.

## 2. Collect the connection settings first

`snowfort` does not read named connections from `connections.toml`. If a setting is missing it stops at a prompt that you cannot answer, so have all four before you start:

| Setting       | Flag              | Variable                  |
|---------------|-------------------|---------------------------|
| Account       | `--account`       | `SNOWFLAKE_ACCOUNT`       |
| User          | `--user`          | `SNOWFLAKE_USER`          |
| Role          | `--role`          | `SNOWFLAKE_ROLE`          |
| Authenticator | `--authenticator` | `SNOWFLAKE_AUTHENTICATOR` |

Take the account, user and role from the user's active connection if you can see them, and confirm them before scanning. The role needs to read `SNOWFLAKE.ACCOUNT_USAGE`.

Three authenticators work without a terminal prompt. Use the first one that fits:

1. `OAUTH_AUTHORIZATION_CODE`: opens a browser tab where the user signs in to Snowflake as usual. It does not need single sign-on.
2. `externalbrowser`: opens a browser tab, but only works if the account has SAML single sign-on. Without it, sign-in fails with code 390190.
3. `snowflake_jwt`: key pair, for a machine with no browser. `SNOWFLAKE_PRIVATE_KEY_PATH` must hold the path to the private key. If the user has no key pair, give them `snowfort audit bootstrap --keypair --snowflake-user "<user>"`. It writes the key and prints the SQL that they must run to register it.

For the first two, tell the user before you scan that a browser tab may open and that the scan waits for them to finish signing in.

`username_password_mfa` asks for a passcode, so do not use it here. Never ask the user to paste a password, passcode or private key into the chat.

## 3. Run the scan

Use `timeout_ms: 900000`, because a scan often outlasts the default command limit. Keep the default 4 workers. Keep the `| cat`: it stops snowfort from asking setup questions meant for a terminal.

```bash
snowfort audit scan --quiet --no-tui --auto \
    --account "<account>" --user "<user>" --role "<role>" \
    --authenticator "<authenticator>" | cat
```

If the command is stopped by a shorter time limit, run it again with `run_in_background: true` and wait for it to finish.

A finished scan prints one line:

```
Score: 72/100 (C) — 41 violation(s), 2 rule(s) errored
```

If that line is missing, the scan failed. Show the error, and do not read the results file, because it may be left over from an earlier scan. If rules errored, tell the user how many. Those checks did not run, so the grade does not cover them.

To check only some rules, add `--rule SEC_003 --rule COST_001`. A score from a filtered scan is not the account's grade.

## 4. Read the results

The full result is in `.snowfort/audit_results.json` under the folder you ran the scan from. It holds object and user names from the account, so suggest adding `.snowfort/` to `.gitignore` if the folder is a git repository.

Read the summary before any single finding, because a large account can have thousands:

```bash
python3 -c "
import json, collections
d = json.load(open('.snowfort/audit_results.json'))
print(d['timestamp_utc'], d['metadata'].get('account_id'))
print(json.dumps(d['scorecard'], indent=2))
rows = collections.Counter(
    (v['severity'], v['rule_id']) for v in d['violations'])
order = ['CRITICAL', 'HIGH', 'MEDIUM', 'LOW']
for sev in order:
    for (s, rule), n in rows.most_common():
        if s == sev:
            print(sev, rule, n)
"
```

Check that `timestamp_utc` matches the scan you just ran.

- `scorecard`: `compliance_score` and `grade` are the headline. `adjusted_score` and `adjusted_grade` count only findings marked `ACTIONABLE`. `pillar_scores` and `pillar_grades` break the headline down.
- `violations`: each has `rule_id`, `severity`, `pillar`, `resource_name`, `message`, `category`, `context` (why the rule exists) and `remediation_instruction` (may be null).

## 5. Explain it

1. Lead with the grade, the score, and any errored rules.
2. Name the three to five findings that matter most for this account and say why, in plain language. Group repeats of one rule instead of listing every object.
3. Label any ranking or advice of your own as yours, so the user can tell it from Snowfort's output.
4. Offer to plan the fixes with the `snowfort-remediation-plan` skill.

For more on one rule, run `snowfort audit rules <RULE_ID>`.
