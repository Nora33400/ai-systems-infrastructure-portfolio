"""Bounded recursive tile selection; pressure is a caller-supplied software budget."""
import hashlib
import math
import struct
from .tile_codec_i05 import encode, decode, MAX_TILE, HEADER

ROOT = struct.Struct('>4sI32sH')
LENGTH = struct.Struct('>I')
MIN_LEAF = 4096
MAX_DEPTH = 4


def compress(raw: bytes, pressure: float = 0.0) -> tuple[bytes, dict]:
    if not isinstance(raw, bytes) or len(raw) > MAX_TILE:
        raise ValueError('invalid root tile')
    if not isinstance(pressure, (int, float)) or not math.isfinite(pressure) or not 0 <= pressure <= 1:
        raise ValueError('pressure must be in [0, 1]')
    depth = MAX_DEPTH - math.floor(pressure * MAX_DEPTH)
    attempts = 0

    def select(data, remaining):
        nonlocal attempts
        attempts += 1
        leaf = encode(data)
        best = [leaf]
        if remaining and len(data) >= 2 * MIN_LEAF:
            mid = len(data) // 2
            parts = select(data[:mid], remaining - 1) + select(data[mid:], remaining - 1)
            if sum(LENGTH.size + len(p) for p in parts) < LENGTH.size + len(leaf):
                best = parts
        return best

    tiles = select(raw, depth)
    blob = ROOT.pack(b'FMC1', len(raw), hashlib.sha256(raw).digest(), len(tiles))
    blob += b''.join(LENGTH.pack(len(t)) + t for t in tiles)
    return blob, {'raw_bytes': len(raw), 'stored_bytes': len(blob), 'tiles': len(tiles),
                  'attempts': attempts, 'depth_limit': depth}


def decompress(blob: bytes) -> bytes:
    if not isinstance(blob, bytes) or not ROOT.size <= len(blob) <= ROOT.size + MAX_TILE + 16 * (LENGTH.size + HEADER.size):
        raise ValueError('invalid envelope size')
    magic, size, digest, count = ROOT.unpack_from(blob)
    if magic != b'FMC1' or size > MAX_TILE or not 1 <= count <= 16:
        raise ValueError('invalid root header')
    offset = ROOT.size
    raw = bytearray()
    for _ in range(count):
        if offset + LENGTH.size > len(blob):
            raise ValueError('missing tile length')
        length, = LENGTH.unpack_from(blob, offset)
        offset += LENGTH.size
        if not HEADER.size <= length <= HEADER.size + MAX_TILE or offset + length > len(blob):
            raise ValueError('invalid child length')
        child = blob[offset:offset + length]
        if HEADER.unpack_from(child)[2] > size - len(raw):
            raise ValueError('root size exceeded')
        raw.extend(decode(child))
        offset += length
    if offset != len(blob) or len(raw) != size or hashlib.sha256(raw).digest() != digest:
        raise ValueError('root integrity failure')
    return bytes(raw)
