# Spec Notes

## References

The draft lists only informative references (Section 26):

- [AGENT-DELEGATION-CHAIN]: Asor, "Verifiable Attenuated Delegation for AI Agent Chains", draft-asor-wimse-agent-delegation-chain-03, October 2026.
- [AI-AGENT-AUTH]: Kasselman, "AI Agent Authentication and Authorization", draft-klrc-aiagent-auth-03, July 2026.
- [OAUTH-DELEGATION-CHAIN]: Liu, "Delegation Chain for OAuth 2.0", draft-liu-oauth-chain-delegation-00, June 2026.
- [RFC8693]: Jones, "OAuth 2.0 Token Exchange", RFC 8693, January 2020.
- [SPT-TXN]: Coetzee, "Transaction-Bound Authorization Tokens for Software and AI Agents", draft-coetzee-oauth-spt-txn-tokens-03, July 2026.

There are no normative references. The body also names, without listing them as references, RFC 7519, RFC 7800, RFC 8392, RFC 8610, RFC 8785, RFC 8949, RFC 9052, RFC 9162, RFC 9334, RFC 9396, RFC 9449 and RFC 9711 (Section 17, Section 19.7), and macaroons, Biscuit, UCAN, SPIFFE, Envoy external authorization, MCP and A2A (Section 4). Section 19.7 also lists RFC 5869 and RFC 4082, which the delegation-limits text does not otherwise use.

## Key Changes

This is revision 00, so there is no diff. What the draft introduces:

- A depth limit D, a per-node fan-out limit F and a tree budget B carried in the authorization object, with each derived token carrying its depth and remaining budget (Section 3.1, Section 7.1).
- An atomic step at the enforcement point that checks depth and fan-out and decrements the parent's counter and the cascade budget together, plus cycle rejection (Section 3.2).
- Three designs: online delegation with an atomic counter (Section 7.3), budget slicing (Section 7.4) and counting at use (Section 7.5), with a recommended combination (Section 7.6).
- Monotone narrowing rules for max-depth remaining, max-children, tree budget, exp, purpose and audience (Section 8).
- Seven variations (depth only, per-node fan-out, tree budget, rate-based, shrinking lifetime, cost budget, human gate; Section 9), a worked example (Section 10), race and failure rules (Section 11), a test plan (Section 12) and a lab recipe (Section 14).
- A common-core reference implementation, threat table, runbooks and checklist (Sections 17 to 20), described as repeated in each document of a series.
- A search aid for patent examiners and a list of related patent applications (Sections 24 and 25). The draft says all filings are pending and no patent is granted.

## Impact Analysis

- Upstream: the draft builds on RFC 8693 token exchange, whose nested actor claim it calls informational (Section 1), and compares itself to the three delegation-chain drafts listed above. It also relies on the integrity of workload identifiers such as SPIFFE IDs for cycle detection (Section 4, Section 21).
- Downstream: implementers of delegation-chain, gateway and agent-runtime components would carry extra claims and call a strongly consistent counter store at delegation time. The draft gives no overhead figure and names counter contention on a hot root as the main scaling question (Section 13).
- Compatibility: the claim names are placeholders and the formats are illustrative (Section 7, Section 7.7). Offline attenuating formats can narrow scope but cannot create budget, and they do not count siblings (Section 3.3, Section 13). The draft has no IANA actions (Section 23). The patent notice in the Abstract and Section 22 is a matter for reviewers beyond the technical content.
