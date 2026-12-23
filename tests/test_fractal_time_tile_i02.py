"""Run from repository root: python -m unittest discover -s tests -p 'test_fractal_time_tile_i02.py'."""
import importlib.util
from pathlib import Path
import tempfile
import unittest

MODULE = Path(__file__).resolve().parents[1] / "01_AIONE_FRACTALOS/source/fractalos/omega_tile_os/fractal_time_tile_i02.py"
spec = importlib.util.spec_from_file_location("fractal_time_tile_i02", MODULE)
mod = importlib.util.module_from_spec(spec)
import sys
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)


class FractalTimeTileI02Tests(unittest.TestCase):
    def test_append_replay_and_integrity(self):
        with tempfile.TemporaryDirectory() as root:
            core = mod.FractalTimeTileCore(Path(root))
            with self.assertRaises(PermissionError):
                core.append("main", {"step": 0})
            a = core.append("main", {"step": 1}, approved=True)
            b = core.append("experiment", {"step": 2}, approved=True)
            self.assertEqual((a.tick, b.tick), (1, 2))
            self.assertEqual(len(core.replay("main")), 1)
            self.assertEqual(len(core.history()), 2)
            content = core.ledger.read_text()
            core.ledger.write_text(content.replace('"tick": 1', '"tick": 9', 1))
            with self.assertRaises(ValueError):
                core.history()

    def test_branch_validation(self):
        with tempfile.TemporaryDirectory() as root:
            core = mod.FractalTimeTileCore(Path(root))
            with self.assertRaises(ValueError):
                core.append("../bad", {}, approved=True)


if __name__ == "__main__":
    unittest.main()
