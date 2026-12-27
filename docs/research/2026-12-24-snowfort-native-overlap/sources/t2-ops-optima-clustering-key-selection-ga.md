# Source: Snowflake release note, Optima Clustering automatic clustering key selection (GA)

**Full citation:** Snowflake Inc. "Dec 4, 2026: Optima Clustering automatic clustering key selection (General availability)." Snowflake Documentation, feature updates (Markdown rendition). December 4, 2026.
**URL:** https://docs.snowflake.com/en/release-notes/2026/other/2026-12-04-optima-clustering-key-selection-ga.md
**Date accessed:** 2026-12-24
**Evidence level:** 4 (official vendor release note)
**Research topic area:** T2 performance: clustering recommendations and automation

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | First-party note; note 1 |
| 2 | Evidence Quality | 5/10 | Announcement only; note 2 |
| 3 | Currency | 10/10 | Dec 4, 2026; note 3 |
| 4 | Intent | 7/10 | Change record; note 4 |
| 5 | Bias & Objectivity | 6/10 | No downsides given; note 5 |
| 6 | Logic & Coherence | 8/10 | Clear and short; note 6 |
| 7 | Corroboration | 6/10 | No field reports; note 7 |
| 8 | Intellectual Honesty | 6/10 | Conservative claim; note 8 |
| 9 | Specificity | 8/10 | Syntax, fields; note 9 |
| 10 | Relevance | 9/10 | Clustering rules; note 10 |

Score justifications:

1. Authority: first-party release note, authoritative on status and syntax.
2. Evidence Quality: announces behavior; no benchmark or accuracy data on the chosen keys.
3. Currency: dated Dec 4, 2026, three weeks before access.
4. Intent: customer-facing change record with indirect commercial interest.
5. Bias & Objectivity: describes benefits and billing; does not discuss cases where automatic selection underperforms.
6. Logic & Coherence: short and internally consistent.
7. Corroboration: the automatic-clustering user guide repeats the mechanics; no independent hands-on reports were found.
8. Intellectual Honesty: frames selection as applied only when a benefit is expected, without overclaiming results.
9. Specificity: gives the CLUSTER BY AUTO syntax and the IS_CLUSTER_BY_AUTO field and where it appears.
10. Relevance: directly affects Snowfort's clustering-key validation, quality and cost-benefit rules.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- Automatic clustering key selection for Optima Clustering became generally available on Dec 4, 2026; it is enabled per table with CLUSTER BY AUTO (an existing explicit key must be dropped first).
- Snowflake applies a key only when it expects a performance benefit, monitors performance afterwards and adjusts the key if performance regresses; the customer can replace or drop the automatic key at any time.
- A new IS_CLUSTER_BY_AUTO field in SYSTEM$CLUSTERING_INFORMATION, SHOW TABLES and the TABLES views (ACCOUNT_USAGE, ORGANIZATION_USAGE, INFORMATION_SCHEMA) tells an auditor whether a key was chosen by Snowflake.
- Billing differs from explicit keys: the overlap factor is always 1, there is no one-time cost when clustering starts, experimentation is not billed, and billing begins only after a key is selected and validated.
- The note states no edition requirement. The feature is opt-in per table, so tables without CLUSTER BY AUTO are unaffected.

## Verified Quote(s)

**Location reference:** Quote 1 is the opening paragraph under the title. Quote 2 is in the paragraph beginning "Snowflake aims to apply a clustering key". Quote 3 is in the paragraph beginning "Billing for automatically selected clustering keys".

> With this release, automatic clustering key selection for Optima Clustering is generally available.

> Snowflake monitors performance after it applies a key and adjusts the key if performance regresses.

> Snowflake bills only after it selects and validates a clustering key.

Access status: live

## Inclusion Decision

**Decision:** Core
**Rationale:** In-window GA that moves clustering-key choice from a human judgement (which an audit can critique) to an engine decision, on tables that opt in.

**Redundancy check:** Not redundant; the cost-insights card covers only rarely used clustered tables, not key selection.

Perspective category: Institutional
