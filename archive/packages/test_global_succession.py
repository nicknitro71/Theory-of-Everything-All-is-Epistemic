import unittest
from WUEA_006.src.global_succession import (IDENTITY, CYCLE, BRANCHING,
    PROBABILITIES, STATES, audit, k3_step, bell_correlation_counterexample)

class GlobalSuccessionTests(unittest.TestCase):
    def test_all_candidate_relations_are_globally_closed(self):
        self.assertTrue(IDENTITY.is_closed())
        self.assertTrue(CYCLE.is_closed())
        self.assertTrue(BRANCHING.is_closed())
    def test_same_constraints_allow_deterministic_and_branching_laws(self):
        self.assertTrue(IDENTITY.is_deterministic())
        self.assertTrue(CYCLE.is_deterministic())
        self.assertFalse(BRANCHING.is_deterministic())
    def test_probabilities_are_extra_structure(self):
        self.assertTrue(all(abs(sum(p for _,p in row)-1)<1e-12 for row in PROBABILITIES.values()))
        self.assertEqual(set(PROBABILITIES), set(STATES))
    def test_k3_bookkeeping_does_not_select_successor(self):
        out = k3_step([2,1,2], [('a','b')], lambda d,r: ['record'])
        self.assertEqual(out[0], (1,2))
        self.assertEqual(out[2], ('record',))
        self.assertFalse(hasattr(out, 'successor'))
    def test_local_marginals_do_not_fix_global_state(self):
        x = bell_correlation_counterexample()
        self.assertTrue(x['same_local_marginals'])
        self.assertTrue(x['global_states_distinct'])
    def test_audit_conclusion(self):
        a = audit()
        self.assertEqual(a['states'], 4)
        self.assertIn('does not select unique succession', a['conclusion'])

if __name__ == '__main__': unittest.main()
