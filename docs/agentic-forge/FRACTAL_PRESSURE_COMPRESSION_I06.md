# Fractal Pressure Compression I06

P0: binary FMC1 envelope, maximum root 64 KiB, child tiles use I05.
P1: recursive binary subdivision, minimum 4 KiB child size, up to 4 levels; compare actual serialized lengths including child overhead.
P2: caller-supplied pressure in [0,1] sets depth = 4 - floor(4*pressure), maximum attempts 31, 15, 7, 3 or 1. This is a software budget, not physical pressure or automatic RAM monitoring.
P3: bounded reconstruction, root and child integrity checks; four local tests passed with the I05 codec and the same I06 engine. Repository test import adapted; GitHub CI not verified.

Synthetic 65536-byte sample measurements (stored bytes including envelope):
| Data | Pressure 0 | Pressure 0.5 | Pressure 1 |
| --- | ---: | ---: | ---: |
| repeated a | 172 | 172 | 172 |
| repeated a + seeded random half | 32953 | 32953 | 33064 |
| seeded random | 65623 | 65623 | 65623 |

No guarantee of compression for incompressible data. Selection is optimal only within the explored binary partition tree for serialized size, not general compression or latency. More search consumes CPU; pressure does not directly cap wall time or memory. No deduplication across root blocks, disk migration, filesystem driver or automatic integration into existing TileMindFS. This is a separate opt-in codec, not a physical or quantum device.

Run: python -m unittest discover -s tests -p "test_fractal_compression_i06.py"
