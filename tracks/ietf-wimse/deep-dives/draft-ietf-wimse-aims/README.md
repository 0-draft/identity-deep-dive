# Deep Dive: draft-ietf-wimse-aims-01 (AI Identity Management System)

> In one line: an informational WIMSE draft that treats an AI agent as a workload and shows how existing identifier, credential, OAuth and shared-signals specifications fit together into an "AIMS", with -01 adding text on policy-based systems, long-lived sessions, deprovisioning and sender-constrained tokens.

## What this is

AI agent projects have often built their own authentication and authorization schemes without reusing prior art (Section 1). This draft does not define a new protocol. It defines AIMS, the Agent Identity Management System, as a conceptual model of the functions needed to establish, maintain and evaluate the identity and permissions of an agent workload (Section 5). AIMS is a stack of eight components: identifier, credentials, provisioning, authentication, authorization, monitoring and remediation, policy, and compliance. An agent is a workload that loops between an LLM and a set of tools, services and resources (Section 4). The agent therefore gets a WIMSE identifier (which MAY be a SPIFFE ID), short-lived credentials, OAuth 2.0 access tokens for authorization, and shared-signals events for remediation. The draft's stated goals are to consolidate prior art and to identify gaps for future work (Section 1).

## How it works

```mermaid
sequenceDiagram
    participant P as Provisioning component
    participant A as AI Agent
    participant AS as Authorization Server
    participant T as Tool or Resource
    participant S as Signal transmitter
    P->>A: Issue short-lived credential after posture assessment
    A->>AS: Token request, client authentication with agent credential
    AS->>A: Access token
    A->>T: Request with access token, authenticated by mTLS, WPT or HTTP Message Signatures
    T->>AS: Token exchange or transaction token for internal calls
    S->>A: Revocation or risk signal over SSF
    S->>T: Revocation or risk signal over SSF
    A->>P: Renew credential before expiry
```

1. A provisioning component assesses the agent's posture and issues a short-lived credential bound to the agent's WIMSE identifier (Section 7, Section 8).
2. The agent authenticates to the authorization server with that credential, not with a static client secret, and obtains an access token through the Authorization Code Grant (user delegation), the Client Credentials Grant or the JWT Authorization Grant (own authority) (Section 10.5.1, Section 10.5.2).
3. The agent calls a tool or resource and authenticates at the transport layer (mTLS) or the application layer (WIMSE Proof Tokens or HTTP Message Signatures) (Section 9). The access token may be sender-constrained with certificate binding or DPoP (Section 10.4).
4. Inside a tool or invoked agent made of several microservices, the access token is exchanged for a transaction token so that the access token is not passed around (Section 10.6, Section 10.9). For another trust domain, OAuth identity and authorization chaining is used (Section 10.7).
5. Participants MAY subscribe to events through the OpenID Shared Signals Framework and its profiles. On a relevant signal the recipient SHOULD attenuate access, and revoked or downgraded authorization MUST be enforced without undue delay (Section 11).
6. The agent's credentials are renewed before expiry. When an agent is retired, renewal stops and, where needed, status changes are signalled to relying parties and to issuers of derived credentials (Section 8).

## Use cases

- An enterprise runs agents that act on behalf of a signed-in user. The user approves access through the Authorization Code Grant, and the agent authenticates to the authorization server with its workload credential (Section 10.5.1).
- A batch job or another agent invokes an agent that acts as an OAuth protected resource (Section 10.5.3).
- An agent behind proxies, API gateways or a service mesh cannot rely on end-to-end mTLS and uses WIMSE Proof Tokens or HTTP Message Signatures instead (Section 9.1.1, Section 9.2).
- A tool built from several microservices uses transaction tokens inside, and uses identity and authorization chaining to reach a resource protected by a different authorization server (Section 10.6, Section 10.7, Section 10.9).
- An operator wires an agent fleet to shared-signals events so that a posture change or session revocation terminates or down-scopes running sessions, and keeps tamper-evident audit logs for later review (Section 9.3, Section 11, Section 13).

## Why This Matters Now

- **Trigger**: a concrete informative example for Section 10.4 was proposed and AIMS was named as the answer on agent scope (from `subject.json`). The mail material staged for this dive concerns Sections 11 and 13 and AMEP; it does not show the Section 10.4 proposal (see Open Questions).
- **Source evidence**: -01 (2 November 2026) adds Section 9.3 (long-lived sessions and streams), Section 10.4 (policy-based systems), an explicit deprovisioning phase in Section 8 and a paragraph on identifier lifecycle in Section 6. A review thread on the WIMSE list, dated 29 November to 1 December 2026, asks for audit changes in Sections 11 and 13, and one participant has opened pull request 188 with proposed text.
- **Expected impact**: AIMS is Informational, so it creates no new wire format. Its effect is to fix which existing specifications the working group points to for agent authentication, authorization and audit, and which gaps it lists for later work. The draft is a work in progress and expires on 6 May 2027.

## What Changed

