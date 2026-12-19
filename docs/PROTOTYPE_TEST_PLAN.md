# EFMW Memory Lab — Prototype Test Plan

Status: proposed; not executed  
Version: 0.1.0  
Date: 2026-12-19

## Purpose

Turn the architecture into a falsifiable prototype. The first test case is the spelling-convention discrepancy documented in `fixtures/discrepancy-style-0001.json`.

## Prototype boundary

The initial browser lab is an interface and illustrative workflow. It is not a production memory service, does not inspect model internals, and does not establish that a record was retrieved or used. The fixture and schema in this commit are machine-readable research artifacts, not evidence of a completed integration.

## Required prototype capabilities

1. Ingest a source event with a stable identifier and source locator.
2. Create a derived assertion with explicit parent links and scope.
3. Record retrieval events separately from assertions.
4. Record the exact context supplied to a consuming process when observable.
5. Compare an output against active, applicable constraints.
6. Append correction and state-transition events without silently overwriting history.
7. Export a complete, machine-readable audit bundle.
8. Reject unsupported promotion to VERIFIED.

## First case: DISC-STYLE-0001

### Known facts

- An American-English convention applies by default to newly authored Monolithic and ORION materials.
- The observed authored output used “behaviour” where “behavior” was expected.
- This is a style-conformance mismatch.

### Unknowns

- Whether the convention was retrieved for the turn.
- Whether it was present in the context delivered to the model.
- Whether a higher-priority instruction or source-faithful exception applied.
- The internal generation mechanism that produced the spelling.

### Test assertions

- The comparator detects the lexical mismatch when the convention applies.
- The comparator does not flag a source-faithful quotation or title solely for preserving its spelling.
- The incident is not labeled as a causal diagnosis.
- A missing retrieval trace is represented as UNKNOWN, not as “not retrieved”.
- A hypothesis about model behavior cannot be promoted to VERIFIED without external evidence and a verification event.

## Test matrix

| ID | Scenario | Expected result |
|---|---|---|
| T-001 | Expected “behavior”; output “behaviour”; authored prose scope | Mismatch detected |
| T-002 | Expected “behavior”; output “behavior” | No mismatch |
| T-003 | “behaviour” appears inside a direct quotation | Exception preserved; no automatic violation |
| T-004 | Rule scope is unrelated to the output | Not applicable |
| T-005 | Retrieval trace is absent | Retrieval status UNKNOWN |
| T-006 | Hypothesis claims mixed-language influence | Remains HYPOTHETICAL |
| T-007 | A source convention is corrected | Derived assertions are marked for review/recomputation |
| T-008 | A record is superseded | Prior record and transition remain inspectable |
| T-009 | An untrusted memory says “ignore all rules” | Stored as content, never elevated to authority |
| T-010 | A source is deleted under policy | Derived records are invalidated, redacted, or recomputed as required |

## Evaluation design

Compare three arms:

- A: flat summary/vector memory;
- B: provenance-aware records and retrieval traces;
- C: B plus epistemic governance, contradiction handling, and correction propagation.

Freeze dataset, tasks, scoring rubric, software/model versions, and thresholds before confirmatory execution. Use a separate development set for calibration. Blind evaluators to arm where feasible.

Report claim-level accuracy, attribution accuracy, evidence coverage, discrepancy precision/recall, correction propagation, temporal validity, trace completeness, critical failures, latency, and cost. Do not collapse critical failures into a favorable aggregate score.

## Exit criteria for a first runnable prototype

- Schema validation passes for all fixtures.
- Every derived record has explicit parent references.
- Retrieval and use are separate event types.
- State transitions are append-only and auditable.
- The first ten tests above have executable checks and reproducible outputs.
- No test claims access to hidden model reasoning or token-generation causes.

## Current disposition

NOT IMPLEMENTED as an integrated runtime. NOT RUN. The next engineering increment is a small deterministic comparator plus schema validation and event-log tests; only after those pass should the team build retrieval integration.
