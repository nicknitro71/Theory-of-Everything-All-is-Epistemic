"""Phenomenological I-field and OIP modules, deliberately decoupled by default."""
from __future__ import annotations
import numpy as np


def evolve_i_field(phi, velocity, dt, dx, mass2=0.15, quartic=0.08, damping=0.02):
    """Periodic 3-D scalar-field leapfrog-like update (model ansatz, not derived TOE action)."""
    lap = (np.roll(phi,1,0)+np.roll(phi,-1,0)+np.roll(phi,1,1)+np.roll(phi,-1,1)+np.roll(phi,1,2)+np.roll(phi,-1,2)-6*phi)/(dx*dx)
    acc = lap - mass2*phi - quartic*phi**3 - damping*velocity
    velocity = velocity + dt*acc
    phi = phi + dt*velocity
    return phi, velocity


def evolve_oip(q, dq, dt, mu=0.15, saturation=1.0, coupling=0.0):
    """Periodic lattice order-parameter toy dynamics; parameters are explicit ansatz."""
    lap = (np.roll(q,1,0)+np.roll(q,-1,0)+np.roll(q,1,1)+np.roll(q,-1,1)+np.roll(q,1,2)+np.roll(q,-1,2)-6*q)
    ddq = mu*q - saturation*q**3 + coupling*lap
    dq = dq + dt*ddq
    return q + dt*dq, dq
