# Interop Checklist

- [ ] Record which document and version is being tested: FAPI 1.0 (OpenID Connect profile) or FAPI 2.0 (OAuth 2.0 profile), and whether it is an in-progress draft from <https://openid.github.io/fapi/> or an official specification from <https://openid.net/specs/>.
- [ ] Confirm that each pull request relied on (for example #865, #874, #877, #893) is merged or open, since #877, #879 and #893 are open in the material.
- [ ] Check that a server echoes `x-fapi-interaction-id` only when the received value is a UUID (#874), and test a non-UUID value.
- [ ] Test a backchannel authentication request sent unsigned and signed against FAPI-CIBA, given the unsigned-by-default change (#865), after reading the actual text.
- [ ] Check binding message handling against the limitations added in #866.
- [ ] Verify that TLS and JWS/JWE requirements are inherited as in #867, and that the referenced documents are the ones intended.
- [ ] Test a PKCE downgrade case (#877) and a JARM downgrade case (#876) once the advice text is read, to confirm the server rejects them.
- [ ] Check certificate handling for organization-level certificates as described in #875.
- [ ] Do not treat the Implementation and Deployment Advice as normative unless the document says so; the material does not state its status.
