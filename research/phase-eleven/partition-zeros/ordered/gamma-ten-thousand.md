# Full unit Gamma windows from cutoff 10,000

**Theorem.** Let \(j\ge10000\) and \(n\ge0\) be integers,
\(0<a\le1\), \(0\le\lambda\le a\). Choose the unique positive
\(\rho\) with \(X(1)=1\), taking \(\rho=1\) at \(\lambda=0\), where
\[
 X(z)=\sum_{h=1}^{j-1}\rho(\lambda\rho)^{h-1}z^h/h!,\qquad
 Q(z)=\sum_{i\ge0}\frac{j!(\lambda\rho)^i z^i}{(j+i)!}.
\]
The rows \([z^n](1-X(z)-y z^j Q(z))^{-a}\) have simple negative roots
and strictly interlace at every shift from one through \(j\), with
the later rightmost root farther right and the empty-root convention
for constants. At \(\lambda=a\) this
is the Gamma problem by \(y=t a^{j-1}\rho^j/j!\).

The proof lowers the sufficient cutoff in the [real interval method](gamma-direct.md)
from \(10^{100}\) to \(10000\). For \(a=1\) the
[ordered recurrence](ordered-sixty.md) already applies from sixty.
We use the [short propagation estimates](gamma-large.md) and make two changes.
A sum over one delay controls the exceptional weight at its first position.
For the long-run comparisons we keep the positive entries on a slightly
larger interval than the averaging interval. This gives a small factorial
tail in place of the boundary term at its left edge.

## Weights

Set \(y=-b\), \(b>0\). Use the notation of the real interval method,
with \(X\) here already evaluated at the scaled argument, and let
\(C_n=[z^n](1-X(z)+b z^j Q(z))^{-a}/d_n\), \(d_n=(a)_n/n!\).
For clarity set
\[
 \begin{gathered}
 x=\lambda\rho\le\min(.7,a),\quad p_h=[z^h]X,\quad
 P_i=\sum_{h>i}p_h,\quad W_n=\sum_{i\ge0}P_i C_{n-i},\quad
 \mu=\sum_iP_i,\\
 g_{n,h}=\frac{n-h+ah}{n}\frac{d_{n-h}}{d_n},\quad
 B_v=g_{j+v,j},\quad
 Q_{v,l}=([z^l]Q)g_{j+v,j+l}/B_v,\quad
 L_v=B_v\sum_{l=0}^v Q_{v,l} C_{v-l}.
 \end{gathered}
\]
Omit negative indices, and put \(C_0=1\).
The two recurrences at \(n\ge1\) are
\[
 C_n=\sum_{h=1}^{j-1}p_h g_{n,h} C_{n-h}-b L_{n-j},
 \qquad W_n-W_{n-1}=e_n-b L_{n-j},\quad
 e_n=\sum_{h=1}^{j-1}p_h(g_{n,h}-1) C_{n-h}.                        \tag{1}
\]
We use \(P_0=1\), \(P_i\le p_{i+1}/p_1\le1/(i+1)!\),
\(p_1=\rho\ge.69\), \(1\le\mu\le1.4\), \(1\le g_{n,h}\le h\),
\(g_{n,1}=1\) and
\[
 B_v\ge1,\quad B_v\le1+j/v\ (v>0),\qquad
 1\ge B_{v+1}/B_v\ge(v+a)/(v+1),\qquad B_0/j\le e^{a^2}j^{-a}.
\]
An improved mass bound is
\[
                            \sum_{v=0}^{j-1} B_v\le2j.               \tag{2}
\]
Indeed the part \(v d_v/((v+j)d_{v+j})\) of each term is at most
one, and the other part is at most \(a d_v/d_j\), because
\(m d_m\) increases. Now \(a\sum_{v<j}d_v=j d_j\).

