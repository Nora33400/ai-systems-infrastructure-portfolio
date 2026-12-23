"""Bounded, lossless local tile codec; versioned independently of legacy objects."""
import hashlib
import struct
import zlib

MAX_TILE = 65536
HEADER = struct.Struct('>4sBI32s')
MAGIC = b'TMC1'


def encode(raw: bytes) -> bytes:
    if not isinstance(raw, bytes) or len(raw) > MAX_TILE:
        raise ValueError('invalid tile size or type')
    compressed = zlib.compress(raw, 6)
    codec, body = (1, compressed) if len(compressed) < len(raw) else (0, raw)
    return HEADER.pack(MAGIC, codec, len(raw), hashlib.sha256(raw).digest()) + body


def decode(blob: bytes) -> bytes:
    if not isinstance(blob, bytes) or not HEADER.size <= len(blob) <= HEADER.size + MAX_TILE:
        raise ValueError('invalid envelope size')
    magic, codec, size, digest = HEADER.unpack_from(blob)
    if magic != MAGIC or size > MAX_TILE:
        raise ValueError('invalid header')
    body = blob[HEADER.size:]
    if codec == 0:
        raw = body
    elif codec == 1:
        try:
            stream = zlib.decompressobj()
            raw = stream.decompress(body, size + 1)
            if not stream.eof or stream.unused_data or stream.unconsumed_tail:
                raise ValueError('invalid compressed stream')
        except zlib.error as exc:
            raise ValueError('invalid compressed stream') from exc
    else:
        raise ValueError('unsupported codec')
    if len(raw) != size or hashlib.sha256(raw).digest() != digest:
        raise ValueError('tile integrity failure')
    return raw
