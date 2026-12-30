# TOE Universe Simulation — v0.1.0

A reproducible, executable 3-D multiscale research prototype assembled from the user's current TOE/HIA/PIA/OIP/QGC research assets. It is **not** a complete simulation of the physical universe, a derivation of the TOE, or a GR-validated cosmological solver. The purpose of this first integrated release is to make the finite realization explicit, executable, measurable, and falsifiable.

## Run

```bash
python -m pip install -r requirements.txt
python run_universe.py --config config.json --out results
python run_universe.py --config config.json --out results-live --live
python -m unittest tests -v
```

The default run advances the finite 3-D particle/subgrid model to 33.8 Gyr and writes CSV snapshots, diagnostics, and a JSON summary. `--live` opens a 3-D matplotlib display. Runtime scales approximately as O(N²) because gravity and density estimation use direct pairwise calculations; reduce `n_gas` and `n_stars_initial` for a quick smoke test.

## What is integrated

- PIA field/species atlas and HIA interaction registry copied from Experiment 028 v2.0.
- Exact five-level Hermitian algebra: 24 traceless SU(5) generators, normalization, and quadratic Casimir audit.
- A Q5 density-matrix unitary subsystem, explicitly separate from the spacetime force law.
- A 3-D periodic softened Newtonian N-body sector with a cosmological-constant acceleration term and an analytic flat matter+Lambda reference scale factor.
- Gas/star/black-hole tracer populations; declared density-threshold star-formation, supernova-feedback, and BH-accretion subgrid proxies.
- Separate phenomenological I-field and OIP lattice modules, not coupled to gravity until a covariant coupling is derived.
- Omega exact-symmetry/perturbation diagnostics carried forward as a separate research subsystem.
- Prior OIP v2.0, cosmic-recycler and cosmological-reproduction datasets preserved in `prior_work/`.

## Critical physical boundaries

1. **Not full QFT:** the package does not solve the Standard Model's interacting quantum fields or a complete Fock-space evolution. PIA/HIA registry assets are preserved as an admission/typing layer, not falsely presented as a complete executable QFT.
2. **Not GR:** the gravity engine is Newtonian with softening and a Lambda term. It does not solve Einstein's equations, gravitational waves, relativistic horizons, or a graviton field. GR recovery is a required future validation gate.
3. **Q5 distinction:** the 24 matrices are a basis of traceless Hermitian operators on C^5. They are not 24 propagating fields; the Q5 register is not identified with five helicities of a massless graviton (which has two in 3+1D).
4. **I-field/OIP:** these are explicit phenomenological lattice ODEs with declared coefficients. Their coupling to the metric, matter, and one another is not claimed to be derived from the TOE.
5. **Black holes/wormholes:** BHs are sink/accretion tracers only. Wormhole driver remains disabled; no wormhole metric or traversable solution is implemented.
6. **33.8 Gyr:** this is a requested integration horizon, not an established prediction. The analytic reference scale factor is a flat matter+Lambda background extrapolation; no future fate claim follows from it.
7. **Conservation:** mass is audited; momentum/energy are not expected to be exactly conserved in the current periodic, expanding, feedback-driven subgrid model. Diagnostics report rather than conceal this limitation.

## Reproducibility and provenance

`manifest.json` declares model scope and epistemic status. `config.json` fixes initial conditions and parameters. The seed is 1701. `data/` contains the field atlas and vertex registry from the HIA physical interaction-kernel experiment. `prior_work/` preserves selected source archives and results without modifying their originals. SHA-256 hashes are in `SHA256SUMS.txt`.

## Roadmap / validation gates

- Replace Newtonian+Lambda gravity with a controlled weak-field GR benchmark and then a validated relativistic solver.
- Derive or reject a covariant I-field/Q5 interaction and compute its dimensions, stability, and backreaction.
- Implement gauge-constrained field modes, CAR/CCR, renormalized interactions, and regulator/convergence studies before claiming a particle/field universe.
- Add radiation transport, cooling/chemistry, stellar evolution, supernova remnant energetics, black-hole relativistic dynamics, and galaxy observables.
- Define Omega-sector and OIP operational variables and test parameter identifiability rather than fitting by desired outcome.
- Add resolution, timestep, volume, and seed ensembles; publish independent benchmark comparisons.

## Epistemic labels

`STANDARD` = established mathematics/physics under stated conventions; `DERIVED` = follows from explicit equations; `MODEL_ANSATZ` = chosen closure; `SOFTWARE_VERIFIED` = tests pass; `CONJECTURE` = unverified physical identification; `OPEN` = not implemented or not derived. A software pass is not evidence that the TOE describes nature.

## v0.2.0 derivation-integrated rerun

Run `python derivation_audit.py` and `python -m unittest tests test_derivation_audit -v`. The new audit constructs a 5D SU(2) spin-2 rotation representation and checks its commutators and Casimir. This is an algebraic representation result only; the massless graviton mapping remains unproven. See `RERUN_002.md` and `../rerun_v0_2/derivation_audit.json` in the release archive. The 33.8 Gyr baseline remains the same approximate Newtonian/tracer model; none of the eight requested full physics solvers is claimed to be implemented.