Put \(\delta=a/10\), \(E_0=1\), and
\[
 E_m=\sum_{l=0}^{m-1}\delta^l|C_{m-l}|+\delta^{m-1}|C_0|\quad(m\ge1).
\]
The coefficient \(Q_{v,l}\le(2a/j)^l\), with a factor \(1/a\)
allowed when \(l=v\ge1\), so \(Q_{v,l}\le(2/j)^l\).
The absolute contribution from before \(m\) in \(L_{m+k}/B_{m+k}\)
is at most \((2/j)^k(20/j)E_m\). The contribution from indices at or
before \(m\ge1\) is at most \((2/j)^k E_m\).
These bounds hold also after dividing by a nonzero coefficient and
starting there with the remaining length.

We need the following numerical refinement for \(n\ge j\):
\[
 \sum_h p_h(g_{n,h}-1)\le1.2/n^2,\qquad
 \sum_h h2^h p_h(g_{n,h}-1)\le 82/n^2.                              \tag{3}
\]
For \(h\le n/4\), the successive quotient
\[
 g_{n,l+1}/g_{n,l}=1+\frac{a(1-a)l}{(n-l-1+a)(n-l+al)}
\]
gives \(g_{n,h}\le \exp(2 h^2/(9 n^2))\le 1+h^2/(2n^2)\).
Now \(\sum h^2p_h\le(1+x)\mu\le2.38\) and
\(\sum h^3 2^h/h!=22e^2\). For \(h>n/4\), multiply the larger
weighted sum by \(n^2\) and bound its tail by
\(16\sum_{h>2500} h^4 2^h/h!<.001\).
The unforced sequence \(b=0\) ranges from \(.69\) to \(\mu\).
A unit impulse in the short recurrence at any position at least
\(j\) propagates through its first \(j\) entries with multipliers
between \(.69\) and \(1.001\), using \(e^{1.2/j}<1.001\) for the upper
bound and the ordered renewal estimate for the lower one.

## Low marks and induction

For \(jb\le.1\) all entries at nonnegative indices are positive.
Induct simultaneously on \(0<C_n\le W_n\) and \(W_n\ge.6 W_m\)
for \(0\le m<n\le m+j\).
For these \(m,n\) each delayed position \(v=i-j\ge0\) with
\(m<i\le n\) belongs to \([m-j+1,m]\). Thus
\(C_{v-l}\le.6^{-1-\lceil l/j\rceil}W_m\) at nonnegative indices,
giving \(L_v\le1.7 B_v W_m\) by summing the geometric series.
All short errors are nonnegative. By (2) and monotonicity of \(B\)
the total decrement is at most \(3.4 jb W_m\le .34 W_m\).
This gives the comparison, and
\(C_n\ge(1-.4/.6)W_n>0\) follows by subtracting the earlier terms.

Let \(jb>.1\). Start the first run at zero with positive sign. At the
first later entry of opposite sign or value zero start the next run and
reverse the sign in either case. For a run beginning at \(s\), multiply
the entire sequence by its sign, so that this run is nonnegative.
Write \(g=s+j-1\). Our induction for noninitial runs asserts
\[
 \begin{split}
 &C_s\ge0,\quad C_{i+1}>0,\quad C_{i+1}\ge .4 C_i,\quad E_i\le50 C_{i+1}
                                                  &&(s\le i<g),\\
 &C_l\ge .5 C_i                                &&(s\le i\le l\le g).
 \end{split}                                                         \tag{4}
\]
If \(C_s=0\) then also \(C_{s+j}>0\).
For the initial run use the bounds \(.69\le C_i\le1.4\) through
\(g\), yielding the first line of (4) and \(C_i\le2.1C_l\) instead
of the second line.

Consider a run satisfying these assertions. An infinite run needs no
further induction. Otherwise let \(t\) be its last index, and
\(u=t+1-j\). Our goal on this run is
\[
       C_{i+1}\ge .4 C_i,\qquad E_i\le50 C_{i+1}
                                 \quad(s\le i\le u+1).               \tag{5}
\]
The history inequality propagates from the ratio, since
\(E_i=|C_i|+\delta E_{i-1}\) for \(i\ge2\).
For \(u\le g-2\) (5) already holds. The next three sections deal
with \(u\ge g-1\), so \(t\ge g+j-2\).

