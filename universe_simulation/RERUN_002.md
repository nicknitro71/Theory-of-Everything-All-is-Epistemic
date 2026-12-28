# Derivation-integrated rerun 002 — v0.2.0

The exact v0.1.0 configuration was rerun: seed 1701, 180 gas tracers, 40 initial stellar tracers, one BH tracer, 12 Mpc periodic cube, z=8 initial epoch, 0.02 Gyr nominal step, and 33.8 Gyr endpoint.

## Results
- 1,659 integration steps; 68 diagnostic samples.
- 120 gas-to-star tracer conversions.
- Black-hole tracer accreted 0 Msun.
- Tracked mass: 4.0001e10 Msun initially and finally; bookkeeping drift 0.
- 24 SU(5) generators; Gram residual 1.11e-16; Casimir residual 0.
- Q5 trace 0.9999999999982481; purity 0.19999999999929924.
- Nine tests passed: six original tests and three derivation-audit tests.

## New Q5 representation test
Constructed the irreducible SU(2) spin-2 representation on C^5. All three angular momentum commutators and the Casimir J^2=6I passed with residual below 9e-16. This establishes that the five-dimensional space can carry a spin-2 rotation representation. It does **not** establish a massless graviton mapping, Lorentz-covariant field, massless little-group representation, gauge constraints, or physical intertwiner.

## Eight-sector result
1. Standard Model QFT — not implemented.
2. GR-consistent gravity — not implemented; engine remains softened Newtonian.
3. Graviton/Q5 — SU(2) algebra embedding passed; physical map unresolved.
4. Hydrogen chemistry/stellar evolution — not implemented; star formation remains a threshold/efficiency proxy.
5. Relativistic black holes — not implemented; BH accretion was zero.
6. Emergent galaxy morphology/observational validation — not implemented.
7. I-field/OIP gravity coupling — unresolved; separate phenomenological fields only; coupling coefficient not derived.
8. Physical wormholes — not implemented; driver remains disabled.

The 33.8 Gyr endpoint is a configured integration horizon, not a TOE prediction. Zero tracked-mass drift is bookkeeping, not full stress-energy conservation. The run is a reproducible approximate baseline, not a full TOE universe.
