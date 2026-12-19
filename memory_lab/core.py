"""Deterministic provenance, event history, and discrepancy primitives.

This module records observable events. It does not infer hidden model causation.
"""
from __future__ import annotations
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from enum import Enum
import hashlib, json
from typing import Any

class EpistemicState(str, Enum):
    SEALED="SEALED"; UNRESOLVED="UNRESOLVED"; HYPOTHETICAL="HYPOTHETICAL"
    ASSERTED="ASSERTED"; VERIFIED="VERIFIED"; CONTRADICTED="CONTRADICTED"
    SUPERSEDED="SUPERSEDED"; REVOKED="REVOKED"

class RecordType(str, Enum):
    SOURCE_EVENT="source_event"; EVIDENCE="evidence"; ASSERTION="assertion"
    DECISION="decision"; ACTION="action"; RETRIEVAL="retrieval"
    OUTPUT="output"; DISCREPANCY="discrepancy"; REVIEW="review"

class MemoryErrorBase(ValueError): pass
class InvalidTransition(MemoryErrorBase): pass
class VerificationError(MemoryErrorBase): pass
class ProvenanceError(MemoryErrorBase): pass

@dataclass(frozen=True)
class Event:
    sequence: int
    event_id: str
    event_type: str
    record_id: str
    timestamp: str
    actor: str
    payload: dict[str, Any]
    previous_hash: str
    event_hash: str

@dataclass
class Record:
    record_id: str
    record_type: str
    content: str
    actor: str
    scope: list[str]
    state: str = "ASSERTED"
    source_ref: str | None = None
    parent_ids: list[str] | None = None
    representation_type: str = "statement"
    valid_from: str | None = None
    valid_until: str | None = None
    verification: dict[str, Any] | None = None

    def as_dict(self):
        d=asdict(self); d["parent_ids"]=d["parent_ids"] or []; return d

class EventStore:
    """In-memory append-only event chain; export persists the chain for inspection."""
    def __init__(self): self.events=[]; self.records={}
    def append(self, event_type: str, record_id: str, actor: str, payload: dict[str,Any]):
        if record_id not in self.records and event_type != "record_created":
            raise ProvenanceError(f"Unknown record: {record_id}")
        seq=len(self.events)+1
        prev=self.events[-1].event_hash if self.events else "GENESIS"
        body={"sequence":seq,"event_type":event_type,"record_id":record_id,"actor":actor,"payload":payload,"previous_hash":prev}
        digest=hashlib.sha256(json.dumps(body,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()).hexdigest()
        ev=Event(seq,f"EV-{seq:06d}",event_type,record_id,datetime.now(timezone.utc).isoformat(),actor,payload,prev,digest)
        self.events.append(ev); return ev
    def create(self, record: Record):
        if record.record_id in self.records: raise ProvenanceError("Duplicate record_id")
        if not record.scope: raise ProvenanceError("Record scope must be explicit")
        if record.state == "VERIFIED": self._check_verification(record.verification)
        for parent in record.parent_ids or []:
            if parent not in self.records: raise ProvenanceError(f"Missing parent record: {parent}")
        self.records[record.record_id]=record
        self.append("record_created",record.record_id,record.actor,record.as_dict())
        return record
    @staticmethod
    def _check_verification(v):
        if not isinstance(v,dict) or not all(v.get(k) for k in ("method","verifier","evidence_record_ids","reviewed_at")) or not v["evidence_record_ids"]:
            raise VerificationError("VERIFIED requires method, verifier, evidence_record_ids, and reviewed_at")
    def transition(self, record_id: str, new_state: str, actor: str, reason: str, verification=None):
        if record_id not in self.records: raise ProvenanceError("Unknown record")
        rec=self.records[record_id]; old=rec.state
        if not reason.strip(): raise InvalidTransition("State transition requires a reason")
        if new_state == "VERIFIED": self._check_verification(verification)
        if old in ("REVOKED","SUPERSEDED") and new_state != old:
            raise InvalidTransition(f"{old} is terminal; create a successor record")
        if new_state not in EpistemicState._value2member_map_: raise InvalidTransition("Unknown epistemic state")
        self.append("state_transition",record_id,actor,{"from":old,"to":new_state,"reason":reason,"verification":verification})
        rec.state=new_state; rec.verification=verification if new_state=="VERIFIED" else None
    def verify_chain(self):
        prev="GENESIS"
        for i,e in enumerate(self.events,1):
            body={"sequence":e.sequence,"event_type":e.event_type,"record_id":e.record_id,"actor":e.actor,"payload":e.payload,"previous_hash":prev}
            digest=hashlib.sha256(json.dumps(body,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()).hexdigest()
            if e.sequence!=i or e.previous_hash!=prev or e.event_hash!=digest: return False
            prev=e.event_hash
        return True
    def export(self):
        return {"schema":"efmw-memory-event-log/0.2","records":{k:v.as_dict() for k,v in self.records.items()},"events":[asdict(e) for e in self.events],"chain_valid":self.verify_chain()}

def compare_convention(output: str, expected_variant: str="American English", scope_applies=True, is_quote=False, is_title=False):
    """Return an observable style mismatch; do not speculate about its cause."""
    if not scope_applies: return {"applicable":False,"mismatch":False,"status":"NOT_APPLICABLE","cause":"UNRESOLVED"}
    if is_quote or is_title: return {"applicable":True,"mismatch":False,"status":"SOURCE_FAITHFUL_EXCEPTION","cause":"UNRESOLVED"}
    pairs={"behaviour":"behavior","favour":"favor","colour":"color","organise":"organize","organisation":"organization","centre":"center","analyse":"analyze"}
    found=[]
    words=output.lower().replace("’","'").split()
    for raw in words:
        token="".join(ch for ch in raw if ch.isalpha())
        if token in pairs: found.append({"observed":token,"expected":pairs[token]})
    return {"applicable":True,"mismatch":bool(found),"matches":found,"status":"MISMATCH_CONFIRMED" if found else "CONFORMANT","cause":"UNRESOLVED"}

def retrieve(records: list[dict], query_terms: list[str], scope: str):
    """Tiny deterministic baseline retriever for experiment fixtures, not semantic search."""
    q={x.lower() for x in query_terms}; selected=[]
    for r in records:
        if scope not in r.get("scope",[]): continue
        words=set(r.get("content","").lower().split())
        if q & words: selected.append(r["record_id"])
    return {"query_terms":sorted(q),"scope":scope,"selected_record_ids":selected,"trace_status":"RECORDED"}
