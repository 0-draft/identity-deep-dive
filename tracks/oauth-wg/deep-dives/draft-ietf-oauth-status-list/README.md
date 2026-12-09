# Deep Dive: draft-ietf-oauth-status-list

> In one line: Token Status List (TSL) packs the revocation or suspension status of many tokens into one compressed, signed bit array that relying parties fetch and index into, instead of asking the issuer about each token.

## What this is

- Tokens secured by JOSE or COSE (JWT, SD-JWT, SD-JWT VC, CWT, SD-CWT, ISO mdoc) can change meaning over time, for example when the issuer revokes or suspends them, and relying parties need an interoperable way to learn that (Section 1).
- The draft defines a Status List: a byte array in which each Referenced Token owns a block of 1, 2, 4 or 8 bits at an index assigned at issuance. The array is compressed with DEFLATE in the ZLIB format (Section 4.1).
- The Status List is carried in a signed or MAC-protected Status List Token, defined as a JWT or a CWT (Section 5). A Referenced Token points to it with a `status` claim holding `status_list` with `idx` and `uri` (Section 6).
- Because many tokens share one list, the issuer does not learn which token a relying party is checking. The draft calls this herd privacy (Sections 1.1, 12.1).
- The draft also creates IANA registries for status mechanisms (JWT and CWT) and for Status Types, so other mechanisms can be plugged in under the `status` claim (Sections 1.5, 14.2, 14.4, 14.5).

## How it works

```mermaid
sequenceDiagram
    participant I as Issuer
    participant SI as Status Issuer
    participant SP as Status Provider
    participant H as Holder
    participant RP as Relying Party
    I->>H: Referenced Token with status_list idx and uri
    I->>SI: Status updates
    SI->>SP: Signed Status List Token
    H->>RP: Present Referenced Token
    RP->>SP: GET uri with Accept statuslist+jwt or statuslist+cwt
    SP-->>RP: Status List Token
    RP->>RP: Verify token, inflate lst, read bits at idx
```

1. The Issuer issues a Referenced Token containing `status.status_list` with an index `idx` and the `uri` of a Status List Token. Each token gets a distinct index (Sections 4.1, 6.2).
2. The Issuer passes status changes to the Status Issuer, which sets the bits at the affected indices, compresses the array and signs it as a Status List Token (`typ` `statuslist+jwt`, or COSE `type` `application/statuslist+cwt`). The Status Provider serves it (Sections 1, 5).
3. The Holder presents the Referenced Token to the Relying Party. The Relying Party validates the Referenced Token first, including signature and expiry. Only if that succeeds does it evaluate the status (Section 8.3).
4. The Relying Party sends an HTTP GET to the `uri` and receives the Status List Token with a 2xx response and the matching content type. Redirects are allowed and clients SHOULD follow them (Sections 8.1, 8.2).
5. The Relying Party validates the Status List Token, checks that its `sub` equals the `uri`, checks `exp` and `ttl`, inflates the list, reads the bits at `idx` and interprets the value as a Status Type: `0x00` VALID, `0x01` INVALID, `0x02` SUSPENDED (Sections 7, 8.3).

## Use cases

- A government or enterprise issuer of SD-JWT VC or ISO mdoc credentials revokes a credential for millions of holders without learning which verifier checked which credential (Sections 1.1, 1.3, 12.1).
- An authorization server tracks the status of issued access tokens through a status list instead of per-token introspection by [RFC7662], which reduces calls to the issuer (Section 1.1).
- An issuer suspends a credential temporarily with `SUSPENDED` and a 2-bit list. The draft warns that this leaks more information than VALID and INVALID (Sections 7.1, 12.8).
- A deployment hosts signed Status List Tokens on a CDN or other third-party Status Provider, and verifiers cache them according to `ttl` and `exp` (Sections 12.6, 13.6, 13.7).
- A verifier in a constrained or offline setting pre-fetches all lists of an issuer through the Status List Aggregation endpoint (Section 9).

## Why This Matters Now

