# A delayed recurrence for bounded exponents above one

Take an integer \(j\ge2\). Fix \(A\ge1\). Take \(1\le a\le A\), \(0\le\lambda\le101/100\).
Write \(x=\lambda\rho\), where \(\rho>0\) is fixed by
\[
 X(1)=1,\qquad X(z)=\sum_{h=1}^{j-1}p_hz^h,\quad
 p_h=\rho x^{h-1}/h!,\qquad U(z)=\sum_{r\ge0}q_rz^r,\quad
 q_r=j!x^r/(j+r)!.
\]
At a negative mark put
\[
 C_n=[z^n](1-X(z)+b z^jU(z))^{-a}/d_n,\qquad
 d_n=(a)_n/n!,\qquad b>0.
\]
The division is after coefficient extraction. Use \(C_n=0\) for
negative indices.

**Theorem.** There are finite \(J,B\), depending only on \(A\),
such that when \(j\ge J,\ jb\ge B\), any zero \(C_m=0\) with \(m\ge0\) forces the
next \(j\) coefficients to have a common strict sign.

This covers a case excluded from the
[unit exponent argument](gamma-large.md). Its first delayed weight
can now tend to zero as a power of \(j\). We retain this weight at
the beginning of a run and switch to unnormalized coefficients for
backward sums. All estimates below are uniform along arbitrary
sequences \(j\to\infty,\ jb\to\infty\). This proves the stated
quantifiers by contradiction. The implicit constants may depend on
\(A\). We write \(u\lesssim v\) for \(u\le C_A v\) for nonnegative
quantities, and \(\asymp\) for both bounds.

## Two normalizations

For large \(j\) we have
\[
 0\le x\le .7,\qquad .69\le\rho\le1,\qquad
 P_i=\sum_{h>i}p_h\le p_{i+1}/\rho \quad(0\le i\le j-2).
\]
Indeed \(\sum_{h=1}^{j-1}x^h/h!=\lambda\), so the upper bound
follows from the first five terms at \(.7\). The minimum of
\(\rho=1/\sum_{h<j,\ h\ge1}x^{h-1}/h!\) occurs at the largest
\(\lambda\), and there \(\rho\ge\log(2.01)/1.01>.69\).
The tail comparison follows by decreasing ratios. Extend \(p,P\)
by zeros beyond their supports. Both have bounded moments of
every fixed order.

Use the weights
\[
 g_{n,h}=\frac{n+(a-1)h}{n}\frac{d_{n-h}}{d_n}\quad(1\le h\le n),
 \quad B_v=g_{j+v,j},\qquad
 L_v=\sum_{r=0}^v q_r g_{j+v,j+r} C_{v-r}.
\]
Set \(L_v=0\) for \(v<0\). We have \(g_{n,1}=1\), and
\[
 \frac{g_{n,h+1}}{g_{n,h}}=
 1-\frac{a(a-1)h}{(n-h-1+a)(n-h+ah)}.
\]
Thus \(0<g_{n,h}\le1\), increasing weakly with \(n\) at fixed \(h\),
and \(1-g_{n,h}\lesssim h^2/n^2\) by summing through \(h\le n/2\)
and using the trivial bound thereafter. In particular
\[
 0<B_v\le1,\qquad B_v\asymp\left(\frac{v+1}{v+j+1}\right)^{a-1},
 \qquad 1\le B_{v+k}/B_v\lesssim (k+1)^{A-1}.                        \tag{1}
\]
Here \(d_l\asymp(l+1)^{a-1}\) follows by summing
\(\log(1+(a-1)/i)\). Successive coefficients of \(L_v\) in order
of increasing \(r\) have ratio at most \(1/j\), using zero extension
if \(x=0\).

