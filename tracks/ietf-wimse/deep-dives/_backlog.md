# Deep-Dive Candidate Queue

Generated at: 2026-12-15T13:58:49+00:00

| Rank | Score | Candidate | Evidence |
| --- | ---: | --- | --- |
| 1 | 10 | Investigate mailing-list trend: ai-agent | topic=ai-agent count=5 |
| 2 | 7 | Diff active WG draft: draft-ietf-wimse-aims-01 | draft-ietf-wimse-aims-01 (2026-11-02) |
| 3 | 7 | Diff active WG draft: draft-ietf-wimse-http-signature-09 | draft-ietf-wimse-http-signature-09 (2026-11-20) |
| 4 | 6 | Review related draft: draft-asor-wimse-agent-delegation-chain-04 | draft-asor-wimse-agent-delegation-chain-04 (2026-12-06) |
| 5 | 6 | Review related draft: draft-chandra-wimse-partition-tolerant-renewal-01 | draft-chandra-wimse-partition-tolerant-renewal-01 (2026-12-01) |
| 6 | 6 | Review related draft: draft-das-wimse-fanout-00 | draft-das-wimse-fanout-00 (2026-12-02) |
| 7 | 6 | Review related draft: draft-ezell-wimse-delegation-interop-profile-00 | draft-ezell-wimse-delegation-interop-profile-00 (2026-12-11) |
| 8 | 6 | Review related draft: draft-hulea-wimse-agent-mandate-01 | draft-hulea-wimse-agent-mandate-01 (2026-11-01) |
| 9 | 6 | Review related draft: draft-lee-wimse-local-tool-call-proof-02 | draft-lee-wimse-local-tool-call-proof-02 (2026-12-14) |
| 10 | 6 | Review related draft: draft-miao-wimse-http-signature-test-vectors-02 | draft-miao-wimse-http-signature-test-vectors-02 (2026-12-10) |
| 11 | 6 | Review related draft: draft-mishra-wimse-agent-instance-lifecycle-00 | draft-mishra-wimse-agent-instance-lifecycle-00 (2026-12-08) |
| 12 | 6 | Review related draft: draft-munoz-wimse-authorization-evidence-02 | draft-munoz-wimse-authorization-evidence-02 (2026-11-20) |
| 13 | 6 | Review related draft: draft-nandakumar-wimse-delegator-bound-chains-01 | draft-nandakumar-wimse-delegator-bound-chains-01 (2026-12-03) |
| 14 | 6 | Review related draft: draft-nandakumar-wimse-wpt-message-binding-01 | draft-nandakumar-wimse-wpt-message-binding-01 (2026-11-29) |
| 15 | 6 | Review related draft: draft-nennemann-wimse-ect-01 | draft-nennemann-wimse-ect-01 (2026-12-03) |
| 16 | 6 | Review related draft: draft-seymour-wimse-connected-flight-09 | draft-seymour-wimse-connected-flight-09 (2026-11-30) |
| 17 | 6 | Review related draft: draft-thaha-wimse-agent-evidence-binding-05 | draft-thaha-wimse-agent-evidence-binding-05 (2026-12-13) |
| 18 | 6 | Review related draft: draft-uppalapati-wimse-pq-agent-identity-02 | draft-uppalapati-wimse-pq-agent-identity-02 (2026-11-24) |
| 19 | 6 | Review related draft: draft-urien-wimse-hnbai-00 | draft-urien-wimse-hnbai-00 (2026-12-04) |
| 20 | 5 | Diff active WG draft: draft-ietf-wimse-arch-09 | draft-ietf-wimse-arch-09 (2026-11-16) |
| 21 | 5 | Diff active WG draft: draft-ietf-wimse-workload-identity-practices-09 | draft-ietf-wimse-workload-identity-practices-09 (2026-11-23) |
| 22 | 4 | Review related draft: draft-das-wimse-cap-lifecycle-00 | draft-das-wimse-cap-lifecycle-00 (2026-12-02) |
| 23 | 4 | Review related draft: draft-heigh-wimse-workload-identity-metadata-01 | draft-heigh-wimse-workload-identity-metadata-01 (2026-12-14) |

<!-- triage:start -->
## Triage

Moved by this week's material. candidates.json and the site list raised candidates first and lowered ones last.

- **high** `Diff active WG draft: draft-ietf-wimse-aims-01`: Two threads ask about changes to AIMS section 11 and 10.9 for audit verification state and local stdio tools.
- **high** `Diff active WG draft: draft-ietf-wimse-arch-09`: The chairs opened a WGLC running until 2027-01-11, and a new pull request was opened on the arch repository.
- **high** `Diff active WG draft: draft-ietf-wimse-workload-creds-03`: The Ed25519 vs EdDSA mail shows an interop run failing because creds-03 sets no rule on fully-specified names.
- **high** `Diff active WG draft: draft-ietf-wimse-workload-identity-practices-09`: An IESG Discuss was entered questioning scope and the mix of recommendations in the practices sections.
- **high** `Review related draft: draft-asor-wimse-agent-delegation-chain-04`: Received four detailed comments on sponsorship-scoped bounds, revocation of outside state, rollback detection and chain selection.
- **high** `Review related draft: draft-ezell-wimse-delegation-interop-profile-00`: Active implementer review on replay state, header size and 503 semantics, with a -01 repository and a new co-author.
- **high** `Review related draft: draft-heigh-wimse-workload-identity-metadata-01`: -01 renames the claim to attributes_uri, fixes values as string arrays and removes the associated-principal text.
- **high** `Review related draft: draft-lee-wimse-local-tool-call-proof-02`: -02 adds target binding, proof reference plus attempt linking and direct verification, and is cited in several list threads.
- **high** `Review related draft: draft-miao-wimse-http-signature-test-vectors-02`: -02 adds observation O-4 on whether expires is inclusive and asks the WG to settle it.
- **high** `Review related draft: draft-mishra-wimse-agent-instance-lifecycle-00`: New this run and full text read: it covers identifier lifecycle, lineage claims and a retirement event.
- **high** `Review related draft: draft-nandakumar-wimse-delegator-bound-chains-01`: The thread proposes concrete text on the cycle-detection comparison key and on dlg_id linkability.
- **high** `Review related draft: draft-thaha-wimse-agent-evidence-binding-04`: First covered-form cases posted, and the text lacks a requirement to cover AEE-Caller-Ref in the signature.
- **high** `Review related draft: draft-thaha-wimse-agent-evidence-binding-05`: -05 adds a MUST that signatures cover AEE-Caller-Ref members and ties cnf to proof of possession.
- **low** `Review related draft: draft-nandakumar-wimse-wpt-message-binding-01`: Only cited as a comparison in draft-lee-wimse-local-tool-call-proof-02, with no change to the draft itself.

<!-- triage:end -->
