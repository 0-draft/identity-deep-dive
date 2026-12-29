# Spec Notes

## References

Normative, as listed in Section 16.1: RFC 6749, 6750, 7009, 7519, 7521, 7523, 7800, 8705, 7662, 8414, 9728, 8693, 9068, 8707, 9449, RFC 2119 and RFC 8174 (BCP 14), OpenID Connect Core 1.0, `draft-ietf-oauth-transaction-tokens-11`, `draft-ietf-wimse-workload-creds-03`, `draft-ietf-wimse-wpt-02`, `draft-ietf-oauth-identity-assertion-authz-grant-06`, `draft-mora-oauth-entity-profiles-02` and `draft-parecki-oauth-jwt-dpop-grant-02`.

Informative, as listed in Section 16.2: RFC 8792, `draft-ietf-oauth-identity-chaining-17` and OpenID Federation 1.0.

## Key Changes

`diff.txt` is not staged. The draft's Document History says `-00` is the first working group version, adopted from `draft-mcguinness-oauth-actor-profile-02` with no technical changes. What the specification defines:

- Actor object: `sub` and `iss` REQUIRED, `sub_profile` OPTIONAL, `(act.iss, act.sub)` is the canonical actor identifier, and `client_profile` MUST NOT appear in `act` (Section 3.4).
- Chains: one linear nested `act` chain, a local depth limit with depth 1 as the interoperable minimum, inner actors informational only, and no silent truncation (Sections 3.6, 3.6.1, 3.6.2).
- Output chain by request (Table 4) and presenter transitions: continuation (bound or bearer) and rebind (Table 7, Section 5.4).
- JWT assertion grant rules: `jti` required, self-issued grants rejected by default, `cnf` verification and single-use replay rules (Sections 4.1 to 4.3).
- Token Exchange input rules per subject_token and actor_token type, `may_act` as an authorization input only, and TTS rules (Sections 5, 7).
- Resource server procedure, actor authorization of the (subject, actor) pair, and introspection members including `chain_complete` (Section 8).
- Error code `actor_unauthorized` and error precedence (Section 9).
- Metadata `actor_profile_token_exchange` and `actor_profile_required`, and the grant profile URN `urn:ietf:params:oauth:grant-profile:actor-profile` (Sections 10, 15).

## Impact Analysis

- Upstream: It builds on RFC 8693 (`act`, `may_act`), RFC 9068, RFC 7523, RFC 9449, RFC 8705, Transaction Tokens, ID-JAG and Entity Profiles (`sub_profile`, `entity_profiles_supported.actor`). It narrows ID-JAG's choice of token type for a grant without `cnf` (Section 4.3), makes `jti` required (Section 4.1), and relies on two individual drafts as normative references (Section 16.1).
- Downstream: Authorization servers, Transaction Token Services and resource servers that handle delegated agent or workload tokens would implement the processing rules. Resource servers would add (subject, actor) authorization, and companion profiles are expected for provenance and omission markings (Sections 3.6.3, 11). IANA is asked for one URN, two metadata names, one error and one introspection member (Section 15).
- Compatibility: A token whose `act` lacks `iss` is not conforming and is rejected where conformance is required (Section 3.4). A resource without a delegated-access requirement can still accept a token without `act` (Section 8.1). Advertising support in metadata does not itself require conformance for an exchange (Section 3.1). An implementation that conforms only to the core profile ignores companion claims (Section 11).
