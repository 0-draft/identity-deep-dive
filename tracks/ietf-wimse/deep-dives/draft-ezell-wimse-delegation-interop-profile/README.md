# Deep Dive: draft-ezell-wimse-delegation-interop-profile

> In one line: an informational profile that says how a Pre-Execution Policy Gate checks an attenuated delegation chain (DT_0 to DT_n) plus a DPoP proof, fails closed with 401/403 for policy and 503 for availability, and binds the result to MCP and A2A over HTTP.

## What this is

Agents hand tasks to other agents across runtimes, and the last hop calls a tool such as an MCP server or an enterprise API. Existing drafts define the delegation chain, the cross-domain mandate and the audit record, but the draft says three operational gaps remain: mapping issuers to local policy, fail-closed behaviour when revocation data is stale, and correlating grants with gate decisions and outcomes (Section 1). This profile adds no token syntax (Section 1). It constrains how the delegation chain draft, RFC 9396 `authorization_details`, DPoP (RFC 9449) and Token Status Lists compose at an inline gate. The gate keeps separate trust stores for workload identity and for Delegation Authority signing keys (Section 3.1). It walks the chain hop by hop (Section 3.3), applies revocation freshness tiers (Section 4.2), and separates policy denials from availability failures on the wire (Section 4.1). Section 5 binds this to MCP 2025-03-26 Streamable HTTP and A2A v1.0.0. Section 6 on execution provenance is marked PROVISIONAL, and Section 7 is a negative conformance matrix. This is revision 00, posted on 11 December 2026 as an individual submission: Datatracker lists no working group and the state "I-D Exists".

## How it works

```mermaid
sequenceDiagram
    participant C as Calling agent
    participant G as Pre-Execution Policy Gate
    participant S as Status endpoint
    participant T as Protected tool
    participant A as Audit log
    C->>G: Leaf token, DPoP proof, ancestor chain in headers
    G->>G: Check issuers, algorithms, par_hash, attenuation, time, aud
    G->>G: Verify DPoP proof against cnf of the leaf
    G->>S: Refresh status when the cache is older than max_status_age
    alt policy failure
        G-->>C: 401 or 403 with Problem Details
        G->>A: gate_decision deny, outcome_class policy
    else status unavailable
        G-->>C: 503 with Problem Details
        G->>A: gate_decision deny, outcome_class availability
    else all checks pass
        G->>A: gate_decision allow
        G->>T: Forward request
        T-->>G: Result
        G->>A: execution_outcome
        G-->>C: Result
    end
```

1. The caller sends the leaf token in `Authorization: DPoP`, the proof in `DPoP`, and the ancestors in `WIMSE-Delegation-Chain` for MCP (Section 5.1). For A2A the chain travels in `Message.metadata` (Section 5.2).
2. The gate resolves every `iss` in its out-of-band Trusted Delegation Authority table and checks the algorithm, the signature, `par_hash`, depth, `sub` invariance, typed attenuation, `nbf`/`exp` and the leaf `aud` (Sections 3.2, 3.3).
3. The gate checks the DPoP proof against `cnf` of the leaf, including `htm`, `htu`, `ath` and replay of the proof `jti` (Section 3.3, item 6).
4. Status is evaluated for every token in the chain, not only the leaf. Stale status that cannot be refreshed is indeterminate and gives 503 (Section 4.2).
5. Any failed or indeterminate check rejects the request before the tool is called and emits a denial record (Section 4.1).
6. If provenance is exported, the gate emits a `gate_decision` record and, for allowed calls, an `execution_outcome` record (Section 6.2).

## Use cases

- An enterprise puts a gateway in front of MCP servers and wants a deterministic answer to "may this agent chain call this tool", independent of the model's output.
- A partner domain receives a chain from another organization and must decide, per issuer, which scopes and depths it accepts without trusting upstream issuers transitively (Section 3.4).
- An A2A orchestrator delegates a task to a worker that must keep the inbound chain as the upper bound for downstream calls instead of switching to a service-account credential (Section 5.2).
- A platform team runs a cross-vendor conformance suite so that two gates return the same class of response for the same adversarial input (Section 7).
- An auditor needs paired decision and outcome records to find calls that were allowed but never reported an outcome (Section 6.2).

## Why This Matters Now

- **Trigger**: Active implementer review on replay state, header size and 503 semantics, with a -01 repository and a new co-author.
- **Source evidence**: The draft was dated 11 December 2026 and the author asked the WIMSE list for review on 12 December 2026. Replies raise the jti and 503 state-machine boundary, MCP GET versus POST replay scope, and header size. The author reports a public -01 working repository and a co-author, Mikhail Sergeev, for Sections 4.2 and 7. The -01 working copy in that repository lists him as co-author; -01 has not been submitted to Datatracker as of 16 December 2026.
- **Expected impact**: If the profile stabilizes, gates from different vendors would share verification order, error classes and reason codes. Gaps found in review (replay state, header size) would change wire behaviour. The -01 working copy already changes replay handling; header size is not addressed there.

## What Changed

- Spec/document change summary: This is the first revision, so there is no diff. It introduces the trust-store separation, the seven-step chain walk, fail-closed semantics with a 401/403 versus 503 split, three freshness rules, an MCP binding with ES256 as mandatory to implement for DPoP, an A2A binding with an extension URI, a provisional paired audit record format, and 12 negative cases (NEG-01 to NEG-12).
- Compatibility or migration concerns: Bearer-only MCP OAuth clients are not expected to interoperate and fail closed at the gate (Section 5.1). MCP stdio and A2A gRPC are out of scope (Section 5). mTLS-based `cnf` binding is out of scope (Section 3.3, item 6). On the list the author describes a -01 model that separates the DPoP proof replay cache from the leaf `jti` state machine. Neither the -00 text nor the -01 working copy describes that split. The -01 working copy defines a single-use lifecycle with `IN_FLIGHT`, `COMMITTED` and `ABORTED` states and renumbers Table 1: DPoP failures move to NEG-06 and NEG-07, single-use replay becomes NEG-10a to NEG-10c, and stale status becomes NEG-12.

