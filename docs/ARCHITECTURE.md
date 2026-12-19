# EFMW Memory Architecture

Status: proposed architecture  
Version: 0.1.0  
Date: 2026-12-19

## 1. Design objective

Preserve the lineage from source event to derived memory, retrieval, decision, and observable output. The system should support diagnosis of memory-related failures without claiming access to inaccessible model internals.

## 2. Conceptual layers

### 2.1 Source event and evidence ledger

The ledger stores source-preserving records: user statements, documents, tool results, external references, execution results, and other observations. Each record receives a stable identifier and provenance envelope.

“Immutable” means append-only under ordinary operation, not undeletable forever. Governed redaction or deletion must be possible, and downstream derivatives must be invalidated, redacted, or recomputed as policy requires.

### 2.2 Derived memory assertions

Assertions are interpretations derived from one or more source records. Examples include preferences, project decisions, terminology conventions, historical summaries, and hypotheses.

An assertion must identify:
- the derivation activity and version;
- supporting and contradicting evidence;
- scope and temporal validity;
- epistemic state;
- reviewer or promotion authority, where required.

A derived assertion is durable and revisable; it is not identical to its source evidence and is not merely a disposable search index.

### 2.3 Retrieval projection

Indexes, embeddings, summaries, and caches are retrieval aids. They must be rebuildable from governed canonical records where feasible. A retrieval hit is not automatically authoritative and must not silently become a new source.

### 2.4 Retrieval and use trace

For each material retrieval, record the query or task identifier, policy, candidate records, selected records, ranking/rationale metadata, versions, and destination context. Record what was actually supplied to the consuming process when the platform permits it.

A record being available is not proof that it was retrieved; a record being retrieved is not proof that it influenced the answer.

### 2.5 Output and discrepancy layer

Capture observable outputs and compare them against applicable active constraints, decisions, and evidence. A discrepancy record must distinguish observed mismatch from inferred cause.

### 2.6 Governance

Enforce authorization, scope, consent, retention, access control, correction, challenge, revocation, and deletion. Memory content alone never grants permission to act.

## 3. Data-flow model

`SOURCE EVENT → EVIDENCE RECORD → DERIVATION → ASSERTION → INDEX/PROJECTION → RETRIEVAL EVENT → CONSUMING TASK → OBSERVED OUTPUT → DISCREPANCY / REVIEW`

Every arrow is a typed relationship with its own event identity. Do not collapse this chain into a single opaque “memory” string.

## 4. Provenance graph

Suggested relations:
- `derived_from`
- `quoted_from`
- `summarizes`
- `supports`
- `contradicts`
- `supersedes`
- `corrects`
- `retrieved_as`
- `used_by`
- `authorized_by`
- `reviewed_by`
- `redacted_from`

Unknown relationship types should be preserved during import/export rather than silently discarded.

## 5. Epistemic and operational separation

Epistemic records describe claims and evidence. Operational records describe decisions and actions.

A claim may be ASSERTED or VERIFIED. An action may be PROPOSED, AUTHORIZED, EXECUTED, FAILED, or CONFIRMED. Do not label an action “verified” as though that proved the factual premises behind it; link the action to execution evidence and outcome checks.

## 6. Failure taxonomy

- **Capture failure:** source event was never recorded.
- **Attribution failure:** source or speaker was assigned incorrectly.
- **Extraction failure:** source content was misread.
- **Derivation failure:** assertion does not follow from evidence.
- **Promotion failure:** unsupported assertion was treated as established.
- **Staleness failure:** obsolete assertion remained active.
- **Retrieval failure:** relevant record was not retrieved.
- **Routing failure:** wrong scope or perspective was selected.
- **Context assembly failure:** retrieved record was omitted, truncated, or transformed incorrectly.
- **Conformance failure:** output conflicts with an active applicable rule.
- **Causal-attribution gap:** observed output cannot be tied to a particular internal generation pathway.

## 7. Design boundary

The architecture can trace recorded events and observable transformations. It cannot, without suitable instrumentation, reconstruct hidden activations, token-level causal pathways, or private reasoning. It must say “cause unresolved” when evidence does not support a stronger statement.
