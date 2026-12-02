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

- Preserving user context across multi-cloud and hybrid environments, where each workload applies policy using the original user and the intermediaries (Appendix A.1).
- A continuous integration system that presents build identity, such as commit hashes or repository, to external resources protected by other authorization servers, instead of maintaining stored credentials (Appendix A.2).
- A partner dashboard calling a home devices company's Camera API, where the camera provider must independently verify that a permitted user authorized the request (Appendix A.3).
- Extending enterprise single sign-on to API access: a client exchanges an ID Token or SAML assertion from the enterprise identity provider for a grant to the SaaS authorization server, without an interactive flow (Appendix A.4, A.5).
- A resource server or an authorization server in domain A acting as the client toward domain B, including delegated key binding through DPoP or mutual TLS (Appendix B.1, B.2, B.3).

## Why This Matters Now

- **Trigger**: the draft is awaiting final approval, and a mailing-list report with a tested case says `aud` alone does not separate JWT authorization grants from access tokens, with suggested non-normative text (`subject.json`).
- **Source evidence**: the datatracker states listed in `subject.json` include "RFC Ed Queue", "Submitted to IESG for Publication" and "Blocked" (the material does not explain how these relate). Revision -17 is dated 19 July 2026. The mailing-list message reports that a Keycloak 26.8.2 test accepted an access token with B's issuer as `aud` as a jwt-bearer assertion.
- **Expected impact**: if the text is changed, it would be non-normative (a caveat in Section 2.3.3 and a Security Considerations paragraph on explicit typing). Implementers of the receiving side in B may need to decide on their own whether to separate grants from other JWTs from A.

## What Changed

- Spec/document change summary: the Document History for -17 lists formatting changes to use backticks consistently, example consistency updates, and use of `<sourcecode>` instead of `<artwork>` for HTTP and JSON examples. In the diff, `aud` and `requested_cnf` lose their quotation marks in places. The examples now use concrete values: an ES256-signed grant in Figure 3, a new example JWK for the authorization server in A (Figure 4), the same grant in the assertion request (Figure 5) and an opaque access token in the response (Figure 6). Figures are renumbered and "[RFC 8693]" becomes "[RFC8693]" in diagrams. The expiry date moves from 28 December 2026 to 20 January 2027. The diff shows no change to a normative requirement.
- Compatibility or migration concerns: none arise from the diff. The reported `aud` and typing concern is about what the existing text leaves open, not about a change in -17.

## Technical Analysis

- Threat model implications:
  - Section 2.3.3 says the `aud` requirement is there to reduce misuse and to prevent clients from presenting access tokens as an authorization grant to B. The mailing-list report points out that this only holds if domain A never issues another JWT, signed with the same keys, whose `aud` is B's issuer or token endpoint, because Section 2.4.2 accepts either value.
  - The reporter tested the case where an administrator adds the audience through a mapper: Keycloak in B accepted an `at+jwt` access token with `aud` equal to B's issuer as a jwt-bearer assertion and issued an access token for the linked user. A token without that audience was rejected with "Invalid token audience". The path where a client asks for such a token with `resource` under RFC 8707 was not tested. These results come from one message and have not been reproduced here.
  - Section 2.3.3 recommends a single authorization server in `aud`, so that B cannot present the grant to a server in domain C. A multi-valued `aud` is allowed where trust relationships exist.
  - Section 5.3 recommends that A authenticate the client and check it may present the `subject_token`, to limit lateral moves with a stolen token. The reporter notes that this policy is not applied when A's token exchange is bypassed.
  - Section 5.5 treats the grant as a bearer token and lists short lifetime, single use and client authentication as mitigations. Section 5.4 says B SHOULD NOT issue refresh tokens in this flow.
- Protocol flow implications:
  - B must be able to identify the subject (Section 2.4.2). Section 2.5 allows subject identifier mapping in either the token exchange step or the assertion step, and leaves the claim representation undefined.
  - The grant may be obtained by other means than token exchange, but it MUST be used as described in Section 2.4 (Section 2).
  - Appendix B.3 describes delegated key binding by carrying a `requested_cnf` claim in the grant and a matching `cnf` claim in the access token. The draft gives this as an example ("can, for example, be accomplished").
- Interop concerns:
  - Which of `resource` and `audience` the authorization server in A honors when both are sent is not stated (Section 2.3.1).
  - Section 2.4.2 accepts either the token endpoint or the issuer identifier as `aud`, so a receiving server's choice affects which A-issued tokens it accepts.
  - The reporter notes that a profile, draft-ietf-oauth-identity-assertion-authz-grant, already uses `typ` `oauth-id-jag+jwt`. The draft itself does not define a `typ` value.

## Open Questions

- Should Section 2.3.3 state that its `aud` protection depends on the authorization server in A not issuing other JWTs with the same audience, as the mailing-list message suggests? The material does not show a working group response.
- Should Security Considerations mention explicit typing (Section 3.11 of RFC 8725), which would also require RFC 8725 as an informative reference? The message says explicit typing text was dropped in -14, but the Document History for -14 says only "Remove some extraneous text from IANA Considerations", and the entry for -04 says "Added text to recommend use of explicit typing".
- Is it enough to leave typing to profiles, as the reporter acknowledges is possible?
- What happens when a request carries both `resource` and `audience` (Section 2.3.1)?
- Section 2.3.3 requires `aud` to identify the requested server but only RECOMMENDS a single value. How should B treat a grant with several audiences?
- Appendix B.3 gives `requested_cnf` only as an example, with no definition or registration in this document.
- The format of transcribed claims is explicitly not defined (Section 2.5), so interoperability across domains depends on agreement outside the draft.
- The datatracker states in `subject.json` include both "Blocked" and "RFC Ed Queue". The material does not say what is blocked.

## Experiments

- [ ] Lab 1: reproduce the reported test on two realms of one Keycloak instance. Realm B trusts realm A as an OIDC identity provider and enables the JWT authorization grant for one client. In realm A, add an audience mapper for B's issuer, present the resulting access token to B as a jwt-bearer assertion, and compare the result with a token that has no such `aud`.
- [ ] Lab 2: with the same setup, check whether a client in A can obtain a token whose `aud` is B's issuer by sending `resource` (RFC 8707) in an ordinary token request. Record the `typ` header and `aud` of the result. The reporter did not test this path.
- [ ] Lab 3: issue a grant with two audiences (B and C) and one with a single audience, then try replaying each at the other authorization server and replaying a single grant twice. Compare the results with Section 2.3.3 and Section 5.5.

## Sources

- [draft-ietf-oauth-identity-chaining-17](https://datatracker.ietf.org/doc/draft-ietf-oauth-identity-chaining/17/)
- [OAUTH-WG: draft-ietf-oauth-identity-chaining-17: aud alone does not tell a grant from an access token for the same audience](https://mailarchive.ietf.org/arch/msg/oauth/nxVqVD0i1aJc2WLCDnlHI49k92c/)
