# Context

## Trigger

The subject was picked because the draft is awaiting final approval and because a mailing-list message reports a tested case in which `aud` alone does not separate JWT authorization grants from access tokens, with suggested non-normative text. The datatracker states in `subject.json` are Active, RFC-Ed-Ack, Expert Reviews OK, "IANA OK - Actions Needed", RFC Ed Queue, Blocked and Submitted to IESG for Publication.

## Why This Matters

The draft is the generic base for chaining identity across OAuth trust domains: token exchange in domain A yields a JWT authorization grant, and an RFC 7523 request to domain B yields an access token. Its protection against presenting access tokens as grants rests on the `aud` requirement in Section 2.3.3. The report says that protection holds only if domain A never issues other JWTs with B's issuer or token endpoint as `aud`. Revision -17 itself changes only formatting and examples, so this concern is about existing text.

## Open Questions

- Will the working group add the suggested non-normative text to Section 2.3.3 and Security Considerations, or leave typing to profiles?
- The message says explicit typing text was dropped in -14, but the Document History for -14 does not mention it. What happened to it?
- The reported results come from one Keycloak 26.8.2 setup and have not been reproduced here. The path through RFC 8707 `resource` was not tested by the reporter.
- What does "Blocked" mean among the datatracker states? The material does not say.
