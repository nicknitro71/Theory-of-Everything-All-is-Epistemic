import unittest, numpy as np
from physics import su5_hermitian_generators,q5_algebra_audit,q5_unitary_step
from fields import evolve_i_field,evolve_oip
from simulation import scale_factor
class UniverseTests(unittest.TestCase):
 def test_24_hermitian_generators(self):
  t=su5_hermitian_generators(); self.assertEqual(t.shape,(24,5,5)); self.assertLess(q5_algebra_audit()['max_orthonormality_error'],1e-12)
 def test_casimir(self): self.assertLess(q5_algebra_audit()['casimir_max_error'],1e-12)
 def test_q5_unitary_preserves_trace_purity(self):
  rho=np.zeros((5,5),complex); rho[0,0]=1; h=np.diag(np.arange(5.)); out=q5_unitary_step(rho,h,0.2)
  self.assertAlmostEqual(np.trace(out).real,1.0,12); self.assertAlmostEqual(np.trace(out@out).real,1.0,12)
 def test_scale_factor_increasing(self): self.assertGreater(scale_factor(30),scale_factor(13.8))
 def test_i_field_finite(self):
  p=np.zeros((6,6,6)); v=np.zeros_like(p); p[2,2,2]=.01; a,b=evolve_i_field(p,v,.001,1.0); self.assertTrue(np.isfinite(a).all())
 def test_oip_exact_omega_invariant(self):
  q=np.zeros((5,5,5)); dq=np.zeros_like(q); a,b=evolve_oip(q,dq,.01); self.assertEqual(float(np.max(np.abs(a))),0.0)
if __name__=='__main__': unittest.main(verbosity=2)
