import hashlib
import importlib.util
import json
from pathlib import Path
import unittest

PATH = Path(__file__).resolve().parents[1] / "01_AIONE_FRACTALOS/source/fractalos/omega_tile_os/real_state_glitch_i03.py"
spec = importlib.util.spec_from_file_location("real_state_glitch_i03", PATH)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def artifact(**overrides):
    r = {"schema": mod.SCHEMA, "backend": "offline-statevector",
         "qubits": 1, "shots": 10, "seed": 0, "gates": [],
         "probabilities": {"0": 1, "1": 0}, "counts": {"0": 10}}
    r.update(overrides)
    b = json.dumps(r, sort_keys=True, ensure_ascii=False,
                   separators=(",", ":"), allow_nan=False).encode()
    return {"result": r, "sha256": hashlib.sha256(b).hexdigest()}


class GlitchTests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(mod.inspect_artifact(artifact())["status"], "consistent")

    def test_digest(self):
        a = artifact()
        a["result"]["seed"] = 1
        self.assertIn("digest_mismatch", mod.inspect_artifact(a)["issues"])

    def test_semantics_even_with_valid_hash(self):
        a = artifact(probabilities={"0": .4, "1": .4}, counts={"0": 9})
        self.assertEqual(set(mod.inspect_artifact(a)["issues"]),
                         {"probability_normalization", "shot_count_mismatch"})

    def test_bad_input(self):
        self.assertEqual(mod.inspect_artifact(None)["status"], "inconsistent")
        self.assertIn("qubit_limit", mod.inspect_artifact(artifact(qubits=50))["issues"])

    def test_replay_adapter(self):
        a = artifact()
        factory = lambda *args: args
        self.assertEqual(mod.compare_replay(a, lambda job: a, factory)["status"], "reproduced")
        self.assertIn("replay_mismatch", mod.compare_replay(a, lambda job: artifact(seed=2), factory)["issues"])
