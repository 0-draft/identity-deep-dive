# Deep Dive: draft-ietf-wimse-aims-01 (AI Identity Management System)

> In one line: an informational WIMSE draft that treats an AI agent as a workload and shows how existing identifier, credential, OAuth and shared-signals specifications fit together into an "AIMS", with -01 adding text on policy-based systems, long-lived sessions, deprovisioning and sender-constrained tokens.

## What this is

AI agent projects have often built their own authentication and authorization schemes without reusing prior art (Section 1). This draft does not define a new protocol. It defines AIMS, the Agent Identity Management System, as a conceptual model of the functions needed to establish, maintain and evaluate the identity and permissions of an agent workload (Section 5). AIMS has eight components: identifier, credentials, provisioning, authentication, authorization, observability and remediation, policy, and compliance (Section 5, Figure 2). An agent is a workload that loops between an LLM and a set of tools, services and resources (Section 4). The agent therefore gets a WIMSE identifier (which MAY be a SPIFFE ID), short-lived credentials, OAuth 2.0 access tokens for authorization, and shared-signals events for remediation. The draft's stated goals are to consolidate prior art and to identify gaps for future work (Section 1).

## How it works

The draft does not define one end-to-end flow. The diagram combines mechanisms from Sections 8, 9, 10 and 11 into one picture, and each step below names the section it comes from.

```mermaid
sequenceDiagram
    participant P as Provisioning component
    participant A as AI Agent
    participant AS as Authorization server or token service
    participant T as Tool or Resource
    participant S as Signal transmitter
    P->>A: Issue short-lived credential after posture assessment
    A->>AS: Token request, client authentication with agent credential
    AS->>A: Access token
    A->>T: Request with access token, authenticated by mTLS, WPT or HTTP Message Signatures
    T->>AS: Exchange access token for a transaction token
    S->>A: Revocation or risk signal over SSF
    S->>T: Revocation or risk signal over SSF
    A->>P: Renew credential before expiry
```

1. A provisioning component assesses the agent's posture and issues a short-lived credential bound to the agent's WIMSE identifier (Section 7, Section 8).
2. The agent authenticates to the authorization server with that credential, not with a static client secret, and obtains an access token through the Authorization Code Grant (user delegation), the Client Credentials Grant or the JWT Authorization Grant (own authority) (Section 10.5.1, Section 10.5.2).
3. The agent calls a tool or resource and authenticates at the transport layer (mTLS) or the application layer (WIMSE Proof Tokens or HTTP Message Signatures) (Section 9). The access token may be sender-constrained with certificate binding or DPoP (Section 10.4).
4. Inside a tool or invoked agent made of several microservices, the access token can be exchanged with a transaction token service for a transaction token so that the access token is not passed around (Section 10.6, Section 10.9). For another trust domain, OAuth identity and authorization chaining is used (Section 10.7).
5. Participants MAY subscribe to events through the OpenID Shared Signals Framework and its profiles. On a relevant signal the recipient SHOULD attenuate access, and revoked or downgraded authorization MUST be enforced without undue delay (Section 11).
6. The agent's credentials are renewed before expiry. When an agent is retired, renewal stops and, where needed, status changes are signalled to relying parties and to issuers of derived credentials (Section 8).

## Use cases

- An enterprise runs agents that act on behalf of a signed-in user. The user approves access through the Authorization Code Grant, and the agent authenticates to the authorization server with its workload credential (Section 10.5.1).
- A batch job or another agent invokes an agent that acts as an OAuth protected resource (Section 10.5.3).
- An agent behind proxies, API gateways or a service mesh cannot rely on end-to-end mTLS and uses WIMSE Proof Tokens or HTTP Message Signatures instead (Section 9.1.1, Section 9.2).
- A tool built from several microservices uses transaction tokens inside, and uses identity and authorization chaining to reach a resource protected by a different authorization server (Section 10.6, Section 10.7, Section 10.9).
- An operator wires an agent fleet to shared-signals events so that a posture change or session revocation terminates or down-scopes running sessions, and keeps tamper-evident audit logs for later review (Section 9.3, Section 11, Section 13).

## Why This Matters Now

- **Trigger**: on 30 November 2026 a participant on the WIMSE list proposed a short non-normative example for Section 10.4: the receiving service checks that the evidence it holds applies to the operation it is about to execute. A reply on 1 December called Section 10.4 a good home for it as an informative example. In a separate thread asking whether agent identity trust verification is in WIMSE scope, Pieter Kasselman had asked what "trust verification" means, and on 1 December replied that if it means the agent authenticating with its own credentials before an authorization policy decides on access, plenty of existing standards cover it, some described in AIMS.
- **Source evidence**: -01 (2 November 2026) adds Section 9.3 (long-lived sessions and streams), Section 10.4 (policy-based systems), an explicit deprovisioning phase in Section 8 and a paragraph on identifier lifecycle in Section 6. A review thread on the WIMSE list, dated 29 November to 1 December 2026, asks for audit changes in Sections 11 and 13, and one participant opened pull request 188 with proposed text on 1 December 2026.
- **Expected impact**: AIMS is Informational and defines no new protocol (Abstract, Section 1), and it has no IANA actions (Section 16). Its effect is to fix which existing specifications the working group points to for agent authentication, authorization and audit, and which gaps it lists for later work. The draft is a work in progress and expires on 6 May 2027.

