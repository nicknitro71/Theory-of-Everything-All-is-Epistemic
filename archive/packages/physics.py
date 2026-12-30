"""Typed physical primitives and exact Q5/SU(5) Hermitian algebra helpers."""
from __future__ import annotations
import numpy as np

G_MPC3_MSUN_GYR2 = 4.498502151575286e-15  # G in Mpc^3 / Msun / Gyr^2
KM_S_TO_MPC_GYR = 1.0227121650537077e-3


def su5_hermitian_generators():
    """Return 24 traceless Hermitian 5x5 generators, Tr(Ta Tb)=delta_ab/2."""
    d = 5
    mats = []
    for i in range(d):
        for j in range(i + 1, d):
            s = np.zeros((d, d), complex); s[i, j] = s[j, i] = 0.5
            mats.append(s)
            a = np.zeros((d, d), complex); a[i, j] = -0.5j; a[j, i] = 0.5j
            mats.append(a)
    for k in range(1, d):
        m = np.zeros((d, d), complex)
        c = 1.0 / np.sqrt(2.0 * k * (k + 1))
        for i in range(k): m[i, i] = c
        m[k, k] = -k * c
        mats.append(m)
    assert len(mats) == 24
    return np.asarray(mats)


def q5_algebra_audit():
    t = su5_hermitian_generators()
    gram = np.einsum('aij,bij->ab', t.conj(), t).real
    casimir = np.einsum('aij,ajk->ik', t, t)
    return {
        "generator_count": int(len(t)),
        "max_orthonormality_error": float(np.max(np.abs(gram - 0.5*np.eye(24)))),
        "casimir_max_error": float(np.max(np.abs(casimir - (12.0/5.0)*np.eye(5)))),
        "interpretation": "operator-basis identity only; not 24 physical bosons or five massless spin-2 helicities"
    }


def q5_unitary_step(rho, hamiltonian, dt):
    """Closed-system Q5 unitary update; independent of spacetime dynamics."""
    vals, vecs = np.linalg.eigh(hamiltonian)
    u = (vecs * np.exp(-1j * vals * dt)) @ vecs.conj().T
    out = u @ rho @ u.conj().T
    return 0.5 * (out + out.conj().T)
