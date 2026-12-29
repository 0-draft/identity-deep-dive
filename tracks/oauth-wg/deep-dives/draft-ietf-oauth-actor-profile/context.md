# Context

## Trigger

The OAuth WG's call for adoption opened on 3 December 2026, and the chairs declared the document adopted on 18 December 2026. Discussion on the list continues, including whether a resource server should be able to tell the subject's consent from authorization based on policy. The subject is `draft-ietf-oauth-actor-profile-00` in the `oauth-wg` track, with Datatracker states Active, I-D Exists and WG Document.

## Why This Matters

Agents and workloads now call services on behalf of users, and each hop issues a new token under its own policy. RFC 8693 gives the `act` claim but not the rules needed to read it the same way in every trust domain. This draft supplies those rules: an issuer-scoped actor pair (Section 3.4), chain preservation (Section 3.6.2), presenter continuation and rebind (Section 5.4), and an RS check on the (subject, actor) pair (Section 8.2). It also ties into Identity Chaining, ID-JAG, Transaction Tokens, WIMSE and Entity Profiles (Section 1.1).

## Open Questions

- Does the draft's rule that a consent record or grant only authorizes an actor after its identity is established (Section 3.6) settle the consent-versus-policy question, given that no claim tells a resource server which basis was used?
- Are the delegation check and local exchange policy enough to limit rebind of a leaked bound token (Section 13.8)?
- Who defines the omission marking and per-hop provenance that the draft leaves to companion profiles (Sections 3.6.3, 11)?
