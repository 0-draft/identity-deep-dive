# Deep Dive: draft-chandra-wimse-partition-tolerant-renewal

> In one line: an issuer signs a manifest in advance that names peers who, by a two-thirds threshold, may extend a workload's existing authority for a bounded time when the issuer cannot be reached, and -01 adds optional controls on how fast, how stale and how revocation-aware that extension may be.

## What this is

Short-lived workload credentials assume the workload can reach its issuer before expiry. The draft (Section 1) addresses the case where a workload is healthy and mid-task but the issuer is unreachable. Before any partition, the issuer signs a Mesh Manifest that names the member peers, a ceiling on total extension, a scope ceiling, a clock tolerance and a validity window (Section 5). During a partition, the workload broadcasts a signed renewal request, and each peer independently checks that it only extends authority, stays under the ceiling and matches the peer's own observation of the requester (Section 7.2). Once ceil(2N/3) peers have attested, with N at least 4, the workload's authority is treated as extended, and rounds are hash-linked into a chain that a relying party verifies (Sections 8 and 9). The draft states what it does not provide: it is not a consensus protocol, it does not show the workload is uncompromised, and a revocation issued during a partition cannot be enforced from the chain alone (Section 11). It is an individual Experimental submission offered to the WIMSE working group for discussion (Section 1), not a working-group draft: Datatracker shows no stream and the state I-D Exists. The draft says interoperability between independent implementations has not yet been demonstrated.

## How it works

```mermaid
sequenceDiagram
    participant I as Issuer
    participant R as Requester
    participant P as Peers named in manifest
    participant V as Relying party
    I->>R: Signed credential and signed Mesh Manifest, before any partition
    I->>P: Signed Mesh Manifest, before any partition
    R->>P: Signed RenewalRequest with credential and prior chain
    P->>P: Independent evaluation of the request
    P->>R: PeerAttestation over the request digest
    R->>R: Assemble RenewalProof once quorum is reached
    R->>V: Request with RenewalChain, manifest and credential
    V->>V: Verify manifest, credential, chain and revocation state
    R->>I: On reconnection, request fresh credential and send chain for audit
```

1. Before any partition the issuer signs the manifest, and every member holds a copy (Section 3).
2. When the credential nears expiry and the issuer cannot be reached, the requester signs and broadcasts a RenewalRequest and sends the original credential and any prior chain alongside it, not inside it (Sections 3 and 6).
3. Each peer runs ten checks (Section 7.2): manifest validity, no self-attestation, credential claims, revocation state, chain consistency, ceiling and step-wise rules, unchanged scope, first-hand health observation, nonce reuse, and one attestation per chain position.
4. A peer that passes signs a PeerAttestation that commits to the digest of the whole request (Section 7).
5. With at least quorum(N) distinct valid attestations, the requester assembles a RenewalProof whose effective expiry is the baseline expiry plus the requested extension (Section 8).
6. A relying party that has adopted the procedure verifies the manifest, authenticates the original credential, verifies the chain, checks revocation state and then applies the credential's native presentation checks with the chain's effective expiry in place of the original expiry (Section 9.2).
7. On reconnection the requester must obtain a fresh issuer-signed credential, send the chain to the issuer and resynchronize revocation state (Section 10).

## Use cases

- A group of workloads at a remote site loses its WAN link for 45 minutes while a four-hour credential is 20 minutes from expiry (the Appendix C worked example).
- An issuer wants to cap how much authority a partitioned mesh can self-extend, by setting a ceiling, a per-round extension limit and a lead time in the manifest.
- A deployer wants renewal to stop when revocation information is too old, by naming a revocation feed and a staleness bound (renewal/0.4), optionally with witnesses (renewal/0.5).
- A relying party that already trusts an issuer decides as policy to honor that issuer's manifests and accept chains for credentials past their original expiry (Section 9.2).
- An implementer of a credential profile (for example for a WIMSE Workload Identity Token) needs to supply the credential adapter that binds issuer and subject identifiers to renewal keys (Section 7.2, item 3; Appendix D).

## Why This Matters Now

