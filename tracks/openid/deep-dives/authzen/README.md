# Deep Dive: openid/authzen

> In one line: the OpenID AuthZEN repository holds the Authorization API 1.0 (an OpenID Final Specification since January 2026, with errata collected on a separate branch), draft profiles built on it (COAZ, access request and approval, obligations, OAuth token issuance) and interop harnesses; #810 and #815, merged on 3 December 2026, add normative text to the COAZ framework and the token issuance profile.

## What this is

The repository (commit `8144cbd`, 7 December 2026) holds the output of the OpenID AuthZEN working group. Its core is the Authorization API, versioned as markdown in `api/authorization-api-1_0.md` and rendered to HTML by `.github/workflows/jekyll-gh-pages.yml`. The OpenID Foundation announced on 12 January 2026 that its membership approved Authorization API 1.0 as an OpenID Final Specification, which "is not subject to further revision". Fixes to 1.0 go to the `authorization-1-0-errata` branch. #790 "Authorization 1.0 Errata 1 Working PR" merges that branch into `main` once the working group agrees to cut the errata release.

Around the API sit draft documents, each titled "Draft 1":

- COAZ Framework and its MCP binding, COAZ-MCP (`profiles/authzen-coaz-framework-1_0.md`, `profiles/authzen-coaz-mcp-binding-1_0.md`).
- Access Request and Approval Profile (ARAP) with Catalog, Bulk, Callback and Actor companion profiles, and the Access Request OAuth Profile (AROP).
- Obligations Core and its Standard Types Profile, split out of one Obligations profile by #697.
- OAuth 2.0 Token Issuance Profile, its Token Exchange Binding, and the Authorization Claims Profile (`profiles/authzen-oauth/`).
- `api/draft-tulshibagwale-authzen-registries.md`, an IETF Internet-Draft (`-00`) that sets up the IANA registries the API needs.

The OpenID Foundation's AuthZEN specifications page lists COAZ Framework 1.0, COAZ-MCP Binding 1.0, ARAP 1.0 and "AuthZEN Profile for Obligations 1.0" (the name before #697) as Working Group Drafts. The other drafts are in the repository but not on that page.

## How it works

The diagram shows which document builds on which, taken from each document's own text. It is not a message flow.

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

1. The Authorization API is the base. The registries draft establishes the "AuthZEN" registry group, the PDP Metadata registry, the `authzen-configuration` well-known URI and the `authzen` URN sub-namespace.
2. COAZ is a protocol-neutral framework: a declarative mapping projects an operation's inputs into an AuthZEN request, and a binding fulfils the framework's conformance contract for one protocol. COAZ-MCP is the binding for MCP JSON-RPC messages, with a default mapping per method (including `completion/complete`) and a rule for unknown methods.
3. ARAP lets a PEP submit an access request when a decision is denied but requestable. It defines one completion mode, `reevaluate`, in which the PDP stays authoritative at enforcement. AROP is the downstream profile that adds a token issuance completion mode: approval completes as an issued access token, carried by the Deferred Token Response, CIBA or the Transaction Authorization Challenge. AROP says a deployment selects the completion mode per approval and MAY mix the two.
4. Obligations Core defines the `obligations` member as mandatory-to-understand. A PDP returns obligations only to a PEP that lists `obligations` in `supported_mandatory_extensions` in the request `context`. If policy requires an obligation and the PEP has not opted in, the PDP returns a plain DENY. The Standard Types Profile defines `step-up`, `notification` and `session_termination`.
5. The Token Issuance Profile externalizes an authorization server's decision to issue a token and lets the decision response shape what is issued. The Token Exchange Binding applies it to OAuth 2.0 Token Exchange (RFC 8693) and uses its gate and scope tuples. The Authorization Claims Profile profiles Resource Search to fill `groups`, `roles` and `entitlements`. It says it "is independent of" the Token Issuance Profile and does not require it, though it borrows that profile's terms.

## Use cases

- An MCP server or gateway that wants each JSON-RPC call (for example a tool call or `completion/complete`) decided by an external PDP, using COAZ-MCP mappings.
- An authorization server that asks a PDP whether to issue a token and what it may contain, using the Token Issuance Profile or its Token Exchange Binding.
- An application whose PEP gets a requestable denial and routes the user into an approval workflow, using ARAP, with an access token as the outcome under AROP.
- A PEP that opts in to obligations such as step-up authentication or session termination, using Obligations Core and the Standard Types Profile.
- A vendor testing a PDP or PEP in the interop harnesses (Todo application, API gateways, IdP, search demo).

## Why This Matters Now

- **Trigger**: #810 and #815 were merged on 3 December 2026, less than a minute apart. The repository had 21 open pull requests on 9 December 2026.
- **Source evidence**: #810 adds an optional `for_each` member to `evaluations` entries in the COAZ framework (new subsection "Fan-Out", +142/-5 lines). #815 adds MAY and MUST text to the Token Issuance Profile (+17/-1). #817 (7 December 2026) fixes the `completion/complete` id expression in COAZ-MCP. Open on 9 December 2026: #735, #734 and #813 on COAZ-MCP, #790 (errata release), #818 (errata on missing PDP metadata), #802 (Extensibility Model draft) and #608 (Subject-Side Access Challenge Profile).
- **Expected impact**: COAZ bindings and token issuance implementers get new normative text. Implementers of the 1.0 API should watch the errata branch: #792 there turns some SHOULDs into MUSTs.

## What Changed

