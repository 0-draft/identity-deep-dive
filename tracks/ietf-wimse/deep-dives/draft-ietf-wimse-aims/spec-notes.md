# Spec Notes

## References

All normative references in Section 18.1 of -01, grouped, and the one informative reference in Section 18.2.

- WIMSE: WIMSE-ARCH (draft-ietf-wimse-arch-08), WIMSE-CRED (draft-ietf-wimse-workload-creds-03), WIMSE-HTTPSIG (draft-ietf-wimse-http-signature-08), WIMSE-ID (draft-ietf-wimse-identifier-04), WIMSE-WPT (draft-ietf-wimse-wpt-02).
- SPIFFE: SPIFFE, SPIFFE-ID, SPIFFE-X509-SVID, SPIFFE-JWT-SVID, SPIFFE-WIT-SVID.
- OAuth RFCs: RFC 6749 (framework), RFC 7523 (JWT client authentication and grants), RFC 7591 (dynamic client registration), RFC 7662 (introspection), RFC 8414 (server metadata), RFC 8693 (token exchange), RFC 8705 (mutual-TLS and certificate-bound tokens), RFC 9068 (JWT access tokens), RFC 9449 (DPoP), RFC 9700 (security BCP), RFC 9728 (protected resource metadata).
- OAuth drafts: draft-ietf-oauth-identity-chaining-17, draft-ietf-oauth-identity-assertion-authz-grant-06, draft-ietf-oauth-transaction-tokens-11, draft-ietf-oauth-spiffe-client-auth-03, draft-ietf-oauth-client-id-metadata-document-02, draft-fletcher-transaction-token-chaining-profile-02.
- OpenID: SSF 1.0, CAEP 1.0, RISC 1.0, WISE profile (draft 03), CIBA Core 1.0, FAPI 2.0 Security Profile, OpenID Connect Discovery 1.0, AuthZEN Authorization API 1.0.
- Other: RFC 9421 (HTTP Message Signatures), RFC 2119 and RFC 8174 (BCP 14), MCP, A2A, ACP and AP2 (MCP is cited in Section 10.8; A2A, ACP and AP2 are listed but not cited anywhere in the body of -01 or -00).
- Informative: MissionShaping (Section 18.2).

## Key Changes

- Section 6: identifier lifecycle is separate from credential lifecycle, a retired identifier must not be reassigned, and records stay interpretable for the retention period.
- Section 8: posture at request time is not established by provisioning-time assessment, with shorter lifetimes or Section 11 eventing as the two approaches. Deprovisioning is added as a third item, and the lead-in still reads "typically includes two phases".
- Section 9.3 (new): authentication and authorization for long-lived sessions and streams.
- Section 10.4 (new): policy-based systems, no common policy language required across trust domains, AuthZEN for an external decision point, and, in the last paragraph, sender-constrained tokens through RFC 8705 and DPoP. Later Section 10 subsections renumbered, and Section 10.3 now points to Section 10.4.
- Section 10.6 (10.5 in -00): scope never exceeds the presented token, and the authorization server or transaction token service decides at each exchange. The sentence on presenting a transaction token in token exchange for an access token changed from "MAY be used" to "may be presented", and a new sentence points to Section 10.7 for another trust domain (issue 126, editor's comment of 31 October 2026).
- Section 11: WISE named alongside CAEP and RISC as an SSF profile.
- Section 4: streaming note on Figure 1. Sections 5 and 8: the term AIMS replaces "Agent Identity Management System"; Section 12: adds "within an AIMS implementation".
- Section 18.1 and Appendix A: reference labels renamed (CIBA, FAPI, OIDC.Discovery, AuthZEN-API), several dependencies bumped, new entries for DPoP and WISE. The AuthZEN entry existed in -00 as `OpenIDConnect.AuthZEN` and is now cited in Section 10.4.

## Impact Analysis

- Upstream: depends on WIMSE credentials, proof tokens, HTTP signatures and identifier drafts, SPIFFE documents, the OAuth family, and OpenID SSF with its profiles. Drafts among them can change under it, and the draft normatively cites a draft WISE profile.
- Downstream: agent platforms and profiles can cite AIMS for the component model. Auditors and reviewers on the WIMSE list are pushing additions to Section 11 and Section 13, with pull request 188 carrying proposed text. It was opened on 1 December 2026 and was not merged as of 2 December 2026.
- Compatibility: no new protocol or IANA action (Section 16). Section numbers from 10.4 onward moved by one, and reference labels were renamed, so citations to -00 numbering and labels need updating.
