# EFMW Memory Epistemic Policy

Status: proposed policy  
Version: 0.1.0

## 1. Core rules

1. Source evidence is not world truth.
2. Provenance establishes origin, not correctness.
3. Repetition is not independent corroboration.
4. An extracted fact is not verified merely because extraction succeeded.
5. Retrieval is not belief; similarity is not authority.
6. A summary never outranks its source by default.
7. Contradictory records remain visible until resolved through an explicit process.
8. Corrections alter current validity and downstream influence without silently rewriting history.
9. Epistemic status and temporal validity are separate dimensions.
10. Authority to change memory is separate from evidence supporting a claim.

## 2. State vocabulary

Compatible with SAM-1.0:

| State | Meaning |
|---|---|
| `SEALED` | Deliberately protected/frozen record; not a claim of truth |
| `UNRESOLVED` | Material question or conflict remains open |
| `HYPOTHETICAL` | Proposed possibility not established |
| `ASSERTED` | Claim recorded, not independently verified |
| `VERIFIED` | Verification event and supporting method/evidence recorded |
| `CONTRADICTED` | Material evidence conflicts with this claim |
| `SUPERSEDED` | Replaced by a later version or decision; history retained |
| `REVOKED` | Authority or validity withdrawn under a recorded process |

These states are not a simple linear ladder. SEALED describes governance/freeze status and may coexist as a separate flag with an epistemic state. UNRESOLVED may describe an open question rather than a false claim. A record can be VERIFIED and later SUPERSEDED without its historical verification event becoming fictitious.

## 3. Separate dimensions

Do not compress all metadata into one status field.

- **Representation type:** statement, observation, quotation, extraction, inference, hypothesis, decision, action.
- **Provenance:** origin and transformation lineage.
- **Epistemic state:** current evidentiary disposition.
- **Temporal validity:** current, stale, expired, or time-bounded.
- **Authority basis:** why an actor may alter a record or initiate an action.
- **Operational state:** proposed, authorized, executed, failed, confirmed, reversed.
- **Privacy state:** access and retention constraints.

## 4. Promotion policy

A derived assertion may be promoted to VERIFIED only when:
- the proposition is sufficiently precise to test;
- relevant source evidence is linked;
- the verification method and version are recorded;
- the result is reproducible or independently reviewable to the degree claimed;
- material counterevidence is considered;
- the verifier and scope are identified.

Human approval may be required by risk tier. A model's own confidence or fluent explanation is not verification.

## 5. Contradiction and correction

When evidence conflicts:
- retain the conflicting source records;
- create explicit contradiction relations;
- identify whether the conflict is factual, temporal, scope-related, definitional, or source-attribution-related;
- avoid averaging incompatible claims into false consensus;
- leave the question UNRESOLVED when adjudication is not justified.

A correction should identify the corrected scope, new evidence, affected derivatives, and downstream uses. Preserve the event history subject to privacy deletion and redaction obligations.

## 6. Temporal validity

A claim may have been accurate when recorded but no longer be current. Track observed time, recorded time, and validity interval separately. Staleness is not the same as contradiction or supersession.

## 7. Model-generated claims about model behavior

A model's explanation of why it produced an output is itself a claim. Unless supported by appropriate instrumentation, label it as a hypothesis or unresolved explanation. Do not promote a plausible narrative about hidden computation to VERIFIED.
