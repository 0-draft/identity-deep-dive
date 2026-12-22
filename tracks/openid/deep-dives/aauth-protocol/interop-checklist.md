# Interop Checklist

- [ ] Confirm from the specification text which of the five access modes (agent identity, resource-managed, person identity, PS authorization, federated authorization) an implementation supports, and test each separately.
- [ ] Verify that HTTP Message Signatures are produced and checked as OpenID Signature Keys requires, including key discovery.
- [ ] Check how a verifier handles unknown members in a JWKS (pull request #24, "Grease members in a JWKS").
- [ ] Check algorithm handling against pull request #23 (ML-DSA-65 for server keys, RS256 for agent keys): a verifier should reject an unsupported algorithm without falling back to another.
- [ ] Check the `aauth-resource` link relation as simplified in pull request #36, and confirm clients discover it the same way before and after.
- [ ] Check account-based authorization at the authorization endpoint (pull request #32) against the three-party and four-party modes.
- [ ] Compare behavior against draft-hardt-oauth-aauth-protocol-11 to find wire-level differences in the current editors' draft.
- [ ] Test a resource that does not implement agent governance against an agent that expects it, since governance is described as an orthogonal layer.
