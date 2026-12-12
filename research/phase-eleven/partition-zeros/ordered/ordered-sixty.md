# Ordered rows at every cutoff from sixty

**Theorem.** For integers \(j\ge60\) and \(n\ge0\), and every
\(0\le\lambda\le1\), choose the unique positive solution \(\rho\)
of \(X(1)=1\) below. At \(\lambda=0\) this gives \(\rho=1\).
The rows
\[
 [z^n]\frac1{1-X(z)-y z^j Q(z)},\qquad
 X(z)=\sum_{h=1}^{j-1}\rho(\lambda\rho)^{h-1}z^h/h!,\quad
 X(1)=1,\qquad Q(z)=\sum_{i\ge0}\frac{j!(\lambda\rho)^i}{(j+i)!}z^i
\]
have simple negative zeros and strictly interlace at all shifts
\(1,\ldots,j\), with the later rightmost root farther right.
This includes the ordered point \(\lambda=1\) via \(y=t\rho^j/j!\).
We use the empty-root convention for constants.

The proof treats the mark as fixed and follows the signs as the row
number increases. The two short histories needed in the argument are
related by an exact difference. Its right boundary term is controlled
by the sum on the following interval, even if the run has a sharp peak.

## Recurrences

Take \(y=-b\), \(b>0\), and denote the values by \(C_n\), with
\(C_n=0\) for \(n<0\). Write
\[
 P(z)=\frac{1-X(z)}{1-z},\quad p_h=[z^h]X,\quad P_i=[z^i]P,
 \quad Q_i=[z^i]Q,\quad \mu=P(1),\quad \nu=Q(1).
\]
Multiplication of sequences denotes convolution. For \(W=PC\),
\(L=QC\), we have at \(n\ge1\)
\[
 C_n=\sum_{h=1}^{j-1} p_h C_{n-h}-bL_{n-j},\qquad
 W_n-W_{n-1}=-bL_{n-j}.                                            \tag{1}
\]
The elementary bounds in [the renewal calculation](uniform.md)
give, with \(x=\lambda\rho\) and \(d=7/610\),
\[
 \begin{gathered}
 x\le .7,\qquad .69\le p_1\le 1,\qquad P_0=Q_0=1,\qquad
 1\le\mu\le1.4,\quad 1\le\nu\le(1-d)^{-1},\\
 P_i=\sum_{h>i}p_h\le p_{i+1}/p_1\le x^i/(i+1)!,
 \qquad Q_{i+1}\le d Q_i .
 \end{gathered}                                                      \tag{2}
\]
For \(b=0\) the renewal sequence \(D_i\) belongs to \([.69,1]\).
Indeed its entries are at most one by the recurrence, and at least
\(p_1\) by \(D_i\ge p_i+p_1\sum_{h<i}p_h\ge p_1\), with the usual
zero extension of \(p\).

For \(jb\le .35\) all entries of nonnegative index are positive. Set \(c=1-1/j\).
Induct on \(W_n\ge cW_{n-1}\) and \(0<C_n\le W_n\), starting at
one. The preceding bounds give
\[
 L_{n-j}\le c^{-j}(1-d/c)^{-1}W_{n-1},\quad
 c^{-j}\le(60/59)^{60},\qquad .35 c^{-j}/(1-d/c)<1.
\]
This gives the first comparison in (1). Then
\(C_n\ge W_n(1-\sum_{i\ge1}P_i c^{-i})>0\) by the factorial bound in
(2). The bound on \(c^{-j}\) follows directly from the logarithmic
series.

## Runs and their first delay

Let \(jb>.35\). Start the first run at zero with positive sign.
At the first opposite entry or zero start the next run and reverse
the sign, including when the new entry is zero. For the run starting
at \(s\), choose its sign as positive by multiplying the entire
sequence by that sign. Write
\[
 E_v=\sum_{l\ge0}10^{-l}|C_{v-l}|,\qquad
 g=s+j-1,\quad \alpha=.52 .
\]
Our induction proves
\[
 \begin{split}
 &C_s\ge0,\quad C_{i+1}>0,\quad C_{i+1}\ge .4 C_i
                                          &&(s\le i<g),\\
 &C_l\ge\alpha C_i                      &&(s\le i\le l\le g),\\
 &E_{s-1}\le 150 C_{s+1}.
 \end{split}                                                        \tag{3}
\]
We include two extra assertions. If \(C_s=0\), then \(C_{s+j}>0\).
Also at any \(v\ge s\) the part of \(L_v\) coming from indices before
\(s\) is nonpositive. This last assertion concerns the signed values
in the current convention, even when \(v\) is beyond this run.
All initial assertions follow at \(s=0\) from the bounds on \(D_i\),
since \(C_i=D_i\) for \(0\le i<j\).

