# Deep Dive: OAuth Actor Profile for Delegation (draft-ietf-oauth-actor-profile-00)

> In one line: a profile of the RFC 8693 `act` claim that names each delegated actor by an issuer-scoped `(act.iss, act.sub)` pair, defines how the chain and the presenter's key move between token types, and tells resource servers to authorize the (subject, actor) pair.

## What this is

RFC 8693 defines the `act` claim but leaves open how a composite token is represented, which namespace an actor identifier belongs to, and how `act` survives conversion between token types (Section 1). This draft closes five gaps it lists: no issuer-scoped actor identity, inconsistent actor representation across token types, implicit delegation through client identity, no discovery of support, and no actor classification rules. A delegated token carries `sub` for the subject, a nested `act` object for the current actor (outermost) and prior actors, and `client_id` for the OAuth client. The top-level `cnf` binds the current presenter, which is the outermost actor (Sections 3.2, 3.7). The draft covers JWT assertion grants (including ID-JAG), JWT access tokens and Transaction Tokens, and it adds metadata and error codes. It is the first working group revision (`-00`), adopted from `draft-mcguinness-oauth-actor-profile-02` with no technical changes (Document History).

## How it works

The flow below is the cross-domain travel-booking example from Appendix A.

```mermaid
sequenceDiagram
    participant Asst as Travel assistant
    participant EAS as Enterprise AS
    participant TAS as Travel provider AS
    participant Tool as Booking tool
    participant TTS as TTS
    participant Inv as Inventory service
    Asst->>EAS: Token Exchange with Alice's ID Token, client assertion as actor_token, DPoP proof
    EAS-->>Asst: ID-JAG with act naming the assistant, cnf.jkt for AgentJKT
    Asst->>TAS: jwt-dpop grant with the ID-JAG and a DPoP proof
    TAS-->>Asst: Access token with the chain unchanged, still bound to AgentJKT
    Asst->>Tool: API call with the access token and a DPoP proof
    Tool->>TTS: Token Exchange with the access token, workload credential as actor_token, WPT for ToolJKT
    TTS-->>Tool: Transaction Token with the tool as outermost actor and the assistant nested, cnf.jkt for ToolJKT
    Tool->>Inv: Call with the Transaction Token
```

1. The enterprise AS confirms that Alice permits the assistant to act, then issues an ID-JAG whose `act` names the assistant and whose `cnf.jkt` is the assistant's key (Appendix A.1).
2. The travel provider AS validates the ID-JAG, checks that it trusts the enterprise AS to assert this delegation, verifies the DPoP proof against `cnf.jkt`, and carries the chain unchanged into an access token (Section 4, Appendix A.2).
3. The booking tool cannot reuse that token because it is bound to the assistant's key. It exchanges the token at the TTS, which adds the tool as the outermost actor over the inbound chain and binds the result to the tool's key (presenter rebind, Section 5.4, Appendix A.3).
4. The inventory service authorizes Alice and the booking tool as a pair. The assistant is prior-actor context kept for audit (Sections 3.6.1, 8.2).

## Use cases

- An AI agent acts for a user across organizations: an enterprise AS issues an ID-JAG naming the agent, and a partner AS and its tools carry the actor forward (Appendix A).
- A workload acts for another workload: a report worker exchanges a billing job's access token, and the Reports API authorizes the pair and returns `actor_unauthorized` for a job the policy does not cover (Appendix B).
- A resource server advertises `actor_profile_required: true` so clients and authorization servers know a delegated request needs a conforming token or an introspection path with equivalent claims (Section 10.2).
- An authorization server moves a bearer token to a sender-constrained one by rebinding to a new actor with a new key (Section 5.4).
- An operator of an introspection endpoint filters inner actors for privacy and signals it with `chain_complete: false` (Section 8.3).

## Why This Matters Now

- **Trigger**: The call for adoption opened on 3 December 2026, and the chairs declared the document adopted on 18 December 2026, the date of `-00`. The thread still discusses whether a resource server should be able to tell the subject's consent from authorization based on policy. The Datatracker states are Active, I-D Exists and WG Document.
- **Source evidence**: The draft requires issuer-scoped actor identifiers (Section 3.4), one output-chain table (Section 3.6.2), one presenter-transition table (Section 5.4), one resource server procedure (Section 8.1), and new metadata, error and introspection names for IANA (Section 15).
- **Expected impact**: Deployments that put agents and workloads in `act` get one shared reading of who the actor is and which key presents the token. The draft leaves delegation approval, trust frameworks and identifier mappings to deployment policy (Section 3.3), so interoperability depends on bilateral agreements. This impact is a reading of the text, not a claim the draft makes.

## What Changed

- Spec/document change summary: This section follows the draft's own Document History. A comparison of the two texts agrees with it: only the name, dates, repository links and history labels differ. `-00` is the first working group version, adopted from `draft-mcguinness-oauth-actor-profile-02` with no technical changes. That `-02` added Omitting Prior Actors (Section 3.6.3), consolidated the processing into one output-chain table, one presenter-transition table, Common Issuance Rules and one resource server procedure, rejected rebind of a DPoP- or mTLS-bound assertion grant and refresh tokens issued by another AS, made `sub_profile` optional, defined when conformance is required, and added companion-profile extension points (Section 11).
- Compatibility or migration concerns: An `act` object without `iss` conforms to RFC 8693 but not to this profile. Where conformance is required it is rejected, and an AS must not add `iss`, drop the inbound `act`, or carry such a chain into a conforming output (Section 3.4). The draft removed its migration guidance. It requires `jti` in assertion grants although RFC 7523 makes it optional (Section 4.1), and it makes an ID-JAG without an enforced grant-level sender constraint single-use (Section 4.3).

