# Context

## Trigger

PRs #810 and #815 were merged on 3 December 2026, less than a minute apart, and the repository had 21 open pull requests on 9 December 2026. #810 adds a `for_each` fan-out to `evaluations` entries in the COAZ framework. #815 lets a binding for an authorization details type replace the per-cell evaluation and define its own decomposition in the Token Issuance Profile.

## Why This Matters

The repository is the home of the AuthZEN Authorization API 1.0, an OpenID Final Specification since 12 January 2026, and of the draft profiles built on it. Several profiles touch other work this site follows: OAuth token issuance and Token Exchange, MCP, CIBA and the Deferred Token Response. Changes here affect anyone building a PDP, a PEP, or an authorization server that calls one.

## Open Questions

- Will COAZ-MCP permit `for_each`, and with what maximum?
- Which of the open PRs (#735, #734, #813, #802, #790, #818) change existing behavior? #734 would move declared mappings to the tool's `_meta`, and #818 would stop a PEP from falling back to default paths after a metadata retrieval failure.
- When will the 1.0 errata release (#790) be cut? #653 and #792 are merged into the errata branch, not into `main`.