Assume (3) and the extra assertions. We need only consider a run
which ends. Let \(t\) be its last index and put \(u=t+1-j\ge s\).
We will prove
\[
             C_{i+1}\ge .4 C_i\qquad(s\le i\le u+1).                 \tag{4}
\]
This suffices below to transfer the induction through \(t+1\).
If \(u\le g-2\), (4) is already part of (3). Otherwise
\(t\ge g+j-2\) and we proceed with a longer run.

For \(v\ge s+1\) through \(t\), \(L_v>0\). Indeed the absolute
contribution before \(s\) to \(L_{s+1}\) is at most
\(d^2 E_{s-1}<C_{s+1}\). Farther along, compare it to the term
with entry \(C_{s+1}\) by the same coefficient ratios.
In particular \(W\) is nonincreasing from \(g+1\) onward within
the run. Define \(C^+\) by retaining only the entries in this run
and setting all others to zero, and put \(H=PC^+\).
Then \(H_v=W_v\) for \(g\le v\le t\), and
\(H_l\ge\alpha H_i\) for \(s\le i\le l\le g\), by summing (3)
with nonnegative weights.

Put
\[
             r=\lfloor j/5\rfloor\ge12,\qquad q=.31 .
\]
We claim that
\[
            H_{v+l}\ge q H_v\qquad(s\le v\le u-1,\ 0\le l\le r).
                                                                       \tag{5}
\]
For the initial comparisons use \(R=\sum_{i=s}^{g-3}C_i\).
It is at least \(\alpha(j-4) C_{s+1}\), and the total absolute
contribution of indices before \(s\) in all \(L_i\) for \(i\ge s\)
is at most
\[
             d E_{s-1}/(1-d)\le .061R .
\]
Since \(W_{g+j-3}>0\), (1) implies \(W_g\ge.939 bR\).
The first \(h\) terms of \(R\) have sum at most
\[
                  \frac{h R}{h+\alpha(j-3-h)}
\]
by comparing each remaining term with the average of those first
terms. As the pre-run contribution is nonpositive, the corresponding
sum of \(L_i\) is at most \(\nu\) times this bound.
For \(h\le r\) this yields \(W_{g+h}\ge.62W_g\);
for \(h\le 2r\) it gives \(W_{g+h}\ge.36W_g\).
Indeed \(j-3\ge.95j\), \(r\le j/5\).
Also \(W_{g+h}\le (1+.061/.939)W_g\) in these ranges.
Consequently (5) holds for \(v\le g+r\):
across \(g\) use \(.62\alpha>q\), and after \(g\) use
\(.36/(1+.061/.939)>q\).

## An exact transfer of interval sums

Set \(F=(\mu Q-\nu P)/(1-z)\), with coefficients
\[
          F_i=\nu\sum_{h>i}P_h-\mu\sum_{h>i}Q_h.
\]
For all \(i\), \(F_i\le.4\nu P_i\).
Indeed the tail probabilities \(P_i\) have decreasing successive
ratios wherever they are positive: \(P_i/p_{i+1}\) is decreasing
by the factorial ratios, so \(P_{i+1}/P_i=1-p_{i+1}/P_i\) decreases.
Thus \(P_{i+h}\le P_i P_h\) and the assertion follows by summation.
Also
\[
      F_i\ge0\ (0\le i\le j-3),\qquad F_i\ge-2d^{i+1}\ (i\ge j-2).
                                                                       \tag{6}
\]
For the former use \(P_{i+1}\ge\rho x^{i+1}/(i+2)!\),
\(\sum_{h>i}Q_h\le(x/(j+1))^{i+1}/(1-d)\), and
\((i+2)!/(j+1)^{i+1}\le2/(j+1)\).
All the estimates also hold at \(x=0\).

