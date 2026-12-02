# Interop Checklist

- [ ] The JWT authorization grant returned by domain A has an `aud` claim that identifies the requested authorization server in domain B (Section 2.3.3).
- [ ] Domain B accepts `aud` equal to either its token endpoint URL or its issuer identifier, and rejects a grant with any other audience (Section 2.4.2).
- [ ] A token exchange request with neither `resource` nor `audience` is rejected, and a request naming an unknown or policy-forbidden target is denied as in Section 2.2.2 of RFC 8693 (Section 2.3.1, Section 2.3.2).
- [ ] The behavior when both `resource` and `audience` are sent is recorded for each implementation. Section 2.1 of RFC 8693 lets them indicate multiple targets together, and the draft does not say whether both must name the same authorization server in B (Section 2.3.1).
- [ ] Negative test: an access token issued by domain A with B's issuer as `aud` (for example through an audience mapper) is presented to B as a jwt-bearer assertion. Record whether B accepts it, for both `typ` `at+jwt` and `JWT`, as in the mailing-list report of 1 December 2026.
- [ ] Negative test: an access token from domain A without B's audience is rejected by B.
- [ ] Negative test: a grant whose `aud` lists both B and C is not accepted at C when only B was intended, and the recommendation to use a single audience is followed (Section 2.3.3).
- [ ] Domain B denies the request when the subject cannot be identified, and returns the error response described in Section 3.1 of RFC 7523 (Section 2.4.2).
- [ ] Subject identifier mapping, such as `johndoe@a.example` to `doe.john@b.example`, is done in exactly one agreed step, and both sides interpret transcribed claims the same way (Section 2.5).
- [ ] Domain B validates the signature with keys it has been configured to trust for domain A, or with the `jwks_uri` from A's metadata, and rejects other signers (Section 2.1, step 5).
- [ ] An expired grant, and a grant replayed after use where single use is deployed, are rejected, and a fresh grant is obtained from domain A when needed (Section 5.4, Section 5.5).
- [ ] Domain B does not issue a refresh token to the client in this flow (SHOULD NOT, Section 5.4).
- [ ] If delegated key binding is used, the `requested_cnf` claim in the grant leads to a matching `cnf` claim in the access token, and the resource server checks the DPoP proof or mutual TLS key. This mechanism is only an example in the draft, so both sides must agree on it out of band (Appendix B.3).
- [ ] If the metadata parameter is advertised, `identity_chaining_requested_token_types_supported` is a JSON array of token type identifiers, and a missing value is not treated as proof that a type is unsupported (Section 3).
- [ ] The Figure 3 example token exchange response, which carries the JWT authorization grant (`token_type` `N_A`, `issued_token_type` `urn:ietf:params:oauth:token-type:jwt`), is accepted by a client library without treating `N_A` as an error (Section 2.3.4).
