# Reproduce the open-strip certificates

This package checks the integer closed-neighbourhood problem on \(P_3\square P_n\) at demand three and \(P_5\square P_n\) at demand two. It uses the original explicit predecessor enumeration verifier from the [28 November 2026 snapshot](https://github.com/F1Justin/MathLab/tree/f03411ed2bd14150cc284fffe4b2cbdcc88d2f42/package2/phase2_work/graph).

Run from the extracted directory with a C++17 compiler and Perl's shasum installed.

    sh reproduce.sh

The checker has no third-party C++ dependencies. The build command fixes C++17 and keeps assertions enabled. It compiles in a temporary directory. By default it uses c++ and accepts CXX as a compiler override.

It regenerates all boundary vectors through widths 24 and 40 and verifies their terminal minima. It compares the saved endpoints with recomputed vectors, checks every period difference, then exhausts a few small actual grid assignments using the grid edges. The exact outputs are archived in the two original verifier logs and the two separate replay logs under results. The JSON files preserve the original suffix-minimum calculation's 150 scalar minima and input hashes.

The full computations were replayed in the historical logs on 28 November. The December audit independently checked the saved vector hashes and every coordinate difference, evaluated the terminal minima at both anchors from the grid predicate, and compared the reported scalar values through width 150 with both formulas. The infinite-width step is the translation argument in the manuscript.

Original software is MIT-licensed. The article is CC BY 4.0.
