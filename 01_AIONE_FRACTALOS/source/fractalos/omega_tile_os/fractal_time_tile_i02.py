"""AIONE I02: local, deterministic Fractal/Time/Tile coordination.

Logical time only: no physical time modification. Writes are append-only;
permission escalation and destructive restore are deliberately absent.
"""
from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path
from typing import Any


def canonical(value: Any) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


@dataclass(frozen=True)
class Transition:
    tick: int
    branch: str
    parent_hash: str
    payload_hash: str
    event_hash: str
    checkpoint_manifest: str | None


class FractalTimeTileCore:
    """Append-only event chain with optional TileMindFS checkpoint references."""

    def __init__(self, workspace: Path, tile_store: Any = None):
        self.workspace = Path(workspace)
        self.ledger = self.workspace / "fractal_i02" / "events.jsonl"
        self.tile_store = tile_store
        self.ledger.parent.mkdir(parents=True, exist_ok=True)

    def history(self) -> list[dict]:
        if not self.ledger.exists():
            return []
        rows = [json.loads(line) for line in self.ledger.read_text(encoding="utf-8").splitlines() if line.strip()]
        parent = "GENESIS"
        for index, row in enumerate(rows, start=1):
            if row["tick"] != index or row["parent_hash"] != parent:
                raise ValueError("Broken logical timeline")
            signature = row["event_hash"]
            if sha256(canonical({k: v for k, v in row.items() if k != "event_hash"})).hexdigest() != signature:
                raise ValueError("Event integrity failure")
            parent = signature
        return rows

    def append(self, branch: str, payload: dict, *, approved: bool = False,
               checkpoint_file: Path | None = None) -> Transition:
        if not approved:
            raise PermissionError("Human approval required for timeline mutation")
        if not branch or any(c not in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_" for c in branch):
            raise ValueError("Invalid branch")
        history = self.history()
        checkpoint_manifest = None
        if checkpoint_file is not None:
            if self.tile_store is None:
                raise ValueError("TileMindFS adapter required for checkpoint")
            checkpoint_manifest = self.tile_store.store_file(Path(checkpoint_file))["manifest_id"]
        row = {
            "tick": len(history) + 1,
            "branch": branch,
            "parent_hash": history[-1]["event_hash"] if history else "GENESIS",
            "payload_hash": sha256(canonical(payload)).hexdigest(),
            "checkpoint_manifest": checkpoint_manifest,
        }
        row["event_hash"] = sha256(canonical(row)).hexdigest()
        with self.ledger.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(row, sort_keys=True) + "\n")
        return Transition(**row)

    def replay(self, branch: str | None = None) -> list[dict]:
        events = self.history()
        return [event for event in events if branch is None or event["branch"] == branch]