## What Changed

- Spec/document change summary:
  - Section 6 adds that credentials expire while the identifier persists, that a retired agent's identifier must not be reassigned, and that records referencing it stay interpretable for the retention period.
  - Section 8 adds that provisioning-time posture assessment does not show the posture at request time. It names two approaches: shorter credential lifetimes, and Section 11 eventing to revoke or down-scope. It also adds Deprovisioning as a third phase.
  - Section 9.3 is new: a session is authenticated at establishment, authorization is bounded by the credential or token lifetime, the accepting party re-validates on expiry, and both act on revocation or risk signals by terminating or down-scoping the session.
  - Section 10.4 is new and renumbers the later Section 10 subsections. Where the token's claims are not enough, it treats the access token as one input to a policy-based decision, and it says a common policy language is not required across trust domains. It points to the OpenID AuthZEN Authorization API for an external policy decision point. Its last paragraph adds sender-constrained tokens through RFC 8705 and DPoP (RFC 9449). Section 10.3 now refers to Section 10.4 for the other inputs.
  - Section 10.6 (Section 10.5 in -00) adds that the scope at each exchange never exceeds that of the presented token and that the authorization server or transaction token service makes the final decision. The closing sentence of -00 said a transaction token MAY be used to obtain an access token through token exchange. -01 restates it with a lowercase "may" and adds a sentence pointing to Section 10.7 for a service in another trust domain. The editor's resolution comment on issue 126 (31 October 2026) describes both changes.
  - Section 11 now names the Workload Identity Security Events (WISE) profile among the SSF profiles.
  - Section 4 adds a note that Figure 1 applies equally to request/response and streaming interactions.
  - Sections 5 and 8 use the term AIMS in place of "Agent Identity Management System", and Section 12 adds "within an AIMS implementation".
- Compatibility or migration concerns:
  - Section numbers after 10.3 moved by one (10.4 to 10.5 and so on), and external references to old numbers will point at the wrong section. The review on the WIMSE list already cites Section 10.8 (Human in the Loop) and Section 10.9 (Tool-to-Service Access) by their -01 numbers.
  - Reference labels changed: `OpenIDConnect.CIBA` to `CIBA`, `OpenIDConnect.FAPI` to `FAPI`, `OpenIDConnect.Discovery` to `OIDC.Discovery`, and `OpenIDConnect.AuthZEN` to `AuthZEN-API`.
  - Dependencies moved to newer revisions, among them draft-ietf-oauth-identity-assertion-authz-grant-06, draft-ietf-oauth-spiffe-client-auth-03, draft-ietf-wimse-workload-creds-03, draft-ietf-wimse-http-signature-08 and draft-ietf-wimse-identifier-04. A new normative reference points to the OpenID WISE profile, draft 03.

## Technical Analysis

- Threat model implications:
  - Credential theft: credentials SHOULD be short-lived and MUST carry an expiry. Static API keys are called an antipattern, and the LLM MUST NOT have access to agent credentials, which addresses prompt-injection disclosure (Section 7, Section 8).
  - Relay and replay: application-layer authentication has no channel binding, so implementations MUST consider relay and replay. The draft lists short lifetimes, audience restrictions, nonce or identifier checks and request binding as mitigations (Section 9.2.3).
  - Token theft: sender-constraining with certificate-bound tokens or DPoP is described in Section 10.4. Transaction tokens avoid passing access tokens between microservices (Section 10.6), and forwarding an agent's access token from a tool to downstream services is called an anti-pattern (Section 10.9).
  - Stale authorization: Section 9.3 and Section 11 rely on expiry, re-validation and signals. The text does not give a maximum session length or a revocation latency bound beyond "without undue delay".
  - Confirmation bypass: local UI confirmation alone MUST NOT be treated as authorization (Section 10.8).
- Protocol flow implications:
  - The draft is a composition of existing specifications, but it still uses BCP 14 keywords in many sections (6 to 8, several subsections of 10, and 11 to 13); the new Sections 9.3 and 10.4 use none. The MUST-level ones include exactly one WIMSE identifier per agent (Section 6), no LLM access to credentials (Section 8), resource servers using the `client_id` and `sub` identifiers (Section 10.3), confirmations bound to a verifiable grant (Section 10.8), and the audit minimum fields and tamper evidence (Section 11).
  - Deprovisioning specifies the minimum (stop renewal) and says that, when earlier effect is needed, the issuer signals the status change. It does not name the signalling mechanism, though Section 11 names SSF profiles (Section 8).
  - Section 9.3 allows WPTs for per-message proof of possession in a session. Section 9.2.1 says the WPT draft defines an HTTP binding and that the core format is protocol-agnostic. How a WPT is carried in a stream is not described here.
