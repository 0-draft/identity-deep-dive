# Context

## Trigger

On 4 December 2026 Justin Richer proposed on the OAuth list that the `status` claim carry several indices into one Status List, so that one index can revoke a group of tokens. Kieran Sweeney replied the same day with three objections from -21: one status per token (Sections 1.3, 7), deliberate index reuse (Section 13.3) and linkability (Section 12.5), and he also asked whether the check should OR the values at each index. On 9 December 2026 co-author Christian Bormann suggested a separate claim such as `status_policy` instead of overloading `status`. The subject is draft-ietf-oauth-status-list, revision 21 (21 June 2026), on the `oauth-wg` track. The Datatracker states belong to separate state machines: the IESG has approved the draft (IESG state "RFC Ed Queue"), IANA has done its actions (IANA action state "RFC-Ed-Ack"), and the RFC Editor status is "blocked: Final Approval Pending" (read 9 December 2026).

## Why This Matters

SD-JWT VC (draft-ietf-oauth-sd-jwt-vc-28, Section 2.2.2.3) and SD-CWT (draft-ietf-spice-sd-cwt-09, Section 16.6) point to Token Status List for status and revocation. The draft deliberately limits itself to one status per token and to compact, cacheable lists (Sections 1.3, 7). A late change to that model, or to the `status_list` structure, would affect the encoding (Section 4), the Referenced Token claims (Section 6) and the privacy analysis (Section 12). Revision -21 itself is editorial only, according to its Document History and the diff.

## Open Questions

- Will group status be a separate claim, as the co-author suggested, or an extension of `status`? If it reuses `status`, how are the values at several indices combined (Sections 1.3, 7, 13.3)?
- How far do batch issuance, re-issuance, random indices and decoy entries reduce the linkability of the `uri` and `idx` pair (Sections 12.5, 12.5.1, 13.2)? The draft says issuer traceability remains (Section 13.2).
- What should a verifier do when a fetch fails but the token is otherwise valid, given the SHOULD reject wording (Section 8.3)?
