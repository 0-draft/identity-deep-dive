# Spec Notes

## References

Normative references as listed in Section 17.1:

- RFC 2119, RFC 8174 (BCP 14 key words), RFC 3986 (URI), RFC 8446 (TLS 1.3)
- RFC 6749 (OAuth 2.0), RFC 7519 (JWT), RFC 7515 (JWS), RFC 7523 (JWT client authentication), RFC 7662 (Token Introspection)
- RFC 8693 (Token Exchange), RFC 8417 (Security Event Token, for `txn`), RFC 8705 (mutual TLS)
- RFC 9068, RFC 9110 (HTTP Semantics), RFC 9111 (HTTP Caching), RFC 9651 (Structured Field Values)
- draft-ietf-oauth-identity-chaining-17
- IANA registries: HTTP Field Names, OAuth Parameters, Media Types
- OpenID Connect Core 1.0 (used for key rotation practice in Section 13.11)

Informative references as listed in Section 17.2:

- RFC 8176 (Authentication Method Reference Values)
- SPIFFE
- draft-ietf-wimse-arch-08, draft-ietf-wimse-mutual-tls-02, draft-ietf-wimse-http-signature-05, draft-ietf-wimse-wpt-01

RFC 9068, RFC 9111 and RFC 9651 are not cited in the body of -11. Each appears only in its Section 17.1 entry.

## Key Changes

Revision 10 to revision 11 (diff of the two archived texts):

- The date changes from 29 July 2026 to 30 July 2026, and the expiry from 30 January 2027 to 31 January 2027.
- The revision number and the table of contents are updated.
- In the document history, the second of two "Since Draft 08" headings becomes "Since Draft 09", and a "Since Draft 10" entry is added: "Fixed typo in document history".

There is no normative change.

What the draft defines overall:

- The `txntoken+jwt` header type and the body claims `txn`, `sub`, `scope`, `req_wl`, `tctx` and `rctx` alongside `iat`, `aud`, `exp` and an optional `iss` (Sections 9.1, 9.2).
- A profile of RFC 8693 with the token type URNs `txn_token`, `self_signed` and `unsigned_json`, and the parameters `request_context` and `request_details` (Sections 11.1, 11.2).
- The `Txn-Token` HTTP header (Section 12.1).
- IANA registrations for the three URNs, the claims `tctx` and `rctx`, the media type and the header (Section 16).

## Impact Analysis

- Upstream: Depends on RFC 8693 token exchange, JWT and JWS, and OAuth client authentication such as mutual TLS or JWT-based authentication (Sections 11, 11.5). It refers to WIMSE drafts for workload authentication and to draft-ietf-oauth-identity-chaining for crossing Trust Domains (Sections 11.5, 14).
- Downstream: Gateways, token services and internal workloads must implement the request profile, the `txntoken+jwt` format, the `Txn-Token` header and the validation rules (Sections 11, 12). Services must stop using `Authorization` for these tokens (Section 12).
- Compatibility: Revision 11 changes nothing on the wire compared with revision 10. Earlier revisions changed the status of `iss`, `tctx`, `rctx` and the extra request parameters (revision 09), and renamed `purp` to `scope` (revision 07) and `azd` to `tctx` (revision 04). Implementations built on drafts before 09 should be checked against these changes.
