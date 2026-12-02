# Deep Dive: openid/AppAuth-iOS

> In one line: AppAuth-iOS is a client SDK that maps OAuth 2.0 and OpenID Connect requests onto iOS, macOS and tvOS, and its latest work adds HTTPS redirects on iOS 17.4+, fixes crashes on unexpected server responses, and makes the authorization service injectable for tests.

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
    UA->>AS: Authorization request (PKCE if supported)
    AS-->>UA: Redirect with authorization response
    UA-->>App: Redirect URL delivered to the app
    App->>SDK: Resume the current authorization flow with the URL
    SDK->>AS: Token request
    AS-->>SDK: Token response
    SDK-->>App: OIDAuthState via callback
```

1. The app builds an `OIDServiceConfiguration`, either from explicit endpoints or by discovery from an issuer URL, and an `OIDAuthorizationRequest`.
2. The app calls `authStateByPresentingAuthorizationRequest`. The README says the token exchange is then performed automatically and protected with PKCE if the server supports it.
3. The request is shown in an external user agent (`ASWebAuthenticationSession` by default on iOS). Apps may supply their own implementation of the `OIDExternalUserAgent` protocol.
4. The redirect returns by one of three routes: a custom URI scheme or an HTTPS redirect on iOS (delivered through `openURL`), or a custom scheme or a loopback HTTP listener on macOS (`OIDRedirectHTTPHandler`). The app passes the URL to `resumeExternalUserAgentFlowWithURL:error:` on the current flow.
5. The callback returns an `OIDAuthState`. The app later calls `performActionWithFreshTokens:` to get a current access token and ID token before an API call.
6. On tvOS, `OIDTVAuthorizationService` runs the device authorization flow instead, with an initialization block and a completion block.

## Use cases

- An iOS app signs users in against an OpenID Connect provider and keeps one serialized `OIDAuthState`.
- A macOS app receives the authorization response on a loopback HTTP listener that AppAuth starts and stops.
- A tvOS app lets the user sign in on a second device through the device authorization grant.
- An enterprise app uses `OIDExternalUserAgentIOSCustomBrowser` to send the request to Chrome or Firefox for iOS. The README says this is not meant for consumer apps.
- A team with CocoaPods dependencies plans a move to Swift Package Manager using the migration guide.

## Why This Matters Now

- **Trigger**: `subject.json` gives no `ai_note`. The repository was a candidate for the openid track, and an earlier briefing notes a new commit (#993) adding `OIDFakeAuthorizationService` to the test helpers.
- **Source evidence**: The README states that CocoaPods trunk becomes read-only on December 2, 2026 and that AppAuth 3.0.0 is the last CocoaPods release. The pull request list shows an open "Prep for 3.1.0 release" (#998) and merged changes for HTTPS redirects (#978), crash fixes (#988, #985) and a protocol-based `OIDAuthorizationService` (#997).
- **Expected impact**: CocoaPods users must move to Swift Package Manager or Carthage to receive new releases. Apps that want HTTPS redirects need iOS 17.4+ and specific Associated Domains setup. Apps and tests that use `OIDAuthorizationService` may see API changes (see Open Questions).

## What Changed

- Spec/document change summary: There is no diff for a repository. From pull request titles only: HTTPS links as redirect URLs on iOS 17.4+ (#978); `OIDAuthorizationService` made a protocol (#997) with instance methods (#990) and instance versions of the iOS and macOS convenience methods (#991); an `AppAuthTestHelpers` product with a fake session (#992) and `OIDFakeAuthorizationService` (#993); requiring `resumeExternalUserAgentFlowWithURL:error:` (#970); crash and exception fixes for JSON array token or registration responses (#988), optional discovery fields (#983), a cancelled authentication session (#985) and a custom browser failing when `canOpenURL:` returns NO (#981); an injectable URL opener with tests for the custom browser agent (#984); an updated diagnostic for a missing `state` in logout responses (#977); the 3.0.0 prep (#974) and the CocoaPods deprecation notice and migration guide (#986). Only titles are available, so the behaviour of each change is not verified here.
- Compatibility or migration concerns: Minimum versions are iOS 15, macOS 12 and tvOS 15.0. CocoaPods 3.0.0 is the last pod release. The README's Swift Package Manager example pins `.upToNextMajor(from: "3.0.0")`. The README's Carthage example tracks `master`. Requiring `resumeExternalUserAgentFlowWithURL:error:` (#970) and making `OIDAuthorizationService` a protocol (#997) may affect existing integrations; the material does not say whether they are breaking.

## Technical Analysis

- Threat model implications: The README ties its design to RFC 8252, including no embedded web views (Section 8.12). PKCE is used "if the server supports it", so the material does not say what happens when the server does not. The README's redirect-handling sample distinguishes `OIDErrorCodeInvalidAuthorizationFlow` (worth logging, such as an unexpected state) from the benign `OIDErrorCodeURLMismatch`. Loopback redirects on macOS are limited to requests from the user's machine. The README says default user agents typically share cookies with the system browser.
- Protocol flow implications: HTTPS redirects on iOS need iOS 17.4+, an Associated Domains entitlement for the redirect host using the `webcredentials` service, and an AASA file listing the app under `webcredentials`. An `applinks` association alone is not enough. On macOS the loopback listener must start before the request is built, because the exact redirect URI with the port is part of the request. tvOS follows RFC 8628 and needs a device authorization endpoint.
- Interop concerns: The README says servers that assume web-based clients or require client secret confidentiality may not work well. The Swift sample builds a request with a `clientSecret` parameter. Several recent fixes (#988, #983) concern tolerance of unexpected server responses. Pull request #380 (open) concerns the optional RFC 8414 metadata. The README does not document how the library handles all RFC 8414 fields.

## Open Questions

- Do the protocol change for `OIDAuthorizationService` (#997) and the required `resumeExternalUserAgentFlowWithURL:error:` (#970) break existing subclasses or callers, and how does 3.1.0 describe them? The material has only titles.
- What does #994 (closed, not merged) say about a code flow redirect with no code, and was the behaviour fixed elsewhere?
- What does AppAuth do when a server does not support PKCE? The README says only "if the server supports it".
- Pull request #380 is still open: how much of RFC 8414 metadata is supported today?
- Is `AppAuthTestHelpers` a public product intended for app test targets? The material shows only the pull request titles (#992, #993).
- Why were the app2app (#549) and universal link (#938) pull requests closed without merge, given #978 shipped HTTPS redirects?

## Experiments

- [ ] Lab 1: Configure an iOS 17.4+ sample app with a `webcredentials` Associated Domains entitlement and an AASA file, run a code flow with an HTTPS redirect, then remove the `webcredentials` entry and keep only `applinks` to confirm the failure the README describes.
- [ ] Lab 2: Point the library at a test authorization server that returns a JSON array as the token response, a redirect with no `code`, and a discovery document with missing optional fields. Compare the behaviour with the fixes in #988, #994 and #983.
- [ ] Lab 3: Migrate a small CocoaPods app to Swift Package Manager using the migration guide, and check that `AppAuth`, `AppAuthCore` and `AppAuthTV` build as expected in an app extension and on tvOS.

## Sources

- <https://github.com/openid/AppAuth-iOS>
- <https://tools.ietf.org/html/rfc8252>
- <https://tools.ietf.org/html/rfc7636>
- <https://tools.ietf.org/html/rfc8628>