Define
\[
 W_m=\sum_i P_i C_{m-i},\qquad W^*_m=\sum_i P_i d_{m-i} C_{m-i},
 \qquad E_m=\sum_{l=0}^m 10^{-l}|C_{m-l}|.
\]
Omit negative indices in all sums. The part of \(L_{m+k}\) coming
from indices strictly before \(m\) is bounded in absolute value by
\(10 B_{m+k} j^{-k-1} E_m\). Including \(m\) itself gives the
bound \(B_{m+k}j^{-k}E_m\). For \(n\ge1\) logarithmic differentiation gives
\[
\begin{aligned}
 C_n&=\sum_{h<j} p_h g_{n,h} C_{n-h}-bL_{n-j},\\
 W_n-W_{n-1}&=\sum_{h<j}p_h(g_{n,h}-1)C_{n-h}-b L_{n-j},\\
 W^*_n-W^*_{n-1}
 &=\sum_{h<j}p_h\frac{(a-1)h}{n}d_{n-h}C_{n-h}-b d_n L_{n-j}.
                                                                    \tag{2}
\end{aligned}
\]
On nonnegative short histories the two short errors have opposite
weak signs. This lets us use the second line for upper estimates
and the third line for lower estimates.

With \(b=0\), \(C_n\asymp1\) and \(C_n\le1\) throughout.
Indeed the short row sums are in \([\rho,1]\) and at least
\(1-O_A(n^{-2})\), including the omitted tail \(h>n\).
The products of these lower bounds, using \(\rho\) whenever
larger, are bounded away from zero. A unit impulse at any index
\(s\ge j\) propagates under the short recurrence to every age
\(0\le i<j\) with weights in \([.68,1]\) for large \(j\).
For \(g=1\) the renewal lower bound is \(\rho\), by
\(p_i\ge\rho P_{i-1}\) and induction. The total loss over \(j\)
steps is \(O_A(1/j)\) by the row sums.

## The start of each run

The initial run starts at zero. Each subsequent run starts at the
first zero or strictly opposite sign following its predecessor.
For a new run starting at \(s\), write \(Y_i\) for \(C_{s+i}\)
multiplied by the new sign. Thus \(Y_0\ge0\). The initial positive
run has length \(j+o(j)\). Indeed the first \(j\) terms are
unchanged. If positivity persists to \(j+\lfloor\epsilon j\rfloor\)
for fixed \(0<\epsilon<1\), the second line of (2) gives a
decrease of \(W\) of order at least \(jb\) over the latter half
of those additional steps, by (1) and \(C_i\asymp1\) for \(i<j\).
This contradicts \(W_{j-1}=O(1)\). While positive the initial
terms are bounded above by 1 by comparison with \(b=0\).

We prove that each subsequent run has length in \([j,2j-3]\),
that \(Y_0=0\) implies \(Y_j>0\), and that
\[
 Y_i>0,\qquad Y_i\ge Y_{i-1}/2,\qquad
 \max_{0\le l\le i}Y_l\le 2Y_i,\qquad E_{s+i-1}\le K Y_i
                 \quad(1\le i<j).                                  \tag{3}
\]
Here \(K\) is a sufficiently large fixed constant depending only
on \(A\). Errors \(o_K(1)\) vanish for fixed \(K\). We will choose
\(K\) from bounds independent of it and then take \(j,jb\)
sufficiently large. No estimate depends on the number of runs.

