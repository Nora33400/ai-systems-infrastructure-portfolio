"""I04: integrate existing local quantum, verification, timeline and tile modules."""
from pathlib import Path
from .quantum_ctx_i02 import QuantumJob, execute, persist_artifact
from .real_state_glitch_i03 import compare_replay
from .fractal_time_tile_i02 import FractalTimeTileCore
from .tilemindfs.store import TileMindFS


def preview(job: QuantumJob) -> dict:
    """Pure CPU simulation and independent repeat execution; no workspace writes."""
    artifact = execute(job)
    report = compare_replay(artifact, execute, QuantumJob)
    return {"artifact": artifact, "verification": report}


def commit_verified(job: QuantumJob, workspace: Path, *, approved: bool = False) -> dict:
    """Store a verified simulation and record a logical event.

    Single writer only. Approval is a caller assertion, not authentication.
    File, tile and timeline operations are not a single atomic transaction.
    """
    if approved is not True:
        raise PermissionError("Explicit approval required")
    result = preview(job)
    if result["verification"]["status"] != "reproduced":
        raise ValueError("Simulation did not reproduce")
    artifact = result["artifact"]
    workspace = Path(workspace)
    path = persist_artifact(artifact, workspace / "quantum_i04" / "artifacts")
    store = TileMindFS(workspace)
    manifest = store.store_file(path)
    check_path = workspace / "quantum_i04" / "verified" / (manifest["manifest_id"] + ".json")
    check = store.reconstruct(manifest["manifest_id"], check_path)
    if not check["verified"] or check_path.read_bytes() != path.read_bytes():
        raise ValueError("TileMindFS reconstruction differs")
    # The checkpoint is referenced in the event payload; avoid storing it twice.
    timeline = FractalTimeTileCore(workspace)
    event = timeline.append("quantum", {"artifact_sha256": artifact["sha256"],
                           "tile_manifest": manifest["manifest_id"]}, approved=True)
    return {
        "status": "locally_reproduced_and_reconstructed",
        "artifact_sha256": artifact["sha256"],
        "tile_manifest": manifest["manifest_id"],
        "logical_tick": event.tick,
        "event_hash": event.event_hash,
        "artifact_path": str(path),
        "reconstructed_path": str(check_path),
    }
