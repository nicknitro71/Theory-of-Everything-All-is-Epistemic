import unittest
from derivation_audit import spin2_su2_embedding,build_audit
class DerivationAuditTests(unittest.TestCase):
 def test_spin2_su2_commutators_and_casimir(self):
  r=spin2_su2_embedding(); self.assertTrue(r["algebra_test_passed"]); self.assertLess(r["max_algebra_error"],1e-12)
 def test_massless_graviton_mapping_not_claimed(self):
  self.assertIn("NOT ESTABLISHED",spin2_su2_embedding()["physical_graviton_mapping"])
 def test_all_eight_sectors_audited(self):
  a=build_audit(); self.assertEqual(len(a["sectors"]),8); self.assertIn("not yet derived",a["status"])
if __name__=="__main__": unittest.main(verbosity=2)
