# Deep Dive: openid/fapi

> In one line: the official OpenID Foundation FAPI Working Group repository, which holds the FAPI 1.0 and FAPI 2.0 drafts and related documents and builds them into the published drafts site.

## What this is

The README calls this the official repository of the OpenID Foundation FAPI Working Group. It holds two families of specifications: FAPI 1.0, described as a profile of OpenID Connect, and FAPI 2.0, described as a profile of OAuth 2.0. Related documents sit alongside them: the Client Initiated Backchannel Authentication (CIBA) profile, JWT Secured Authorization Response Mode for OAuth 2.0 (JARM), Grant Management, an attacker model, and Implementation and Deployment Advice. The latest drafts are built automatically from the repository and published at <https://openid.github.io/fapi/>, and the README says these reflect in-progress edits while the official specifications are published at <https://openid.net/specs/>. The material staged for this deep dive is only the README and a list of recent pull request titles, so it does not show the contents of any specification.

## How it works

```mermaid
flowchart TD
    C[Contributor] --> CA[Execute Contributor Agreement]
    CA --> I[File an issue in the issue tracker]
    I --> PR[Open a pull request against the repository]
    PR --> R[openid/fapi repository]
    R --> B[Automatic build of the drafts]
    B --> D[In-progress drafts at openid.github.io/fapi]
    R -.-> O[Official specifications at openid.net/specs]
```

1. A contributor executes the Contributor Agreement, either by electronic signature or by a signed paper form sent to the working group owner address.
2. The contributor files an issue in the issue tracker before contributing.
3. Changes arrive as pull requests, and the README requires that contributed code compiles without error.
4. Merged changes are built automatically and published as in-progress drafts at <https://openid.github.io/fapi/>.
5. The official specifications are published separately at <https://openid.net/specs/>. The staged material does not describe how a draft in this repository becomes an official specification (the dotted edge in the diagram is the README's distinction, not a described step).

## Use cases

- An implementer of a financial-grade authorization server or client checks the latest FAPI 2.0 Security Profile and Message Signing drafts for changes before the official publication catches up.
- A deployer reads the Implementation and Deployment Advice for practical guidance, for example on downgrade of PKCE or JARM, native applications and certificates, as the pull request titles indicate.
- An implementer of decoupled authentication follows the FAPI-CIBA profile draft, whose recent pull requests cover unsigned backchannel authentication requests, binding message limitations and inherited TLS and JWS/JWE requirements.
- A working group participant or reviewer wants to propose a change and needs the contribution process: agreement, issue, then pull request.
- A security reviewer reads the Attacker Model and the Cross-Browser Payment Initiation Attack document to understand the threats the profiles address.

## Why This Matters Now

- **Trigger**: `subject.json` gives no reason (`ai_note` is empty). The repository was selected as a candidate in the `openid` track.
- **Source evidence**: The recent pull request list shows a burst of work: many Implementation Advice pull requests (#873 to #882, #874, #893 open to land #875 to #882 on master), FAPI-CIBA changes (#865 to #867, #869 "prepare draft 04 for publication"), and build changes (#855 replaces Bitbucket Pipelines with GitHub Actions and adds pull request previews).
- **Expected impact**: Based on the titles only, the Implementation Advice document and the FAPI-CIBA draft are changing now, and CIBA draft 04 is being prepared for publication. The material does not show the text of these changes, so their effect on implementers cannot be assessed from it.

## What Changed

- Spec/document change summary: There is no previous revision to diff. From the pull request titles: Implementation Advice gained sections on organization-level certificates (#875), JARM downgrade (#876), PKCE downgrade (#877, open), native applications (#878), confirming the same end-user (#879, open), errors shown to the end-user (#880), consent and authorization screens (#881), a README entry and document history (#882), and restricting echoed `x-fapi-interaction-id` values to UUIDs (#874). FAPI-CIBA gained unsigned backchannel authentication requests by default (#865), binding message limitations (#866), inherited TLS and JWS/JWE requirements (#867) and draft 04 preparation (#869), and its references and security analysis were updated (#861). Other titles: grant management typo fixes (#858), "Changed Financial-grade to FAPI" with the implementation advice document added (#850), a `last_updated_at` change (#870), README link fixes (#868, #888), and removal of a leftover Bitbucket redirect and placeholder files (#860).
- Compatibility or migration concerns: The titles #865 and #874 suggest behaviour changes (unsigned requests by default, restricting echoed values), but the material does not show their normative text, so any compatibility effect is unverified. The rename from "Financial-grade" to FAPI (#850) may affect how documents are referred to.

## Technical Analysis

- Threat model implications: The README lists a FAPI 2.0 Attacker Model and a Cross-Browser Payment Initiation Attack document, so the profiles are framed around specific attacks. Pull request titles on PKCE downgrade (#877) and JARM downgrade (#876) point to downgrade attacks as a topic of the advice. The material does not include the analysis itself.
- Protocol flow implications: FAPI 1.0 is described as a profile of OpenID Connect and FAPI 2.0 as a profile of OAuth 2.0, so the two families build on different base protocols. FAPI-CIBA is listed under both. The staged material shows no protocol flows.
- Interop concerns: Because FAPI 1.0 and FAPI 2.0 are separate profiles of different base protocols, a deployment must know which family it targets. The in-progress drafts differ from the published specifications, so an implementer should state which version they tested against. Which part of FAPI 1.0 is Part 1 or Part 2 is only named, not described, in the material.

## Open Questions

- What does each open pull request (#877 PKCE downgrade, #879 confirming the same end-user, #893 landing #875 to #882 on master) require of implementers? The material gives titles only.
- Which text does "unsigned backchannel authentication requests by default" (#865) change, and how does it interact with FAPI 2.0 Message Signing? The material does not say.
- How and when does a draft in this repository become an official specification at <https://openid.net/specs/>? The README does not describe it.
- Why is FAPI-CIBA listed under both FAPI 1.0 and FAPI 2.0 in the README? The README does not explain it.

## Experiments

- [ ] Lab 1: Clone the repository, read the README links, and diff the in-progress FAPI 2.0 Security Profile draft at <https://openid.github.io/fapi/> against the version at <https://openid.net/specs/> to see what is not yet official.
- [ ] Lab 2: Read the merged and open Implementation Advice pull requests (#875 to #882, #893) and, for the PKCE downgrade topic, test a lab authorization server that accepts a request without a `code_challenge` to see whether the advice would flag it.
- [ ] Lab 3: Read the FAPI-CIBA pull requests #865 to #867 and write a test plan for a backchannel authentication request sent unsigned versus signed.

## Sources

- <https://github.com/openid/fapi>
- <https://openid.github.io/fapi/>
- <https://openid.net/specs/>
- <https://openid.net/wg/fapi/>
