# Context

## Trigger

The track `ietf-wimse` picked this as "Diff active WG draft: draft-ietf-wimse-aims-01". The Datatracker states are Active, I-D Exists and WG Document. The recorded reason is that a concrete informative example for Section 10.4 was proposed and AIMS was named as the answer on agent scope. On the WIMSE list, a participant proposed a non-normative example for Section 10.4 on 30 November 2026 (the receiving service checks that its evidence applies to the operation it is about to execute), and a reply on 1 December called Section 10.4 a good home for it. In a thread asking whether agent identity trust verification is in WIMSE scope, Pieter Kasselman had asked what "trust verification" means, and on 1 December replied that if it means the agent authenticating with its own credentials before an authorization policy decides on access, plenty of existing standards cover it, some described in AIMS. He did not settle the scope question. From 29 November the list also carried a review of -01 focused on Sections 11 and 13 (it also touches Sections 10.1, 10.8 and 10.9), with an informative example (AMEP) offered for those sections.

## Why This Matters

- AIMS is the WIMSE working group's draft on how AI agents should be identified, authenticated, authorized and audited using existing specifications. Implementers who build agent platforms on SPIFFE, WIMSE and OAuth can use it as a reference composition.
- -01 closes several issues filed on the draft's GitHub repository (Appendix A): posture at request time (Section 8), deprovisioning (Section 8), streaming and long-lived sessions (Section 9.3, Section 4), policy-based systems and sender-constrained tokens (Section 10.4), and circularity in transaction token use (Section 10.6). Appendix A names only the issues; the editor's resolution comment on issue 126 places the circularity change in "Risk Reduction with Transaction Tokens", which is Section 10.6.
- Audit and compliance (Section 11, Section 13) are the next area of active discussion, with pull request 188 (opened 1 December 2026, not merged as of 2 December) carrying proposed text.

## Open Questions

- Will Section 10.4 take the proposed example on operation-bound evidence at the receiving service, and will it separate a proved mismatch from a confirmation the service cannot obtain?
- Will the Section 11 and Section 13 additions in pull request 188 be accepted, and will the draft say how to count independent corroboration or leave it to audit policy?
- What mechanism is meant for signalling deprovisioning to derived-credential issuers (Section 8)?
- Will A2A, ACP and AP2, listed as normative references in Section 18.1 but not cited in the body, be cited or removed?
