# Deep Dive: openid/authzen

> In one line: the OpenID AuthZEN repository holds the Authorization API 1.0, a set of draft profiles built on it (COAZ, access request and approval, obligations, OAuth token issuance) and an interoperability harness, and its spec text is changing quickly.

## What this is

The repository holds the output of the OpenID AuthZEN working group. Its core is the AuthZEN authorization API, versioned as markdown in `api/authorization-api-1_0.md` and rendered to HTML by a GitHub workflow. Around that core sit draft documents that reuse the API: COAZ maps the information model of another protocol (such as MCP) into an AuthZEN request, the Access Request and Approval Profile handles denials through an approval workflow, Obligations Core lets a decision carry mandatory actions, and the OAuth profiles externalize an authorization server's token issuance decision. The material staged for this deep dive is only the README and the titles of recent pull requests, so the text of the specifications themselves was not read. Everything below about what a document does comes from the README's one-paragraph descriptions, and anything finer is marked as unverified.

## How it works

The README does not give a protocol flow. The diagram below shows only the relationships the README states between the documents, not message formats.

```mermaid
flowchart TD
    API[Authorization API 1.0]
    IANA[IANA registries draft]
    COAZ[COAZ framework]
    MCP[COAZ-MCP binding]
    ARAP[Access Request and Approval Profile]
    AROP[Access Request OAuth Profile]
    OBL[Obligations Core]
    STD[Standard Types Profile]
    ISS[OAuth Token Issuance Profile]
    TX[Token Exchange Binding]
    CLM[Authorization Claims Profile]
    IANA --> API
    COAZ --> API
    MCP --> COAZ
    ARAP --> API
    AROP --> ARAP
    OBL --> API
    STD --> OBL
    ISS --> API
    TX --> ISS
    CLM --> API
```

1. The Authorization API is the base. The README says the IANA registries draft establishes the registries it needs: the "AuthZEN" registry group, the PDP Metadata registry, the `authzen-configuration` well-known URI and the `authzen` URN sub-namespace.
2. COAZ is described as protocol-neutral. COAZ-MCP is its binding for MCP and defines how MCP JSON-RPC messages map into Authorization API requests.
3. The Access Request and Approval Profile specifies an approval workflow for denials. Companion profiles cover a request catalog, bulk requests, callback notifications and actor delegation. The OAuth binding makes an approved request complete as an issued access token, using the Deferred Token Response, CIBA or the Transaction Authorization Challenge.
4. Obligations Core lets a PDP attach mandatory, machine-readable obligations to a decision. The PEP opts in through `supported_mandatory_extensions`, and processing is fail-closed. The Standard Types Profile defines `step-up`, `notification` and `session_termination`.
5. The OAuth Token Issuance Profile externalizes the authorization server's decision to issue a token and lets the response shape what is issued. The Token Exchange Binding and the Authorization Claims Profile (claims `groups`, `roles`, `entitlements`, sourced from Resource Search) build on it.

## Use cases

- An MCP server or gateway that wants each JSON-RPC call (for example a tool call or `completion/complete`) decided by an external PDP, using COAZ-MCP mappings.
- An authorization server that asks a PDP whether to issue a token and what it may contain, using the OAuth Token Issuance Profile or its Token Exchange Binding.
- An application whose PEP gets a denial and then routes the user into an approval workflow, using the Access Request and Approval Profile, with an access token as the outcome in the OAuth binding.
- A PEP that must honor PDP-attached obligations such as step-up authentication or session termination, using Obligations Core and the Standard Types Profile.
- A vendor testing a PDP or PEP against the Todo application scenario in the interop harness.

## Why This Matters Now

- **Trigger**: Two PRs merged in one day (#810, #815) on a working group deliverable with 22 open PRs, so the spec text is moving.
- **Source evidence**: The recent pull request list names #810 "COAZ framework: for_each fan-out for evaluations entries" and #815 "Token issuance: let a per-type binding supply cell evaluations and decomposition", both merged. Open PRs include #735, #734 and #813 for COAZ-MCP, #790 "Authorization 1.0 Errata 1 Working PR", #818 on PDP metadata when it is unavailable, #802 "Add the AuthZEN Extensibility Model draft" and #608 "Add Subject-Side Access Challenge Profile (S-ARAP), Draft 00".
- **Expected impact**: Implementers of COAZ, token issuance or ARAP should expect text to change under them, and an errata track exists for the 1.0 API. The impact of each PR is not known from the material, because only titles were staged.

## What Changed

- Spec/document change summary: The material has no diffs. By title, #810 adds a `for_each` fan-out to `evaluations` entries in the COAZ framework, and #815 lets a per-type binding supply cell evaluations and decomposition in token issuance. Also merged by title: #817 drops an inner `$` from the `completion/complete` id expression in COAZ-MCP, #792 makes spec clarifications from the certification review, #697 splits the Obligations profile in two (an extension and a profile of it), #801 adds the first draft of the IETF spec for IANA registration, and #798 tracks the adopted DTR draft and a rewritten transaction challenge binding in the Access Request OAuth Profile. Whether these are normative changes is not stated.
- Compatibility or migration concerns: The material does not say. The split of Obligations (#697) and the rewritten transaction challenge binding (#798) read as structural changes, and a COAZ-MCP default-mappings PR (#735) targets "MCP 2026-07-28", which ties those mappings to a specific MCP revision. Implementers of earlier text should diff the documents.

## Technical Analysis

- Threat model implications: The README says Obligations Core processing is fail-closed and that a PEP commits to enforcing obligations through opt-in and negotiation. The README does not say how a PDP detects a PEP that ignores them. Open PR #759 adds a security consideration for repeated irreversible actions in ARAP, and #756 is about binding and comparing the actor, so the actor and approval scope are areas under active security work. Details are not in the material.
- Protocol flow implications: In the OAuth binding of the access request profile, approval completes as an issued token and not as a re-evaluation. In the token issuance profile the PDP decision response shapes what is issued. Both move trust in the token's contents onto the PDP response. The wire format is not in the material.
- Interop concerns: Documents are rendered by a per-document build matrix, and a failing document is named in the job title. The interop harness currently has one scenario, a Todo application with a TypeScript backend and React front end. The README does not say that scenario covers any of the profiles.

## Open Questions

- What exactly do #810 and #815 change, and are they compatible with earlier drafts? The material has titles only.
- How is the 1.0 Errata 1 working PR (#790) related to the errata PRs already merged (#792, #653)? The material does not say.
- Will the Extensibility Model draft (#802) change how Obligations Core's `supported_mandatory_extensions` and ARAP's recursive extension rule (#753) work? Titles only.
- COAZ-MCP has three open PRs (#735, #734, #813) on default mappings, mappings in tool `_meta`, and filtering of list results. Which will land, and does any change existing mappings?
- The README does not say which documents are adopted working group drafts and which are individual proposals, beyond the "Draft" labels.

## Experiments

- [ ] Lab 1: Build one document locally with `kramdown-rfc2629` and `xml2rfc` as the README describes, then compare the rendered `profiles/authzen-coaz-framework-1_0.md` before and after #810 to see the `for_each` change.
- [ ] Lab 2: Take the COAZ-MCP binding and map a sample `completion/complete` request into an AuthZEN request, checking the id expression against the version before #817.
- [ ] Lab 3: Run the Todo interop scenario against a PDP and note which of the draft profiles, if any, the scenario exercises.

## Sources

- <https://github.com/openid/authzen>
- <https://openid.github.io/authzen>
- <https://authzen-interop.net>