- **Trigger**: The picking note says a proposal for multi-index group status and the objections raised against it (one status per token, linkability) are active on the list while the draft is near RFC. The Datatracker states recorded for the draft are Active, RFC-Ed-Ack, Expert Reviews OK, Version Changed - Review Needed, RFC Ed Queue, Blocked and Submitted to IESG for Publication. The staged material contains no mailing-list messages, so the proposal itself is not examined here.
- **Source evidence**: The draft says a Status List represents exactly one status per Referenced Token (Section 7) and lists avoiding multiple statuses for a single token as a design goal (Section 1.3). It treats the `uri` and `idx` pair as traceable data (Section 12.5).
- **Expected impact**: The mechanism is the status layer that SD-JWT VC, SD-CWT and ISO mdoc ecosystems reference. Changing the one-status-per-token model or the shape of `status_list` late would affect every implementation of the encoding in Section 4 and the claims in Section 6.

## What Changed

- Spec/document change summary: Revision -21 is editorial. The Document History says "editorial fixes - line width of examples, types of code blocks etc." The diff matches that: the normative text is unchanged.
  - The informative references to SD-JWT VC and SD-CWT are renamed to `[I-D.ietf-oauth-sd-jwt-vc]` (now draft-ietf-oauth-sd-jwt-vc-16) and `[I-D.ietf-spice-sd-cwt]` (now draft-ietf-spice-sd-cwt-08).
  - The byte-array examples in Sections 4.2 and 4.3 are reformatted, and the example in Section 5.1 is labelled "in the form header.payload".
  - The IANA registry entries in Sections 14.3.1 and 14.5.2 gain a name line before each entry.
  - The annotated CBOR hex examples in Sections 5.2 and 6.3 are re-indented, and one annotation line in each is replaced by `...`.
  - The expiry date moves to 23 December 2026.
- Compatibility or migration concerns: The diff changes no claim names, no CBOR keys, no Status Type values and no processing rules, so implementations of -20 need no change. The draft still contains unassigned values: CWT claim keys are requested as 65535, 65533 and 65534, and the CoAP Content-Format ID and the EKU OIDs are `TBD` (Sections 5.2, 10, 14.3.1, 14.8, 14.9). Implementations that hard-code the requested CWT keys depend on IANA assigning the same numbers.

## Technical Analysis

- Threat model implications:
  - Integrity rests on the signature or MAC of the Status List Token, not on transport security, so third-party hosting is acceptable (Sections 5, 11, 12.6). Relying Parties MUST reject tokens with an invalid signature (Sections 5.1, 5.2).
  - MACs are allowed but the draft tells implementers to default to signatures, because a MAC key must be shared with every verifier (Section 11.6).
  - The draft does not mandate key resolution. It describes reusing the Referenced Token's key, or a certificate chain whose Status Issuer certificate carries the new extended key usage OID (Sections 10, 11.3).
  - Decoding mistakes yield wrong statuses. Bits are indexed from least significant to most significant, bytes in natural order, and implementations SHOULD check against the test vectors (Section 11.1, Appendix C).
  - `exp` and `ttl` are issuer-controlled and can be used to make clients hammer a URL. Clients SHOULD bound both values (Section 11.5). Redirect handling follows Section 15.4 of [RFC9110] (Section 11.4).
  - A relying party that stores `uri` and `idx` can build a validity profile of a token (Section 12.3). Outsiders can infer issuance counts and revocation rates from public lists and historical queries (Section 12.4).
  - A malicious issuer can defeat herd privacy with one list per token or a unique URI per token. Relying Parties that see many tokens can detect that (Section 12.2).
