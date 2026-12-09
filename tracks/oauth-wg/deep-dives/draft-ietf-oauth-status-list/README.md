# Deep Dive: Token Status List (draft-ietf-oauth-status-list-21)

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
5. The Relying Party validates the Status List Token, checks that its `sub` equals the `uri`, checks `exp` (and `ttl` if it caches), inflates the list, reads the bits at `idx` and interprets the value as a Status Type: `0x00` VALID, `0x01` INVALID, `0x02` SUSPENDED (Sections 7, 8.3).

## Use cases

- A government or enterprise issuer of SD-JWT VC or ISO mdoc credentials revokes a credential for millions of holders without learning which verifier checked which credential (Sections 1.1, 1.3, 12.1).
- An authorization server tracks the status of issued access tokens through a status list instead of per-token introspection by [RFC7662], which reduces calls to the issuer (Section 1.1).
- An issuer suspends a credential temporarily with `SUSPENDED` and a 2-bit list. The draft warns that this leaks more information than VALID and INVALID (Sections 7.1, 12.8).
- A deployment hosts signed Status List Tokens on a CDN or other third-party Status Provider, and verifiers cache them according to `ttl` and `exp` (Sections 12.6, 13.6, 13.7).
- A verifier in a constrained or offline setting pre-fetches all lists of an issuer through the Status List Aggregation endpoint (Section 9).

## Why This Matters Now

- **Trigger**: On 4 December 2026 Justin Richer proposed on the OAuth list that the `status` claim carry several indices into the same list, so that one index can stand for a group of tokens (for example all tokens issued under one policy) and flipping it revokes the whole group. He called it an easy extension that does not change the list format. Kieran Sweeney replied the same day that it is more than that: one status per token (Sections 1.3, 7), deliberate reuse of an index that Section 13.3 recommends against, and linkability of every token in the group (Section 12.5). On 9 December 2026 Christian Bormann, a co-author, suggested a separate claim (for example `status_policy`) with its own defined meaning instead of overloading `status`.
- **Where the draft stands**: the IESG has approved it and it is in the RFC Editor queue. The Datatracker states come from separate state machines: WG state "Submitted to IESG for Publication", IESG state "RFC Ed Queue", IANA review state "Version Changed - Review Needed", IANA action state "RFC-Ed-Ack", IANA expert review state "Expert Reviews OK", and RFC Editor status "blocked: Final Approval Pending" (Datatracker, read 9 December 2026). "Active" is the draft state of the I-D itself. Revision -21 is dated 21 June 2026.
- **Source evidence**: The draft says a Status List represents exactly one status per Referenced Token (Section 7) and lists avoiding "multiple statuses for a single token" as a design goal (Section 1.3). It treats the `uri` and `idx` pair as traceable data (Section 12.5). It RECOMMENDS preventing reuse of the same `uri` and `idx` for several tokens, and the MUST covers only unintended double allocation (Section 13.3).
- **Expected impact**: SD-JWT VC (draft-ietf-oauth-sd-jwt-vc-28, Section 2.2.2.3) points to this draft for its optional `status` claim and requires a JWT Status List Token when `status_list` is used. SD-CWT (draft-ietf-spice-sd-cwt-09, Section 16.6) refers to it for revocation. In the thread both Richer (an extension) and Bormann (a separate claim) treat group status as something outside the approved draft, and neither asks for a change to -21.

## What Changed

- Spec/document change summary: Revision -21 is editorial. The Document History says "editorial fixes - line width of examples, types of code blocks etc." The diff matches that: all 130 sentences with a BCP 14 keyword are identical in -20 and -21 once whitespace, page breaks and the renamed reference anchors are ignored.
  - The informative references to SD-JWT VC and SD-CWT are renamed to `[I-D.ietf-oauth-sd-jwt-vc]` (-21 cites draft-ietf-oauth-sd-jwt-vc-16) and `[I-D.ietf-spice-sd-cwt]` (-21 cites draft-ietf-spice-sd-cwt-08).
  - The byte-array examples in Sections 4.2 and 4.3 are reformatted, and the example in Section 5.1 is labelled "in the form header.payload".
  - The IANA registry entries in Sections 14.3.1 and 14.5.2 gain a name line before each entry.
  - The annotated CBOR hex examples in Sections 5.2 and 6.3 are re-indented, and one annotation line in each is replaced by `...`.
  - The expiry date moves to 23 December 2026.
- Compatibility or migration concerns: The diff changes no claim names, no CBOR keys, no Status Type values and no processing rules, so implementations of -20 need no change. The draft text still shows `TBD` for the CWT claim keys (with requested values 65535, 65533 and 65534), the CoAP Content-Format ID and the EKU OIDs (Sections 10, 14.3.1, 14.8, 14.9), but IANA has already registered them on 12 June 2026: CWT keys 65535 (`status`), 65533 (`status_list`) and 65534 (`ttl`) as requested, CoAP Content-Format 279 for `application/statuslist+cwt`, `id-kp-oauthStatusSigning` as 1.3.6.1.5.5.7.3.45 and the ASN.1 module as 1.3.6.1.5.5.7.0.128.

## Technical Analysis

