# Deep-Dive Candidate Queue

Generated at: 2026-12-10T22:51:12+00:00

| Rank | Score | Candidate | Evidence |
| --- | ---: | --- | --- |
| 1 | 7 | Diff active WG draft: draft-ietf-wimse-aims-01 | draft-ietf-wimse-aims-01 (2026-11-02) |
| 2 | 7 | Diff active WG draft: draft-ietf-wimse-http-signature-09 | draft-ietf-wimse-http-signature-09 (2026-11-20) |
| 3 | 7 | Diff active WG draft: draft-ietf-wimse-workload-creds-03 | draft-ietf-wimse-workload-creds-03 (2026-10-30) |
| 4 | 6 | Review related draft: draft-asor-wimse-agent-delegation-chain-04 | draft-asor-wimse-agent-delegation-chain-04 (2026-12-06) |
| 5 | 6 | Review related draft: draft-chandra-wimse-partition-tolerant-renewal-01 | draft-chandra-wimse-partition-tolerant-renewal-01 (2026-12-01) |
| 6 | 6 | Review related draft: draft-das-wimse-fanout-00 | draft-das-wimse-fanout-00 (2026-12-02) |
| 7 | 6 | Review related draft: draft-durga-wimse-ctx-isolation-00 | draft-durga-wimse-ctx-isolation-00 (2026-10-29) |
| 8 | 6 | Review related draft: draft-hulea-wimse-agent-mandate-01 | draft-hulea-wimse-agent-mandate-01 (2026-11-01) |
| 9 | 6 | Review related draft: draft-jackson-wimse-evaluation-05 | draft-jackson-wimse-evaluation-05 (2026-10-28) |
| 10 | 6 | Review related draft: draft-miao-wimse-http-signature-test-vectors-01 | draft-miao-wimse-http-signature-test-vectors-01 (2026-12-09) |
| 11 | 6 | Review related draft: draft-mishra-wimse-agent-instance-lifecycle-00 | draft-mishra-wimse-agent-instance-lifecycle-00 (2026-12-08) |
| 12 | 6 | Review related draft: draft-munoz-wimse-authorization-evidence-02 | draft-munoz-wimse-authorization-evidence-02 (2026-11-20) |
| 13 | 6 | Review related draft: draft-nandakumar-wimse-delegator-bound-chains-01 | draft-nandakumar-wimse-delegator-bound-chains-01 (2026-12-03) |
| 14 | 6 | Review related draft: draft-nandakumar-wimse-wpt-message-binding-01 | draft-nandakumar-wimse-wpt-message-binding-01 (2026-11-29) |
| 15 | 6 | Review related draft: draft-nennemann-wimse-ect-01 | draft-nennemann-wimse-ect-01 (2026-12-03) |
| 16 | 6 | Review related draft: draft-ni-wimse-ai-agent-identity-04 | draft-ni-wimse-ai-agent-identity-04 (2026-10-27) |
| 17 | 6 | Review related draft: draft-reddy-wimse-oauth-dialog-binding-00 | draft-reddy-wimse-oauth-dialog-binding-00 (2026-10-30) |
| 18 | 6 | Review related draft: draft-seymour-wimse-connected-flight-09 | draft-seymour-wimse-connected-flight-09 (2026-11-30) |
| 19 | 6 | Review related draft: draft-sweeney-wimse-credential-delegation-02 | draft-sweeney-wimse-credential-delegation-02 (2026-10-30) |
| 20 | 6 | Review related draft: draft-thaha-wimse-agent-evidence-binding-04 | draft-thaha-wimse-agent-evidence-binding-04 (2026-12-03) |
| 21 | 6 | Review related draft: draft-uppalapati-wimse-pq-agent-identity-02 | draft-uppalapati-wimse-pq-agent-identity-02 (2026-11-24) |
| 22 | 6 | Review related draft: draft-urien-wimse-hnbai-00 | draft-urien-wimse-hnbai-00 (2026-12-04) |
| 23 | 5 | Diff active WG draft: draft-ietf-wimse-arch-09 | draft-ietf-wimse-arch-09 (2026-11-16) |
| 24 | 5 | Diff active WG draft: draft-ietf-wimse-workload-identity-practices-09 | draft-ietf-wimse-workload-identity-practices-09 (2026-11-23) |
| 25 | 4 | Review related draft: draft-das-wimse-cap-lifecycle-00 | draft-das-wimse-cap-lifecycle-00 (2026-12-02) |

<!-- triage:start -->
## Triage

Moved by this week's material. candidates.json and the site list raised candidates first and lowered ones last.

- **high** `Diff active WG draft: draft-ietf-wimse-workload-identity-practices-09`: An IESG Discuss was entered questioning scope and the mix of recommendations in the practices sections.
- **high** `Investigate mailing-list trend: ai-agent`: Most of today's list traffic concerns agent delegation, audit evidence and the WAG call for adoption.
- **high** `Review related draft: draft-asor-wimse-agent-delegation-chain-04`: Two reviews this run: step 8 (max_subtree) is a MUST no reference implementation implements, and a request for trust-anchor, stale-status and audit-correlation text.
- **high** `Review related draft: draft-chandra-wimse-partition-tolerant-renewal-01`: -01 adds renewal/0.4 and 0.5 wire profiles with stapled and witnessed revocation heads and health-evidence age bounds.
- **high** `Review related draft: draft-mishra-wimse-agent-instance-lifecycle-00`: New this run and full text read: it covers identifier lifecycle, lineage claims and a retirement event.
- **high** `Review related draft: draft-nandakumar-wimse-delegator-bound-chains-01`: Open review points on the cycle-detection comparison key, the source of expected context, and a linkability caveat in Section 12.
- **high** `Review related draft: draft-thaha-wimse-agent-evidence-binding-04`: The authors agreed to four changes for -05, including covering AEE-Caller-Ref in the request signature.
- **low** `Diff active WG draft: draft-ietf-wimse-aims-01`: Only a minor cross-reference in Section 11 was agreed in discussion; no text has changed.
- **low** `Review related draft: draft-das-wimse-cap-lifecycle-00`: Mostly a survey pointing to other drafts; only the migration proposal is claimed as new, and it is based on a pending patent application.
- **low** `Review related draft: draft-das-wimse-fanout-00`: Fan-out budget is a useful idea, but the draft is mostly design guidance and is based on a pending patent application.
- **low** `Review related draft: draft-seymour-wimse-connected-flight-09`: It was cited in the WAG thread as a design that caps each hop with a frozen action and a consumption record, but only by its own author.

<!-- triage:end -->
