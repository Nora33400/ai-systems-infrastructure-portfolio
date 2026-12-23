# AIONE I04 — Verified pipeline

P0: deterministic offline preview using QuantumJob.
P1: reproduce the circuit through Glitch Core before any write.
P2: persist artifact and verify byte-identical TileMindFS reconstruction.
P3: append logical timeline event referencing the manifest by a hashed payload.

Run:
```bash
python -m unittest discover -s tests -p "test_verified_pipeline_i04.py"
```

This suite imports the real source modules (not mocked storage) with an isolated package namespace. Standard package startup and whole-repository CI remain separate gates. The development environment could not clone GitHub directly; tests are supplied but execution is not yet confirmed.

Limitations: single writer only; no atomic multi-component transaction, real authorization, physical QPU, remote networking or physical time manipulation. The logical ledger retains only a payload hash in its existing schema; recovering the manifest reference from the ledger alone is not implemented. Repeated commits deliberately append new events. A failed operation may leave an unreferenced artifact or manifest. No automatic cleanup or deletion.
