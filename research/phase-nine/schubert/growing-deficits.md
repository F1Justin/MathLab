# A growing two-column boundary range

**Theorem.** For all sufficiently large ranks \(n\), all flags
\[
 H=n-a,\qquad K=n-b,\qquad 1\le b\le a\le(\log n)/1000
\]
give \(n\) simple negative roots for the board \(1^p,2^q,H,K\), with arbitrary finite independent nonnegative column weights. Here \(\log\) is natural. In particular the deficits can both grow, and every fixed pair of deficits is covered eventually. The all-rank theorem for \(a\le3\) has its own [finite spectral proof](two-flag-theorem.md).

We use (1)–(2) in the two-flag proof. At each positive Jacobi node \(r\), let \(R=rA_{n-1}\), \(u^2=1-r^2\), \(\Lambda=n(n+3)\), and \(d=\Lambda u^2\). A \(Q\) denotes the negative of a group divided by \(R\). Single-column and short-board terms already have the correct signs uniformly in this large-rank range by the [uniform single-column theorem](large-rank-theorem.md). We compare mixed groups to the full mixed triangle \(H=K=n-1\).

## Margins for the complete triangle

Let \(w=1/d,\ z=d/\Lambda\), and \(f(w)=1/2-20w+192w^2\). The mixed quotients at the complete triangle satisfy the following uniform limits, with additive \(O(1/n)\) remainders.

| Group | Normalization | Limiting polynomial |
|---|---|---|
| Empty mask | \(u^2Q_0/n\) | \(4-48w\) |
| Mask 1 | \(Q_1/n^2\) | \(f(w)\) |
| Grouped masks 1 and 2 | \(Q_2/n^2\) | \(3f(w)-5z/4\) |
| Mask 12 | \(Q_{12}/n^2\) | \(f(w)-z/4\) |

For example the exact first entry is
\[
 \frac{4n\{n^3+7n^2+20n+14-12w(n+1)(n+2)(n+3)\}}
      {(n+3)(n+4)(n+5)(n+6)}.
\]
For each of the other exact quotients from (2), expand its normalized numerator over its denominator as a Laurent polynomial in \(d\). The only powers are \(-2,-1,0,1\); replace them by \(w^2,w,1,\Lambda z\). The coefficient functions are rational in \(n\) and each has a finite limit. The checker in the preceding theorem also reconstructs the four limits. Since \(d\ge13,\ z\in[0,1]\), the remainders are uniform.

Each of the last three quotients is at least \(\epsilon n^2\) at every node for all sufficiently large \(n\), for a common \(\epsilon>0\). Indeed \(wz=1/\Lambda\). In a limiting subsequence either \(w=0\), where the displayed values are at least \(1/4\), or \(z=0\). In the latter case the spectral gap \(13\le d\le15\) or \(d\ge30\) excludes both zeros \(d=16,24\) of \(f(1/d)=(d-16)(d-24)/(2d^2)\) and the interval between them. Compactness gives the strict uniform margin. The unshifted normalized entry is at least \(4/13+O(1/n)\).

## Bounds when deleting the end of a flag

One may take \(C=10^{50}\) below. Errors denoted \(O(C^{a+1})\) have absolute implied constants. All arguments apply once \(n\ge2a+20\). At nodes the backward polynomials \(V_i=A_{n-i}/A_{n-1}\) satisfy the regular reverse recurrence. Through \(i\le a+3\), their coefficient \(\ell^1\)-norms, and those of \(A_i,U_{i-1}\), are at most \(5^{a+5}\). This follows by induction since reverse multipliers are bounded by 3 and 2, and the regular and free multipliers by 2 and 1. For the one needed negative index \(V_{-1}=-n/(n+3)\) and \(U_{-2}=-1\). Subtracting the free recurrence and solving by the \(U\) kernel gives \(\|V_i-U_{i-1}\|_1\le 30^{a+5}/n\): the forcing is \(3(rV_i-V_{i-1})/(n-i)\), and \(\|U_k\|_1\le3^{k+1}\). More explicitly each convolution term of total index at most \(i\) costs at most \(12\cdot5^{i+2}/n\), with at most \(i\) terms.

Products of any of the up to three low-index factors occurring in (1) and (2), their first derivatives, and their free-limit errors therefore cost \(O(C^{a+1})\) or \(O(C^{a+1}/n)\), respectively. This bound still holds after summing over \((a+3)^2\) pairs. For instance the underlying norm constant is bounded by a polynomial in \(a+4\) times \(30^{a+5}5^{2(a+5)}\) with at most one degree factor from differentiation; the purely numerical base here is below \(C\). Multiplication by fixed mask coefficients costs at most four per factor. Whenever such a numerator divided by \(r\) occurs below, it is an odd polynomial by the parities of \(A_i,V_i\). Dropping its zero constant term preserves the coefficient norm. This matters for nodes approaching the origin.

