"""Run from repository root with unittest discovery."""
import sys
import tempfile
import types
import unittest
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / "01_AIONE_FRACTALOS/source/fractalos/omega_tile_os"
# Isolate these real source modules from unrelated optional package bootstrapping.
name = "aione_verified_i04_tests_pkg"
package = types.ModuleType(name)
package.__path__ = [str(BASE)]
sys.modules[name] = package
from aione_verified_i04_tests_pkg.verified_pipeline_i04 import preview, commit_verified
from aione_verified_i04_tests_pkg.quantum_ctx_i02 import QuantumJob
from aione_verified_i04_tests_pkg.fractal_time_tile_i02 import FractalTimeTileCore


class VerifiedPipelineTests(unittest.TestCase):
    def setUp(self):
        self.job = QuantumJob(2, (("H", 0), ("CX", 0, 1)), 100, 19)

    def test_preview_reproducible(self):
        a = preview(self.job)
        self.assertEqual(a, preview(self.job))
        self.assertEqual(a["verification"]["status"], "reproduced")

    def test_denial_creates_no_workspace(self):
        with tempfile.TemporaryDirectory() as d:
            workspace = Path(d) / "new"
            with self.assertRaises(PermissionError):
                commit_verified(self.job, workspace)
            self.assertFalse(workspace.exists())

    def test_end_to_end(self):
        with tempfile.TemporaryDirectory() as d:
            workspace = Path(d)
            result = commit_verified(self.job, workspace, approved=True)
            self.assertEqual(result["logical_tick"], 1)
            self.assertEqual(Path(result["artifact_path"]).read_bytes(),
                             Path(result["reconstructed_path"]).read_bytes())
            history = FractalTimeTileCore(workspace).replay("quantum")
            self.assertEqual(len(history), 1)
            self.assertEqual(history[0]["event_hash"], result["event_hash"])

    def test_two_events(self):
        with tempfile.TemporaryDirectory() as d:
            workspace = Path(d)
            a = commit_verified(self.job, workspace, approved=True)
            b = commit_verified(self.job, workspace, approved=True)
            self.assertEqual((a["logical_tick"], b["logical_tick"]), (1, 2))
            self.assertEqual(a["artifact_sha256"], b["artifact_sha256"])
            self.assertEqual(len(FractalTimeTileCore(workspace).history()), 2)


if __name__ == "__main__":
    unittest.main()
