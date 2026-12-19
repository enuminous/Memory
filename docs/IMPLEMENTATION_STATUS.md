# Memory Lab Implementation Status

Version: 0.2.0  
Date: 2026-12-19

## Implemented in this increment

- Python package with typed record and epistemic-state primitives.
- Append-only in-memory event log with SHA-256 hash chaining and verification.
- Guardrail preventing VERIFIED state without a verification method, verifier, evidence IDs, and timestamp.
- Explicit reason required for state transitions; terminal SUPERSEDED and REVOKED records require successor records.
- Deterministic style-convention comparator with quotation/title and scope exceptions.
- Dependency-free structural validator for JSON records.
- Ten deterministic unit tests.
- GitHub Actions workflow to execute tests on push, pull request, and manual dispatch.

## Important limits

- EventStore is in-memory. Exported JSON is a research artifact, not a tamper-proof database.
- Hash chaining detects changes only when the expected chain head is independently protected. It does not prove truth, authorship, or trusted time.
- The validator implements a documented subset of the JSON Schema constraints; it is not a general JSON Schema engine.
- The comparator is a deliberately small lexical fixture, not a complete English-language policy engine.
- No model-internal causal attribution is attempted.
- The A/B/C comparative evaluation has not been run.

## Reproduction

Run from repository root:

```bash
python scripts/run_tests.py
```

Expected result: 10 unit tests pass and the discrepancy fixture validates. GitHub Actions provides the authoritative remote run result after the workflow executes.

## Next increment

Persisted event store, retrieval adapter, provenance graph export, and blinded A/B/C benchmark harness. Freeze the evaluation corpus and scoring thresholds before confirmatory execution.
