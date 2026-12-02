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

The draft lists no informative references. Up to -13 the explicit typing text in Section 4.2 (Media Types) cited RFC 8725, RFC 2046 and RFC 6838 as normative references and IANA.media-types as an informative one (named IANA.MediaTypes before -06); -14 removed that subsection and all four references. The mailing-list message of 1 December 2026 proposes bringing RFC 8725 (Section 3.11, explicit typing) back as an informative reference.

## Key Changes

Revision -17, dated 19 July 2026, compared with -16:

- The Document History lists formatting changes to use backticks consistently, example consistency updates, and `<sourcecode>` instead of `<artwork>` for HTTP and JSON examples.
- Examples use concrete values: an ES256 JWT authorization grant whose header carries only `alg` and `kid` (carried in the Figure 3 token exchange response, replacing an HS256 example with `typ` `JWT`), a new example JWK for the authorization server in domain A (Figure 4), the same grant in the assertion request (Figure 5) and an opaque access token instead of a JWT in the response (Figure 6). The Figure 3 signature verifies against the Figure 4 key (checked here by verifying the ES256 signature over the grant's header and payload with the P-256 key in Figure 4).
- `aud`, `requested_cnf` and `cnf` lose their quotation marks in the prose.
- Figures are renumbered (Figure 4 onward shift by one) and "[RFC 8693]" and "[RFC 7523]" lose the space in diagrams.
- The expiry date moves from 28 December 2026 to 20 January 2027.
- No normative requirement changes: every sentence with a BCP 14 keyword reads the same in -16 and -17 once quotation marks and line breaks are ignored (checked here by joining the lines of the -16 and -17 plain-text drafts, removing quotation marks, splitting into sentences and comparing every sentence that contains an uppercase BCP 14 keyword; only the Document History differs).

## Impact Analysis

- Upstream: depends on RFC 8693 (token exchange in domain A), RFC 7523 (assertion grant in domain B), RFC 8707 and RFC 8414 for resource and issuer handling, RFC 9728 for discovery, and RFC 9700 for client authentication and sender constraining. Section 5.4 cites Section 4.1 of RFC 7521 for the refresh token guidance.
- Downstream: the draft registers `identity_chaining_requested_token_types_supported` in the "OAuth Authorization Server Metadata" registry (Section 3, Section 4.1). draft-ietf-oauth-identity-assertion-authz-grant (-06, 31 October 2026) profiles this draft (its Section 1) and requires `typ` `oauth-id-jag+jwt` on its grant (Section 3.1), as the mailing-list message says.
- Compatibility: -17 changes no normative requirement. The reported concern is that Section 2.4.2 accepts either the token endpoint or the issuer as `aud`, so a deployment where domain A issues other JWTs with that audience may accept them as grants. A fix proposed in the message is non-normative text only. RFC 10070 (November 2026) updates RFC 7523 but keeps both values for authorization grants: an authorization server "MAY be identified by either its issuer identifier or its token endpoint URL" (RFC 10070, Section 4).
