# Real State / Glitch Core I03

P0 — define observable state: I02 JSON result, schema, backend, shot count and digest.
P1 — read-only validation: basis labels, finite normalized probabilities and count totals.
P2 — optional deterministic replay using QuantumJob and execute from quantum_ctx_i02.
P3 — report status (consistent, inconsistent, reproduced) and explicit issue codes for AIONE review.

Example: `compare_replay(artifact, execute, QuantumJob)`.

No repair, deletion, automatic publication, network access, OS inspection, or physical QPU control. No claim that anomalies imply malware or physical effects. Digest validation is not authentication. A consistent result may still be fabricated; replay checks reproducibility under the supplied local simulator, not hardware truth. Unit tests cover the validator and a mock replay adapter; real I02 integration and CI remain separate acceptance gates. Untrusted artifacts should be size-limited before parsing. Existing code remains untouched.
