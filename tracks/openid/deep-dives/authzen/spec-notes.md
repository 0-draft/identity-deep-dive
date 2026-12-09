# Spec Notes

## References

This is a repository, so there is no single reference list. The documents depend on or bind to these specifications, as their own reference sections show:

- Model Context Protocol (MCP) JSON-RPC messages, for COAZ-MCP. The text on `main` cites MCP without a revision; open #735 would target MCP 2026-07-28.
- OAuth 2.0 Token Exchange (RFC 8693), for the Token Exchange Binding, which also covers identity chaining, ID-JAG and Transaction Tokens.
- Deferred Token Response (`draft-ietf-oauth-deferred-token-response-01`), CIBA and the Transaction Authorization Challenge, for AROP.
- AuthZEN Resource Search, for the Authorization Claims Profile, which also cites RFC 9068.
- Rendering tools: `kramdown-rfc` and `xml2rfc`.

## Key Changes

Merged into `main`:

- #810 (3 December 2026) COAZ framework: optional `for_each` on `evaluations` entries, one evaluation per list element in order, a binding-set maximum, and over-maximum or zero evaluations as a mapping error.
- #815 (3 December 2026) Token Issuance: a binding for an authorization details type MAY replace the per-cell evaluation and MAY define decomposition, reassembly and a structural check. Its reassembly MUST NOT return anything the PDP denied.
- #817 (7 December 2026) COAZ-MCP: the inner `$` is dropped from `params.ref.name` and `params.ref.uri` in the `completion/complete` id expression.
- #697 (19 November 2026) Obligations profile replaced by Obligations Core and the Standard Types Profile, with PEP opt-in through `supported_mandatory_extensions`.
- #801 (6 November 2026) IANA registries Internet-Draft, `draft-tulshibagwale-authzen-registries-00`.
- #798 (4 November 2026) AROP updated for DTR -01 and Transaction Authorization Challenge -01.

Merged into the `authorization-1-0-errata` branch, not yet into `main`: #653 (29 October 2026) and #792 (3 December 2026). Open: #790 (merges the errata branch), #818 (errata on missing PDP metadata, against the errata branch), #802 (Extensibility Model draft), #608 (Subject-Side Access Challenge Profile, Draft 00), #735, #734 and #813 (COAZ-MCP), and #756 and #759 (ARAP).

## Impact Analysis

- Upstream: the documents depend on the Authorization API 1.0 and on the external specifications above. Changes in MCP, Token Exchange, CIBA, the Deferred Token Response or the Transaction Authorization Challenge reach the bindings, as #798 shows.
- Downstream: PDP and PEP implementers, authorization servers that call a PDP for token issuance, MCP gateways using COAZ-MCP, and interop participants. The documents read here do not name implementations.
- Compatibility: #697 changes PDP behavior toward PEPs that have not opted in (plain DENY instead of obligations). #798 replaces the transaction challenge endpoint binding with a token endpoint grant. #810 and #815 add optional behavior that a binding must opt in to. On the errata branch, #792 strengthens some SHOULDs to MUSTs.