- **Trigger**: -01 was posted on 1 December 2026, two weeks after -00 (17 November 2026). It adds the renewal/0.4 and renewal/0.5 wire profiles with stapled and witnessed revocation heads and a bound on health-evidence age (Appendices F and G).
- **Source evidence**: Section 1 describes the two new optional manifest versions, Sections 7.3 to 7.5 define the stapled head, witnessed head and evidence age, and Section 11 states the resulting bounds and how the author says they were checked. Datatracker lists it as an individual submission (no stream, I-D Exists), so it is not adopted. The wimse list posts this repository collected from 30 November to 9 December 2026 have no thread on it.
- **Expected impact**: when the WIMSE working group works on the charter's local-issuance item, which Section 1 cites, this is one concrete design to compare against. The draft itself states it is an Experimental individual contribution and that interoperability is not yet demonstrated.

## What Changed

- Spec/document change summary:
  - Two optional manifest versions are added, and a verifier must accept all three versions and reject any object whose version differs from its manifest's, so chains cannot mix versions (Section 4).
  - renewal/0.4 adds `max_round_extension_seconds` and `max_lead_seconds` (Section 6) and `revocation_feed` with `max_revocation_staleness_seconds`, where every attestation staples a signed feed head (Section 7.3).
  - renewal/0.5 adds `revocation_witnesses` and `revocation_witness_threshold` for cosigned heads (Section 7.4) and `max_health_evidence_age_seconds` with a per-attestation `evidence_at` (Section 7.5).
  - A did:key must be in its canonical spelling so one key cannot be counted twice towards a quorum or witness threshold, and every pattern must match the whole string (Section 4).
  - Section 5.4 now says the old manifest's `expires_at` closes the request-creation window, while a grant obtained within it can extend beyond it up to its own effective expiry and the ceiling.
  - Section 9.2 step 5 now requires the native credential's presentation checks, including proof of possession for holder-bound credentials, with only the expiry check replaced.
  - Section 11 states bounds against the revocation itself, with and without witnesses, and describes SMT proofs and a property test for them. Appendix A moves to sm-renewal 0.6.0 and 66 vectors.
  - The Abstract is shortened. The header's group line changes from "Workload Identity in Multi System Environments" to "Individual Submission", and Section 1 now calls the draft an individual proposal. Intended status was already Experimental in -00. Appendix D drops the claim that the procedure applies to registry leases unchanged and says a separate profile would be needed.
  - The open issue on step-wise renewal is removed, and witness rotation is added.
- Compatibility or migration concerns:
  - A renewal/0.4 manifest whose four new members are null applies only the renewal/0.3 rules, and a renewal/0.5 manifest with its three new members null applies the 0.4 rules plus a mandatory `evidence_at` (Section 1).
  - Because version must match the manifest, a renewal/0.3 object cannot be placed under a later manifest (Section 4).
  - The Section 5.1 wording on manifest hashing changed, and the draft says the same signed bytes yield the same hash.
  - Section 4 states that no mapping from a WIMSE workload identifier URI to a renewal signing key is defined.

## Technical Analysis

- Threat model implications:
  - The quorum is a limited-authority local issuer that the issuer appointed, and every signature resolves to the issuer or a key it named (Section 11). A colluding minority of up to N minus ceil(2N/3) peers cannot forge a proof without honest participation (Section 11, "Forgery bound").
  - Two conflicting proofs for one chain position need at least N/3 equivocating peers, which the draft calls a bound on forks and not agreement (Sections 8.1 and 11).
  - Health evidence is attester-asserted and shows activity, not authorization (Sections 7.1 and 11).
  - Front-loading is bounded only when both step-wise members are set. Authority then runs at most `max_lead_seconds` + `max_round_extension_seconds` + `max_clock_skew_seconds` past each attestation's `as_of` (Sections 6 and 11).
  - A stapled head lets a verifier check that the head is genuine and fresh, but not that the attester's view was complete to it (Section 7.3). Witnesses bound the feed publisher, not the attesters (Section 11).
  - The witness bound relies on honest witnesses keeping durable state and on honest witness clocks (Section 11, "Witnesses are trusted as a threshold").
  - Revocation hidden from all trusted observers cannot be enforced from the chain (Abstract and Section 11).
