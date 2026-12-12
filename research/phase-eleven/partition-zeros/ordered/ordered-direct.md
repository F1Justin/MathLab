# All ordered rows from one real recurrence

Keep \(X,\rho,U_j,C_m,p_i,P_i,q_i,L_m,W_m,D_i\) and (1)–(2) of
[the ordered sign-run proof](uniform.md). Here the exponent is one,
\(0\le\lambda\le1\) and \(b\ge0\) is arbitrary. In particular
\[
 C_m=\sum_{h=1}^{j-1}p_h C_{m-h}-b L_{m-j},\quad
 W_m-W_{m-1}=-bL_{m-j},\quad
 W_m=\sum_{i=0}^{j-2} P_i C_{m-i},\quad L_m=\sum_{i\ge0}q_i C_{m-i}.
\]
Use \(C_0=1\), zero extension to negative indices and
\(E_m=\sum_{l\ge0}10^{-l}|C_{m-l}|\).
Set \(\mu=\sum P_i\le1.4\), so \(\sum iP_i\le.5\).
We also have \(P_i\le 1.45/(i+1)!\) and \(q_{i+1}\le q_i/j\).

**Theorem.** For \(j\ge10^8\), every zero at a nonnegative index in the sequence \(C_m\)
is followed by \(j\) nonzero entries, all of the same sign.
Consequently the ordered rows have simple negative roots with strict
interlacing at all shifts up to \(j\), for every such cutoff and all
row indices.

We allow a sign to persist arbitrarily long. The new estimate compares
values at distance \(\lfloor j/32\rfloor\) within a sign run, using the
remaining positive mass over a full delay interval. This supplies the
short-distance control needed at the next change of sign.

## Positive region and induction

If \(jb\le .1\) all entries are positive. With \(c=1-.2/j\), induct on
\(W_m\ge c W_{m-1}\) and \(0<C_m\le W_m\). Indeed
\[
 0\le L_{m-j}\le c^{-j}\Big(\sum q_i c^{-i}\Big) W_{m-1}\le 1.3 W_{m-1}
\]
by the earlier inequalities, giving the bound on \(W_m\).
Then \(C_m\ge (1-.4c^{-j})W_m>0\).

Let \(jb>.1\). Start the first run at zero and each next run at the first
entry of opposite sign or zero, reversing the sign even in case of zero.
A run may be infinite. Fix a run starting at \(s\), choosing its sign
as positive by multiplying the whole sequence by that sign.
Our induction asserts
\[
 \begin{split}
 &C_s\ge0,\quad C_{s+i}>0,\quad C_{s+i}\ge C_{s+i-1}/2
                                      &&(1\le i<j),\\
 &C_{s+l}\le2 C_{s+i}               &&(0\le l\le i<j),\\
 &E_{s-1}\le 10^4 C_{s+1}.
 \end{split}                                                        \tag{1}
\]
If \(C_s=0\), we also prove \(C_{s+j}>0\).
The initial conditions hold since the first \(j\) entries satisfy
\(.69\le D_i\le1\), and \(E_{-1}=0\).
It suffices to continue the induction when this run ends.
Let \(t\) be its last index, \(g=s+j-1\) and \(u=t+1-j\). We will show
\[
 \begin{gathered}
 A=C_{u+1}>0,\qquad C_u\le2A,\qquad C_{u+2}\ge A/2,\qquad
 E_u\le10^4 A,\qquad E_t\le 100 b A .
 \end{gathered}                                                     \tag{2}
\]
The two ends of a long run are related by these estimates.

## The first delay after a change of sign

Until the run ends set
\[
 H_v=\sum_{i=0}^{\min(j-2,v-s)}P_i C_{v-i}\qquad(s\le v\le t).
\]
Thus \(H_v=W_v\) for \(v\ge g\), and
\(C_v\le H_v\le1.8 C_v\) for \(s\le v\le g\), by (1).
For \(s+1\le v\le t\), \(L_v>0\).
At \(s+1\) the tail from before \(s\) costs at most
\(j^{-2}E_{s-1}\). For \(v\ge s+2\) that tail is bounded by
\(q_{v-s-1} E_{s-1}/j^2\), covered by the term at \(s+1\),
so in fact \(L_v\ge C_v\) there.
In particular \(W_v\) is nonincreasing from \(g+1\) onward within the run.

