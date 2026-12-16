# Deep Dive: draft-ietf-oauth-transaction-tokens

> In one line: Transaction Tokens (Txn-Tokens) are short-lived, signed JWTs that a Trust Domain's Transaction Token Service issues so that user or workload identity and authorization context stay intact along the whole Call Chain.

## What this is

Modern systems answer one external request by invoking many internal workloads, and any of them can be compromised, which allows impersonation, parameter tampering or use of stolen tokens (Section 1). The draft defines a Txn-Token: a signed JWT with a short lifetime that carries the subject, a narrow scope and request context, and that every workload on the Call Chain verifies independently (Sections 4, 7, 9). A single logical Transaction Token Service (TTS) per Trust Domain issues the tokens (Sections 3, 10). When the request goes over HTTP the draft requires the OAuth 2.0 Token Exchange profile of RFC 8693 (Sections 5.1, 11). A workload passes the token on in a dedicated `Txn-Token` HTTP header, not in `Authorization` (Section 12). The draft says a Txn-Token is neither an authentication credential nor an OAuth access token (Sections 13.12, 13.13).

## How it works

```mermaid
sequenceDiagram
    participant C as External client
    participant E as External endpoint
    participant T as Txn-Token Service
    participant W1 as Internal workload A
    participant W2 as Internal workload B

    C->>E: Call with an access token
    E->>T: Token Exchange request with subject_token, scope, request_context, request_details
    T-->>E: Txn-Token
    E->>W1: Call with Txn-Token header
    W1->>W2: Call with the same Txn-Token
    W2-->>W1: Response
    W1-->>E: Response
    E-->>C: Response
```

1. The external endpoint is invoked with a conventional credential such as an OAuth 2.0 access token (Section 8.1).
2. The endpoint sends a token exchange request to the TTS with `grant_type`, `audience` (the Trust Domain name), `scope`, `requested_token_type`, `subject_token` and `subject_token_type`, plus the RECOMMENDED `request_context` and `request_details` (Section 11.1).
3. The TTS authenticates the requester, validates the `subject_token`, decides `sub`, `aud`, `exp`, `txn`, `scope`, `rctx` and `tctx`, and returns the Txn-Token as `access_token` with `token_type` `N_A` (Sections 11.3, 11.4).
4. The endpoint calls the first internal workload and presents the token in the `Txn-Token` header (Section 12.1).
5. Each workload validates the signature, checks that `aud` names its Trust Domain and that the token is not expired, and forwards the token unmodified on outbound calls (Section 12.2).
6. Responses flow back along the same chain (Section 8.1).

For a transaction that starts inside the Trust Domain, the initiating workload authenticates to the TTS and requests a token itself, optionally with a self-signed JWT or an unsigned JSON object as the subject token (Sections 8.2, 11.2.1, 11.2.2).

## Use cases

- An API gateway exchanges an inbound OAuth access token for a Txn-Token, so internal microservices see the user, the narrowed scope and the original request parameters rather than the access token (Sections 5.1, 13.4).
- A scheduled job or event-driven workload starts a transaction on its own behalf or for a user, using a self-signed JWT as the subject token (Sections 8.2, 11.2.1).
- A trading-style service passes order parameters (action, ticker, quantity) and a computed customer attribute in `tctx`, so downstream services can rely on them (Section 9.2.3).
- A deployment adds a TTS issuance policy so that only some workloads, such as the gateway, can obtain tokens that carry sensitive request context (Section 13.10).
- A transaction has to continue in another Trust Domain. The draft points to OAuth Identity and Authorization Chaining Across Domains instead of reusing the token (Section 14).

## Why This Matters Now

