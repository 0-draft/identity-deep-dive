# Spec Notes

## References

Normative references listed in the draft (Section 12.1): FIPS 204, RFC 2119, RFC 2634, RFC 3161, RFC 3629, RFC 5280, RFC 5652, RFC 5912, RFC 6211, RFC 6920, RFC 6960, RFC 7515, RFC 7518, RFC 7519, RFC 8174, RFC 8417, RFC 8725, RFC 8933, RFC 9864, RFC 9881, RFC 9882, RFC 9964 and UAX #15.

Informative references listed in the draft (Section 12.2): Apple CMSSignedAttributes, FIPS 140-3, `draft-housley-lamps-rfc3161-update-03`, `draft-mcguinness-oauth-mission-02`, `draft-ietf-wimse-aims-01`, `draft-ietf-wimse-arch-09`, `draft-ietf-wimse-http-signature-09`, `draft-ietf-wimse-identifier-04`, `draft-ietf-wimse-workload-creds-03`, the Keyfactor white paper, MCP, "The Mission Shaping Problem", RFC 4108, RFC 5485, RFC 9421, RFC 9995 and the OpenID Shared Signals Framework 1.0.

## Key Changes

This is revision 00, so there is no earlier revision. The draft introduces:

- A Signed Directive model with two envelopes: CMS SignedData (detached signature, `eContentType` `id-data`, `signedAttrs` present, mandatory to implement) and a JWT in JWS Compact Serialization (SHOULD implement) (Section 4.1).
- Byte-exact verification of the directive with no normalization at verification time, and a Directive Digest carried as the CMS `message-digest` attribute or the JWT `dir_hash` claim (Section 4.2, 4.3).
- Required or conditionally required attributes: signer identity, algorithm, digest, audience, issued time, content type and JWT `typ` `agent-directive+jwt`. Optional ones: replay identifier, expiration, subject, X.509 chain or thumbprint, and correlation identifier (`txn`) (Sections 4.3, 4.4).
- Algorithm requirements: ES384 mandatory, ML-DSA recommended (ML-DSA-65 at least), RSA discouraged, SHA-256 supported for the digest, and refusal of `none`, unlisted algorithms and non-conforming polymorphic algorithms (Section 5.1).
- Signer binding to an X.509 certificate with the `id-kp-codeSigning` EKU, and a recommended centralized signing service with HSM-held keys (Sections 5.2, 5.3).
- A six-step verification procedure, an optional replay check, strict failure handling and illustrative freshness guidance (Sections 6.1 to 6.3).
- Multi-signature profiles, with a recommendation to require multiple approvers at the signing service instead of multiple signatures (Section 7).
- IANA requests: the `dir_hash` JWT claim, the `application/agent-directive+jwt` media type, two S/MIME attribute identifiers (`id-aa-directiveAudience`, `id-aa-signatureExpiration`) and a module identifier (Section 11, Appendix C).

## Impact Analysis

- Upstream: Depends on CMS, JWS and JWT, X.509 PKI (RFC 5280) including the code-signing EKU, ML-DSA specifications (RFC 9881, RFC 9882, RFC 9964), RFC 9864 for algorithm protection in JWS, and WIMSE identifiers and credentials (`draft-ietf-wimse-identifier`, `draft-ietf-wimse-workload-creds`). It cites AIMS section numbers as of version -01 and says they may change (Section 8.1).
- Downstream: Agent runtimes would need a directive verifier before the LLM invocation point, and signing services would need to issue directive signatures with approval workflows. Audit logs would need to record verified directives as posture assessment records, with the replay identifier or digest as the correlation identifier (Sections 3.2, 5.3, 8.1). The draft gives no information about adoption by implementations beyond the reference implementations credited in the Acknowledgments.
- Compatibility: The draft adds new CMS attributes, a new JWT claim and a new media type, all pending IANA assignment (Section 11). Byte-exact handling means any tool on the transport path that rewrites bytes breaks verification (Section 4.2). HTTP Message Signatures and the WIMSE HTTP signature profile may be layered on the transport but do not substitute for directive signatures (Section 4.1).