If \(u\le g-2\), (1) gives the first three bounds of (2). It gives
\(E_u\le 3A+10^{-1}E_{s-1}\le 2003 A\) as well.
For \(s\le v\le u\), retained entries are at most \(2A\) and the
tail costs at most \(E_{s-1}/j\le 2\cdot10^4 A/j\).
Hence \(|L_v|\le 2.01 A\).
The transition at \(t+1\) and \(P_i\le p_{i+1}/p_1\) imply
\[
 W_t\le \frac{1}{p_1}\sum_{h=1}^{j-1}p_h C_{t+1-h}
       \le b L_u/p_1\le3bA .
\]
For \(t-h\ge g\) the backward identity
\[
 W_{t-h}=W_t+b\sum_{l=1}^{h}L_{u-l}                                 \tag{3}
\]
gives \(C_{t-h}\le 3(h+1)bA\).
For older entries back to \(s\) use \(C_v\le2C_g\), giving
\(C_{t-h}\le6(h+1)bA\). Summing with geometric weights gives
\(E_t\le8bA\) since \(10^{-j}E_{s-1}\le2\cdot10^{4-j}A\) and
\(jb>.1\). This settles (2) for these runs.

## A comparison over one thirty-second of a delay

It remains to treat \(u\ge g-1\), so \(t\ge g+j-2\).
Put \(r=\lfloor j/32\rfloor\), \(q=1/16\).
We claim that
\[
         H_{v+l}\ge q H_v\qquad(s\le v\le u-1,\quad 0\le l\le r).
                                                                        \tag{4}
\]
For the first comparison across \(g\), put
\(R=\sum_{i=s}^{g-3} C_i\ge (j-4) C_{s+1}/2\).
The total absolute leakage in all the \(L_i\) from entries before
\(s\), for \(i\ge s\), is at most \(2 E_{s-1}/j\le .001R\).
Since \(W_{g+j-3}>0\), summing the recurrence gives
\[
 W_g\ge b\sum_{i=s}^{g-3}L_i\ge.99 b R .
\]
The entries \(C_s,\ldots,C_{s+r}\) sum to at most
\(2(r+1)R/(j-r-4)<.07R\) by (1). Hence the sum of the absolute
values \(|L_i|\) on the same interval is at most \(.08R\).
We obtain
\[
                   W_{g+l}\ge .90 W_g\qquad(0\le l\le r+1).
                                                                        \tag{5}
\]
This and (1) give (4) at \(v\le g+1\), using
\(C_g\ge C_v/2\) for \(v\le g\) and
\(W_{g+1}\le 1.1 W_g\).

Prove (4) by the first possible failure, at \(m\ge g+2\).
Monotonicity after \(g+1\) gives \(W_{m+r}<q W_m\).
Since \(m\le u-1\), \(m+j\le t\). Write \(a=m-j+1\).
We first dispose of \(a<s+r\). The preceding growth comparison
extends through \(2r+1\) in (5) with lower bound \(.80W_g\),
since \(2(2r+1)/(j-2r-4)<.14\); the upper bound remains
\(1.1W_g\) by monotonicity. Thus this case cannot fail.

