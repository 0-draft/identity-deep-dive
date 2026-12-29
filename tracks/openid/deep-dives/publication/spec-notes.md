# Spec Notes

This subject is a repository, so these notes describe the specifications it holds in the staged material instead of a single draft: `sync/specs/fapi-security-profile-2_0-04.md`, `fapi-security-profile-2_0-05.md` and `fapi-security-profile-2_0-final.md`, all at commit `f4ecd7f45118780829e082b05a50e30f36d4dbc8`. The repository's own process rules are in its README.

## References

Normative references (marked `!` in the `-05` source):

- RFC 6749, RFC 6750, RFC 7636, RFC 8705, RFC 9449, RFC 9126, RFC 8414, RFC 9207
- OpenID Connect Core 1.0 incorporating errata set 1, and OpenID Connect Discovery 1.0 incorporating errata set 1
- BCP 195, RFC 9525, RFC 8725, RFC 8252
- RFC 9700 (OAuth Security BCP, cited in the Introduction and Overview of `-05`)
- FAPI 2.0 Attacker Model, ISO/IEC 29100
- CORS Protocol (WHATWG)

Informative references:

- `I-D.ietf-oauth-security-topics`, still cited by the requirement lists and the "Client Impersonating Resource Owner" clause
- RFC 7591, RFC 7592, RFC 8659, RFC 6797, RFC 9396, RFC 9068
- OpenID Connect Client-Initiated Backchannel Authentication Flow Core 1.0, FAPI 2.0 Message Signing
- The formal analyses of FAPI 1.0 and FAPI 2.0, NIST SP 800-57 Part 1 Revision 5, ISO/IEC 29134, ISO/IEC Directives Part 2, HSTS preload list

Repository process: the OIDF page on naming and contents of specifications, and `ERROR-MODES.md`.

## Key Changes

- `-04` to `-05` in the FAPI 2.0 Security Profile: the "Warning" section is removed; the Document History is removed; the OAuth Security BCP is cited as RFC 9700 in the Introduction and Overview; the attacker model reference points to the final version dated 18 Feb 2025; "IBA grant" is corrected to "CIBA grant"; the copyright year changes from 2024 to 2025 and the notice text is reworded; Hideki Ikeda is added to the acknowledgements; the `OAuthSecTopics` reference block is removed.
- `-04` Document History records: updated draft version numbers, editorial changes for publication, and a clarification on audience requirements for `private_key_jwt` assertions.
- `-final` is byte-identical to `-05`, including the `seriesInfo` value `fapi-security-profile-2_0-05`.
- In all three, the requirements are unchanged in substance: PAR, PKCE `S256`, `iss` check, sender-constrained tokens by MTLS or DPoP, client authentication by MTLS or `private_key_jwt`, authorization codes of at most 60 seconds, `request_uri` `expires_in` below 600 seconds, and `PS256`, `ES256` or `EdDSA` (Ed25519) for JWTs.
- Repository README: pull requests must come from `propose/**` branches in the repository itself; the ten steps under "How to publish a specification" end with the publish workflow writing to `sync/specs/` and deploying to openid.net/specs.

## Impact Analysis

- Upstream: the FAPI 2.0 profile builds on the OAuth and OpenID Connect specifications listed above and on the OIDF attacker model and its formal analysis. The repository process depends on the OIDF naming rules and on GitHub Actions workflows, Pages and a CDN for openid.net.
- Downstream: authorization servers, clients and resource servers claiming FAPI 2.0 conformance follow the published text; other FAPI 2.0 documents build on this profile. Working groups use the repository to publish their drafts.
- Compatibility: the `-05` changes are editorial or reference updates, with no new or removed requirement visible in the material. A profile built on this document shall not remove or override its mandatory behaviors. For the repository, fork-based pull requests and draft numbers without two digits are not accepted.
