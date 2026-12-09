# Context

## Trigger

-01 was posted on 1 December 2026. It adds the renewal/0.4 and renewal/0.5 wire profiles with stapled and witnessed revocation heads and a bound on health-evidence age (Appendices F and G). The draft is an individual submission: Datatracker shows no stream and the state I-D Exists. It is a candidate in the `ietf-wimse` track as a related draft, not a working-group document.

## Why This Matters

- The draft targets the case where a workload's issuer is unreachable before expiry, a gap it ties to the WIMSE charter's local-issuance work item (Section 1).
- -01 adds optional wire fields for two limits -00 described in Section 11: front-loading of the whole ceiling on one observation, which -00 also listed as an open issue (Sections 6 and 11; Appendix G), and the age of the revocation state attesters act on (Sections 7.3 and 7.4).
- The draft is an individual Experimental proposal, and it states that interoperability between independent implementations has not yet been demonstrated (Section 1).
- Applying it to a WIMSE Workload Identity Token needs a separate credential profile that the draft does not supply (Appendix D).

## Open Questions

- How should the credential adapter bind issuer and subject identifiers to renewal keys (Section 7.2, item 3; Appendix D)?
- Is the dependence on [SMFEED] and [SMREVOCATION], cited as PyPI packages, acceptable for a second implementation (Section 13.2)?
- Should Section 9.2 say outright that a step 5 failure is a reject? The text ties "treated as expired" to steps 1 to 4 and leaves step 5 to the native credential's own checks.
- Are the Section 11 bounds, which the draft says were checked with an SMT solver and a property test, reproducible from the published proofs?
- Transport and witness rotation are left open (Appendix E).