For \(a\ge s+r\), all \(L_i\) from \(a\) through \(m\) are
at least \(C_i\). We have
\[
 b\sum_{i=a}^m L_i\le W_m,\qquad
 b\sum_{i=a}^{a+r-1}L_i>(1-q)W_m.                                   \tag{6}
\]
Write \(M=\max_{a\le i<a+r}H_i\). For the earlier boundary the
already proved comparisons give
\[
 H_{a-l}\le16^{\lceil l/r\rceil}H_a\quad(1\le l\le a-s),
 \qquad E_{a-1}\le20 H_a .                                          \tag{7}
\]
Indeed the geometric sum for the latter contributes at most
\(16/((1-.1)(1-16\cdot10^{-r}))\) times \(H_a\) from the
current run. The earlier tail is at most
\(10^{s-a}10^4\,16^{\lceil(a-s-1)/r\rceil}H_a<H_a\).
Consequently
\[
 \begin{split}
 \sum_{i=a}^m H_i&\le\mu W_m/b+10M,\\
 \sum_{i=a}^{a+r-1}H_i&\ge\mu(1-q)W_m/b-4M.                         \tag{8}
 \end{split}
\]
For the first bound, the leakage from \(C_{a-l}\) costs in total
at most
\(H_a\sum_{l\ge1}16^{\lceil l/r\rceil}\sum_{i\ge l}P_i\).
Through \(l=r\) this costs at most \(8 H_a\), by \(\sum i P_i\le.5\).
Beyond \(r\) use \(16^{\lceil l/r\rceil}\le16\cdot2^l\) and
\(P_i\le1.45/(i+1)!\), giving less than \(H_a\).
For every \(a\le d\le m\) under discussion the precise shorter-interval
bound is \(\sum_{i=a}^d H_i\le\mu\sum_{i=a}^d L_i+10 H_a\).
For the second bound the missing right edge of the first block
costs at most \(M\sum iP_i\le M/2\). The sum of \(L_i\) in
that block exceeds the sum of \(C_i\) by at most
\(2rM/j+2 E_{a-1}/j<M\). This proves (8) using (6).

The maximizing index for \(M\) and the next \(r-1\) positions have
\(H_i\ge M/16\) by the comparisons preceding \(m\).
Consequently \(rM/16\le\mu W_m/b+10M\), giving
\(M\le24 W_m/(br)\).
There are 31 full blocks starting at \(a\), followed by at least
\(r\) more positions through \(m\). By (4) at prior indices the
successive block sums are bounded below by the first sum times
\(1,q,\ldots,q^{30}\), respectively. On the last \(r\) positions
\(H_i\ge W_m\), since \(m\ge g+r\) and \(W\) decreases from
\(g+1\). Thus (8) gives
\[
 \mu W_m/b+10M\ge(1-q^{31})\mu W_m/b-5M+rW_m .
\]
It follows that \(br\le\mu q^{31}+360/r\), contradicting
\(jb>.1,\ r\ge j/33,\ j\ge10^8\).
This proves (4).

## Local comparison at the end of a long run

For \(g\le m\le u+1\), with \(a=m-j+1\), we claim
\[
                       b|L_a|\le.001 W_m .                          \tag{9}
\]
When \(a<s+r\), every \(C_i\) from \(s\) through \(a\) is at most
\(2 R/(j-r-4)\) by (1). Add the older tail \(E_{s-1}/j\),
and use \(W_m\ge.90 W_g\ge.89 b R\) and
\(C_{s+1}\le2R/(j-4)\).
When \(a\ge s+r\), the first \(r\) positions from \(a\)
have \(H_i\ge H_a/16\) by (4), and
\(b\sum_{i=a}^{a+r-1}L_i\le W_m\) since \(m+r\le t\).
The shorter-interval upper bound in (8) gives
\(rH_a/16\le\mu W_m/b+10 H_a\), so \(H_a\le24 W_m/(br)\).
Equation (7) gives \(|L_a|\le C_a+ E_{a-1}/j\le1.01 H_a\),
proving (9).

Thus \(W_{m+1}\ge .999 W_m\) on these steps, and
\[
                  C_m\ge .15 W_m\qquad(g\le m\le u+2).             \tag{10}
\]
Indeed for \(1\le i\le32\), one has
\(C_{m-i}\le 2 W_{\max(g,m-i)}\le 2.07 W_m\) by (1) and (9).
For \(32<i\le j-2\), (4) gives
\(C_{m-i}\le 32\cdot 2^i W_m\): compare first to the position
\(\min(m,u)\) in steps of at most \(r\), then use (9) for at most
two further steps. If \(u=g-1\) use (1) directly up through \(g\).
The latter tail in \(W_m\) costs less than \(.001 W_m\) by the
factorial bound on \(P_i\). The first part costs at most
\(2.07\cdot.4 W_m\). This proves (10).

