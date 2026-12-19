"""Dependency-free structural validation for EFMW Memory JSON records."""
from __future__ import annotations
import json, sys
from datetime import datetime

STATES={"SEALED","UNRESOLVED","HYPOTHETICAL","ASSERTED","VERIFIED","CONTRADICTED","SUPERSEDED","REVOKED"}
TYPES={"source_event","evidence","assertion","decision","action","retrieval","output","discrepancy","review"}
REPS={"statement","observation","quotation","extraction","inference","hypothesis","decision","action","other"}

def validate_record(r):
    errors=[]
    required=("record_id","record_type","content","created_at","actor","scope","provenance","epistemic_state")
    for k in required:
        if k not in r: errors.append(f"missing required field: {k}")
    if errors: return errors
    if not isinstance(r["record_id"],str) or not r["record_id"].strip(): errors.append("record_id must be non-empty string")
    if r["record_type"] not in TYPES: errors.append("invalid record_type")
    if r["epistemic_state"] not in STATES: errors.append("invalid epistemic_state")
    if not isinstance(r["scope"],list) or not r["scope"] or not all(isinstance(x,str) and x for x in r["scope"]): errors.append("scope must be a non-empty string array")
    if not isinstance(r["actor"],dict) or not all(r["actor"].get(k) for k in ("id","type")): errors.append("actor requires id and type")
    try: datetime.fromisoformat(r["created_at"].replace("Z","+00:00"))
    except Exception: errors.append("created_at must be ISO-8601 date-time")
    p=r["provenance"]
    if not isinstance(p,dict) or not p.get("acquisition_method") or not isinstance(p.get("parent_record_ids"),list): errors.append("provenance requires acquisition_method and parent_record_ids")
    if r.get("representation_type") is not None and r["representation_type"] not in REPS: errors.append("invalid representation_type")
    if r["epistemic_state"]=="VERIFIED":
        v=r.get("verification")
        if not isinstance(v,dict) or not all(v.get(k) for k in ("method","verifier","evidence_record_ids","reviewed_at")) or not v.get("evidence_record_ids"): errors.append("VERIFIED requires complete verification event with evidence")
    return errors

def main(argv=None):
    argv=argv or sys.argv[1:]
    if not argv: print("usage: python -m memory_lab.validate FILE.json"); return 2
    failed=False
    for path in argv:
        try:
            with open(path,encoding="utf-8") as f: data=json.load(f)
            records=data if isinstance(data,list) else [data]
            for i,r in enumerate(records):
                errs=validate_record(r)
                if errs: failed=True; print(f"{path}[{i}]: FAIL: "+"; ".join(errs))
                else: print(f"{path}[{i}]: PASS")
        except Exception as e: failed=True; print(f"{path}: ERROR: {e}")
    return 1 if failed else 0
if __name__=="__main__": raise SystemExit(main())
