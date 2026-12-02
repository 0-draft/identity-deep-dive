# Spec Notes

## References

Normative references listed in the draft (Section 7):

- RFC 6749, The OAuth 2.0 Authorization Framework
- RFC 8693, OAuth 2.0 Token Exchange
- RFC 7521, Assertion Framework for OAuth 2.0 Client Authentication and Authorization Grants
- RFC 7523, JSON Web Token (JWT) Profile for OAuth 2.0 Client Authentication and Authorization Grants
- RFC 8707, Resource Indicators for OAuth 2.0
- RFC 8414, OAuth 2.0 Authorization Server Metadata
- RFC 9700, Best Current Practice for OAuth 2.0 Security
- RFC 9728, OAuth 2.0 Protected Resource Metadata
- RFC 2119 and RFC 8174 (BCP 14)

The draft lists no informative references. The mailing-list message proposes adding RFC 8725 (Section 3.11, explicit typing) as an informative reference.

## Key Changes

Revision -17, dated 19 July 2026, compared with -16:

- The Document History lists formatting changes to use backticks consistently, example consistency updates, and `<sourcecode>` instead of `<artwork>` for HTTP and JSON examples.
- Examples use concrete values: an ES256 JWT authorization grant (Figure 3), a new example JWK for the authorization server in domain A (Figure 4), the same grant in the assertion request (Figure 5) and an opaque access token in the response (Figure 6).
- Figures are renumbered (Figure 4 onward shift by one) and "[RFC 8693]" and "[RFC 7523]" lose the space in diagrams.
- The expiry date moves from 28 December 2026 to 20 January 2027.
- The diff shows no change to a normative requirement.

## Impact Analysis

- Upstream: depends on RFC 8693 (token exchange in domain A), RFC 7523 (assertion grant in domain B), RFC 8707 and RFC 8414 for resource and issuer handling, RFC 9728 for discovery, and RFC 9700 for client authentication and sender constraining. Section 5.4 cites Section 4.1 of RFC 7521 for the refresh token guidance.
- Downstream: the draft registers `identity_chaining_requested_token_types_supported` in the "OAuth Authorization Server Metadata" registry (Section 3, Section 4.1.1). The mailing-list message names draft-ietf-oauth-identity-assertion-authz-grant as a profile that already uses `typ` `oauth-id-jag+jwt`. The staged material does not describe that profile further.
- Compatibility: -17 changes no normative requirement. The reported concern is that Section 2.4.2 accepts either the token endpoint or the issuer as `aud`, so a deployment where domain A issues other JWTs with that audience may accept them as grants. A fix proposed in the message is non-normative text only.
