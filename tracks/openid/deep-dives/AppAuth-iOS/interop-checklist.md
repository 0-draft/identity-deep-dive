# Interop Checklist

- [ ] On iOS 17.4+, confirm an HTTPS redirect works only when the app has the Associated Domains entitlement for the redirect host with the `webcredentials` service and the AASA file lists the app under `webcredentials`.
- [ ] Confirm an `applinks`-only association does not complete the HTTPS redirect flow, as the README states.
- [ ] Confirm the HTTPS redirect path is not used on iOS versions below 17.4, and that custom URI scheme redirects still work there.
- [ ] On macOS, start `OIDRedirectHTTPHandler` before building the request and check that the redirect URI in the request contains the actual port.
- [ ] On macOS, check the loopback listener accepts only requests from the local machine.
- [ ] Pass a URL that does not belong to the current flow to `resumeExternalUserAgentFlowWithURL:error:` and check the error is `OIDErrorCodeURLMismatch`; pass one with an unexpected state and check for `OIDErrorCodeInvalidAuthorizationFlow`.
- [ ] Send a redirect that has no `code` (#994) and check the flow fails with an error and does not crash.
- [ ] Return a JSON array as a token response and as a registration response (#988) and check for an error and no crash.
- [ ] Use a discovery document with missing optional fields (#983) and check no exception is raised.
- [ ] Use a discovery document with RFC 8414 optional metadata and record which fields are kept (#380 is open).
- [ ] Run against a server without PKCE support and record whether the request proceeds without it.
- [ ] Return a logout response without `state` and check the diagnostic message (#977).
- [ ] Cancel `ASWebAuthenticationSession` and check the callback fires once with no crash (#985, #917).
- [ ] With `OIDExternalUserAgentIOSCustomBrowser`, test a browser scheme missing from `LSApplicationQueriesSchemes`, and a `canOpenURL:` result of NO (#981).
- [ ] For tvOS, check the device authorization endpoint, polling and completion block against an RFC 8628 server.
- [ ] Check that `AppAuthCore` alone builds in an app extension.
- [ ] After moving from CocoaPods to Swift Package Manager, check that serialized `OIDAuthState` data from a 2.x app still loads.
- [ ] If tests use `OIDAuthorizationService` as a protocol, check that `OIDFakeAuthorizationService` can stand in for it in the iOS and macOS convenience methods (#990, #991, #993).