## Growth and short errors on a long run

Let \(H_v=\sum_{i=0}^{\min(v-s,j-2)} P_i C_{v-i}\)
for \(s\le v\le t\). Thus \(H_v=W_v\) for \(v\ge g\).
The initial growth comparisons give \(H_i\le2.1 H_l\)
for \(s\le i\le l\le g\), termwise. We have \(L_v>0\) for
\(s+1\le v\le t\). Indeed the tail strictly before \(s\)
at \(v=s+1\) costs at most \((2/j)(20/j)E_s<C_{s+1}\)
in units of \(B_v\). Farther along, the same comparison starting
at the coefficient with entry \(C_{s+1}\) gives
\(L_v\ge B_v C_v\) for \(v\ge s+2\) through \(t\).

Put \(r=\lfloor j/5\rfloor\), \(q=.01\), and
\(R=\sum_{i=s}^{g-3}B_i C_i\).
The total absolute contribution before \(s\) in all \(L_i\)
with \(i\ge s\) is at most \(.001 R\).
Indeed it vanishes if \(s=0\), and otherwise \(B_i\le2\),
\(E_s\le50 C_{s+1}\), and \(R\ge (j-4) C_{s+1}/2\).
Writing \(M=\max_{g\le i\le\min(g+j,t)}W_i\), the total of the
nonnegative short errors on these steps after \(g\) is at most
\(.0003 M\), by (3) and \(C_i\le2.1W_g\) at \(s\le i\le g\).
Hence
\[
 M\le W_g+.0003 M+.001 bR,\qquad
 bR\le W_g+.0003 M+.001 bR
\]
by (1), using the step through \(g+j-3\) for the latter bound.
Thus \(M,bR\le1.01 W_g\).

In particular
\[
                  .10 W_g\le W_{g+h}\le1.01 W_g
                                   \qquad(0\le h\le2r+1).            \tag{6}
\]
For \(s>0\), the first \(h\) terms in \(R\) carry at most the
fraction \(4h/(4h+j-3-h)<.74\) by comparing each remaining
entry with the earlier ones via (4) and \(1\le B_i\le2\).
The corresponding sum of \(L_i\) is at most
\((.74/(1-2/j)+.001)R\), by monotonicity of \(B\).
For \(s=0\), \(W_{g+h}\ge W_g-3jb\) by (2) and the initial
short bounds. Also \(W_{g+h}\ge .40jb-.001 W_g\) by summing
the remaining steps through \(g+j-3\), each corresponding to
\(L_i\ge .69\). Together they prove (6).

We will use the following consequence of (3). Whenever
\(g+1\le v\le t\) and
\[
         C_{v-i}\le500\cdot 2^i W_v\qquad(1\le i\le j-2),            \tag{7}
\]
we have, putting \(w=\min(t,v+j)\),
\[
        \max_{v\le n\le w}W_n\le1.001 W_v,\qquad
                       \sum_{i=v+1}^{w}e_i\le.001 W_v .              \tag{8}
\]
Indeed with the maximum denoted by \(M_v\), short errors involving
positions at or after \(v\) cost at most \(1.2 M_v/j\). At lag
\(h\) at most \(h\) steps involve earlier positions, contributing
in total over the lags at most \(500\cdot82 W_v/j^2\).
Here the quotient estimate proving (3) was termwise and uniform
for \(n\ge j\). The delayed terms are nonnegative, so (1) proves
(8). At \(v=g\) the bound on the sum of errors in (8) was already
shown above.

## A comparison over a fifth of one delay

