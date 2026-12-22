# Deep Dive: openid/aauth-protocol

> In one line: AAuth Protocol 1.0 (draft 00) gives every agent its own signing key and identifier, signs every request with HTTP Message Signatures, and lets a resource ask for more only when it needs it: the agent's identity, the person's identity, or an auth token issued by the person's server or the resource's access server.

## What this is

The repository holds one specification, `aauth-protocol-1_0.md`, worked on by the OpenID Foundation AAuth Working Group and edited by Dick Hardt. Draft 00 is dated 6 December 2026 and was contributed from `draft-hardt-oauth-aauth-protocol-11`. Section numbers below are those of the published draft 00.

The draft starts from a gap in OAuth 2.0 and OpenID Connect: a client has no identity of its own, only a `client_id` issued by each server it registered with (Section 1.1). Agents find resources at run time and cannot register everywhere first (Section 1.2). In AAuth an agent holds a signing key, and an agent provider (AP) issues an agent token that binds the key to an identifier of the form `aauth:local@domain` (Sections 5.2, 5.3). A person server (PS), chosen by the person, represents the person: it asserts who the agent acts for, collects consent and can govern the agent. A resource may add its own access server (AS) to evaluate its policy (Section 3). No AAuth token is a bearer token, because each one is bound to the agent's key (Section 13.1).

## How it works

The diagram shows PS authorization (three-party), where the resource has no access server (Section 4.2.4).

```mermaid
sequenceDiagram
    participant Agent
    participant Resource
    participant PS as Person Server
    Agent->>PS: Request a person token, signed with the agent token
    PS-->>Agent: Person token for this resource
    Agent->>Resource: Request access, signed with the person token
    Resource-->>Agent: Resource token addressed to the PS
    Agent->>PS: Resource token and presented token
    PS->>PS: Consent, and mission check when there is one
    PS-->>Agent: Auth token
    Agent->>Resource: API call, signed with the auth token
    Resource-->>Agent: Response, after applying its own policy
```

1. The agent already holds an agent token from its AP. It asks its PS for a person token for one resource. The PS may involve the person before it issues one (Section 7.1).
2. The agent presents the person token at the resource's authorization endpoint, or calls the resource and gets a `401` with `requirement=auth-token`. Either way it receives a resource token, a JWT signed by the resource that names the person, the scope and the agent's key (Sections 6.5 to 6.7).
3. The agent sends the resource token to the PS together with the token it presented to the resource, as `presented_token`. The PS handles consent and returns an auth token (Section 7.2).
4. The agent signs its API calls with the same key and presents the auth token in the `Signature-Key` header. The resource MUST still apply its own policy to the claims (Sections 9.4.2, 13.7).

The five access modes differ in what the resource learns and which party established it (Section 4.2):

| Mode | The resource learns | Established by |
| --- | --- | --- |
| Agent identity | which agent is calling | the agent provider |
| Resource-managed (two-party) | which person | the resource's own login or consent flow |
| Person identity | which person | the person server |
| PS authorization (three-party) | the person and the consented scope | the person server |
| Federated authorization (four-party) | the person and a policy verdict | the resource's access server |

In the four-party mode the resource token is addressed to the AS. The agent never calls the AS. Its PS does (Section 9.3).

## Use cases

- An API replaces API keys with agent identity: it verifies the agent's signature and applies its existing access control, with no PS and no AS (Section 12.1).
- A service that already runs OAuth wraps its access token in the `AAuth-Access` header. The wrapped token only works with a signature from the agent (Sections 6.3, 12.1).
- A SaaS product accepts a person token as a federated login for agents, and asks for an auth token only for sensitive operations (Section 4.2.3).
- An enterprise puts an access server in front of its resources and shares one PS across its agents, so consent and audit are in one place (Section 9.3.3).
- A person wants an agent to ask before it sends mail or writes a file. The PS permission endpoint covers actions that no remote resource governs, with or without a mission (Section 7.7).

## Why This Matters Now

