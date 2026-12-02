# Deep Dive: openid/AppAuth-iOS

> In one line: AppAuth-iOS is a client SDK that maps OAuth 2.0 and OpenID Connect requests onto iOS, macOS and tvOS; the work merged since 3.0.0 and prepared for 3.1.0 adds HTTPS redirects on iOS 17.4+, fixes crashes on unexpected server responses, and adds protocols and fakes so the authorization service can be injected in tests.

## What this is

- Native apps need to get tokens from an authorization server without embedding a web view or a client secret. AppAuth-iOS is a client SDK for [OAuth 2.0](https://tools.ietf.org/html/rfc6749) and [OpenID Connect](http://openid.net/specs/openid-connect-core-1_0.html) providers that does this for iOS, macOS and tvOS.
- The README says the library tries to map the requests and responses of those specifications directly, in the idiomatic style of the language, and adds convenience methods such as performing an action with fresh tokens.
- It follows RFC 8252 (OAuth 2.0 for Native Apps). On iOS it uses `ASWebAuthenticationSession`; `UIWebView` and `WKWebView` are explicitly not supported, with a pointer to Section 8.12 of RFC 8252.
- It supports PKCE (RFC 7636), and on tvOS it implements the OAuth 2.0 Device Authorization Grant (RFC 8628) through `AppAuthTV`.
- `OIDAuthState` keeps track of the authorization and token requests and responses, and is the only object an app needs to serialize to retain session state.

## How it works

```mermaid
sequenceDiagram
    participant App as App
    participant SDK as AppAuth (OIDAuthState)
    participant UA as External user agent
    participant AS as Authorization server
    App->>SDK: Build OIDAuthorizationRequest from configuration
    SDK->>UA: Present authorization request
    UA->>AS: Authorization request with PKCE S256 challenge
    AS-->>UA: Redirect with authorization response
    UA-->>SDK: Redirect URL resumes the current flow
    SDK->>AS: Token request with code_verifier
    AS-->>SDK: Token response
    SDK-->>App: OIDAuthState via callback
```

1. The app builds an `OIDServiceConfiguration`, either from explicit endpoints or by discovery from an issuer URL, and an `OIDAuthorizationRequest`.
2. The app calls `authStateByPresentingAuthorizationRequest`. The README says the token exchange is then performed automatically and protected with PKCE if the server supports it; the convenience initializers of `OIDAuthorizationRequest` generate a PKCE verifier and an S256 challenge for every request (see Technical Analysis).
3. The request is shown in an external user agent (`ASWebAuthenticationSession` by default on iOS). Apps may supply their own implementation of the `OIDExternalUserAgent` protocol.
4. The redirect returns by a custom URI scheme or an HTTPS redirect on iOS, or by a custom scheme or a loopback HTTP listener on macOS (`OIDRedirectHTTPHandler`). With the default iOS user agent, `ASWebAuthenticationSession` hands the URL to its completion handler, and AppAuth calls `resumeExternalUserAgentFlowWithURL:error:` itself; a URL that reaches the app through `openURL` (for example from `OIDExternalUserAgentIOSCustomBrowser`) is passed to that method by the app, as in the README sample.
5. The callback returns an `OIDAuthState`. The app later calls `performActionWithFreshTokens:` to get a current access token and ID token before an API call.
6. On tvOS, `OIDTVAuthorizationService` runs the device authorization flow instead, with an initialization block and a completion block.

## Use cases

- An iOS app signs users in against an OpenID Connect provider and keeps one serialized `OIDAuthState`.
- A macOS app receives the authorization response on a loopback HTTP listener whose lifecycle AppAuth manages.
- A tvOS app lets the user sign in on a second device through the device authorization grant.
- An enterprise app uses `OIDExternalUserAgentIOSCustomBrowser` to send the request to Chrome or Firefox for iOS. The README says this is not meant for consumer apps.
- A team with CocoaPods dependencies plans a move to Swift Package Manager using the migration guide.

## Why This Matters Now

- **Trigger**: `subject.json` gives no `ai_note`. The repository was a candidate for the openid track, and an earlier briefing notes a new commit (#993) adding `OIDFakeAuthorizationService` to the test helpers.
- **Source evidence**: The README states that CocoaPods trunk becomes read-only on December 2, 2026 and that AppAuth 3.0.0 is the last CocoaPods release. The latest release is 3.0.0 (2026-08-24). "Prep for 3.1.0 release" (#998) is open and lists the changes merged since then, including HTTPS redirects (#978), crash fixes (#988, #985) and protocols for `OIDAuthorizationService` (#997).
- **Expected impact**: CocoaPods users must move to Swift Package Manager or Carthage to receive new releases. Apps that want HTTPS redirects need a release after 3.0.0 (or a build of `master`), iOS 17.4+ and specific Associated Domains setup. Code that uses `OIDAuthorizationService` keeps compiling: #998 calls 3.1.0 a minor release with no source-breaking changes, and the only API change for existing callers is the deprecation of `OIDAuthorizationService.configuration`, to be removed in 4.0.

## What Changed

- Spec/document change summary: There is no spec diff for a repository. Read from the pull request diffs: HTTPS redirect URLs on iOS 17.4+ through `ASWebAuthenticationSession`'s HTTPS callback (#978); `OIDAuthorizationServiceProtocol`, with `OIDAuthorizationServiceIOSProtocol` and `OIDAuthorizationServiceMacProtocol`, declaring the instance methods, while `OIDAuthorizationService` stays a class that conforms to them (#997); instance counterparts of the class methods and a public `-init` (#990) and of the iOS and macOS convenience methods (#991); an `AppAuthTestHelpers` product with `OIDFakeExternalUserAgentSession` (#992) and `OIDFakeAuthorizationService` (#993); `resumeExternalUserAgentFlowWithURL:error:` made required in `OIDExternalUserAgentSession` (#970, released in 3.0.0); an error instead of an `NSInvalidArgumentException` when a token, registration or device authorization endpoint returns a JSON array (#988); `null` or non-string values in optional discovery URL fields read as `nil` instead of raising (#983); the `ASWebAuthenticationSession` kept alive until its dismissal finishes, fixing a crash on cancel (#985); the custom browser user agent no longer failing the flow when `canOpenURL:` returns NO (#981); an injectable URL opener for that user agent (#984); state validation messages that tell a missing `state` from a mismatched one, for authorization and end session responses (#977); the 3.0.0 prep (#974) and the CocoaPods deprecation notice and migration guide (#986).
- Compatibility or migration concerns: Minimum versions are iOS 15, macOS 12 and tvOS 15.0. CocoaPods 3.0.0 is the last pod release. The README's Swift Package Manager example pins `.upToNextMajor(from: "3.0.0")`, and its Carthage example tracks `master`. #970 is listed as BREAKING in the 3.0.0 changelog: implementers of `OIDExternalUserAgentSession` must provide the method, and Swift callers drop the optional chaining (`resumeExternalUserAgentFlow(_:)`). #997 is not breaking: the class and its class methods remain, and #998 plans 3.1.0 as a minor release with no source-breaking changes.

## Technical Analysis

- Threat model implications: The README ties its design to RFC 8252, including no embedded web views (Section 8.12). The convenience initializers of `OIDAuthorizationRequest` always generate a code verifier and send `code_challenge` with `code_challenge_method=S256`, and the token request carries `code_verifier`; nothing in `Sources/` reads `code_challenge_methods_supported`. A server without PKCE support ignores the unrecognized parameters (RFC 6749, Sections 3.1 and 3.2) and the flow completes without PKCE protection, which AppAuth cannot detect; this matches RFC 7636, Section 5, which says clients SHOULD send the parameters to all servers. The README's redirect-handling sample logs `OIDErrorCodeInvalidAuthorizationFlow` and stays silent on `OIDErrorCodeURLMismatch`. Its comment calls the former "an unexpected state", meaning the flow's state: in the code, `OIDErrorCodeInvalidAuthorizationFlow` means no flow is pending. A mismatched `state` parameter is a different error and reaches the callback as `OIDErrorCodeOAuthAuthorizationClientError`. Loopback redirects on macOS are limited to requests from the user's machine. The README says default user agents typically share cookies with the system browser.
- Protocol flow implications: HTTPS redirects on iOS need iOS 17.4+, an Associated Domains entitlement for the redirect host using the `webcredentials` service, and an AASA file listing the app under `webcredentials`. An `applinks` association alone is not enough. Below iOS 17.4 an HTTPS redirect URL starts no session, and the flow fails with `OIDErrorCodeSafariOpenError`; AppAuth does not fall back to a custom scheme, so the app has to pick the redirect URL for the OS version before building the request. On macOS the loopback listener must start before the request is built, because the exact redirect URI with the port is part of the request. tvOS follows RFC 8628 and needs a device authorization endpoint.
- Interop concerns: The README says servers that assume web-based clients or require client secret confidentiality may not work well. The Swift sample builds a request with a `clientSecret` parameter. Several recent fixes (#988, #983) concern tolerance of unexpected server responses. #983 is described as the first half of fixing #380 (RFC 8414 optional metadata): RFC 8414 documents that omit `jwks_uri` still fail validation, because making the required properties nullable would be source-breaking and is planned for 4.0.

## Open Questions

- When will 3.1.0 be tagged? #998 says only that it waits until after the November holiday.
- A code flow redirect with no `code` still raises an exception in the `OIDAuthState` convenience flow (issue #813 is open). #994 proposed an error instead and was closed unmerged by its author on 2026-11-17 without a stated reason. Will a later change pick it up?
- When will `OIDAuthState` call an injected service? #993 says it still calls the class methods, so `OIDFakeAuthorizationService` does not reach the convenience flow, and defers that change to a later release.
- Will 4.0 make the RFC 8414 optional fields (`jwks_uri` and others) nullable, as #983 plans?
- App-to-app sign-in (#549) was closed because the file had moved and #954 removed the external-browser fallback it built on; will anyone open the fresh PR the maintainer invited?

## Experiments

- [ ] Lab 1: Configure an iOS 17.4+ sample app built against `master` (HTTPS redirects are not in 3.0.0) with a `webcredentials` Associated Domains entitlement and an AASA file, run a code flow with an HTTPS redirect, then remove the `webcredentials` entry and keep only `applinks` to confirm the failure the README describes.
- [ ] Lab 2: Point the library at a test authorization server that returns a JSON array as the token response, a redirect with no `code`, and a discovery document with `null` optional fields. Compare the behaviour with #988 and #983, and record the exception from issue #813 that #994 would have turned into an error.
- [ ] Lab 3: Migrate a small CocoaPods app to Swift Package Manager using the migration guide, and check that `AppAuth`, `AppAuthCore` and `AppAuthTV` build as expected in an app extension and on tvOS.

## Sources

- <https://github.com/openid/AppAuth-iOS>
- <https://github.com/openid/AppAuth-iOS/blob/master/CHANGELOG.md>
- <https://github.com/openid/AppAuth-iOS/pull/998>
- <https://tools.ietf.org/html/rfc8252>
- <https://tools.ietf.org/html/rfc7636>
- <https://tools.ietf.org/html/rfc8628>
