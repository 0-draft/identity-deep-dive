# Interop Checklist

- [ ] On iOS 17.4+ with a build that includes #978 (not 3.0.0), confirm an HTTPS redirect works only when the app has the Associated Domains entitlement for the redirect host with the `webcredentials` service and the AASA file lists the app under `webcredentials`.
- [ ] Confirm an `applinks`-only association does not complete the HTTPS redirect flow, as the README states.
- [ ] On iOS below 17.4, confirm that a request with an HTTPS redirect URL fails with `OIDErrorCodeSafariOpenError` (AppAuth starts no session and does not fall back), and that a request built with a custom URI scheme redirect still works there.
- [ ] On macOS, start `OIDRedirectHTTPHandler` before building the request and check that the redirect URI in the request contains the actual port.
- [ ] On macOS, check the loopback listener accepts only requests from the local machine.
- [ ] Pass a URL that does not match the redirect URI to `resumeExternalUserAgentFlowWithURL:error:` and check for `OIDErrorCodeURLMismatch`; pass one when no flow is pending and check for `OIDErrorCodeInvalidAuthorizationFlow`; return a response with a wrong `state` and check that the callback gets `OIDErrorCodeOAuthAuthorizationClientError`.
- [ ] Send a code flow redirect that has no `code` and record what happens: on current `master` the `OIDAuthState` flow raises an exception (issue #813), because #994 was not merged.
- [ ] Return a JSON array as a token, registration and device authorization response (#988) and check for an error and no crash (`OIDErrorCodeJSONDeserializationError` for a 2xx, `OIDErrorCodeServerError` for a 4xx).
- [ ] Use a discovery document with `null` in optional URL fields (#983) and check they read as `nil`; put `null` in a required URL field and check for `OIDErrorCodeInvalidDiscoveryDocument`.
- [ ] Use an RFC 8414 metadata document without `jwks_uri` and confirm it still fails validation, as #983 says (the nullable change is planned for 4.0).
- [ ] Run against a server without PKCE support and confirm that AppAuth still sends `code_challenge` and `code_verifier` and that the server ignores them; AppAuth does not read `code_challenge_methods_supported`.
- [ ] Return an authorization or logout response without `state` and check the diagnostic message (#977).
- [ ] Cancel `ASWebAuthenticationSession` and check the callback fires once with no crash (#985, #917).
- [ ] With `OIDExternalUserAgentIOSCustomBrowser`, test a browser scheme missing from `LSApplicationQueriesSchemes`, and a `canOpenURL:` result of NO (#981).
- [ ] For tvOS, check the device authorization endpoint, polling and completion block against an RFC 8628 server.
- [ ] Check that `AppAuthCore` alone builds in an app extension.
- [ ] After moving from CocoaPods to Swift Package Manager, check that serialized `OIDAuthState` data from a 2.x app still loads. AppAuth does not document this; the coding methods in `OIDAuthState.m` are unchanged from 2.0.0 to the current `master`.
- [ ] If tests inject `OIDAuthorizationServiceProtocol`, check that `OIDFakeAuthorizationService` can stand in for the iOS and macOS convenience methods (#990, #991, #993), and that `OIDAuthState` still calls the real class methods, as #993 notes.
