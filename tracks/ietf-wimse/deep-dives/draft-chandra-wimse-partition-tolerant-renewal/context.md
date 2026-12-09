# Context

## Trigger

`subject.json` gives the reason this draft was picked: -01 adds renewal/0.4 and 0.5 wire profiles with stapled and witnessed revocation heads and health-evidence age bounds. The track is `ietf-wimse`, the candidate is "Review related draft: draft-chandra-wimse-partition-tolerant-renewal-01", and the Datatracker states are empty.

## Why This Matters

- The draft targets the case where a workload's issuer is unreachable before expiry, a gap it ties to the WIMSE charter's local-issuance work item (Section 1).
- -01 turns two open concerns of -00 into optional wire fields: front-loading of the whole ceiling in one observation (Sections 6 and 11) and the age of the revocation state attesters act on (Sections 7.3 to 7.4).
- The draft is an individual Experimental proposal, and it states that interoperability between independent implementations has not yet been demonstrated (Section 1).
- Applying it to a WIMSE Workload Identity Token needs a separate credential profile that the draft does not supply (Appendix D).

## Open Questions

- How should the credential adapter bind issuer and subject identifiers to renewal keys (Section 7.2, item 3; Appendix D)?
- Is the dependence on [SMFEED] and [SMREVOCATION], cited as PyPI packages, acceptable for a second implementation (Section 13.2)?
- What happens to a relying party's decision when step 5 of Section 9.2 fails, since the draft ties "treated as expired" to steps 1 to 4 only?
- Are the Section 11 bounds, which the draft says were checked with an SMT solver and a property test, reproducible from the published proofs?
- Transport and witness rotation are left open (Appendix E).
