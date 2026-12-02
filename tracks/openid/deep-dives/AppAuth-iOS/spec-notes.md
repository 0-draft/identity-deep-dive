# Spec Notes

## References

This is a repository, not a single draft. The README links these specifications:

- [RFC 6749](https://tools.ietf.org/html/rfc6749): OAuth 2.0.
- [OpenID Connect Core 1.0](http://openid.net/specs/openid-connect-core-1_0.html).
- [RFC 8252](https://tools.ietf.org/html/rfc8252): OAuth 2.0 for Native Apps. The README links Section 8.12 (embedded user-agents) and names "claimed https" redirect URIs, which RFC 8252 defines in Section 7.2.
- [RFC 7636](https://tools.ietf.org/html/rfc7636): PKCE.
- [RFC 8628](https://tools.ietf.org/html/rfc8628): OAuth 2.0 Device Authorization Grant, used by `AppAuthTV` on tvOS.
- RFC 8414 (authorization server metadata) is not linked in the README. Open pull request #380 asks for its optional metadata, and #983 calls itself the first half of that fix.

## Key Changes

- Platform support: iOS 15+, macOS 12+, tvOS 15.0+ since 3.0.0. iOS uses `ASWebAuthenticationSession`.
- HTTPS redirects on iOS 17.4+ (#978, merged 2026-09-24 after the 3.0.0 release, listed for 3.1.0 in #998) need a `webcredentials` Associated Domains entitlement and a matching AASA file; `applinks` alone is not enough. Below iOS 17.4 an HTTPS redirect URL fails the flow with `OIDErrorCodeSafariOpenError` instead of falling back.
- macOS supports custom schemes and a loopback HTTP redirect through an embedded server.
- From the pull request diffs: `OIDAuthorizationServiceProtocol` and its iOS and macOS sub-protocols, adopted by the `OIDAuthorizationService` class (#997), with instance methods (#990, #991); `AppAuthTestHelpers` with `OIDFakeExternalUserAgentSession` and `OIDFakeAuthorizationService` (#992, #993); `resumeExternalUserAgentFlowWithURL:error:` required (#970, BREAKING in 3.0.0); crash fixes (#988, #983, #985, #981).
- Distribution: CocoaPods ends after 3.0.0; Swift Package Manager products are `AppAuth`, `AppAuthCore`, `AppAuthTV` and, on `master`, `AppAuthTestHelpers`; Carthage and a static library remain.
- A 3.1.0 release is in preparation (#998, open), described as a minor bump with no source-breaking changes.

## Impact Analysis

- Upstream: The library depends on the behaviour of the specifications above and on Apple platform features (`ASWebAuthenticationSession`, Associated Domains, AASA). `Package.swift` declares no package dependencies.
- Downstream: Apps built on AppAuth, including CocoaPods users who must migrate, apps adopting HTTPS redirects, and apps whose tests use `OIDAuthorizationService` or the new test helpers.
- Compatibility: Authorization servers that assume web-based clients or need client secret confidentiality may not work well. #970 broke implementers of `OIDExternalUserAgentSession` and Swift callers that used optional chaining in 3.0.0; #997 keeps the class and its class methods, and only `OIDAuthorizationService.configuration` is deprecated (#990).