- Interop concerns:
  - The audit list in Section 11 is a minimum, and the mail thread shows reviewers asking for the executed action, the grant relied on, timing information and the source of each record. -01 requires a timestamp but says nothing about its source or clock skew, and it has none of the other three.
  - Several dependencies are Internet-Drafts or OpenID drafts under change (Section 18.1), so a profile built on AIMS must pin revisions.
  - Cross-domain access depends on drafts for identity chaining, the Identity Assertion JWT Authorization Grant and the transaction token authorization grant profile (Section 10.7).

## Open Questions

- Section 10.4: whether the draft takes the proposed non-normative example, in which the receiving service checks that the evidence it holds applies to the operation it is about to execute, and whether the example separates a proved mismatch from a confirmation the service cannot obtain, as a reply asked.
- Section 11 and Section 13: reviewers on the list propose adding the executed action as reported by the resource, a reference to the grant relied on, timing information, and a rule that missing evidence is not reported as compliance. Pull request 188 (opened 1 December 2026, still open on 2 December) adds narrower text: in Section 11, that a completeness claim depends on what was captured and available and that audit records should identify the collector or upstream record behind each report; in Section 13, that the absence of a record supports a finding that an action did not occur only if the action would have been captured and visible. It does not add the executed action, the grant reference or timing.
- Section 11 (mail): pull request 188 says two reports derived from the same capture are not independent observations for that claim, and that independence is unestablished when the sources are unknown. One reply suggests leaving to deployment audit policy which kinds of observation count as independent. Whether the draft takes this text is open.
- Section 10.8: whether an approval should bind the specific operation (for example a call digest or CIBA binding message) is raised in the mail. The draft says only that confirmations must be bound to a verifiable grant, and its own note says CIBA does not map well to confirmation mid-execution.
- Section 8: deprovisioning says the issuer signals status changes to relying parties and derived-credential issuers, but gives no mechanism or format.
- Section 9.3: no bound on session lifetime or on the interval between re-validations, and no description of WPT use over non-HTTP streams.
- Section 6: the registry or namespace for identifiers and the retention period for retired identifiers are left out of scope, so non-reuse depends on each deployment.
- Section 8: the lead-in still says provisioning "typically includes two phases" and then lists three, with Deprovisioning as the third. The editor's copy on GitHub has not changed since -01.
- Section 18.1: A2A, ACP and AP2 are listed as normative references, but no section of -01 (or -00) cites them. The OpenID WISE profile is cited at draft 03 as a normative reference.

## Experiments

- [ ] Lab 1: provision a SPIFFE workload credential (JWT-SVID or WIT-SVID) for a test agent, use it for client authentication to a test authorization server as in Section 10.5.2, then stop renewal and measure how long a relying party keeps accepting the last credential (Section 8 deprovisioning).
- [ ] Lab 2: open a long-lived streaming connection authenticated at start, let the access token expire, send an SSF revocation event, and record whether the accepting party terminates or down-scopes the session and how long that takes (Section 9.3, Section 11).
- [ ] Lab 3: chain an access token to a transaction token and then to a token for a second authorization server, and check that no token carries a wider scope than the one presented to obtain it (Section 10.6, Section 10.7).

## Sources

- [draft-ietf-wimse-aims-01](https://datatracker.ietf.org/doc/draft-ietf-wimse-aims/01/)
- [Issue 126 on draft-ietf-wimse-aims (transaction token circularity, with the editor's resolution comment)](https://github.com/ietf-wg-wimse/draft-ietf-wimse-aims/issues/126)
- [WIMSE list: AIMS Section 10.4: operation-bound evidence at the receiving service (proposal, 30 November 2026)](https://mailarchive.ietf.org/arch/msg/wimse/9807TppnXytiXtYlj37KNYxGF2s/)
- [WIMSE list: same thread, reply on the informative example (1 December 2026)](https://mailarchive.ietf.org/arch/msg/wimse/z4s3yT-DoyS7_sqeiij-RmSY_vM/)
- [WIMSE list: Re: Is AI Agent identity trust verification in scope for WIMSE? (reply pointing to AIMS)](https://mailarchive.ietf.org/arch/msg/wimse/aTVdSo3_unmKSD5tV2iWBudo05U/)
- [WIMSE list: Review of draft-ietf-wimse-aims-01, Sections 11 and 13 (original review, 29 November 2026)](https://mailarchive.ietf.org/arch/msg/wimse/XkAXY5pFBD6lmudQiuPI__eQe_I/)
- [WIMSE list: Re: Review of draft-ietf-wimse-aims-01, Sections 11 and 13 (collector and shared-source reply)](https://mailarchive.ietf.org/arch/msg/wimse/2K0CDgtNy2eAnBsJRJp4hhK44ig/)
- [WIMSE list: same thread, source identification text](https://mailarchive.ietf.org/arch/msg/wimse/NxzzSYIOSUaCsLj_ZsbBmPQLhgU/)
- [WIMSE list: same thread, pull request 188 announcement](https://mailarchive.ietf.org/arch/msg/wimse/K9JZTvZKpgVPLwhpUkynSXkeeK8/)
- [Pull request 188 on draft-ietf-wimse-aims](https://github.com/ietf-wg-wimse/draft-ietf-wimse-aims/pull/188)
