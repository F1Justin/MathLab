# Reproduce the Ryser counts

Use CPython 3.14.0 with the standard library.

    python3 -I ryser.py
    python3 -I check_moments.py

The original program checks the first mixed-moment ingredients and the finite endpoints of the order exclusions. The second program checks the finite numerical consequences of the stronger inequality and the full moment and scalar occupancy constraints in the integer point-type table. The table consists of integer multiplicities of point types. Its verification takes place before imposing simultaneous geometric line incidences.

The source for the original checker is the [29 November snapshot](https://github.com/F1Justin/MathLab/tree/0bb42c87cec09f355def3d17648d9e587baf16a5/research/phase-three). Original code is MIT-licensed. The note is CC BY 4.0.
