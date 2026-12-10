# Double Schubert columns through second height 86

**Theorem.** For all \(1\le H\le K\le86\), every \(n>K\), and every board \(1^p,2^q,H,K\) with independent finite nonnegative column weights, the \(Z\)-polynomial has \(n\) simple negative roots.

The [previous all-rank theorem](../../quartic-colouring/schubert/double-through-80.md) covers \(K\le80\). For each \(K=81,\ldots,86\), the [same rational checker](../../../phase-ten/schubert/check_bounded_convolution.py) verifies the four mixed coefficients. At \(K<n<2K\) it evaluates the cut convolutions on rational brackets of the true positive Jacobi nodes. At \(n\ge2K\) it clears the rank denominators and checks positive Bernstein enclosures for the Newton differences at rank floor \(2K\). The finite and infinite rank intervals join without a missing rank. The inherited short and single-column signs finish the degree count. [Guarded run, including the margins for each height](../verification/schubert-through-86.log)
