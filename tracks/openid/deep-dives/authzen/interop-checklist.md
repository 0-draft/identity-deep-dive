# Interop Checklist

- [ ] Build every document in the `build-rfc` matrix and confirm each one renders, since a failure in one document does not stop the others.
- [ ] Confirm that every document listed in the README has a matrix entry and a published HTML link.
- [ ] Check a COAZ `evaluations` entry with `for_each` (#810) against a PDP that does not support fan-out, and record the failure mode.
- [ ] Check the COAZ-MCP `completion/complete` id expression against the version before #817 and the version after it.
- [ ] Check that COAZ-MCP default mappings state which MCP revision they target (#735 names 2026-07-28).
- [ ] Send a token issuance decision request from an authorization server and check that a per-type binding can supply cell evaluations and decomposition (#815).
- [ ] Verify that a PEP which has not listed an obligation type in `supported_mandatory_extensions` is not sent a decision that depends on it, and that a PEP which cannot carry out an obligation fails closed.
- [ ] Test the `step-up`, `notification` and `session_termination` obligation types from the Standard Types Profile against both a conforming and a non-conforming PEP.
- [ ] Check a PDP that serves no metadata against the behaviour proposed in #818, and confirm how `authzen-configuration` discovery fails.
- [ ] Check the Access Request OAuth Profile with each of the three completion mechanisms (Deferred Token Response, CIBA, Transaction Authorization Challenge) and confirm that approval ends in an issued token.
- [ ] Check that a token issued after approval is tied to the actor and the approval scope, as discussed in #756 and #737.
- [ ] Confirm that the Authorization Claims Profile produces the same `groups`, `roles` and `entitlements` as the directory it replaces for a given subject.
- [ ] Run the Todo interop scenario against a PDP and record which profiles, if any, it covers.
