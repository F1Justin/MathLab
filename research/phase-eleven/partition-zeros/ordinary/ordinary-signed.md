# Root signs for ordinary partitions and the limits of local recurrence tests

Write \(s=j-1\), \(a=j-2\), \(j\ge3\), and use coefficients without
factorials in front:
\[
 B(z)=\sum_{h\ge j}z^h/h!,\qquad
 C_r(c,t)=[z^r]\exp\left(cz+\sum_{h=2}^s z^h/h!+tB(z)\right).
\]
The ordinary choice is \(c=1\). Throughout, \(t=-x<0\), a dot denotes
the derivative in \(t\), and negative coefficient indices give zero.
For comparison with the earlier-row test in the ordered problem, we
keep the entire factorial tail even when imposing a recurrence at
just a finite number of rows.

## Exact decomposition at an old root

Suppose \(c\ge1\) and the true ordinary rows strictly interlace
consecutively through row \(n\ge j\). Take a zero of \(C_n\), write
\(d_i=\sigma C_{n-i}(c,-x)\), and choose \(\sigma\in\{-1,1\}\)
so that \(\dot d_0>0\). The
[strict window lemma](ordinary-new.md)
gives \(d_1,\ldots,d_j>0\). Set
\[
 T_i=\sum_{h=1}^a d_{i+h}/h!,\qquad
 H_i=\sum_{h\ge a+1} d_{i+h}/h!=\dot d_i+d_{i+s}/s!,
 \qquad T_{0,\ell}=\sum_{h=1}^\ell d_h/h!.
\]
Insertion in the two rows gives
\[
 x H_1=c d_1+T_1,\qquad (n+1)d_{-1}=T_0-x H_0 .
\]
In particular both \(H_0,H_1\) are positive. Define
\[
 M=d_{a+1} H_0-d_a H_1,\qquad
 \Delta_\ell=d_{\ell+1}^2-d_\ell d_{\ell+2}.
\]
Then the following identity has positive multipliers on every
quantity on the right:
\[
 \boxed{\displaystyle
 -(n+1)H_1 d_{-1}
 =c d_1H_0+\frac{T_0}{d_a}M+
 H_0\sum_{\ell=1}^{a-1}T_{0,\ell}
                   \frac{\Delta_\ell}{d_\ell d_{\ell+1}} .}       \tag{1}
\]
Indeed the left side is \((c d_1+T_1)H_0-T_0H_1\). Subtract the
term with \(M\) and telescope \(d_{h+1}/d_h-d_{a+1}/d_a\).

