# Interop Checklist

- [ ] A verifier checks `typ` before it acts on a token, and rejects an `aa-person+jwt` where an auth token is required (Sections 7.1.4, 13.11).
- [ ] The key in the token's `cnf.jwk` is the key that signed the request. A resource token is checked through `agent_jkt` instead (Sections 6.7.2, 9.4.3).
- [ ] The signature covers `@method`, `@authority`, `@path` and `signature-key`, and `@query` when the target has a query. A missing component returns `invalid_input` with `required_input` (Sections 11.3.3, 11.3.4).
- [ ] On PS, AS, authorization and revocation endpoints a request with a body also covers `content-digest` and `content-type` (Section 11.3.3).
- [ ] A `created` value older than the window (60 seconds by default) returns `invalid_signature`, and one too far ahead returns `clock_skew` (Section 11.3.4).
- [ ] `Ed25519` is supported (MUST), and `ES256` SHOULD be. A key with no `alg`, or with `EdDSA`, is rejected with `unsupported_algorithm` (Sections 11.3.1, 11.3.4).
- [ ] A JWKS that contains a key of an unknown type still works, as long as the key named by `kid` is usable (Section 11.4).
- [ ] The resource checks that a person token's `aud` is its own identifier, and keys its records on `(iss, sub)`. For an auth token it uses `(ps, sub)`, never the AS's `iss` (Sections 7.1.4, 9.4.3).
- [ ] The PS checks that `presented_token` has the `jti` named by `presented_jti`, and that `sub`, `tenant` and `mission_s256` match the resource token exactly. A dropped `mission_s256` is rejected (Section 6.7.2).
- [ ] The agent handles `requirement=auth-token` as both a `401` and a `202`, and repeating the same auth token on the pending URL does not run the operation twice (Section 6.5.1).
- [ ] An `AAuth-Access` session token is refused without a valid agent signature that covers `authorization` (Section 6.3).
- [ ] An auth token does not outlive the agent token or the `presented_token` it was obtained with (Section 9.4.1).
- [ ] An auth token's scope is not broader than the scope in the resource token. In the four-party mode the PS checks this before it passes the token on (Sections 9.1.3, 11.10).
- [ ] A token request signed by a sub-agent is refused with `denied`. The parent has to make it, with `subagent_token` (Section 10.2).
- [ ] A revoked token in `Signature-Key` returns `401` with `revoked_jwt`, not a generic failure (Section 11.12.5).
- [ ] Server identifiers are compared as exact strings, and one with a port, a path or a trailing slash is rejected (Section 11.1.1).
