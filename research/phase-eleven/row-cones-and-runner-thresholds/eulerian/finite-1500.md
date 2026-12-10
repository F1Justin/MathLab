# Eulerian matrix square through row 1500

**Result.** Each row of the ordinary Eulerian matrix square through rank 1500 has a simple root at zero and simple negative nonzero roots. After dividing out zero, consecutive rows strictly interlace throughout that range.

The new run starts at rank 1200, where it joins the [earlier contiguous certificate](../../eulerian/finite-extension.md). It uses the same [Graeffe algorithm and certified log-modulus enclosures](../../../priority-frontier/eulerian/finite_graeffe_interlacing.md). The arithmetic compares successive enclosures for the actual matrix-square rows. In particular the first new adjacent comparison is between ranks 1200 and 1201. The Kanako worker used one CPU, a 2 GiB memory limit, no swap, and completed the checked range at peak memory 1,232,920,576 bytes. [Guarded run receipt](../verification/runner78-eulerian1500.log)

The remaining finite-to-asymptotic gap starts at 1501. The [prior proof audit](../../wide-board-interlacing/eulerian/xie-audit.md) and the [effective theorem at large rank](../../../harvest/2026-12-09/eulerian/eulerian-audit.md) have their earlier scopes.