We claim
\[
            H_{v+l}\ge q H_v\qquad(s\le v\le u-1,\quad0\le l\le r).
                                                                       \tag{9}
\]
It holds for \(v\le g+r\) by (6) and the growth comparisons.
Suppose a first failure starts at \(m>g+r\).
For \(g+1\le v\le m\) the comparisons at earlier starting
indices imply
\[
 C_{v-i}\le H_{v-i}\le q^{-\lceil i/r\rceil}H_v
                        \le100\cdot2^i W_v\quad(1\le i\le j-2).
\]
Thus (8) holds at each such \(v\).
Put \(p=m+1-j>s+r\). Since \(m+j\le t\), summing (1) before and
after the failure gives
\[
 b\sum_{i=p}^m L_i\le 1.001 W_m,\qquad
 b\sum_{i=p}^{p+r-1}L_i>(1-q) W_m .                                  \tag{10}
\]
The final \(r\) positions through \(m\) have
\(H_i=W_i\ge .99 W_m\) by (8). Compare these with the entries of
\(C\) from \(p+r\) onward. The part from before \(p+r\) is at lag
at least \(j-2r\) and has total weight below \(.001 W_m\).
For details, at \(i=m-h\), \(0\le h<r\), an omitted index with
lag \(l\) has \(l\ge j-2r\ge3r\). Backward comparison to \(m\)
gives \(C_{m-h-l}\le100\cdot2^{h+l} W_m\le100\cdot4^l W_m\).
Therefore the entire omitted amount is bounded by
\[
 100 W_m\sum_{l\ge32}l 4^l/(l+1)!<.001 W_m .
\]
Each retained entry has total weight at most \(\mu\).
Consequently
\[
 .011 W_m>b\sum_{i=p+r}^m L_i
 \ge b\sum_{i=p+r}^m C_i\ge b(.99 r-.001)W_m/\mu .
\]
But \(bj>.1\), \(j\le5r+4\), \(r\ge2000\) and \(\mu\le1.4\).
This contradiction proves (9).

## A one-step estimate

For \(g\le m\le u+1\) and \(p=m+1-j\) we show
\[
                       bL_p\le(p_1-.4)W_m .                          \tag{11}
\]
We have (8) for \(g+1\le m\le u\) by (9). At \(m=u+1>g\),
first prove (11) at \(u\). Then \(W_{u+1}\ge.4W_u\) by (1).
Compare the earlier entries to \(W_u\) by (9) and then to
\(W_{u+1}\) by this last bound. This proves (7), and hence (8),
at \(m=u+1\). At \(m=g\) only the short-error estimate of (8)
is needed.

First take \(p\ge s+r\). We have \(m+r\le t\), so
\(b\sum_{i=p}^{p+r-1}L_i\le1.001 W_m\).
By (9), \(H_{p+h}\ge q H_p\) for \(0\le h<r\).
Use only \(32\le h<r\) and keep the entries from \(p\) onward
in the definition of \(H_{p+h}\). The omitted contribution is at
most \(.001 H_p\) in total. Indeed at lag \(l>h\) the entry
from this run is at most \(100\cdot2^{l-h}H_p\), and one sums
the same factorial tail as above. Therefore
\[
 ((r-32)q-.001)H_p
    \le \mu\sum_{i=p}^{p+r-1}C_i
    \le \frac{1.001\mu W_m}{b B_{p+r-1}} .
\]
The backward comparison also gives \(E_p\le150 H_p\):
the geometric sum is at most \(100 H_p/(1-2\delta)\), and
the earlier tail is at most
\(\delta^{p-s}50\cdot100\cdot2^{p-s}H_p\) for \(s>0\).
At \(s=0\) include the exceptional weight of \(C_0\) directly.
Thus \(L_p\le1.3 B_p H_p\). Moreover
\(B_p/B_{p+r-1}\le(p+r-1)/p\le2\).
These inequalities give \(b L_p<.29 W_m\), as required.

For \(s>0\) and \(p<s+r\), every entry between \(s\) and \(p\)
is at most \(2R/(j-r-4)\), so
\[
 L_p\le \frac{4R}{(j-r-4)(1-2/j)}+\frac{40}{j}\cdot50 C_{s+1}.
\]
Use \(C_{s+1}\le 2R/(j-4)\), (6), and \(bR\le1.01 W_g\).