- **Trigger**: draft 00 was merged on 6 December 2026 (#22), which moved the work from an individual Internet-Draft to the OpenID Foundation.
- **Source evidence**: on 23 December 2026 four pull requests were open (#23, #24, #32, #36), along with 30 issues. #23 would replace the mandatory signature algorithms.
- **Expected impact**: the draft competes with extending OAuth. Appendix C explains why the editor chose a new protocol over OAuth, GNAP, DPoP and mTLS. The working group's `resources.md` already lists SDKs, a Keycloak extension, person servers and a conformance suite. These are self-reported and have not been checked here.

## What Changed

- Spec/document change summary: draft 00 is the first OpenID Foundation version. According to its Document History it starts from `draft-hardt-oauth-aauth-protocol-11` with the changes in the -12 editor's copy. It points citations at the OpenID Foundation specifications, moves the AAuth value registries from IANA to the OpenID Foundation, and removes the Implementation Status section (Appendix F). The one spec commit since then, `9a92f16`, only changes the working group name.
- Compatibility or migration concerns: none of the open pull requests is part of the draft yet.
  - #23 would replace `Ed25519` (MUST) and `ES256` (SHOULD). PS, AS and resource keys would have to be `ML-DSA-65`, AP keys SHOULD be, and agent keys SHOULD be `RS256`. Deployments on `Ed25519` or `ES256` would need new keys. One reviewer measured that `ML-DSA-65` server keys push some response headers past the nginx defaults.
  - #24 adds a SHOULD: a server publishes a random, unusable "grease" key in its JWKS, to exercise the existing rule that a verifier ignores keys it does not understand.
  - #32 lets an account, not only a scope, be the thing a person authorizes.
  - #36 rewords the description of the `aauth-resource` link relation and changes no behavior.

## Technical Analysis

- Threat model implications:
  - A stolen token is useless without the agent's key (Section 13.1). The default replay defense is the signature's `created` time and a 60-second window. A replay cache is a MAY (Section 11.3.4).
  - A person token and a PS-issued auth token carry the same `iss`, `dwk`, `aud`, `sub` and `cnf`. Only `typ` tells them apart, and a resource that does not check it fails open (Section 13.11).
  - The agent writes the `justification` the person reads. The PS MUST show it as the agent's claim, and MUST NOT decide on it alone when the resource has described the same operation (Sections 7.4, 13.4).
  - The PS sees every authorization request in the three-party and four-party modes, and a stolen PS key can forge identity for every resource that accepts that PS (Sections 13.7, 13.15, 14.2).
- Protocol flow implications:
  - There is no refresh token. The agent gets a new resource token each time, so the resource takes part in every renewal (Section 7.9). A person token or an auth token never outlives the token it was obtained with, so the agent refreshes from the agent token down (Section 7.9.1).
  - The signature covers `@method`, `@authority`, `@path` and `signature-key`, plus `@query` when there is a query. The body is covered on PS, AS, authorization and revocation endpoints, but on ordinary API calls only if the resource asks for it (Section 11.3.3).
  - In call chaining, the downstream scope does not have to be a subset of the upstream scope. The PS evaluates each hop instead (Section 10.1.1).
- Interop concerns:
  - The polymorphic `EdDSA` identifier is forbidden, and every key needs a fully-specified `alg`. An existing JWKS that uses `EdDSA`, or omits `alg` on the keys AAuth selects, has to change (Sections 11.3.1, 11.4).
  - Server identifiers have no port and no path (Section 11.1.1), so two resources on one host share an identifier. Issue #4 is open on this.
  - Any signature failure returns `401`, where OpenID Signature Keys uses `400` for most of them (Section 11.3.4).

## Open Questions

- Which signature algorithms will be mandatory? #23 proposes `ML-DSA-65` and `RS256`, leaves open whether `RS256` for agent keys is a SHOULD or a MUST, and has drawn comments on header size.
- How will hash agility work? `mission_s256` and other identifiers are fixed to SHA-256 (issue #2).
- How does a client learn which draft version a server supports? Issue #33 asks for a hint.
- Metadata documents have no caching rules, while the JWKS does (issue #34, Section 11.4).
- Can a receiver detect an intermediary that presents the wrong caller's `upstream_token` in a call chain (issue #10, Section 10.1.1)?
- The approved tools of a mission are not enforced by the protocol (Section 8.2). Issue #37 proposes adding each tool's source and a hash of its definition.

## Experiments

- [ ] Lab 1: build a resource that accepts agent identity only. Send a correctly signed request, then repeat it with a changed path, with `created` older than 60 seconds, and with a token signed by another key. Record the `Signature-Error` value for each.
- [ ] Lab 2: run the three-party flow, then present the person token where the auth token is required. Confirm that the resource rejects it on `typ`.
- [ ] Lab 3: publish a JWKS with one valid `Ed25519` key and one key of an unknown type, as #24 proposes, and check whether the available SDKs still verify the valid one.

None of the labs has been run. `hands-on-log.md` is empty.

## Sources

- <https://github.com/openid/aauth-protocol> (commit `9a92f16`)
- <https://openid.net/specs/aauth-protocol-1_0.html>
- <https://datatracker.ietf.org/doc/draft-hardt-oauth-aauth-protocol/11/>
- <https://github.com/openid/aauth/blob/main/resources.md>
- <https://github.com/openid/aauth-protocol/pull/22>
- <https://github.com/openid/aauth-protocol/pull/23>
- <https://github.com/openid/aauth-protocol/pull/24>
- <https://github.com/openid/aauth-protocol/pull/32>
- <https://github.com/openid/aauth-protocol/pull/36>