Write \(A_v^-\) for the contribution to \(L_v\) from before \(s\).
For \(s\le v\le t\) define
\[
 T_v=(FC^+)_v-\mu\sum_{l>v} A_l^- .
\]
The series converges by (2), with every \(A_l^-\le0\). For
\(s<v\le t\) we have the identity
\[
                         \mu L_v=\nu H_v+T_v-T_{v-1}.               \tag{7}
\]
For \(s+r-1\le v\le u\), assuming (5) has been proved at starting
positions strictly before \(v\), the bounds are
\[
             -\epsilon\nu H_v\le T_v\le .401\nu H_v,
             \qquad L_v\le1.001 H_v,\qquad \epsilon=10^{-6}.         \tag{8}
\]
To see this, for \(0\le i\le v-s\) use (5) backwards to get
\[
 C_{v-i}\le H_{v-i}\le q^{-\lceil i/r\rceil}H_v\le4\cdot 2^i H_v .
\]
The negative part in (6) costs at most
\(8d(2d)^{j-2}H_v/(1-2d)\).
For \(l\ge s\), \(|A_l^-|\le d^{l-s+1}E_{s-1}\).
Thus the correction in \(T_v\) is at most
\(1.4\cdot 150\cdot4\cdot 2^{v-s-1}d^{v-s+2}H_v/(1-d)\),
less than \(.001H_v\) since \(v-s\ge11\).
For \(L_v\), use \(Q_i\le P_i\) for \(0\le i\le j-2\),
by the same factorial comparison as (6), and bound the remaining
tail by \(4(2d)^{j-1}H_v/(1-2d)\).

## Continuing the comparison

Suppose the first failure of (5) starts at \(m>g+r\).
Monotonicity gives \(W_{m+r}<q W_m\).
With \(p=m-j+1\), we have \(p\ge s+r+1\) and \(m+j\le t\).
By (1),
\[
 b\sum_{i=p}^{p+r-1} L_i>(1-q)W_m,\qquad
 b\sum_{i=p}^{m} L_i\le W_m.                                        \tag{9}
\]
Let \(S_1,S_2\) be the sums of \(H\) on the first two intervals of
length \(r\) starting at \(p\). Let \(e=p+r-1\). By (5) at earlier
positions,
\[
 S_2\ge q S_1,\qquad S_2\ge qr H_e,\qquad H_{p-1}\le H_e/q .
\]
Furthermore \(\sum_{i=p}^{m}H_i\ge S_1+(1+q+q^2)S_2+rW_m\):
the next two blocks dominate \(qS_2,q^2S_2\) by (5), and the last
\(r\) entries are at least \(W_m\) by monotonicity.
They are disjoint from the four blocks since \(j\ge5r\).

Put \(c_0=.401+\epsilon/q\),
\[
        G=1+q+q^2,\qquad K=\frac{1+qG}{1+c_0/r}.
\]
Then \(K>1\), \(G\ge K c_0/(qr)\) and
\[
              S_1+G S_2\ge K(S_1+c_0 H_e).
\]
Indeed use \(H_e\le S_2/(qr)\) and \(S_2\ge qS_1\).
Equation (8) applies at \(p-1,e,m\), including \(m\) since it only
uses the prior comparisons. We have
\(T_e-T_{p-1}\le c_0\nu H_e\). In comparing the two sums in (9)
we must also retain the left endpoint in the longer sum:
\[
 \begin{split}
 \mu\left(\sum_{i=p}^{m} L_i-K\sum_{i=p}^{e} L_i\right)
 &\ge \nu(S_1+G S_2-K S_1+rW_m)
           +T_m-K T_e+(K-1)T_{p-1}\\
 &\ge \nu(r-\epsilon) W_m .
 \end{split}
\]
Here \(T_m\ge-\epsilon\nu W_m\) and
\(K T_e-(K-1)T_{p-1}\le K c_0\nu H_e\).
Consequently (9) forces
\[
 b(r-\epsilon)<\frac{\mu}{\nu}
       \left(1-\frac{1-q^4}{1+c_0/r}\right)<.059 .
\]
But \(j\le5r+4\) gives
\(b(r-\epsilon)>.35(12-\epsilon)/64>.065\). This proves (5).

