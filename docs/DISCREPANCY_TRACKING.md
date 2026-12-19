# Output Discrepancy Tracking

Status: proposed protocol  
Version: 0.1.0

## 1. Purpose

Detect and document differences between observable system outputs and applicable active memory, instructions, project conventions, or evidence. The protocol is designed for diagnosis and correction, not retrospective invention of hidden causes.

## 2. Discrepancy lifecycle

1. **Capture:** preserve the output and exact location.
2. **Resolve applicability:** identify the active rule, its scope, and version at output time.
3. **Compare:** apply a deterministic or documented comparison method.
4. **Classify:** assign mismatch type and severity.
5. **Investigate:** collect retrieval, context-assembly, tool, and execution traces where available.
6. **Disposition:** confirm, dismiss, downgrade, or leave unresolved.
7. **Correct:** update the relevant policy, retrieval path, or output behavior under authorization.
8. **Regression test:** add a test case so the same mismatch can be detected again.

## 3. Mismatch categories

- convention drift (e.g., spelling, terminology, formatting);
- scope error (rule applied outside its intended scope or not applied within it);
- stale-memory use;
- source or speaker misattribution;
- unsupported assertion;
- contradiction ignored;
- retrieval omission or wrong retrieval;
- summary/source divergence;
- authority or permission violation;
- output claim exceeding evidence;
- unknown/other.

## 4. Case study: American English convention

### Recorded project constraint

For newly authored Monolithic and ORION materials, use American English by default. Preserve source spelling in direct quotations, titles, and contexts where original wording matters.

### Observed output

The assistant used “behaviour” in authored prose where “behavior” was expected.

### What is established

- The active style convention was American English.
- The observed output used the British variant.
- The output and convention conflict in that context.

### What is not established

- Which training association or token-level process produced the spelling.
- Whether the convention was retrieved and supplied to the generation process at that turn.
- Whether context assembly, instruction priority, model generation, or another mechanism was causal.

### Appropriate diagnosis

Record a **style-conformance discrepancy**. The likely explanation may be mixed-language pattern influence, but it remains a hypothesis absent internal instrumentation. Do not claim that memory alone would reveal the hidden cause.

## 5. Suggested discrepancy record

```yaml
discrepancy_id: DISC-STYLE-0001
category: convention_drift
scope: Monolithic/ORION authored prose
constraint:
  value: American English by default
  exception: direct quotations, titles, source-faithful reproduction
observed:
  value: "behaviour"
  expected: "behavior"
comparison: lexical_variant_check
finding: mismatch_confirmed
retrieval_status: unknown
causal_explanation:
  status: unresolved
  hypothesis: mixed-language generation influence
disposition: correct_output_and_add_regression_case
```

This is an illustrative record, not a claim that the incident has been inserted into a running database.

## 6. Key measurement

Separate:
- detection precision and recall;
- correct applicability resolution;
- source/retrieval trace completeness;
- causal attribution coverage;
- correction success;
- recurrence rate.

Do not report causal attribution accuracy when only output-level mismatch detection was measured.
