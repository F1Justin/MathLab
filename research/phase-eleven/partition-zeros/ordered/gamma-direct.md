# An explicit all-row, all-shift cutoff for the unit Gamma triangle

**Theorem.** Let \(j\ge10^{100}\), \(0<a\le1\), and \(0\le\lambda\le a\).
With \(\rho>0\) the unique solution of \(X(\rho)=1\), the rows
\[
 [z^n]\big(1-X(\rho z)-y z^j U_j(\lambda\rho z)\big)^{-a},
 \qquad X(v)=\sum_{h=1}^{j-1}\lambda^{h-1}v^h/h!,
 \qquad U_j(v)=\sum_{r\ge0}j!v^r/(j+r)!
\]
have simple negative roots for every \(n\ge0\) and strictly interlace
with the directed orientation for every shift \(1,\ldots,j\). This gives
the unit Gamma interval by \(\lambda=a\), including the ordered point.
Constant starting rows have empty root lists.

The numerical size of the cutoff allows one coarse bound on the first
delayed coefficient when \(a\ge.05\). All estimates are on a real
recurrence. The sign after a zero is controlled by looking back one
delay. In a long interval of one sign, we prove that over a fixed
fraction of a delay the amplitude retains a fixed proportion of its
earlier value, provided that a full delay still remains.

## Recurrence and estimates

Set \(y=-b\) with \(b>0\). Use
\(d_n,C_n,g_{n,h},B_v,Q_{v,r},L_v,W_n,e_n,E_n\) from
[the variable-coefficient calculation](gamma-large.md), so
\(C_n\) denotes the displayed row evaluated at \(-b\) and divided by
\(d_n=(a)_n/n!\). We use only the algebraic and short propagation
estimates there and the elementary coefficient bounds (2) in
[the ordered recurrence](uniform.md), all independent of the mark.
In particular put
\[
 x=\lambda\rho\le\min(.7,a),\quad p_h=\rho x^{h-1}/h!\quad(1\le h<j),
 \quad P_i=\sum_{h>i}p_h,\quad \mu=\sum_i P_i .
\]
Then \(p_1\ge.69\), \(P_0=1\), \(P_i\le p_{i+1}/p_1\le1.45/(i+1)!\),
\(1\le\mu\le1.4\), \(\sum iP_i\le.5\).
At \(n\ge1\) the two recurrences are
\[
 \begin{split}
 C_n&=\sum_{1\le h<j} p_h g_{n,h} C_{n-h}-b L_{n-j},
      &g_{n,h}&=\frac{n-h+ah}{n}\frac{d_{n-h}}{d_n},\\
 W_n-W_{n-1}&=-b L_{n-j}+e_n,
      &W_n&=\sum_{i=0}^{j-2}P_i C_{n-i},\\
 e_n&=\sum_{1\le h<j}p_h(g_{n,h}-1)C_{n-h},
      & L_v&=B_v\sum_{l=0}^v Q_{v,l} C_{v-l}.
 \end{split}                                                       \tag{1}
\]
Negative indices are omitted. The short weights are at least one,
with \(g_{n,1}=1\). For \(n\ge j\) we use
\[
 \sum p_h(g_{n,h}-1)\le100/n^2,\qquad
 \sum 2^h p_h(g_{n,h}-1)\le10^4/n^2 .                               \tag{2}
\]
For the second bound the proof of the first gives
\(4\sum_{h\ge1}(h^2+h^3)2^h/h!<10^4\) after multiplication by \(n^2\).
A unit impulse at any index at least \(j\) propagates under the short
recurrence through its first \(j\) positions with multipliers between
\(.69\) and \(1.001\). The unforced initial sequence with \(C_0=1\)
has values in \([.69,1.4]\).

