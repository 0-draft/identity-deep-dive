# Spec Notes

## References

The staged material lists no normative or informative references. It names these related documents:

- OpenID Signature Keys: the README says the protocol builds on it for HTTP Message Signatures and key discovery.
- draft-hardt-oauth-aauth-protocol-11: the IETF draft the specification was contributed from.
- The published draft at <https://openid.net/specs/aauth-protocol-1_0.html> and the editors' draft at <https://openid.github.io/aauth-protocol/main.html>.

The reference list of the specification itself is not in the staged material.

## Key Changes

The repository holds the AAuth Protocol 1.0 specification. The material shows no revision diff. Recent pull requests by title:

- #22 AAuth Protocol 1.0 – draft 00 (merged).
- #19 Incorporate resolved issues from dickhardt/AAuth (merged).
- #26 Agent-asserted content read by an automated Supervisor (closed).
- #24 Grease members in a JWKS (open).
- #36 Simplify aauth-resource link relation description (open).
- #32 Authorize an agent for an account; accounts at the authorization endpoint (open).
- #23 ML-DSA-65 for server keys, RS256 for agent keys (open).

## Impact Analysis

- Upstream: OpenID Signature Keys and HTTP Message Signatures, per the README. The earlier IETF draft draft-hardt-oauth-aauth-protocol-11 is the origin.
- Downstream: agent clients and resource servers that would adopt one of the five access modes. The material names no implementations.
- Compatibility: not shown. Pull requests #23 and #24 may affect algorithm and key-set handling, and the effect on compatibility with draft-hardt-oauth-aauth-protocol-11 needs to be checked in the specification text.