Consequently \(C_{m+1}\ge .69 C_m-.001 W_m>C_m/2\) for
\(g\le m\le u+1\). Together with (1) if \(u=g-1\), this gives
the first three assertions in (2). Moreover \(H_u\le8 A\) by
(9)–(10) or by \(H_u\le1.8 C_u\) if \(u=g-1\). The comparison
(7) applies at \(a=u\), so \(E_{u-1}\le160 A\), \(E_u\le18 A\).
This also yields \(|L_u|\le2.01 A\) and \(W_t\le3 b A\) as before.

For the final history bound, use (3) as far back as \(g\), and
bound entries before \(g\) down to \(s\) by \(2W_g\). For
\(0\le h\le t-s\) this gives
\[
 C_{t-h}\le2\left(3bA+b\sum_{l=1}^h |L_{u-l}|\right).
\]
Since \(\sum_{i\ge0}10^{-i}|L_{u-1-i}|\le
(1-10/j)^{-1}E_{u-1}\le161 A\), summing the preceding inequality
with the same geometric weights costs at most
\(2 bA(3/.9+161/9)<43 bA\).
The remaining tail \(10^{s-1-t} E_{s-1}\le10^{1-j}E_u\)
is less than \(bA\). This completes (2).

## Start of the next run

The next start is \(s'=t+1\). In the notation of the
[lower length bound](uniform.md#lower-length-bound) take
\(Z_h=C_{s'-h}\), \(M_k=L_{u+k}\) and
\(S_k=\sum_{h=1}^{j-1-k}p_{h+k} C_{s'-h}\) for \(0\le k<j\).
Only (2), together with the nonnegative history from \(u\) to
\(t\), was used for equations (5)–(7) there.
Explicitly, the negative of the new entries is the convolution of
\(D_i\) with \(f_k=bM_k-S_k\). We have
\[
 f_0\ge0,\quad S_0\le2.01 bA,\quad
 f_1\ge .28 bA,\quad f_2\ge .32 bA,\quad
 \sum_{3\le k<j}f_k^-\le.04 bA .
\]
Consequently the new signed entries through age \(j-1\) have the
two growth comparisons in (1) by the cited lower length bound.
Their age-one entry is at least \(.28 bA\), while
\(E_{s'-1}\le100 bA\) by (2). This proves the history comparison.
When \(C_{s'}=0\), the delayed sum \(L_{s'}\) in the old sign
contains the nonnegative term \(q_{j-1}A\), and its older tail is
at most \(q_{j-1} E_u/j\). Equation (2) gives \(L_{s'}\ge0\),
so the strictly positive short contribution in the new sign forces
a strictly signed entry also at age \(j\). This proves the induction.

At \(\lambda=0\) the denominator is \(1-z+bz^j\), with the strict
rod window by its two-term recurrence. In the mark \(-b\) all leading
and constant coefficients stay positive, and degrees are fixed.
At a first loss for any pair, a repeated root also traps a root of
the other member by the preceding strict interlacing, so a common
negative root would be necessary. The sign-run result excludes it
throughout \(0\le\lambda\le1\). This proves the ordered assertion.

[Zuo's bounded window](https://raw.githubusercontent.com/AlexZander-666/ordered-partition-large-blocks/main/bounded-window/README.md)
treats bounded row-to-cutoff ratios, and
[ProgramComputer](https://github.com/ProgramComputer/open-math-research/tree/main/topics/ordered-large-blocks)
reports uniform eventual adjacent interlacing. Here the cutoff is explicit,
the row-to-cutoff ratio is unrestricted and the result includes the
whole directed window.