- Spec/document change summary:
  - #810 (COAZ framework): an `evaluations` entry MAY carry `for_each`, an expression that MUST yield a list or absent. The PEP repeats the entry once per element, in order, with the element bound to `item`, so the position of each decision identifies its element. A binding states whether it permits `for_each`. One that does MUST set a maximum number of evaluations or require the PEP to be configured with one. Exceeding the maximum, or producing no evaluations, is a mapping error. The PR body says the need came from COAZ-MCP `subscriptions/listen` (#735) and from list-valued RAR `authorization_details`. COAZ-MCP does not permit `for_each` yet.
  - #815 (Token Issuance): a binding for an authorization details type MAY replace the evaluation formed per cell and, for a type that carries its multiplicity in a type-specific member, MAY define its own decomposition, reassembly and structural check. Gate tuples, the batch bound and the no-broadening rule still apply, and the binding's reassembly MUST NOT return anything the PDP denied.
  - #817 (COAZ-MCP): in the `completion/complete` default mapping, `$params.ref.name` and `$params.ref.uri` inside the expression become `params.ref.name` and `params.ref.uri`.
  - #697 (19 November 2026): replaces `authzen-obligations-profile-1_0.md` with Obligations Core and the Standard Types Profile. Its PR body flags a behavior change: before, a PDP could return obligations to a PEP that never said it would enforce them; now only an opted-in PEP gets them.
  - #801 (6 November 2026): adds the IANA registries Internet-Draft.
  - #798 (4 November 2026): AROP tracks `draft-ietf-oauth-deferred-token-response-01` (adopted from `draft-gerber-oauth-deferred-token-response-00`) and Transaction Authorization Challenge -01, which replaced its own endpoint with a token endpoint grant that defers through DTR.
  - On the errata branch, not yet on `main`: #653 (29 October 2026) fixes small errors, including `supported_capabilities` to `capabilities`. #792 (3 December 2026) makes ten changes from the certification review. Among them: a changed page token MUST (was SHOULD) get an error, a PDP MUST NOT return more results than `limit`, and `type`, `id` and `name` MUST NOT be empty.
- Compatibility or migration concerns: #697 changes PDP behavior for PEPs that have not opted in. #798 drops the transaction challenge endpoint parameters (`transaction_authorization_endpoint`, `transaction_authorization_id`, `authorization_uri`) from the binding. The COAZ-MCP text on `main` cites MCP without a revision. Open #735 would retarget it to MCP 2026-07-28 and move the mappings for methods that version removed into a section for earlier versions.

## Technical Analysis

- Threat model implications: Obligations Core does not have the PDP detect a PEP that ignores obligations. It avoids the case: without the opt-in the PDP sends a plain DENY, and a PDP that does not understand `supported_mandatory_extensions` never emits obligations. The opt-in is decision-relevant and MUST be authenticated and bound to the request. With `for_each` the caller controls the list length, which is why a binding must set a maximum. Open #759 (for issue #737) adds a security consideration for repeating an irreversible action within an approval's scope. Open #756 (for issue #744) keeps the actor in the Subject so that approval-scope matching compares it.
- Protocol flow implications: under AROP token issuance completion, the issued access token is the decision representation, the decision is made at issuance time, and the token's lifetime MUST NOT exceed the recorded approval expiry. Under the Token Issuance Profile the PDP response shapes what is issued, and the AS MUST NOT pass unvalidated type-specific structure into a token.
- Interop concerns: each document is rendered in its own matrix job, so one failing document does not stop the others. The matrix also publishes `profiles/authzen-mcp-profile-1_0.md`, a superseded draft with the same COAZ-MCP title that only points to its replacements; the README does not list it. The README says the interop harness has "a single scenario" (Todo), but `interop/` also holds API gateway, IdP and search demo harnesses.

## Open Questions

- Will COAZ-MCP permit `for_each` for `subscriptions/listen`, and with what maximum?
- When will the working group cut the 1.0 errata release (#790)? #818 leaves open whether its PEP-only change counts as an erratum or waits for a later version.
- If #802 merges, will ARAP adopt its recursive extension rule as #753 proposes? #753 is stacked on #751 and cites the Extensibility Model, which now sits in #802.
- Which of #735, #734 and #813 will land? #734 would move declared mappings from `inputSchema` (`x-authzen-mapping`) to the tool's `_meta`, which would change where existing declared mappings live.
- Will the Token Issuance, AROP and Authorization Claims drafts be listed as Working Group Drafts on the OpenID Foundation page?

## Experiments

- [ ] Lab 1: Build `profiles/authzen-coaz-framework-1_0.md` with `kramdown-rfc2629` and `xml2rfc` at `cd16cd1` (before #810) and `ed90977` (after), and compare the "Fan-Out" subsection and the section numbering.
- [ ] Lab 2: Map a sample `completion/complete` request with the COAZ-MCP default mapping before and after #817 using a CEL evaluator, and see which expression evaluates.
- [ ] Lab 3: Run the Todo interop scenario against a PDP and note which of the draft profiles, if any, the scenario exercises.

None of the labs has been run. `hands-on-log.md` is empty.

## Sources

- <https://github.com/openid/authzen> (commit `8144cbd`)
- <https://openid.github.io/authzen>
- <https://openid.net/authorization-api-1-0-final-specification-approved/>
- <https://openid.net/wg/authzen/specifications/>
- <https://github.com/openid/authzen/pull/810>
- <https://github.com/openid/authzen/pull/815>
- <https://github.com/openid/authzen/pull/817>
- <https://github.com/openid/authzen/pull/697>
- <https://github.com/openid/authzen/pull/798>
- <https://github.com/openid/authzen/pull/790>
- <https://github.com/openid/authzen/pull/792>
- <https://github.com/openid/authzen/pull/818>
- <https://github.com/openid/authzen/pull/735>
- <https://authzen-interop.net>
