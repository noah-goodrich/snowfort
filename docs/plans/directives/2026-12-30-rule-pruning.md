# Directive: Prune the rules Snowflake now covers

*Filed: 2026-12-30 · Status: Accepted 2026-12-30 · Owner: Noah*

**tl;dr** — Snowfort scores accounts on 39 checks that Snowflake now does itself, fully or in part. Demote 28 of them to informational now, and drop the other 11 once a side-by-side run shows Snowflake catches the same problems.

## Problem

- The December 2026 overlap research (PR #28) compared all 164 rules with Snowflake's native features. It listed 12 to drop and 28 to demote. One drop, `COST_020`, is already done (PR #29), which leaves 163 rules.
- Noah accepted the list on 2026-12-30.
- The research read documentation only. Nobody has measured whether the native features catch what the 11 remaining drop candidates catch.
- "Informational" does not do what its name says yet. `INFORMATIONAL` findings still lower the headline score and grade; only `adjusted_score` leaves them out (`domain/results.py`, `from_violations`). Relabelling rules without changing that would leave the grade exactly as it is.

## Solution

**Step 1: demote 28 rules.** Add one `INFORMATIONAL_RULE_IDS` set in the domain layer and apply it in `Rule.violation()`, which every rule already uses to build findings. Leave `INFORMATIONAL` findings out of `compliance_score`, the pillar scores and the grades. They stay in the report.

- Cortex spend alarms: `COST_016`, `COST_019`, `COST_021`, `COST_023`, `COST_025`, `COST_027`, `COST_031`, `COST_033`, `COST_042`, `COST_044`
- Cortex text matching: `CORTEX_002`, `CORTEX_003`, `CORTEX_005`, `CORTEX_006`
- Dormant users and brute force: `SEC_007`, `SEC_032`, `COST_047`
- Presence checks: `SEC_012`, `SEC_013`, `SEC_014`, `SEC_015`, `SEC_031`
- Exports and PII: `SEC_034`, `GOV_004`, `GOV_031`, `GOV_034`
- Data quality coverage and underused warehouses: `OPS_011`, `COST_006`

**Step 2: test the 11 drop candidates.** On one Enterprise test account, create one known violation per rule. Run Snowfort, then check the native feature, and record both results in a table under `docs/research/`.

- Against Trust Center Security Essentials: `SEC_002`, `SEC_006`, `SEC_011`, `SEC_016`
- Against Snowsight Cost Insights: `COST_007`, `COST_012`, `COST_013`, `COST_014`, `COST_015`, `COST_039`, `COST_040`

**Step 3: drop what passed.** Delete each rule whose violation the native feature caught. Demote any rule it missed.

| Rules         | Now | After step 1 | If all 11 drop |
|---------------|-----|--------------|----------------|
| Registered    | 163 | 163          | 152            |
| Informational | 0   | 28           | 28             |
| Scored        | 163 | 135          | 124            |

## Acceptance criteria

1. Findings from the 28 demoted rules have category `INFORMATIONAL`. Verify: a unit test loops over the set and checks that every ID is registered.
2. `INFORMATIONAL` findings change no score or grade. Verify: a unit test scores the same findings with and without them.
3. The side-by-side table has a result for all 11 drop candidates. Verify: 11 rows, each marked caught or missed.
4. No rule is deleted without a "caught" row. Verify: compare the deleted IDs with the table.
5. The README, `RULES_CATALOG.md` and the changelog give the same rule count as the registry. Verify: a test compares them.
6. The changelog says that scores are not comparable with earlier versions, and why.
7. `make check` passes in the container.

## Non-Goals

- Not the research's other fixes, such as skipping Adaptive Warehouses or merging internal duplicates.
- Not new rules. The November rules stay on their own branch.
- Not detecting whether a Trust Center package is switched on.
- Not part of 1.2.0, which carries the Cortex Code plugin and the December fixes.

## Alternatives Considered

- **Delete all 39 now.** Rejected. Many of the native features behind the 28 are opt-in, billed or in preview, so accounts without them would lose the check entirely.
- **Drop the 11 without a test.** Rejected. If Snowflake misses a case, users lose a working check and nobody notices.
- **Lower the severity to `LOW`.** Rejected. A `LOW` finding still costs points, so users would still lose score for something Snowflake already reports.
- **Leave informational findings out of `adjusted_score` only.** Rejected. Old and new grades would stay comparable, but demoting a rule would not change the grade.
- **Score a rule only when the native feature is off.** Rejected for now. It is more accurate, but each feature needs its own detection, and two accounts with the same problem would get different grades. Reconsider at the review below.

## Risks

- **Grades will go up without any account getting safer.** Rules that already mark some findings informational, such as the IaC drift and RBAC rules, will stop costing points too. The changelog has to say so.
- **The demotions could go stale.** Review the 28 by 2027-06-30 and drop, keep or restore each one.
- **Some native checks may take days to report on a new account.** Record how long each one was given before marking it missed.
