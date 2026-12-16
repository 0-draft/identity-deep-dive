# Spec Notes

## References

This is a repository, so it holds specifications instead of depending on one. The README on `master` lists:

- FAPI 1.0, "a profile of OpenID Connect": Part 1 Baseline Security Profile and Part 2 Advanced Security Profile (both Final), Client Initiated Backchannel Authentication Profile (`fapi-ciba.md`, Implementer's Draft 1; working copy draft 04), JWT Secured Authorization Response Mode for OAuth 2.0 (JARM, `oauth-v2-jarm.md`, Final; working copy "Draft 05 incorporating errata set 1"), and Implementation and Deployment Advice (`Financial_API_Implementation_And_Deployment_Advice.md`, last changed January 2022).
- FAPI 2.0, "a profile of OAuth 2.0": Security Profile, Message Signing and Attacker Model (all Final), Grant Management (`oauth-v2-grant-management.md`, Implementer's Draft 1; working copy -04), and the same CIBA profile.
- Other documents: Cross-Browser Payment Initiation Attack, and the Implementation and Deployment Advice again.

Statuses are from <https://openid.net/wg/fapi/specifications/> (16 December 2026). The FAPI 2.0 Implementation Advice (`FAPI_2_0_Implementation_Advice.md`, `fapi-2_0-implementation_advice-01`) is in the repository and built to the drafts site, but the README on `master` does not list it until #893 merges. FAPI-CIBA's normative references are OpenID Connect CIBA Core, FAPI 1.0 Parts 1 and 2, the FAPI 2.0 Security Profile, RFC 7521, RFC 9396 and BCP 247.

## Key Changes

From the pull request bodies and diffs:

- FAPI 2.0 Implementation Advice on `master`: #873 front matter aligned with the other FAPI 2.0 drafts, no advice text changes; #874 the AS or RS echoes `x-fapi-interaction-id` only if the value is a UUID, otherwise sets a new UUID, and cites RFC 9562 instead of RFC 4122.
- FAPI 2.0 Implementation Advice in the stack, landing through #893 (open): #875 organization-level certificates; #876 JARM downgrade; #877 PKCE downgrade (open); #878 native applications and app-to-app; #879 confirming the same end-user (open); #880 errors shown to the end-user; #881 consent and authorization screens; #882 README entry and document history. #875, #876, #878, #880, #881 and #882 show as merged, but into the next branch of the stack, not `master`.
- FAPI-CIBA: #861 references to RFC 9396, RFC 9493, RFC 10027/BCP 247 and the Final FAPI 2.0 Security Profile, the FAPI 2.0 formal security analysis cited, copyright and notice updated; #865 the authorization server shall support unsigned requests unless a FAPI 2.0 profile requires signed ones, FAPI 1.0 servers shall also support signed requests, and FAPI 2.0 clients should send unsigned requests; #866 a binding message does not protect against an attacker-controlled consumption device; #867 TLS and JWS/JWE requirements come from FAPI 1.0 Parts 1 and 2 or FAPI 2.0, and CIBA's own TLS and algorithm sections are removed; #869 draft 04 and a document history.
- Grant Management: #858 typo and example fixes; #870 `last_updated` renamed to `last_updated_at` in -04.
- Repository: #850 and #888 README headings and title changed from "Financial-grade API" to FAPI; #855 Bitbucket Pipelines replaced by GitHub Actions with PR previews and publishing to GitHub Pages; #860 Bitbucket redirect stubs and abandoned placeholder files removed; #868 README links for CIBA and FAPI 2 fixed.

## Impact Analysis

- Upstream: FAPI 1.0 builds on OpenID Connect and FAPI 2.0 on OAuth 2.0, per the README. FAPI-CIBA profiles OpenID Connect CIBA Core and points at BCP 247 (RFC 10027) for cross-device security.
- Downstream: Implementers work from the Final specifications at <https://openid.net/specs/>; the drafts at <https://openid.github.io/fapi/> show edits not yet approved.
- Compatibility: #865 changes the FAPI 2.0 default for CIBA requests to unsigned; #867 changes where CIBA's TLS and algorithm rules come from; #870 renames a Grant Management field; #874 changes which `x-fapi-interaction-id` values are echoed, in an advice document that is not an OIDF standard.
