# Deep Dive: OAuth Identity and Authorization Chaining Across Domains (draft-ietf-oauth-identity-chaining-17)

> In one line: a client in trust domain A uses OAuth 2.0 Token Exchange to get a JWT authorization grant from its own authorization server, then presents that grant to the authorization server in trust domain B as an RFC 7523 assertion to obtain an access token for a resource in B.

## What this is

A request often crosses several trust domains, each with its own OAuth 2.0 authorization server, and every resource server on the path needs to know who the user is, what was authorized and optionally which servers were called earlier (Section 1). The draft calls the preservation of this information "chaining". It defines a common pattern that combines OAuth 2.0 Token Exchange (RFC 8693) with the JWT Profile for OAuth 2.0 Client Authentication and Authorization Grants (RFC 7523). The client first obtains a JWT authorization grant from the authorization server in its own domain A through a profile of token exchange (Section 2.3). It then presents the grant as an assertion to the authorization server in domain B, which validates it and issues an access token (Section 2.4). The pattern relies on a trust relationship in which B trusts A's signing keys and A's authority to issue such grants (Section 2.1, step 5). The draft also registers one authorization server metadata parameter, `identity_chaining_requested_token_types_supported` (Section 3, Section 4.1).

## How it works

```mermaid
sequenceDiagram
    participant C as Client in domain A
    participant ASA as Authorization server A
    participant ASB as Authorization server B
    participant RS as Protected resource in domain B
    C->>C: Discover authorization server of domain B
    C->>ASA: Token exchange request with subject_token and resource or audience
    ASA-->>C: JWT authorization grant with aud set to authorization server B
    C->>ASB: Access token request with grant_type jwt-bearer and assertion
    ASB-->>C: Access token
    C->>RS: Access with the access token
```

1. The client in domain A discovers the authorization server of domain B, for example through `authorization_servers` in RFC 9728 metadata, a static mapping or other means (Section 2.2).
2. The client sends a token exchange request to the authorization server in domain A with a `subject_token`, and with `resource` or `audience` naming the authorization server in domain B. One of the two is REQUIRED (Section 2.3.1).
3. The authorization server in A applies policy, may add, remove or change claims (Section 2.3.2, Section 2.5), and returns a JWT authorization grant whose `aud` claim MUST identify the requested authorization server in B (Section 2.3.3).
4. The client sends the grant to the token endpoint of B with `grant_type` `urn:ietf:params:oauth:grant-type:jwt-bearer` and the grant as `assertion` (Section 2.4.1).
5. The authorization server in B validates the grant under Sections 3 and 3.1 of RFC 7523. It MUST check that `aud` names B by token endpoint or issuer identifier, and MUST deny the request if it cannot identify the subject (Section 2.4.2).
6. B returns an access token as in Section 5.1 of RFC 6749 (Section 2.4.3), and the client uses it at the protected resource in B.

## Use cases

- Preserving user context across multi-cloud and hybrid environments, where each workload can apply policy that takes the original user and the intermediaries into account (Appendix A.1).
- A continuous integration system that presents build identity, such as commit hashes or repository, to external resources protected by other authorization servers, instead of maintaining stored credentials (Appendix A.2).
- A partner dashboard calling a home devices company's Camera API, where the camera provider must independently verify that a permitted user authorized the request (Appendix A.3).
- Extending enterprise single sign-on to API access: a client exchanges an ID Token or SAML token from the enterprise identity provider for a grant to the SaaS authorization server, without an interactive delegated OAuth flow (Appendix A.4).
- Cross-domain API authorization: an email client exchanges an identity assertion from its identity provider for a grant, and uses it to get an access token for a third-party calendaring API without further user interaction (Appendix A.5).
- A resource server or an authorization server in domain A acting as the client toward domain B, including delegated key binding through DPoP or mutual TLS (Appendix B.1, B.2, B.3).

## Why This Matters Now

