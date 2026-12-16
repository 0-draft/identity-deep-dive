# Deep Dive: openid/fapi

> In one line: the official OpenID Foundation FAPI Working Group repository, which holds the working copies of the FAPI 1.0 and FAPI 2.0 specifications and related documents and builds them into the drafts site at <https://openid.github.io/fapi/>.

## What this is

The README calls this the official repository of the OpenID Foundation FAPI Working Group. It lists two families: FAPI 1.0, "a profile of OpenID Connect", and FAPI 2.0, "a profile of OAuth 2.0". FAPI 1.0 has Part 1 (Baseline Security Profile), Part 2 (Advanced Security Profile), the Client Initiated Backchannel Authentication (CIBA) profile, JWT Secured Authorization Response Mode for OAuth 2.0 (JARM) and the Implementation and Deployment Advice. FAPI 2.0 has the Security Profile, Message Signing, the Attacker Model, Grant Management and the same CIBA profile. "Other documents" are the Cross-Browser Payment Initiation Attack and the Implementation and Deployment Advice again. A separate FAPI 2.0 Implementation Advice (`FAPI_2_0_Implementation_Advice.md`) is in the repository but not yet in the README on `master`; open pull request #893 adds it.

The README says the drafts built from the repository "reflect in-progress edits; the official specifications are published at <https://openid.net/specs/>". On the working group's specifications page (checked 16 December 2026), FAPI 2.0 Security Profile, Message Signing and Attacker Model, FAPI 1.0 Part 1 and Part 2, and JARM are Final Specifications. FAPI-CIBA and Grant Management for OAuth 2.0 are Implementer's Drafts (Implementer's Draft 1 for each). Neither advice document is listed there.

## How it works

```mermaid
flowchart TD
    C[Contributor] --> CA[Execute Contributor Agreement]
    CA --> I[File an issue in the issue tracker]
    I --> PR[Open a pull request against the repository]
    PR --> R[master branch of openid/fapi]
    PR --> P[PR preview of changed drafts]
    R --> B[GitHub Actions build of all drafts]
    B --> D[In-progress drafts at openid.github.io/fapi]
    R -.-> V[Implementer's Draft or Final Draft: review period and member vote]
    V -.-> O[Official specifications at openid.net/specs]
```

1. A contributor executes the Contributor Agreement, either by electronic signature (and notifying `openid-specs-fapi-owner@lists.openid.net`) or by a signed paper form sent to that address.
2. The README says contributors "MUST file an issue" in the GitHub issue tracker before contributing.
3. Changes arrive as pull requests, and the README says contributors "MUST test that the contributed code compiles without error". Since #855 (merged 17 September 2026), GitHub Actions builds every draft on pull requests and on pushes to `master`, posts per-PR previews under `PREVIEW-DO-NOT-USE/pr-<N>/`, and publishes `master` builds to GitHub Pages. This replaced Bitbucket Pipelines and the `openid.bitbucket.io` site. The working group's specifications page still links the CIBA and Grant Management working copies at `openid.bitbucket.io`.
4. Builds of `master` are the in-progress drafts at <https://openid.github.io/fapi/>.
5. The README does not describe how a draft becomes official. The OpenID Foundation's "Developing an OpenID Standard" page does: a working group may propose a draft as an Implementer's Draft or later a Final Draft, each with a review period (45 and 60 days) and a member vote, and approval needs "a simple majority representing 20% of OpenID members". The Foreword in the FAPI drafts describes the Final step as 60 days of public review and a member vote needing "approval by at least 50% of the members casting a vote".

## Use cases

- An implementer of a FAPI 2.0 authorization server or client works from the Final FAPI 2.0 Security Profile and Message Signing at <https://openid.net/specs/>, and reads the working copies here for edits made since (the Security Profile working copy is `fapi-security-profile-2_0-05`, last edited 1 April 2026).
- A deployer of FAPI 2.0 reads the FAPI 2.0 Implementation Advice (`FAPI_2_0_Implementation_Advice.md`). On `master` it covers the FAPI 2.0 framework documents, the `x-fapi-interaction-id` and `x-fapi-end-user-present` headers, DPoP versus MTLS, access token size, key management, troubleshooting and suspicious requests. Advice on organization-level certificates, JARM downgrade, PKCE downgrade, native applications, confirming the same end-user, errors shown to the end-user, and consent screens is in open pull request #893.
- An implementer of decoupled authentication follows the FAPI-CIBA draft 04, which can be used with FAPI 1.0 or FAPI 2.0. #865 made unsigned backchannel authentication requests the default, #866 added that a binding message does not protect against an attacker-controlled consumption device, and #867 replaced CIBA's own TLS and algorithm rules with those of the FAPI profile in use.
- An implementer of Grant Management for OAuth 2.0 tracks the working copy, which renamed the grant field `last_updated` to `last_updated_at` in -04 (#870).
- A working group participant or reviewer wants to propose a change and needs the contribution process: agreement, issue, then pull request.
- A security reviewer reads the FAPI 2.0 Attacker Model and the Cross-Browser Payment Initiation Attack document to understand the threats the profiles address.

## Why This Matters Now

- **Trigger**: `subject.json` gives no reason (`ai_note` is empty). In `tracks/openid/data/normalized/candidates.json`, `openid/fapi` is the highest-ranked candidate without a deep dive (rank 6, score 11.0), with 14 pull requests merged in the last 30 days.
- **Source evidence**: FAPI-CIBA changes #865, #866 and #867 merged on 18 November 2026, followed the same day by #869, which takes the working copy to draft 04 ("Last published text was Implementer's Draft 1 in 2019"). FAPI 2.0 Implementation Advice #873 and #874 merged to `master` on 17 and 18 November. #875 to #882 were opened as a stack and merged on 9 December, but each merge went into the next branch down, not `master`; #893 (open, approved) replays them onto `master`. #855 moved the build to GitHub Actions.
- **Expected impact**: FAPI-CIBA draft 04 changes what a FAPI 2.0 CIBA client and server do by default (unsigned requests) and drops CIBA's own TLS and algorithm lists. Once #893 lands, the FAPI 2.0 Implementation Advice adds advice on JARM and PKCE downgrade, app-to-app flows, confirming the same end-user and consent screens, and the README lists it under FAPI 2.0.

## What Changed

- Spec/document change summary: There is no earlier deep dive to diff against. On `master`: FAPI-CIBA #861 (references to RFC 9396, RFC 9493, RFC 10027/BCP 247 and the Final FAPI 2.0 Security Profile, and a citation of the FAPI 2.0 formal security analysis), #865 (unsigned backchannel authentication requests by default), #866 (binding message limitations), #867 (inherit TLS and JWS/JWE requirements) and #869 (draft 04 with a document history). FAPI 2.0 Implementation Advice #873 (front matter aligned with the other FAPI 2.0 drafts; "No advice text changes") and #874 (only echo `x-fapi-interaction-id` values that are UUIDs, otherwise set a new UUID; RFC 9562 replaces RFC 4122). Grant Management #858 (typo and example fixes) and #870 (`last_updated` renamed to `last_updated_at`, draft -04). Repository: #850 and #888 changed the README from "Financial-grade API" to FAPI 1.0 and FAPI 2.0 headings and a "FAPI WG Repository" title, #855 moved the build to GitHub Actions with PR previews, #860 removed Bitbucket redirect stubs and abandoned placeholder files, and #868 fixed the README links for CIBA and FAPI 2. Not yet on `master`: #875, #876, #878, #880, #881 and #882 (merged into the stack only), #877 and #879 (open), all carried by #893.
- Compatibility or migration concerns: #865 is normative. A FAPI-CIBA authorization server "shall support unsigned backchannel authentication endpoint requests ... unless a FAPI 2.0 profile requires signed requests"; with FAPI 1.0 it "shall also support signed" requests limited by `nbf` and `exp` to 60 minutes; with FAPI 2.0 the client "should send unsigned authentication requests". Before, FAPI 1.0 servers already had to support both, and FAPI 2.0 had only a note that both were supported. #867 removes CIBA's own TLS 1.2, `PS256`/`ES256` and `RSA1_5` clauses, so the requirements now come from FAPI 1.0 Parts 1 and 2 or the FAPI 2.0 Security Profile. #874 is a "shall" clause that applies "if an ecosystem adopts `x-fapi-interaction-id`", in an advice draft whose Warning says it is "not an OIDF International Standard": a server that echoed any client value now replaces non-UUID values. #870 renames a field in the grant representation, so Grant Management clients and servers built on -03 do not match -04.

## Technical Analysis

- Threat model implications: The FAPI 2.0 Attacker Model is Final and the working group page describes the Security Profile as "Formally verified under FAPI 2.0 Attacker Model". FAPI-CIBA now cites the FAPI 2.0 formal security analysis (#861) and states that a binding message does not help when the consumption device is attacker-controlled, because it can show the same message and copy the client's name and branding (#866). In #893, the advice says a client that requested JARM from a server advertising JARM should reject a response whose `code` and `state` arrive outside a `response` JWT (#876), and points a server that also serves clients without PKCE to RFC 9700 Section 4.8.2, which requires rejecting a token request carrying a `code_verifier` when the authorization request had no `code_challenge` (#877).
- Protocol flow implications: FAPI 1.0 is described as a profile of OpenID Connect and FAPI 2.0 as a profile of OAuth 2.0. FAPI-CIBA is listed under both because its Introduction says it "may be used with either" FAPI 1.0 Parts 1 and 2 or the FAPI 2.0 Security Profile; draft 04's document history adds "Allow this profile to be used with FAPI 2.0 as well as FAPI 1.0". The profile allows only poll and ping modes and forbids push.
- Interop concerns: A deployment must state which family it targets, because FAPI-CIBA's requirements split on it (signed requests, `nbf`/`exp`, which TLS and algorithm rules apply). Final specifications, Implementer's Drafts and the working copies here differ: FAPI-CIBA's last approved text is Implementer's Draft 1 (2019), while the working copy is draft 04. An implementer should name the version tested against.

## Open Questions

- Will #893 merge with the #877 (PKCE downgrade) and #879 (confirming the same end-user) text as it stands? Its body says neither is approved on GitHub yet, although the pull request as a whole shows an approving review.
- Which FAPI 2.0 profile would "require signed requests" under #865? FAPI 2.0 Message Signing's working copy does not mention CIBA.
- Will FAPI-CIBA draft 04 be proposed as a new Implementer's Draft? #869 calls it "a new working group draft".
- When will the working group's specifications page stop linking `openid.bitbucket.io` working copies, now that the drafts are on `openid.github.io`?

## Experiments

- [ ] Lab 1: Diff the FAPI 2.0 Security Profile working copy at <https://openid.github.io/fapi/fapi-security-profile-2_0.html> against the Final at <https://openid.net/specs/fapi-security-profile-2_0-final.html> to see what changed after Final.
- [ ] Lab 2: Read #877 in #893, then run a lab authorization server that serves both PKCE and non-PKCE clients. Get a code with an authorization request that has no `code_challenge`, send a token request that includes a `code_verifier`, and check that the server rejects it as RFC 9700 Section 4.8.2 requires.
- [ ] Lab 3: Against FAPI-CIBA draft 04, send a backchannel authentication request unsigned and signed to a lab server configured for FAPI 2.0 and then for FAPI 1.0. With FAPI 1.0, also send a signed request whose `exp` is more than 60 minutes after `nbf` and check that it is rejected.

## Sources

- <https://github.com/openid/fapi> (README and files on `master`, 16 December 2026)
- Pull requests openid/fapi #850, #855, #858, #860, #861, #865 to #870, #873 to #882, #888, #893 (bodies and diffs)
- <https://openid.github.io/fapi/>
- <https://openid.net/specs/>
- <https://openid.net/wg/fapi/specifications/>
- <https://openid.net/foundation/developing-openid-standards/>
