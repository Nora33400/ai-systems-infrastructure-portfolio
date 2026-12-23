# AIONE CTX Quantum Upgrade I02 — P0 → P3

**Status:** isolated implementation, requires CI review and acceptance. Base: Quantum Core I01 + Fractal Time Tile Core I02. Does not claim to control a physical QPU or physical time.

## P0 — Contract/context
- Input: immutable `QuantumJob(qubits, gates, shots, seed)`.
- CPU-only execution, local, no EXONET/Orange/USB integration.
- Validated gate set: H, X, Z, P, CX. Up to 12 qubits, 1024 gates, 100000 shots.
- Reject unsupported gates and malformed circuit instructions. Dependencies: Python standard library.

## P1 — Execution
- Run state-vector simulation through existing `QuantumCore`.
- Persist exact circuit probabilities and deterministic seeded counts in a JSON serializable artifact.
- Bell-state case included in tests.

## P2 — Integrity/TileMindFS
- Canonical JSON SHA-256 integrity digest; idempotent on-disk artifact persistence.
- Optional TileMindFS integration via `store_file(path)`.
- A digest detects accidental changes but does not authenticate authors or protect against an attacker rewriting data.

## P3 — Time Core + FractalOS
- Explicitly approved publication to the existing logical Time Core through `append("quantum", ...)`.
- Optional timeline checkpoint reference to the artifact.
- No destructive restoration, network connection or arbitrary code execution.
- Publication is **not atomic across adapters**. Retry/reconciliation required after partial failure.
- Approval boolean is a caller-provided assertion, **not secure identity verification**.

## How to verify

```bash
python -m unittest discover -s tests -p "test_quantum_core_i01.py"
python -m unittest discover -s tests -p "test_quantum_ctx_i02.py"
```

## Next production gates
- Verify CI and imports against the monorepo.
- Replace approval flag with authenticated authorization and audit trail.
- Add atomic checkpoints, concurrency locks and artifact quota.
- Benchmark memory/duration for 2–12 qubits.
- Optional Qiskit backend behind a separately reviewed interface; real QPU use requires explicit credentials and consent.

**No merging or main-branch changes as part of this proposal.**
