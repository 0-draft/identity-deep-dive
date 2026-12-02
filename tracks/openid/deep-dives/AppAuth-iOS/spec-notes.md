# Spec Notes

## References

This is a repository, not a single draft. The README links these specifications:

- [RFC 6749](https://tools.ietf.org/html/rfc6749): OAuth 2.0.
- [OpenID Connect Core 1.0](http://openid.net/specs/openid-connect-core-1_0.html).
- [RFC 8252](https://tools.ietf.org/html/rfc8252): OAuth 2.0 for Native Apps, including Section 8.12 on embedded user agents and the claimed https redirect URI scheme.
- [RFC 7636](https://tools.ietf.org/html/rfc7636): PKCE.
- [RFC 8628](https://tools.ietf.org/html/rfc8628): OAuth 2.0 Device Authorization Grant, used by `AppAuthTV` on tvOS.
- RFC 8414 (authorization server metadata) is not linked in the README; it appears only in the title of open pull request #380.

## Key Changes

- Platform support: iOS 15+, macOS 12+, tvOS 15.0+. iOS uses `ASWebAuthenticationSession`.
- HTTPS redirects on iOS 17.4+ (#978) need a `webcredentials` Associated Domains entitlement and a matching AASA file; `applinks` alone is not enough.
- macOS supports custom schemes and a loopback HTTP redirect through an embedded server.
- Pull request titles only: `OIDAuthorizationService` became a protocol (#997) with instance methods (#990, #991); `AppAuthTestHelpers` with a fake session and `OIDFakeAuthorizationService` (#992, #993); `resumeExternalUserAgentFlowWithURL:error:` required (#970); crash fixes (#988, #983, #985, #981).
- Distribution: CocoaPods ends after 3.0.0; Swift Package Manager products are `AppAuth`, `AppAuthCore` and `AppAuthTV`; Carthage and a static library remain.
- A 3.1.0 release is in preparation (#998, open).

## Impact Analysis

- Upstream: The library depends on the behaviour of the specifications above and on Apple platform features (`ASWebAuthenticationSession`, Associated Domains, AASA). The material does not list package dependencies.
- Downstream: Apps built on AppAuth, including CocoaPods users who must migrate, apps adopting HTTPS redirects, and apps whose tests use `OIDAuthorizationService` or the new test helpers.
- Compatibility: Authorization servers that assume web-based clients or need client secret confidentiality may not work well. The break status of #970 and #997 is not shown in the material.
