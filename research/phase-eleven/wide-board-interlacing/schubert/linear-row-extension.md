# Linear horizontal extension suffices for Schubert row interlacing

**Theorem.** There is an absolute constant \(C\) such that the following holds in every rank \(n\ge2\). Take any rank-\(n\) positive partition and add one admissible positive part to make a second partition. Add \(q\ge Cn\) to every part of both partitions. The two \(Z\)-polynomials have simple negative roots and strictly interlace. Original columns may carry independent finite nonnegative weights, inherited on the common columns. The \(q\) added full-height columns have unit weight. The row difference \([Z_{n+1}(t)-(1+t)Z_n(t)]/t\) strictly interlaces \(Z_n\).

This improves the [quadratic width theorem](../../quartic-colouring/schubert/quadratic-row-extension.md). The proof weights prescribed unoccupied rows under the law of all placements. The primitive Motzkin lengths are then summable even at the outermost interior nodes.

## A bound for prescribed unoccupied rows

At rank \(m\), put the added columns last in the increasing-height order. Let \(W_m(J)\) be the total weight of placements in which every row of \(J\subseteq[1,m-1]\) is unoccupied. Set \(W_m=W_m(\varnothing)\). For \(j\in J\), insert row \(j\) into the row list of a placement counted by \(W_m(J)\) and insert one unused new column into its column list. The increasing matching determines the new placement. The rows matched to the original selected columns can only move down in index, so their height constraints still hold. Every matched new column is full-height. The operation preserves the product of column weights and keeps all the other rows of \(J\) unoccupied.

Each input admits at least \(q-m+1\) such insertions. An output determines a preimage after specifying the inserted column, with at most \(m-1\) choices, because it is enough to delete that column and row \(j\) and restore the increasing matching. Thus
\[
  W_m(J)\le \lambda W_m(J\setminus\{j\}),\qquad
  \lambda=\frac{m-1}{q-m+1},\qquad
  \frac{W_m(J)}{W_m}\le\lambda^{|J|}.                              \tag{1}
\]
This comparison allows \(W_m(J)\) to include all other placements and any original column weights. Also \(W_m\ge\binom q{m-1}\) by selecting just new columns and occupying every row.

## Summing the primitive paths

