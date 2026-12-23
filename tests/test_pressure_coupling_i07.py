import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "01_AIONE_FRACTALOS/source/fractalos/omega_tile_os"))
from pressure_coupling_i07 import evaluate, compression_pressure

class PressureTests(unittest.TestCase):
    def test_coupling(self):
        s = evaluate(.8, .5)
        self.assertAlmostEqual(s.pressure, .3)
        self.assertAlmostEqual(s.headroom, .7)
        self.assertEqual(s.depth_limit, 3)
    def test_clamp(self):
        self.assertEqual(evaluate(.1, .9).pressure, 0)
    def test_threshold(self):
        s = evaluate(.95, .05)
        self.assertTrue(s.glitch)
        self.assertEqual(s.depth_limit, 0)
        self.assertEqual(compression_pressure(s), 1)
    def test_hysteresis(self):
        self.assertFalse(evaluate(.78, 0).glitch)
        self.assertTrue(evaluate(.78, 0, previous_glitch=True).glitch)
        self.assertFalse(evaluate(.7, 0, previous_glitch=True).glitch)
    def test_invalid(self):
        for value in (float('nan'), -1, 2, True):
            with self.assertRaises(ValueError):
                evaluate(value, 0)
        with self.assertRaises(ValueError):
            evaluate(.5, 0, cmin=.9, hysteresis=.2)
