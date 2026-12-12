# Gamma windows for cutoffs 11 through 199

**Theorem.** For every integer \(11\le j\le199\), every
\(0<a\le1\), and every integer \(n\ge0\), let
\[
 R_{n,j}^{(a)}(t)=n![z^n]\left(1-\frac1a\left(
      \sum_{h=1}^{j-1}\frac{z^h}{h!}
         +t\sum_{h\ge j}\frac{z^h}{h!}\right)\right)^{-a}.
\]
These rows have \(\lfloor n/j\rfloor\) simple negative zeros.
For each shift \(1\le d\le j\), rows \(n,n+d\) strictly interlace,
with the later rightmost root farther right when both are
nonconstant. Constants have empty root lists.

We use the diagonal \(\lambda=a\) of the
[Gamma multiplier argument](gamma-medium.md). The finite verification
uses only intervals in the shape parameter and integer arithmetic.
The [checker](check_gamma_bridge.py) constructs each multiplier from
its inequalities. Run `python3 check_gamma_bridge.py` without
arguments to check every cutoff from 11 through 199.

Use the notation \(x,\rho,X,Q,p_h,q_l,g_{n,h},B_v,C_n,L_v,P_i,\mu,W_n\)
of that argument. In particular \(x=a\rho\),
\[
 a=\sum_{h=1}^{j-1}\frac{x^h}{h!},\qquad
 p_h=\rho\frac{x^{h-1}}{h!},\qquad
 \rho^{-1}=\sum_{h=1}^{j-1}\frac{x^{h-1}}{h!}.
\]
The positive changes \(z\mapsto xz\) and
\(y=t a^{j-1}\rho^j/j!\) give the normalized generating function
\((1-X(z)-y z^j Q(z))^{-a}\). For a negative mark write \(y=-b\).
For \(j\ge11\), \(0<x<.694\) since the sum through six at .694
exceeds one. The tail probabilities \(P_i=\sum_{h>i}p_h\) increase
with \(x\), by comparing ratios of the weights at two points. Thus
\(\rho\) decreases, and \(\mu=\sum P_i\) and \(P'(1)=\sum iP_i\)
increase. Put \(z=j/(j-1)\). By the
[exact positive interval](gamma-fold.md) we can suppose
\[
 b>\beta,\qquad
 \beta=\frac{P(z)}{(j-1)z^j(1+xz/(j+1)/(1-xz/(j+2)))}.              \tag{1}
\]
Indeed the upper bound for \(Q(z)\) follows by geometric summation
after degree one, and \(X(z)-1=P(z)/(j-1)\).

## Averages and positive impulses

We give details of the additional estimates used in the verification.
For \(u\ge0,\ h\ge1\), set \(\delta=a(1-a)\). Direct division gives
\[
 \frac{g_{u+h+1,h}}{g_{u+h,h}}
 =1-\frac{\delta h(h-1)}{(u+ah)(u+1)(u+h+a)},\qquad
 \frac{g_{u+h,h}}{g_{u+h+1,h}}
 =1+\frac{\delta h(h-1)}{(u+1+ah)(u+a)(u+h)}.                     \tag{2}
\]
The checker bounds \(B_0=j/\prod_{l=1}^{j-1}(1+a/l)\) separately.
It obtains \(B_j\) and the short weights by
\[
 \frac{g_{n,h+1}}{g_{n,h}}=
  1+\frac{\delta h}{(n-h-1+a)(n-h+ah)}
\]
starting with \(g_{n,1}=1\), and uses (2) backwards for
\(B_{j-1},\ldots,B_1\). Each is also at most \(B_0\).

Write
\[
 e_h=p_h(g_{j,h}-1),\quad E=\sum e_h,\quad U=(1+E)^j,\quad
 D_n=[z^n](1-X(z))^{-1},\quad D=1-\rho(\mu-1).
\]
For \(n\ge1\), \(\rho\le D_n\le D\). The lower bound uses
\(p_h\ge\rho P_{h-1}\) in the renewal recursion. For the upper
bound, \(P_i/p_{i+1}\) decreases with \(i\) on its support, hence
\(P_{n+l}\le P_nP_l\). The identity \(\sum_{i=0}^nP_iD_{n-i}=1\)
gives
\[
 D_n\le 1-\rho\sum_{i=1}^nP_i-(1-\rho)P_n
      \le 1-\rho(\mu-1)
\]
since \(\rho\mu\le1\), by comparing coefficients in
\(\sum_{h=0}^{j-2}x^h/h!\le(\sum_{h=1}^{j-1}x^{h-1}/h!)^2\).
A unit impulse at a position at least \(j\) propagates under the
short recurrence through ages \(0\le n<j\) with coefficients between
\(D_n\) and \(D_n+(1+E)^n-1\). Indeed the excess at age \(n\)
is bounded by the maximum earlier excess plus
\(E(1+E)^{n-1}\). Thus the upper bound is \(U\) at every age,
and \(U_1=D+U-1\) at positive ages.

For the initial run the following bound holds through \(j-1\).
\[
 C_0=1,\quad \rho\le C_n\le I=aD+(1-a)\mu\quad(1\le n<j).           \tag{3}
\]
For \(1\le k\le n\), the quotient of normalizers
\(d_k/d_n\le(n/k)^{1-a}\le a+(1-a)n/k\), by
\(1+a/h\ge(1+1/h)^a\) for the successive factors.
Expand in powers of \(X\). Summing with these two majorants gives
\(aD_n+(1-a)[z^{n-1}]X'(z)/(1-X(z))\le I\).

## Signs and the delayed comparison

Use the sign runs starting at \(s\), orientation,
\(g=s+j-1\), truncation \(C^+\), retained delay \(L^+\), forcing
\(f\), \(G_l=\sum_{v=s}^l f_v^+\), and \(H=PC^+\) as in
[the large-cutoff argument](gamma-medium.md#signs-and-a-run).
Given the previous run of length at least \(j\) with last entry
strict, we have
\[
 A_v=L_{s+v}^+-L_{s+v}\ge0,\qquad A_{v+1}\le\tau A_v,
 \qquad \tau=\frac{x}{j+1}\frac{2j+1}{2j-3}.                         \tag{4}
\]
For \(s=0\) these differences vanish. For \(s>0\) the same maximum
argument applies, using the checked inequality
\[
 \frac{1+\sum_{h=1}^{j-1}h\,2^h x^{h-1}/h!}{\beta 2^j}
                      +\frac2{j-2}<1 .
\]
Indeed successive weights in \(L_v\) have ratio at most
\(1/(j+l+1)\) from lag \(l\) to \(l+1\), since \(x\le a\)
offsets the possible factor \(1/a\) from the normalizers.
After the first \(j\) older entries the maximum argument bounds the
absolute remainder by \(w/(1-w)\) times their nonnegative sum,
where \(w=2/(2j+1)\). Each fixed older index has coefficient ratio
at most \(x/(j+1)\) when \(v\) increases by one, because
\(g_{n+1,h+1}/g_{n,h}\le1+1/h\) and \(h\ge j+1\).
Combining the bounds proves (4). Thus \(f_n=b A_{n-s-j}\) whenever
\(n\ge s+j\).

Fix the verified \(\eta\) for this parameter cell and put
\(V_k=C_k^+-\eta C_{k-1}^+\). The following improvement is useful
at small cutoffs. Whenever \(v\ge j-2\) and \(V_k\ge0\)
through \(v+1\),
\[
 L_{v+1}^+-\theta L_v^+\ge\sum_{l\ge0}q_l V_{v+1-l},\qquad
 \tau<\theta\le\eta(1-\Delta),                                    \tag{5}
\]
where \(t=1/(j\eta)<1\) and
\[
 \Delta=\frac{t^{j-2}}{1-t}
   +\sum_{l=0}^{j-3}t^l
      \frac{\delta h(h-1)}{(u+ah)(u+1)(u+h+a)},
 \qquad h=j+l,\quad u=j-2-l .
\]
To see this, insert \(C_{v+1-l}^+=V_{v+1-l}+\eta C_{v-l}^+\)
in the new delay. The weight loss on \(C_{v-l}^+\) is bounded by
(2) at \(u=j-2-l\) for \(l<j-2\), and by one thereafter.
Relative to \(B_vC_v^+\), each old term is at most \(t^l\),
by the growth assumption. This also holds as an undivided
inequality when the leading term vanishes. The total loss before
multiplication by \(\eta\) is at most \(\Delta L_v^+\).
Each new weight on \(V\) is at least \(q_l\), proving (5).

## Constants for the transition

The constants below specify the induction hypothesis as well as the
passage to the next run. At the start of a run assume
\[
 C_s\ge0,\quad C_{k+1}>0,\quad V_{k+1}\ge0\quad(s\le k<g),\qquad
        \sum_{v=s}^l f_v^-\le\nu G_l\quad(s>0,\ s\le l\le g).       \tag{6}
\]
If \(C_s=0\), also require \(C_{s+j}>0\). At every later start retain
the preceding transition's scale \(T>0\) and the individual bounds
\(f_{s+1}\ge d_1'T, f_{s+2}\ge d_2'T, f_{s+k}^-\le w_kT\)
for \(3\le k<j\), with constants specified below. The first run
satisfies (6) by (3) and \(\rho>\eta\). For \(s>0\), (6) gives
\[
       L_0'G_l\le C_l\le U G_l,\qquad H_l\ge\alpha G_l,\qquad
        L_0'=\rho-U\nu>0,\quad \alpha=1-\nu>0                      \tag{7}
\]
on the initial block. This follows from the short impulse bounds and
nonnegative short errors. On the first run \(H_l\ge1\) there.

Suppose this run ends at \(t'\ge g\). Put \(s'=t'+1\) and
\(u=s'-j\). We prove below
\[
                V_{i+1}\ge0\qquad (s\le i\le u+1).                \tag{8}
\]
Given (8), write in the old orientation
\[
 S_k=\sum_{1\le h<j-k}p_{h+k}g_{s'+k,h+k}C_{s'-h},\qquad
             F_k=b L_{u+k}-S_k \quad(0\le k<j).
\]
Then \(F_0=-C_{s'}\ge0\), \(0<S_0\le bL_u\), and
\[
 S_k\le r_k\frac{x^k}{(k+1)!}S_0,\qquad
 r_1=1+\frac1{4(j-1)j},\quad
 r_k=1+\frac{k(k-1)}{(j-1)(j+k-1)}\quad(k\ge2).                    \tag{9}
\]
Indeed at \(h=1\), writing \(n=s'\), the ratio between the two
\(g\)'s is at most
\[
 \frac{1+ak/(n-1+a)}{1+ak/(n+k-1)}
 =1+\frac{ak(k-a)}{(n-1+a)(n+k-1+ak)}
\]
by multiplying the \(k\) factors \(1+a/(n+l)\) in the denominator.
At \(h\ge2\) the ratio is at most \(1+k/n\), and the factorial
ratio supplies a further factor \(2/(k+2)\).

If \(u\ge j-2\), (4), (5), (8) give
\(L_{u+1}\ge\theta L_u>0\),
\(L_{u+2}\ge\theta L_{u+1}\), and
\((\theta-\tau)A_{u-s}\le L_{u+1}\).
Otherwise the run is initial. The first-block growth ratio is at
least \(\rho\), whence
\(L_v\le B_v C_v/(1-1/(j\rho))\) through \(j-1\).
Use \(B_{v+1}/B_v\ge(v+a)/(v+1)\ge a\), and also
\(B_{u+2}/B_{u+1}\ge1/2\), to get
\[
 x L_u\le\frac{j\rho}{j\rho-1}L_{u+1},\qquad
             L_{u+2}\ge\tfrac12(\rho-1/j)L_{u+1}>0.
\]
Set \(T=b L_{u+1}\),
\[
 m_l=x/\theta,\quad m_e=j\rho/(j\rho-1),\quad m=\max\{m_l,m_e\},\quad
 w_k=\frac{m r_k x^{k-1}}{(k+1)!}
        +\mathbf1_{k\ge3}\frac{\tau^k}{\theta-\tau},
\]
\[
 d_1'=1-w_1,\qquad
 d_2'=\min\{\theta-m_l r_2 x/6,(\rho-1/j)/2-m_e r_2 x/6\}.
\]
Then \(F_1\ge d_1'T, F_2\ge d_2'T, F_k^-\le w_k T\) for \(k\ge3\).
The checker verifies positivity of both lower bounds, and uses
\[
 M_0=d_1'+d_2',\qquad \nu=\frac{\sum_{k=3}^{j-1}w_k}{M_0},\qquad
 (\rho-\eta)\left(\rho M_0-U\sum_{l=3}^{k-1}w_l\right)>w_k
                                                       \quad(3\le k<j).
\]
In the new orientation \(F_k\) is exactly the initial forcing.
These inequalities give (6) by the impulse bounds, since at each
step \(k\ge3\) the preceding entry is at least the parenthesized
quantity times \(T\). At steps one and two use \(\rho>\eta\).
When \(F_0=0\), apply (4) at the new start to obtain the extra
strict step from the positive short contribution. This proves the
transition subject to (8).

## Excluding an early growth failure

Suppose (8) first fails at \(i\ge g\). Write
\[
         p=i+1-j,\qquad M=i+j-2=p+2j-3\le t'.
\]
For \(g\le v\le i,\ v<w\le\min(v+j,t')\) the short errors
on the steps from \(v+1\) to \(w\) have sum bounded by
\[
 jE\max_{v\le k\le w} W_k+F W_v,\qquad
 F=\sum_{h=2}^{j-1} e_h\sum_{k=1}^{h-1}\eta^{-k}.
\]
Indeed the earlier entries \(C_{v-k}\) cost at most
\(\eta^{-k}W_v\), and each occurs at most once for a given lag.
All errors are nonnegative. Put
\[
 D_0'=\frac{1+F}{1-jE},\quad
 D_1'=\frac1{(1-\tau)(1-jE)},\quad
 K=\max\{D_0'/(\rho-\eta),D_1'\}-1.
\]
The recurrence for \(W\), (4), and \(W_w>0\) give
\[
 b\sum_{k=v+1-j}^{w-j} L_k^+
                \le D_0'W_v+D_1'b A_{v-g}.                        \tag{10}
\]
For detail, the maximum appearing in the error bound is at most
\(W_v\) plus the error sum and \(bA_{v-g}/(1-\tau)\), giving the
same bound on that entire expression. At a failure we have
\(b L_p>(\rho-\eta)W_i\), by \(p_h\ge\rho P_{h-1}\).
Taking \(v=i,w=M\) and using \(L_p^+=L_p+A_{p-s}\) yields
\[
                \sum_{h=1}^{j-3}L_{p+h}^+<K L_p^+.                 \tag{11}
\]

Here are the finite checks that contradict (11) for
\(s\le p\le s+j\). Put \(z_0=1/j,\ z_1=x/j\) and define
\[
 T_0=B_0,\qquad T_k=B_k I_k,\quad
 I_0=1,\quad I_k=I+z_0 I_{k-1}\quad(1\le k<j).
\]
On the first run \(L_k^+\le T_k\) there by (3). On later runs,
successive weights in the retained part of the delay have ratio
at most \(z_1\), since the earlier index is at least \(s\ge j\)
and the quotient of normalizers is at most \(1+1/j\).
In particular \(L_{s+k}^+\le B_j U G_{s+k}/(1-z_1)\)
for \(0\le k<j\).

When \(M\ge g+j\), for \(d=0,1\) with \(g+d\le i\) and
\(1\le h\le j-3\), put
\[
 \gamma_h(d)=
 \begin{cases}
 \max\{0,1-D_0'A/(A+B)\} &s=0\text{ or }D_1'A\le A+B,\\
 0 &\text{otherwise},
 \end{cases}
\]
where the two bounds are
\[
 \begin{array}{c|cc}
       & A & B\\ \hline
 s=0 & \sum_{l=d}^{d+h-1}T_l & (j-d-h)\rho \\
 s>0 & B_j(hU_1+U-U_1)/(1-z_1)&(j-d-h)L_0'.
 \end{array}
\]
Then
\[
                     W_{g+d+h}\ge\gamma_h(d)W_{g+d}.              \tag{12}
\]
In (10), take \(v=g+d,w=g+j\). The first \(h\) summands
of the retained delay total at most \(A\), and the rest at
least \(B\), in units of one if \(s=0\) and
\(G_{s+d+h-1}\) otherwise. For the later runs, bound each
retained \(C_l\) by \(U_1 G_l+(U-U_1) f_l^+\). Summing over
the prefix of length \(h\) and the geometric weights proves the
bound on \(A\). The rest follows from (7).
Thus the first \(h\) summands carry at most \(A/(A+B)\) of
the total, also valid when the total vanishes. On these steps
\(W\) gains at least \(bA_d\) from the removed history. This
absorbs \(D_1'bA_d A/(A+B)\) under the stated condition, and
\(A_d=0\) on the initial run. Inequality (10) now yields (12).

For an interval \(\mathcal I=[p+1,p+j-3]\) write
\(C^*=\max_{s\le k\le p} C_k\), and put
\[
 \epsilon=\sum_{l=1}^{j-2}(z_0^l-P_l)_++\frac{z_0^{j-1}}{1-z_0}.
\]
Choose \(0\le q\le\min\{q_1,\mu-1\}\). By counting
contributions to \(H\) from before this interval and comparing
the delay coefficients with \(P_l\),
\[
 \mu\sum_{l\in\mathcal I}L_l^+\ge
   (1+q)\sum_{l\in\mathcal I} H_l-[(1+q)P'(1)-q\mu]C^*,\qquad
 L_p^+\le B_p(H_p+\epsilon C^*).                                   \tag{13}
\]
For the first inequality retain \(C_l+q C_{l-1}\) in \(L_l^+\).
Each interior entry covers its contribution to \((1+q)\sum H_l\).
At the right endpoint use \(\mu\ge1+q\). The total weight of the
incoming entries is bounded by \((1+q)P'(1)\). At \(C_p\) one can
deduct \(q\mu\) since its full incoming weight in that bound,
\((1+q)(\mu-1)\), is at least as large.
For \(p=s+k\), \(0\le k<j\), put \(m=g-p\).
First check directly whether
\[
 \min(m,j-3)\rho>K T_k\quad (s=0),\qquad
 \min(m,j-3)L_0'>K B_j U/(1-z_1)\quad(s>0).
\]
These comparisons use only entries through \(g\).
When this direct test fails the checker requires \(k\ge2\),
so \(M\ge g+j\), and applies (13). The table gives upper bounds
\(C',L'\) on \(C^*,L_p^+\), and a lower bound \(A'\) on the
sum of \(H_l\) on \(\mathcal I\), in the stated units. Set
\[
 Y=\min(m,j-3)+\sum_{h=1}^{(j-3-m)_+}\gamma_h(0),\qquad
            c=1-\frac{\sum_{l=k+1}^{j-1}w_l}{M_0\alpha}.
\]
Here the sum defining \(c\) is needed only at \(k\ge2\).
\[
 \begin{array}{c|c|ccc}
    &\text{unit}& C' & L' & A'\\ \hline
 s=0&1&\max(1,I)&T_k&Y\\
 s>0&H_p&U/\alpha&B_j(1+\epsilon C')&cY
 \end{array}
\]
Indeed on later runs \(G_p\ge M_0T\), using the transition
that started this run. Thus the negative forcing after position
\(p\) within its initial block costs at most \((1-c)H_p\).
This gives the lower bound through \(g\), and (12) gives the rest.

For \(p=g+1\), use units of \(W_p\). Take \(C'\) from the
corresponding row of the table and divide it by \(\gamma_1(0)>0\).
Here (12) compares \(W_g\) with \(W_p\). Set
\(L'=B_j(1+\epsilon C')\) and
\(A'=\sum_{h=1}^{j-3}\gamma_h(1)\).
In every use of (13) the checked inequality is
\[
                (1+q)A'-[(1+q)P'(1)-q\mu]C'>\mu K L',
\]
contradicting (11).

## The late multiplier

Suppose \(p\ge s+j+1\) and put
\(r=j-3, N=2j-2\), so \(M-N=p-1\ge s+j\).
Use coefficients \(c_0=1\) and
\[
 c_n=\sum_{h=1}^n c_{n-h}p_h g_{M-n+h,h}\quad(1\le n<r).
\]
Set \(c_n=0\) for \(n>N\) and use zero extension for negative
indices. Define
\[
 Z_n=c_n+\eta Z_{n-1},\qquad J_n=c_n+\theta J_{n-1}\quad(n\le N),
 \qquad J_n=\eta J_{n-1}\quad(n>N),
\]
continuing \(Z_n=\eta Z_{n-1}\) after \(N\). The certificate has
\(Z_n,J_n\ge0, c_r<0\), and \(c_n\ge0\) except at \(r,N\).
It satisfies
\[
 \begin{split}
 c_N+\sum_{h=1}^N\tau^h c_{N-h}^+&\le0,\\
 \eta^n+\sum_{h=1}^{j-1}(p_h+e_h)Z_{n-h}
   &\le Z_n+\beta\sum_{l\ge0} q_l J_{n-j-l}
                                  \qquad(n>r).                      \tag{14}
 \end{split}
\]
For \(s=0\) we replace \(c_N\) by zero. The first inequality is
then unnecessary because \(f_{M-n}=0\) on the whole support.
The second holds in both cases, with the corresponding \(Z,J\).

For \(s>0\), (4) and the first inequality imply
\(\sum_{n=0}^N c_n f_{M-n}\le0\). Consider its short contributions.
The coefficient at \(C_M^+\) is one, the next \(r-1\) coefficients
vanish, and at \(C_{M-r}^+\) the coefficient is \(-T'<0\).
Remove \(C_M^+\) and expand using
\(C_l^+=\sum_{k\ge0}\eta^k V_{l-k}\).
At \(V_{M-r}\) the coefficient is still \(-T'\), and at
\(V_{M-n}\) for \(n>r\) it is at least
\[
               Z_n-\eta^n-\sum_h(p_h+e_h)Z_{n-h}.
\]
Indeed for each short lag, the partial sums of
\(c_l\eta^{n-h-l}\) are nonnegative, and \(g_{M-l,h}\) increases
with \(l\) and is at most \(g_{j,h}\). Summation by parts gives
this bound.

Write \(t_k=M-j-k\). When \(s>0\), \(t_N\ge s\ge j\).
At each \(k<N\), (5) applies to
\(L^+_{t_k}-\theta L^+_{t_k-1}\), since \(t_0=i-2\).
Telescope with coefficients \(J_k\), and use
\(L^+_{t_N}\ge\sum q_l C^+_{t_N-l}\). The delayed contribution
before multiplication by \(b\) is at least
\[
                   \sum_{k,l\ge0} J_k q_l V_{M-j-k-l}.             \tag{15}
\]
For \(s=0\), use (5) only through \(k=r-1\),
since \(t_r=p\ge j\). The remaining terms
\(J_r L_{t_r}^++\sum_{k=r+1}^N c_k L_{t_k}^+\)
have nonnegative coefficients. Use \(L_v^+\ge\sum q_l C_{v-l}^+\)
on these terms, which gives (15) with \(\eta\) in place of
\(\theta\) past \(r\), and hence implies (15) as written.
Combining (14), (15) and (1) gives the strictly positive lower
bound \(C_M^+-T' V_{i+1}\), a contradiction. This proves (8).

## Constructing and checking the coefficients

The checker works in multiples of \(10^{-22}\) with directed
rounding. At a fixed \(j\) it starts with \([0,.694]\),
bisecting until a single \(\eta\) works throughout each closed
cell. It can discard a cell only if the lower bound of the shape
exceeds one. The checks above use upper bounds for costs and
lower bounds for gains. In (1) the checker evaluates \(P(z)\)
at the lower endpoint of the cell and uses an upper bound for
\(Q(z)\) from its upper endpoint.

For the multiplier, bound \(D_n\) recursively by
\(D_n=1-\sum_{h=1}^nP_hD_{n-h}\), intersecting with \([\rho,D]\)
for \(n\ge1\). For \(n<r\) use
\(D_n\le c_n\le\min(U,D_n+nUE)\), by the same impulse comparison
as before. This gives upper bounds for \(Z_n\) and lower bounds
for \(J_n\). At \(r\) set \(Z_r\) equal to the computed upper bound
for \(Z_r-J_r\) obtained by iterating
\[
 Z_k-J_k=(\eta-\theta)Z_{k-1}+\theta(Z_{k-1}-J_{k-1}).
\]
Check \(Z_r<\eta\rho\), so \(c_r<0\) and \(J_r\ge0\).
For \(r<n<N\) choose \(Z_n\) as the maximum of
\(\eta Z_{n-1}\), \(1/(20j)\), \(\mathbf1_{n=r+1}/5\), and the lower
requirement on \(Z_n\) in the second inequality of (14), rounding
each upwards. The exact coefficient is \(c_n=Z_n-\eta Z_{n-1}\).
The variables `c` and `cost` in this step bound it from below
and above, respectively.
For the normalized short sum, use the identity
\[
 \sum_h p_h z_{n-h}
  = z_{n-1}+\sum_{h=1}^{j-2}P_h(z_{n-h-1}-z_{n-h}),
\]
first replacing every \(Z\) by its upper bound \(z\).
This retains normalization even on wide cells.

Take \(c_N\) to be minus an upper bound for the positive sum in
the first inequality of (14). For \(n\ge N\) enclose both
variants by using this negative value for lower bounds and zero
for upper bounds. Verify nonnegativity and (14) through \(n=N+j\),
using only \(q_0 J_N\) in the last delayed comparison. Each term
at that last step scales by \(\eta\) thereafter when keeping only
\(q_0\), so this covers the infinite tail.

Every zero is now followed by \(j\) strict entries of sign opposite
to its predecessor. The [degree and sign argument](ordered-medium.md#directed-interlacing)
gives simple negative roots and the directed strict comparisons
at all distances \(1,\ldots,j\).
