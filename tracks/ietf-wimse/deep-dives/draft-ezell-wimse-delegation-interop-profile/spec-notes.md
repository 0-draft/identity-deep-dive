# Spec Notes

## References

Normative references listed in Section 10.1:

- A2A Protocol Specification v1.0.0.
- `draft-asor-wimse-agent-delegation-chain-04`.
- MCP Specification, revision 2025-03-26.
- RFC 2119, RFC 8174, RFC 6750, RFC 8693, RFC 8785, RFC 9396, RFC 9449, RFC 9457.

Informative references listed in Section 10.2:

- `draft-gilda-audit-agent-audit-record-04`.
- `draft-hulea-wimse-agent-mandate-01`.
- `draft-ietf-oauth-identity-chaining-17`.
- `draft-ietf-oauth-status-list-21`.
- `draft-ietf-wimse-identifier-04`.

Section 10.1 lists the delegation chain draft as normative, and the draft's chain walk (Section 3.3) relies on its typed subsumption rules, `par_hash` and `cnf`. The status list draft is informative, yet Section 4.2 builds MUST-level rules on it.

## Key Changes

This is the first revision (-00), so there is no diff. The draft introduces:

- Separate trust stores for workload identity and Delegation Authority keys, and an out-of-band TDA policy table per issuer with keys, algorithms, scope ceiling, optional principal domain and depth ceiling (Sections 3.1, 3.2).
- A seven-item chain walk: signature and algorithm, `par_hash` in constant time, depth and `sub` invariance, typed attenuation with fail-closed handling of unknown constraints and aggregate limits, temporal monotonicity, DPoP proof for the leaf, leaf `aud` (Section 3.3).
- No transitive trust across domains. Federation uses explicit TDA entries or RFC 8693 exchange (Section 3.4).
- Fail-closed semantics with a 401/403 policy class and a 503 availability class, both using RFC 9457 (Section 4.1).
- Freshness tiers: `max_status_age`, full-chain status checks, and a synchronous check or short-lived single-use leaf for high-impact operations (Section 4.2).
- MCP binding: ES256 mandatory for DPoP, `WWW-Authenticate: DPoP algs`, key continuity through `cnf.jkt`, and the `WIMSE-Delegation-Chain`, `WIMSE-Chain-Id` and `WIMSE-Invocation-Id` headers (Section 5.1).
- A2A binding: Agent Card `securitySchemes`, the extension URI `urn:ietf:params:wimse:a2a:delegation:v1`, the `A2A-Version: 1.0` header, chain in `Message.metadata`, and no credential collapse (Section 5.2).
- PROVISIONAL provenance: `chain_id` derived from a length-framed SHA-256, a per-request `invocation_id`, and paired `gate_decision` and `execution_outcome` records signed as JWS over JCS with `prev_record_hash` chaining and external anchoring (Section 6).
- A closed set of `reason_code` values in a 12-case negative matrix, where each case requires zero downstream calls, the expected HTTP class and a deny record (Section 7, Table 1).

Items raised on the mailing list that are not in -00: a separate DPoP proof cache and leaf `jti` state machine with an UNSEEN to IN_FLIGHT to COMMITTED path, an ABORTED state, a `receiver_observation` evidence schema, and boundary values for `max_status_age` in Section 4.2 (299, 300 and 301 seconds). They come from replies by the author and reviewers, not from the draft text.

The -01 working copy in the author's repository (`draft/draft-ezell-wimse-delegation-interop-profile.-01.md`, last commit on 14 December 2026, not submitted to Datatracker) already has the ABORTED state, NEG-10a to NEG-10c, an inclusive `[0, max_status_age]` cache age with 299 and 300 seconds eligible and 301 seconds stale, a multi-path receiver observation rule and Mikhail Sergeev as co-author. It has no UNSEEN state, no separate DPoP proof cache and no `receiver_observation` schema.

## Impact Analysis

- Upstream: The profile depends on the delegation chain draft for claim names and subsumption rules, on RFC 9396 and RFC 9449 for the grant and proof formats, and on the status list draft for revocation. Changes to those drafts, for example to `par_hash` input or `max_subtree`, change what the gate must verify. It also depends on A2A v1.0.0 and MCP 2025-03-26 as fixed versions.
- Downstream: Gate and gateway implementers, MCP and A2A server authors, and auditors that read the paired records would be affected. Clients must send DPoP-bound tokens and extra headers. Bearer-only MCP clients fail closed (Section 5.1).
- Compatibility: Only HTTP transports are covered. MCP stdio, A2A gRPC and mTLS-based `cnf` binding are out of scope. The draft proposes paired audit records while `draft-gilda-audit-agent-audit-record` uses a single combined record, and Section 6 states that the delta is not yet documented. Section 9 makes no IANA request but says the `reason_code` values are intended for a registry if one is created. The -01 working copy already changes replay state, error handling and the NEG numbering, so -00 behaviour should not be treated as settled.
