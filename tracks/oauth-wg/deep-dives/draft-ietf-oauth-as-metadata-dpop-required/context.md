# Context

## Trigger

The WG adopted the draft and published the first WG revision, -00. The Datatracker states are "Active", "I-D Exists" and "WG Document". The text is stable enough to write about.

## Why This Matters

Clients can see that an authorization server supports DPoP but not that it requires it, and RFC 9449 defines no error for a missing proof (Section 1). A client without DPoP support may learn this only after the user finished the authorization request (Section 1). The draft closes the gap with one metadata parameter that mirrors the RFC 9728 parameter for protected resources (Section 1, Section 3).

## Open Questions

- Which error a server returns for a missing DPoP proof is not defined (Section 1, Section 3).
- Whether the requirement covers endpoints beyond the pushed authorization request and token endpoints is not stated (Section 3, Section 5.1).
- What a client without DPoP support should do instead of starting the flow is not stated (Section 3).
