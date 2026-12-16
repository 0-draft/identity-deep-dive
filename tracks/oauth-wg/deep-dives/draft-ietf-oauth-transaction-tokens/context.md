# Context

## Trigger

The subject is draft-ietf-oauth-transaction-tokens, revision 11, in the oauth-wg track. The Datatracker states are "Active", "I-D Exists" and "WG Consensus: Waiting for Write-Up". A third WG Last Call on revision 11 opened on 4 August 2026, and the WG state moved to "Waiting for Write-Up" on 21 August 2026. The candidate note for this track mentions shepherd questions on error codes and IANA, but Datatracker has no shepherd write-up for the draft (checked 16 December 2026). The open questions below come from reading -11, not from a shepherd review.

## Why This Matters

The draft is a candidate Standards Track profile for carrying user or workload identity and authorization context through an internal call chain with signed, short-lived tokens. It builds on OAuth 2.0 Token Exchange and refers to WIMSE work: the WIMSE architecture for the gateway in front of a Trust Domain (Section 3), and WIMSE mutual TLS, HTTP signatures and workload proof tokens as ways for a workload to authenticate to the TTS (Section 11.5). Revision 11 only fixes a typo in the document history and moves the dates (diff of the -10 and -11 texts), so the open points below are the useful part for a reviewer.

## Open Questions

- Which error is returned when a request is rejected (Sections 11.4, 13.6, 13.14)? The draft only points to RFC 6749 Section 5.2.
- Should `req_wl` be registered in the JWT Claims registry, given that Section 9.2 makes it REQUIRED, Section 16.2 lists only `tctx` and `rctx`, and `txn` and `scope` are already registered by RFC 8417 and RFC 8693? The same goes for `request_context` and `request_details` in the OAuth Parameters registry.
- How is the Call Chain kept in replacement tokens (Section 13.15)?
- Should the validation steps in Section 12.2 include checking the `typ` value that Section 9.1 requires?
- Which cross-references and reference titles need fixing (Sections 9.2, 13.3, 16.4)?
