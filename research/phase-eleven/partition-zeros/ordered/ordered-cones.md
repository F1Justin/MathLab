# An all-row certificate for ordered partitions from backward sign constraints

For integers \(j\ge5\), let
\[
 X(z)=\sum_{i=1}^{j-1}p_i z^i,\quad p_i=1/i!,\quad
 Q(z)=\sum_{i\ge0}q_i z^i,\quad q_i=j!/(j+i)!,
 \qquad P_n(t)=n![z^n](1-X(z)-t z^j Q(z)/j!)^{-1}.
\]
Thus \(P_n\) counts ordered set partitions by the number of blocks of
size at least \(j\). Strict interlacing below means the directed order
in which the later rightmost root is farther right. A constant has the
empty list of roots.

**Theorem.** For each of the cutoffs \(5\le j\le16\), every row has
simple negative roots and every pair at distance \(1,\ldots,j\)
strictly interlaces.

The proof is a strong induction over the *earlier* row of a pair.
We bound all histories that could end at one of its roots. A long
history can be cut short by reading the row recurrence backwards.
The discarded part has a geometric majorant. Sign changes in the
retained part are at least \(j\) steps apart. The key is to keep the
equations at two successive powers of the mark when the earlier
history changes sign. This avoids a singularity as the mark tends
to minus infinity.

## Induction at a root

