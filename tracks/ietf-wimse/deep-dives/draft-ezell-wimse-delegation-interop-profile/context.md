# Context

## Trigger

This draft was picked as a related draft for the `ietf-wimse` track: "Review related draft: draft-ezell-wimse-delegation-interop-profile-00". The selection note says there is active implementer review on replay state, header size and 503 semantics, with a -01 repository and a new co-author. Datatracker lists it as an individual submission with no working group, state "I-D Exists", revision 00 posted on 11 December 2026.

## Why This Matters

The draft does not define tokens. It decides how gates built by different vendors treat the same delegation chain: what to verify, in what order, which HTTP status to return and which reason code to log. Those choices decide whether two gates agree on identical input. The mailing-list review has already found places where -00 is silent: the state of single-use `jti` when a 503 occurs, header size for multi-hop MCP chains, and replay scope for MCP GET SSE streams.

## Open Questions

- What exactly will the submitted -01 say about the order of the DPoP proof replay cache and the single-use leaf `jti` state (Section 4.2)? The -01 working copy in the author's repository adds an `IN_FLIGHT`, `COMMITTED` and `ABORTED` lifecycle but no separate DPoP proof cache; that split is only in a mailing-list reply.
- How will the draft handle `WIMSE-Delegation-Chain` size limits (Sections 4.1, 5.1)?
- The -01 working copy adds a receiver observation rule for "zero downstream invocations" to Section 7. Will it also define an evidence format?
- Will the provisional Section 6 be aligned with `draft-gilda-audit-agent-audit-record`?