The delayed weights satisfy
\[
 B_v=g_{j+v,j}\in[1,j],\quad
 1\ge B_{v+1}/B_v\ge(v+a)/(v+1),\quad B_v\le1+j/v\quad(v>0).
                                                                    \tag{3}
\]
In addition,
\[
             \sum_{v=0}^{j-1}B_v\le 4j,\qquad B_0/j\le e^{a^2}j^{-a}. \tag{4}
\]
For the sum use \(B_v\le(v/j+a)d_v/d_{2j}\),
\(v d_v\le j d_j\) and \(a\sum_{v<j}d_v=j d_j\), with
\(d_j/d_{2j}\le2\). The bound at zero follows from
\(B_0=j/\prod_{i=1}^{j-1}(1+a/i)\) and
\(\log(1+a/i)\ge a/i-a^2/(2i^2)\), since
\(\sum_{i=1}^{j-1}1/i\ge\log j\) and \(\sum_{i\ge1}i^{-2}<2\).
The upper bound decreases with \(a\) on \([0,1]\). Thus for
\(a\ge.05\) it is at most \(1.01\cdot10^{-5}\).
We have \(Q_{v,0}=1\) and
\(0\le Q_{v,l}\le(2a/j)^l\) for \(l<v\), with one extra factor
\(1/a\) allowed at \(l=v\). In particular \(Q_{v,l}\le(2/j)^l\)
for every \(l\). These same bounds hold for an additional number
of steps in the sum, starting at any term and replacing \(v\) by the
remaining length. Define
\[
 \delta=a/10,\qquad E_0=1,\qquad
 E_m=\sum_{i=0}^{m-1}\delta^i|C_{m-i}|+\delta^{m-1}|C_0|\quad(m\ge1).
\]
Thus in \(L_{m+k}/B_{m+k}\) the absolute contribution from positions
strictly before \(m\) is at most
\[
                  (2/j)^k(20/j)E_m .                               \tag{5}
\]
For positions at or before \(m\ge1\) it is at most \((2/j)^k E_m\).
These are the tail estimates of the variable-coefficient calculation.

## Positivity and the sign runs

If \(jb\le.001\), all entries are positive. Induct on
\(0<C_n\le W_n\) together with \(W_n\ge.9 W_m\) whenever
\(0\le m<n\) and \(n-m\le j\).
For such \(m\), every delayed index \(v=i-j\ge0\) with
\(m<i\le n\) belongs to \([m-j+1,m]\). The induction hypothesis gives
\(C_{v-l}\le (.9)^{-1-\lceil l/j\rceil} W_m\) when the index is
nonnegative. The geometric tail gives \(L_v\le2B_v W_m\). By (4)
and monotonicity of \(B\), the total negative contribution is at most
\(8jb W_m\), and the errors in (1) are nonnegative.
This proves the comparison. Now
\(C_n\ge(1-.4/.9)W_n>0\) by subtracting the earlier terms in \(W_n\).

Suppose \(jb>.001\). Begin at zero with positive sign. Start the next
run at the first opposite sign or zero, reversing the sign in both
cases. In a run starting at \(s\), choose that run's sign as positive
by multiplying the entire sequence by it. For each noninitial run we
prove, with \(K=10^{20}\),
\[
 \begin{split}
 C_s&\ge0,\quad C_{s+i}>0,\quad C_{s+i}\ge C_{s+i-1}/2,
 \quad E_{s+i-1}\le K C_{s+i}          &&(1\le i<j),\\
 C_{s+l}&\le2 C_{s+i}                  &&(0\le l\le i<j).
 \end{split}                                                        \tag{6}
\]
If \(C_s=0\), we prove in addition \(C_{s+j}>0\).
For the initial run use \(.69\le C_i\le1.4\) and
\(C_i\ge.69 C_{i-1}\) through \(i=j-1\).
Thus the last comparison holds with \(2.1\) in place of two at
the initial run, and its history bound is immediate.

Assume the comparisons at the start of a run. If it never ends there
is nothing further to prove. Otherwise write
\[
       t=\text{last index of this run},\qquad g=s+j-1,\quad u=t+1-j .
\]
The next start is \(t+1\). We first treat long runs, \(u\ge g-1\),
and return to the shorter ones at the induction step.

## The first part of a long run

