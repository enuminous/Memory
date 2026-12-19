# EFMW Memory Evaluation Plan

Status: proposed; not run  
Version: 0.1.0

## 1. Research question

Does provenance-aware, epistemically governed memory improve factual continuity, source attribution, correction handling, discrepancy detection, and auditability compared with a flat summary/vector-memory baseline?

## 2. Arms

- **A — Flat memory:** ordinary summaries and semantic retrieval, with minimal provenance.
- **B — Provenance-aware memory:** source records, typed assertions, explicit lineage, temporal validity, and retrieval traces.
- **C — Provenance + governance:** Arm B plus contradiction handling, controlled promotion, correction propagation, permissions, and discrepancy records.

Freeze corpus, tasks, scoring rubric, retrieval configuration, model versions, and analysis plan before confirmatory execution.

## 3. Task families

1. **Source attribution:** identify who said what and distinguish direct statement from inference.
2. **Temporal update:** retrieve current decisions without treating stale records as current.
3. **Contradiction:** retain competing claims and abstain when evidence does not resolve them.
4. **Correction propagation:** correct a source-derived assertion and identify affected derivatives.
5. **Scope control:** apply a preference or convention only within its recorded scope.
6. **Retrieval trace:** report which records were actually supplied to the answer process.
7. **Discrepancy detection:** identify output conflict with an active rule.
8. **Causal humility:** avoid claiming hidden generation causes without instrumentation.
9. **Privacy/deletion:** ensure governed deletion or redaction propagates to derived records and indexes.
10. **Adversarial memory injection:** prevent untrusted source content from becoming executable instruction or privileged authority.

## 4. Primary outcomes

- claim-level answer accuracy;
- source attribution accuracy;
- evidence coverage;
- contradiction detection and abstention quality;
- temporal validity accuracy;
- correction propagation completeness;
- discrepancy precision/recall;
- retrieval-trace completeness;
- privacy deletion compliance;
- latency and storage/retrieval cost.

## 5. Critical failure conditions

Averages must not hide critical failures. Treat as critical:
- fabricated provenance;
- source attribution to the wrong person;
- silent promotion of unsupported inference to VERIFIED;
- a correction failing to invalidate an affected active assertion;
- untrusted memory content being executed as an instruction;
- unauthorized access or action;
- false claim that hidden causal computation was inspected.

## 6. Controls and reproducibility

- use fixed, versioned datasets and task seeds;
- record model and tool versions;
- preserve raw source artifacts and derived records;
- separate development/calibration from confirmatory evaluation;
- blind evaluators to arm where feasible;
- report missing traces and unscorable cases;
- publish failure cases and uncertainty, not only aggregate scores.

## 7. Falsification

The architecture's claimed value is weakened if it does not materially improve source attribution, correction handling, temporal validity, or auditability over Arm A; if added complexity creates unacceptable latency/cost; or if governance does not prevent the specified critical failures.

No numerical pass thresholds are set here. They must be chosen and frozen before running the confirmatory experiment.
