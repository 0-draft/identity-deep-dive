# Spec Notes

## References

Main normative references (Section 17.1):

- OpenID Signature Keys 1.0: the `Signature-Key` header, key discovery and the signature error codes.
- RFC 9421 (HTTP Message Signatures) and RFC 9530 (`Content-Digest`): how requests are signed.
- RFC 7519 (JWT), RFC 7515 (JWS), RFC 7517 (JWK), RFC 7638 (JWK Thumbprint) and RFC 7800 (`cnf`): the token format and key binding.
- RFC 9864 and RFC 9964: fully-specified algorithm identifiers, and the ML-DSA identifiers.
- OpenID Connect Core 1.0: identity scopes, claims and request hints.
- RFC 9457 (problem details) and RFC 9651 (structured fields): error bodies and the `AAuth-Requirement` header.

Informative references and companion specifications (Sections 1.5, 17.2):

- AAuth R3 (vocabulary-based authorization), AAuth Budgets, AAuth Events, AAuth Supervision and AAuth Bootstrap.
- OpenID Federation Well-Known Binding 1.0 and OpenID Connect Enterprise Extensions 1.0.
- RFC 9449 (DPoP) and RFC 9635 (GNAP), compared in Appendix C.

## Key Changes

What draft 00 defines:

- Four JWT types, told apart by `typ`: `aa-agent+jwt`, `aa-person+jwt`, `aa-resource+jwt` and `aa-auth+jwt` (Section 15.5).
- Token lifetimes: an agent token SHOULD NOT exceed 24 hours, a person token and an auth token MUST NOT exceed 1 hour, and a resource token SHOULD NOT exceed 5 minutes (Sections 5.3.1, 6.7.1, 7.1.2, 9.4.1).
- Three HTTP headers: `AAuth-Requirement`, `AAuth-Access` and `AAuth-Capabilities` (Section 15.1).
- Seven requirement values: `agent-token`, `person-token`, `auth-token`, `interaction`, `approval`, `clarification` and `claims` (Section 11.6.2).
- Two REQUIRED person server endpoints, `person_token_endpoint` and `auth_token_endpoint`. The interaction, permission, audit and mission endpoints are OPTIONAL (Section 7).
- Optional missions: a description the person approves, identified by a SHA-256 hash that is carried in tokens as `mission_s256` (Section 8).
- Call chaining and one level of sub-agents (Section 10).
- Token revocation keyed by `(iss, jti)`, with a cascade to downstream servers (Section 11.12).

Proposed and not merged on 23 December 2026: #23 (signature algorithms), #24 (grease keys), #32 (accounts), #36 (link relation wording). #26, on content an automated Supervisor reads, was closed by its author on the day it was opened.

## Impact Analysis

- Upstream: a change in OpenID Signature Keys changes this protocol directly, since it defines the signing header and its errors. The draft tightens it in places: agents MUST use the `jwt` scheme, and every signature failure is a `401` (Sections 11.3.2, 11.3.4).
- Downstream: agents need a key, an agent provider and an HTTP signature library. Resources can stop at verifying signatures, or go on to person tokens, resource tokens and an access server (Section 12.3). Person servers carry most of the work: consent, directed identifiers, missions and revocation records.
- Compatibility: resources can keep an existing OAuth deployment behind `AAuth-Access` (Section 12.1). No document carries a version or schema identifier (Section 11.7), which issue #33 raises, so two implementations on different drafts have no defined way to notice.
