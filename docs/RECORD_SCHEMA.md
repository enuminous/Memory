# EFMW Memory Record Schema

Status: proposed logical schema  
Version: 0.1.0

This is a logical model, not a finalized database schema. Fields may be normalized into related tables or graph nodes. Optionality and access control depend on record type and jurisdiction.

## 1. Common record envelope

| Field | Meaning |
|---|---|
| `record_id` | Stable unique identifier |
| `record_type` | source_event, evidence, assertion, decision, action, retrieval, output, discrepancy, review |
| `content` | Content or protected content reference |
| `created_at` | Recorded timestamp |
| `observed_at` | Time the event was observed, if known |
| `valid_from`, `valid_until` | Temporal scope, when applicable |
| `actor` | Person, system, tool, or organization responsible for this event |
| `source_ref` | Exact source locator or source-record identifier |
| `scope` | Person, project, task, domain, or other applicability boundary |
| `epistemic_state` | Claim status, only for epistemic record types |
| `access_policy` | Who may read, derive, export, or act on the record |
| `version` | Record version |
| `supersedes` | Explicit predecessor links |
| `integrity_ref` | Optional digest/signature or external integrity reference |

## 2. Provenance envelope

Provenance should be captured at write time, not reconstructed from a later model guess.

- origin actor and actor type;
- source URI, file ID, message ID, commit, or tool invocation ID;
- observed time and recorded time;
- acquisition method: direct statement, upload, tool result, external publication, sensor, or other;
- transformation activity and software/model version;
- parent records and exact source spans where possible;
- extraction method and extractor identity;
- integrity metadata, where available;
- source attribution confidence as an assessment by a named assessor;
- permissions, consent, and retention scope.

Provenance establishes origin, not truth.

## 3. Evidence record

An evidence record preserves an observation or source representation. It should not be silently rewritten into an interpretation.

Fields may include:
- exact quotation or content pointer;
- source locator and source identity;
- source date and acquisition date;
- source type;
- integrity status;
- privacy classification;
- extraction fidelity status;
- supporting or contradicting relations to assertions.

## 4. Assertion record

An assertion is a derived claim. It must include:
- claim text or structured proposition;
- derivation ID and method/version;
- supporting evidence links;
- contradicting evidence links;
- scope and temporal validity;
- epistemic state and transition history;
- assessor and review basis, if reviewed;
- confidence assessment with assessor and method, if supplied;
- correction and supersession links.

A confidence score without its assessor, method, and evidence is not an adequate record.

## 5. Decision and action records

Decisions and actions are not truth-valued claims. Record separately:
- decision or action description;
- authorizing principal and authority basis;
- scope, limits, and expiry;
- execution actor and time;
- result evidence;
- success/failure/partial outcome;
- challenge, reversal, and rollback path.

## 6. Retrieval event

Record:
- task/query identifier;
- retrieval policy and version;
- candidate set or reproducible candidate reference;
- selected records and versions;
- ranking metadata, where available;
- filters applied;
- context actually delivered to the consuming process;
- truncation or assembly events;
- destination process/model/version.

A retrieved record is not automatically believed or followed.

## 7. Discrepancy record

Record:
- expected constraint or assertion and version;
- observed output and exact span;
- comparison method and version;
- mismatch category and severity;
- whether the constraint was applicable;
- likely explanations, each labeled as hypothesis;
- causal status: observed, inferred, instrumentally supported, or unresolved;
- reviewer, disposition, and correction.

## 8. Privacy and deletion

Do not equate auditability with indefinite retention. Support:
- purpose limitation and access controls;
- user-visible correction and deletion workflows;
- redaction of personal or sensitive content;
- deletion or invalidation of derived records when their source is deleted;
- retention limits and legal holds as separately governed states;
- integrity records that do not unnecessarily preserve deleted personal content.

A hash is not automatically anonymous; hashes of low-entropy or identifiable content may still leak information.
