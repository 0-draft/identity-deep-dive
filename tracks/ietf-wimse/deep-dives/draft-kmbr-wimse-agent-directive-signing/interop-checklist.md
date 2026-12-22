# Interop Checklist

- [ ] The implementation supports CMS SignedData with a detached signature, `eContentType` `id-data` and `signedAttrs` present (MUST). Support for a JWT in JWS Compact Serialization is a SHOULD, so a JWT-only implementation does not conform (Section 4.1).
- [ ] A JWT has the `typ` Header Parameter `agent-directive+jwt`, and a verifier rejects one without it (Section 4.3).
- [ ] The Directive Digest is computed over the exact bytes of the directive with no normalization, and a one-byte change, a changed line ending, a different Unicode normalization form or a missing trailing newline each cause rejection (Section 4.2).
- [ ] The JWT `dir_hash` claim is an object with `alg` (an RFC 6920 hash name such as `sha-256`) and a base64url `value`, and the CMS form uses `message-digest` with the SignerInfo `digestAlgorithm` (Section 4.3).
- [ ] The digest is checked against the directive bytes actually handed to the LLM, not against an earlier copy (Sections 3.2, 6.1).
- [ ] The signature algorithm is on the verifier's allow-list, ES384 is accepted, `none` is refused, and RS256 and PS256 are accepted only where configured (Sections 5.1, 9.6).
- [ ] The signer certificate carries the `id-kp-codeSigning` EKU and chains to a configured trust anchor, and a certificate without the EKU is rejected (Sections 5.2, 6.1).
- [ ] For JWT, `iss` matches the signer certificate identity (subject DN or SAN URI), and a mismatch is rejected (Section 4.3).
- [ ] The audience is present and matches the verifier's own identifier or a permitted wildcard pattern, and a missing audience is rejected. Where practicable, both a single value and an array are accepted (SHOULD) (Section 4.3).
- [ ] Freshness is checked: `exp` in the past is rejected, and with a configured window a missing `iat` or `now - iat` over the window is rejected (Section 6.1, step 4).
- [ ] For CMS, the equivalent attributes (`signing-time`, `id-aa-signatureExpiration`, `id-aa-directiveAudience`) are mapped to the same checks, and the behaviour is the same as for JWT (Sections 4.3, 4.4, 6.1).
- [ ] Revocation is checked by CRL or OCSP, or a short-lived certificate is accepted by policy, and the chosen behaviour is documented (Section 6.1, step 6).
- [ ] If replay detection is configured, a repeated `jti` (or CMS replay identifier) within the window is rejected, and the record covers the freshness window plus a margin (Sections 4.4, 6.1).
- [ ] The media type in `dir_hash` or the CMS `content-hints` attribute is present when several content types are handled, and it is checked against how the agent will interpret the bytes (Sections 4.2, 4.3).
- [ ] A failed directive is not passed to the LLM in any form, is not repaired by re-canonicalizing, and the failure is logged with reason, signer, replay identifier and digest where available (Section 6.2).
- [ ] Directive verification happens before the agent's credential provisioning and before Mission-to-authorization translation (Section 8.1).
- [ ] Multi-signature policy is tested with each signature in its own CMS or JWT structure, and with a missing signer in the required set (Section 7).
- [ ] Out-of-scope inputs (chat turns, tool results, LLM output) are not treated as verified because the system prompt was (Sections 1.2, 9.2).
