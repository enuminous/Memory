import unittest
from memory_lab.core import EventStore, Record, VerificationError, InvalidTransition, ProvenanceError, compare_convention
from memory_lab.validate import validate_record

class MemoryLabTests(unittest.TestCase):
    def record(self, **kw):
        base=dict(record_id="R1",record_type="assertion",content="American English convention",actor="tester",scope=["Monolithic"],state="ASSERTED",source_ref="fixture:style-rule",parent_ids=[])
        base.update(kw); return Record(**base)
    def test_001_schema_accepts_valid_fixture(self):
        r={"record_id":"x","record_type":"assertion","content":"x","created_at":"2026-12-19T00:00:00Z","actor":{"id":"a","type":"human"},"scope":["p"],"provenance":{"acquisition_method":"direct_statement","parent_record_ids":[]},"epistemic_state":"ASSERTED"}
        self.assertEqual(validate_record(r),[])
    def test_002_schema_rejects_verified_without_proof(self):
        r={"record_id":"x","record_type":"assertion","content":"x","created_at":"2026-12-19T00:00:00Z","actor":{"id":"a","type":"human"},"scope":["p"],"provenance":{"acquisition_method":"direct_statement","parent_record_ids":[]},"epistemic_state":"VERIFIED"}
        self.assertTrue(any("VERIFIED requires" in x for x in validate_record(r)))
    def test_003_creation_requires_scope(self):
        s=EventStore()
        with self.assertRaises(ProvenanceError): s.create(self.record(scope=[]))
    def test_004_parent_must_exist(self):
        s=EventStore()
        with self.assertRaises(ProvenanceError): s.create(self.record(parent_ids=["missing"]))
    def test_005_verified_requires_verification_event(self):
        s=EventStore()
        with self.assertRaises(VerificationError): s.create(self.record(state="VERIFIED"))
    def test_006_revision_is_appended_and_chain_valid(self):
        s=EventStore(); s.create(self.record()); s.transition("R1","UNRESOLVED","reviewer","source not yet checked")
        self.assertEqual(len(s.events),2); self.assertEqual(s.records["R1"].state,"UNRESOLVED"); self.assertTrue(s.verify_chain())
    def test_007_transition_requires_reason(self):
        s=EventStore(); s.create(self.record())
        with self.assertRaises(InvalidTransition): s.transition("R1","UNRESOLVED","reviewer"," ")
    def test_008_style_mismatch_detected(self):
        x=compare_convention("The behaviour changed.")
        self.assertTrue(x["mismatch"]); self.assertEqual(x["matches"][0]["expected"],"behavior")
    def test_009_quote_exception_and_scope(self):
        self.assertFalse(compare_convention("behaviour",is_quote=True)["mismatch"])
        self.assertFalse(compare_convention("behaviour",scope_applies=False)["mismatch"])
    def test_010_cause_remains_unresolved(self):
        x=compare_convention("The behaviour changed.")
        self.assertEqual(x["cause"],"UNRESOLVED")

if __name__=="__main__": unittest.main(verbosity=2)
