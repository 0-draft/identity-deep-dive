# Context

## Trigger

This draft was picked as a related draft for the `ietf-wimse` track: "Review related draft: draft-ezell-wimse-delegation-interop-profile-00". The selection note says there is active implementer review on replay state, header size and 503 semantics, with a -01 repository and a new co-author. The datatracker states are not recorded in `subject.json`.

## Why This Matters

The draft does not define tokens. It decides how gates built by different vendors treat the same delegation chain: what to verify, in what order, which HTTP status to return and which reason code to log. Those choices decide whether two gates agree on identical input. The mailing-list review has already found places where -00 is silent: the state of single-use `jti` when a 503 occurs, header size for multi-hop MCP chains, and replay scope for MCP GET SSE streams.

## Open Questions

- What exactly will -01 say about the order of the DPoP proof replay cache and the single-use leaf `jti` state (Section 4.2)? The only description is in a mailing-list reply.
- How will the draft handle `WIMSE-Delegation-Chain` size limits (Sections 4.1, 5.1)?
- Will Section 7 add an evidence format for "zero downstream invocations"?
- Will the provisional Section 6 be aligned with `draft-gilda-audit-agent-audit-record`?
