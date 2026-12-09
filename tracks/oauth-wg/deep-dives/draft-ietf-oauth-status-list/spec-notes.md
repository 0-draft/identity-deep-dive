# Spec Notes

## References

Normative references listed in Section 16.1:

- [CORS] (WHATWG Fetch Living Standard)
- [RFC1950], [RFC1951] (ZLIB and DEFLATE)
- [RFC2046], [RFC6838] (media types)
- [RFC2119], [RFC8174] (key words)
- [RFC3986] (URI)
- [RFC5280] (X.509 and Extended Key Usage)
- [RFC7515] (JWS)
- [RFC7519] (JWT)
- [RFC8126] (IANA considerations)
- [RFC8259] (JSON)
- [RFC8392] (CWT)
- [RFC8725] (JWT best current practices)
- [RFC8949] (CBOR)
- [RFC9052] (COSE)
- [RFC9110] (HTTP semantics)
- [RFC9596] (COSE `typ` header parameter)
- [X.680], [X.690] (ASN.1)

Informative references listed in Section 16.2:

- [I-D.ietf-oauth-sd-jwt-vc] (draft-ietf-oauth-sd-jwt-vc-16; the current revision is -28)
- [I-D.ietf-spice-sd-cwt] (draft-ietf-spice-sd-cwt-08; the current revision is -09)
- [IANA.Core.Params], [IANA.CWT], [IANA.JWT], [IANA.MediaTypes], [IANA.OAuth.Params]
- [ISO.mdoc] (ISO/IEC 18013-5:2021)
- [RFC6749], [RFC7662], [RFC7800], [RFC8414], [RFC8610], [RFC9458], [RFC9562], [RFC9901]
- [smith2020let], [W3C.SL]

## Key Changes

- Revision -21 (from -20): editorial only. The Document History says "editorial fixes - line width of examples, types of code blocks etc."
  - The SD-JWT VC and SD-CWT references are renamed to `[I-D.ietf-oauth-sd-jwt-vc]` and `[I-D.ietf-spice-sd-cwt]` and point to newer revisions (-16 and -08).
  - Examples in Sections 4.2, 4.3, 5.1, 5.2 and 6.3 are reformatted, and one annotation line in each of the two CBOR examples is replaced by `...`.
  - Entry-name lines are added to the IANA registry lists in Sections 14.3.1 and 14.5.2.
  - The expiry date moves to 23 December 2026.
- Revision -20 (from the Document History): extend requirements for IANA registries.
- Revisions -17 to -19 (from the Document History): Status List validation MUST NOT be performed when Referenced Token validation already failed (-17), references to SD-JWT VC and SD-CWT added (-18), graphics reverted to ASCII and the ISO 18013-5 link added (-19).
- Revision -16 (from the Document History): HTTP status codes and query wording for historical resolution changed, redirect guidance strengthened, and an out-of-bounds index made a MUST reject.

## Impact Analysis

- Upstream: The draft builds on JOSE and COSE (RFC7515, RFC9052), JWT and CWT (RFC7519, RFC8392), ZLIB and DEFLATE (RFC1950, RFC1951), HTTP semantics (RFC9110) and the COSE `typ` parameter (RFC9596). It uses the pattern of `cnf` in RFC7800 for the `status` claim (Section 6.1). It also depends on IANA registries it creates or extends. The values the text still shows as `TBD` were registered by IANA on 12 June 2026 (Sections 14.3.1, 14.8, 14.9).
- Downstream: Referenced Token formats named in the draft are JWT, SD-JWT (RFC9901), SD-JWT VC, CWT, SD-CWT and ISO mdoc (Sections 6.2, 6.3). Authorization servers are told to publish `status_list_aggregation_endpoint` in their RFC8414 metadata (Sections 9.1, 14.6). The draft does not say which of these specifications use it. SD-JWT VC -28 (Section 2.2.2.3) makes `status` optional and requires a JWT Status List Token when `status_list` is used. SD-CWT -09 (Section 16.6) says a status check should come after the KBT is verified. ISO mdoc was not checked here.
- Compatibility: Revision -21 changes no wire format, claim, key or processing rule against -20. IANA registered the CWT claim keys as requested (65535 `status`, 65533 `status_list`, 65534 `ttl`), CoAP Content-Format 279 and the OIDs 1.3.6.1.5.5.7.3.45 and 1.3.6.1.5.5.7.0.128 on 12 June 2026, so code that hard-codes the requested keys matches the registry. The open point is the mixing of formats between the list and the Referenced Token, which the draft leaves to ecosystem profiles (Section 13.9).
