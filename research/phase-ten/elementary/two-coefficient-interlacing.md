# The exact two-coefficient interlacing region above a sampled pencil

Put \(s=1-t,\ A=P_{m+3,4},B=P_{m,4},C=P_{m-3,4}\), \(F=B-dsC\). Take a strength \(d>0\) at which \(F\) has only simple negative roots and \(AC<0\) at all of them. This includes the [whole interval \(0<d\le m^2/50000\) for \(m\ge2003\)](quadratic-strength.md) and the certified finite rows at their stated strengths. For \(u,v>0\), consider the real polynomial
\[
          U_{u,v}=A-u s B+v s^2 C,\qquad
          k(d)=\min_{F(z)=0}\frac{-A(z)}{(1-z)^2C(z)}>0.               \tag{1}
\]
Then \(U_{u,v}\) has one simple real root in each gap of \(F\) and one in each outside interval if and only if
\[
                              v-ud<k(d).                                \tag{2}
\]
Throughout this region the last \(U\)-root is below 1. All \(U\)-roots are negative if and only if
\[
                           A(0)-u B(0)+v C(0)>0.                         \tag{3}
\]
In particular the entire cone \(0<v\le ud,\ u>0\) shares the same strict interlacer \(F\). Along every line \(v-ud=\xi<k(d)\) in the positive quadrant, all \(U\)-roots increase strictly with \(u\). At \(v-ud=k(d)\) at least one root coincides with a root of \(F\).

To prove the equivalence, note that \(\deg F=\deg C+1\) and \(\deg U=\deg F+1\). Indeed \(\deg B\le\deg C+1,\ \deg A\le\deg C+2\), and the top-degree contributions of \(A,-usB,vs^2C\) all have positive sign, with the last term attaining the degree. On a root \(z\) of \(F\), \(F'(z)/C(z)>0\) by ordinary interlacing and the strictly increasing function \(B/(sC)\). Thus
\[
 U_{u,v}(z)F'(z)<0
  \ \Longleftrightarrow\
 U_{u,v}(z)C(z)=A(z)C(z)+(v-ud)s(z)^2 C(z)^2<0 .
\]
The positive-leading-coefficient sign test on all \(F\)-roots is necessary and sufficient for the asserted strict interlacing. The largest \(F\)-root has \(U<0\) while \(U(1)=A(1)>0\), placing the last \(U\)-root below 1, and every other root is left of a negative \(F\)-root. This proves (2), the endpoint coincidence and (3).

On a fixed line \(v-ud=\xi\) the pencil becomes \(U_{u,v}=A+\xi s^2 C-u sF\). The rational function \((A+\xi s^2 C)/(sF)\) has constant polynomial part. At each \(F\)-root its residue is negative by (2), and at 1 its residue is \(-A(1)/F(1)<0\). Its derivative is strictly positive on every real pole interval. The simple roots at level \(u\) therefore move strictly to the right with \(u\).

The actual tag weights \(u=c,\ v=cd/2\) of the two-block expansion lie inside the cone. Conditions (1)–(3) also apply when the two coefficients are independently varied. For a fixed \(\xi\) each gap thus has an ordered one-parameter family of attainable roots. For arbitrary positive convex mixtures of coefficient pairs in (2) and (3), the same \(F\) still strictly interlaces the resulting negative-rooted polynomial, by linearity of both inequalities.

## A strictly monotone envelope at every row

For this statement take **any \(n=m+3\ge7\)**. Only the established ordinary interlacings \(C\prec B\prec A\) are needed. For each \(d>0\) let \(z_i(d)\) be all real roots of \(F\), in increasing order, and set
\[
  h(t)=\frac{A(t)}{(1-t)B(t)},\qquad
  \Phi(d)=\max_i h(z_i(d)).
\]
The positive-level description of \(B/(sC)\) works for all \(d>0\). Every \(z_i\) lies below 1 and increases strictly with \(d\); it cannot meet a \(B\)-root because \(F\ne0\) there. The poles of \(h\) at \(B\)-roots and at 1 all have strictly negative residues, and the polynomial part is constant. Thus \(h'>0\) on every pole interval. Each function \(d\mapsto h(z_i(d))\) is continuous and strictly increasing. So is their finite maximum.

As \(d\downarrow0\), each branch starting at a \(B\)-root approaches that pole from the right, hence \(h(z_i(d))\to-\infty\). If an additional branch starts at \(-\infty\), then \(\deg A=\deg B+1\) and its limit is \(-\operatorname{lc}(A)/\operatorname{lc}(B)<0\). Thus the left limit of \(\Phi\) is strictly negative in the extended sense. As \(d\to\infty\), the last branch tends to \(1\) from below and all other branches tend to \(C\)-roots, where \(h\) is finite. Since \(s(z_{\rm last})=B(z_{\rm last})/[d C(z_{\rm last})]\), this also gives
\[
                 \frac{\Phi(d)}d\longrightarrow
                    \frac{A(1)C(1)}{B(1)^2}>0.                         \tag{4}
\]
In particular \(\Phi\) crosses every nonnegative level exactly once.

At a pencil root \(AC/B^2=h/d\). Thus \(AC<0\) at all anchors if and only if \(\Phi(d)<0\). For a fixed \(c>0\) the required sampled inequalities \(AC<[c/(2d)]B^2\) at all anchors hold if and only if \(\Phi(d)<c/2\). Consequently each fixed row and each real \(c\ge0\) has a unique transition \(d(c)>0\) specified by \(\Phi(d(c))=c/2\). The strict test holds exactly on \(0<d<d(c)\). Its first equality is attained, and for every \(d>d(c)\) at least one anchor violates the weak inequality. This comparison concerns all real anchors; all are negative precisely up to the separately explicit boundary \(d<B(0)/C(0)\), since the last increasing branch then lies to the left of zero. In particular the strong first contact at \(d(0)\) occurs while all roots remain negative: the last branch crosses the largest negative \(A\)-root before it reaches zero.

The map \(c\mapsto d(c)\) is continuous and strictly increasing, with \(d(c)\sim c B(1)^2/[2A(1)C(1)]\) as \(c\to\infty\) at a fixed row by (4). An exact finite formula for it is
\[
 d(c)=\min\left\{\frac{B(y)}{(1-y)C(y)}>0:
          A(y)-\tfrac c2(1-y)B(y)=0,\quad y<1,\quad C(y)\ne0\right\}.  \tag{5}
\]
Indeed each term gives a crossing of level \(c/2\) on one of the positive-level branches, and the strictly increasing maximum reaches that level at the earliest such crossing. In particular \(k(d)/d=-\Phi(d)\) wherever (1) is used. The upper boundary of the two-coefficient region in the normalized coordinate \(v/d-u\) decreases strictly with increasing \(d\). This monotonicity describes restoration and failure for the sampled pencil at a fixed row; it makes no comparison between different row indices.
