# Context

## Trigger

The subject was picked because the draft is awaiting final approval and because a mailing-list message reports a tested case in which `aud` alone does not separate JWT authorization grants from access tokens, with suggested non-normative text. The Datatracker states for the draft are Active, RFC-Ed-Ack, Expert Reviews OK, "IANA OK - Actions Needed", RFC Ed Queue, Blocked and Submitted to IESG for Publication. They belong to separate state machines: the IESG has approved the draft (RFC Ed Queue), IANA's actions are done (RFC-Ed-Ack), and "Blocked" is the RFC Editor status, shown on Datatracker as "blocked: Final Approval Pending" (read 2 December 2026).

## Why This Matters

The draft is the generic base for chaining identity across OAuth trust domains: token exchange in domain A yields a JWT authorization grant, and an RFC 7523 request to domain B yields an access token. Its protection against presenting access tokens as grants rests on the `aud` requirement in Section 2.3.3. The report says that protection holds only if domain A never issues other JWTs with B's issuer or token endpoint as `aud`. Revision -17 itself changes only formatting and examples, so this concern is about existing text.

## Open Questions

- Will the working group add the suggested non-normative text to Section 2.3.3 and Security Considerations, or leave typing to profiles?
- The message says explicit typing text was dropped in -14. That holds: -13 had it in Section 4.2 (Media Types), and -14 removed it under the Document History entry "Remove some extraneous text from IANA Considerations". Will the working group bring it back, now in Security Considerations?
- The reported results come from one Keycloak 26.8.2 setup described in the message of 1 December 2026. A separate run on Keycloak 26.8.2 (`hands-on-log.md`, 2 December 2026) got the same three results when the token carried a single `aud`. The path through RFC 8707 `resource`, which the reporter did not test, gave no such token there, because Keycloak 26.8.2 ignores `resource`. Other implementations have not been tested.
- With the RFC Editor status at "blocked: Final Approval Pending", can the suggested text still go in before publication?