## One step near the end of a long run

We now show \(b L_p\le .29 W_m\) whenever
\(g\le m\le u+1\), \(p=m-j+1\).
For \(s\le p\le s+r\), use the previous comparison with \(R\):
each entry from \(s\) to \(p\) is at most
\(R/(\alpha(j-r-4))\), and \(W_m\ge.62 W_g\ge.62\cdot.939 bR\).
Thus \(bL_p\le b\nu R/(\alpha(j-r-4))<.29W_m\).
Otherwise apply (7) on the \(4r+1\) indices from \(p\) through
\(v=p+4r\). All required comparisons are available since
\(v\le u+2-j+4r\le u-1\), and \(v+j\le t\).
By (5) the sum of \(H\) on this interval is at least
\[
             (1+r(q+q^2+q^3+q^4)) H_p .
\]
Also \(H_{p-1}\le H_p/q\).
At the right end the possible negative term in (8) can be absorbed
by retaining \((1-\epsilon)\) times the entire sum. Thus
\[
 \mu W_m/b\ge\mu\sum_{i=p}^{v} L_i
 \ge \nu\left((1-\epsilon)(1+r(q+q^2+q^3+q^4))-.401/q\right) H_p .
\]
With \(r\ge12\) and \(L_p\le1.001H_p\) this gives
\(bL_p<.29 W_m\). By (1)–(2),
\[
 C_{m+1}\ge .69 W_m-b L_p\ge .4 W_m\ge .4 C_m .
\]
This proves (4).

## Transfer to the next run

The following estimates use (4) for both short and long runs.
Put \(A=C_{u+1}>0\). For \(0\le l\le u-s\) we have
\[
 C_{u-l}\le 2.5^{l+1} A,\qquad
 L_{u-l}\le \frac{2.5^{l+1}}{1-2.5d}A\le 2.58\cdot2.5^l A.           \tag{10}
\]
The latter sum uses the nonpositive contribution preceding \(s\).
Also \(C_{u+2}\ge .4 A\), and
\[
 E_{u-1}\le\left(\frac{2.5^2}{1-.25}+150\cdot .25^{u-s}\right) A
 \le159 A,
\]
since \(C_{s+1}\le2.5^{u-s}A\) and (3) controls the earlier history.
At the transition \(C_{t+1}\le0\), (1)–(2) give
\[
 .69 W_t\le\sum_{h=1}^{j-1}p_h C_{t+1-h}\le bL_u,
 \qquad W_t\le3.74 b A .
\]
For \(t-h\ge g\) we have
\[
 C_{t-h}\le W_{t-h}=W_t+b\sum_{l=1}^h L_{u-l}
                 \le bA\left(3.74+2.58\sum_{l=1}^h 2.5^l\right).
\]
Older entries through \(s\) are at most \(C_g/\alpha\).
Summing with geometric weights gives
\[
 E_t\le \frac{b A}{.9\alpha}
         \left(3.74+2.58\frac{.25}{.75}\right)+150\cdot10^{-j}A
      \le 10 b A.                                                   \tag{11}
\]
The last tail bound uses \(10^{s-1-t} E_{s-1}\le
150\cdot10^{-j} .25^{u-s} A\) and \(jb>.35\).

