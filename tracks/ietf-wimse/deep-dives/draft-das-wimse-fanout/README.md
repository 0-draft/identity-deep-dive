# Deep Dive: draft-das-wimse-fanout

> In one line: an individual Informational draft that adds a fan-out limit and a tree budget to the depth limit of agent delegation chains, and enforces them with an atomic counter at an enforcement point.

## What this is

- When an AI agent hands authority to other agents or tools, the authority can spread deeper (more hops) and wider (more parallel children). The draft says several 2026 drafts and vendor guides bound depth, but it found no limit on fan-out in the material it reviewed (Abstract, Section 1, Section 5).
- It proposes that the original grant carry a maximum depth, a per-node fan-out limit and optionally a total budget for the cascade, and that each derived token carry its current depth and remaining budget (Section 3.1).
- When a holder asks for a child, the enforcement point verifies the parent, checks depth and remaining fan-out, and decrements the parent's counter and the cascade budget in one atomic step before issuing the child (Section 3.2).
- The draft's central engineering point is that depth is a property of one chain and can be checked from the token alone, while fan-out and tree budget are properties of the tree and need a counter that every child must pass through (Section 7.2).
- The document is an individual submission, not a working group item, and it states that it is based on a pending PCT patent application (Abstract, Section 22). Most of its length (Sections 17 to 20) is a "common core" described as repeated in each document of a series.

## How it works

```mermaid
sequenceDiagram
    participant H as Holder agent
    participant EP as Enforcement point
    participant S as Counter store
    participant K as Effect sink
    H->>EP: Ask to derive a child from parent token
    EP->>EP: Verify parent, depth, narrowing, cycle
    EP->>S: Decrement parent fan-out and root budget atomically
    S-->>EP: Both rows updated or refusal
    EP-->>H: Child token or uniform denial
    H->>K: Present token for an effect
    K->>S: Consume one unit of the root use budget
```

1. A holder with a grant asks the enforcement point to derive a child token (Section 3.2). Children are created only by asking the issuer in Design 1 (Section 7.3).
2. The enforcement point verifies the parent, checks that the parent's depth is below the maximum and that the parent has remaining fan-out, and rejects a child whose identity already appears in the chain (Section 3.2).
3. The counter store updates the parent's children count and the root's remaining budget in one transaction. If either update affects no row, the transaction rolls back and the request is refused with the uniform denial (Section 7.3).
4. The child token carries its depth, its parent, its limits and narrowing caveats (Section 7.7), and every limit may only narrow at each hop (Section 8).
5. As a final bound, Design 3 counts each effect at the sink or enforcement point against a use budget on the root, so total effects stay within the budget whatever the tree shape (Section 7.5, Section 7.6).

## Use cases

- An orchestrator agent given one task with a root budget of 20, a maximum depth of 3 and at most 4 children per node, as in the worked example (Section 10).
- A gateway or service-mesh sidecar (for example an Envoy external authorization filter) that calls the enforcement point whenever a child is created or used (Section 4).
- Agents that exchange tokens and remaining budget in MCP or A2A call metadata, where the receiving agent must present the chain when it delegates further (Section 4).
- A team using macaroons, Biscuit tokens or UCAN-style chains that wants to know which limits offline attenuation can enforce and which need an online counter (Section 7.2, Section 8).
- An operator who wants a final cap on effects (cost, side effects) even when a dishonest holder mints extra children offline (Section 7.5, Section 14 Step 7).

## Why This Matters Now

- **Trigger**: the track candidate "Review related draft: draft-das-wimse-fanout-00". `subject.json` gives no Datatracker states and no extra note on why it was picked.
- **Source evidence**: the draft names three 2026 drafts that bound depth (draft-asor-wimse-agent-delegation-chain, draft-liu-oauth-chain-delegation, draft-coetzee-oauth-spt-txn-tokens; Section 1) and says a fan-out budget was not found in the excerpts reviewed (Section 5). In the full texts, the Liu and Coetzee drafts bound depth only. Section 9.4 of draft-asor-wimse-agent-delegation-chain-03 does cover fan-out: the token format does not limit it, the issuing infrastructure MUST bound it if required, and aggregate budgets need either a shared ledger that checks and debits atomically or a single-writer allocator. It cites an August 2026 third-party survey, whose scripts were not rerun, reporting that cycles and very deep chains were accepted by the verifiers tested, and calls this "a lead to check, not an established fact" (Section 1). The draft does not name the survey. A MojoAuth article from August 2026 matches the description: its RFC 8693 verifier, written for the test, accepted an A/B cycle at depth 8 and a 40-hop chain.
- **Expected impact**: the draft does not claim any standardization path. If the idea is adopted, delegation-chain specifications would need claims for width as well as depth, and deployments would need a shared, strongly consistent counter. The draft gives no overhead figure (Section 13).

## What Changed

