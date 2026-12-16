# Spec Notes

## References

This is a repository, so it holds specifications instead of depending on one. The README lists:

- FAPI 1.0, a profile of OpenID Connect: Part 1 Baseline Security Profile, Part 2 Advanced Security Profile, Client Initiated Backchannel Authentication Profile (`fapi-ciba.md`), JWT Secured Authorization Response Mode for OAuth 2.0 (JARM, `oauth-v2-jarm.md`), and Implementation and Deployment Advice.
- FAPI 2.0, a profile of OAuth 2.0: Security Profile, Message Signing, Attacker Model, Grant Management (`oauth-v2-grant-management.md`), and Client Initiated Backchannel Authentication Profile.
- Other documents: Cross-Browser Payment Initiation Attack, and Implementation and Deployment Advice.

The normative references of each document are not shown in the staged material.

## Key Changes

From the recent pull request titles only, not from document text:

- Implementation Advice: #873 structure aligned with other FAPI 2.0 drafts; #874 only echo `x-fapi-interaction-id` values that are UUIDs; #875 organization-level certificates; #876 JARM downgrade; #877 PKCE downgrade (open); #878 native applications; #879 confirming the same end-user (open); #880 errors shown to the end-user; #881 consent and authorization screens; #882 README entry and document history; #893 land #875 to #882 on master (open).
- FAPI-CIBA: #861 references, security analysis, copyright and notice; #865 unsigned backchannel authentication requests by default; #866 binding message limitations; #867 inherited TLS and JWS/JWE requirements; #869 prepare draft 04 for publication.
- Repository: #850 Financial-grade renamed to FAPI and implementation advice document added; #855 Bitbucket Pipelines replaced by GitHub Actions with pull request previews; #858 grant management typo fixes; #860 leftover Bitbucket redirect and placeholder files removed; #868 and #888 README fixes; #870 `last_updated_at`.

## Impact Analysis

- Upstream: FAPI 1.0 builds on OpenID Connect and FAPI 2.0 on OAuth 2.0, per the README. The material names no further dependencies.
- Downstream: Implementers and deployers of FAPI profiles read the drafts at <https://openid.github.io/fapi/>. Official specifications are at <https://openid.net/specs/>.
- Compatibility: Not assessable from the material. The #865 and #874 titles suggest behaviour changes, but their text is not shown.
