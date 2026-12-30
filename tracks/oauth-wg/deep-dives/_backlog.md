# OAuth WG Backlog (2026-12-30)

- generated_at_utc: `2026-12-30T06:35:04+00:00`

- [x] `draft-ietf-oauth-transaction-tokens` score=88 updated=2026-08-21T11:57:16Z
- [x] `draft-ietf-oauth-status-list` score=83 updated=2026-12-24T02:11:25Z
- [x] `draft-ietf-oauth-sd-jwt-vc` score=73 updated=2026-12-21T18:11:00Z
- [x] `draft-ietf-oauth-actor-profile` score=66 updated=2026-12-18T22:41:14Z
- [x] `draft-ietf-oauth-v2-1` score=66 updated=2026-12-11T21:54:38Z
- [ ] `draft-ietf-oauth-rfc8725bis` score=65 updated=2026-11-23T21:38:46Z
- [x] `draft-ietf-oauth-client-id-metadata-document` score=65 updated=2026-11-02T22:02:56Z
- [x] `draft-ietf-oauth-first-party-apps` score=60 updated=2026-08-26T14:40:16Z
- [x] `draft-ietf-oauth-delegate-sd-jwt` score=58 updated=2026-10-30T12:38:29Z
- [x] `draft-ietf-oauth-identity-assertion-authz-grant` score=51 updated=2026-10-31T00:32:39Z
- [ ] `draft-ietf-oauth-attestation-based-client-auth` score=50 updated=2026-10-18T17:33:02Z
- [x] `draft-ietf-oauth-as-metadata-dpop-required` score=42 updated=2026-12-18T17:36:39Z
- [ ] `draft-ietf-oauth-deferred-token-response` score=34 updated=2026-10-31T16:12:16Z
- [ ] `draft-ietf-oauth-spiffe-client-auth` score=20 updated=2026-11-02T17:35:55Z
- [ ] `draft-ietf-oauth-rar-metadata-remediation` score=20 updated=2026-08-23T20:29:29Z
- [ ] `draft-ietf-oauth-refresh-token-expiration` score=20 updated=2026-07-06T17:53:06Z
- [ ] `draft-ietf-oauth-security-topics-update` score=20 updated=2026-07-06T06:41:36Z

<!-- triage:start -->
## Triage

Moved by this week's material. candidates.json and the site list raised candidates first and lowered ones last.

- **high** `draft-ietf-oauth-actor-profile`: An open question on whether CIMD clients count as registered for act.iss, with a proposed clarifying sentence.
- **high** `draft-ietf-oauth-client-id-metadata-document`: PR #139 proposes a behavioral change to discovery rules and an actor-profile thread depends on how CIMD clients are treated.
- **high** `draft-ietf-oauth-delegate-sd-jwt`: An open PR (#23) proposes a new `del` claim that separates the delegation key from `cnf`, so the draft's key-binding model may change.
- **high** `draft-ietf-oauth-transaction-tokens`: Issue #381 (shepherd feedback on the error code for a repeated txn value) drew 6 comments, and the txn-challenge thread cites its §4.2.2 uniqueness requirement.
- **high** `draft-ietf-oauth-v2-1`: New issue #310 says S256 is no longer mandatory to implement after `plain` was removed, and #295 got a comment.

<!-- triage:end -->
