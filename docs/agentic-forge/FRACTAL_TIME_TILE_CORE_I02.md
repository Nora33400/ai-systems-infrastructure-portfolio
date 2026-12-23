# AIONE Fractal / Time / Tile Core — I02

This opt-in prototype adds a deterministic **logical** event clock to AIONE, with a SHA-256 chain, named experiment branches, and optional TileMindFS checkpoint references. It does **not** implement physical time distortion.

## Files
- `fractal_time_tile_i02.py`: coordination layer (Python standard library).
- `tests/test_fractal_time_tile_i02.py`: approval, replay, branch validation, tamper detection.

## Usage
```python
from pathlib import Path
from fractalos.omega_tile_os.fractal_time_tile_i02 import FractalTimeTileCore
core = FractalTimeTileCore(Path("./workspace"))
event = core.append("main", {"operation": "simulation", "result": "ok"}, approved=True)
print(event.tick, core.replay("main"))
```

For checkpoint storage, inject the existing `TileMindFS(workspace)` object into `FractalTimeTileCore(workspace, tile_store=...)` and pass `checkpoint_file=Path(...)` when appending.

## Constraints and next acceptance gates
- Human approval is required per mutation. The `approved` flag is a **prototype-only caller assertion**, not authentication or an authorization system.
- Local filesystem only. No network, external MCP, self-escalation or destructive rollback.
- Hash chain detects accidental tampering but is **not cryptographically authenticated**; an attacker with write access can rewrite the chain.
- No concurrent writer locking or transaction guarantee yet; single-writer use only.
- Future production work: authenticated gate, crash-safe transaction/checkpoint consistency, locking, bounded replay, and automated integrity tests in CI.
- Existing TileMindFS and TimeWarp implementations are unchanged.
