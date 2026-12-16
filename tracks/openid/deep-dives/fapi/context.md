# Context

## Trigger

`subject.json` gives no reason for the pick (`ai_note` is empty). In `tracks/openid/data/normalized/candidates.json`, `openid/fapi` is the highest-ranked candidate in the `openid` track without a deep dive (rank 6, score 11.0, 14 pull requests merged in the last 30 days).

## Why This Matters

The repository is where the FAPI Working Group edits the working copies of the FAPI 1.0 and FAPI 2.0 specifications. FAPI-CIBA draft 04 (merged 18 November 2026) makes unsigned backchannel authentication requests the default and moves TLS and algorithm requirements to the FAPI profile in use. The FAPI 2.0 Implementation Advice is gaining sections on downgrade attacks, native applications and end-user identity through #893, which was still open on 16 December 2026.

## Open Questions

- Will #893 land #877 (PKCE downgrade) and #879 (confirming the same end-user) as written? Its body says neither is approved on GitHub yet.
- Will FAPI-CIBA draft 04 be proposed as a new Implementer's Draft? The last one is Implementer's Draft 1 (2019).
