# EFMW Memory

**Provenance-aware, epistemically governed memory for AI systems**

Status: **Research architecture / initial specification**  
Owner: Matthew Chenoweth Wright — Monolithic LLC  
Repository: `enuminous/Memory`

## Purpose

EFMW Memory investigates how an AI system can preserve not only information, but the conditions under which information was acquired, interpreted, validated, changed, retrieved, and used.

The central design principle is:

> Memory should preserve the conditions under which a conclusion was reached, not merely the conclusion.

A memory system should make it possible to reconstruct, within its recorded scope:

- what was observed or stated;
- who or what supplied it;
- where and when it was recorded;
- whether it is direct evidence, quotation, extraction, inference, hypothesis, or decision;
- what supports or contradicts it;
- who or what authorized a consequential change;
- how it was transformed, summarized, retrieved, and used;
- what later correction, supersession, revocation, or deletion changed.

This is a proposed architecture. This repository does not claim that ChatGPT exposes its hidden internal computations, that every generated token can be causally attributed, or that this design is implemented in a production system.

## Governing distinctions

1. **Source evidence is not world truth.**
2. **Provenance is not validation.** Origin tells us where a record came from, not whether it is correct.
3. **Observation is not inference.**
4. **A retrieved memory is not automatically a belief or instruction.**
5. **A decision is not an evidentiary claim.** Decisions require authority and execution records, not truth labels.
6. **Confidence is an assessment attached to an assessor and method, not an intrinsic property of a claim.**
7. **A summary does not replace its source.**
8. **A correction changes current validity without silently erasing the historical record.**
9. **Memory content does not itself grant authority.**
10. **A model-generated explanation of its own output is not proof of the output's causal origin.**

## Initial architecture

- **Evidence ledger:** source-preserving records and immutable-by-default event history, subject to governed privacy deletion and redaction.
- **Memory assertions:** derived, revisable claims linked to their supporting and contradicting evidence.
- **Epistemic state:** explicit labels such as ASSERTED, HYPOTHETICAL, VERIFIED, CONTRADICTED, SUPERSEDED, REVOKED, and UNRESOLVED.
- **Provenance graph:** source, actor, time, transformation, and derivation relationships.
- **Retrieval trace:** what was retrieved, from where, under which query and policy, and what was supplied to the answer process.
- **Discrepancy ledger:** mismatches between active memory, retrieved context, instructions, and observed output.
- **Governance layer:** permissions, scope, consent, retention, correction, challenge, revocation, and review.

See [the architecture](docs/ARCHITECTURE.md), [record schema](docs/RECORD_SCHEMA.md), [machine-readable JSON Schema](schemas/memory-record.schema.json), [epistemic policy](docs/EPISTEMIC_POLICY.md), [discrepancy tracking](docs/DISCREPANCY_TRACKING.md), [evaluation plan](docs/EVALUATION.md), and the [prototype test plan](docs/PROTOTYPE_TEST_PLAN.md). The first unresolved discrepancy is captured as a [machine-readable fixture](fixtures/discrepancy-style-0001.json).

## A motivating case: spelling convention drift

A project convention established American English for Monolithic and ORION documents. An assistant later emitted “behaviour” rather than “behavior.”

A provenance-aware system could record the convention, its scope and source, the generated output, and the mismatch. It could identify the discrepancy without pretending to know the hidden causal mechanism that produced the token.

This case motivates **output-to-memory conformance tracking**, not a claim that memory can inspect model internals.

## Relationship to SAM

The repository's initial epistemic vocabulary is compatible with the user's Superpositional Axiomatic Memory (SAM-1.0) states:

`SEALED, UNRESOLVED, HYPOTHETICAL, ASSERTED, VERIFIED, CONTRADICTED, SUPERSEDED, REVOKED`

The labels are not interchangeable. In particular, VERIFIED should require an explicit verification event and evidence; it must not be assigned merely because a claim has been repeated or stored.

## Research status and non-claims

- Architecture and schemas here are proposals, not production implementation.
- No benchmark or experiment is claimed to have been run.
- No claim is made that a memory subsystem can expose hidden chain-of-thought or exact token-generation causes.
- Provenance, truth, authority, privacy, and operational success remain separate dimensions.
- Cryptographic integrity can make tampering detectable; it cannot make a false source claim true.
- Retention is not absolute: privacy, consent, legal duties, and governed deletion must be supported.

## Research direction

Build a minimal, testable prototype that can ingest source events, derive explicitly typed assertions, preserve lineage, retrieve with trace records, detect conflicts and stale conventions, and produce a human-readable audit report. Compare it against a flat summary/vector-memory baseline.

## License

No license has been selected in this initial commit. Do not assume permission to reuse or redistribute the repository until a license is added.

## Executable prototype (v0.2)

The repository now includes a dependency-free Python prototype: an append-only event chain, epistemic transition guards, a deterministic convention comparator, a structural JSON record validator, ten unit tests, and a GitHub Actions workflow.

Run locally from the repository root:

```bash
python scripts/run_tests.py
```

See [implementation status and limits](docs/IMPLEMENTATION_STATUS.md). The event store is currently in-memory; this is a research prototype, not a production database. The A/B/C comparative experiment remains unrun.
