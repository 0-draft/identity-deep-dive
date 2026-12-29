# Deep Dive: openid/publication

> In one line: the OpenID Foundation repository where working group editors propose specification files by pull request, and automation checks, previews and publishes them to openid.net/specs.

## What this is

OpenID Foundation working groups need a controlled way to turn an editor's draft into a correctly named, publicly hosted specification. This repository is that path: an editor pushes a `propose/{wg-name}` branch inside this repository (forks are not supported, because the automation cannot run on them), adds the HTML, the `.md` or `.xml` source and, where required, a `.zip` to the working group's sub-directory, and opens a pull request to `main`. Automated checks comment on the pull request, a preview is deployed to GitHub Pages, and the Secretary team (or a working group co-chair for drafts) reviews. After approval a publish-prep workflow previews the files and URLs, and on merge the publish workflow generates the correctly named files in `sync/specs/`, deploys them to <https://openid.net/specs/>, purges CDN caches and comments the published URLs. The repository also holds the specification sources it has synced, including three versions of the FAPI 2.0 Security Profile (`-04`, `-05` and `-final`), which this deep dive uses as its example.

## How it works

```mermaid
sequenceDiagram
    participant E as WG editor
    participant R as openid/publication
    participant A as Publication automation
    participant S as Secretary team or WG co-chair
    participant W as openid.net/specs
    E->>R: Push propose/WG-NAME branch with HTML, source and zip
    E->>R: Open pull request to main
    R->>A: Run checks and build preview
    A-->>E: PR comment with issues and GitHub Pages preview links
    E->>R: Push fixes
    E->>S: Request review
    S->>R: Approve
    A-->>R: Publish prep comment listing files and URLs
    Note over R: Pull request is merged
    A->>W: Generate files in sync/specs, deploy, purge CDN caches
    A-->>R: Comment with published URLs
```

1. The editor creates a `propose/{wg-name}` branch in this repository, not in a fork. Without write access, the editor asks the working group's editors or the OIDF secretary to push the files.
2. The editor adds the HTML file, a source file (`.md` or `.xml` with a matching filename) and a `.zip` when one is required to the working group's sub-directory.
3. A pull request to `main` triggers the checks. They post a comment listing issues, and a preview of the HTML specs is deployed to GitHub Pages with links in a comment. Fixes are pushed until the checks pass.
4. The editor requests review from the Secretary team, or from a working group co-chair for drafts. A co-chair or editor approval counts only for a working group draft whose checks pass; Final, Errata and Implementers Draft publications need the Secretary team (`SECRETARY-ADMIN.md`).
5. On approval, the publish prep workflow posts a preview of the files and URLs that will be published.
6. After the merge, the publish workflow generates the correctly named files in `sync/specs/`, deploys to <https://openid.net/specs/>, purges CDN caches and comments the published URLs on the pull request.

## Use cases

