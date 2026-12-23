# AIONE I02 — Nora33400 / ErrorCat04 source fusion inventory

Status: PROPOSED — no upstream content was copied into the portfolio.

## Repository candidates observed (2026-12-23)

| Upstream | Confirmed from README | Suggested treatment |
|---|---|---|
| Nora33400/TileMindFS | SHA256 tiles, compression, bit-identical reconstruction, modular resource-aware dry-run planner, config.yaml | Review planner as optional capability adapter |
| ErrorCat04/TileMindFS | CDC/fixed tiles, dedup, compress, reconstruct, report, optimizer loop | Review CDC and restore contracts against portfolio TileMindFS |
| Nora33400/Omega-Forge | README title only | Do not merge before tree/source audit |
| ErrorCat04/Omega-Forge | README title only | Do not merge before tree/source audit |
| ErrorCat04/Fractal-Library- | Formulas, exercises, corrections | Documentation/reference candidate, not executable core by default |
| Nora33400/coherenta-core | Empty repository | No import candidate |
| Nora33400/ai-systems-infrastructure-portfolio | Existing AIONE/FractalOS/TileMindFS and TimeWarp code | Canonical integration target |

The GitHub repository search also returned 9 repositories under Nora33400 and 29 under ErrorCat04. Counts are search results, not verified complete ownership or a file-level inventory.

## Non-destructive deduplication rules

1. **Inventory first**: record origin URL, default branch, commit SHA, exact path, license, tests and dependencies.
2. **Byte-identical duplicates**: compare SHA-256 of source bytes; record aliases rather than copy twice.
3. **Semantically equivalent variants**: compare public API, edge cases, test behavior, provenance and performance; never assume matching filenames mean identical code.
4. **Complementary capabilities**: retain separate adapters and contract tests until integration is validated.
5. **Conflicting implementations**: quarantine for human review; preserve both upstream references.
6. **No automatic deletion, rewriting, force pushes or overwrite of upstream source**.

## Canonical boundaries

- AIONE Core: policy, approvals, orchestration, runtime state.
- FractalOS: simulation/branch representation and modeling.
- Time Core: logical ticks, append-only timeline, checkpoints, bounded replay.
- TileMindFS: chunking (CDC/fixed), content hashes, object storage, reconstruction and reference resolution.
- Planner: optional adapter, never granted automatic execution rights.

## Proposed acceptance gates

- P0: complete upstream code tree and license audit; verify commit SHAs.
- P1: unit tests for chunking, dedup, integrity, exact reconstruction, empty/binary/large files.
- P2: check tile manifest format compatibility and migration.
- P3: test rollback reference semantics without destructive write.
- P4: permissions and offline-only enforcement; explicit human approval for source writes.
- P5: benchmark CPU/RAM/disk and replay scalability on representative workloads.

Do not assert that any repositories are literally identical until their content hashes and provenance are compared.
