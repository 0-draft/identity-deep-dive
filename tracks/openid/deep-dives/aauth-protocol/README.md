# Deep Dive: openid/aauth-protocol

> In one line: the AAuth Protocol 1.0 draft defines agent-to-resource authorization and identity claim retrieval in five access modes, built on OpenID Signature Keys for HTTP Message Signatures and key discovery.

## What this is

- The repository holds the AAuth Protocol 1.0 draft specification, worked on by the OpenID Foundation AAuth Working Group. It was contributed as draft-hardt-oauth-aauth-protocol-11.
- The README describes the protocol as an authorization protocol for agent-to-resource authorization and identity claim retrieval.
- It supports five resource access modes: agent identity, resource-managed (two-party), person identity, PS authorization (three-party) and federated authorization (four-party). Agent governance is an orthogonal layer.
- It builds on OpenID Signature Keys for HTTP Message Signatures and key discovery.
- The staged material is only the README and a list of recent pull request titles. It does not include the specification text, so the message formats, the meaning of "PS" and the governance layer are not described here.

## How it works

The staged material does not include the protocol flow. The diagram below shows only what the README states: the five access modes, all resting on OpenID Signature Keys.

```mermaid
flowchart TD
    Spec[AAuth Protocol 1.0] --> Modes[Five resource access modes]
    Modes --> M1[Agent identity]
    Modes --> M2[Resource-managed, two-party]
    Modes --> M3[Person identity]
    Modes --> M4[PS authorization, three-party]
    Modes --> M5[Federated authorization, four-party]
    Spec --> Gov[Agent governance, orthogonal layer]
    Spec --> Sig[Builds on OpenID Signature Keys]
```

1. The specification defines an authorization protocol between an agent and a resource, with identity claim retrieval.
2. The access modes differ in how many parties take part (two, three or four) and in whether an agent or a person is identified.
3. Requests rely on OpenID Signature Keys for HTTP Message Signatures and key discovery.
4. Agent governance applies on top of any mode.
5. The exact messages, endpoints and claims are not in the staged material and need to be read from the published draft.

## Use cases

- An agent calls a resource that decides access on its own (the two-party, resource-managed mode).
- A resource needs to learn who the agent is (agent identity mode) or who the person behind it is (person identity mode).
- A resource defers the decision to a third party (the PS authorization mode, three-party) or to a federation of parties (four-party). The README does not say what PS stands for.
- An operator wants to apply governance rules to agents across modes (the orthogonal governance layer). The README does not describe what governance covers.

## Why This Matters Now

- **Trigger**: the repository `openid/aauth-protocol` was picked as a candidate for a deep dive. `subject.json` gives no further reason (`ai_note` is empty).
- **Source evidence**: the README states the draft is worked on by the OpenID Foundation AAuth Working Group and was contributed as draft-hardt-oauth-aauth-protocol-11. Open pull requests are #24, #36, #32 and #23.
- **Expected impact**: if the work progresses, implementers of agent clients and resource servers would have a standard way to authorize agents. The material does not show adoption or schedule, so this is an expectation, not a finding.

## What Changed

- Spec/document change summary: no revision diff is staged. The recent pull requests are #22 "AAuth Protocol 1.0 – draft 00" (merged), #19 "Incorporate resolved issues from dickhardt/AAuth" (merged), #26 "Agent-asserted content read by an automated Supervisor" (closed), and open ones: #24 "Grease members in a JWKS", #36 "Simplify aauth-resource link relation description", #32 "Authorize an agent for an account; accounts at the authorization endpoint", #23 "ML-DSA-65 for server keys, RS256 for agent keys". Only titles are available, so their content is unknown.
- Compatibility or migration concerns: the title of #23 suggests a choice of signature algorithms for server and agent keys, and #24 suggests key-set extensibility. Whether either changes wire compatibility with draft-hardt-oauth-aauth-protocol-11 is not shown.

## Technical Analysis

- Threat model implications: the material has no threat model section. The use of HTTP Message Signatures implies requests are bound to keys, but this is not described in the staged text. The closed #26 title mentions agent-asserted content read by an automated Supervisor, which hints at a concern about untrusted agent content, but its content is not shown.
- Protocol flow implications: more parties (three and four) add dependencies and trust relationships beyond the two-party mode. The flows themselves are not in the material.
- Interop concerns: the dependency on OpenID Signature Keys means implementers need a compatible key discovery and signature implementation. Pull requests #23 and #24 touch algorithms and JWKS handling, which are typical interop surfaces. The material does not give the details.

## Open Questions

- What do the draft's sections define for each of the five modes, and what is "PS"? The README does not say.
- What does agent governance cover, and how is it layered on the modes?
- How is the relation to the IETF draft draft-hardt-oauth-aauth-protocol-11 managed going forward? The README says only that it was contributed from it.
- What do pull requests #23, #24, #32 and #36 change? Only titles are staged.

## Experiments

- [ ] Lab 1: read the editors' draft and map each of the five modes to its messages, parties and required signatures.
- [ ] Lab 2: sign a request with an HTTP Message Signature using a key discovered through OpenID Signature Keys, and check whether a resource following the draft accepts it.
- [ ] Lab 3: read pull requests #23 and #24 and list which algorithm and key-set behaviors a client would have to handle.

## Sources

- <https://github.com/openid/aauth-protocol>
- <https://openid.net/specs/aauth-protocol-1_0.html>
- <https://openid.github.io/aauth-protocol/main.html>
- <https://datatracker.ietf.org/doc/draft-hardt-oauth-aauth-protocol/11/>
