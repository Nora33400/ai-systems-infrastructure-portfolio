# AIONE I07 — Pressure Coupling

P0 — normalized software load and relief, each in [0,1]. These are not physical energy quantities.
P1 — pressure=max(0,load-relief), headroom=1-pressure.
P2 — signal inadequate headroom when headroom<Cmin, clear the signal at Cmin+hysteresis; the caller must carry the previous flag.
P3 — map the signal to the I06 compression pressure input, limiting subdivision to zero on saturation.

Example: evaluate(.8,.5) returns pressure approximately .3, headroom .7 and depth limit 3. Call I06 compress(raw, compression_pressure(state)) to use the mapping. This is a manual adapter, not yet integrated into the production store.

Five unit tests passed in an isolated local run of the same model and test assertions. Repository import path adapted; GitHub CI not verified. No automatic telemetry, energy generation, hardware control, or physical glitch. Inputs must use the same normalized resource basis; defaults are illustrative. No runtime resource guarantee. The model uses floating-point arithmetic; threshold comparisons may be sensitive to rounding.

Run: python -m unittest discover -s tests -p "test_pressure_coupling_i07.py"