- Spec/document change summary:
  - Section 6 adds that credentials expire while the identifier persists, that a retired agent's identifier must not be reassigned, and that records referencing it stay interpretable for the retention period.
  - Section 8 adds that provisioning-time posture assessment does not show the posture at request time. It names two approaches: shorter credential lifetimes, and Section 11 eventing to revoke or down-scope. It also adds Deprovisioning as a third phase.
  - Section 9.3 is new: a session is authenticated at establishment, authorization is bounded by the credential or token lifetime, the accepting party re-validates on expiry, and both act on revocation or risk signals by terminating or down-scoping the session.
  - Section 10.4 is new and renumbers the later Section 10 subsections. It treats the access token as one input to a policy-based decision and says a common policy language is not required across trust domains. It points to the OpenID AuthZEN Authorization API for an external policy decision point. It adds sender-constrained tokens through RFC 8705 and DPoP (RFC 9449).
  - Section 10.6 adds that the scope at each exchange never exceeds that of the presented token and that the authorization server or transaction token service makes the final decision. It replaces the earlier "MAY be used to obtain an access token" sentence with a pointer to cross-domain access in Section 10.7.
  - Section 11 now names the Workload Identity Security Events (WISE) profile among the SSF profiles.
  - Section 4 adds a note that Figure 1 applies equally to request/response and streaming interactions.
  - The term AIMS is reused in place of "Agent Identity Management System" in several places.
- Compatibility or migration concerns:
  - Section numbers after 10.3 moved by one (10.4 to 10.5 and so on), and external references to old numbers will point at the wrong section. The mail thread already cites Section 10.8 and Section 10.9 using the -01 numbering.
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
  - The draft is a composition of existing specifications. Its normative language is limited to a few points, such as exactly one WIMSE identifier per agent (Section 6), the audit minimum fields and tamper evidence (Section 11), and the bound-to-grant rule for confirmations (Section 10.8).
  - Deprovisioning specifies only the minimum (stop renewal) and a signalling duty when earlier effect is needed. It does not name the signalling mechanism, though Section 11 names SSF profiles (Section 8).
  - Section 9.3 allows WPTs for per-message proof of possession in a session. Section 9.2.1 says the WPT draft defines an HTTP binding and that the core format is protocol-agnostic. How a WPT is carried in a stream is not described here.
- Interop concerns:
  - The audit list in Section 11 is a minimum, and the mail thread shows reviewers asking for the executed action, the grant relied on, timing information and the source of each record. None of these is in -01.
  - Several dependencies are Internet-Drafts or OpenID drafts under change (Section 18.1), so a profile built on AIMS must pin revisions.
  - Cross-domain access depends on drafts for identity chaining, the Identity Assertion JWT Authorization Grant and the transaction token authorization grant profile (Section 10.7).

## Open Questions

- Section 10.4: the mail staged for this dive does not show the proposed informative example for Section 10.4 or the discussion naming AIMS as the answer on agent scope. The reviewer should find that thread.
- Section 11 and Section 13: reviewers on the list propose adding the executed action as reported by the resource, a reference to the grant relied on, timing information, and a rule that missing evidence is not reported as compliance. Pull request 188 carries proposed text for Section 11 and Section 13, and its content and outcome are not shown here.
- Section 11 (mail): whether reports sharing a collector, or not identifying their source, count as independent corroboration is under discussion. Whether the draft should say so or leave it to deployment audit policy is open.
- Section 10.8: whether an approval should bind the specific operation (for example a call digest or CIBA binding message) is raised in the mail. The draft says only that confirmations must be bound to a verifiable grant, and its own note says CIBA does not map well to confirmation mid-execution.
- Section 8: deprovisioning says the issuer signals status changes to relying parties and derived-credential issuers, but gives no mechanism or format.
- Section 9.3: no bound on session lifetime or on the interval between re-validations, and no description of WPT use over non-HTTP streams.
- Section 6: the registry or namespace for identifiers and the retention period for retired identifiers are left out of scope, so non-reuse depends on each deployment.
- Section 10.4: the sender-constraining text sits in the same section as policy-based systems and AuthZEN, and one sentence in the first paragraph reads as a fragment. Whether this is an editing slip is not known.
- Section 18.1: the OpenID WISE profile is cited at draft 03 as a normative reference. Whether a normative dependency on a draft profile is intended is not said.

## Experiments

- [ ] Lab 1: provision a SPIFFE workload credential (JWT-SVID or WIT-SVID) for a test agent, use it for client authentication to a test authorization server as in Section 10.5.2, then stop renewal and measure how long a relying party keeps accepting the last credential (Section 8 deprovisioning).
- [ ] Lab 2: open a long-lived streaming connection authenticated at start, let the access token expire, send an SSF revocation event, and record whether the accepting party terminates or down-scopes the session and how long that takes (Section 9.3, Section 11).
- [ ] Lab 3: chain an access token to a transaction token and then to a token for a second authorization server, and check that no token carries a wider scope than the one presented to obtain it (Section 10.6, Section 10.7).

## Sources

- [draft-ietf-wimse-aims-01](https://datatracker.ietf.org/doc/draft-ietf-wimse-aims/01/)
- [WIMSE list: Re: Review of draft-ietf-wimse-aims-01, Sections 11 and 13 (collector and shared-source reply)](https://mailarchive.ietf.org/arch/msg/wimse/2K0CDgtNy2eAnBsJRJp4hhK44ig/)
- [WIMSE list: same thread, source identification text](https://mailarchive.ietf.org/arch/msg/wimse/NxzzSYIOSUaCsLj_ZsbBmPQLhgU/)
- [WIMSE list: same thread, pull request 188 announcement](https://mailarchive.ietf.org/arch/msg/wimse/K9JZTvZKpgVPLwhpUkynSXkeeK8/)
- [Pull request 188 on draft-ietf-wimse-aims](https://github.com/ietf-wg-wimse/draft-ietf-wimse-aims/pull/188)
