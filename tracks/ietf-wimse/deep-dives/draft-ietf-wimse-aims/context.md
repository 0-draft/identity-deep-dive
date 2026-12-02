# Context

## Trigger

The track `ietf-wimse` picked this as "Diff active WG draft: draft-ietf-wimse-aims-01". The Datatracker states are Active, I-D Exists and WG Document. The recorded reason is that a concrete informative example for Section 10.4 was proposed and AIMS was named as the answer on agent scope. The staged mail does not show that proposal. It shows a review of -01 limited to Sections 11 and 13, with an informative example (AMEP) offered for those sections.

## Why This Matters

- AIMS is the WIMSE working group's statement of how AI agents should be identified, authenticated, authorized and audited using existing specifications. Implementers who build agent platforms on SPIFFE, WIMSE and OAuth will read it as the reference composition.
- -01 closes several gaps raised in -00 review: posture at request time (Section 8), deprovisioning (Section 8), streaming and long-lived sessions (Section 9.3, Section 4), policy-based systems and sender-constrained tokens (Section 10.4), and circularity in transaction token use (Section 10.6, per Appendix A).
- Audit and compliance (Section 11, Section 13) are the next area of active discussion, with pull request 188 carrying proposed text.

## Open Questions

- Where is the Section 10.4 example proposal, and what exactly was said about agent scope? The staged material does not show it.
- Will the Section 11 and Section 13 additions in pull request 188 be accepted, and will the draft say how to count independent corroboration or leave it to audit policy?
- What mechanism is meant for signalling deprovisioning to derived-credential issuers (Section 8)?
- Should a normative reference to a draft OpenID WISE profile remain (Section 18.1)?
