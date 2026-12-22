# Deep Dive: draft-ietf-oauth-as-metadata-dpop-required

> In one line: an authorization server can now advertise in its RFC 8414 metadata that it always issues DPoP-bound access tokens and requires DPoP on token and pushed authorization requests, so clients learn this before they start a flow.

## What this is

A client can already learn from `dpop_signing_alg_values_supported` (RFC 9449 Section 5.1) that an authorization server supports DPoP, but not whether the server requires it (Section 1). Without that signal a client can only send a request without DPoP, get an error, and retry, and RFC 9449 defines no specific error for a missing proof, so the client cannot tell this failure from others (Section 1). A client without DPoP support may only find out after the user has finished the authorization request (Section 1). RFC 9728 registered `dpop_bound_access_tokens_required` for protected resources, but no matching parameter exists in the RFC 8414 authorization server metadata registry (Section 1). This draft defines that parameter as an optional Boolean that defaults to false (Section 3). When it is true, the server must not issue non-DPoP-bound tokens, must reject token requests without a DPoP proof, and must also publish `dpop_signing_alg_values_supported` (Section 3).

## How it works

```mermaid
sequenceDiagram
    participant C as Client
    participant AS as Authorization Server
    participant RS as Resource Server
    C->>AS: Fetch authorization server metadata
    AS-->>C: dpop_bound_access_tokens_required true and dpop_signing_alg_values_supported
    C->>AS: Pushed authorization request bound to a DPoP key
    AS-->>C: request_uri
    C->>AS: Token request with DPoP proof
    AS-->>C: DPoP-bound access token
    C->>RS: Request using the DPoP authentication scheme
```

1. The client retrieves the authorization server metadata and reads `dpop_bound_access_tokens_required` (Section 3).
2. If the value is true and the client does not support DPoP, it SHOULD NOT start an authorization request (Section 3).
3. If the client uses pushed authorization requests, it MUST bind them to a DPoP key (RFC 9449 Section 10.1), and the server MUST reject those that are not bound (Section 3).
4. The client MUST include a DPoP proof in the token request, and the server MUST reject token requests without one (Section 3).
5. The server MUST NOT issue access tokens that are not DPoP-bound, so the client presents the token with the `DPoP` authentication scheme (Section 3).

## Use cases

- An authorization server that requires DPoP advertises it, so clients without DPoP support fail early instead of after user interaction (Section 1).
- A client library reads the metadata and decides before redirecting the user whether it can complete the flow (Section 1, Section 3).
- A deployment that requires pushed authorization requests also needs those requests bound to a DPoP key, and this parameter signals that (Section 3).
- An operator who wants DPoP for only some clients keeps using the `dpop_bound_access_tokens` client metadata parameter instead, since this parameter applies to all clients (Section 3).

## Why This Matters Now

- **Trigger**: The WG adopted the draft and published the first WG revision, -00.
- **Source evidence**: Section 1 describes the discovery gap and the missing error in RFC 9449; Section 3 defines the parameter and its requirements; Section 5.1 requests registration in the "OAuth Authorization Server Metadata" registry.
- **Expected impact**: Clients can detect a mandatory-DPoP server up front. The draft does not describe any deployment or implementation, so it gives no evidence of adoption.

## What Changed

- Spec/document change summary: this is the first WG revision. It replaces the individual draft `draft-emelia-oauth-as-metadata-dpop-required-00`, and the technical text is identical: only the draft name, dates and URLs differ. The draft introduces `dpop_bound_access_tokens_required` for authorization server metadata, a complement to the same-named RFC 9728 parameter. The two differ in scope: the RFC 9728 one says a protected resource only accepts DPoP-bound access tokens, while this one also covers the client's requests to the authorization server (Abstract, Section 3).
- Compatibility or migration concerns: the parameter is optional and defaults to false, so existing metadata keeps its meaning (Section 3). Tokens from such a server only work with resource servers that support DPoP, because others will reject the `DPoP` scheme (Section 3). The draft does not discuss clients that ignore unknown metadata beyond saying the server rejects their requests (Section 4).

## Technical Analysis

- Threat model implications: the parameter is informational and does not enforce anything; clients that ignore or never fetch the metadata are rejected by the server (Section 4). Replay protection depends on resource servers verifying the binding, and those that accept both Bearer and DPoP must reject DPoP-bound tokens presented as Bearer (RFC 9449 Section 7.2, referenced in Section 4). The draft says it does not change those requirements.
- Protocol flow implications: the requirement covers token requests and pushed authorization requests, including when PAR is itself required via `require_pushed_authorization_requests` (Section 3). The server must also publish `dpop_signing_alg_values_supported` so the client knows which algorithms to use (Section 3).
- Interop concerns: the draft defines no error code for a rejected request, and the rejection behaviour is stated only as "MUST reject" (Section 3). The Section 3 prose says "all requests made to it to obtain access tokens", while the IANA description names the pushed authorization request endpoint and token endpoint (Section 5.1); other endpoints are not discussed.

## Open Questions

- Which error response should a server return when a DPoP proof is missing? Section 1 notes RFC 9449 defines none, and the draft does not add one (Section 3).
- Is "all requests made to it to obtain access tokens" (Section 3) exactly the PAR endpoint and token endpoint named in Section 5.1, or does it cover other endpoints such as the authorization endpoint? The draft does not say.
- A client that does not support DPoP only SHOULD NOT start the flow (Section 3). The draft does not say what it should do instead.
- How should a client treat a server that advertises true but omits `dpop_signing_alg_values_supported`? Section 3 requires publication but gives no client behaviour for a violation.
- How the parameter interacts with a server that wants per-client rules is only touched on through `dpop_bound_access_tokens` (Section 3).

## Experiments

- [ ] Lab 1: publish the Section 3.1 example metadata from a test server and write a client that reads it and refuses to start an authorization request when it has no DPoP support.
- [ ] Lab 2: against a server with the flag set to true, send a pushed authorization request without a DPoP key binding and a token request without a DPoP proof, and record the status codes and error bodies each implementation returns.
- [ ] Lab 3: obtain a DPoP-bound token and present it to a resource server using the Bearer scheme and the DPoP scheme, and confirm that a resource server supporting both schemes rejects the Bearer attempt (RFC 9449 Section 7.2, cited in Section 4).

## Sources

- <https://datatracker.ietf.org/doc/draft-ietf-oauth-as-metadata-dpop-required/00/>
- <https://drafts.oauth.net/draft-ietf-oauth-as-metadata-dpop-required/draft-ietf-oauth-as-metadata-dpop-required.html>
- <https://github.com/oauth-wg/draft-ietf-oauth-as-metadata-dpop-required>
