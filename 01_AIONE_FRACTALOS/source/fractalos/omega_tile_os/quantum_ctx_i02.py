"""AIONE context upgrade I02: offline quantum jobs with immutable local artifacts.

P0 context contract; P1 deterministic execution; P2 integrity verification;
P3 optional bridge to logical Time Core and TileMindFS. No physical QPU.
"""
from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path
from typing import Any

from .quantum_core_i01 import QuantumCore


def canonical(obj: object) -> bytes:
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode("utf-8")


@dataclass(frozen=True)
class QuantumJob:
    qubits: int
    gates: tuple[tuple, ...]
    shots: int = 1024
    seed: int = 0


def _validate_job(job: QuantumJob) -> None:
    if type(job.shots) is not int or not 1 <= job.shots <= 100000:
        raise ValueError("shots must be 1..100000")
    if type(job.seed) is not int:
        raise ValueError("seed must be an integer")
    if len(job.gates) > 1024:
        raise ValueError("gate budget exceeded")


def execute(job: QuantumJob) -> dict:
    """Pure local execution. No external network or machine-state access."""
    _validate_job(job)
    engine = QuantumCore(job.qubits)
    for gate in job.gates:
        if not isinstance(gate, (tuple, list)) or not gate:
            raise ValueError("invalid gate")
        op, *args = gate
        if op in ("H", "X", "Z") and len(args) == 1:
            getattr(engine, op.lower())(*args)
        elif op == "P" and len(args) == 2:
            engine.phase(*args)
        elif op == "CX" and len(args) == 2:
            engine.cx(*args)
        else:
            raise ValueError("unsupported gate or arguments")
    manifest = engine.manifest()
    result = {
        "schema": "aione.quantum.ctx.i02",
        "backend": "offline-statevector",
        "qubits": job.qubits,
        "shots": job.shots,
        "seed": job.seed,
        "gates": [list(g) for g in job.gates],
        "probabilities": manifest["probabilities"],
        "counts": engine.sample(job.shots, job.seed),
        "circuit_sha256": manifest["sha256"],
    }
    return {"result": result, "sha256": sha256(canonical(result)).hexdigest()}


def verify_artifact(artifact: dict) -> bool:
    """Verify content digest, not author authentication or hardware truth."""
    try:
        return sha256(canonical(artifact["result"])).hexdigest() == artifact["sha256"]
    except (KeyError, TypeError, ValueError):
        return False


def persist_artifact(artifact: dict, directory: Path) -> Path:
    """Idempotent local JSON write; rejects conflicting content."""
    if not verify_artifact(artifact):
        raise ValueError("invalid artifact integrity")
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / (artifact["sha256"] + ".json")
    payload = canonical(artifact)
    if target.exists():
        if target.read_bytes() != payload:
            raise ValueError("existing artifact conflicts with digest")
    else:
        with target.open("xb") as file:
            file.write(payload)
    return target


def publish_to_context(
    artifact: dict,
    directory: Path,
    *,
    approved: bool = False,
    timeline: Any = None,
    tile_store: Any = None,
) -> dict:
    """Explicit opt-in export. Caller approval flag is not an auth system.

    Local artifact is persisted first. Optional adapters may then reference it.
    This is not a cross-adapter transaction: partial publication must be retried.
    """
    if not approved:
        raise PermissionError("explicit approval required for context publication")
    path = persist_artifact(artifact, directory)
    response = {"artifact": str(path), "sha256": artifact["sha256"]}
    if tile_store is not None:
        response["tile_manifest"] = tile_store.store_file(path)["manifest_id"]
    if timeline is not None:
        event = timeline.append("quantum", {"result_sha256": artifact["sha256"]},
                                approved=True, checkpoint_file=path if
                                getattr(timeline, "tile_store", None) is not None else None)
        response["logical_tick"] = event.tick
        response["event_hash"] = event.event_hash
    return response
