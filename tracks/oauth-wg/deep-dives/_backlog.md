# OAuth WG Backlog (2026-12-09)

- generated_at_utc: `2026-12-09T11:29:30+00:00`

- [x] `draft-ietf-oauth-sd-jwt-vc` score=113 updated=2026-12-02T20:16:11Z
- [ ] `draft-ietf-oauth-status-list` score=103 updated=2026-12-03T00:16:16Z
- [x] `draft-ietf-oauth-identity-chaining` score=83 updated=2026-12-03T22:12:27Z
- [ ] `draft-ietf-oauth-rfc8725bis` score=73 updated=2026-11-23T21:38:46Z
- [x] `draft-ietf-oauth-v2-1` score=58 updated=2026-10-31T04:16:32Z
- [x] `draft-ietf-oauth-delegate-sd-jwt` score=58 updated=2026-10-30T12:38:29Z
- [ ] `draft-ietf-oauth-transaction-tokens` score=52 updated=2026-08-21T11:57:16Z
- [x] `draft-ietf-oauth-client-id-metadata-document` score=51 updated=2026-11-02T22:02:56Z
- [ ] `draft-ietf-oauth-attestation-based-client-auth` score=50 updated=2026-10-18T17:33:02Z
- [x] `draft-ietf-oauth-first-party-apps` score=50 updated=2026-08-26T14:40:16Z
- [x] `draft-ietf-oauth-identity-assertion-authz-grant` score=35 updated=2026-10-31T00:32:39Z
- [ ] `draft-ietf-oauth-deferred-token-response` score=28 updated=2026-10-31T16:12:16Z
- [ ] `draft-ietf-oauth-spiffe-client-auth` score=20 updated=2026-11-02T17:35:55Z
- [ ] `draft-ietf-oauth-rar-metadata-remediation` score=20 updated=2026-08-23T20:29:29Z
- [ ] `draft-ietf-oauth-refresh-token-expiration` score=20 updated=2026-07-06T17:53:06Z
- [ ] `draft-ietf-oauth-security-topics-update` score=20 updated=2026-07-06T06:41:36Z

<!-- triage:start -->
## Triage

Moved by this week's material. candidates.json and the site list raised candidates first and lowered ones last.

- **high** `draft-ietf-oauth-delegate-sd-jwt`: First review of -00 raises attenuation, status-failure and aggregate-limit questions that may drive early revisions.
- **high** `draft-ietf-oauth-identity-chaining`: Awaiting final approval, and a tested case shows aud alone does not separate grants from access tokens, with suggested text.
- **high** `draft-ietf-oauth-sd-jwt-vc`: The IESG approved -28 as Proposed Standard.
- **high** `draft-ietf-oauth-status-list`: A thread on carrying several indexes in the status claim, with objections on linkability and one-status-per-token, has just started.
- **high** `draft-ietf-oauth-transaction-tokens`: Interop testing lists five concrete gaps in the draft: mandatory algorithm, aud arrays, typ, blank scope and future iat.
- **low** `draft-ietf-oauth-rfc8725bis`: The sub-only identity note was deferred until after the RFC Editor queue, so the draft itself is unchanged.

<!-- triage:end -->