- Threat model implications:
  - Integrity rests on the signature or MAC of the Status List Token, not on transport security, so third-party hosting is acceptable (Sections 5, 11, 12.6). Relying Parties MUST reject tokens with an invalid signature (Sections 5.1, 5.2).
  - MACs are allowed, but implementers SHOULD default to signatures if they are unsure. The draft sees MACs fitting deployments where the Status Issuer and Relying Party can exchange keys out of band or are the same entity (Section 11.6).
  - The draft does not mandate key resolution. It describes reusing the Referenced Token's key or its web-based key resolution, or, when the Status Issuer is a different entity, certificates from the same CA with the Status Issuer's certificate carrying the new extended key usage OID (Sections 10, 11.3).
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
  - The name `status_list` is used twice: as the Status List Token claim, registered in the JWT and CWT claims registries (Sections 5.1, 5.2, 14.1.1, 14.3.1), and as the member of the `status` claim in a Referenced Token, registered in the Status Mechanisms registries (Sections 6.2, 6.3, 14.2.2, 14.4.2). A parser has to know which token it is reading.
  - Status Type values `0x03` and `0x0C` to `0x0F` are application specific. The registry has two `APPLICATION_SPECIFIC` entries, one for `0x03` and one for the range `0x0C-0x0F`, and Section 7.1 says all other values are reserved for future registration (Sections 7.1, 14.5.2).
  - The CWT form MUST NOT carry the CWT tag but MUST be a tagged `COSE_Sign1` (18) or `COSE_Mac0` (17), so a decoder has to accept a tagged COSE message that is not a tagged CWT (Section 5.2).

## Open Questions

- Will group status over several indices be defined as a separate claim, as a co-author suggested on 9 December 2026, or as an extension of `status`? If it reuses `status`, how should a verifier combine the values at several indices, and how is the linkability of a shared index handled (Sections 1.3, 7, 12.5, 13.3)?
- Linkability: the `uri` and `idx` pair is traceable (Section 12.5). The mitigations are batch issuance, re-issuance with fresh entries, random indices and decoy entries (Sections 12.5.1, 13.2). Batch revocation may reveal batch membership, and the draft says the approach does not prevent traceability by issuers (Section 13.2).
- Out-of-bounds index is a MUST reject, while other check failures are a SHOULD reject. The draft does not say when a verifier may accept after a failed fetch, for example offline (Section 8.3).
- Status Types beyond VALID and INVALID leak information, and the draft suggests evaluating revocation and re-issuance instead (Section 12.8). It does not say which applications should use `SUSPENDED`.
- Reasonable bounds for `exp` and `ttl` are left to each ecosystem (Sections 11.5, 13.7).
- The draft does not say how a relying party learns which format (JWT or CWT) a given ecosystem uses beyond content negotiation (Sections 8.1, 13.9).

## Experiments

- [ ] Lab 1: Implement the Section 4.1 packing and ZLIB compression for bits of 1, 2, 4 and 8, and check your output against the hex values in Section 4.1 and the Appendix C test vectors. Include the least-significant-bit-first order from Section 11.1.
- [ ] Lab 2: Build a verifier that follows Section 8.3 against a stub Status Provider. Test an expired Referenced Token with status VALID, a `sub` that differs from `uri`, an out-of-bounds `idx`, an expired Status List Token, and a `ttl`-driven refetch.
- [ ] Lab 3: Serve a static file that ignores `?time=` and confirm the verifier rejects the response under Section 8.4. Then measure how the list size from Appendix B changes with revocation rate and with random against sequential indices.

## Sources

- [draft-ietf-oauth-status-list-21 on the Datatracker](https://datatracker.ietf.org/doc/draft-ietf-oauth-status-list/21/)
- [Draft source repository and issue tracker](https://github.com/oauth-wg/draft-ietf-oauth-status-list)
- [Diff from -20 to -21](https://author-tools.ietf.org/iddiff?url1=draft-ietf-oauth-status-list-20&url2=draft-ietf-oauth-status-list-21)
- [OAUTH-WG: Multi-index Token Status List](https://mailarchive.ietf.org/arch/msg/oauth/CJk13xxDciqxvDbtOMmPR5opTp0/) (Justin Richer, 4 December 2026), with replies from [Kieran Sweeney](https://mailarchive.ietf.org/arch/msg/oauth/uLTeX3LKi2bw71f7ETgq5bU4ohc/) (4 December 2026) and [Christian Bormann](https://mailarchive.ietf.org/arch/msg/oauth/txt_sNZW3l8gn0pFmXcPP3W_dSY/) (9 December 2026)
- IANA registries: [CWT Claims](https://www.iana.org/assignments/cwt/cwt.xhtml), [CoAP Content-Formats](https://www.iana.org/assignments/core-parameters/core-parameters.xhtml), [SMI Security for PKIX](https://www.iana.org/assignments/smi-numbers/smi-numbers.xhtml)
- [draft-ietf-oauth-sd-jwt-vc-28](https://datatracker.ietf.org/doc/draft-ietf-oauth-sd-jwt-vc/28/) and [draft-ietf-spice-sd-cwt-09](https://datatracker.ietf.org/doc/draft-ietf-spice-sd-cwt/09/)
