# AIONE Quantum Core — I01

An isolated CPU state-vector simulator (Python stdlib) for up to 12 qubits. Supports X, Z, H, phase, CX, exact theoretical basis probabilities, seeded shot sampling, and SHA-256 manifests.

## Integration
`QuantumCore(2).h(0).cx(0,1)` yields Bell-state probabilities 00≈0.5 and 11≈0.5.

- **AIONE Core**: invoke only as an explicitly approved local simulation job.
- **Time Core I02**: record the `manifest()` digest as a logical-timeline event, not as physical time change.
- **TileMindFS**: optionally store serialized circuit outputs as durable data via the existing store_file adapter.
- **EXONET**: not required, and no network calls occur.
- **QPU**: no physical QPU connection or acceleration is present. A real hardware adapter requires independent authentication, quotas, noise models, backend selection, and user approval.

## Limits
State-vector memory scales as O(2^n); single-host CPU implementation; no noise, quantum error correction, hardware execution, or parallel GPU execution. Do not equate simulator outputs with real-hardware experiments.
