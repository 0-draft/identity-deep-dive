# Interop Checklist

- [ ] The metadata parameter `dpop_bound_access_tokens_required` is parsed as a Boolean and a missing value is treated as false (Section 3).
- [ ] When the value is true, the metadata also contains `dpop_signing_alg_values_supported`, and the client can pick an algorithm from it (Section 3, RFC 9449 Section 5.1).
- [ ] A server with the value true rejects a token request that has no DPoP proof (Section 3).
- [ ] A server with the value true never returns a non-DPoP-bound access token, and the client uses the `DPoP` authentication scheme with it (Section 3).
- [ ] A client sends a DPoP proof on every token request to such a server (Section 3).
- [ ] A pushed authorization request that is not bound to a DPoP key (RFC 9449 Section 10.1) is rejected by the server, including when `require_pushed_authorization_requests` is true (Section 3).
- [ ] A client without DPoP support reads the value before it starts an authorization request. When the value is true it SHOULD NOT start one, so record a client that does as a deviation from a SHOULD NOT, not as a conformance failure (Section 3).
- [ ] A per-client DPoP requirement is expressed with `dpop_bound_access_tokens` client metadata, not with this parameter, which applies to all clients (Section 3).
- [ ] Record which status code and error body each server returns for a missing proof, because the draft and RFC 9449 define no specific error (Section 1).
- [ ] Check whether requests to endpoints other than the pushed authorization request and token endpoints are affected, given the wording difference between Section 3 and Section 5.1.
- [ ] A resource server that supports both Bearer and DPoP rejects a DPoP-bound token presented as Bearer (Section 4, RFC 9449 Section 7.2).
- [ ] A resource server that does not support DPoP is not used with tokens from such a server, since it will reject them (Section 3).
- [ ] The client does not treat this parameter as the only enforcement and still handles server rejection when it did not fetch the metadata (Section 4).
