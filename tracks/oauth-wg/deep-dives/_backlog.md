# OAuth WG Backlog (2026-12-16)

- generated_at_utc: `2026-12-16T21:07:12+00:00`

- [x] `draft-ietf-oauth-status-list` score=110 updated=2026-12-15T18:07:17Z
- [x] `draft-ietf-oauth-identity-chaining` score=90 updated=2026-12-15T16:14:59Z
- [x] `draft-ietf-oauth-transaction-tokens` score=88 updated=2026-08-21T11:57:16Z
- [x] `draft-ietf-oauth-sd-jwt-vc` score=83 updated=2026-12-11T05:59:44Z
- [x] `draft-ietf-oauth-v2-1` score=76 updated=2026-12-11T21:54:38Z
- [ ] `draft-ietf-oauth-rfc8725bis` score=73 updated=2026-11-23T21:38:46Z
- [x] `draft-ietf-oauth-client-id-metadata-document` score=63 updated=2026-11-02T22:02:56Z
- [x] `draft-ietf-oauth-delegate-sd-jwt` score=58 updated=2026-10-30T12:38:29Z
- [ ] `draft-ietf-oauth-attestation-based-client-auth` score=50 updated=2026-10-18T17:33:02Z
- [x] `draft-ietf-oauth-first-party-apps` score=50 updated=2026-08-26T14:40:16Z
- [x] `draft-ietf-oauth-identity-assertion-authz-grant` score=47 updated=2026-10-31T00:32:39Z
- [ ] `draft-ietf-oauth-deferred-token-response` score=28 updated=2026-10-31T16:12:16Z
- [ ] `draft-ietf-oauth-spiffe-client-auth` score=20 updated=2026-11-02T17:35:55Z
- [ ] `draft-ietf-oauth-rar-metadata-remediation` score=20 updated=2026-08-23T20:29:29Z
- [ ] `draft-ietf-oauth-refresh-token-expiration` score=20 updated=2026-07-06T17:53:06Z
- [ ] `draft-ietf-oauth-security-topics-update` score=20 updated=2026-07-06T06:41:36Z

<!-- triage:start -->
## Triage

Moved by this week's material. candidates.json and the site list raised candidates first and lowered ones last.

- **high** `draft-ietf-oauth-delegate-sd-jwt`: New negative vectors find four cases against -00 and one is decided in the attacker's favour (disclosure superset).
- **high** `draft-ietf-oauth-rar-metadata-remediation`: A live proposal to make type metadata objects extensible with a new registry drew an objection from Justin Richer.
- **high** `draft-ietf-oauth-status-list`: Active list debate on multi-index status and a separate claim, with design constraints from -21.
- **high** `draft-ietf-oauth-v2-1`: An HTTP review produced six PRs, including new MUST-level text on redirects, Secure cookies and unknown auth-params.
- **low** `draft-ietf-oauth-rfc8725bis`: The sub-only identity note was deferred until after the RFC Editor queue, so the draft itself is unchanged.
- **low** `draft-ietf-oauth-transaction-tokens`: Only three editorial PRs landed (privacy references, an unused RFC 9651 reference, wording fixes).

<!-- triage:end -->
