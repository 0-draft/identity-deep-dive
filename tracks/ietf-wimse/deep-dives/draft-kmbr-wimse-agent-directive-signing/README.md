# Deep Dive: draft-kmbr-wimse-agent-directive-signing

> In one line: a framework for signing the static instructions given to an AI agent (system prompts, missions, task specifications, approvals) with CMS or JWS, so the agent runtime can verify author, integrity and freshness before the LLM sees any of it.

## What this is

Agents act on directives written in natural language, and the draft argues that such a directive is a non-deterministic program whose provenance should be verifiable, as code and firmware provenance already are (Section 1.1). An agent with a strong workload identity for its outbound calls is still exposed if it acts on a forged, tampered or replayed directive, because outbound identity says nothing about where the instruction came from (Section 1.1). The draft therefore profiles existing signature formats, CMS SignedData and JWS, and introduces no new cryptography (Section 8). A signing service computes a Directive Digest over the exact bytes of the directive and signs it together with metadata such as audience, issue time and content type. The agent runtime verifies the signature, the digest, freshness and audience before any of the directive is passed to the LLM, and rejects it entirely on failure (Sections 6.1, 6.2). Only static, authorized, imperative inputs are in scope: interactive chat turns, tool results and LLM output are explicitly out of scope (Section 1.2).

## How it works

```mermaid
sequenceDiagram
    participant Author as Directive author
    participant Signer as Signing service
    participant Transport as Transport and storage (untrusted)
    participant Verifier as Directive verifier (agent runtime)
    participant LLM as LLM and agent loop
    Author->>Signer: Directive content, signing request
    Signer->>Signer: Compute Directive Digest, sign with signed attributes
    Signer->>Author: Signed Directive
    Author->>Transport: Signed Directive and signer certificate
    Transport->>Verifier: Signed Directive and directive bytes
    Verifier->>Verifier: Envelope, certificate path, signature, freshness, audience, revocation
    Verifier->>LLM: Directive (only if every step succeeded)
```

1. The directive author composes the directive, and the signing service obtains any required approvals (Section 3.3).
2. The signing service computes the Directive Digest over the canonical byte representation of the directive, with no normalization, and signs it together with the other signed attributes (Sections 3.3, 4.2).
3. The envelope is either CMS SignedData with a detached signature, or a JWT in JWS Compact Serialization whose payload carries a `dir_hash` claim with the digest. The directive travels alongside the JWT, unmodified (Section 4.1).
4. The signed directive crosses an untrusted transport and storage layer. Any change to the payload or the signature makes verification fail (Section 3.3).
5. At the agent runtime the verifier performs six steps: parse the envelope, validate the signer's certificate path and the `id-kp-codeSigning` EKU, verify the signature and digest, check freshness (`exp`, and `iat` against a configured window), check audience and check revocation. If replay detection is configured, it also checks the replay identifier (Section 6.1).
6. Only if every step succeeds is the directive given to the agent. Otherwise no part of it is passed to the LLM, not even as data or context, and the verifier must not try to repair it (Section 6.2).

## Use cases

- Launching an autonomous task agent whose mission or task specification was approved by a human or an organizational role, with the signature acting as the approval record (Sections 1.2, 3.1).
- Protecting a system prompt, a tool allowlist or a policy bundle that is provisioned to an agent through queues, object stores, image registries or volume mounts (Sections 1.2, 3.1).
- Agent-to-agent hand-offs where the issuing agent is a workload with a verifiable WIMSE identity and signs the task it delegates (Sections 1.2, 4.3).
- Human-in-the-loop approval artifacts for high-blast-radius actions, optionally with several signers or several approvers at the signing service (Sections 1.2, 7).
- Audit and forensics: retaining a signed directive, optionally with an RFC 3161 time-stamp token, as evidence of what was authorized (Sections 5.4, 9.1).

## Why This Matters Now

- **Trigger**: The draft is a new individual draft dated 18 December 2026, with intended status Informational. It proposes signing agent directives with JWS or CMS.
- **Source evidence**: The draft positions itself as a companion to `draft-ietf-wimse-aims` and cites that draft's section numbers as of version -01 (Section 8.1). The authors list a Python and a C# reference implementation (Acknowledgments), and the draft itself says it is not directly coordinated with the AIMS work (Section 8.1).
- **Expected impact**: If adopted, it would give the WIMSE agent work an inbound-side control that complements AIMS's outbound authentication. The draft's own stated limit is that a signature proves provenance only, not that a directive is wise or safe (Section 9.2).

## What Changed