- **Trigger**: After a third WG Last Call on revision 11, opened on 4 August 2026, the WG state moved to "WG Consensus: Waiting for Write-Up" on 21 August 2026 (Datatracker history). The candidate note for this track mentions shepherd questions on error codes and IANA, but Datatracker has no shepherd write-up for the draft (checked 16 December 2026), so the questions below are this page's own reading of -11.
- **Source evidence**: The Datatracker states are "Active", "I-D Exists" and "WG Consensus: Waiting for Write-Up". The draft is Standards Track and was last issued on 30 July 2026 (revision 11, expiring 31 January 2027). No later revision exists.
- **Expected impact**: This is a projection, not something the draft states. If the draft is published, workload-identity and zero-trust deployments get one profile for carrying identity and context inside a Trust Domain. Implementers will have to pick up the `txntoken+jwt` type, three new token type URNs, the new claims `req_wl`, `tctx` and `rctx`, two new request parameters and a new HTTP header. Whatever changes the open questions cause would reach those implementers.

## What Changed

Revision 11 has no substantive change from revision 10. A diff of the two archived texts shows only the date moving from 29 July 2026 to 30 July 2026, the expiry from 30 January 2027 to 31 January 2027, the revision number, the table of contents, and the Document History. In the history, the second of two "Since Draft 08" headings becomes "Since Draft 09", and a new "Since Draft 10" entry reads "Fixed typo in document history".

There is no wire-format, requirement-level or IANA change, so there are no compatibility or migration concerns between revisions 10 and 11. The cumulative history lists earlier changes that a reader of older revisions should know about. Comparing the archived revisions: revision 09 made `request_context`, `request_details`, `tctx` and `rctx` RECOMMENDED instead of OPTIONAL, removed the rctx-specific claims (`req_ip`, `authn`), and dropped the rule that `iss` MUST be used when signing keys are not predetermined. Revision 07 renamed the `purp` claim to `scope`, and revision 04 renamed `azd` to `tctx`. The Document History files these changes under "Since Draft 08", "Since Draft 07", "Since Draft 06" and "Since Draft 04", so its headings do not always name the revision that carried a change.

## Technical Analysis

**Threat model.** The draft names compromised workloads, impersonation, parameter modification and theft of access tokens (Section 1). Its mitigations are short lifetime and a single-transaction binding (Sections 6, 7), signed context (Section 7), narrow scope (Sections 4.1, 13.6), and a rule that the Txn-Token MUST NOT contain the inbound access token (Section 13.4). The draft says replay is not prevented by the token itself (Section 13.1). It offers an optional single-use check on the `txn` value, and says this can be impractical when workload instances share no state (Section 13.2). Section 13.9 and Section 11.5 cover rogue-TTS risk, and Section 13.7 covers TTS discovery from a trusted configuration source.

**Protocol flow.** The request is an RFC 8693 token exchange to the OAuth token endpoint (Section 11.1). `subject_token_type` may be any RFC 8693 type except refresh tokens, plus `urn:ietf:params:oauth:token-type:self_signed`, `urn:ietf:params:oauth:token-type:unsigned_json` or a custom URN (Section 11.2). The self-signed JWT needs `iss`, `sub`, `aud` (the TTS identifier), `iat` and `exp` (Section 11.2.1). The unsigned JSON object needs only `sub` (Section 11.2.2). The TTS is authoritative for `rctx` and `tctx` content (Section 11.3). The response carries `issued_token_type` `urn:ietf:params:oauth:token-type:txn_token` and MUST NOT carry a refresh token (Section 11.4).

**Token format.** The JWT header `typ` MUST be `txntoken+jwt` (Section 9.1). Required body claims are `iat`, `aud`, `exp`, `txn`, `sub`, `scope` and `req_wl`. `iss` is optional, and `tctx` and `rctx` are RECOMMENDED (Section 9.2). Recipients MUST ignore claims they do not understand (Section 9.2).

**Replacement tokens.** A TTS that receives a Txn-Token as the `subject_token` may issue a replacement. It MUST NOT widen permitted actions, change `txn`, `sub` or `aud`, or replace an expired token, and it MUST keep the Call Chain (Section 13.15). The mechanism for keeping the Call Chain is out of scope.

**Interop implications.**