Let the previous run start at \(s_0\), change signs throughout so
it is positive after its start, and put
\[
 D=s-s_0,\quad u=s-j,\quad Z_h=C_{s-h}\ (1\le h\le D),\quad
 R=C_{u+1},\quad F=b B_{u+1}R .
\]
We have \(s_0\le u\le s_0+j-3\). By (3) or the initial short
recurrence,
\[
 R>0,\quad C_u\le2R,\quad C_{u+2}\ge R/2,\quad E_u\le K R.
\]
For \(0\le k<j\) put
\[
 V_k=B_{u+k}C_{u+k},\qquad
 S_k=\sum_{h=1}^D p_{h+k}g_{s+k,h+k} Z_h,\qquad
 f_k=bL_{u+k}-S_k.
\]
Terms with \(h+k\ge j\) are omitted. These are the forcings of
the short recurrence for \(Y_k=-C_{s+k}\), with \(Y_0=f_0\ge0\).
The tail bound at \(u\) gives \(S_0\le bL_u\le(2+o_K(1))F\).
By (1), the total negative error in replacing \(bL_{u+k}\) by
\(bV_k\) for a lower bound, \(0\le k<j\), is \(o_K(F)\).
The ratio of the short weights at steps \(k,0\) gives
\[
 S_k\le(1+Ak/j)\frac{.7^k}{(k+1)!} S_0,
\]
using \(d_s/d_{s+k}\le1\). Since \(B\) is nondecreasing,
\(bV_1=F,\ bV_2\ge F/2\), and hence
\[
 f_1\ge .25 F,\quad f_2\ge .25 F,\quad
 \sum_{k\ge3} f_k^-\le.05F,\qquad \sum_{k\ge0}S_k\le 3F .            \tag{4}
\]
These sums end at \(j-1\). For example
\(\sum_{k\ge3}.7^k/(k+1)!<.017\) and
\(\sum_{k\ge0}.7^k/(k+1)!<1.46\).
Write \(G_i=\sum_{k=0}^i f_k^+\). Impulse propagation gives
\[
 .58 G_i\le Y_i\le G_i,\qquad
 Y_i\ge .03 b\sum_{k=0}^i V_k\quad(1\le i<j).                       \tag{5}
\]
Indeed \(G_i\ge.50F\) from \(i=2\) and there is no earlier loss.
For the second estimate use
\(G_i\ge\max(.25 F,b\sum_{k=0}^i V_k-4F)\).
This proves the comparison with earlier maxima in (3). For
\(i=1,2\), \(Y_i\ge .69 Y_{i-1}\). Later
\(Y_i\ge .69Y_{i-1}-.05 F\ge Y_{i-1}/2\), since \(Y_{i-1}\ge .29F\).
If \(Y_0=0\), \(L_s\ge0\) in the previous sign convention. Indeed
when \(x>0\) the term at \(u+1\) in this sum is proportional to
\(R\), and after dividing by its weight the absolute earlier tail
is at most \(E_u/j<R\). At \(x=0\) the sum is zero.
The short terms give \(Y_j>0\).

## Retaining a small first weight

We show
\[
 |L_v|\lesssim B_{u+1}R\quad(s_0\le v\le u),\qquad
 Z_h\lesssim h F\quad(1\le h\le D).                                  \tag{6}
\]
For the first estimate, entries from \(s_0\) through \(u\) are
\(O_A(R)\) by (3) or the initial bounds. Also
\(E_{s_0}=O_A(KR)\) by (3) at \(i=1\) and comparison with \(R\).
Use the tail bound at \(s_0\) and (1). This costs \(O_A(K/j)\)
in the constant, absorbed for each fixed \(K\).

Put \(i_0=s_0+j-1\le s-1\). By the tail inequality for \(P\),
\[
 W^*_{s-1}\le d_s S_0/\rho .
\]
For \(i_0\le s-h\le s-1\), sum the third line of (2) backwards,
using the first bound of (6) on indices \(u-r,\ 1\le r<h\).
This gives
\[
 d_{s-h}Z_h\le W^*_{s-h}\le W^*_{s-1}
          + b\sum_{r=1}^{h-1}d_{s-r}L_{u-r}\lesssim h d_s F .
\]
The ratio \(d_s/d_{s-h}\) is bounded in this range since
\(s/(i_0+1)\le2\). At earlier positions of the run compare to
\(C_{i_0}\) by (3) or the initial bounds. This proves (6).

In particular \(E_{s-1}\lesssim F\), since the additional tail
is at most \(10^{1-D} E_{s_0}=o_K(F)\) by (1),
\(D\ge j\) and \(F\gtrsim j^{-A}R\).
Thus \(E_s\le Y_0+O_A(F)\), whereas
\(Y_1\ge .69 Y_0+.25 F\). Choose \(K\ge4\) large enough to
obtain (3) at \(i=1\), including the initial estimates.
The constant in \(O_A(F)\) is independent of this choice once
the terms tending to zero for fixed \(K\) are absorbed as above.
The last inequality of (3) propagates by
\(E_{s+i}=Y_i+E_{s+i-1}/10\) and \(Y_{i+1}\ge Y_i/2\).

## The length of a run

