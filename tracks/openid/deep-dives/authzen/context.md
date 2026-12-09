# Context

## Trigger

Two PRs merged in one day (#810, #815) on a working group deliverable with 22 open PRs, so the spec text is moving. By title, #810 adds a `for_each` fan-out to the COAZ framework and #815 lets a per-type binding supply cell evaluations and decomposition in the token issuance profile.

## Why This Matters

The repository is the home of the AuthZEN Authorization API 1.0 and of the draft profiles built on it. Several of those profiles touch other identity work this repository follows: OAuth token issuance and Token Exchange, MCP, CIBA and the Deferred Token Response. Changes here can affect anyone building a PDP, a PEP, or an authorization server that calls one.

## Open Questions

- What do #810 and #815 change in substance? Only titles were available.
- Which of the open PRs (#735, #734, #813, #802, #790, #818) will change existing behaviour, and which only add to it?
- How do the errata PRs relate to the 1.0 API text?