The sign needed for strict adjacency is positivity of (1). At a
failure at least one of \(M,\Delta_1,\ldots,\Delta_{j-3}\) must be
**strictly** negative. The exact amount required is given by the
positive first term. For \(m=n-j+2\), the identity
\[
 H_i=\sigma\int_0^1\frac{(1-u)^{a-1}}{(a-1)!}
          \big(C_{m-i}(c+u,-x)-C_{m-i}(c,-x)\big)\,du
\]
uses the same common sign as above. Thus \(M\) is a single weighted
shift determinant at row \(m\). In particular \(j=3\) needs no
separate short-distance Turán term. In the notation of the
[earlier threshold-three test](ordinary-three.md#a-finite-order-test-at-an-old-root)
with pair weight one, \(H_0/d_1=I-1\) and
\(M/d_1^2=rI-H(1)+1\). The identity extends that test to
every cutoff and separates the additional short-distance terms.

The shift determinant and the beta average are from
[Alexandersson's ladder argument](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-7182666597)
and its [endpoint case](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-7183253286).
Here the beta parameter is \(j-2\), the underlying rows all have
cutoff \(j\), and the sign is sampled at an ordinary old root.
Equation (1) separates the short terms for this particular sampling.
It does not assume the unsolved all-order ladder inequality.

## Failure of local tests even with arbitrarily many differentiated equations

The next result concerns possible inputs to a root-sign induction.
All sign conditions in the result are evaluations at **one** value
of the mark. We do not claim that the auxiliary polynomials have
real roots throughout, positive coefficients, or the correct
recurrence in the omitted middle rows.

**Proposition.** Fix \(j\ge3\), any starting length \(K\ge0\),
any backward depth \(L\ge j\), and any derivative order \(A\ge2\).
There are arbitrarily large \(n\), arbitrarily small \(x>0\), and
real polynomials \(V_r(t)\), \(0\le r\le n+1\), with the following
properties.

1. The rows through \(K\) are the actual ordinary rows \(C_r(1,t)\).
   Each \(\deg V_r\le\lfloor r/j\rfloor\). In every row the full
   mark-derivative identity \(\dot V_r=[z^r]B(z)V(z,t)\) holds
   identically, where \(V=\sum V_r z^r\).
2. At \(t=-x\) the complete insertion equations
   \[
    r V_r=\sum_{h=1}^{s} V_{r-h}/(h-1)!
             +t\sum_{h\ge j} V_{r-h}/(h-1)!                     \tag{2}
   \]
   hold for \(n-L\le r\le n+1\), including their first \(A-1\)
   derivatives in the mark. No tail has been discarded.
3. At that point \(V_n=0\), \(\dot V_n>0\), and
   **\(V_{n+1}>0\)**. For \(0\le i\le L\) the values
   \(V_{n-i}^{(b)}\), \(0\le b\le A\), are all strictly positive
   except \(V_n=0\). For \(0\le i<k\le L\), \(0\le b<A\),
   \[
    V_{n-i}^{(b+1)}V_{n-k}^{(b)}
          -V_{n-i}^{(b)}V_{n-k}^{(b+1)}>0.                     \tag{3}
   \]
   All zeros among the older scalar values can be assigned signs
   so that changes of sign are at least \(j\) steps apart.
4. The unit shift \(U_r=[z^r]e^z V\) also has positive values in
   the same window through derivative order \(A-1\). For
   \(r=n-L,\ldots,n\), \(q\in\{r,r+1\}\) with \(q\le n\), and
   \(0\le b\le A-2\), it satisfies
   \[
     V_q^{(b+1)}U_r^{(b)}-V_q^{(b)}U_r^{(b+1)}>0 .
   \]
   The comparisons (3) hold for the shifted rows through \(b=A-2\)
   as well.

The construction uses two facts. First, the remote tail can realize
any prescribed finite table of values and mark derivatives. Second,
one can prescribe such a table satisfying (2) with strict margins
in every sign test just listed.

### Interpolation by remote coefficients

Fix a finite range \(-1\le i\le M\). Prescribe arbitrary numbers
\(D_i^b\) for \(0\le b\le A\) in that range. Write
\[
 V(z,t)=\exp((t+x)B(z))\sum_{k=-1}^{n}w_k z^{n-k}
          \pmod{z^{n+2}}.
\]
Set \(w_i=D_i^0\) in the prescribed range and
\(w_{n-r}=C_r(1,-x)\) for \(0\le r\le K\). To arrange
\(V_{n-i}^{(b)}(-x)=D_i^b\) for \(1\le b\le A\), the remaining
columns have entries \([z^{k-i}]B(z)^b\). The rows of this
matrix are independent even on the progression
\(k=M+j,M+2j,\ldots\).

Indeed, multiply column \(k\) by \((k+1)!\). As \(k\) increases
the entry with indices \(i,b\) has leading part
\[
      (k+1)_{\underline{i+1}}\,b^{k-i}.
\]
All other parts are polynomials in \(k\) times \(d^k\) with
\(1\le d<b\), apart from finitely supported terms. This follows
by expanding \(B=e^z-\sum_{h=0}^s z^h/h!\). In a vanishing
linear combination take the largest \(b\) and then the largest
\(i\) at that \(b\). Division by the displayed leading term
contradicts vanishing along the progression.

Consequently a finite set of columns, fixed independently of
the data and of \(n\), spans the table. Choose \(n\) so large
that the last of those columns precedes \(n-K\) by at least \(j\).
Solve on that set and put all other unassigned coefficients equal
to zero. This gives the desired derivatives. It also proves the
degree bound, the mark identity, and the asserted actual starting
rows. If the prescribed scalar values for \(1\le i\le M\) and
the true starting values are positive, every possible intervening
sign change may be placed at a nonzero column. The gaps between
successive such columns at which the sign can change are at least
\(j\).

### A table with the wrong forward sign

Take \(M=L+(A+2)j\), choose the columns and then \(n\) as above,
and keep \(n\) fixed. Put \(e_i^b=x^b D_i^b\). Since the long
sum in (2) is \(\dot V_{r-1}+V_{r-j}/s!\), the differentiated
equations at \(r=n-i\) are exactly
\[
 e_{i+1}^{b+1}
 =\sum_{h=1}^s\frac{e_{i+h}^{b}}{(h-1)!}
 -(n-i)e_i^b-\frac{x}{s!}e_{i+j}^b
 + b e_{i+1}^b+\frac{b x}{s!}e_{i+j}^{b-1}.                   \tag{4}
\]
Terms with multiplier zero are omitted. Use this formula for
\(0\le i\le M-(b+1)j\) in successively increasing \(b<A\).
The free entries \(e_0^{b+1}\) are given below. At \(i=-1\)
solve (4) instead for \(e_{-1}^b\) using its nonzero multiplier
\(-(n+1)\). Unused entries may be filled arbitrarily.

Let \(a=s-1\) as before. With a positive real parameter \(p\) put
\[
 F_h=\prod_{v=0}^{h-1}(p-2v),\qquad
 K_0=0,\qquad K_{b+1}=K_b+a+\mathbf1_{s=2}\,b .
\]
Specify \(e_0^0=0\), \(e_i^0=F_i\) for \(1\le i\le M\), and
\[
        e_0^b=\frac12\,\frac{F_{ab}}{(a!)^b}(1+K_b/p)
                  \quad (1\le b\le A).
\]
First evaluate the polynomial recursion (4) at \(x=0\), and
let \(p\) tend to infinity. For \(i\ge1\) in the computed range,
\[
        e_i^b=\frac{F_{i+ab}}{(a!)^b}
                (1+K_b/p+O(p^{-2})).                           \tag{5}
\]
In (4) the term with \(h=s\) gives the leading expression for
\(e_{i+1}^{b+1}\). The \(h=s-1\) term contributes \(a/p\)
in relative size. The explicit \(b e_{i+1}^b\) contributes
\(b/p\) only for \(s=2\); all remaining terms are relatively
\(O(p^{-2})\) or smaller, since \(n\) is fixed. This proves
(5) by induction, including the step producing \(e_1^{b+1}\)
from the exceptional index zero.

The forward value is
\[
 (n+1)e_{-1}^0=\sum_{h=1}^a F_h/h!-e_0^1
              =\frac{p^a}{2a!}(1+O(p^{-1}))>0
 \qquad (x=0).
\]
For every nonzero denominator needed below, (5) gives
\[
 \frac{e_i^{b+1}}{e_i^b}=\frac{p^a}{a!}
 \left(1+\frac{K_{b+1}-K_b-2a(i+ab)-a(a-1)}p
          +O(p^{-2})\right).                                 \tag{6}
\]
This includes \(i=0,\ b\ge1\), where the halves cancel. It is
strictly decreasing in \(i\) to the order shown, proving (3);
the comparison with \(e_0^0=0\) is direct. Also, for \(k=i\)
or \(k=i-1\ge0\), the ratio at \((k,b)\) exceeds the one at
\((i,b+1)\) by a positive leading difference, since
\[
          2a(i-k+a)-\mathbf1_{s=2}>0 .
\]
When the denominator \(e_0^0\) occurs, use the cross product
directly. These are exactly the unit-shift comparisons at
\(x=0\) after continuous rescaling, because
\[
       x^{b+1}U_{n-i}^{(b)}
           =e_i^{b+1}+x\sum_{h=0}^s e_{i+h}^b/h!.
\]
The shifted pair comparisons follow from (3) at level \(b+1\).
Now fix \(p\) large enough for all strict signs and take \(x>0\)
sufficiently small. All strict inequalities remain valid by
continuity, and the actual starting values are positive. Apply
the interpolation argument to \(D_i^b=e_i^b/x^b\). This proves
the proposition.

The local obstruction differs from earlier
[artificial interlacing windows for ordinary Bell rows](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-6312031295)
and [artificial two-step packets](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-6312541615).
It imposes arbitrarily many genuine recurrence equations and
their mark derivatives, but only tests the order signs pointwise.
In particular it does not rule out arguments using a global
coefficient bound on the tail, a separation estimate on \(x\),
or genuine polynomial order on all earlier rows.

## A second obstruction with positive coefficients and every Pascal control

Keeping only the scalar equations in (2) allows considerably more
control over the global signs. In this version the auxiliary rows
have positive coefficients of the correct degree. For the
[Pascal comparison](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-6310932003)
use the same normalization as for \(V\):
\[
 Z_{r,k}=\sum_{h=0}^k
       \frac{\binom{k}{h}}{\binom{r}{h}\,h!}\,V_{r-h}
          \quad(0\le k\le r).
\]
Thus \(r! Z_{r,k}\) is the usual binomial combination of the
unnormalized rows. Say \(F\triangleleft G\) at a point when
\(F\dot G-\dot F G>0\) there.

**Proposition.** Fix \(j\ge3,\ L\ge j,\ K\ge j\). There is an
integer \(E>0\) such that for every sufficiently large integer \(n\)
one can choose \(V_0,\ldots,V_{n+1}\) as follows, with \(x=n^{-E}\).

* The mark-derivative identity holds in every row and the first
  \(K+1\) polynomials are the ordinary ones. Every coefficient
  through the correct degree \(\lfloor r/j\rfloor\) is positive.
  Equation (2) holds at \(-x\) in rows \(n-L,\ldots,n+1\).
* For every row, \(|V_r(-x)|\le C_r(1,0)\), hence also
  \(|V_r^{(b)}(-x)|\le C_r^{(b)}(1,0)\) for every \(b\), by the
  mark identity. Among all rows strictly before \(n\) no value
  vanishes. For \(j\ge4\) they are all positive. For \(j=3\)
  there is precisely one change of sign.
* At \(-x\), \(V_n=0,\ \dot V_n\ne0\), and
  **\(V_{n+1}\dot V_n>0\)**. Choose a common sign so that
  \(\dot V_n>0\). In the last \(L+1\) input rows all Pascal
  values have that sign, except \(Z_{n,0}=0\). At the same point
  \[
    Z_{r,l}\triangleleft Z_{r,k}\quad(n-L\le r\le n,\ 0\le k<l\le r),
    \qquad Z_{r,k}\triangleleft V_q
        \quad(n-L\le r<q\le n,\ 0\le k\le r).
  \]
  In particular all ordinary old-row comparisons in the retained
  window hold at the test point.

This statement tests the entire finite Pascal row at each retained
index. The extra tests with \(q>r+1\) are pointwise only. The
[unrestricted global comparison](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-6310932003)
already fails for the actual polynomials at \(j=r=3,q=6\).
The construction uses a single large coefficient in
the remote past, with a much smaller neighbor of opposite sign when
\(j=3\).

### Choice of the remote values

Choose a large integer \(M>L+s+j\), depending only on \(j,L\).
Write \(\sigma=1\) for \(s\ge3\), \(\sigma=-1\) for \(s=2\).
We specify \(d_i=\sigma V_{n-i}(-x)\) and recover the polynomials
by
\[
       V(z,t)=\sigma e^{(t+x)B(z)}
                     \sum_{i=-1}^n d_i z^{n-i}\pmod{z^{n+2}}.
\]
Set
\[
 \beta=\frac{2^{-n}}{\lfloor n/2\rfloor!},\qquad
 \delta=\begin{cases}0&s\ge3,\\ n^{-D}&s=2,\end{cases}
 \qquad \gamma=\frac{\delta}{1-\delta},\quad p=M-\gamma .
\]
We choose \(D\) sufficiently large first and \(E\) sufficiently
large afterwards. Set
\[
 \begin{array}{ll}
 d_M=\beta,\quad
 d_{M+1}=-\delta(M+1)\beta\ \text{if }s=2,&
 d_{M+1}=\beta^2\ \text{if }s\ge3,\\
 d_i=\sigma\beta^2\quad(M+2\le i<n-K),&
 d_{n-r}=\sigma C_r(1,-x)\quad(0\le r\le K).
 \end{array}
\]
For \(0\le i<M\) put \(d_i=x\beta w_i\), with \(w_0=0\) and
\[
 \begin{split}
 v_i&=(p-1+\epsilon)_{\underline{i-1}},\qquad
  w_i=u v_i\quad(1\le i\le s),\\
 \epsilon&=\begin{cases}
       1/2,&s\ge3,\\
       -\gamma(1+\gamma)/(2p),&s=2,
       \end{cases}\\
 w_i&=n^{L+i}\quad(s+L<i<M).
 \end{split}
\]
The equations (2) at \(r=n-i,\ 0\le i\le L\) determine
\(u,w_{s+1},\ldots,w_{s+L}\) by a linear system. The equation
at \(r=n+1\) determines \(d_{-1}\).

For use at \(x=0\) after rescaling define
\[
 Q_i=\frac{\mathbf1_{M-i\ge j}}{(M-i)!}
       -\frac{\delta(M+1)\mathbf1_{M+1-i\ge j}}{(M+1-i)!},
\]
with an absent term interpreted as zero. In formulas for the
scaled old derivatives \(\sigma\dot V_{n-i}/\beta\), \(Q_i\)
is exactly the contribution of the displayed large coefficient and
its negative neighbor. For \(i\le L+s\),
\[
 \frac{Q_{i+1}}{Q_i}
       =p-i-\frac{\gamma(1+\gamma)i}{M+1-(1+\gamma)i} .        \tag{7}
\]
In particular \(Q_1/Q_0=p\). Here \(M>L+s+j\) keeps both
indices inside the factorial range.

### The scaled equations

Divide (2) by \(x\beta\). At \(x=0\), omit for a moment the
contributions from coefficients of size \(\beta^2\) and the
actual starting rows. The system becomes triangular:
\[
 \begin{split}
 uT &= Q_1,\qquad T=\sum_{h=1}^s v_h/(h-1)!,\\
 w_{s+i}/a!&=(n-i)w_i-\sum_{h=1}^{s-1}w_{i+h}/(h-1)!+Q_{i+1}
                      \quad(1\le i\le L).
 \end{split}                                                     \tag{8}
\]
In particular \(u>0\). The sign of the scaled forward value is
the sign of
\[
  (n+1)d_{-1}/(x\beta)
     = u B_0-Q_0,\qquad B_0=\sum_{h=1}^{s-1}v_h/h!.
\]
It is positive exactly when \(pB_0>T\). Indeed
\[
       T-pB_0=1+\sum_{h=1}^{s-1}(\epsilon-h)v_h/h! .
\]
For \(s\ge3\) this is negative for large \(M\); for \(s=2\)
it equals \(\epsilon<0\) once \(\delta>0\).

We next verify, in the same scaled system, positivity of the
\(w_i\) for \(1\le i<M\) and
\[
         Q_i w_{i+1}>Q_{i+1}w_i\quad (1\le i<s+L).             \tag{9}
\]
For \(i<s\) use \(v_{i+1}/v_i=p-i+\epsilon\) and (7). At
\(s=2,i=1\), the lower and upper requirements on \(\epsilon\)
are exactly \(-\gamma(1+\gamma)/p<\epsilon<0\).

For the remaining indices it suffices first to put \(\delta=0\)
and verify strict signs when \(n\) is large. For \(b\ge0\) and
\(1\le r\le s\), the computed entries satisfy
\[
 w_{bs+r}=u(a!n)^b\big(f_{b,r}+O(n^{-1})\big),\qquad
 f_{0,r}=v_r,\quad
 f_{b,r}=f_{b-1,r}-\sum_{h=1}^{r-1}
                 (s-1)_{\underline h} f_{b,r-h}.
\]
This is just (8) at the leading power of \(n\). Only indices
at most \(s+L\) are used. We have \(f_{b,1}=1\), and, for \(r\ge2\),
\[
 f_{b,r}=p^{r-1}+
   \left((r-1)\epsilon-\frac{r(r-1)}2-b(s-1)\right)p^{r-2}
                   +O(p^{r-3}).
\]
Thus the entries are positive for large fixed \(M\). At \(r=1\)
the ratio \(f_{b,2}/f_{b,1}=p-1+\epsilon-b(s-1)\) exceeds
\(p-bs-1\) for \(b\ge1\). At \(2\le r<s\) the ratio is
\(p-r+\epsilon+O(1/p)>p-bs-r\) for \(b\ge1\).
Across two consecutive blocks the ratio grows with \(n\).
This proves the remaining strict signs in (9) at \(\delta=0\).
Beyond \(s+L\), \(w_i=n^{L+i}\) gives the same strict comparisons
as long as \(Q_i>0\) at \(\delta=0\). At later indices all
\(Q_i\) vanish in that limit.

### Every Pascal comparison

Let \(0\le i\le L\), \(r=n-i\), \(H=M-i\), and
\[
 b_{k,h}=\binom{k}{h}/\big(\binom{r}{h}h!\big)
 \quad(0\le h\le r).
\]
For \(k<l\) and \(v<h\), the two-by-two minors
\(b_{k,v}b_{l,h}-b_{k,h}b_{l,v}\) are nonnegative, and
strictly positive when \(v\le k,\ h\le l\). This follows from
the binomial ratios, including zero entries beyond the support.

In the temporarily reduced system use \(x=0,\delta=0\).
The oriented value \(\sigma Z_{r,k}\), divided by \(x\beta\)
for \(k<H\) and by \(\beta\) for \(k\ge H\), becomes respectively
\[
       \sum_{h=0}^k b_{k,h} w_{i+h},
        \qquad b_{k,H}.
\]
The oriented derivative divided by \(\beta\) is
\(\sum_{h=0}^k b_{k,h} Q_{i+h}\) in both cases. All these
quantities are positive except the value \(Z_{n,0}=0\).

For \(k<l<H\) expand the desired cross product by the
two-by-two minors. The other factor is
\(Q_{i+v}w_{i+h}-Q_{i+h}w_{i+v}\), nonnegative by (9)
and the zero tail of \(Q\). The pair \(v=0,h=1\) supplies a
strict sign, except possibly at \(s=2,i=1\) where \(v=0,h=2\)
suffices if \(l\ge2\). The only missing comparison uses
the pair of indices \(1,2\) alone. For \(k<H\le l\), rescale
the cross product by \(\beta^2\); only the product of the
derivative at \(k\) and the value at \(l\) remains. For
\(H\le k<l\) the minor with \(v=0,h=H\) gives a strict sign,
since the derivative uses only indices \(v<H\).

For \(Z_{r,k}\triangleleft V_q\) with \(q>r\), compare instead
with \(w_{n-q},Q_{n-q}\). If \(k\ge H\), the same
\(\beta^2\) rescaling suffices. If \(k<H\), the termwise
comparison is (9) and its transitive consequences. The only
remaining equality again uses indices \(1,2\) alone at \(s=2\).

### Restoring the small terms

Here are details of how the successive parameter choices preserve
the strict signs, even as the number of Pascal controls grows.
At \(\delta=x=0\) in the reduced system, every strict inequality
just used has a lower bound \(n^{-C}\) for some fixed \(C\) and
all sufficiently large \(n\). After the displayed rescalings
each side is a rational function of \(n,k,l\) of bounded degree
and fixed rational coefficients. Only finitely many terms
with \(h\le M+1\) occur, and \(0\le k,l\le n\). Clearing the
denominators gives the stated bound, uniformly in these integers.

For \(s=2\) restore \(\delta=n^{-D}\) with \(D\) large. The
change in the reduced expressions is bounded by a fixed power
of \(n\) times \(\delta\), since (8) is triangular with nonzero
\(T\) at \(\delta=0\), and the new value at \(k\ge H\) is
\(b_{k,H}-\delta(M+1)b_{k,H+1}\). Thus all previously strict
signs persist. The two exceptional tests, the forward value and
the comparison of indices \(1,2\), are strictly correct by the
choice of \(\epsilon\) and (7). The same rational denominator
argument gives inverse polynomial margins again, now with \(D\)
fixed.

The omitted coefficients of size \(\beta^2\) and the actual
starting rows contribute \(O(\beta)+O(2^n/(\beta(n-K-M-1)!))\)
in the scaled equations and Pascal formulas at \(x=0\). Indeed
\(b_{k,h}\le1/h!\), and convolving with \(B\) costs at most
\(2^h/h!\). The bound is smaller than every inverse power of
\(n\). Only the Pascal values with \(k\ge H\) can see those
remote coefficients directly, and their scaling is by \(\beta\).
The triangular inverse in (8) costs at most a fixed power of
\(n\). Thus reinstating the omitted terms preserves the signs.

Finally the matrix of the actual scaled system differs from
that in (8) by \(O(x)\) entrywise, and its right side changes
by at most \(x\) times a fixed power of \(n\). This follows by
separating the \(M\) recent terms of the factorial tails, with
the true starting rows of bounded fixed degree. The system has
fixed dimension. Its inverse and the changes of the rescaled
Pascal tests are therefore bounded by a fixed power of \(n\)
and by \(x\) times a fixed power of \(n\), respectively, for
all sufficiently small inverse polynomial \(x\). Choosing
\(x=n^{-E}\) with \(E\) sufficiently large proves the strict
signs for the exact equations. We also obtain
\(|d_i|\le\beta\) outside the starting rows, by increasing \(E\)
if needed.

### Degrees, coefficients, and global magnitude

The actual starting rows have the stated signs and bounds for
small \(x>0\), by their positive coefficients and their first
nonconstant term when present. For every \(r\le n+1\),
\[
 C_r(1,0)\ge
      \frac{2^{-\lfloor r/2\rfloor}}{\lfloor r/2\rfloor!}
\]
by using pairs and at most one singleton. This dominates \(\beta\)
for large \(n\), including \(r=n+1\). The mark identity now
gives the bounds on all derivatives.

It remains to check the signs of the polynomial coefficients
before evaluation. All constant coefficients are positive through
row \(n-M-1\) because the coefficients of
\(\sigma\sum d_i z^{n-i}\) there are positive. In the remaining
rows the total absolute contribution
from possibly negative coefficients is at most
\((M+2)e^{B(1)}\beta\). The initial coefficient of degree zero
is one. Its contribution alone, \([z^r]e^{xB}\), is much
larger than \(\beta\) for \(n-M\le r\le n+1\). To see this,
fix an integer \(J>\max(j,2(E+1))\), take \(b=\lfloor r/J\rfloor\)
blocks of size \(J\) and add the remainder to the last block.
Their contribution is at least
\[
       \frac{x^b}{b!\,((2J)!)^b}
       \ge \exp\left(-\frac{E+1}{J}n\log n-O(n)\right)
       \gg\beta .
\]
Hence \(V(z,0)\) has positive coefficients throughout. Multiplication
by \(e^{tB}\) proves all the required degrees and coefficient signs.
This completes the second construction.

The two constructions impose different tests. The first allows
any fixed number of differentiated equations. The second retains
positive coefficients, full Pascal rows in the tested window and
the global magnitude bound, but imposes only the scalar equations
in that window. A proof using both sets of hypotheses together,
or quantitative information from the intermediate recurrence,
remains possible.
