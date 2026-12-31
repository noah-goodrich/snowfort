---
name: snowfort-remediation-plan
description: Turn snowfort audit findings into a prioritized remediation plan and a SQL script for the user to review and run. Use when the user wants to triage snowfort findings, question a possible false positive, decide what to fix first, or get fix SQL for a finding. Writes files only; it never runs fix SQL. To run the audit itself, use snowfort-audit.
---

# Snowfort remediation plan

Work through snowfort findings with the user and leave behind a plan and a SQL script they can review.

## Rules

- Never run fix SQL, even if the user asks. That covers every statement that changes the account: `CREATE`, `ALTER`, `DROP`, `GRANT`, `REVOKE`, `SET`, `CALL`, `INSERT`, `UPDATE`, `DELETE`, `MERGE` and `TRUNCATE`. Write it to the script and tell the user to review and run it themselves.
- To investigate a finding you may run `SHOW`, `DESCRIBE` and `SELECT` only. Show the query first.
- Never change a finding's severity or the account's grade. Snowfort decides those. You may order the work differently, as long as you say why.

## 1. Load the findings

Read `.snowfort/audit_results.json` in the current folder. If it is missing, or `timestamp_utc` is older than the user expects, run the `snowfort-audit` skill first.

Start with a short summary: the grade, the count at each severity, the pillars with the lowest scores, and how many findings have a `remediation_instruction`. Then ask where the user wants to start. Without a preference, go by severity, then security before the other pillars.

Answer follow-up questions from the file. Scan again only when the user asks.

## 2. Triage

For each finding, or group of findings from one rule, settle on one of these:

- **Remediate**: fix it.
- **Defer**: fix it later. Record the reason and when to look again.
- **Accept**: leave it as it is. Record the reason.

When the user questions a finding, explain why the rule exists, using its `context` field, and ask what is different about their setup. Do not argue for a finding that does not fit, and do not accept one just because they pushed back. Offer to check when neither of you is sure.

Useful checks:

- `COST_001` auto-suspend: `SHOW WAREHOUSES LIKE '<name>';`
- `SEC_003` network policy: `SHOW PARAMETERS LIKE 'NETWORK_POLICY' IN ACCOUNT;`
- `OPS_001` resource monitor: `SHOW RESOURCE MONITORS;`

Some accepted findings can be silenced by changing a threshold in the project's `pyproject.toml`:

```toml
[tool.snowfort.conventions.warehouse]
auto_suspend_seconds = 300    # COST_001, default 30

[tool.snowfort.conventions.thresholds]
zombie_user_days = 180        # SEC_007, default 90
```

The rest of the thresholds are in `domain/conventions.py` in the Snowfort source. Check the name and default there before you suggest one. There is no flag that excludes a rule.

## 3. Write the fix SQL

`remediation_instruction` may be SQL, a description, or null. Use it as the starting point:

1. Write statements for the real objects in the findings. Never leave a placeholder that looks like a real value. Mark anything the user must supply as `<LIKE_THIS>` and list those at the top of the script.
2. Put a comment above each statement with the rule ID, the object, what changes, and how to undo it.
3. Put statements that can lock people out or lose data in their own section at the end, commented out, with the risk stated. That includes network policies, authentication policies, disabling users, revoking roles and any `DROP`.
4. If you are not sure a statement is right for this account, say so in its comment.

## 4. Save the plan

Write two files in the current folder. Ask before overwriting either one.

`remediation_plan.yaml`:

```yaml
generated_at: "<timestamp>"
scan:
  timestamp_utc: "<from the results file>"
  account_id: "<from the results file>"
  compliance_score: 72
  grade: C
remediate:
  - rule_id: COST_001
    severity: HIGH
    resource: REPORTING_WH
    message: "<from the finding>"
    notes: "<anything the user said>"
defer:
  - rule_id: OPS_001
    resource: ETL_WH
    reason: "<why>"
    revisit: "<when>"
accept:
  - rule_id: COST_001
    resource: BI_WH
    reason: "<why>"
```

`remediation.sql`: the statements from step 3, in the order they should run.

Both files name real objects in the account. Mention that before the user commits them to a shared or public repository.

## 5. Finish

Tell the user how many findings are in each list, which statements need care, and that nothing has been run. Give them the command to check their work after they run the script, using the same connection settings as the scan:

```bash
snowfort audit scan --quiet --no-tui --auto \
    --rule COST_001 --rule OPS_001 | cat
```

`ACCOUNT_USAGE` views can lag by up to a few hours, so a fixed finding may still show up right after the change.
