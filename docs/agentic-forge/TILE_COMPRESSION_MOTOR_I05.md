# Tile Compression Motor I05

P0 — versioned binary tile envelope TMC1; 64 KiB maximum raw tile.
P1 — choose raw or zlib level 6 based on payload size; no network or optional dependencies.
P2 — validate SHA-256, raw length, codec and bounded decompression.
P3 — isolated unit tests and synthetic size measurements.

Local prototype: six tests passed. Repository test import path was adapted; repository CI not run.

Synthetic examples (8192 raw bytes, 41-byte header included): repeated 'a' 73 bytes; repeated byte sequence 394 bytes; seeded pseudorandom 8233 bytes. Random data can expand by the envelope overhead. No general compression guarantee or claim of improved disk/RAM throughput.

This is an opt-in codec, not a migration or replacement for the existing TileMindFS store. Existing manifests and objects remain unchanged. Future integration must preserve legacy decoding and add deduplication and storage-level tests. SHA-256 checks integrity, not authenticity. No physical pressure, QPU or hardware control involved.

Run: python -m unittest discover -s tests -p "test_tile_codec_i05.py"