Write
\[
 H_v=\sum_{i=0}^{\min(j-2,v-s)}P_i C_{v-i}\qquad(s\le v\le t).
\]
Through \(g\) we have \(C_v\le H_v\le2 C_v\), and from \(g\)
onward \(H_v=W_v\). For \(s+1\le v\le t\), \(L_v>0\).
At \(v=s+1\) the older tail in (5) costs at most
\((2/j)(20/j)K C_{s+1}\) after removing \(B_v\).
For \(v\ge s+2\) apply this estimate starting at the term
with index \(s+1\) by the additional-step bound, obtaining
\(L_v\ge B_v C_v\).

Let \(r=\lfloor j/64\rfloor\), \(q=10^{-7}\), and
\(R=\sum_{i=s}^{g-3} B_i C_i\). The sum of all absolute contributions
to \(L_v\) from before \(s\), for \(v\ge s\), is at most
\(10^{-50} R\): it vanishes at the initial run, and otherwise (5),
\(B_v\le2\), and \(E_s\le K C_{s+1}\) suffice.
For \(M=\max_{g\le i\le\min(t,g+j)}W_i\), the sum of the nonnegative
short errors on the first \(j\) steps after \(g\) within the run
is at most \(10^{-50}M\) by (2), (6).
Using \(t\ge g+j-2\) we obtain
\[
 M\le W_g+10^{-50}(bR+M),\qquad
 bR\le W_g+10^{-50}(bR+M).
\]
The second bound follows by summing through \(g+j-3\).
In particular \(M,bR\le1.01W_g\).

For a noninitial run, the first \(2r+1\) terms from \(s\) have
total \(C\)-mass at most \(2(2r+1)R/(j-2r-4)<.07R\) by (6).
Since \(B_v\le2\), their absolute \(L\)-mass is at most \(.15R\),
including the older tail. Consequently
\(W_{g+i}\ge.8W_g\) through \(0\le i\le2r+1\).
For the initial run, \(R\ge.68j\) and \(1\le W_g\le1.96\),
so \(jb\le3\). Here we use both the entire delayed mass bound (4)
and the mass still to come. For \(0\le i\le2r+1\),
\[
 W_{g+i}\ge W_g-6jb,\qquad
 W_{g+i}\ge .65jb-10^{-50}W_g\cdot 2.
\]
Indeed the later delayed entries through \(g-3\) each contribute
at least \(.69\) in \(L\), and the earlier entries give at most
\(1.4(1+4/j)\sum_{v<j}B_v\). Thus in all cases
\[
            .09 W_g\le W_{g+i}\le1.01 W_g\quad(0\le i\le2r+1).       \tag{7}
\]

## A fixed fraction of one delay

We prove
\[
       H_{v+l}\ge q H_v\qquad(s\le v\le u-1,\quad0\le l\le r).      \tag{8}
\]
The growth bounds and (7) give this through \(v=g+r\).
Consider a first failure at \(m>g+r\).
For any \(g+1\le v\le m\), the previous comparisons imply
\[
 C_{v-i}\le H_{v-i}\le q^{-\lceil i/r\rceil}W_v
                          \le q^{-1}2^i W_v\quad(1\le i\le j-2),
\]
whenever the index is at least \(s\). This also holds one position
farther back at \(i=j-1\) if needed.
Put \(M_v=\max_{v\le n\le\min(v+j,t)} W_n\).
By (2) the sum of the short errors in these next at most \(j\)
steps is at most \(10^4 M_v/(qj)\). All delayed entries are
nonnegative there. Hence
\[
       M_v\le1.000001 W_v,\qquad
       \sum_{i=v+1}^{\min(v+j,t)}e_i\le10^{-20}W_v.                 \tag{9}
\]
The same conclusion holds whenever the comparisons through \(v-1\)
are available.