Use \(x=(1+t)/(1-t)\), \(u=\sqrt{1-x^2}\), \(y=-u^2/4\), and \(A_i=P_i^{(1,1)}/(i+1)\). The exact return-time decomposition of the Motzkin–rook formula gives
\[
 \frac{F_m(x)}{W_m}
   =\sum_{J\subseteq[1,m-1]}\frac{W_m(J)}{W_m}
                     \prod_{\ell\in\mathcal G(J)} B_\ell(x),\qquad
 B_1=x,\quad B_\ell=y A_{\ell-2}\quad(\ell\ge2),                    \tag{2}
\]
where \(\mathcal G(J)\) is the ordered list of lengths between consecutive times in \(\{0\}\cup J\cup\{m\}\), and \(F_m(x)=Z_m(t)/(1-t)^m\). Use \(0\le x<1\) first and parity for the other half of the interval. The [Jacobi vector estimate](../../../phase-ten/schubert/one-tenth-adjacent-activity.md#the-norm-of-a-jacobi-row-and-its-derivative) and \(|A_j|\le1\) give, with absolute constants,
\[
 \sum_{\ell\ge2}|B_\ell|\ll
   u^2\sum_{j\ge0}\min\{1,((j+1)u)^{-3/2}\}\ll u,\qquad
 \sum_{\ell\ge1}|B_\ell|\le K                                                   \tag{3}
\]
for some absolute \(K\). If all lengths are one, the term in (2) is \(x^m/W_m\).

Divide the other terms in (2) by \(y\). If exactly one length exceeds one and \(s=|J|\), the term contains \(x^s A_{m-s-2}\). There are at most \(s+1\) such lists. Replace \(A_{m-s-2}\) by \(A_{m-2}\) and put the resulting nonnegative multiplier in \(1+b_m(x)\). The error follows by telescoping
\[
              A_{i-1}-A_i=(x-1)A_i+u d_i,\qquad d_i=u A_i'/i.
\]
The vector bound for \((A_i,d_i)\), \(1-x\le u\), and \(m-s\ge m/(s+1)\) bound each difference by \(O(s(s+1)^{3/2}u(m u)^{-3/2})\). By (1) the total error in this class is at most \(O(\lambda u(m u)^{-3/2})\) for \(\lambda\le1/2\).

If at least two lengths exceed one, nominate a longest length \(\ell\) and divide its \(B_\ell\) by \(y\). Since \(\ell\ge m/(s+1)\), its remaining \(|A_{\ell-2}|\) is at most \(O((s+1)^{3/2}(m u)^{-3/2})\), including \(\ell=2\). The nominated length is determined by the other \(s\) lengths, since all lengths sum to \(m\). At least one of those \(s\) lengths exceeds one, so their total absolute weight, summed independently, is at most \(O(s u K^{s-1})\) by (3). Allowing \(s+1\) choices of the nominated position and using (1) gives an error bounded by
\[
 C_1 u(m u)^{-3/2}\sum_{s\ge1}\lambda^s s(s+1)^{5/2}K^{s-1}
                  \ll\lambda u(m u)^{-3/2}
\]
if \(\lambda K\le1/2\). Both classes give
\[
  \frac{F_m}{W_m y}
   =(1+b_m(x))A_{m-2}+E_m(x)+\frac{x^m}{W_m y},\quad
        b_m(x)\ge0,\qquad |E_m(x)|\ll\lambda u(m u)^{-3/2}.         \tag{4}
\]

## The interior and outer signs

Use the [disjoint Jacobi test intervals](../../quartic-colouring/schubert/quadratic-row-extension.md#uniform-interlacing-at-the-interior-zeros) at consecutive degrees \(m-2,m-1\). They are alternating in angle, with each endpoint for a node at \(\theta_0\) at distance \(c\sin\theta_0/m\) from it. At each endpoint the relevant Jacobi polynomial has absolute value at least \(c' u(m u)^{-3/2}\), and \(u\gg1/m\). The perturbation in (4) is smaller for \(q\ge C m\) with \(C\) sufficiently large. The all-horizontal term costs at most \(O(m^3/W_m)\) in the same units. For \(m\ge4\), \(q\ge C m\) gives \(W_m\ge\binom q{m-1}\ge\binom q3\); take \(C\ge2\) for the binomial comparison. For \(m=3\), the bound \(\binom q2\) suffices because the rank is fixed. Hence both rows have the prescribed opposite endpoint signs at each interior test interval. Rank two has no interior test.

Near \(x=1\), normalize (2) instead as \(F_m/W_m=x^m/W_m+y D_m(x)\). Bound the contribution to \(D_m\) from \(J\ne\varnothing\) by nominating a longest length, using \(|A_{\ell-2}|\le1\), and summing the other lengths by (3). Its magnitude is at most \(\sum_{s\ge1}\lambda^s(s+1)K^s=O(\lambda)\). In the fixed endpoint interval \(1-c_2/m^2\le x\le1\) used in the quadratic proof, \(A_{m-2}\ge3/4\) and \(x^m\ge1/2\). Thus \(1/2\le D_m\le2\), and a root in that interval satisfies
\[
                      \frac1{2W_m}\le1-r_m\le\frac8{W_m}.
\]
The endpoint signs follow because \(W_m\gg m^2\) for \(m\ge3\), with the rank-two case given by \(W_2\ge q+1\). The choice of endpoint interval keeps it disjoint from the interior tests. Parity gives the reflected endpoint, and the sign brackets exhaust the degree.

To compare adjacent ranks, extend an old placement by adding the last row and one unused new column. The original selected columns keep an admissible matching since their height bounds are inherited. There are at least \(q-m+1\) choices of added column, and each output has at most \(m\) preimages. Hence \(W_{m+1}/W_m\ge(q-m+1)/m>16\) for \(q\ge C m\) with the same sufficiently large constant. The new extreme roots lie strictly farther out at both endpoints. Together with the alternating interior brackets this proves strict interlacing in \(x\), and therefore on the physical negative axis. At an old zero \(t\) the row difference equals \(Z_{n+1}(t)/t\). Its degree is at most \(n-1\), so alternating signs at consecutive old zeros give its strict interlacing as well.

An independent small example computes the weighted row-set counts by finite enumeration and the Motzkin paths by direct traversal. The resulting exact brackets alternate for the rank-five and rank-six rows, including their two extreme roots. [Example check](check_linear_example.py) · [Rational brackets](../verification/schubert-linear-example.json)
