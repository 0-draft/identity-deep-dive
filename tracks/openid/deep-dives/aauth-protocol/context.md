# Context

## Trigger

AAuth Protocol 1.0 draft 00 was merged into `openid/aauth-protocol` on 6 December 2026 (#22). It moved the work from the individual draft `draft-hardt-oauth-aauth-protocol-11` to the OpenID Foundation AAuth Working Group.

## Why This Matters

AAuth is a new protocol for agent authorization, not an OAuth extension. It gives each agent a key and an identifier that any party can verify, so an agent can call a resource it has never registered with (Section 1.1). It also separates the server the person chooses (the person server) from the server the resource chooses (the access server), and defines how the two federate (Section 9.3). A resource can start by verifying agent signatures and add the rest later (Section 12).

The draft is still moving. #23 would replace the mandatory signature algorithms, which would affect every implementation.

## Open Questions

- Will #23 make `ML-DSA-65` mandatory for PS, AS and resource keys, and `RS256` the default for agent keys?
- Will #32 make the account, not only the scope, something a person authorizes?
- How will the companion specifications (R3, Budgets, Events, Supervision) and OpenID Signature Keys move together with this one? The draft depends normatively on OpenID Signature Keys (Section 1.5).