Define
\[
 T=\sum_{k=0}^{j-1} V_k,\qquad H=\sum_{k=0}^{j-1}(j-k-2)_+ V_k.
\]
We claim \(T=o(bH)\). If \(s_0=0\), then \(u=o(j)\).
We have \(T\le j\) and \(H\gtrsim j^2\) from
\(j/4\le k\le j/2\), by (1) and the initial estimates.

Otherwise \(B_{u+k}\asymp1\), so \(H\gtrsim jR\) using \(k=1\).
When \(b\to0\) we have the stronger estimate \(H\gtrsim jR/b\).
To see it, choose a sufficiently small fixed \(\delta>0\)
depending on \(A\), and put \(M=\lfloor\delta/b\rfloor=o(j)\).
In the interval \(u+1\le i\le u+M\), indices up to \(i_0\)
have \(C_i\ge R/2\) by (3). At later indices the raw sum satisfies
\[
 W^*_i\ge d_{i_0} R/2-O_A(bM d_i R)\gtrsim d_i R
\]
by (2), (6) and \(d_i\asymp d_{i_0}\). Indeed the delayed indices
are between \(s_0\) and \(u\), and \(u+M<s\). Also \(W_i\ge W^*_i/d_i\)
there by nonnegativity. Sum \(C_i\) up to \(i_0\) and \(W_i\)
afterwards in that interval. The total is at least a fixed
multiple of \(MR\). Each entry in the interval has bounded total
weight. Contributions from before \(u+1\) cost only
\(O_A(R\sum lP_l)=O_A(R)\), since the earliest contributing
index is at least \(s_0\). Thus the entries in the interval sum to
at least a constant times \(MR\). This gives the stronger estimate.

For any fixed \(L>0\), terms with \(j-k\ge2+L/b\) contribute
at most \(bH/L\) to \(T\). By (6) the rest cost
\(O_A(bR(3+L/b)^2)\). Along subsequences with \(b\) bounded
away from zero this is \(o(bH)\) by \(H\gtrsim jR\).
Along subsequences with \(b\to0\) it is \(o(bH)\) by the
stronger estimate and \(jb\to\infty\). Sending \(L\) to infinity
proves the claim.

## Completing the induction

We have
\[
 \sum_{k=0}^{j-1}|L_{u+k}|\lesssim T,\qquad E_{s-1}\lesssim T .
\]
For the sum, each retained position \(u+i\) contributes at most
\(V_i\) times a convergent sum with terms
\(O_A((k-i+1)^{A-1}j^{i-k})\), by (1). Earlier terms cost
\(o_K(F/b)\) and \(F/b=V_1\). For the history use
\(B_{u+i}\asymp1\) when \(s_0>0\), plus the tail
\(10^{1-j}E_u\). At \(s_0=0\) the history is bounded and
\(T\gtrsim j\).

Assume positivity from \(Y_1\) through \(Y_{2j-3}\), and use
tildes for \(W,L\) in the new sign. In summing (2) the total
possible positive contribution of the normalized short errors
is \(O_A(F/j^2)\). Only the preceding run can contribute positively.
In fact its absolute contribution is bounded by a constant times
\[
 \sum_{k\ge0}\sum_{h\ge1}p_{h+k}(h+k)^2 h F/j^2
\]
using (6), with \(Z_h\) entering at time \(s+k\).
For \(0\le i\le j-3\), the tail bound at \(s-1\) gives
\[
 \widetilde L_{s+i}\ge c_A Y_i-O_A(T j^{-i-1})
\]
with \(c_A>0\) by (1), since \(s\ge j\).
Starting with \(\widetilde W_{s-1}\le0\), the second line of
(2) now yields
\[
 0<\widetilde W_{s+2j-3}
 \le O_A(bT)-c_A b\sum_{i=0}^{j-3}Y_i
 \le O_A(bT)-c'_A b^2 H<0 .
\]
Here \(F\le bT\). In (5) the weights after summation are
\((j-k-2)_+\), except that the weight at zero is \(j-3\)
instead of \(j-2\). This proves the upper length bound and
closes the induction. Every zero is a run start and has the stated
strict successors. \(\square\)
