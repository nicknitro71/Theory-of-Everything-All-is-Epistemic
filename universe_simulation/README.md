# TOE Universe Simulation — v0.1.0

This is the first reproducible integrated 3-D universe research prototype assembled from the current TOE / PIA / HIA / QGC / I-field / OIP work.

**Scientific status:** executable finite research prototype, not a complete physical TOE simulation and not a GR-validated cosmological solver.

## Scope
- 3-D periodic softened Newtonian N-body gravity plus a cosmological-constant acceleration term.
- Flat matter + Lambda analytic reference scale factor through a requested 33.8 Gyr cosmic-time endpoint.
- Gas, star and black-hole tracer populations with explicit subgrid star-formation, feedback and BH-accretion proxies.
- Exact five-level Hermitian operator algebra: 24 traceless SU(5) generators and quadratic Casimir audit.
- Separate Q5 density-matrix unitary subsystem.
- Separate phenomenological I-field and OIP lattice systems.
- Explicit disabled speculative wormhole driver.
- Reproducible configuration, diagnostic outputs and tests.

## Run
```bash
python -m pip install -r requirements.txt
python run_universe.py --config config.json --out results
python run_universe.py --config config.json --out results-live --live
python -m unittest tests -v
```

## Non-negotiable limitations
The 24 generators are an operator basis, not 24 propagating fields. The five-level Q5 register is not identified with the two radiative helicities of a massless spin-2 field in 3+1D. The gravity engine is Newtonian, not GR. Black holes are sink tracers, not relativistic horizons. The I-field and OIP dynamics are phenomenological and not yet derived as covariant couplings. The bounded HIA vertex registry is not a complete Standard Model interaction generator. No traversable wormhole solution is implemented. Passing software tests is not empirical validation.

See `manifest.json` and `VALIDATION_REPORT.md` for the frozen finite-realization contract and baseline results. The complete release package, including preserved prior experiment archives and datasets, is distributed as `TOE_UNIVERSE_SIMULATION_v0.1.0.zip` in the accompanying ChatGPT deliverable.


## v0.2.0 derivation-integrated rerun

See `RERUN_002.md` and `rerun_v0_2/derivation_audit.json`. The new tests establish a 5D SU(2) spin-2 rotation representation only; they do not establish the massless graviton map. The original approximate Newtonian/tracer baseline was rerun to 33.8 Gyr; none of the eight requested full physics solvers is claimed to be implemented.
