# TOE Whole-Universe Rebuild 004 — WUEA Integrated Research Bundle

**Date:** 2026-12-28/29 runtime session  
**Scope:** Integrates the latest executable universe prototype, full research-stack rerun archive, integrated foundation archive, QGC reproducibility archive, and new WUEA-006 global-succession audit.

## Executive result

This is the broadest reproducible research bundle assembled in this sequence. It includes a fresh execution of the finite 3-D universe prototype and a new executable audit of the whole-universe event proposal. It does **not** claim that the TOE has uniquely derived the universe's physical update law or that every physical sector is implemented.

## Fresh universe-prototype execution

The checked-in v0.2.0 simulation source produced:

- 1,659 integration steps
- 68 diagnostic samples
- configured endpoint: 33.8 Gyr
- 120 star-tracer conversions
- black-hole tracer accretion: 0 solar masses
- tracked-mass bookkeeping drift: 0
- 24 traceless Hermitian SU(5) generators; Gram residual `1.1102230246251565e-16`
- Q5 final trace `0.9999999999982481`; purity `0.19999999999929924`

The output CSVs contain 15,028 snapshot rows and 68 diagnostic rows. The finite simulation uses softened Newtonian gravity, analytic flat matter+Lambda background expansion, particle tracers and subgrid proxies. The 33.8 Gyr endpoint is a configured integration endpoint, not a TOE prediction. The simulation process exceeded the execution time budget after writing its complete summary and CSV outputs; therefore no clean process-exit claim is made for that long run. The nine independent unit tests were run separately and passed.

## WUEA-006 global succession audit

Six new tests passed. The executable audit constructs three closed global successor structures over the same four-state space:

1. Identity succession: deterministic.
2. Nontrivial four-cycle: deterministic.
3. Branching successor relation: multiple successors, with no probability law implied.

A separate normalized stochastic kernel illustrates that probabilities are additional mathematical structure. A Bell-state counterexample records that identical local reduced states need not determine the complete global state.

**Result:** global closure plus K3-compatible differentiation/relation/measurement bookkeeping does not uniquely select determinism, probability, discrete versus continuous event structure, or a physical successor law. K3 is represented as an operational bookkeeping procedure; it does not choose the next physical state in this audit.

## Prior research stack preserved

The archives directory preserves, unchanged, the following source releases:

- `TOE_FULL_RESEARCH_STACK_RERUN_003.zip` — coordinated research-stack rerun, including HIA Experiment 028 v2, cosmological reproduction lab, OIP v2, IQGC Experiment 008, cosmic-recycler work and the prior universe baseline.
- `TOE_UNIVERSE_SIMULATION_v0.2.0_RERUN_002.zip` — source/configuration/data for the finite universe prototype and derivation audit.
- `TOE_RUN_005_INTEGRATED_FOUNDATION.zip` — parent-action challenge and Q5/HIA foundation materials.
- `TOE_RUN_007_REPRODUCIBLE.zip` — reproducible SU(5) QGC algebra audit.

The full-stack rerun reports 25/25 HIA registered vertices admitted, 6/6 handcrafted invalid vertices rejected, 5,000/5,000 adversarial mutations rejected, and 6/6 HIA tests passed. Those are kernel-admission/software results, not a complete Standard Model QFT derivation. The prior full-stack report explicitly marks GR, complete QFT, physical graviton-Q5 map, hydrogen/stellar evolution, relativistic black holes, calibrated galaxy formation, derived I-field/QGC coupling, and physical wormholes as incomplete.

## QGC mathematical framework carried forward

- `H_Q = C^5`; 24 traceless Hermitian SU(5) generators.
- 600 real parameters for a general single-register CPTP channel.
- 600 canonical Markovian generator coordinates under the stated 24-dimensional traceless basis convention.
- 624 traceless two-register Hamiltonian directions (24 + 24 + 576).
- 390,000 real parameters for a general two-register CPTP channel on dimension 25.
- QGC-OBS-001 through QGC-OBS-010 reconstruction protocol is preserved in the prior research-stack archive / earlier QGC research assets; it is an experimental specification, not evidence that physical QGC dynamics have been measured.

## Whole-universe architecture

WUEA-001 is included as a proposed foundational constraint: each physical event is an occurrence involving the complete universe; subsystem dynamics are projections of the global process; spacetime and measurement must be internal; event relations must be derived rather than prescribed.

The global successor relation is formalized as `S subset X_U x X_U`. Closure `S(Omega) subset X_U` is necessary but not sufficient for uniqueness. The new counterexamples show that deterministic, branching, and probabilistic models remain compatible with closure. A0/K3 as presently formalized do not choose among them.

## Eight-sector physics ledger

| Sector | Current status in this bundle |
|---|---|
| Standard Model QFT | HIA interaction registry/admission checks; not complete QFT/Fock-space evolution |
| General relativity | Not implemented in the fresh prototype; Newtonian softened gravity only |
| Q5/graviton | SU(5) algebra and a 5D SU(2) spin-2 rotation representation checked; physical massless graviton map open |
| Hydrogen/stellar evolution | Not implemented as coupled physical solvers; star tracers are subgrid proxies |
| Black holes | Sink/accretion tracer only; no relativistic BH dynamics in the prototype |
| Galaxy formation | No calibrated hydrodynamic/radiative/feedback observational pipeline |
| I-field/QGC coupling | Phenomenological/reduced ansatz; parent-action derivation open |
| Wormholes | No physical metric solution, source, backreaction or stability solver |

Other preserved diagnostics include OIP and cosmological-reproduction toy models, I-field/QGC reduced sweeps, hydrogenic and stellar reference calculations, black-hole reference formulae, galaxy-growth references, and wormhole energy-condition tests. These are not one closed, coupled TOE-generated physical universe.

## Reproduction

From this directory:

```bash
python -m unittest WUEA_006.tests.test_global_succession -v
cd universe_sim
python -m unittest tests test_derivation_audit -v
```

The original long baseline can be rerun with:

```bash
python run_universe.py --config config.json --out ../fresh_universe_run_004_repeat
```

## Epistemic classification

- **STANDARD / MATHEMATICAL:** finite-dimensional operator identities, state-space counterexamples, normalization checks.
- **SOFTWARE_VERIFIED:** tests explicitly listed in this report.
- **MODEL_ANSATZ:** Newtonian particle-tracer universe, OIP/I-field phenomenology, reproduction/retention proxies.
- **OPEN:** unique physical global succession law, probability rule, event ontology/time structure, physical composition law, emergent Lorentzian geometry, complete QFT/GR and the eight physical sectors.

No test pass is presented as evidence that the TOE is physically correct. Reality retains veto power.
