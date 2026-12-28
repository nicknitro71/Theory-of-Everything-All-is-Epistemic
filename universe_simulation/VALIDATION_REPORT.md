# Validation report — v0.1.0

## Executed baseline
- Seed: 1701
- Periodic volume: 12 Mpc cube
- Initial tracers: 180 gas, 40 stars, 1 black-hole seed
- Initial epoch: z = 8
- Cosmic-time endpoint: 33.8 Gyr
- Nominal timestep: 0.02 Gyr, shortened final step
- Steps: 1,659; diagnostic samples: 68

## Results
- Final cosmic time: 33.8 Gyr
- Star-formation tracer conversions: 120
- Tracked mass: 4.0001e10 Msun initially and finally
- Relative tracked-mass bookkeeping drift: 0
- Q5 generator count: 24
- Maximum generator Gram-matrix error: 1.11e-16
- Q5 quadratic Casimir error: 0
- Final Q5 density trace: approximately 1
- Final Q5 purity: approximately 0.2
- Unit tests: 6 passed

## Interpretation
These are implementation and internal-consistency results for the declared finite model only. Zero mass drift is a bookkeeping check, not proof of full energy-momentum conservation. The gravity sector is not GR. Star, supernova and black-hole components are subgrid tracer proxies. The I-field and OIP are phenomenological lattice systems. No wormhole driver was enabled. The 33.8 Gyr endpoint is a requested numerical horizon, not a prediction about the actual future of the universe.

## Rerun 002 — v0.2.0

The exact baseline was rerun to 33.8 Gyr (1,659 steps, 68 samples). Nine tests passed. A 5D SU(2) spin-2 rotation representation passed commutator and Casimir checks with maximum residual below 9e-16; this is not a massless graviton mapping. The other requested full-physics sectors remain unimplemented or unresolved. See `RERUN_002.md` and `rerun_v0_2/derivation_audit.json`.