- Spec/document change summary: this is revision 00, so there is no earlier revision and no diff. It introduces the depth plus fan-out model (Section 3), three designs (online atomic counter, budget slicing, counting at use; Sections 7.3 to 7.5), a monotone-narrowing table (Section 8), seven variations (Section 9) and a test plan (Section 12).
- Compatibility or migration concerns: the claim names in the illustrative token (`max-depth`, `max-children`, `tree-budget`, `child-ttl-factor`) are placeholders, and registration would follow the relevant standards body's process (Section 7.7, Section 19.5). The draft says the children-count and tree-budget limits are not features of macaroons, Biscuit or UCAN, so each deployment must state how they are enforced (Section 8). The draft has no IANA actions (Section 23).

## Technical Analysis

- Threat model implications: a compromised agent can use its full budget quickly, so budgets bound misuse but do not prevent it (Section 21). A holder delegating offline can mint any number of children because nobody sees the siblings (Section 7.2), and slicing does not stop a dishonest holder from over-allocating (Section 7.4). Budget returned on revocation would let an attacker recycle budget, and a backup restore that resets counters gives budget back (Section 11). Exhausting a budget is itself a possible denial-of-service lever (Section 6). Error messages should not reveal remaining budget (Section 21).
- Protocol flow implications: depth and narrowing can be verified offline from the token, but creating a child that consumes budget needs the enforcement point (Section 3.3). The three designs trade off: Design 1 gives exact limits and immediate effect at the price of one online dependency at delegation time (Section 7.3). Design 2 helps only honest software (Section 7.4). Design 3 bounds effects but not the number of delegations (Section 7.5). The draft recommends combining token-carried depth, an online counter for high-risk grants and a use budget at the enforcement point as the final bound (Section 7.6).
- Interop concerns: the SQL in Section 7.3 and the sketch in Section 18.2 rely on a single transactional store, and the draft names Lua on one Redis shard, a DynamoDB transaction and an etcd transaction as alternatives, with the caveat that both counters must be on the same shard for Redis (Section 7.3). Cycle detection depends on carrying workload identifiers (SPIFFE IDs) in the chain and on stable identities (Section 4, Section 21). Canonicalization differences are named as the most common cross-implementation failure (Section 19.5).

## Open Questions

- How to choose limits that do not break legitimate fan-out such as parallel tool calls or map-reduce agents (Section 6). Section 16 suggests starting small, using shadow mode, and having a human or policy grant larger budgets per task class, but gives no general value.
- Whether a total cascade budget is more useful than per-node limits (Section 6).
- How to distribute counters across regions without losing atomicity (Section 6). Section 17.5 warns that multi-region DynamoDB tables are eventually consistent and could let two regions consume the same unit.
- The rule for budget used by revoked nodes is left to policy ("State the rule", Section 11).
- Section 3.2 requires cycle detection, but the SQL in Section 7.3 and the sketch in Section 18.2 do not show it. The draft does not say where it is enforced in those designs.
- Section 17 says the code is not tested reference code, while Section 18 says the sketches were run against unit tests on 2 December 2026 and passed. The draft does not reconcile the two statements.
- The draft refers to a "companion document on lifecycle" (Section 4), a "framework document" (Section 21) and an "API profile in this series" (Section 9.7), none of which is in its reference list.
- The relationship to WIMSE is unclear. The name suggests it, but the draft is an individual contribution with no working group status, and it says the author will make the BCP 79 disclosure "if this draft is submitted to the IETF" (Section 22).
- The Section 10 example refuses a sub-worker "at depth 3", but the sub-workers it creates are at depth 2, and the Section 7.3 check would let a node at depth 2 delegate when max-depth is 3.

## Experiments

- [ ] Lab 1: build the Section 7.3 delegate transaction on PostgreSQL, create a root with budget 100, run many parallel workers until refused, and check that exactly 100 succeed and the budget ends at zero (Section 14 Steps 2 and 3). Also delegate under different parents at once to look for deadlocks from the two-table update order (Section 14 Step 4).
- [ ] Lab 2: with macaroons or Biscuit tokens, show that depth and narrowing are enforced from the token alone, then show that a dishonest holder can mint more children than any sibling rule allows, and that a use budget at the sink still caps total effects (Section 14 Steps 6 and 7).
- [ ] Lab 3: reproduce the Section 15 trace (max-depth 2, max-children 2, budget 10) and add a cycle case, a restore-from-backup drill and a runaway-loop agent to see what stops each (Section 14 Steps 8 and 9, Section 11).

## Sources

- [draft-das-wimse-fanout-00](https://datatracker.ietf.org/doc/draft-das-wimse-fanout/00/)
- [PCT application WO 2026/150381 A2 on WIPO PATENTSCOPE](https://patentscope.wipo.int/search/en/detail.jsf?docId=WO2026150381), the application the draft says it is based on. [Google Patents](https://patents.google.com/patent/WO2026150381A2/en) listed it as pending on 29 December 2026 (UTC).
- [Agent-to-Agent Auth: What Breaks When Agents Call Agents](https://mojoauth.com/blog/agent-to-agent-auth-what-breaks-when-agents-call-agents) (MojoAuth, August 2026), probably the survey the draft cites without naming
- [draft-asor-wimse-agent-delegation-chain-03](https://datatracker.ietf.org/doc/draft-asor-wimse-agent-delegation-chain/03/), Section 9.4 on fan-out and aggregate budgets
