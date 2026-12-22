# Spec Notes

## References

Normative references as listed in Section 6.1:

- RFC 2119 and RFC 8174 (BCP 14 key words).
- RFC 8414, OAuth 2.0 Authorization Server Metadata, whose registry receives the new parameter.
- RFC 9126, OAuth 2.0 Pushed Authorization Requests, including `require_pushed_authorization_requests` (Section 5 of that RFC).
- RFC 9449, OAuth 2.0 Demonstrating Proof of Possession (DPoP), cited for `dpop_signing_alg_values_supported` (Section 5.1), DPoP proofs at the token endpoint (Section 5), `dpop_bound_access_tokens` client metadata (Section 5.2), binding PAR to a key (Section 10.1) and the `DPoP` authentication scheme (Section 7).

Informative references as listed in Section 6.2:

- RFC 6749, The OAuth 2.0 Authorization Framework.
- RFC 9728, OAuth 2.0 Protected Resource Metadata, which already registered a parameter of the same name for protected resources.

## Key Changes

- First WG revision (-00). It replaces the individual draft `draft-emelia-oauth-as-metadata-dpop-required-00` with no change to the technical text.
- Defines `dpop_bound_access_tokens_required`, an optional Boolean, default false (Section 3).
- When true: no non-DPoP-bound access tokens, token requests without a DPoP proof rejected, `dpop_signing_alg_values_supported` also published, clients include DPoP proofs in token requests, and pushed authorization requests bound to a DPoP key with unbound ones rejected (Section 3).
- Clients without DPoP support SHOULD NOT initiate an authorization request with such a server (Section 3).
- Applies to all clients; per-client requirements use `dpop_bound_access_tokens` client metadata (Section 3).
- States that the parameter informs and does not enforce (Section 4).
- Requests registration in the "OAuth Authorization Server Metadata" registry with Change Controller IETF (Section 5.1).

## Impact Analysis

- Upstream: builds on RFC 8414 (metadata and registry), RFC 9449 (DPoP) and RFC 9126 (PAR), and mirrors the RFC 9728 protected resource parameter. It changes none of them and says RFC 9449 resource server requirements are unchanged (Section 4).
- Downstream: authorization server implementations that mandate DPoP would publish the parameter, and DPoP-capable clients would read it before starting a flow. Resource servers must support DPoP to accept the issued tokens (Section 3). The draft names no implementation.
- Compatibility: optional with a default of false, so existing metadata documents stay valid (Section 3). The draft defines no error code for rejected requests, and the Section 3 prose and the Section 5.1 registry description word the scope of "requests" differently.