- The validation list in Section 12.2 names signature, `aud` and expiry. It does not include checking `typ`, which Section 9.1 requires to be `txntoken+jwt`. `typ` appears nowhere else in -11.
- `iss` is optional, so verifiers need another way to find signing keys (Sections 9.2, 13.16).
- Authorization policy is out of scope in several places (Sections 11.3, 12.2, 13.10), so interoperability of authorization behaviour depends on deployment agreement.
- Error responses defer to RFC 6749 Section 5.2 (Section 11.4). The draft defines no Txn-Token-specific error codes.

## Open Questions

- The draft defines no error codes of its own. Section 11.4 refers to RFC 6749 Section 5.2. Section 13.14 says the TTS MUST reject a request whose `subject_token` scope cannot be determined, and Section 13.6 says the TTS MUST ensure the requested scope is equal to or less than that of the `subject_token`. Which error a client receives is not stated.
- IANA Considerations (Section 16) register `tctx` and `rctx` as claims, but not `req_wl`, which Section 9.2 makes REQUIRED. The other REQUIRED claims are already in the IANA JWT Claims registry: `iat`, `aud`, `exp` and `sub` from RFC 7519, `txn` from RFC 8417 and `scope` from RFC 8693 (registry updated 10 December 2026). `req_wl` is in neither the registry nor Section 16.2, and the draft does not say whether that is intended. Likewise, Section 16 does not register the request parameters `request_context` and `request_details` (Section 11.1) in the OAuth Parameters registry, and neither is there today (registry updated 10 November 2026). Section 16.4 also gives its reference title for `[IANA.HTTP.FieldNames]` as "HTTP Authentication Schemes", which looks wrong.
- Cross-references look inconsistent. The `tctx` entry in Section 9.2 points to Section 9.2.2, which is Request Context, and the `rctx` entry points to Section 9.2.3, which is Transaction Context. Section 13.3 has an unclosed parenthesis in its reference to Section 11.2.
- The "Since Draft 08" history entry says that how multiple workloads appear in `req_wl` was clarified (issue #331). Revision 08 allowed several comma-separated workload identifiers in `req_wl`. Revision 09 removed that text, and Section 9.2 of -11 defines `req_wl` only as "a string value that identifies the workload that requested the Txn-Token". Whether one value can name several workloads is no longer stated.
- Section 13.15 requires the Call Chain to be maintained in replacement tokens, yet no claim or mechanism for it is defined.
- Replay protection is left to optional single-use checks (Section 13.2). The draft does not say how deployments without shared state should get comparable protection.
- Section 13.6 says the requested scope MUST be equal to or narrower than the original `subject_token` scope, while Section 9.2.1 says scope values may differ in meaning from external scopes. How a TTS compares the two is not specified.
- Section 13.5 is titled "Subject Token Types" but reads as a description, not a security consideration.
- Section 17.1 lists RFC 9068, RFC 9111 and RFC 9651 as normative references, but the body of -11 does not cite any of them. Each appears only in its own reference entry.

## Experiments

- [ ] Stand up a minimal TTS on top of an RFC 8693 implementation. Send a request with an access token as `subject_token` and check that the response has `token_type` `N_A`, the `issued_token_type` URN and no `refresh_token` (Sections 11.1, 11.4).
- [ ] Send each subject token type (access token, `self_signed`, `unsigned_json`, refresh token, unknown URN) and record which ones the TTS accepts and which error it returns (Sections 11.2, 13.3, 13.14).
- [ ] Pass a Txn-Token through three workloads in the `Txn-Token` header. Then try an expired token, a wrong `aud`, a wrong `typ` and a token sent as `Authorization: Bearer`, and see which ones each workload rejects (Sections 9.1, 12.1, 12.2).
- [ ] Replay one Txn-Token against two instances of a workload, with and without a shared `txn` store, to see how effective the single-use check of Section 13.2 is.

## Sources

- <https://datatracker.ietf.org/doc/draft-ietf-oauth-transaction-tokens/11/>
- <https://github.com/oauth-wg/oauth-transaction-tokens>
