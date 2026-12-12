# Gamma windows for every cutoff from 200

**Theorem.** Let \(j\ge200,\ n\ge0\) be integers, \(0<a\le1\)
and \(0\le\lambda\le a\). Choose the unique positive \(\rho\)
for which \(X(1)=1\), where
\[
 x=\lambda\rho,\quad X(z)=\sum_{h=1}^{j-1}p_hz^h,\quad
 p_h=\rho x^{h-1}/h!,\qquad
 Q(z)=\sum_{l\ge0} q_l z^l,\quad q_l=j!x^l/(j+l)! .
\]
At \(\lambda=0\) this gives \(\rho=1\). The rows
\[
                   [z^n](1-X(z)-y z^j Q(z))^{-a}
\]
have simple negative roots and strictly interlace at all distances
\(1,\ldots,j\), with the later rightmost root farther right.
Constants have the empty root list. At \(\lambda=a\) the original
Gamma mark \(t\) corresponds to \(y=t a^{j-1}\rho^j/j!\).

This extends the [ordered multiplier](ordered-medium.md) to variable
recurrence coefficients. We use different partial sums of the same
multiplier for the short and the delayed terms. The coefficients
that change with the row number are monotone on the short side.
For the delay we keep a separate lower bound on growth, including
the exceptional position at the start of the entire sequence.
[check_gamma_medium.py](check_gamma_medium.py) provides rational
checks of the numerical inequalities.

## Weights and bounds