- Protocol flow implications:
  - The chain rules (Section 9.1, items 1 to 10) are recomputed from the manifest and chain alone. The relying-party procedure (Section 9.2) also needs the original credential and the relying party's own revocation state, and nothing else beyond what it already used to accept the credential. The attester-local checks (Section 7.2, items 8 to 10) cannot be re-run, so the relying party relies on the quorum for them (Section 8.1).
  - Settlement requires a fresh issuer credential and a revocation resync before any further attestation (Section 10).
  - Witnesses must reach the feed publisher, but attesters and relying parties never need to reach a witness (Section 7.4).
- Interop concerns:
  - All objects are closed-field JSON canonicalized per RFC 8785 with Ed25519 signatures, canonical base64 and did:key identifiers (Section 4), so strict decoders are required. Appendix B gives CDDL, and the draft says some rules are in prose only.
  - The feed-head and cosignature formats and the witness behavior are defined in [SMFEED] and [SMREVOCATION], which the draft cites as PyPI packages (Section 13.2). A second implementation depends on those external definitions.
  - The credential adapter is outside the draft: it must establish trusted bindings between issuer, subject and renewal keys (Section 7.2, item 3; Appendix D). The draft supplies neither a WIT profile nor a SPIFFE binding.
  - The draft says conformance vectors name the first failing check with an informative stage label, and that the accept or reject outcome is what a second implementation must reproduce (Appendix A).

## Open Questions

- Transport is not defined, and a binding to a WIMSE transport and the media type in Section 12 are left to a later revision (Appendix E).
- Witness rotation is unresolved: changing witnesses means a new feed and a new manifest (Appendix E).
- The mapping from a WIMSE workload identifier URI to a renewal signing key is left undefined (Section 4), and the credential adapter for a WIT is not specified (Section 7.2 item 3; Appendix D).
- Section 9.2 says any failure in steps 1 to 4 means the credential MUST be treated as expired. Step 5 applies the native credential's own presentation checks, so a failure there is handled however that format handles it. The draft does not say so explicitly.
- The attester's view completeness and the truthfulness of `as_of` and `evidence_at` cannot be verified from the chain (Sections 7.3, 7.5 and 11).
- The bounds depend on assumptions the draft does not establish: mesh clock agreement, the witness clock tolerance D, and the publisher signing heads in time order (Section 11).
- Membership change during a partition is not supported (Section 11).
- The draft states interoperability between independent implementations has not been demonstrated (Section 1), and the proofs cover the stated rules, not any implementation (Section 11).
- The statement that no prior work states such a bound for peer-attested renewal (Appendix D) is the author's claim and was not checked here.

## Experiments

- [ ] Lab 1: build a renewal/0.5 manifest with seven members, a feed and three witnesses with a threshold of two, then generate a chain that sits exactly on each bound (lead time, round limit, staleness, evidence age) and the same chain one second over each bound, and confirm that a verifier accepts the first and rejects the second.
- [ ] Lab 2: feed a verifier a renewal/0.4 chain under a renewal/0.5 manifest, a did:key with surrounding whitespace, and a stapled head whose `entry_hash` ends in a newline, and confirm each is rejected by the checks in Sections 4 and 7.3.
- [ ] Lab 3: simulate a feed publisher that publishes a revocation entry and then keeps issuing fresh-dated heads at an older position, once with witnesses that walk the entry and once without, and measure how long rounds are still accepted compared with the Section 11 bound.

## Sources

- [draft-chandra-wimse-partition-tolerant-renewal-01](https://datatracker.ietf.org/doc/draft-chandra-wimse-partition-tolerant-renewal/01/)
- [draft-chandra-wimse-partition-tolerant-renewal-00](https://datatracker.ietf.org/doc/draft-chandra-wimse-partition-tolerant-renewal/00/)
- [Diff -00 to -01](https://author-tools.ietf.org/iddiff?url1=draft-chandra-wimse-partition-tolerant-renewal-00&url2=draft-chandra-wimse-partition-tolerant-renewal-01)
- [sm-renewal on PyPI](https://pypi.org/project/sm-renewal/) (the reference implementation in Appendix A)
