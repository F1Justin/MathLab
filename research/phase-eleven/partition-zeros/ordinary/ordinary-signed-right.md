# A rightmost-root step for threshold three

Let
\[
 B(z)=\sum_{h\ge3}z^h/h!,\qquad
 C_r(t)=[z^r]\exp(cz+bz^2/2+t B(z)),\qquad c\ge b>0.
\]
Assume the rows through \(n\ge4\) have simple negative roots
and strictly interlace consecutively, with the newer rightmost
root farther right. Write \(-x\) for the rightmost root of \(C_n\).

**Proposition.** If
\[
     \frac cb+\frac{C_{n-2}(-x)}{C_{n-1}(-x)}\ge7,                \tag{1}
\]
then \(C_{n+1}(-x)<0\). Condition (1) holds whenever
\(n\ge49\max(1,b)\). For \(b=1\) the conclusion holds at every
step \(n\ge3\) under the stated prefix assumption, uniformly in
\(c\ge1\), using just the initial comparisons through row 49.

Thus a first failure of strict adjacency at \(b=1,\ c\ge1\)
must involve a root other than the rightmost. This is a step in
an algebraic induction. The earlier
[threshold-three discussion](ordinary-three.md)
records the existing full-row analytic and computational results.

## A discrete quadratic bound

Set \(d_i=C_{n-i}(-x)\) and denote the derivative in the mark by
a dot. Every \(d_i\) with \(1\le i\le n\) is strictly positive:
the chosen root lies to the right of every root in an earlier
nonconstant row and all leading coefficients are positive.
For \(m_h=d_h/h!\), put
\[
 H_0=\sum_{h\ge2}m_h,\qquad H_1=\sum_{h\ge3}h m_h,\qquad
 \alpha=d_2/d_1,\quad R=c/b+\alpha .
\]
Terms beyond the available rows are zero. The insertion equations
at rows \(n,n+1\) give
\[
        x H_1=c d_1+b d_2=b d_1R,\qquad
        (n+1)d_{-1}=b d_1-xH_0 .
\]
It suffices to show \(R H_0-H_1>0\).

The strict older comparison \(C_{n-2}\prec C_{n-1}\) gives
\[
         \alpha\dot d_1-\dot d_2>0.                             \tag{2}
\]
Indeed \(C_{n-2}/C_{n-1}\) is a constant plus simple fractions
with positive residues. Its derivative is strictly negative
away from the poles since \(n-1\ge3\). The same argument applies
when \(C_{n-2}\) is constant. By differentiating the exponential,
\[
       \dot d_1=\sum_{h\ge4} h m_h,\qquad
       \dot d_2=\sum_{h\ge5} h(h-1)m_h.
\]
Take \(q=\lfloor R\rfloor+1\), the first integer **strictly**
larger than \(R\). Subtract \((\alpha\dot d_1-\dot d_2)/q\)
from \(R H_0-H_1\). At \(h\ge5\) the coefficient of \(m_h\) is
\[
     (h-R)(h/q-1)+(c/b-1)h/q\ \ge\ 0 .
\]
The first product is nonnegative because no integer lies
strictly between \(R\) and \(q\). The coefficients at \(h=2,3,4\)
are respectively
\[
    R,\qquad R-3,\qquad R-4-4\alpha/q .
\]
For \(R\ge7\) we have \(q\ge8\) and \(\alpha\le R-1\), so the
last coefficient is at least \((R-7)/2\). All terms have the
required sign. The \(h=2\) term and (2) are strict. This proves
the assertion under (1).

## A bound uniform in the singleton weight

There are no poles of \(C_{n-2}/C_{n-1}\) between \(-x\) and
zero. Its strict decrease, already used in (2), implies
\[
       \alpha>C_{n-2}(0)/C_{n-1}(0)=u_{n-1}.
\]
Write \(v=c/b\ge1,\ D=\max(1,\sqrt b)\). The coefficients at
zero give \(u_0=0\), \(u_k=k/(b(v+u_{k-1}))\). We claim
\[
               D(v+u_{k-1})\ge\sqrt k\qquad(k\ge1).             \tag{3}
\]
The first case follows from \(Dv\ge1\). At \(k\ge2\) the
earlier bounds give \(u_{k-2}\le D\sqrt{k-2}/b\), also true
at \(k=2\). Hence
\[
 D(v+u_{k-1})\ge Dv+\frac{D(k-1)}{bv+D\sqrt{k-2}}
        \ge Dv+\frac{k-1}{Dv+\sqrt{k-2}}
        \ge 1+\frac{k-1}{1+\sqrt{k-2}}\ge\sqrt k .
\]
The penultimate inequality uses that \(y+(k-1)/(y+\sqrt{k-2})\)
is increasing for \(y\ge1\). For the last, increase the denominator
to \(1+\sqrt k\). Taking \(k=n\) proves the claimed range.

## Initial comparisons at \(b=1\)

The [integer checker](ordinary-signed-start.py) uses \(c=b=1\)
and the distinguished-block recurrence for \(r!C_r\). For each
adjacent pair \(A,B\), newer row first, it replaces the pair by
\(B,-\operatorname{rem}(A,B)\) up to positive scaling. Every new
second polynomial must have degree \(\deg B-1\) and positive
leading coefficient until the second entry is constant. Reading
the steps backwards, the new second polynomial has positive ratio
to \(B'\) at every root of \(B\). Thus \(A/B'<0\) there. The
endpoint signs give strict interlacing on the real line. Only
the original rows need the negative-root conclusion, which follows
from positivity of their coefficients. The [integer verification](../verification/ordinary-signed-start.log)
covers the comparisons through row 49.

The [singleton monotonicity lemma](ordinary-new.md)
transfers this finite prefix to \(c\ge1\). At every later step
the bound (3) and the discrete quadratic calculation apply under
the earlier adjacency hypothesis. They leave the signs at all
other root ranks to be proved.