- A working group editor submits a new draft, for example the recent "Propose OpenID Signature Keys 1.0 Draft 01" (#229), and iterates on check failures documented in `ERROR-MODES.md`.
- A Secretary reviewer inspects the publish-prep preview to confirm which files and URLs will go live before the merge.
- An OIDF administrator onboards a new working group: the recent pull requests "Add AAuth WG" (#218), "Add dchp wg" (#210) and "Document all steps for adding a new WG" (#217) show this being done in the repository.
- An implementer or reviewer reads the synced sources under `sync/specs/`, such as the FAPI 2.0 Security Profile `-04`, `-05` and `-final`, to see what changed between published versions.

## Why This Matters Now

- **Trigger**: `subject.json` lists this as a repository (`kind: repo`, candidate `openid/publication`, track `openid`). Its `ai_note` is empty, so the material gives no further reason for the pick.
- **Source evidence**: the pull request list in `source.txt` shows a burst of new drafts going through this path: OpenID Signature Keys 1.0 Draft 00 and 01 (#220, #229), AAuth Protocol, Budgets, Events, Supervision and Rich Resource Requests (R3) 1.0 Draft 00 (#221 to #225), OpenID Federation Well-Known Binding 1.0 Draft 00 (#219), and OpenID Connect Ephemeral Subject Identifier 1.0 Final (#211).
- **Expected impact**: inference, not stated in the material: the repository is the place where a new OpenID draft or final specification first becomes publicly named and hosted, so its rules (naming, required files, review gates) decide what implementers can fetch and when.

## What Changed

- Spec/document change summary: the README describes the current flow. Recent pull requests added a comment on pull requests opened from forks and stated that forks are unsupported (#201), put the check diagnostics in the PR comment (#208), documented the OIDC branding check (#197), added working groups (#210, #218) and documented the steps to add one (#217). In the FAPI 2.0 Security Profile, `-05` differs from `-04` as follows: the "Warning" section (not an OIDF International Standard) and the Document History are gone; the Introduction and Overview cite the OAuth Security BCP as `RFC9700` instead of the Internet-Draft; the attacker model reference points to the final version dated 18 Feb 2025; "IBA grant" became "CIBA grant"; the copyright year moved from 2024 to 2025; and Hideki Ikeda was added to the acknowledgements. The `-final` source is byte-identical to `-05`, so its `seriesInfo` value still says `fapi-security-profile-2_0-05`.
- Compatibility or migration concerns: pull requests from forks are not supported. Draft numbers must be two digits, zero-padded, and start at `-00`. A `.zip` is required if the source references external files or if the previous version included one. The HTML file and a source file with a matching name are always required.

## Technical Analysis

- Threat model implications: the README says working group co-chairs and editors can commit only to the sub-directories of their own working groups. `SECRETARY-ADMIN.md` describes the mechanism: their teams get Write access to the repository, and `CODEOWNERS` with required code owner review decides who can approve each sub-directory. Merge to `main` triggers deployment to openid.net and a CDN purge, so the merge path is the trust boundary. The README says forks are unsupported because checks, previews and approval flow cannot run on them; the publish workflow deploys over SSH with credentials held as GitHub Actions secrets. The checks go beyond file presence and naming: `ERROR-MODES.md` lists the document state in the title, Document History, authors, the Notices text, required sections, reachable references and a publication date within the last 10 days. For the FAPI 2.0 text held here, the threat model is the OIDF attacker model, and the "Security considerations" clauses name DPoP proof replay (attacker type A5), authorization request leaks leading to CSRF (A3), browser-swapping and injection of stolen access tokens.
- Protocol flow implications: the FAPI 2.0 flow the held specifications describe is: the client sends a client-authenticated pushed authorization request carrying `redirect_uri` and a PKCE `S256` challenge, then redirects the browser with only `client_id` and `request_uri`. The authorization server returns a code and an `iss` parameter, which the client must check, with a code lifetime of at most 60 seconds and a `request_uri` `expires_in` below 600 seconds. The token request authenticates by MTLS or `private_key_jwt`, and the resulting access token is sender-constrained by MTLS or DPoP and presented to the resource server in the HTTP header.
- Interop concerns: the publication rules are strict on naming (two-digit draft numbers, matching source filename), so a mismatch fails automation rather than being fixed by the Secretary. For FAPI 2.0, clock skew is called out: authorization servers shall accept `iat` or `nbf` up to 10 seconds in the future and shall reject more than 60 seconds. The `aud` of a client assertion must be the issuer identifier as a string, not an array, and the `-04` Document History records this clarification. Servers must not support CORS on the authorization endpoint, and algorithms are limited to `PS256`, `ES256` and `EdDSA` (Ed25519).

## Open Questions

- The README says co-chairs and editors can commit only to their own sub-directories, but `SECRETARY-ADMIN.md` gives their teams Write access and relies on code owner review. Does anything restrict what they push to a `propose/` branch before review?
- In the held `-05` and `-final` text, the Introduction and Overview cite `RFC9700`, but the requirement lists and the "Client Impersonating Resource Owner" clause still cite `I-D.ietf-oauth-security-topics` for open redirectors, HTTP 307 and the client_id attack. The cited Sections 4.11, 4.12 and 4.15 have the same numbers and topics in RFC 9700, so should these citations also point to it?
- The `-final` file keeps `value = "fapi-security-profile-2_0-05"` in `seriesInfo`. The repository does not say whether this is intended or an oversight.

## Experiments

- [ ] Lab 1: read `ERROR-MODES.md` and build a table of file sets (missing `.zip`, one-digit draft number, source filename not matching the HTML) against the expected check result, then confirm each against a real or sandbox pull request.
- [ ] Lab 2: run `diff` over the `-04` and `-05` FAPI 2.0 Security Profile files in `sync/specs/` and the published HTML of `-05` and `-final`, to see whether the HTML differs although the sources are identical.
- [ ] Lab 3: against a FAPI 2.0 authorization server, send `private_key_jwt` assertions with `iat` set 5, 10 and 61 seconds in the future, and with `aud` as a string and as a one-element array, and compare the results with the clock-skew and `aud` requirements.

## Sources

- <https://github.com/openid/publication>
- <https://github.com/openid/publication/blob/main/ERROR-MODES.md>
- <https://github.com/openid/publication/blob/main/SECRETARY-ADMIN.md>
- <https://openid.net/wg/resources/naming-and-contents-of-specifications/>
- `sync/specs/fapi-security-profile-2_0-04.md`, `sync/specs/fapi-security-profile-2_0-05.md` and `sync/specs/fapi-security-profile-2_0-final.md` at commit `f4ecd7f45118780829e082b05a50e30f36d4dbc8` in the repository
