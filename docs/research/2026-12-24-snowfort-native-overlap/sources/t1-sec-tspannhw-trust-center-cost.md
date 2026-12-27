# Source: tspannhw GitHub, Trust Center "if all on" cost and findings analysis

**Full citation:** tspannhw (GitHub user). "trustcenterifallon.md." Repository SNACKAI-CoCo-AIQueries, branch main. 2026 (no commit date read; the text refers to CIS Benchmarks being enabled Nov 2025 to Mar 2026).
**URL:** https://github.com/tspannhw/SNACKAI-CoCo-AIQueries/blob/main/trustcenterifallon.md
**Date accessed:** 2026-12-24
**Evidence level:** 5 (single-account practitioner analysis with data; cost figures are modelled, not measured)
**Research topic area:** T1 Security and Governance: Trust Center in practice, volume of CIS findings and the cost of running scanner packages

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 4/10 | GitHub handle, unverified |
| 2 | Evidence Quality | 4/10 | One account, modelled cost |
| 3 | Currency | 8/10 | 2026, data to Mar 2026 |
| 4 | Intent | 7/10 | Shared working notes |
| 5 | Bias & Objectivity | 6/10 | Cost-cutting frame |
| 6 | Logic & Coherence | 5/10 | Unsupported savings claim |
| 7 | Corroboration | 4/10 | Stands alone |
| 8 | Intellectual Honesty | 7/10 | Labels rate illustrative |
| 9 | Specificity | 8/10 | Run and finding counts |
| 10 | Relevance | 8/10 | Field use of Trust Center |

Justification notes:

1. Authority: The page identifies only a GitHub handle; affiliation and credentials are not stated on the page and were not verified.
2. Evidence Quality: Historical run and finding counts come from one account; the cost projection is a range derived from scan durations at an assumed rate.
3. Currency: A 2026 document whose underlying activity ended in March 2026, before this run's window.
4. Intent: Reads as working notes published in a public repository, with no product to sell.
5. Bias & Objectivity: Framed around reducing spend, so it weighs cost more than detection value.
6. Logic & Coherence: A 70 to 80 percent savings figure has no shown calculation, and the "zero risk" label on disabling packages assumes other monitoring covers the gap.
7. Corroboration: No other source found reports per-account Trust Center run counts or finding volumes.
8. Intellectual Honesty: It states that the credit rate is illustrative and that cost depends on edition and contract.
9. Specificity: Concrete counts: 6,547 CIS runs over 132 days and 4,616 open CIS findings, 174 critical and 686 high.
10. Relevance: The only first-hand usage account found; it shows how the native feature behaves at volume and why a user might turn it off.

**Score band:** borderline

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- In one account the CIS Benchmarks package produced 6,547 scanner runs over 132 days (about 50 a day) while enabled from Nov 2025 to Mar 2026; Threat Intelligence was never enabled; Security Essentials ran 477 days at no cost.
- The account carried 4,616 open CIS findings (174 critical, 686 high) and 15 Security Essentials findings; the document proposes muting stale findings rather than a remediation path for them.
- Modelled cost with every package on is about 0.7 to 3.5 credits a day, which the author prices at roughly 765 to 3,834 US dollars a year at an illustrative 3 dollars a credit.
- The author's recommendation is to disable the CIS Benchmarks and Threat Intelligence packages entirely, optionally keeping a few low-cost configuration checks on a monthly schedule.
- The document is inconsistent on the CIS scanner count (38 in one place, 37 in another), and its cost figures are estimates, so the numbers are indicative only.

## Verified Quote(s)

**Location reference:** Section "Projected Monthly/Annual Costs" (note on the credit rate); section "Phase 1: Immediate (High Impact, Zero Risk)"; section "Historical Scan Activity (When CIS Was Enabled)".

> Credit costs depend on your Snowflake edition and contract. The $3/credit estimate is illustrative.

> Disable CIS Benchmarks and Threat Intelligence packages entirely.

> When CIS Benchmarks was enabled (Nov 2025 - Mar 2026), it generated

Access status: live

## Inclusion Decision

**Decision:** Supporting
**Rationale:** Borderline and the lowest-scoring source that cleared the bar in this track. Included for a documented reason: it is the sole first-hand usage account found, since no Reddit or Snowflake Community threads surfaced. It should carry no weight on cost figures and limited weight on the finding-volume observation. Its data predates the window.

**Redundancy check:** Not redundant. No other card has field data on Trust Center finding volume or a user's decision to disable packages.

Perspective category: Boots-on-the-ground