Fix \(y=-b<0\). Put \(d_n=(a)_n/n!\), and let \(C_n\) denote
the row value divided by \(d_n\), with \(C_0=1\) and zero extension
to negative indices. Use
\[
 \begin{gathered}
 g_{n,h}=\frac{n-h+ah}{n}\frac{d_{n-h}}{d_n}\quad(1\le h\le n),
 \quad B_v=g_{v+j,j},\qquad
 L_v=\sum_{l=0}^v q_l g_{v+j,j+l} C_{v-l},\\
 P(z)=\frac{1-X(z)}{1-z}=\sum_{i=0}^{j-2}P_i z^i,\quad
 W=PC,\qquad \mu=P(1).
 \end{gathered}
\]
Omit terms with negative indices. Logarithmic differentiation gives
for \(n\ge1\)
\[
 \begin{split}
 C_n&=\sum_{h=1}^{j-1}p_hg_{n,h} C_{n-h}-bL_{n-j},\\
 W_n-W_{n-1}&=e_n-bL_{n-j},\qquad
 e_n=\sum_{h=1}^{j-1}p_h(g_{n,h}-1) C_{n-h}.                         \tag{1}
 \end{split}
\]
For the short weights we have
\[
 \begin{gathered}
 .693\le\rho\le1,\quad x\le\min(a,.694),\quad \rho\ge1-x/2,\qquad
 1\le\mu\le1.39,\quad \rho\mu\le1,\quad P'(1)<.49,\\
 P_i=\sum_{h>i}p_h\le p_{i+1}/\rho,\qquad
          \mu\ge1.382-2(\rho-.693).                                \tag{2}
 \end{gathered}
\]
Indeed \(\sum_{h=1}^{j-1}x^h/h!=\lambda\) and
\(\rho=1/\sum_{h=1}^{j-1}x^{h-1}/h!\), so the smallest \(\rho\)
and largest \(x\) occur at \(\lambda=1\).
The mean \(\mu=\sum h p_h\) is at most \(x/(1-e^{-x})\) by
extending the distribution to the full factorial series.
This upper bound increases in \(x\) and at \(.694\) is less than
\(2\cdot .694\) since \(e^{.694}>2\).
The inequality \(\rho\mu\le1\) follows by comparing coefficients
through degree \(j-2\) in
\[
            \sum_{h=0}^{j-2}x^h/h!\ \le\
                  \left(\sum_{h=1}^{j-1}x^{h-1}/h!\right)^2.
\]
Also \(2P'(1)=X''(1)\le x\mu\), and the factorial ratios give the
bound for \(P_i\). For the last inequality in (2) use
\[
 \rho\ge\frac{x}{e^x-1}\ge1-\frac x2+\frac{x^2}{12}-\frac{x^4}{720}
      \ge .923-x/3,\qquad
 \mu=\rho+x-xp_{j-1}.
\]
For the polynomial lower bound multiply by \(e^x-1\).
After subtracting \(x\), the coefficients through degree four vanish
and the coefficient at \(n\ge5\) is
\(-(n-3)(n-5)(n-6)(n+8)/(720n!)\).
Use the limiting expressions at zero.

We recall the following weight facts from
[the Gamma recurrence](gamma-large.md) and the
[initial weight estimate](gamma-direct.md). We use only their
algebraic estimates below.
\[
 \begin{gathered}
 g_{n,1}=1,\quad 1\le g_{n,h}\le h,\quad
          g_{n+1,h}\le g_{n,h},\\
 B_v\ge1,\quad B_v\le1+j/v\ (v>0),\qquad
      1\ge B_{v+1}/B_v\ge(v+a)/(v+1),\\
 B_0\le j,\quad B_0/j\le e^{a^2} j^{-a},\qquad
 B_1/B_0=(1+aj)/(j+a),\qquad
                  \sum_{v=0}^{m-1}B_v\le m+j\quad(1\le m\le j).
                                                                    \tag{3}
 \end{gathered}
\]
For the last bound, \(B_v\le1+a d_v/d_j\) and
\(a\sum_{v=0}^{j-1}d_v=j d_j\). Consecutive coefficients in \(L_v\),
in increasing \(l\), have ratio at most \(1/j\): the factor
\(q_{l+1}/q_l\le a/j\) offsets the possible factor \(1/a\)
in \(d_{v-l-1}/d_{v-l}\), while the linear numerator decreases.
At \(x=0\) every coefficient after the first is zero.

Write \(\eta=.4\), \(p_h^*=p_hg_{j,h}\), and set \(p_h=0\)
outside \(1\le h<j\). We use
\[
 \sum_h(p_h^*-p_h)\le j^{-2}\min(.25,.34x),\qquad
          \sum_h h\eta^{-h}(p_h^*-p_h)\le24/j^2.                     \tag{4}
\]
In fact
\[
 \frac{g_{n,l+1}}{g_{n,l}}=
 1+\frac{a(1-a)l}{(n-l-1+a)(n-l+al)}.
\]
For \(h\le j/4\) this gives
\(g_{j,h}\le\exp(2h(h-1)/(9j^2))\le1+.23h(h-1)/j^2\).
Use \(\sum h(h-1)p_h\le x\mu\) and, with \(z=x/\eta\),
\(\sum h^2(h-1)\eta^{-h}p_h\le\eta^{-1}z(z+2)e^z\).
For \(h>j/4\) the larger remainder, multiplied by \(j^2\),
is at most \(16x\sum_{h\ge51}h^4(2.5)^h/h!<.001x\).

By [the exact positive interval](gamma-fold.md), all coefficients
are positive when \(0<b\le\beta\mu/j\), where \(\beta=.365\).
Indeed evaluate the fold ratio in these scaled coordinates at
\(z=j/(j-1)\). Convexity gives \(X(z)-1\ge\mu/(j-1)\), while
\(Q(z)\le(1-.694 z/(j+1))^{-1}\) and \(z^{j-1}<e\).
Henceforth assume \(bj>\beta\mu\).

## Signs and a run

Start the first run at zero. At the first later opposite entry or
zero, start a new run and reverse the sign. For a run starting at
\(s\), orient the entire sequence so the run is nonnegative.
If \(s>0\), assume the previous run had at least \(j\) positions
and ended strictly. Let \(C^+\) agree with this oriented sequence
from \(s\) onward and vanish earlier. Denote by \(L^+\) the delay
applied to \(C^+\). With \(\tau=.005\),
\[
        A_v=L^+_{s+v}-L_{s+v}\ge0,\qquad
                      A_{v+1}\le\tau A_v\quad(v\ge0).                \tag{5}
\]
This is immediate for \(s=0\). Otherwise the maximum of \(2^n|C_n|\)
through \(s-1\) occurs among the last \(j\) entries. At any earlier
maximizer, solve (1) at \(n+j\) for \(bB_n C_n\). The ratio
bounding the result is at most
\[
                  \frac{j(1+2e^{2x})}{\beta 2^j}+\frac{2}{j-2}<1
\]
by \(g_{n+j,h}\le h\) and the coefficient bound for \(L_n\).
In \(A_v\), the contributions of \(C_{s-h}\) for \(1\le h\le j\)
have nonnegative sign. The larger lags have total absolute magnitude
at most \((2/j)/(1-2/j)\) times their sum: compare the largest
\(2^{-h}|C_{s-h}|\) on the first \(j\) indices with the remaining
terms using the ratio \(1/j\) of successive weights.
For a fixed older index, the coefficient as \(v\) increases by one
has ratio at most \(x/j\). Indeed
\(g_{n+1,h+1}/g_{n,h}\le1+1/h\), which multiplies \(x/(h+1)\)
for \(h\ge j\). Thus the ratio in (5) is at most \(x/(j-4)\).

Put \(g=s+j-1,\ H=PC^+\). Define the forcing
\[
     f_n=C_n^+-\sum_{h=1}^{j-1}p_h g_{n,h} C^+_{n-h}+b L^+_{n-j}
\]
with the same omission of negative indices. For \(n\ge s+j\)
the short terms all come from indices at or after \(s\), so
\[
                           f_n=b A_{n-s-j}.                         \tag{6}
\]
For \(s>0\) write \(G_l=\sum_{v=s}^l f_v^+\) on \(s\le l\le g\),
where \(u^\pm=\max(\pm u,0)\). Our induction at the beginning
of the run requires
\[
 \begin{split}
 & C_s\ge0,\quad C_{l+1}>0,\quad C_{l+1}\ge\eta C_l
                                            &&(s\le l<g),\\
 & \sum_{v=s}^l f_v^-\le.156G_l
                                            &&(s>0,\ s\le l\le g).
 \end{split}                                                       \tag{7}
\]
If \(C_s=0\) we also require \(C_{s+j}>0\).
For \(s=0\), use the unforced short recurrence through \(g\).
In that range \(\rho\le C_l\le\mu\), since comparison with
\(D=(1-X)^{-1}\) gives the lower bound and the expansion in powers
of \(X\), with \(d_k/d_l\le l/k\), gives
\(C_l\le[z^{l-1}]X' D\le\mu\) for \(l\ge1\). Here
\(\rho\le D_l\le1\) follows by the usual renewal induction using
\(p_h\ge \rho P_{h-1}\). Thus (7) holds on the first run.

For \(s>0\) we necessarily have \(s\ge j\). The short propagation
from a unit entry at any position from \(s\) onward has its first
\(j\) values between \(\rho\) and \(1.002\), by comparison with
\(D\) and the row sum bound \((1+.25/j^2)^j<1.002\) from (4).
Consequently (7) implies for \(s>0\)
\[
             .53G_l\le C_l\le1.002G_l,\qquad H_l\ge.84 G_l
                                        \quad(s\le l\le g).         \tag{8}
\]
For the last inequality sum the recurrence for \(H\), whose
short errors on the retained entries are nonnegative. On the
initial run \(H_l=W_l\ge1\) through \(g\).

Suppose the run ends at \(t\ge g\). Our aim is
\[
                    C_{i+1}\ge\eta C_i\quad(s\le i\le t-j+2).       \tag{9}
\]
Assume a first failure at \(i\ge g\) and put
\[
                  p=i+1-j,\qquad M=i+j-2=p+2j-3\le t.
\]

## The first two blocks

For any \(g\le v\le i\), \(v<w\le\min(v+j,t)\), put
\(E=\sum_{l=v+1}^w e_l,\ T=\max_{v\le l\le w}W_l\), and
\(d=v-g\). All these short errors are nonnegative.
For entries at or after \(v\) use \(C_l\le W_l\) and the
first bound in (4). For entries before \(v\) use
\(C_{v-k}\le\eta^{-k}W_v\) on this run by minimality of \(i\).
At each lag \(h\) at most \(h\) steps involve such earlier entries.
Hence
\[
 E\le(.25/j)T+(24/j^2)W_v,\qquad
 T\le W_v+E+b A_d/(1-\tau).
\]
This yields \(E\le.003(W_v+bA_d)\). From (1) and \(W_w>0\)
we obtain
\[
                 b\sum_{k=v+1-j}^{w-j} L_k^+
                              \le1.01(W_v+b A_d).                  \tag{10}
\]
At the failure, \(b L_p>(\rho-\eta)W_i\) by
\(p_hg_{i+1,h}\ge\rho P_{h-1}\) and \(C_i\le W_i\).
Taking \(v=i,w=M\) in (10) therefore gives
\[
        \sum_{k=p+1}^{p+j-3} L_k^+<K(\rho)L_p^+,\qquad
        K(\rho)=\frac{1.01}{\rho-\eta}-.99<2.46 .                   \tag{11}
\]
Indeed \(L_p=L_p^+-A_{p-s}\) and \(0\le A_{p-s}<L_p^+\).

We exclude (11) for \(s\le p\le s+j+2\).
First assume \(p\le g-20\). If \(s>0\), (3) and (8) give
\(L_p^+\le2.02G_p\), while each of the next 20 terms is
at least \(.53G_p\). For \(s=0\) use \(L_p^+\le1.4B_p\)
and \(L_k^+\ge\rho\) through \(g\). When \(p>j/2\), \(B_p\le3\)
and the next 20 terms suffice. For \(1\le p\le j/2\) use
\[
 B_p/j\le B_1/j\le(a+1/j)e^{a^2}j^{-a}
                 \le1/j+1/(4.29e)<.092 .
\]
Indeed \(\log j>5.29\) and \(a^2\le a\). At least \(j/2-1\)
of the following entries are in the initial block.
At \(p=0\), \(L_0^+=B_0\) and the next \(j-3\) terms suffice
by (2), (3) and the following bounds:

| Range | \(\rho\) lower bound | \(K(\rho)\) upper bound | \(B_0/j\) upper bound |
| --- | --- | --- | --- |
| \(a\le.1\) | .95 | .86 | 1 |
| \(.1<a\le.3\) | .85 | 1.26 | .60 |
| \(.3<a\le1\) | .693 | 2.46 | .23 |

Here \(e^{a^2}j^{-a}\) decreases in \(a\).

It remains to consider \(g-20<p\le g+3\) in this part of the proof.
Now \(M\ge g+j\). We claim
\[
       W_{v+h}\ge .2 W_v\qquad
          (g\le v\le g+3,\ 1\le h\le56).                            \tag{12}
\]
Split the sum on the left in (10) for \(w=g+j\) into its
first \(h\) terms and the rest, denoted by \(S_1,S_2\) before
multiplication by \(b\). For \(s>0\), use (8) on these indices
in the initial block of the run. Each of the first terms is at
most \(2.02G_{v+h-j}\), and each later one at least
\(.53G_{v+h-j}\). For \(s=0\) use \(S_1\le1.4(j+59)\) by (3)
and \(S_2\ge\rho(j-59)\). Hence
\[
 S_2\ge k S_1,\qquad
 k=\min\left(\frac{.53(j-59)}{2.02\cdot56},
                \frac{.693(j-59)}{1.4(j+59)}\right).
\]
Use \(W_{v+h}\ge W_v-bS_1+bA_{v-g}\) and (10) to obtain (12)
since \(1-1.01/(1+k)>.2\).

On \(I=[p+1,p+56]\) we have
\[
 \mu\sum_{l\in I} L_l^+\ge\mu\sum_{l\in I} C_l
          \ge \sum_{l\in I}H_l-.49\max_{s\le l\le p}C_l             \tag{13}
\]
by \(P'(1)<.49\), counting contributions entering from the left.
In the table below, the third column bounds each \(H_l\) on \(I\)
from below. The last two columns bound the maximum and \(L_p^+\)
from above. All three are in units of the quantity in the first
column after the case description.

| Case | Unit | \(H_l\) | Maximum | \(L_p^+\) |
| --- | --- | --- | --- | --- |
| \(p\le g,\ s=0\) | \(1\) | .2 | 1.39 | 2.97 |
| \(p\le g,\ s>0\) | \(G_p\) | \(.2\cdot.84\) | 1.002 | 2.02 |
| \(p>g\) | \(W_p\) | .2 | 7 | 2.08 |

The first two lines follow from (8), (12) and the initial bounds,
using \(B_p\le1+j/(j-21)\) for the first. For the last line
(12) gives \(W_v\le5W_p\) for \(g\le v\le p\).
The earlier entries are at most \(1.39 W_g\) by (8) or the initial
bounds. Thus \(L_p^+\le2(1+7/(j-1))W_p\). Every line in (13)
contradicts (11).

## A variable-coefficient multiplier

We now have \(p\ge s+j+3\). Set
\[
            r=j-3,\qquad N=2j-2,\qquad V_l=C_l^+-\eta C_{l-1}^+ .
\]
Thus \(V_l\ge0\) for \(l\le i\), whereas \(V_{i+1}<0\).
Consider \(\sum_{n=0}^N c_n f_{M-n}\) with the following coefficients.
First set
\[
 c_0=1,\qquad
 c_n=\sum_{h=1}^n c_{n-h}p_hg_{M-n+h,h}\quad(1\le n<r).
                                                                    \tag{14}
\]
Use \(Z_n=c_n+\eta Z_{n-1}\) with \(Z_{-1}=0\).
For \(r\le n\le N\) specify \(Z_n\) instead, and recover \(c_n\)
by the same equation. Write \(a_0=.395,\ \sigma=.409\) and
\[
 \ell_n=\begin{cases}
 0 & n<j,\\
 .34+.4\min(n-j,2)+\sigma(n-j-2)_+ & n\ge j .
 \end{cases}
\]
First form the tentative coefficients \(\widehat Z_n\), keeping
\(\widehat Z_n=Z_n\) for \(n<r\). Take
\[
 \begin{split}
 \widehat Z_r&=.025,\\
 \widehat Z_n&=\max\{a_0-\ell_n/j,\ .11/j,\ \eta\widehat Z_{n-1}\}
                                  &&(r<n<N),\\
 \widehat Z_N&=.3\widehat Z_{N-1}.
 \end{split}                                                       \tag{15}
\]
Use \(Z_n=\widehat Z_n+\eta^{r+2}\mathbf1_{n=r+2}\) through \(N\).
The extra term covers the geometric coefficient when \(p_2=0\).
Put \(c_n=0\) for \(n>N\), so \(Z_n=\eta^{n-N}Z_N\) there.
For the delayed terms put \(J_0=1\) and define
\[
 J_n=c_n+\theta_n J_{n-1}\quad(1\le n\le N),\qquad
 \theta_n=\begin{cases}.393& n\le r,\\ .26& n>r.\end{cases}
 \qquad J_n=\eta^{n-N}J_N\quad(n>N).
\]
Use zero extension for both sequences. We prove below
\[
 \begin{gathered}
       c_r<0,\qquad J_n\ge0,\qquad
       \eta^n+\sum_{h=1}^{j-1}p_h^* Z_{n-h}\le
                     Z_n+\frac{\beta\mu}{j}J_{n-j}\quad(n>r),\\
       c_N+\sum_{h=1}^N \tau^h c_{N-h}^+\le0.                      \tag{16}
 \end{gathered}
\]

### Application of the multiplier

Since \(M-N=p-1\ge s+j+2\), (5) and (6) imply
\(\sum_{n=0}^N c_n f_{M-n}\le0\) by the last bound in (16).
We show that the same sum is strictly positive.

First consider just the short part of \(f\), including \(C^+\).
Its coefficient at \(C_M^+\) is one. Its coefficients at
\(C_{M-n}^+\), \(1\le n<r\), vanish by (14).
At \(n=r\) the coefficient is \(-T<0\) by \(c_r<0\).
Expand each \(C_l^+\) as \(\sum_{k\ge0}\eta^k V_{l-k}\).
After subtracting \(C_M^+\), the contribution at \(V_{M-r}\)
is still \(-T\). At \(V_{M-n}\) for \(n>r\) it is at least
\[
                    Z_n-\eta^n-\sum_h p_h^* Z_{n-h}.               \tag{17}
\]
Indeed, for a fixed \(h\le n\), write \(k=n-h\).
The lag-\(h\) part before multiplication by \(-p_h\) is
\[
       \sum_{l=0}^{\min(k,N)} c_l\eta^{k-l}g_{M-l,h}
                   \le g_{j,h} Z_k .
\]
The successive partial sums of \(c_l\eta^{k-l}\) are
\(\eta^{k-l}Z_l\ge0\), and \(g_{M-l,h}\) increases with \(l\)
and is at most \(g_{j,h}\), proving this inequality by subtraction
of successive partial sums.

For the delay put \(t_k=M-j-k\), so \(t_N\ge s+2\),
\(t_0=i-2\), and \(t_{r-1}=p+1\ge j\).
For \(k<N\), \(v=t_k\), the earlier growth comparisons give
\[
 L_v^+-\theta_{k+1}L_{v-1}^+\ge V_v .
\]
Indeed \(L_v^+\ge B_v C_v\),
\(L_{v-1}^+\le B_{v-1} C_{v-1}/(1-1/(j\eta))\).
The choice of \(\theta_{k+1}\) is at most
\(\eta(1-1/(j\eta))(v-1)/v\) by \(v\ge j\) for \(k<r\)
and \(v\ge3\) otherwise. Apply (3). Thus
\[
 \begin{split}
 \sum_{k=0}^N c_k L_{t_k}^+
   &= \sum_{k=0}^{N-1} J_k(L_{t_k}^+-\theta_{k+1}L_{t_k-1}^+)
                    +J_N L_{t_N}^+\\
   &\ge \sum_{k=0}^{N-1}J_k V_{t_k}+J_N C_{t_N}
    =\sum_{k\ge0}J_k V_{t_k}.                                      \tag{18}
 \end{split}
\]
Combining (16)–(18) with \(bj>\beta\mu\) gives the
lower bound \(C_M-T V_{i+1}>0\), since \(M-r=i+1\).

### Coefficient verification

For \(0<n<r\), comparison of (14) with the ordinary renewal gives
\[
 \rho\le D_n\le c_n\le D_n+.002,\qquad D_n\le1-\rho(\mu-1).
\]
Indeed \(c_n\le(1+.25/j^2)^j<1.002\) by (4), and the difference
from \(D_n\) is bounded by \(1.002\cdot.25n/j^2\).
For the last bound use \(PD=(1-z)^{-1}\) and \(D_0=1\).
The tail ratios give \(P_{n+l}\le P_n P_l\), since
\(P_i/p_{i+1}\) decreases by the factorial formula.
Thus \(\rho\sum_{l>n}P_l\le\rho P_n(\mu-1)\le(1-\rho)P_n\)
by (2), as required. To start the bound on \(Z\), take \(Z_0=1\le K\)
using (2), then use \(Z_n=c_n+\eta Z_{n-1}\) for positive \(n\).
Consequently
\[
 Z_n\le K=\frac{1.002-\rho(\mu-1)}{.6}\le1.67\quad(n<r),\qquad
                         (1-\rho)K+.025\rho<.3947.                 \tag{19}
\]
For the latter, putting \(u=\rho-.693\), (2) gives
\(K\le(1.002-.693\cdot.382+1.386u)/.6\).
The resulting quadratic upper bound decreases from \(u=0\).
Also \(c_r<0\) and
\[
       J_r\ge Z_r-\frac{(\eta-.393)1.67}{1-.393}>.005 .
\]
Indeed \(Z_n-J_n=(\eta-.393)Z_{n-1}+.393(Z_{n-1}-J_{n-1})\)
through \(r\). All \(c_n\) with \(r<n<N\) are nonnegative.
The correction to \(Z_{r+2}\) can decrease only \(c_{r+3}\),
which is at least \(.395-.34/j-\eta(.395+\eta^{j-1})>0\).

On \(r<n<N\), the sequence \(\widehat Z_n\) is nonincreasing from
\(\widehat Z_{r+1}=a_0\) and its successive drops are at most \(\sigma/j\).
Indeed each new tentative coefficient is the maximum of a fixed
floor, a line of slope \(-\sigma/j\) after the first three drops,
and \(\eta\) times its predecessor. The maximum preserves the
bound on adjacent differences by induction. Thus
\(\widehat Z_{n-h}-\widehat Z_n\le(\ell_n-\ell_{n-h})/j\) for \(n-h>r\)
whenever \(n\ge j+3\) and the slope is constant on those steps.
For an interval including one of the earlier steps the same
bound holds, as the drops at the first three steps are exactly
the prescribed increments of \(\ell\).
In particular for \(r<n<N\), \(m=n-r\le j\),
\[
 \sum_h p_h^*\widehat Z_{n-h}-\widehat Z_n\le
 \frac1j\sum_h p_h(\ell_n-\ell_{n-h})
 -(a_0-.025)p_m+(K-a_0)P_m
 +\frac{1.67}{j^2}\min(.25,.34x).                                  \tag{20}
\]
This follows by comparing with the level \(a_0\) at indices
at or before \(r\), then using (4).
For \(m\le j-1\), \(P_m/p_m\le(1-\rho)/\rho\) when \(p_m>0\).
Hence the two middle terms are at most \(-.0003p_m\) by (19).
When \(p_m=0\) they vanish.
At \(m=1,2\) the error in (20) is bounded by \(.0003p_m\),
using \(p_2=\rho x/2\). At \(m=1\) the spare margin exceeds
\(\eta^{r+1}\). At \(m=2\) the adjustment in \(Z_{r+2}\)
covers \(\eta^{r+2}\) exactly. Thus (16) holds on these two steps.

For \(n=j+k,\ 0\le k<r\), \(J_k\) is at least the sequence
starting at one and continuing by \(z\mapsto\rho+.393z\).
We have
\[
      \beta\mu J_k-\sum_h p_h(\ell_n-\ell_{n-h})>.004 .
\]
At \(k=0\) the sum equals \(.34\). At \(k=1\) it is
\(.4+.34(1-\rho)\); use \(\mu\ge2-\rho\) and concavity of
\(\beta(2-\rho)(\rho+.393)\). At \(k=2\) it is at most \(.4\mu\)
and \(\beta J_2>.408\). For \(3\le k<r\) the sum is at most
\(.409\mu\) and \(\beta J_k>.413\).
The last error in (20) is at most \(.4175/j^2\). Including the
adjustment and the geometric term adds at most \(3\eta^{j-1}\)
on these steps, since \(\sum p_h^*\le1+.25/j^2\). This proves
the middle bound of (16) for \(r<n<j+r\).

### The end of the multiplier

We record the following bounds:
\[
 Z_{N-h}=.11/j\ (1\le h\le5),\qquad
 j Z_{N-h}\le.11+.409(h-5)_+\ (1\le h\le j).
                                                                    \tag{21}
\]
Indeed at \(h=7,6,5\) the linear term after multiplication by \(j\)
is \((a_0-\sigma)j+\sigma(h+2)-.322\).
It is at most \(.56,.16,0\), respectively. Before reaching
\(h=7\), the linear term, when above the floor, can be exceeded
by the geometric alternative only if it is less than
\(\eta\sigma/(1-\eta)<.273\). Once the line drops below .56,
the maximum after this scaling is at most .56 at that step
and thereafter. Thus at \(h=7\) the bound .56 holds, at \(h=6\)
the bound .224 holds and from \(h=5\) the floor applies.
The slope bound gives the second inequality through \(h=j-2\).
At \(h=j-1,j\) use \(Z_{r+2}=a_0+\eta^{r+2}\)
and \(Z_{r+1}=a_0\) directly.

In particular \(c_{N-1}=.066/j,\ c_N=-.011/j\) and
\(J_N\ge(.26\cdot.066-.011)/j>.006/j\).
Also \(c_{N-h}^+\le2h/j\) for \(h\ge2\), by (21) through
\(h=j\) and by \(c_n\le1.002\) at earlier indices.
Thus \(.11\tau+2\sum_{h\ge2} h\tau^h<.011\) proves the
last bound of (16). All the \(J_n\) are now nonnegative.

At \(n=N-1=j+r\), (21) gives
\[
 j\left(\sum_l p_l^* Z_{n-l}-Z_n\right)
 \le .409\sum_{l\ge5}(l-4)\frac{.694^{l-1}}{l!}
             +\frac{.25}{j^2}(.11+.409j)<.0016 .
\]
Here the right side includes the full error from (4).
This is smaller than \(\beta\mu J_r>.001825\), with room for
\(j\eta^n\). This step is where the choice \(Z_r=.025\)
preserves a strictly positive contribution.

At \(n=N+h,\ h\ge0\), we have \(Z_n=.033\eta^h/j\).
For \(h=0\), the same estimate bounds \(j\sum_l p_l^* Z_{n-l}\)
by \(.11+.0016\), while
\(\beta\mu J_{j-2}\ge\beta(a_0-.025\eta)\).
For \(1\le h\le j/4\), use \(Z_{n-1}\le.033/j\) to bound this
sum after multiplication by \(j\) by
\[
                .033\rho+.11(1-\rho)+.0016<.060 .
\]
At \(k=n-j=j-2+h\), we have \(J_k\ge c_k>.17\).
Indeed \(Z_k\ge a_0-\sigma/4\) here and the preceding term
is at most \(Z_k+\sigma/j+\eta^{j-1}\).
Thus \(\beta\mu J_k>.062\).

For \(h>j/4\), the short sum is at most
\[
 \frac{\eta^h}{j}\sum_l l p_l(.11+\sigma l)\eta^{-l}
 \le\frac{25\eta^h}{j}
\]
by (21), the geometric tail and \(g_{j,l}\le l\).
For \(k=n-j<N\) the last four coefficients give
\[
 J_k\ge(.26/\eta)^3(Z_k-\eta^4 Z_{k-4})
 \ge\frac{(.26/\eta)^3}{j}\big(.11-\eta^4(.11+4\sigma)\big)
 >.017/j.
\]
For \(k\ge N\) use \(J_k>.006\eta^{h-j}/j\).
Both bounds suffice since \(26j\eta^{j/4}<.002<.006\beta\).
This includes the geometric term of (16) and completes (9).

## Passing to the next run

Write \(s'=t+1,\ u=s'-j\). In the old orientation set
\[
 S_k=\sum_{1\le h<j-k}p_{h+k}g_{s'+k,h+k}C_{s'-h},\qquad
 F_k=bL_{u+k}-S_k\qquad(0\le k<j).
\]
Then \(F_0=-C_{s'}\ge0,\ 0<S_0\le bL_u\), and
\[
                S_k\le (1+k/j)\frac{x^k}{(k+1)!}S_0 .              \tag{22}
\]
Compare corresponding terms using
\(d_{s'}/d_{s'+k}\le(s'+k)/s'\) and
\((s'-h+a(h+k))/(s'-h+ah)\le1+k/s'\).

Suppose first that \(u\ge j-2\).
The growth bounds in (9) apply through \(u+2\).
For \(v=u+1,u+2\) we have
\(L_v^+\ge B_v C_v,\quad L_{v-1}^+\le1.013 B_{v-1}C_{v-1}\).
As in (18), using the sharper factor \(1/(1-1/(j\eta))\)
before rounding, (3) gives \(L_v^+\ge.393L_{v-1}^+\).
This comparison persists for \(L\) by (5).
Furthermore \(A_{u-s}\le1.013B_uC_u\) and
\[
 L_{u+1}\ge\left(\eta\frac{j-2}{j-1}-1.013\tau\right)B_u C_u ,
 \qquad A_{u-s}\le3L_{u+1}.
\]

If \(0\le u\le j-3\), the run is initial and \(A\) vanishes.
Now \(C_{v+1}\ge\rho C_v\) through the initial block, so
\[
        x L_u\le1.008 L_{u+1},\qquad L_{u+2}\ge.343L_{u+1}.
\]
Indeed \(L_v\le B_v C_v/(1-1/(j\rho))\) there,
\(x/\rho=\lambda\le a\), and
\(a B_u/B_{u+1}\le a(u+1)/(u+a)\le1\), including \(u=0\).
Also \(B_{u+2}/B_{u+1}\ge1/2\).

In either case put \(T=bL_{u+1}>0\). Equations (5), (22) give
\[
 F_1\ge.11T,\qquad F_2\ge.18T,\qquad
 \sum_{k=3}^{j-1} F_k^-<.045T,\qquad
                  \max_{3\le k<j} F_k^-<.037T .                    \tag{23}
\]
For the first two, use \(L_u/L_{u+1}\le1/.393\)
in the first case, or the displayed bounds on \(xL_u\) and
\(L_{u+2}\) in the second. The latter also uses
\(1.008\cdot.694^{k-1}\le.694^k/.393\) for \(k\ge1\).
For the others, the cost in units
of \(T\) at step \(k\) is at most
\[
              \frac{(1+k/j).694^k}{.393(k+1)!}+3\tau^k .
\]
The first summand from \(k=3\) onward has consecutive ratio
at most \((1+1/j).694/5\). All retained terms of the old
delay are nonnegative through \(u+j-1=t\).

In the new orientation \(Y_k=-C_{s'+k}\), the initial forcing
at \(s'+k\) is precisely \(F_k\) by (1). Every initial prefix
has total negative forcing at most .156 times the positive forcing,
since a negative term can first occur at step three and
\(.045/.29<.156\). The impulse bounds used in (8) now give
\(Y_1>0\) and \(Y_k\ge.53\cdot.29T\) for \(2\le k<j\).
At steps one and two, \(Y_k\ge\rho Y_{k-1}\), and thereafter
\(Y_k\ge\rho Y_{k-1}-.037T>\eta Y_{k-1}\) through \(k=j-1\).
This proves (7) for the new run. If \(Y_0=0\), (5) for this run
implies its delay at \(s'\) is nonpositive, giving \(Y_j>0\)
from the short terms. Thus every zero is followed by \(j\)
strict entries of the sign opposite to the preceding entry.

Induct on the later row as in the
[ordered argument](ordered-medium.md#directed-interlacing).
The rows have positive leading and constant coefficients and degree
\(\lfloor n/j\rfloor\). At the negative roots of the earlier row,
the sign of the later one alternates by the run argument. Counting
the successive gaps gives all roots, their simplicity and the stated
orientation.