- **Trigger**: the draft is awaiting final approval, and a mailing-list report with a tested case says `aud` alone does not separate JWT authorization grants from access tokens, with suggested non-normative text (OAuth list, 1 December 2026).
- **Source evidence**: the IESG has approved the draft and it sits in the RFC Editor queue. The Datatracker states come from separate state machines: WG state "Submitted to IESG for Publication", IESG state "RFC Ed Queue", IANA review state "IANA OK - Actions Needed" (the IANA Considerations section describes the needed actions correctly), IANA action state "RFC-Ed-Ack" (IANA's actions are done and the RFC Editor has acknowledged them), and RFC Editor status "blocked: Final Approval Pending" (Datatracker, read 2 December 2026). Revision -17 is dated 19 July 2026. A message to the OAuth list on 1 December 2026 reports that a Keycloak 26.8.2 test accepted an access token with B's issuer as `aud` as a jwt-bearer assertion.
- **Expected impact**: if the text is changed, it would be non-normative (a caveat in Section 2.3.3 and a Security Considerations paragraph on explicit typing). Implementers of the receiving side in B may need to decide on their own whether to separate grants from other JWTs from A.

## What Changed

- Spec/document change summary: the Document History for -17 lists formatting changes to use backticks consistently, example consistency updates, and use of `<sourcecode>` instead of `<artwork>` for HTTP and JSON examples. In the diff, `aud`, `requested_cnf` and `cnf` lose their quotation marks. The examples now use concrete values: the grant carried in the Figure 3 token exchange response is signed with ES256 and carries only `alg` and `kid` in its header (the -16 example was an HS256 token with `typ` `JWT`), a new Figure 4 gives the example JWK of the authorization server in A, the assertion request in Figure 5 carries the same grant, and the response in Figure 6 holds an opaque access token instead of a JWT. The Figure 3 signature verifies against the Figure 4 key (checked here by verifying the ES256 signature over the grant's header and payload with the P-256 key in Figure 4). Figures from 4 onward are renumbered, and "[RFC 8693]" and "[RFC 7523]" become "[RFC8693]" and "[RFC7523]" in the diagrams. The expiry date moves from 28 December 2026 to 20 January 2027. No normative requirement changes: every sentence with a BCP 14 keyword reads the same in -16 and -17 once quotation marks and line breaks are ignored (checked here by joining the lines of the -16 and -17 plain-text drafts, removing quotation marks, splitting into sentences and comparing every sentence that contains an uppercase BCP 14 keyword; only the Document History differs).
- Compatibility or migration concerns: none arise from the diff. The reported `aud` and typing concern is about what the existing text leaves open, not about a change in -17.

## Technical Analysis

- Threat model implications:
  - Section 2.3.3 says the `aud` requirement is there to reduce misuse and to prevent clients from presenting access tokens as an authorization grant to B. The mailing-list report points out that this only holds if domain A never issues another JWT, signed with the same keys, whose `aud` is B's issuer or token endpoint, because Section 2.4.2 accepts either value. RFC 10070 (November 2026), which updates RFC 7523, keeps that choice for authorization grants: an authorization server "MAY be identified by either its issuer identifier or its token endpoint URL" (RFC 10070, Section 4). It requires the issuer as the sole `aud` and defines the explicit type `client-authentication+jwt` only for client authentication JWTs. The draft's normative reference is RFC 7523, not RFC 10070.
  - According to the message of 1 December 2026, the reporter ran Keycloak 26.8.2 with realms A and B on one instance, B trusting A as an OIDC identity provider. A client in A with an audience mapper adding B's issuer got an access token with `typ` `at+jwt` and `aud` equal to B's issuer. Presented to B as a jwt-bearer assertion, it was accepted and B issued an access token for the linked user. A second client with the same mapper and Keycloak's default `typ` `JWT` got the same result. An `at+jwt` token from a third client without the mapper, which had no `aud` claim, was rejected with "Invalid token audience". The reporter did not test the path where a client asks for such a token with `resource` under RFC 8707. A run on the same Keycloak version, recorded in `hands-on-log.md` (2 December 2026), got the same three results once the mapper token carried a single `aud`. With Keycloak's default full scope the token also carries `account`, and B rejects it with "Multiple audiences not allowed".
  - Section 2.3.3 recommends a single authorization server in `aud`, so that B cannot present the grant to a server in domain C. A multi-valued `aud` is allowed where trust relationships exist.
  - Section 5.3 says A can authenticate the client and check that it may present the `subject_token`, to limit lateral moves with a stolen token, and calls this a recommended measure where deployments can support it (lowercase, not a BCP 14 keyword). The reporter notes that this policy is not applied when A's token exchange is bypassed.
  - Section 5.5 treats the grant as a bearer token and lists short lifetime, single use and client authentication as mitigations. Section 5.4 says B SHOULD NOT issue refresh tokens in this flow.
- Protocol flow implications:
  - B must be able to identify the subject (Section 2.4.2). Section 2.5 allows subject identifier mapping in either the token exchange step or the assertion step, and leaves the claim representation undefined.
  - The grant may be obtained by other means than token exchange, but it MUST be used as described in Section 2.4 (Section 2).
  - Appendix B.3 describes delegated key binding by carrying a `requested_cnf` claim in the grant and a matching `cnf` claim in the access token. The draft gives this as an example ("can, for example, be accomplished").
- Interop concerns:
  - Section 2.3.1 requires one of `resource` or `audience` but does not say what happens when both are sent. Section 2.1 of RFC 8693, which applies here, says the two may be used together to indicate multiple target services. The draft does not say whether both must then name the same authorization server in B.
  - Section 2.4.2 accepts either the token endpoint or the issuer identifier as `aud`, so a receiving server's choice affects which A-issued tokens it accepts.
  - The draft itself does not define a `typ` value. Its profile draft-ietf-oauth-identity-assertion-authz-grant (-06, 31 October 2026) does: the `typ` of an ID-JAG MUST be `oauth-id-jag+jwt` (Section 3.1), the receiving server validates it (Section 4.4.1), and the media type is registered in Section 11.1.

## Open Questions

- Should Section 2.3.3 state that its `aud` protection depends on the authorization server in A not issuing other JWTs with the same audience, as the mailing-list message suggests? The material does not show a working group response.
- Should Security Considerations mention explicit typing (Section 3.11 of RFC 8725) again? The message proposes this and says it would bring RFC 8725 back as an informative reference. The text it refers to did exist: -04 (27 February 2025) added "It is RECOMMENDED that any profile or deployment-specific implementation adopt explicit typing" under Media Types in IANA Considerations, -09 (24 April 2026) softened it to "can adopt", and -14 (2 June 2026) removed the Media Types subsection (Section 4.2 in -13) together with RFC 8725, which -13 listed as a normative reference. The -14 Document History entry "Remove some extraneous text from IANA Considerations" covers this removal.
- Is it enough to leave typing to profiles, as the reporter acknowledges is possible?
- When a request carries both `resource` and `audience`, must they name the same authorization server in B, or may the grant then target several (Section 2.3.1, Section 2.1 of RFC 8693)?
- Section 2.3.3 requires `aud` to identify the requested server but only makes a single value RECOMMENDED. How should B treat a grant with several audiences?
- Appendix B.3 gives `requested_cnf` only as an example, with no definition or registration in this document.
- The format of transcribed claims is explicitly not defined (Section 2.5), so interoperability across domains depends on agreement outside the draft.
- The RFC Editor status is "blocked: Final Approval Pending" (Datatracker, 2 December 2026). Can the suggested text still go in at this stage, and would it need another round of working group or IESG review?

## Experiments

All three labs were run on Keycloak 26.8.2 on 2 December 2026. Steps, counts and the comparison with the list message are in `hands-on-log.md`; scripts and logs are in `vectors/`.

- [x] Lab 1: reproduce the reported test on two realms of one Keycloak 26.8.2 instance. Realm B trusts realm A as an OIDC identity provider and enables the JWT authorization grant for one client. In realm A, add an audience mapper for B's issuer, present the resulting access token to B as a jwt-bearer assertion, repeat with a client that uses the default `typ` `JWT`, and compare the results with a token that has no `aud` claim. Outcome: 5 of 8 presentations accepted. The `at+jwt` and `JWT` access tokens with B's issuer as `aud` were accepted and the token without `aud` was rejected, as in the message; an access token with B's token endpoint as `aud` and an ID token with B's issuer as `aud` were accepted too, and tokens with a second `aud` value were rejected.
- [x] Lab 2: with the same setup, check whether a client in A can obtain a token whose `aud` is B's issuer by sending `resource` (RFC 8707) in an ordinary token request. Record the `typ` header and `aud` of the result. The reporter did not test this path. Outcome: Keycloak 26.8.2 ignored `resource` in the password grant, the authorization code flow and token exchange, so this path gave no token with B as `aud`; token exchange also issued tokens with no `resource` or `audience` and with an unknown `resource`.
- [x] Lab 3: issue a grant with two audiences (B and C) and one with a single audience, then try replaying each at the other authorization server and replaying a single grant twice. Compare the results with Section 2.3.3 and Section 5.5. Outcome: 6 of 14 presentations accepted. B and C rejected two-audience grants outright, a grant for B was rejected at C and the reverse, and a second use failed with "Token reuse detected". A presentation that failed the audience check at C still used up the grant for B.

## Sources

- [draft-ietf-oauth-identity-chaining-17](https://datatracker.ietf.org/doc/draft-ietf-oauth-identity-chaining/17/)
- [OAUTH-WG: draft-ietf-oauth-identity-chaining-17: aud alone does not tell a grant from an access token for the same audience](https://mailarchive.ietf.org/arch/msg/oauth/nxVqVD0i1aJc2WLCDnlHI49k92c/) (1 December 2026)
- [draft-ietf-oauth-identity-chaining-13](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-chaining-13.txt) and [-14](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-chaining-14.txt), for the removed explicit typing text
- [RFC 10070: Updates to OAuth 2.0 JSON Web Token (JWT) Client Authentication and Assertion-Based Authorization Grants](https://www.rfc-editor.org/rfc/rfc10070)
- [draft-ietf-oauth-identity-assertion-authz-grant-06](https://datatracker.ietf.org/doc/draft-ietf-oauth-identity-assertion-authz-grant/06/)
