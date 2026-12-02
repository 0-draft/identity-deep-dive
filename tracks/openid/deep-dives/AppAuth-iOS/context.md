# Context

## Trigger

`subject.json` gives no `ai_note`, so the reason for the pick is not recorded. The repository is a candidate in the openid track. An earlier briefing noted one new commit (#993) that adds `OIDFakeAuthorizationService` to `AppAuthTestHelpers`.

## Why This Matters

AppAuth-iOS is a client SDK for OAuth 2.0 and OpenID Connect on Apple platforms and follows RFC 8252. Its README now announces that CocoaPods distribution ends (trunk becomes read-only on December 2, 2026, and 3.0.0 is the last pod release), and the pull request list shows a 3.1.0 release in preparation, HTTPS redirect support on iOS 17.4+, and a protocol-based authorization service with test helpers.

## Open Questions

- Which of the recent changes (#970, #997) break existing integrations? The material lists only titles.
- What does the library do when the server does not support PKCE?
- How much RFC 8414 metadata is supported (#380 is open)?
- Is `AppAuthTestHelpers` meant for use in app test targets?
