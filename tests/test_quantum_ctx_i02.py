"""Quantum context acceptance: python -m unittest discover -s tests -p test_quantum_ctx_i02.py"""
import importlib.util
import pathlib
import sys
import tempfile
import types
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
BASE = ROOT / "01_AIONE_FRACTALOS/source/fractalos/omega_tile_os"
PKG = "aione_quantum_test_pkg"
sys.modules.setdefault(PKG, types.ModuleType(PKG))
sys.modules[PKG].__path__ = [str(BASE)]
def load(name):
    spec = importlib.util.spec_from_file_location(PKG + "." + name, BASE / (name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod
load("quantum_core_i01")
ctx = load("quantum_ctx_i02")

class Acceptance(unittest.TestCase):
    def setUp(self):
        self.job = ctx.QuantumJob(2, (("H", 0), ("CX", 0, 1)), 100, 19)

    def test_p0_contract_and_gate_budget(self):
        with self.assertRaises(ValueError):
            ctx.execute(ctx.QuantumJob(1, (("INVALID", 0),)))
        with self.assertRaises(ValueError):
            ctx.execute(ctx.QuantumJob(1, tuple(("H",0) for _ in range(1025))))

    def test_p1_deterministic_bell(self):
        a, b = ctx.execute(self.job), ctx.execute(self.job)
        self.assertEqual(a, b)
        self.assertAlmostEqual(a["result"]["probabilities"]["00"], .5)
        self.assertAlmostEqual(a["result"]["probabilities"]["11"], .5)

    def test_p2_integrity_persistence(self):
        with tempfile.TemporaryDirectory() as d:
            artifact = ctx.execute(self.job)
            self.assertTrue(ctx.verify_artifact(artifact))
            a = ctx.persist_artifact(artifact, pathlib.Path(d))
            b = ctx.persist_artifact(artifact, pathlib.Path(d))
            self.assertEqual(a, b)
            artifact["result"]["shots"] = 999
            self.assertFalse(ctx.verify_artifact(artifact))

    def test_p3_approval_gate(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(PermissionError):
                ctx.publish_to_context(ctx.execute(self.job), pathlib.Path(d))
            result = ctx.publish_to_context(ctx.execute(self.job), pathlib.Path(d), approved=True)
            self.assertTrue(pathlib.Path(result["artifact"]).exists())

if __name__ == "__main__":
    unittest.main()
