# Context

## Trigger

The repository `openid/aauth-protocol` was picked as a deep-dive candidate on the OpenID track. `subject.json` has an empty `ai_note`, so no further reason is recorded.

## Why This Matters

The repository holds the AAuth Protocol 1.0 draft, an authorization protocol for agent-to-resource authorization and identity claim retrieval, worked on by the OpenID Foundation AAuth Working Group and contributed as draft-hardt-oauth-aauth-protocol-11. It defines five access modes and a governance layer, and builds on OpenID Signature Keys. Open pull requests (#23, #24, #32, #36) show the draft is still changing. The staged material has only the README and pull request titles, so this first draft cannot describe the protocol messages.

## Open Questions

- What the specification text defines for each mode, and what "PS" stands for.
- What agent governance covers.
- What the open pull requests #23, #24, #32 and #36 change, and whether they affect compatibility with draft-hardt-oauth-aauth-protocol-11.
