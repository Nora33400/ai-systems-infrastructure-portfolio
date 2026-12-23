import random
import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "01_AIONE_FRACTALOS/source/fractalos/omega_tile_os"))
from tile_codec_i05 import encode, decode, HEADER, MAX_TILE

class CodecTests(unittest.TestCase):
    def test_roundtrip(self):
        for raw in (b'', b'a'*8192, bytes(range(256))*256):
            self.assertEqual(decode(encode(raw)), raw)

    def test_raw_fallback(self):
        raw = random.Random(42).randbytes(8192)
        blob = encode(raw)
        self.assertEqual(HEADER.unpack_from(blob)[1], 0)
        self.assertEqual(decode(blob), raw)

    def test_compression(self):
        self.assertLess(len(encode(b'a'*8192)), 8192)

    def test_corruption(self):
        blob = encode(b'abc')
        with self.assertRaises(ValueError):
            decode(blob[:-1] + bytes([blob[-1]^1]))

    def test_limits(self):
        with self.assertRaises(ValueError):
            encode(b'x'*(MAX_TILE+1))
        with self.assertRaises(ValueError):
            decode(b'x')

    def test_bounded_expansion(self):
        blob = encode(b'a'*8192)
        magic, codec, size, digest = HEADER.unpack_from(blob)
        forged = HEADER.pack(magic, codec, 1, digest) + blob[HEADER.size:]
        with self.assertRaises(ValueError):
            decode(forged)