Take \(s'=t+1\). For every \(v\ge s'\), the part of \(L_v\) from
before \(s'\) is nonnegative in the old sign. Indeed the entry
at \(u+1\) is \(A\), and the absolute sum of all preceding terms
is at most \(Q_{v-u-1} d E_u\) with
\(d E_u\le d(2.5+15.9) A<A\). If the coefficient at \(u+1\)
vanishes then all preceding coefficients vanish as well.
This establishes the required pre-run sign after reversal.

Write \(Y_i=-C_{s'+i}\) for the new signed entries. For \(0\le k<j\)
put
\[
 S_k=\sum_{h=1}^{j-1-k} p_{h+k} C_{s'-h},\qquad
 f_k=bL_{u+k}-S_k .
\]
Equation (1) yields
\(Y_i=\sum_{k=0}^i D_{i-k} f_k\) through \(i=j-1\).
We have \(Y_0=f_0\ge0\), \(S_0\le2.58 b A\), and
\(S_k\le .7^k S_0/(k+1)!\).
For \(1\le k<j\) the possible cost from before \(u\) in
\(L_{u+k}\) is at most \(d^{k+1}E_{u-1}\).
Using \(C_{u+1}=A\), \(C_{u+2}\ge.4 A\) gives
\[
 \begin{split}
 f_1/(b A)&\ge1-159d^2-.35\cdot2.58>.076,\\
 f_2/(b A)&\ge.4-159d^3-.7^2\cdot2.58/6>.188,\\
 \sum_{k=3}^{j-1} f_k^-/(b A)&\le159d^4/(1-d)+2.58\cdot.017<.044,
 \qquad \max_{3\le k<j} f_k^-/(b A)<.037 .
 \end{split}                                                       \tag{12}
\]
Here \(f^- =\max(0,-f)\); for the last maximum use
\(159d^4+2.58\cdot.7^3/24\), and for the sum use
\(\sum_{k\ge3}.7^k/(k+1)!<.017\).

Set \(G_i=\sum_{k=0}^i f_k^+\). The renewal bounds give
\(\alpha G_i\le Y_i\le G_i\): there are no negative forcings
before the third step, and thereafter \(G_i\ge.264 b A\),
\(.69 G_i-.044 b A\ge.52 G_i\).
This proves positivity and the comparison with all earlier entries
in (3). At steps one and two, \(Y_i\ge.69Y_{i-1}\), and thereafter
\[
            Y_i\ge.69 Y_{i-1}-.037 bA>.4 Y_{i-1}
\]
by \(Y_{i-1}\ge .52\cdot.264 b A\).
Also \(E_{s'-1}\le10b A\le150 Y_1\) by (11)–(12).
If \(Y_0=0\), then \(L_{s'}\ge0\) in the old sign by the pre-run
comparison. The short contribution gives \(Y_j>0\).
This completes the induction.

Thus no two entries at nonnegative indices at distance between one and \(j\) can vanish
for any \(b>0\). At \(\lambda=0\) the rows come from
\(1/(1-z-yz^j)\). Denote them by \(R_n(y)\).
Induct on the later index \(n\) for \(m<n\le m+j\).
If \(m<j\), the earlier row is constant and the later degree is
at most one. Otherwise order the roots \(\xi_i\) of \(R_m\) from
right to left, starting at \(i=1\). The recurrence gives
\[
           R_n(\xi_i)=\xi_i\sum_{l=m+1}^n R_{l-j}(\xi_i).
\]
For \(l-j<m\) each summand has sign \((-1)^{i-1}\) by the earlier
directed windows. Only the final term can have \(l-j=m\), when
it vanishes, and the first term is strict. Thus \(R_n(\xi_i)\)
has sign \((-1)^i\). This gives one root between zero and \(\xi_1\),
one in each successive gap, and one farther left if the degree
increases. The degree count gives simplicity and the orientation.

Fix any one of these row pairs and vary \(\lambda\) from zero to
one. For each row the degree stays fixed, and the coefficients vary
continuously with positive leading and constant terms. At this pair's first
loss of strict interlacing a repeated root of either row would
also trap a root of the other row, so a common negative root is
necessary. The signed recurrence excludes it, proving the theorem.

## Prior results

[Schubr](https://research.luminaryoddities.org/all-research?edition=1&paper=interlacing-windows-ordered-set-partitions-large-blocks)
treats all rows for cutoffs 2 through 4 and eventual windows in
fixed and proportional regimes.
[Zuo](https://github.com/AlexZander-666/ordered-partition-large-blocks/blob/69edf9c331d7f73a16e5b61c1e949685f5baf1a3/bounded-window/README.md)
treats a bounded ratio of row to cutoff, with cutoff sufficiently
large depending on the ratio bound.
[ProgramComputer](https://github.com/ProgramComputer/open-math-research/blob/1bbb9d75ce0c8d1917d1b019fa155a6e85e948df/topics/ordered-large-blocks/uniform-eventual/README.md)
reports uniform eventual adjacent interlacing.
Here the cutoff bound is independent of row number and applies to
all shifts and all scales in the stated interval. The earlier
[real recurrence](ordered-direct.md) used a much larger cutoff.
The calculation in (7) retains the boundary value lost by a
termwise comparison.