- Spec/document change summary: This is revision 00, so there is no previous revision to compare against. The draft introduces the Signed Directive model, two envelope profiles (CMS and JWS), the new JWT claim `dir_hash`, the media type `application/agent-directive+jwt`, two CMS signed attributes (`id-aa-directiveAudience`, `id-aa-signatureExpiration`), a six-step verification procedure and multi-signature guidance (Sections 4 to 7, 11, Appendix C).
- Compatibility or migration concerns: Verification is byte-exact with no normalization pass, so editors, version control, container builds and queues on the path must preserve the bytes. A transport that cannot do so cannot carry the directive (Section 4.2). The draft is tied to AIMS version -01 section numbers, which it says may change (Section 8.1).

## Technical Analysis

- Threat model implications: The transport and storage layer is untrusted, and the adversary is one who can modify, substitute or replay a directive in transit or at rest (Sections 3.1, 3.3, 5.4). The draft states that it does not protect against a compromised or misused signing key, against semantically harmful directives from a legitimate signer, against indirect prompt injection through tool results or retrieved content, or against loss of confidentiality (Section 9.2). It also describes authoring-time attacks such as homoglyphs, invisible Unicode tag characters and bidirectional overrides, and assigns their mitigation to the signing pipeline, not the verifier (Section 9.5). Algorithm substitution is addressed by an explicit allow-list, rejection of `none`, and the algorithm protection of RFC 6211, RFC 8933 and RFC 9864 (Sections 5.1, 9.6).
- Protocol flow implications: Verification must run as close to the LLM invocation as practicable, and may be repeated upstream for defense in depth (Section 3.2). Verification must precede the agent's credential provisioning under AIMS and the translation of a Mission into authorization requirements (Section 8.1). Freshness uses `exp` and an optional verifier-configured window on `iat`. The draft gives only illustrative window sizes, from seconds to hours (Section 6.3).
- Interop concerns: Implementations must support CMS SignedData with a detached signature, and should support JWS (Section 4.1). ES384 is mandatory, ML-DSA is recommended and RSA is discouraged (Section 5.1). Signer certificates must carry the `id-kp-codeSigning` EKU and chain to a trust anchor the verifier is provisioned with (Sections 5.2, 6.1). Text should be UTF-8 normalized per UAX #15, but normalization is the signer's job, since the verifier applies none (Section 4.2). Replay detection is optional and needs shared state across verifiers to be fully effective (Sections 6.1, 6.3).

## Open Questions

- The minimal conforming envelope has to be assembled from several places. Section 4.3 says the listed attributes "SHOULD appear" and "MUST appear in some cases". The digest and the audience are always a MUST, and so are `iss` and `typ` for JWT. The content type is a MUST for implementations that process multiple content types. The issued-at time is a MUST when freshness is enforced or when replay by an attacker is a potential attack vector (Sections 4.3, 5.4).
- The wildcard audience matching "by local policy" has no defined syntax, so two verifiers could disagree on whether an `aud` value matches (Sections 4.3, 8.1).
- The verification steps name only JWT claims (`exp`, `iat`, `aud`). The CMS equivalents, `id-aa-signatureExpiration`, `signing-time` and `id-aa-directiveAudience`, are defined in Sections 4.3 and 4.4, which point back to step 4 for the two times. The only worked example is a JWT (Appendix A), so CMS implementers have no example to check against (Section 6.1).
- The CMS replay identifier is "a hash of the DER-encoded signedAttrs", but the hash algorithm is not named in the text (Section 4.4).
- How a verifier obtains the directive bytes and binds them to the right signature when several signed directives arrive, and how detached CMS signatures and JWTs are associated with their directive, is left to the transport (Sections 4.1, 4.2).
- The multi-signature policy language, the required signer set per directive class and the authorization scope of each signer are all out of scope (Sections 7, 9.2).
- Using `iss` as an X.509 subject DN or SAN URI while requiring it to match the certificate leaves open how the comparison is done, for example for DN string forms (Section 4.3).
- Time-stamp token handling for JWS says the token is computed over the signature octets and transmitted separately, with no defined carrier (Section 5.4).
- Revocation checking of short-lived certificates is left to local policy, so verifiers may differ on whether to check at all (Section 6.1).

## Experiments

- [ ] Lab 1: Sign a Markdown directive as the Appendix A JWT (ES384, `typ` `agent-directive+jwt`, `dir_hash` with SHA-256), then verify it with the six steps of Section 6.1. Flip one byte, change the line endings, re-encode to another normalization form, and strip the trailing newline, and record that each change is rejected.
- [ ] Lab 2: Build the matching detached CMS SignedData (`id-data`, signed attributes, `id-aa-directiveAudience`, `id-aa-signatureExpiration`) and check that two independent libraries accept and reject the same set of inputs, including a certificate without `id-kp-codeSigning`.
- [ ] Lab 3: Test freshness and replay: sign with `iat` and `exp`, vary the verifier's configured window and clock skew, resubmit the same `jti` to two verifiers with and without shared replay state, and compare the outcomes against Sections 6.1 and 6.3.

## Sources

- <https://datatracker.ietf.org/doc/draft-kmbr-wimse-agent-directive-signing/00/>
