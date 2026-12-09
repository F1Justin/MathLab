# Reproduce the Vizing construction checks

Run the original [small-instance checker](https://github.com/F1Justin/MathLab/blob/9b0477471e203ca7fcc041c45db1032e6a021ef9/research/phase-three/vizing.py) with CPython 3.14.0. It uses the standard library.

    python3 -I vizing.py

The first two lines report exact closed-neighbourhood enumeration of the 15-vertex triple seed and the 26-vertex order-three plane seed. Three more lines check block intersections and the chosen two-packing in representative fractional constructions. The script computes its sample projective plane modulo the prime 3. The manuscript gives the proof for every odd prime power and every allowable number of six-point systems, groups, and block copies.

The included seed-check.log records the 9 December 2026 execution. Original software is MIT-licensed. The article is CC BY 4.0.