## Technical Analysis

- Threat model implications: Injected or forged `act` claims allow impersonation, so the RS validates the signature and issuer trust first (Section 13.1). Inner actors are endorsed only by the carrier token's signature and are never used for access control (Section 3.6.1). A self-issued assertion grant is rejected by default, and enabling one needs extra controls inside a single trust domain (Sections 4.2, 13.2). An RS that checks only `sub` is open to a confused deputy (Section 13.3). Rebind needs no proof from the prior presenter, so a requester holding a leaked bound access token or Transaction Token can rebind it to an actor it establishes, if that actor is authorized to act for the subject and local policy lets the requester exchange such tokens (Section 13.8). Revocation under RFC 7009 does not revoke the delegation or downstream tokens (Section 13.11).
- Protocol flow implications: In Token Exchange, the new outermost actor comes only from an `actor_token`, the authenticated client on the `may_act` path at a non-TTS AS, or a companion-profile source (Section 3.6). On other grants, an independent delegation basis can supply it (Section 6.5). The output chain follows the first matching row of Table 4. The presenter is continued (bound or bearer) or rebound (Table 7). A bound assertion grant cannot be rebound (Section 5.1.1). Error codes depend on the grant type: `invalid_request` on Token Exchange and `invalid_grant` on assertion grants, with a stated precedence order (Section 9). Introspection must return `act`, `scope` and `sub`, `iss` when the AS has a stable issuer identifier, and `cnf` for sender-constrained tokens (Section 8.3).
- Interop concerns: Depth 1 is the interoperable minimum and cross-domain implementations SHOULD support depth 4 or more, and an over-limit chain is rejected rather than truncated (Sections 3.6.1, 3.6.2). Omission of prior actors is usable only where a profile or trust agreement defines the marking, and an implementation of this document alone cannot recognize it (Section 3.6.3). Unrecognized `act` members and companion claims are ignored (Sections 3.4, 11). Metadata is advisory and does not guarantee acceptance (Section 10). The Transaction Token presenter proof is left to the deployment profile (Section 5.1.3).

## Open Questions

- How should consent and delegated authority be treated? The draft says a grant, consent record, `may_act` claim or policy rule can authorize an actor only after the actor's identity is established, and `may_act` never itself establishes the actor (Sections 3.6, 5.3). It defines no claim that says which basis was used, so a resource server cannot tell consent from policy, which is the question raised on the list.
- Rebind needs no agreement from the prior presenter, and the draft says no check shows that the prior presenter agreed to the handoff (Section 13.8). Are the delegation check and the requester-side exchange policy enough?
- Omission markings are left to a permitting profile or trust agreement, and the draft names none (Section 3.6.3). How will `chain_complete` and the marking line up (Section 8.3)?
- Metadata cannot express per-scope or per-path actor type limits or authorization-code actor selection (Section 10.3), and `actor_profile_required` applies to the whole resource (Section 10.2).
- Per-hop key provenance is out of scope (Sections 3.7, 13.8). Which companion profile will define it?
- Opaque access tokens as Token Exchange inputs are outside the interoperable scope (Section 3.3), and refresh behavior and revocation are deployment-specific (Sections 5.1.5, 13.11).
- Normative dependencies include individual drafts: `draft-mora-oauth-entity-profiles-02` and `draft-parecki-oauth-jwt-dpop-grant-02` (Section 16.1).

## Experiments

- [ ] Lab 1: Build a two-AS setup and run the Appendix A flow (ID Token to ID-JAG to access token to Transaction Token). Check that `act` nests as in Figure 1, and `cnf.jkt` changes at the rebind. Then replay the ID-JAG: this one is DPoP-bound, so replay prevention is only a SHOULD, while an unbound one must fail with `invalid_grant` (Table 5).
- [ ] Lab 2: Send an RS a token with `act` lacking `iss`, a chain deeper than its limit, and a token whose subject is allowed but whose actor is not. Check for `invalid_token` and `actor_unauthorized` with HTTP 401 and 403 as in Table 8.
- [ ] Lab 3: Present a leaked DPoP-bound access token to a TTS or AS with a different workload credential, and observe whether the delegation check or local policy blocks the rebind (Section 13.8).

## Sources

- <https://datatracker.ietf.org/doc/draft-ietf-oauth-actor-profile/00/>
- <https://github.com/oauth-wg/draft-ietf-oauth-actor-profile> (source repository, as cited in the draft)
- [Call for adoption, 3 December 2026](https://mailarchive.ietf.org/arch/msg/oauth/p_KbUTNAYJU_6oSPv6gfKFOOr4A/)
- [Adoption declared by the chairs, 18 December 2026](https://mailarchive.ietf.org/arch/msg/oauth/mQcT_3WZVB-mGvdque6o_34fM_Q/)
- [List message on consent versus policy](https://mailarchive.ietf.org/arch/msg/oauth/sGIDceObNZblDj-VNCYPoxRYo38/)
