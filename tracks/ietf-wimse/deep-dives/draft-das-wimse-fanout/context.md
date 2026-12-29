# Context

## Trigger

The track candidate was "Review related draft: draft-das-wimse-fanout-00". `subject.json` records no Datatracker states and no further note on why it was picked. This is revision 00 of an individual submission (Intended status: Informational, expires 5 June 2027), so there is no previous revision to compare.

## Why This Matters

Delegation chains for agents are a live topic in WIMSE and OAuth. The draft names three 2026 drafts that bound depth (draft-asor-wimse-agent-delegation-chain, draft-liu-oauth-chain-delegation, draft-coetzee-oauth-spt-txn-tokens; Section 1) and says it found no fan-out limit in the excerpts reviewed (Section 5). It argues that depth alone does not stop a wide tree (Section 16) and that fan-out needs shared state, which offline attenuating formats cannot provide (Section 7.2).

Reviewers should know three things about the document's provenance. It states it is based on pending PCT application WO 2026/150381 A2 and that no patent is granted (Abstract, Section 22). It says AI-assisted tools were used and that it may contain errors (Section 22). It says its description of the survey it cites is "a lead to check, not an established fact" (Section 1). Most of the text (Sections 17 to 20) is described as a common core repeated across a series of documents, and is not specific to delegation limits.

## Open Questions

- What does this draft add to Section 9.4 of draft-asor-wimse-agent-delegation-chain-03? That section already says fan-out must be bounded outside the token and describes an atomic shared ledger and coordinated allocation. The other two cited drafts bound depth only.
- Where is cycle detection enforced in the Section 7.3 SQL and the Section 18.2 sketch? Section 3.2 requires it, and neither design shows it.
- Section 17 says the code is not tested reference code and Section 18 says the sketches were tested. Which is right?
- What is the WIMSE connection, given the individual submission status and no working group adoption (Section 22)?
- Which limits suit legitimate fan-out, and is a tree budget better than per-node limits (Section 6)?
