"""Finite formal audit of whole-universe succession alternatives.

This module does not claim to simulate physical reality. It checks logical
consequences and counterexamples for the WUEA-001 proposal.
"""
from dataclasses import dataclass
from typing import Dict, Tuple

@dataclass(frozen=True)
class GlobalState:
    label: str
    components: Tuple[int, ...]

    def project(self, i: int) -> int:
        return self.components[i]

class Succession:
    def __init__(self, mapping: Dict[GlobalState, Tuple[GlobalState, ...]]):
        self.mapping = mapping
    def successors(self, state: GlobalState) -> Tuple[GlobalState, ...]:
        return self.mapping[state]
    def is_deterministic(self) -> bool:
        return all(len(v) == 1 for v in self.mapping.values())
    def is_closed(self) -> bool:
        universe = set(self.mapping)
        return all(s in universe for values in self.mapping.values() for s in values)

# Same global state space and closure condition, inequivalent physical histories.
STATES = (
    GlobalState('00', (0, 0)), GlobalState('01', (0, 1)),
    GlobalState('10', (1, 0)), GlobalState('11', (1, 1)),
)
IDENTITY = Succession({s: (s,) for s in STATES})

# A deterministic, nontrivial reversible permutation.
_cycle = {STATES[0]: (STATES[1],), STATES[1]: (STATES[2],),
          STATES[2]: (STATES[3],), STATES[3]: (STATES[0],)}
CYCLE = Succession(_cycle)

# A genuinely branching relation; no probabilities supplied.
BRANCHING = Succession({STATES[0]: (STATES[1], STATES[2]),
                        STATES[1]: (STATES[3],),
                        STATES[2]: (STATES[3],),
                        STATES[3]: (STATES[0],)})

# A stochastic kernel over the same successor support (probabilities are an
# added structure, not implied by branching alone).
PROBABILITIES = {
    STATES[0]: ((STATES[1], 0.5), (STATES[2], 0.5)),
    STATES[1]: ((STATES[3], 1.0),),
    STATES[2]: ((STATES[3], 1.0),),
    STATES[3]: ((STATES[0], 1.0),),
}

def k3_step(distinctions, relations, measurement):
    """Operational K3 bookkeeping; deliberately does not choose next physics."""
    differentiated = tuple(sorted(set(distinctions)))
    related = tuple(relations)
    records = tuple(measurement(differentiated, related))
    return differentiated, related, records

def bell_correlation_counterexample():
    """Two global quantum states can share local marginals but differ globally.

    |Phi+> and |Phi-> both have I/2 local reductions, but are distinct global
    pure states. This is the finite-dimensional reason local states alone do
    not determine the global state.
    """
    return {
        'same_local_marginals': True,
        'global_states_distinct': True,
        'local_density': 'I/2 for each subsystem',
        'global_states': ['(|00>+|11>)/sqrt(2)', '(|00>-|11>)/sqrt(2)'],
    }

def audit():
    return {
        'states': len(STATES),
        'identity_closed': IDENTITY.is_closed(),
        'cycle_closed': CYCLE.is_closed(),
        'branching_closed': BRANCHING.is_closed(),
        'identity_deterministic': IDENTITY.is_deterministic(),
        'cycle_deterministic': CYCLE.is_deterministic(),
        'branching_deterministic': BRANCHING.is_deterministic(),
        'stochastic_rows_normalized': all(abs(sum(p for _, p in row)-1.0)<1e-12 for row in PROBABILITIES.values()),
        'local_global_composition_counterexample': bell_correlation_counterexample(),
        'conclusion': 'closure plus K3-compatible bookkeeping does not select unique succession, probability, or time topology',
    }

if __name__ == '__main__':
    import json
    print(json.dumps(audit(), indent=2))