Finally take \(s=0\), \(0\le p<r\). The step through \(g+j-3\)
and the short-error bound give
\[
 b\left(L_p+\sum_{i=p+1}^{g-3} L_i\right)\le1.001 W_m .
\]
Each later term is at least \(p_1\) by renewal comparison.
At \(p=0\) use \(L_0=B_0\); at \(p>0\) use
\(L_p\le1.41 B_1\), where \(B_1/B_0=(1+aj)/(j+a)\).
Here are bounds for the three shape ranges:
\[
 \begin{array}{c|ccc}
       &a\le.1&.1<a\le.3&.3<a\le1\\ \hline
 p_1\text{ lower bound}&.95&.85&.69\\
 B_0/j\text{ upper bound}&1&.41&.071\\
 B_1/j\text{ upper bound}&.13&.13&.13
 \end{array}
\]
Indeed \(p_1\ge x/(e^x-1)\ge1-x/2\) by the exponential series,
and \(e^{a^2}j^{-a}\) decreases with \(a\). For \(p=0\) the
remaining sum contains \(j-4\) terms, and for \(p>0\) at least
\(j-r-4\) terms. Substituting these bounds gives (11) in all cases.

By \(p_h\ge p_1 P_{h-1}\) and (1), (11) implies
\(C_{m+1}\ge .4 W_m\ge .4 C_m\), proving (5).

## The transition to the next run

