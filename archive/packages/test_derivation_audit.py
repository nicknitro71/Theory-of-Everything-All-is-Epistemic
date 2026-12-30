import unittest
from derivation_audit import spin2_su2_embedding, build_audit

class DerivationAuditTests(unittest.TestCase):
    def test_spin2_su2_commutators_and_casimir(self):
        r=spin2_su2_embedding()
        self.assertTrue(r['algebra_test_passed'])
        self.assertEqual(r['Jz_eigenvalues'],[2,1,0,-1,-2])
        self.assertLess(r['max_algebra_error'],1e-12)
    def test_does_not_claim_massless_graviton_mapping(self):
        r=spin2_su2_embedding()
        self.assertIn('NOT ESTABLISHED',r['physical_graviton_mapping'])
    def test_eight_sectors_audited(self):
        a=build_audit()
        self.assertEqual(len(a['sectors']),8)
        self.assertIn('not yet derived/implemented',a['status'])

if __name__=='__main__': unittest.main(verbosity=2)
