import random
import unittest
import sys
import types
from pathlib import Path
BASE = Path(__file__).resolve().parents[1] / "01_AIONE_FRACTALOS/source/fractalos/omega_tile_os"
pkg = types.ModuleType("aione_i06_test_pkg")
pkg.__path__ = [str(BASE)]
sys.modules[pkg.__name__] = pkg
from aione_i06_test_pkg.fractal_compression_i06 import compress, decompress, ROOT

class FractalCompressionTests(unittest.TestCase):
    def test_roundtrip(self):
        for raw in (b'', b'a'*65536, random.Random(42).randbytes(65536), b'a'*32768 + random.Random(42).randbytes(32768)):
            for pressure in (0, .5, 1):
                blob, _ = compress(raw, pressure)
                self.assertEqual(decompress(blob), raw)

    def test_budget_and_size(self):
        raw = random.Random(42).randbytes(65536)
        a, low = compress(raw, 0)
        b, high = compress(raw, 1)
        self.assertLessEqual(len(a), len(b))
        self.assertLessEqual(low['attempts'], 31)
        self.assertEqual(high['attempts'], 1)

    def test_corruption(self):
        blob, _ = compress(b'abc'*2000)
        with self.assertRaises(ValueError):
            decompress(blob[:-1] + bytes([blob[-1]^1]))
        with self.assertRaises(ValueError):
            decompress(blob + b'x')

    def test_limits(self):
        for p in (-1, 2, float('nan')):
            with self.assertRaises(ValueError):
                compress(b'a', p)
        with self.assertRaises(ValueError):
            compress(b'a'*65537)
        with self.assertRaises(ValueError):
            decompress(b'')
