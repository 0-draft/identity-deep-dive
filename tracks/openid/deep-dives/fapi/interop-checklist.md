# Interop Checklist

- [ ] Record which document and version is being tested: FAPI 1.0 (OpenID Connect profile) or FAPI 2.0 (OAuth 2.0 profile), and whether it is a Final or Implementer's Draft from <https://openid.net/specs/> or a working copy from <https://openid.github.io/fapi/>.
- [ ] Before relying on a FAPI 2.0 Implementation Advice change, check that it is on `master`: #873 and #874 are; #875 to #882 reach `master` only through #893, which was open on 16 December 2026.
- [ ] Where the ecosystem adopts `x-fapi-interaction-id`, send a UUID and check that the AS or RS echoes it, then send a non-UUID value and check that the response carries a new UUID instead (#874).
- [ ] Against FAPI-CIBA draft 04 with FAPI 2.0, check that the authorization server accepts an unsigned backchannel authentication request, unless the ecosystem's FAPI 2.0 profile requires signed requests (#865).
- [ ] Against FAPI-CIBA draft 04 with FAPI 1.0, check that the authorization server accepts both unsigned and signed requests and rejects a signed request whose `nbf` and `exp` allow more than 60 minutes.
- [ ] Check that a FAPI-CIBA server does not support push mode and supports poll mode.
- [ ] Check TLS and JWS/JWE settings against FAPI 1.0 Parts 1 and 2 or the FAPI 2.0 Security Profile, not against the TLS and algorithm sections that #867 removed from FAPI-CIBA.
- [ ] For Grant Management, check whether the peer uses `last_updated` (-03 and earlier) or `last_updated_at` (-04, #870).
- [ ] For an authorization server that also serves clients without PKCE, check that a token request with a `code_verifier` is rejected when the authorization request had no `code_challenge` (RFC 9700 Section 4.8.2, cited by #877).
- [ ] For a client that requests JARM from a server advertising it, check that an authorization response with `code` and `state` outside a `response` JWT is rejected (#876).
- [ ] Do not treat the FAPI 2.0 Implementation Advice as a standard: its Warning says it is "not an OIDF International Standard", although its clauses use "shall".
