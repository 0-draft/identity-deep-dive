# Context

## Trigger

The draft was newly posted and proposes a mechanism for the inbound side of agent security: signed agent directives with JWS or CMS. It is revision 00 of an individual draft discussed on the WIMSE list, dated 18 December 2026, with intended status Informational.

## Why This Matters

- It addresses the inbound side of agent security: whether the instruction an agent acts on is authentic, unmodified and timely. The draft contrasts this with outbound workload identity, which it treats as the subject of `draft-ietf-wimse-aims` (Sections 3.2, 8.1).
- It reuses established formats and PKI (CMS, JWS, X.509 code-signing certificates, RFC 3161 time stamps) instead of inventing new cryptography (Section 8), so an implementer may be able to build on existing signing services and HSMs (Section 5.3).
- It is explicit about scope: static, authorized, imperative inputs only, and not chat turns, tool results or LLM output (Section 1.2). Reviewers should judge it against that narrow claim, not against prompt injection in general (Section 9.2).
- It is not directly coordinated with the AIMS work and cites AIMS section numbers as of version -01, so alignment with that draft is still open (Section 8.1).

## Open Questions

- Will the draft add a CMS example? The CMS attributes are mapped to the JWT claims in Sections 4.3 and 4.4, but the only worked example is a JWT (Appendix A).
- What syntax should wildcard audience matching have (Section 4.3)?
- How are directive bytes associated with a detached signature in transit (Sections 4.1, 4.2)?
- Where do the registrations in Section 11 and the ASN.1 module in Appendix C stand against the WIMSE charter and the other working groups they touch? The draft does not say.
- How does a shared replay-detection state work across several verifiers (Sections 6.1, 6.3)?