Delete the rows of pairs with last cut \(k=n-l\), \(1\le l<b\), then the \(O(a^2)\) individual pairs with \(H<j<k\le K\). Each such individual pair, divided by \(R\), is \(O(C^{a+1})\) even after summation: all its high-index factors are represented by the finite shifts just bounded. A single prefix truncated a bounded distance from \(n-1\) likewise differs from its full value by \(O(C^{a+1})\).

For each deleted full row of pairs the contribution before division by \(-R\) is
\(T_{n,S,k-1}-A_l T_{k,S,k-1}\). The first term for a nonempty mask costs \(O(n)+O(C^{a+1})\) after division by \(R\). Indeed the three full single groups in the inherited full-height table are \(O(n+1/(nu^2))=O(n)\) even at the first node, since \(d\ge13\); the isolated row-two mask is a difference of two of those groups. For the second term use the single identity in (2):
\[
 T_{k,S,k-1}=(k-s)G_{S,k}-(p_S A^2)_k+(q_S A)_k .
\]
After multiplication by \(A_l/R\) the first and last terms cost \(O(C^{a+1}n)\). The middle term has the form \(P(n,r)/y\), \(y=-u^2/4\), with
\[
 P(n,r)=\frac{A_l(r)}r
    \sum_i [v^i]p_S(v)\,(V_{l+i-2}-rV_{l+i-1}).
\]
At the free limit \(n=\infty,\ r=1\), the difference in parentheses equals \(-1\) for every \(i\), because \(U_{j-1}(1)=j\), also at \(j=-1,0\). For a nonempty mask \(p_S(1)=0\) there. Thus \(|P(n,r)|=O(C^{a+1}(1/n+1-r^2))\), by the free-limit error and the derivative norm above. After division by \(y\) this costs \(O(C^{a+1}(1+1/(nu^2)))\). Combining all deleted rows and pairs costs \(O(C^{a+1}n)\) for each nonempty group; polynomial factors in \(a\) are included in the preceding norm estimate. With \(a\le\log(n)/1000\), \(C^{a+1}=o(n)\). The complete-triangle margins of order \(n^2\) survive.

## The empty mask and the second end of the one-column prefix

Here \(T_{k,\varnothing,k-1}=(k+1)A_k-[v^k]A^2\). The first term in a deleted row, \(-T_{n,\varnothing,k-1}/R\), is \(O(1/u^2)+O(C^{a+1})\) by the exact full single-column quotient. Also
\(A_l[v^k]A^2/R=A_l(V_{l-2}-rV_{l-1})/(ry)=O(C^{a+1}/u^2)\).
The part of the row of order \(n\) consequently has sign and value \(+nA_l V_l/r\) after division by \(-R\). Summing deletions, replacing \(V_l\) by \(U_{l-1}\) with the norm bound, and dividing by \(n/u^2\) gives
\[
 \frac{u^2}{n}Q_{0,H,K}
   =4-\frac{48}{d}-u^2 S^*(b-1,r)+O(C^{a+1}/n),
 \qquad S^*(B,r)=\sum_{l=1}^{B}A_l(r)U_{l-1}(r)/r .                    \tag{3}
\]
All estimates persist at nodes near zero by the odd-polynomial cancellation above.

If \(d\le n\), then \(u^2\le1/n\); the norm bound gives \(|u^2 S^*|=O(C^{a+1}/n)\), and \(4-48/d\ge4/13\). If \(d\ge n\), the sine-sum estimate in Section 2 of the single-column proof gives
\[
 u^2 S^*(B,r)\le 2b_1-b_2\le b_0,\qquad
 4-b_0=\mathbb E[(1-t)^{B+1}/t]\ge 2^{-(B+1)}\mathbb P(t\le1/2)
 =2^{-(B+2)}
\]
for \(t\sim{\rm Beta}(3/2,3/2)\); the case \(B=0\) is immediate. The first inequality uses the sine coefficients \(b_l\) with \(M=B\), and the second their discrete convexity. Thus the positive remainder in (3) dominates \(48/n+O(C^{a+1}/n)\), since \((2C)^a=o(n)\) at the stated logarithmic cutoff. This proves strict positivity also for the mixed empty group. Alternation and parity complete the root count.