- Protocol flow implications:
  - Validation order is fixed: the Referenced Token is validated before any Status List work, and an invalid Referenced Token means no status fetch unless the use case requires it (Section 8.3).
  - An index outside the list means the Referenced Token MUST be rejected. For other failed checks, the draft says no statement can be made and the token SHOULD be rejected (Section 8.3).
  - A token that is expired by `exp` stays expired even when the list says VALID (Sections 7.1, 8.3).
  - If caching HTTP headers are present, `exp` and `ttl` take priority (Section 8.2). The three caching strategies are in Section 13.7.
  - Historical resolution adds a `time` query parameter. The client MUST reject a response whose `iat` and `exp` do not cover the requested time, because static hosting may ignore the parameter (Section 8.4).
  - Status Types are one value per token: with more than one bit, the whole value is a single status, and registered values MUST be used where semantics match (Sections 7, 7.1).
- Interop concerns:
  - The draft does not require issuers and verifiers to use the same token format for the list and the Referenced Token, and expects an ecosystem profile to fix the choice (Section 13.9).
  - `aggregation_uri` is described as "for this type of Referenced Token or Issuer" in JSON and "for this type of Referenced Token" in CBOR (Sections 4.2, 4.3).
  - The draft mixes `status_list` as a member of the `status` claim (Section 6) and as a Status List Token claim (Section 5). The JWT and CWT claim registrations list different specification sections for them (Section 14.1.1, 14.3.1).
  - Status Type values `0x03` and `0x0C` to `0x0F` are application specific. The registry lists `APPLICATION_SPECIFIC` twice, and Section 7.1 says all other values are reserved for registration (Sections 7.1, 14.5.2).
  - The CWT form MUST NOT carry the CWT tag but MUST be a tagged `COSE_Sign1` (18) or `COSE_Mac0` (17), so a decoder has to accept a tagged COSE message that is not a tagged CWT (Section 5.2).

## Open Questions

- How should multiple statuses per token, or group status over several indices, fit a design whose list holds exactly one status per token and whose design goals exclude multiple statuses (Sections 1.3, 7)? The staged material has no text of the proposal, so this is only a pointer.
- Linkability: the `uri` and `idx` pair is traceable (Section 12.5). The mitigations are batch issuance, re-issuance with fresh entries, random indices and decoy entries (Sections 12.5.1, 13.2). Batch revocation may reveal batch membership, and the draft says the approach does not prevent traceability by issuers (Section 13.2).
- Out-of-bounds index is a MUST reject, while other check failures are a SHOULD reject. The draft does not say when a verifier may accept after a failed fetch, for example offline (Section 8.3).
- Status Types beyond VALID and INVALID leak information, and the draft suggests evaluating revocation and re-issuance instead (Section 12.8). It does not say which applications should use `SUSPENDED`.
- Several values are still to be assigned by IANA: the CWT claim keys, the CoAP Content-Format ID and the OID arcs (Sections 14.3.1, 14.8, 14.9).
- Reasonable bounds for `exp` and `ttl` are left to each ecosystem (Sections 11.5, 13.7).
- The draft does not say how a relying party learns which format (JWT or CWT) a given ecosystem uses beyond content negotiation (Sections 8.1, 13.9).

## Experiments

- [ ] Lab 1: Implement the Section 4.1 packing and ZLIB compression for bits of 1, 2, 4 and 8, and check your output against the hex values in Section 4.1 and the Appendix C test vectors. Include the least-significant-bit-first order from Section 11.1.
- [ ] Lab 2: Build a verifier that follows Section 8.3 against a stub Status Provider. Test an expired Referenced Token with status VALID, a `sub` that differs from `uri`, an out-of-bounds `idx`, an expired Status List Token, and a `ttl`-driven refetch.
- [ ] Lab 3: Serve a static file that ignores `?time=` and confirm the verifier rejects the response under Section 8.4. Then measure how the list size from Appendix B changes with revocation rate and with random against sequential indices.

## Sources

- [draft-ietf-oauth-status-list-21 on the Datatracker](https://datatracker.ietf.org/doc/draft-ietf-oauth-status-list/21/)
- [Draft source repository and issue tracker](https://github.com/oauth-wg/draft-ietf-oauth-status-list)
- [Diff from -20 to -21](https://datatracker.ietf.org/doc/draft-ietf-oauth-status-list/21/) (staged as `diff.txt`)
