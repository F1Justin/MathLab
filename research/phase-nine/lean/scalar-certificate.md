# A univariate integer certificate for the unordered row 18,420

At $t=-60293/125000$, the unordered polynomial $P=P_{18420,9}$ satisfies $P<0,\ P''<0$ and
\[
          \frac{(P')^2}{PP''}<\frac{38162}{10^6}.
\]
The finite certificate uses 18,421 signed integers and 79 geometric slopes. It avoids the 18,861,057 noninitial coefficient cells in the full marked-row calculation. Its independent two-dimensional comparator is [the scaled-integer implementation](integer_row.cpp). Both methods give the same strict threshold. The new one has a reusable [kernel theorem for residual propagation](ScalarResidual.lean).

## A scalar recurrence at a fixed mark

Let $u_s=9^s/s!$ and $w_s=1$ for $1\le s<9$, $w_s=t$ for $s\ge9$. Put $B=\sum w_su_s z^s$, $L=\sum_{s\ge9}u_s z^s$, and $f_i=[z^i]\exp B$. Then
\[
 f_0=1,\qquad i f_i=\sum_{s=1}^i b_s f_{i-s},\qquad b_s=s w_su_s .
\]
This also follows by specifying the other $s-1$ elements of the block containing label $i$ and multiplying the labelled row by $9^i/i!$. The value, first derivative, and second derivative of the original polynomial all have the same positive multiplier $9^n/n!$ in the respective coefficients of $F=\exp B,LF,L^2F$. The squared-derivative ratio therefore has no unknown normalization.

## A finite, rational residual bound

Write $Q=2^{3750},\ T=2^{7700}$. The candidate polynomial has coefficients $v_i=p_i/Q$ with $p_0=Q$. The verifier encloses $Tu_s$ by recursively multiplying the previous integer box by $9/s$ and rounding both endpoints outward. It applies the rational mark, retains one endpoint for $T w_su_s$, and retains the interval width. Write $K_s$ for $s$ times that endpoint and $d_s$ for $s$ times the width. Integer polynomial multiplication gives the numerator
\[
 H=\sum_{i=1}^n\left|iT p_i-\sum_{s=1}^i K_sp_{i-s}\right|
   +\Big(\sum_{s=1}^n d_s\Big)\sum_{i=0}^n|p_i|.
\]
Every scalar recurrence residual for $v$ has absolute value at most $\eta=H/(QT)$.

Here is the purely finite amplification estimate. For a positive rational $a\ge1$, upper-bound $D(a)=\sum_{s\ge1}|b_s|a^{-s}$ by summing through 64. The first *unweighted* derivative term after 64 is $x^{65}/64!$, $x=9/a$. Consecutive terms $s x^s/s!$ thereafter have ratio at most $9/65$, and $|t|<1$. Twice the first unweighted term bounds the tail. For each $i=1,\ldots,n$ choose the smallest slope $a_i$ in the checker's finite list with $D(a_i)+1/2\le i$, using the upper bound just described. The slopes decrease weakly and the first eligible slope exists already at $i=1$. Define $U_i=2\eta\prod_{h=1}^i a_h$. Then
\[
 \sum_{s=1}^i |b_s| U_{i-s}\le U_i D(a_i),\qquad
      iU_i-\sum_{s=1}^i |b_s|U_{i-s}\ge U_i/2\ge\eta .
\]
Induction on the recurrence gives $|f_i-v_i|\le U_i$ on the entire prefix. The exact rational product occupies 79 distinct slope blocks and satisfies $2\prod a_i<2^{6839}$. Thus $E=2^{6839}\eta$ bounds every coefficient error. All inequalities here use a rational sum, a finite product, and a positive denominator; the exponential generating function only identifies the polynomial being certified.

## Enclosing the two derivatives

Let $\widehat L$ denote the dyadic lower approximation for $L$ through order $n$. Write $\delta=\|L-\widehat L\|_1$ for the coefficient 1-norm in the truncated ring, bounded by the sum of the outward widths. The checker verifies $\delta\le1$ and $\|L\|_1\le M=4411$. The following absolute errors at degree $n$ suffice:
\[
 |F_n-v_n|\le E,\quad
 |(LF)_n-(\widehat Lv)_n|\le ME+\delta\|v\|_1,\quad
 |(L^2F)_n-(\widehat L^2v)_n|\le M^2E+(2M+1)\delta\|v\|_1 .
\]
For example the last follows by expanding $L^2(F-v)+(L-\widehat L)(L+\widehat L)v$ and bounding each convolution coefficient. The integer implementation uses common denominator $QT^2$ for all three results. In the recorded run the three radii are smaller than their centers' absolute values by factors exceeding $2^{162},2^{163},2^{170}$ respectively. Squaring the largest absolute first-derivative endpoint and comparing with the product of the two negative upper endpoints gives the strict ratio above. [Actual run](egf-residual-result.json)

From this directory on Kanako, inside the research worker with python-flint 0.9.0, the following commands produce and consume the same tape. The second performs all accepting arithmetic in integers and rationals.

    python3 -B egf_residual.py --write-tape /tmp/mathlab-egf.hex.gz
    python3 -B egf_residual.py --read-tape /tmp/mathlab-egf.hex.gz

The two-dimensional C++ checker uses integer arithmetic from the initial empty row, without an external proposal. Its precision-3600 run yields [the terminal integer boxes](integer-row-certificate.json). The scalar checker proves the full mathematical row calculation externally. Its actual 18,421-coefficient multiplication and the three endpoint enclosures are still obligations for an unconditional Lean theorem about this particular row.

## What the kernel now verifies for the original row

[MarkedScalar](MarkedScalar.lean) derives the scalar recurrence from labelled partitions for every real mark and every scaling parameter. Distinguishing and deleting one additional large block gives the coefficient identity
\[
 (k+1)c_{n,j,k+1}=\sum_{h=j}^n {n\choose h}c_{n-h,j,k}.
\]
[MarkedJets](MarkedJets.lean) proves this identity by cancelling the common short-block terms in two proved partition recurrences, then iterates it for every derivative order. Thus each differentiation adds exactly the large-block convolution. [OriginalJet](OriginalJet.lean) identifies these finite sums with the actual derivatives of the original polynomial produced by the threshold-nine program. At \(n=18420\) any common mark cutoff \(L\ge2046\) suffices for that row. The first-block **scalar** recurrence as written uses a common cutoff \(L\ge18420\) to cover all its hypotheses along the full prefix. The theorem statements are quantified over \(n\); invoking them at this row requires no table of 18 million combinatorial counts. The algebraic theorems print \(\mathsf{propext},\mathsf{Classical.choice},\mathsf{Quot.sound}\). [Kanako build with axiom output](../verification/original-jet.log)

There is also a pure integer kernel check specific to \(n=18420\). Represent each slope by \(a/32\), and put \(x=288/a\). To evaluate the 64-term upper bound and its tail, initialize \(B_{65}=250000\) and descend via \(B_s=w_s+x B_{s+1}/s\), \(w_s=125000\) for \(s<9\) and \(60293\) afterwards. The modulus-sum upper bound in the proof is exactly \(xB_1/125000\). For each of the 79 blocks the kernel checks its positive length, the slope order, and \(xB_1/125000+1/2\le i\) at the first index \(i\). It also checks the sum of lengths and the integer inequality
\[
   2\prod_{\rm blocks}a^{\rm length}< 2^{6839+5\cdot18420}.
\]
Both \(\mathsf{row18420\_slopes}\) and \(\mathsf{row18420\_product}\) report no axioms. The interpretation of these explicit inequalities as the gain of the scalar residual is proved in the rational argument above. The full residual convolution and endpoint inclusions for this row still run outside the kernel. [Lean source](Row18420Amplification.lean) · [Actual kernel output](../verification/amplification.log)

On Kanako the complete scalar proposal and integer verification took 11.72 seconds in total, including 9.42 seconds to produce the proposal. The cgroup peak was 876,740,608 bytes. It reproduced the original 38,162-millionths threshold. [Actual full-row run](../verification/scalar18420.log)