## Technical Analysis

- Threat model implications: Section 3.1 stops a compromised worker from using its SVID key as a grant-signing key (NEG-06). Section 3.3 targets scope widening, depth abuse, principal substitution, lineage breaks, audience replay, invalid child signatures and algorithm confusion (NEG-01 to NEG-05, NEG-09, NEG-10). Section 4.1 recommends coarse wire errors with fine-grained `reason_code` only in the audit log, to limit verification-oracle leaks. Section 8.3 says aggregate limits such as `max_subtree` cannot be verified offline, so gates must keep shared state or reject such chains.
- Protocol flow implications: Section 4.2 lets a high-impact call either do a synchronous status check or use a single-use leaf whose `exp - iat` does not exceed `max_status_age`, with atomic `jti` consumption across the gate tier. Section 8.2 sets consumption to last for the remaining validity plus clock skew (RECOMMENDED at most 30 seconds). On the list, the author says the normative single-use transition (UNSEEN to IN_FLIGHT) belongs immediately before dispatch, after synchronous admission checks. That rule is stated on the list, not in -00. The -01 working copy says `IN_FLIGHT` is entered atomically before the downstream call and that lifecycle state is evaluated only after the signature and `cnf` holder checks succeed.
- Interop concerns: Section 5.1 puts DT_0 to DT_{n-1} in one comma-separated header, while Section 5.2 puts the chain in the JSON body. A reviewer notes that four or five hops can exceed common 8 KB to 16 KB per-header limits and produce 431 before the gate sees the request. The draft does not mention 431. The same reviewer asks how GET SSE reconnects with `Last-Event-ID` interact with single-use `jti` and `max_status_age`, since Section 5 applies DPoP and the Section 4.1 error rules uniformly to HTTP transports. Section 5.1 also requires clients to compare the resource server `algs` list with the authorization server metadata and discard an ES256 token if ES256 is not offered, which depends on both sides publishing the lists.

## Open Questions

- Does a 503 after the gate has seen a DPoP proof but before it reserves the leaf count as the "pre-commit failure" of the ABORTED state? A reviewer asks Section 4.2 to say that this state presupposes a reservation. The -00 text defines no ABORTED state. The -01 working copy does: it is entered when a pre-commit failure or provider non-execution is confirmed (NEG-10c).
- Which scope applies to DPoP and single-use `jti` checks for MCP GET SSE streams versus POST tool calls (Sections 5.1, 4.2)?
- Is a byte budget, a compact chain reference or an explicit 431 rule needed for `WIMSE-Delegation-Chain` (Sections 4.1, 5.1)?
- How is "zero downstream invocations" shown to a third party? Reviewers propose a `receiver_observation` evidence bundle with a coverage flag and a three-state outcome (refuted, supported, unverified). Section 7 of -00 states the assertion without an evidence format. The -01 working copy adds a multi-path receiver observation rule that reports the assertion as "unverified" when path coverage cannot be shown, but no record schema.
- The correlation ID formula, canonicalization and event shapes in Section 6 are provisional until alignment with an open-source sidecar and the field mapping to `draft-gilda-audit-agent-audit-record` (Section 6 editor's note).
- Table 1 splits DPoP failures into NEG-07 (`cnf_invalid`: no proof, or a proof not bound to `DT_n.cnf`) and NEG-12 (`dpop_invalid`: a proof bound to `DT_n.cnf` with a wrong `htm`, `htu` or `ath`, or a reused proof `jti`). The draft does not say which code to log when a proof fails both ways, and the -01 working copy regroups them (NEG-06 `cnf_invalid` also covers `htm`, `htu` and replay; NEG-07 is `dpop_ath_mismatch`) (Section 7).
- Section 4.1 says gates SHOULD return uniform coarse errors while Table 1 gives different HTTP statuses (401 or 403) per reason. The draft does not say whether the status itself may reveal the failed check.
- One reviewer asks how a gate could consume authoritative pre-interaction state evidence without mixing identity resolution, delegated authority and admission. No section of -00 addresses this.

## Experiments

- [ ] Lab 1: Build a gate that follows Section 3.3 in order, then run NEG-01 to NEG-12 against it with a stub tool that counts requests. Check the HTTP class, the `reason_code` in the audit record and that the stub counter stays at zero.
- [ ] Lab 2: Take a status endpoint offline after the gate has cached status. Send a high-impact call with a fresh proof, then restore the endpoint and retry with the same leaf and a new proof. Record the DPoP cache and leaf state at each step and compare with the reviewer's two traces.
- [ ] Lab 3: Send a four-hop MCP chain through common reverse proxies and ingress controllers with default header limits. Record where 431 appears, and repeat with the chain in a body field as in the A2A binding.

## Sources

- <https://datatracker.ietf.org/doc/draft-ezell-wimse-delegation-interop-profile/00/>
- <https://mailarchive.ietf.org/arch/msg/wimse/SC9Xcx177yjoev4jSt7qvIHsspc/>
- <https://mailarchive.ietf.org/arch/msg/wimse/xC7BZQnicLVR_IRJHbmveZfFBbM/>
- <https://mailarchive.ietf.org/arch/msg/wimse/E0rswXVBV2jKu_W6w5M7pQNHEro/>
- <https://mailarchive.ietf.org/arch/msg/wimse/deJRtrJKChU8F17xykce5G3oxaI/>
- <https://github.com/webMethodMan/wimse-delegation-interop-profile>