These arguments now apply to all finite runs, since (5) already
held for shorter runs. Put \(s'=t+1=u+j\), \(A=C_{u+1}>0\) and
\(F=b B_{u+1} A\). By (5), for \(0\le l\le u-s\),
\[
 C_{u-l}\le 2.5^{l+1}A,\qquad E_{u-l}\le50\cdot2.5^l A,\qquad
 |L_{u-l}|\le2.6\cdot 2.5^l B_{u-l} A .                              \tag{12}
\]
Also \(B_{u-l}/B_{u+1}\le(l+2)/a\) by the adjacent quotient bound,
using \((u+1)/(u-l)\) when \(u-l>0\).
As \(C_{t+1}\le0\),
\[
 .69 W_t\le b L_u\le5.2 F/a .
\]
Summing (1) backwards through \(g\) gives
\[
 C_{t-h}\le W_t+b\sum_{l=1}^h|L_{u-l}|
    \le (F/a)\left(7.54+2.6\sum_{l=1}^h(l+2)2.5^l\right)
           \qquad(t-h\ge g).
\]
This uses nonnegativity of the short errors in this range.
Earlier terms through \(s\) are bounded by \(2.1 C_g\).
Consequently
\[
 E_t\le \frac{2.1 F}{.9 a}
      \left(7.54+2.6\Big(\frac{.25}{.75^2}+\frac{.5}{.75}\Big)\right)
          +\delta^{j-2}E_u\le25 F/a .                                \tag{13}
\]
The last summand covers the pre-run history and the exceptional
weight at zero if \(s=0\). It costs at most
\(500j\,10^{2-j} F/a\) by \(E_u\le50 A\) and \(jb>.1\).
The factor \(j\,10^{2-j}\) decreases for \(j\ge32\).

Write \(Y_i=-C_{s'+i}\). For \(0\le k<j\), the short recurrence
for the new run is driven by
\[
 f_k=bL_{u+k}-S_k,\qquad
 S_k=\sum_{1\le h<j-k}p_{h+k}g_{s'+k,h+k} C_{s'-h}.
\]
We have \(f_0=Y_0\ge0\), \(S_0\le bL_u\), and
\[
        S_k\le(1+k/j)\frac{x^k}{(k+1)!}S_0 .
\]
The latter holds by comparing corresponding terms, using
\(d_{s'}/d_{s'+k}\le(s'+k)/s'\) and
\((s'-h+a(h+k))/(s'-h+ah)\le1+k/s'\).
For \(k\ge1\) the total cost from strictly before \(u\) in the
terms \(bL_{u+k}\) is at most
\((20/j)50 (2/j)/(1-2/j)\cdot F<.000021F\).

We claim
\[
 \begin{split}
 f_1&\ge .089 F,\qquad f_2\ge .186 F,\\
 \sum_{k=3}^{j-1}f_k^-&\le .045 F,\qquad
 \max_{3\le k<j}f_k^-\le .038 F ,
 \end{split}                                                         \tag{14}
\]
where \(f^- =\max(0,-f)\).
Here are the details, writing \(Z=S_0/F\).
The leading contribution to \(bL_{u+1}/F\) is one. Write
\(Z_2=B_{u+2}C_{u+2}/(B_{u+1}A)\) for that to \(bL_{u+2}/F\).

* If \(u=0\), then \(A=\rho\), \(Z\le1/(a\rho)\),
  \(x Z\le1\), \(x^2 Z\le.7\), \(Z_2\ge.69/2\).
* If \(1\le u\le j-3\), the preceding run is initial. Here
  \(C_u/A\le1/.69\) and
  \(L_u/(B_u A)\le C_u/A+(20/j)E_u/A\le1/.69+.1<1.55\).
  Multiplying by \(B_u/B_{u+1}\le2/(1+a)\) gives
  \(Z\le 3.1/(1+a)\). Thus \(x Z\le1.55\),
  \(x^2 Z\le3.1\cdot.35\), \(Z_2\ge(2/3)\cdot.69\).
* If \(u\ge j-2\), (12) gives
  \(Z\le2.6(1+1/(j-2))<2.601\), and (5) gives
  \(Z_2\ge .4(1-1/(j-1))>.3999\).

In all three cases \((x/.7)^3 Z\le2.601\); in the middle case
maximize \(x^3/(1+x)\) at \(.7\).
Now apply the bound on \(S_k\). For \(k\ge3\) the sum and maximum
of \((1+k/j).7^k/(k+1)!\) are below \(.017\) and \(.0144\),
respectively. These estimates give (14).

Let \(G_i=\sum_{k=0}^i f_k^+\). The short impulse bounds imply
\[
                 .52 G_i\le Y_i\le1.001 G_i\qquad(0\le i<j).
\]
There are no negative forcings before step three, and thereafter
\(G_i\ge.275 F\) and \(.69 G_i-1.001\cdot.045 F\ge.52G_i\).
Thus \(Y_i\ge Y_l/2\) for \(0\le l\le i<j\) with positivity
after the first entry. Also \(Y_i\ge.69Y_{i-1}\) at steps one
and two, and \(Y_i\ge.69Y_{i-1}-.038F>.4Y_{i-1}\) thereafter.
Equation (13) gives \(E_{s'}\le Y_0+2.5 F\), while
\(Y_1\ge.69Y_0+.089F\). Thus \(E_{s'}\le50Y_1\) and
the remaining history bounds propagate as above.

If \(Y_0=0\), the term with index \(j-1\) in \(L_{s'}\)
has entry \(A\) in the old sign. Its subsequent absolute tail,
after removing its coefficient if nonzero, is bounded by
\((2/j)E_u\le(100/j)A\) for \(u\ge1\), or by \(2/j\)
for \(u=0\), when \(A=\rho\ge.69\).
If the coefficient is zero the tail is zero as well.
Thus \(L_{s'}\ge0\) in the old sign. The new short contribution
at age \(j\) is strictly positive, giving \(Y_j>0\).
This completes the induction.

Every zero at a nonnegative index is therefore followed by \(j\)
strictly signed entries. At fixed \(a\), start at \(\lambda=0\);
after division by \(d_n\) the rows satisfy the weighted rod recurrence
with positive weights \(g_{n,j}\). The [rod induction](ordered-sixty.md#transfer-to-the-next-run)
applies verbatim with these positive weights in the sum.
For each fixed pair at an allowed shift vary \(\lambda\) from zero to
the desired value. The degrees remain fixed, the coefficients vary
continuously, and the leading and constant terms stay positive.
At a first loss of strict directed interlacing a repeated root of
one member would trap a root of the other, so a common negative
root would be necessary. The sign theorem excludes this and proves
the assertion.
