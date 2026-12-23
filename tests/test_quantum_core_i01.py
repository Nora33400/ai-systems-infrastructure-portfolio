"""Isolated test: python -m unittest discover -s tests -p test_quantum_core_i01.py"""
import importlib.util
from pathlib import Path
import sys
import unittest

PATH = Path(__file__).resolve().parents[1] / "01_AIONE_FRACTALOS/source/fractalos/omega_tile_os/quantum_core_i01.py"
spec = importlib.util.spec_from_file_location("quantum_core_i01", PATH)
module = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = module
spec.loader.exec_module(module)
QuantumCore = module.QuantumCore

class QuantumCoreTests(unittest.TestCase):
    def test_bell(self):
        circuit = QuantumCore(2).h(0).cx(0, 1)
        p = circuit.probabilities()
        self.assertAlmostEqual(p["00"], .5)
        self.assertAlmostEqual(p["11"], .5)
        self.assertAlmostEqual(p["01"], 0)
        self.assertEqual(circuit.sample(200, 42), circuit.sample(200, 42))

    def test_x_z(self):
        self.assertAlmostEqual(QuantumCore(1).x(0).z(0).probabilities()["1"], 1)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError): QuantumCore(13)
        with self.assertRaises(ValueError): QuantumCore(1).cx(0,0)
        with self.assertRaises(ValueError): QuantumCore(1).h(2)
        with self.assertRaises(ValueError): QuantumCore(1).sample(0)

    def test_manifest(self):
        c = QuantumCore(2).h(0).cx(0,1)
        self.assertEqual(c.manifest()["sha256"], c.manifest()["sha256"])

if __name__ == "__main__":
    unittest.main()
