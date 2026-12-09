# Context

## Trigger

The picking note in `subject.json` reads: a proposal for multi-index group status and the objections raised against it (one status per token, linkability) are active on the list while the draft is near RFC. The subject is draft-ietf-oauth-status-list, revision 21, on the `oauth-wg` track. The recorded Datatracker states are Active, RFC-Ed-Ack, Expert Reviews OK, Version Changed - Review Needed, RFC Ed Queue, Blocked and Submitted to IESG for Publication. These do not form one consistent sequence, so check the current state on the Datatracker. No mailing-list material was staged, so the proposal and the objections are not examined here.

## Why This Matters

Token Status List is the status mechanism that SD-JWT VC, SD-CWT and ISO mdoc ecosystems point to for revocation and suspension. The draft deliberately limits itself to one status per token and to compact, cacheable lists (Sections 1.3, 7). A late change to that model, or to the `status_list` structure, would affect the encoding (Section 4), the Referenced Token claims (Section 6) and the privacy analysis (Section 12). Revision -21 itself is editorial only, according to its Document History and the diff.

## Open Questions

- How would a group or multi-index status fit the one-status-per-token model (Sections 1.3, 7)? The staged material does not contain the proposal.
- How far do batch issuance, re-issuance, random indices and decoy entries reduce the linkability of the `uri` and `idx` pair (Sections 12.5, 12.5.1, 13.2)? The draft says issuer traceability remains (Section 13.2).
- What should a verifier do when a fetch fails but the token is otherwise valid, given the SHOULD reject wording (Section 8.3)?
- Which values will IANA assign for the CWT claim keys, the CoAP Content-Format ID and the OIDs (Sections 14.3.1, 14.8, 14.9)?
