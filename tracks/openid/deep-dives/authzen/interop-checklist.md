# Interop Checklist

- [ ] Build every document in the `build-rfc` matrix and confirm each one renders, since a failure in one document does not stop the others.
- [ ] Confirm that every document listed in the README has a matrix entry and a published HTML link (the matrix also publishes the superseded `authzen-mcp-profile-1_0`, which the README does not list).
- [ ] For a binding that permits `for_each` (#810), send a list longer than the binding's maximum and an empty list, and confirm the PEP treats both as a mapping error and fails closed.
- [ ] Check the COAZ-MCP `completion/complete` id expression against the version before #817 and the version after it.
- [ ] Note which MCP revision a COAZ-MCP deployment assumes, since the text on `main` names none and #735 would target 2026-07-28.
- [ ] For a token issuance binding that defines its own decomposition (#815), confirm the reassembled `authorization_details` contains nothing the PDP denied.
- [ ] Confirm a PDP returns a plain DENY, with no `obligations` member, when policy requires an obligation and the PEP did not list `obligations` in `supported_mandatory_extensions`.
- [ ] Confirm a PDP does not send an Adopting PEP an obligation whose type the PEP did not list in `supported_obligations`.
- [ ] Test the `step-up`, `notification` and `session_termination` obligation types from the Standard Types Profile against a PEP that can perform them and one that cannot.
- [ ] Against a PDP with no metadata, check the behavior #818 proposes: only a `404` makes metadata unavailable, and a timeout, `5xx` or invalid metadata does not let the PEP fall back to default paths.
- [ ] Check AROP with each of its three bindings (Deferred Token Response, CIBA, Transaction Authorization Challenge) and confirm the issued token's lifetime does not exceed the recorded approval expiry.
- [ ] If #756 lands, confirm approval-scope matching compares `subject.properties.act`, so an approval obtained with one actor does not cover another.
- [ ] Confirm that the Authorization Claims Profile produces the same `groups`, `roles` and `entitlements` as the directory it replaces for a given subject.
- [ ] Run the Todo interop scenario against a PDP and record which profiles, if any, it covers.