Fix \(K=5j\). For \(0\le m\le K-j\), compare \(P_m\) with each
\(P_{m+e}\), \(1\le e\le j\), directly. The integer recurrence uses
the first block:
\[
 P_0=1,\qquad P_n=\sum_{h=1}^n\binom nh t^{[h\ge j]}P_{n-h}.
\]
For each pair \(A=P_{m+e}, B=P_m\), replace it successively by
\(B,-\operatorname{rem}(A,B)\), allowing positive rescaling. Every
remainder with its changed sign must have degree \(\deg B-1\) and
positive leading coefficient, until the second member is constant.
This gives strict interlacing on the real line: by induction the
new second member divided by \(B'\) is positive at every root of
\(B\), hence \(A/B'<0\) there. The signs at infinity finish the
root count including the equal-degree case. The last pair starts
this induction with a positive constant and a positive-leading
linear polynomial or another positive constant. Positivity of
the coefficients of the original pair gives negativity of the roots.

Now let \(m>K-j\), and assume all assertions with earlier index
less than \(m\). In particular \(P_m\) has simple negative roots.
At any such root \(t=-j!b\), \(b>0\), write
\(C_i=P_i(t)/i!\), with zero extension to negative indices. Multiply
all entries by the same sign so that
\[
 C_m=0,\qquad C_{m-1},\ldots,C_{m-j}>0.                             \tag{1}
\]
Before the sign adjustment their signs all equal that of \(P_m'(t)\).
It suffices to prove \(C_{m+e}<0\) for \(1\le e\le j\), by the
same root count since the degrees are fixed by the block sizes.

The signs of \(C_{m-i}\) for \(1\le i\le m\) can be completed at
zeros so that sign changes are at least \(j\) positions apart. In
fact before the common adjustment take the sign to be \((-1)^r\)
where \(r\) counts roots strictly to the right of \(t\) in that row.
In increasing row order these counts are nondecreasing, with an
increase of at most one in any \(j\) steps, by the induction
hypothesis. This also holds for the zero padding by repeating the
sign of the constant row. Thus any prefix of signs ending with
a run of length \(a\) can be continued over the next \(j\) positions
by some number \(k\) of copies of the last sign, followed by \(j-k\)
copies of its opposite, where \(\max(0,j-a)\le k\le j\).

## A compact interval for the reciprocal mark

Here we use the original signs before (1). We prove that a root
requires \(0<w=1/b\le w_*\), where
\[
 w_*=\min\left(\frac{20}{13},
  \frac{j r^j}{c^{j-1}(1-r/((j+1)c))}\right),
 \qquad r=347/500,\qquad c=1-1/j.                                  \tag{2}
\]
First set \(x=17/20,\ \delta=1-x,\ \kappa=9/50\) and
\(D(z)=1-X(z)+bz^j Q(z)\). For \(b\le13/20\),
\[
 D(xz)/(1-z)=1+\delta z-\sum_{n\ge2} a_n z^n,\qquad a_n>0 .
\]
Indeed the coefficients \(a_n\) increase through \(n=j-1\), starting
with \(a_2=x+x^2/2-1>0\), then decrease to
\(X(x)-1-bx^j Q(x)>0\). For this last estimate use the first four
short terms and \(Q(x)\le1+(x/6)/(1-x/7)\).
Every nonconstant coefficient of
\((1-\delta z+\kappa z^2)D(xz)/(1-z)\) is nonpositive.
At degrees 2 and 3 this uses
\(\kappa\le a_2+\delta^2\) and \(\delta\kappa\le a_3-\delta a_2\).
At 4 use \(a_4\ge a_3\). For \(n\ge5\),
\(\delta a_{n-1}\le\kappa a_{n-2}\), since the positive increments
decrease before the change and \(\delta a_4<\kappa a_3\).
Inverting and multiplying by
\((1-\delta z+\kappa z^2)/(1-z)\) proves strict positivity of
all coefficients of \(1/D(xz)\).

For the second bound let \(X(\rho)=1,\rho>0\). The first four
terms at \(r\) give \(\rho<r\). Put
\(U_n=\rho^n C_n\) and \(W=[(1-X(\rho z))/(1-z)]U\), in generating
series notation. The convolution kernel has constant one and
coefficient at \(i\ge1\) bounded by \(\rho^i/(i+1)!\), by comparing
the short tail with \(X(\rho)\) termwise. We have \(W_0=U_0=1\)
and
\[
 W_n=W_{n-1}-b\rho^j\sum_{l\ge0}q_l\rho^l U_{n-j-l}.
\]
If \(b j r^j\le c^{j-1}(1-r/((j+1)c))\), induct on
\(W_n\ge cW_{n-1}\) and \(0<U_n\le W_n\).
The decrement is at most
\(b r^j c^{1-j}W_{n-1}/(1-r/((j+1)c))\), proving the first
assertion. Subtract the earlier terms from \(W_n\), using
\(\sum_{i\ge1}(r/c)^i/(i+1)!\le(r/(2c))/(1-r/(3c))<1\).
This proves (2).

## Bounding the backward recurrence

On a closed subinterval of \([0,w_*]\) choose a positive rational
scale \(R\) with \(R<j+1\). Use the abbreviations
\(p'_h=p_hR^h,\ q'_l=q_lR^l\). Choose a rational \(A\) with
\[
 A\ge\frac{1+X(R)}{1-\sum_{l\ge1}q'_l},\qquad
 \sum_{l\ge1}q'_l<1,\qquad H A<1,
 \quad L\le w/R^j\le H,\quad H>0.                                  \tag{3}
\]
The script verifies these bounds with a geometric tail, using the
first omitted ratio as an upper bound on all subsequent ratios.

In the orientation (1) set \(N=\sum_{h=1}^{j-1}R^{-h}C_{m-h}>0\)
and \(Y_i=R^{-i}C_{m-i}/N\).
Write \(Z_i=bR^jY_i\) and \(T_i=bR^jZ_i\). The available normalized
equations are
\[
 \begin{split}
  \sum_{h=1}^{j-1}p'_h Y_{i+h}-Y_i
      &=\sum_{l\ge0}q'_l Z_{i+j+l},\\
  \sum_{h=1}^{j-1}p'_h Z_{i+h}-Z_i
      &=\sum_{l\ge0}q'_l T_{i+j+l}.                               \tag{4}
 \end{split}
\]
These hold for \(0\le i<m\) by the row recurrence. First
\(|Y_i|\le1\) for all \(i\ge0\). Otherwise a maximum \(M>1\)
is attained at some \(j\le i\le m\). Use the first equation at
\(i-j\), multiplied by \(w/R^j\), to obtain
\(M\le[H(1+X(R))+\sum_{l\ge1}q'_l]M<M\).
Similarly, taking the maximum of \(|Z_i|\) on \(i\ge j\) in (4)
gives \(|Z_i|\le A\) there. The second equation now gives
\(|T_i|\le A^2\) on \(i\ge2j\).

Keep \(Y_1,\ldots,Y_K,\ Z_j,\ldots,Z_K\), and when needed
\(T_{2j},\ldots,T_K\). Put \(Y_0=0\). Each coordinate is in its
proved box, restricted to its weak sign wherever specified.
Impose (4) through \(i=K-j<m\), starting at \(i=0\) and \(i=j\)
respectively. Each omitted tail has absolute value at most
\(A^d\sum_{l>K-i-j}q'_l\) at levels \(d=1,2\).
For a successive pair \(U,V\) at the same index, with
\(U=(w/R^j)V,\ |V|\le A^d\), include
\[
 LV\le U\le HV \quad(V\ge0),
\]
with inequalities reversed for a negative sign. At unknown signs
use \(|U-(L+H)V/2|\le(H-L)A^d/2\).

## Two sign tests cover the full window

Let \(D_a=[z^a](1-X(z))^{-1}\), \(a\ge0\). Then
\[
                  D_{a-1}\le D_a\le2D_{a-1}\quad (a\ge1)
\]
by the recurrence, \(p_1=1\) and \(\sum p_h<2\).
For \(1\le k\le j\) put
\[
 S_k=\sum_{h=1}^{j-1-k} R^{h+1}p_{h+k}Y_h .
\]
Continue to use the common normalization in the \(Y\)'s, also for
indices before zero in the backward ordering. Solving the short
recurrence forward from the root gives
\[
 -\frac{R C_{m+e}}{N D_{e-1}}
 =\sum_{k=1}^{e}\frac{D_{e-k}}{D_{e-1}}
 \left(\sum_{i\ge j-k} R^{1+i-j}q_{i-j+k} Z_i-S_k\right),             \tag{5}
\]
In the inner
sum \(i=j-k+l\) corresponds to the old index \(m+k-j-l\).
In particular \(Z_0=0\), and \(Z_i\ge0\) for \(1\le i\le j\).
We have not included \(Z_1,\ldots,Z_{j-1}\) in the box because they
can be unbounded when \(w\) is small.

Keep \(Z_{j-1}\) at \(k=1\). For \(e\ge2\) keep additionally at least
\(Y_{j-2}/(2RH)\) from \(k=2\), since the direct term is \(Z_{j-2}/R\) with multiplier
at least \(1/2\). Discard the remaining terms with \(i<j\), all nonnegative.
For \(i\ge j\) the \(k=1\) term is \(q'_{i-j+1}Z_i\).
The coefficient from \(k\ge2\) is nonnegative and at most
\(q'_{i-j+1}/(i+1)\), by the geometric series with first ratio
\(1/(i+2)\). Let
\[
 U=\sum_{i=j}^K q'_{i-j+1}(1+\delta_i)Z_i,\qquad
 E=2A\sum_{l\ge K-j+2}q'_l+
 A\sum_{\substack{j\le i\le K\\\text{unknown sign}}}
                         \frac{q'_{i-j+1}}{i+1},
\]
where \(\delta_i=1/(i+1)\) at specified negative signs and zero
otherwise. The \(i\ge j\) part of (5) is bounded below by \(U-E\).
Consequently if any desired sign fails, then, in one of two cases,
\[
 \begin{split}
 Z_{j-1}+F_g&\le E,\\
 F_1&=U-S_1 &&(e=1),\\
 F_2&=U+Y_{j-2}/(2RH)-\sum_{k=1}^j S_k &&(2\le e\le j).               \tag{6}
 \end{split}
\]
The first lower bound for \(Z_{j-1}\) is \(Y_{j-1}/H\).
If the sign at \(2j-1\) is specified as negative, a second lower
bound comes from (4) at \(i=j-1\), dropping the nonpositive entry
\(T_{2j-1}\):
\[
 Z_{j-1}\ \ge\
 \sum_{h=1}^{j-1}p'_h Z_{j-1+h}
 -\sum_{l=1}^{K-2j+1}q'_l T_{2j-1+l}
 - A^2\sum_{l\ge K-2j+2}q'_l .                                     \tag{7}
\]
This is the only situation requiring the \(T\) variables. Both
lower bounds must satisfy (6) when applicable. In particular they
remain necessary inequalities on any closed interval touching \(w=0\);
there is no division by its left endpoint.

## Integer contradiction certificates

For each case in (6) the root node is the entire interval in (2)
with only the signs in (1) prescribed. A node may choose a rational
scale satisfying (3), split its interval at an interior rational
point, or extend its signs by one block as specified after (1).
At every leaf the preceding constraints have the form
\[
     Mx\ge d,\qquad a\le x\le b_0 .
\]
The data at that leaf consist of a sparse list of nonnegative integer
multipliers \(l\). The verifier requires the exact strict inequality
\[
  l^\top d >
     \sum_i\max\{a_i(l^\top M)_i,(b_0)_i(l^\top M)_i\}.              \tag{8}
\]
This contradicts feasibility. Interval endpoints and weak signs are
included. A leaf can stop before all signs are specified, since
unassigned signs were treated by outward bounds throughout.
All leaves have the required strict contradictions. This excludes
(6) and proves the induction, for arbitrarily large \(m\).

[verify_cone.py](cones/verify_cone.py) uses Python integers and rational
numbers only. It reconstructs the two trees' domains, verifies the
prefix, inequalities (2)–(4), the two cases (6) with (7), and every
combination (8). The optimizer used in [find_cone.py](cones/find_cone.py)
only proposes multipliers. Its status codes and real-number output
are not inputs to the proof. Run `python3 -B cones/verify_cone.py` from this directory
with assertions enabled. The [solver-free receipt](../verification/cones.log)
binds each certificate by its SHA-256 hash. The [search log](../verification/cone-regenerated.log)
records the optimizer versions. To search again, copy both scripts
to an empty directory and pass the desired integers to find_cone.py.
A different set of multipliers is valid if it passes the exact check.

The earlier [ordered window](ordered-sixty.md) lists the fixed-cutoff,
bounded-ratio and uniform eventual precedents. This proof uses the
univariate ordered recurrence at its original scale. It is specific
to exponent one.

For the lower cutoffs see also Bowen Zuo's full windows at
[two](https://github.com/AlexZander-666/ordered-partition-threshold-two),
[three](https://github.com/AlexZander-666/ordered-partition-threshold-three) and
[four](https://github.com/AlexZander-666/ordered-partition-threshold-four).
