# Spec Notes

## References

Normative references as listed in Section 18.1 of -01 (selection, grouped).

- WIMSE: WIMSE-ARCH (draft-ietf-wimse-arch-08), WIMSE-CRED (draft-ietf-wimse-workload-creds-03), WIMSE-HTTPSIG (draft-ietf-wimse-http-signature-08), WIMSE-ID (draft-ietf-wimse-identifier-04), WIMSE-WPT (draft-ietf-wimse-wpt-02).
- SPIFFE: SPIFFE, SPIFFE-ID, SPIFFE-X509-SVID, SPIFFE-JWT-SVID, SPIFFE-WIT-SVID.
- OAuth RFCs: RFC 6749 (framework), RFC 7523 (JWT client authentication and grants), RFC 7591 (dynamic client registration), RFC 7662 (introspection), RFC 8414 (server metadata), RFC 8693 (token exchange), RFC 8705 (mutual-TLS and certificate-bound tokens), RFC 9068 (JWT access tokens), RFC 9449 (DPoP), RFC 9700 (security BCP), RFC 9728 (protected resource metadata).
- OAuth drafts: draft-ietf-oauth-identity-chaining-17, draft-ietf-oauth-identity-assertion-authz-grant-06, draft-ietf-oauth-transaction-tokens-11, draft-ietf-oauth-spiffe-client-auth-03, draft-ietf-oauth-client-id-metadata-document-02, draft-fletcher-transaction-token-chaining-profile-02.
- OpenID: SSF 1.0, CAEP 1.0, RISC 1.0, WISE profile (draft 03), CIBA Core 1.0, FAPI 2.0 Security Profile, OpenID Connect Discovery 1.0, AuthZEN Authorization API 1.0.
- Other: RFC 9421 (HTTP Message Signatures), RFC 2119 and RFC 8174 (BCP 14), MCP, A2A, ACP and AP2 (listed as references; the staged text does not show where the body uses A2A, ACP and AP2).
- Informative: MissionShaping (Section 18.2).

## Key Changes

- Section 6: identifier lifecycle is separate from credential lifecycle, a retired identifier must not be reassigned, and records stay interpretable for the retention period.
- Section 8: posture at request time is not established by provisioning-time assessment, with shorter lifetimes or Section 11 eventing as the two approaches. Deprovisioning is added as a third phase, although the text still introduces "two phases".
- Section 9.3 (new): authentication and authorization for long-lived sessions and streams.
- Section 10.4 (new): policy-based systems, no common policy language required across trust domains, AuthZEN for an external decision point, sender-constrained tokens through RFC 8705 and DPoP. Later Section 10 subsections renumbered.
- Section 10.6: scope never exceeds the presented token, and the authorization server or transaction token service decides at each exchange. Wording on exchanging a transaction token for an access token changed from MAY to a descriptive statement with a pointer to Section 10.7.
- Section 11: WISE named alongside CAEP and RISC as an SSF profile.
- Section 4 and Section 5, Section 12: streaming note on Figure 1 and reuse of the term AIMS.
- Section 18.1 and Appendix A: reference label changes, several dependencies bumped, new references for AuthZEN, DPoP and WISE.

## Impact Analysis

- Upstream: depends on WIMSE credentials, proof tokens, HTTP signatures and identifier drafts, SPIFFE documents, the OAuth family, and OpenID SSF with its profiles. Drafts among them can change under it, and the draft normatively cites a draft WISE profile.
- Downstream: agent platforms and profiles can cite AIMS for the component model. Auditors and reviewers on the WIMSE list are pushing additions to Section 11 and Section 13, with pull request 188 carrying proposed text. The staged material does not show whether it was merged.
- Compatibility: no new protocol or IANA action (Section 16). Section numbers from 10.4 onward moved by one, and reference labels were renamed, so citations to -00 numbering and labels need updating.
