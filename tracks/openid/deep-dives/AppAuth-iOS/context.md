# Context

## Trigger

`subject.json` gives no `ai_note`, so the reason for the pick is not recorded. The repository is a candidate in the openid track. An earlier briefing noted one new commit (#993) that adds `OIDFakeAuthorizationService` to `AppAuthTestHelpers`.

## Why This Matters

AppAuth-iOS is a client SDK for OAuth 2.0 and OpenID Connect on Apple platforms and follows RFC 8252. Its README now announces that CocoaPods distribution ends (trunk becomes read-only on December 2, 2026, and 3.0.0 is the last pod release). Since the 3.0.0 release on 2026-08-24, `master` has gained HTTPS redirect support on iOS 17.4+, protocols for the authorization service and a test helpers product; "Prep for 3.1.0 release" (#998) is open to ship them.

## Open Questions

- When will 3.1.0 be tagged (#998 is open)?
- Will the missing-`code` exception in the `OIDAuthState` flow (issue #813) be fixed, now that #994 was closed unmerged?
- How much RFC 8414 metadata will 4.0 accept once the required properties become nullable (#983, #380)?
- When will `OIDAuthState` use an injected `OIDAuthorizationServiceProtocol`, so that `OIDFakeAuthorizationService` covers the convenience flow (#993)?
