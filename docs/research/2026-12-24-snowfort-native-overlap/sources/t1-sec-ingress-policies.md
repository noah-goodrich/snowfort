# Source: Snowflake docs, Ingress policies (Preview)

**Full citation:** Snowflake Inc. "Ingress policies." Snowflake Documentation, User Guide. Undated living page marked Preview Feature, read in its Dec 2026 state. Preview announced Oct 22, 2026.
**URL:** https://docs.snowflake.com/en/user-guide/ingress-policies
**Date accessed:** 2026-12-24
**Evidence level:** 4 (official vendor documentation)
**Research topic area:** T1 Security and Governance: network policies, network rules and the new ingress policy object that combines network and authentication signals

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 9/10 | Vendor spec of the feature |
| 2 | Evidence Quality | 5/10 | Preview spec, may change |
| 3 | Currency | 10/10 | Preview since Oct 22, 2026 |
| 4 | Intent | 7/10 | Product documentation |
| 5 | Bias & Objectivity | 7/10 | States limitations |
| 6 | Logic & Coherence | 8/10 | Precedence rules explicit |
| 7 | Corroboration | 7/10 | Release note agrees |
| 8 | Intellectual Honesty | 8/10 | Admits unverified signals |
| 9 | Specificity | 9/10 | Context keys and views |
| 10 | Relevance | 8/10 | Changes access audit model |

Justification notes:

1. Authority: Vendor documentation for a new policy object.
2. Evidence Quality: A preview specification; behaviour can change before GA and there is no field evidence.
3. Currency: The preview was announced Oct 22, 2026 and the page reflects it.
4. Intent: Customer reference; described as available to all accounts.
5. Bias & Objectivity: Limitations and denial-on-missing-key behaviour are disclosed.
6. Logic & Coherence: Evaluation order and attachment precedence are stated without contradiction.
7. Corroboration: The Oct 22, 2026 release note gives the same definition and composition rule.
8. Intellectual Honesty: It says client type and application are self-reported and not verified by Snowflake.
9. Specificity: Lists seven context keys, three attachment levels and the inspection commands and views.
10. Relevance: An effective-access audit that reads only network and authentication policies will be incomplete once ingress policies are in use.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- Ingress policies (Preview since Oct 22, 2026; page says available to all accounts, no edition stated) are schema-level objects with a YAML body that admit or block a request using CLIENT, CLIENT_IP, AUTHENTICATION_METHOD, SECURITY_INTEGRATION, PRIVATELINK_ID, GEOLOCATION and ENDPOINT_PATH, combined with AND, OR and NOT.
- They sit alongside network policies and authentication policies: each is evaluated separately and a request must pass all of them; an ingress allow cannot override a network or authentication denial.
- Attachment is to the account, to all person users or all service users, or to one user; only the most specific attachment applies and lower levels are not merged.
- The policy is evaluated at login and again on every later authenticated request, so a change can affect live sessions.
- Inspection surfaces: SHOW INGRESS POLICIES, DESCRIBE INGRESS POLICY, SNOWFLAKE.ACCOUNT_USAGE.INGRESS_POLICIES and POLICY_REFERENCES filtered by INGRESS_POLICY (up to 120 minutes lag). CLIENT conditions rest on self-reported values, and a request missing a referenced context key is denied.

## Verified Quote(s)

**Location reference:** Sections "What is an ingress policy?", "Where ingress policies fit in request processing", and "Limitations".

> An ingress policy determines whether a request from a user is admitted to your Snowflake account.

> Snowflake evaluates the policy again on every subsequent authenticated request

> Snowflake does not independently verify them

Access status: live

## Inclusion Decision

**Decision:** Supporting
**Rationale:** Preview-only, so it does not yet displace anything, but it introduces a third policy type that any network or authentication audit rule must account for, and new ACCOUNT_USAGE metadata to read.

**Redundancy check:** Not redundant. It is the only carded source on the network and ingress control surface in the window.

Perspective category: Institutional