Write \(p=m-j+1\ge s+r\), and \(M'=\max_{p\le i<p+r}H_i\).
Then \(m+j\le t\), and the failure implies
\[
 b\sum_{i=p}^m L_i\le(1+10^{-20}) W_m,\qquad
 b\sum_{i=p}^{p+r-1} L_i>(1-q) W_m .                                \tag{10}
\]
In particular the delayed mass still available after the first
block satisfies
\[
              b\sum_{i=p+r}^m L_i<(q+10^{-20}) W_m .                \tag{11}
\]
Here are the boundary estimates for passing to sums of \(H_i\).
By the earlier comparisons,
\[
 H_{p-l}\le q^{-\lceil l/r\rceil} H_p\le q^{-1}2^l H_p
       \quad(0\le l\le p-s),\qquad E_p\le 10^8 H_p .                \tag{12}
\]
For the latter, bound the current run by the geometric series and
the rest by \(\delta^{p-s} E_s\le10^{s-p}K q^{-1}2^{p-s} H_p\)
when \(s>0\). At \(s=0\) count the exceptional weight of \(C_0\)
directly using \(\delta^{p-1}\).
Thus for every interval beginning at \(p\) and ending at \(l\le m\)
we have
\[
 \sum_{i=p}^l H_i\le \mu\sum_{i=p}^l L_i/B_l+10^9 H_p .               \tag{13}
\]
Indeed \(L_i\ge B_i C_i\ge B_l C_i\), and the earlier boundary costs
at most \(q^{-1} H_p\sum_{d\ge1}2^d\sum_{i\ge d}P_i<10^9 H_p\)
by the factorial bound on \(P_i\).
In particular (13) works for any new starting position \(p\ge s+2\)
once (8) holds at the preceding positions: only the first inequality
of (12) and positivity of the delayed contributions are needed there.
The same comparison, with \(\mu\sum C_i\) on the right, gives
\[
              \sum_{i=p}^l H_i\le\mu\sum_{i=p}^l C_i+10^9 H_p .     \tag{14}
\]

The maximizing position of \(M'\) and the next \(r-1\) positions
have \(H_i\ge q M'\) by previous comparisons. By (10), (13),
\[
       qr M'\le \sum_{i=p}^m H_i\le1.41 W_m/b+10^9 M',
       \qquad M'\le 2 W_m/(qrb).                                   \tag{15}
\]
The last \(r\) positions ending at \(m\) satisfy
\(H_i=W_i\ge .99 W_m\) by (9), and lie strictly after the first
block. To measure how much delayed mass remains after the first
block, use the sum of \(H_i\) on those last \(r\) positions:
\[
 \sum_{i=p+r}^{m}C_i
 \ge \frac{.99 r W_m -10^9 M'}{\mu}.                               \tag{16}
\]
Indeed the contribution to the sum of \(H_i\) on the last \(r\)
positions from indices preceding \(p+r\) is at most
\(M'\sum iP_i+q^{-1}H_p\sum_{d\ge1}2^d\sum_{i\ge d}P_i
<10^9 M'\), by (12) and \(C_i\le M'\) on the first block.

Now (11) gives directly
\[
 q+10^{-20}>\frac{b}{W_m}\sum_{i=p+r}^m L_i
 \ge\frac{.99br-2\cdot10^9/(qr)}{\mu}.
\]
This is impossible since \(br>.001/65\), \(j\ge10^{100}\) and
\(\mu\le1.4\). This proves (8).

## Values one delay before a change of sign

For \(g\le m\le u+1\) put \(p=m-j+1\).
Except when \(s=0,\ a<.05,\ m<g+r/2\), we have
\[
                     b|L_p|\le.001 W_m.                             \tag{17}
\]
If \(p\ge s+r\), (12) applies. Its use needs only comparisons
starting strictly before \(p\), available by (8).
The interval \([p,p+r-1]\) has \(H_i\ge qH_p\) by (8).
Also \(m+r\le t\), and (9) holds for \(m\le u\).
For the only extra index \(m=u+1\) in this case, we will use the
lower bound on \(W_m=W_{u+1}\) from the step at \(u\).
First apply this argument at all \(m\le u\):
\[
 qrH_p\le \mu\frac{1.01 W_m}{b B_{p+r-1}}+10^9 H_p
\]
by (9) and (13). Here the interval comparison in (13) uses only
positions from \(p\) through \(p+r-1\).
Since \(B_p/B_{p+r-1}\le (p+r-1)/p\le 2\) by (3),
and \(|L_p|\le1.001 B_p H_p\) by (5), (12), this proves (17).
In particular \(W_{u+1}\ge.999 W_u\) whenever this region contains
\(u\). If \(u+1\) is the first index of the region, the early estimate
in the next paragraph gives the same comparison at \(u\).
Thus for \(m=u+1\) compare the earlier entries first to \(W_u\)
using (8), then use \(W_{u+1}\ge.999 W_u\).
The proof of (9) applies with a factor two in the geometric upper
bound on the short history.
This proves (17) there.

For \(p<s+r\), \(W_m\ge.09W_g\). When \(s>0\), all entries from
\(s\) to \(p\) are at most \(2R/(j-r-4)\) by (6). The older tail
costs at most \((40/j)K C_{s+1}\) in \(L_p\), so (17) follows from
\(bR\le1.01W_g\). When \(s=0\), we have
\(W_g\ge1,\ jb\le3\) and \(L_p\le1.41B_p\).
If \(p\ge r/2\), use \(B_p\le1+2j/r\).
If \(a\ge.05\), use \(B_p\le B_0\le 1.01\cdot10^{-5}j\) by (4).
This proves the asserted early estimates.

Let \(A=C_{u+1}\). Outside the case
\[
                       s=0,\quad a<.05,\quad g-1\le u\le g+r,       \tag{18}
\]
we claim
\[
                   A>0,\qquad C_u\le 2A,\qquad C_{u+2}\ge A/2 .      \tag{19}
\]
Indeed \(W_{m+1}\ge .999 W_m\) at all the steps in (17).
For \(m=u,u+1\) with \(m\ge g\), this gives
\[
                         C_m\ge .15 W_m .
\]
To see this, for \(1\le i\le32\) use
\(C_{m-i}\le 2.1 W_{\max(g,m-i)}\le 2.17 W_m\).
For indices below \(g\) one can sharpen the factor \(2.1\) to two
when \(s>0\). When \(s=0\), the entries before \(g\) are at most
\(1.4\le1.4W_g\). Thus in all cases the bound is \(2.07 W_m\).
All steps after \(g\) used in these 32 comparisons are in (17),
since outside (18) the first 32 steps back from \(u\) avoid the
exceptional interval or no exception applies at any step.
For \(i>32\), (8) gives
\(C_{m-i}\le 2q^{-1}2^i W_m\), using one additional step of
(17) when \(m=u+1\). If \(u=g-1\) use the growth comparison
directly. Thus the sum of the short terms subtracted in passing
from \(W_m\) to \(C_m\) is at most
\((2.07\cdot.4+.001)W_m\) by the factorial bound.
Now \(C_{m+1}\ge.69 C_m-.001 W_m>C_m/2\) by (1), (17).
If \(u=g-1\), the earlier comparison also follows from the growth
condition. This proves (19).

In (18), the first delayed term may be large. Here
\(\mu\le(1-x/2)^{-1}\le1.026\) by \(\mu-1\le x\mu/2\), and
\(W_g\ge1\). Entries through \(g\) are at most \(\mu\) by the
unforced bound in [the short propagation calculation](gamma-large.md#short-propagation-and-the-first-run).
Those after \(g\) through \(u+2\) are at most \(1.01 W_g\) by (7)
and positivity. Hence in the latter range they are at least
\((.09-1.026\cdot.026) W_g>.063 W_g\) by subtracting the short
history in \(W\).
The entries at \(g-1,g\) are at least \(.69\), while
\(W_g\le1.96\). This proves the comparisons
\[
                  A>0,\qquad C_u\le20 A,\qquad C_{u+2}\ge A/20       \tag{20}
\]
in the exceptional case.

## History bounds for long runs

In either case \(H_u\le 50 A\), by (17), (19) and the lower bound
on \(C_u/W_u\), or directly by (7) in (18) and the growth comparison
if \(u=g-1\). Equation (12), valid at \(p=u\), gives
\(E_u\le10^{10} A\).
As the next entry is nonpositive, (1), (3), and (5) yield
\[
 W_t\le b L_u/p_1\le 100 b A ,
\]
using \(B_u\le3\) since \(u\ge j-2\).
We also have
\[
                      E_t\le 10^{12} b A .                           \tag{21}
\]
For detail, if \(0\le l\le u-s\), the terms of \(L_{u-l}/B_{u-l}\)
from the current run have absolute sum at most
\[
             q^{-1}2^l H_u\sum_{i\ge0}(4/j)^i
\]
by going backwards in (8). The earlier tail vanishes for the initial
run. Otherwise by (5) and (6) it costs at most
\[
 (20/j)(2/j)^{u-l-s}K C_{s+1}
 \le(20/j)(2/j)^{u-l-s}K q^{-1}2^{u-s}H_u
 \le q^{-1}2^l H_u .
\]
Since \(B_{u-l}\le 4\cdot2^l\) (use (3) for \(l\le u/2\) and
\(B_{u-l}\le j\) afterwards), we have
\( |L_{u-l}|\le 10^{10}4^l A\).
For \(t-h\ge g\), summing backwards in (1) gives
\[
 C_{t-h}\le W_{t-h}\le W_t+b\sum_{l=1}^h |L_{u-l}|.
\]
The errors have nonnegative sign over these steps.
Earlier entries down to \(s\) are bounded by \(2.1 C_g\).
Summing the resulting estimates at weights \(\delta^h\) gives
(21), since \(4\delta\le.4\). The contribution from before the
current run is covered by \(\delta^{j-1} E_u\), including the term
at zero when the run is initial, and \(jb>.001\).

## Continuing the induction

Set \(s'=t+1=u+j\), \(F=bB_{u+1}A\).
For a short run, \(u\le g-2\), the comparisons (19) and
\(E_u\le K A\) follow directly by the induction hypothesis.
We also need \(\delta E_t\le 10^{12} F\). The backward comparison
in [the large-mark proof](gamma-large.md#backward-comparison)
applies here. In detail, for a noninitial run,
\(s\le v\le u\) gives \(|L_v|\le4.1A\) by (5), (6),
\(E_s\le2 K A\), and \(B_v\le2\).
Thus \(W_t\le6 bA\), and summing backwards to \(g\) then using
(6) yields \(C_{t-h}\le12(h+1)bA\) down to \(s\).
The older tail costs at most \(\delta^{j-1}E_u\), negligible
since \(jb>.001\). For the initial run, \(u=0\) gives
\(F\ge.69^3 a\), using \(C_{t+1}\le0\), (1), (3) and
\(A=\rho\). At \(u\ge1\) use
\[
 B_{u-l}/B_{u+1}\le(l+2)/a,\qquad |L_v|\le2 B_v\quad(0\le v\le u)
\]
from (3) and the unforced short bounds.
Then \(W_t\le bL_u/p_1\le 10 F/a\).
Backward summation through \(g\), followed by the initial short bounds,
gives \(C_{t-h}\le 50(h+1)^2 F/a\) down to zero. The geometric
history bound follows, including the special weight at zero.
Together with (21) this gives \(\delta E_t\le10^{12}F\) in all cases.

Write \(Y_k=-C_{s'+k}\) for the new signed sequence. For \(0\le k<j\)
its short recurrence is driven by the forcing
\[
 f_k=b L_{u+k}-S_k,\qquad
 S_k=\sum_{1\le h<j-k} p_{h+k}g_{s'+k,h+k}C_{s'-h},
 \qquad S_k\le (1+k/j)\frac{x^k}{(k+1)!}S_0 .
\]
This last comparison is (6) of the variable-coefficient calculation.
We have \(Y_0=f_0\ge0\). As \(E_u\le K A\), (5) shows that the
total absolute cost of the tail strictly before \(u\) in
\(b L_{u+k}\) over \(1\le k<j\) is below \(10^{-6} F\).
For \(k=0\), \(S_0\le bL_u\).
We claim
\[
 f_1\ge.25 F,\qquad f_2\ge0,\qquad f_1+f_2\ge.46 F,\qquad
 \sum_{k=3}^{j-1} f_k^-\le.05 F .                                   \tag{22}
\]
Here \(f^- =\max(0,-f)\).

* At \(u=0\) one has \(A=\rho\), \(S_0/F\le1/(a\rho)\).
  Use \(x/(a\rho)\le1\), \(x^2/(a\rho)\le.7\), and
  \(B_2 C_2/(B_1 A)\ge.69/2\).
* For the initial short run with \(u\ge1\), the ratio
  \(S_0/F\le 2.91/(1+a)\) follows from (3), (5) and
  \(C_u/A\le1/.69\). Use \(x/(1+a)\le.5\),
  \(x^2/(1+a)\le.35\) and
  \(B_{u+2} C_{u+2}/(B_{u+1} A)\ge(2/3)\cdot.69\).
* When \(u\ge j-2\) and (19) holds, (3), (5) give
  \(S_0/F\le2.01\), and the second main term is at least
  \(.499 F\). These bounds give (22) from
  \(x\le.7\) and \(\sum_{k\ge3}(1+k/j).7^k/(k+1)!<.017\).
* In (18), \(S_0/F\le20.01\) by (20) and the second main term
  is at least \(.049 F\). Now \(x\le a<.05\), so
  \(f_1>.49 F\), \(f_2>.04 F\), and
  \(\sum_{k\ge3} f_k^-<.001 F\).

These cases cover every run. With \(G_i=\sum_{k=0}^i f_k^+\),
the short propagation estimate and (22) give
\[
                         .58 G_i\le Y_i\le1.001 G_i\quad(i<j).
\]
Indeed no term is negative before step three, and thereafter
\(G_i\ge.46 F\) and
\(.69 G_i-1.001\cdot.05 F\ge.58 G_i\).
This gives the strict signs after the start and comparison with
all earlier entries in (6). The consecutive bound follows at
\(i=1,2\) from \(Y_i\ge.69Y_{i-1}\) and thereafter from
\[
 Y_i\ge.69Y_{i-1}-.05F>Y_{i-1}/2,
 \qquad Y_{i-1}\ge.58\cdot.46 F .
\]
Since \(E_{s'}=Y_0+\delta E_t\le Y_0+10^{12}F\) and
\(Y_1\ge.69Y_0+.25 F\), the required history bound holds at
age one. It propagates by \(E_m=|C_m|+\delta E_{m-1}\).

If \(Y_0=0\), the delayed sum \(L_{s'}\) in the previous sign
has nonnegative terms through index \(j-1\), the latter with
entry \(A\). The remaining absolute tail divided by
\(B_{s'}Q_{s',j-1}\), when nonzero, is at most
\((2/j)E_u\le(2/j)K A\) for \(u\ge1\) by the additional-step
bound. At \(u=0\) it is at most \(2/j\), versus \(A=\rho\ge.69\).
If \(\lambda=0\), then \(Q_{s',j-1}=0\) and all later coefficients
vanish as well.
Hence \(L_{s'}\ge0\), and the strict short contribution at
age \(j\) gives \(Y_j>0\). This completes the induction.

## From signs to strict interlacing

Every zero is followed by \(j\) strictly signed entries. For fixed
\(a\), vary \(\lambda\) from zero to \(a\) or any intermediate value.
At zero the denominator is \(1-z-yz^j\), and after division by
\(d_n\) the rows obey the strict weighted rod recurrence with positive
weights \(g_{n,j}\). At a first loss of strict interlacing a common
negative root is necessary: a repeated root of either row also traps
a root of the other by the preceding strict window. The degrees
\(\lfloor n/j\rfloor\) and the positive leading and constant signs
are fixed on the whole parameter path. The sign theorem excludes
the necessary common root, proving the assertion.
