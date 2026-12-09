# Spec Notes

## References

This is a repository, so the staged material lists no normative or informative references of a single draft. The README names these specifications it depends on or binds to:

- Model Context Protocol (MCP) JSON-RPC messages, for COAZ-MCP. PR #735 targets "MCP 2026-07-28".
- OAuth 2.0 Token Exchange, including delegation, impersonation, identity chaining, ID-JAG and Transaction Tokens, for the Token Exchange Binding.
- Deferred Token Response, CIBA and the Transaction Authorization Challenge, for the Access Request OAuth Profile.
- AuthZEN Resource Search, as the source of the `groups`, `roles` and `entitlements` claims in the Authorization Claims Profile.
- Rendering tools: `kramdown-rfc` and `xml2rfc`.

## Key Changes

The material has pull request titles only, with no diffs. Merged, by title:

- #810 COAZ framework: `for_each` fan-out for `evaluations` entries.
- #815 Token issuance: let a per-type binding supply cell evaluations and decomposition.
- #817 COAZ-MCP: drop the inner `$` from the `completion/complete` id expression.
- #792 errata: spec clarifications from the certification review.
- #697 Splits the Obligations profile in two: an extension, and a profile of it.
- #801 first draft of the IETF spec for IANA registration.
- #798 AROP: track the adopted DTR draft and the rewritten transaction challenge binding.

Open, by title: #790 Authorization 1.0 Errata 1 Working PR, #818 errata on PDP metadata when it is not available, #802 AuthZEN Extensibility Model draft, #608 Subject-Side Access Challenge Profile (S-ARAP), Draft 00, and several COAZ-MCP and ARAP PRs.

## Impact Analysis

- Upstream: The documents depend on the Authorization API 1.0 in this repository and on the external specifications listed above. Changes in MCP, Token Exchange, CIBA or the Deferred Token Response can affect the bindings.
- Downstream: PDP and PEP implementers, authorization servers that call a PDP for token issuance, MCP gateways using COAZ-MCP, and participants in the interop scenario. The material does not name specific implementations.
- Compatibility: Not stated in the material. The Obligations split (#697), the rewritten transaction challenge binding (#798) and the MCP-revision-specific default mappings (#735) are the likeliest places for breaks, but that is an inference from titles.
