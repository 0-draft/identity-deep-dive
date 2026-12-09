# Spec Notes

## References

Normative, as listed in Section 13.1: RFC 2119, RFC 3339, RFC 4648, RFC 7493, RFC 8032, RFC 8174, RFC 8610 and RFC 8785.

Informative, as listed in Section 13.2: CHAINIAC, CORROB, COSI, CTGOSSIP, DIDKEY, NANDAINDEX, PBFT, RAR, RFC 4838, SMFEED, SMREVOCATION, SPIFFE, TLOGWITNESS, WIMSEARCH, WIMSECHARTER, WIMSECREDS, WIMSEID and Z3.

The draft relies on [SMFEED] (feed-head/0.1 and feed-cosignature/0.1 formats and witness behavior) and [SMREVOCATION] (revocation feed profile and attester view). Both are cited as PyPI packages, not as standards documents.

## Key Changes

- RFC 8032 is added as a normative reference, and did:key must be in its canonical spelling (Section 4).
- Three wire versions are defined: renewal/0.3, renewal/0.4 and renewal/0.5. Each object carries its manifest's version, and a mismatch is rejected (Section 4).
- renewal/0.4 adds `max_round_extension_seconds`, `max_lead_seconds`, `revocation_feed` and `max_revocation_staleness_seconds` to the manifest and `revocation_head` to attestations (Sections 5, 6 and 7.3).
- renewal/0.5 adds `revocation_witnesses`, `revocation_witness_threshold` and `max_health_evidence_age_seconds` to the manifest, and `revocation_cosignatures` and `evidence_at` to attestations (Sections 5, 7.4 and 7.5).
- Section 7.2 item 4 requires an attester's revocation view to be complete to a head that satisfies Section 7.3, and requires that head to be witnessed when witnesses are named.
- Sections 8.1 (item 8) and 9.1 (item 10) add version, stapled head, cosignature, evidence age and step-wise checks to proof and chain verification.
- Section 5.4 separates the request-creation window from use of an already granted extension, and Section 9.2 step 5 requires the native credential's presentation checks and proof of possession.
- Section 11 restates front-loading and the revocation residual as bounds, adds a witness argument and describes SMT proofs and a property test.
- Appendix A moves to sm-renewal 0.6.0 and 66 vectors (8 valid and 58 hostile). Appendix B has per-version CDDL. Appendix D narrows the claims about WIT and registry-lease applicability. Appendices F and G list the changes for renewal/0.5 and renewal/0.4.
- The abstract is shortened, and the header's group line changes from "Workload Identity in Multi System Environments" to "Individual Submission". Intended status stays Experimental, as in -00.

## Impact Analysis

- Upstream: the original credential is any issuer-signed format the evaluators can authenticate (Sections 7.2 and 9.2). The draft cites WIMSE credentials and identifiers but supplies no WIT or SPIFFE profile and defines no mapping from a workload identifier URI to a renewal key (Section 4; Appendix D). It also depends on the external feed and revocation specifications named above.
- Downstream: attesters, requesters and adopting relying parties implement the checks in Sections 7.2, 8.1, 9.1 and 9.2. Issuers choose the manifest parameters, and the draft says the issuer accepts the activity-versus-authorization distinction when it signs (Section 7.1).
- Compatibility: a verifier must accept all three versions, and a renewal/0.3 object cannot be used under a later manifest. A renewal/0.4 manifest with null new members behaves as renewal/0.3, and a renewal/0.5 manifest with null new members behaves as renewal/0.4 plus a mandatory `evidence_at` (Section 1).
