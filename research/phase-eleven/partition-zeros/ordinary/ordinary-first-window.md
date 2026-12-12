# Locating the first failure at a growing cutoff

Fix the ordinary row weight \(c=1\). Let \(N_{\rm nr}(j)\) be the
first row with a nonreal zero, and \(N_{\rm win}(j)\) the first
upper endpoint of a prefix failing simplicity or a strict directed
comparison at a distance through \(j\). Take \(+\infty\) if there
is no such index. If \(N_{\rm win}\) is finite then \(N_{\rm win}<N_{\rm nr}\).
Indeed the [Pascal reduction](ordinary-new.md) guarantees the
next row's simplicity and real-rootedness as long as all previous
adjacent comparisons hold. Thus the first failure involves the
new adjacent comparison, even though the individual row is good.

Write \(r=W(N)\), and set
\[
 H_N=\frac{j}{\sqrt r}-\frac r2+\frac38\log r,\qquad
 \tau_N=\sqrt r(\{j/r\}-1/2)+\frac14\log r .
\]
Use the function
\[
 h(t)=\frac12+\frac{\pi^2}{6}-
 \min_{c\in\mathbb R}\left\{\frac34c+\frac12 e^{-c}
               +(t+c/2-1/2)^2\right\}.
\]
This is the [single-row boundary](../../row-cones-and-runner-thresholds/threshold/upper-envelope-next-constant.md).
The new question is whether an earlier row or an earlier pair
has already failed.

**Theorem.** Along \(N\to\infty\) with \(H_N\to H\) finite the following hold.

* If \(\tau_N\to t\in\mathbb R\) and \(H>h(t)\), then eventually
  \(N<N_{\rm win}(j)\). If \(H<h(t)\), then eventually
  \(N\ge N_{\rm nr}(j)\).
* If \(|\tau_N|\to\infty\), then eventually \(N<N_{\rm win}(j)\).

In the success cases the full prefix assertion also holds at
every singleton weight at least one. If \(\tau_N\to t\in\mathbb R\), put
\[
 D=\frac{\pi^2}{6}+\frac5{16}+\frac32t-H .
\]
If \(D>0\), put \(w=\sqrt{1+4D}-1\). Then
\[
 \frac{N_{\rm win}(j)}{N},\quad\frac{N_{\rm nr}(j)}{N}
    \longrightarrow \frac{\exp(2t+1/2-w)}{w}.                    \tag{1}
\]
For finite \(t\) with \(D\le0\), both ratios tend to infinity. In particular equality
\(H=h(t)\) locates the first failure to relative error \(o(1)\);
it need not decide the given row.

## Transporting the boundary

For \(u\) in a fixed compact interval and \(W(v)=r-u\),
\[
 H_v=H_N+\tfrac34u+o(1),\qquad
 \tau_v=\tau_N+\tfrac12u+o(1)                                   \tag{2}
\]
when \(\tau_N\) is bounded. These follow by expanding the powers
of \(r-u\), with the fractional part staying inside one branch.
If \(|\tau_N|\to\infty\), then \(|\tau_v|\to\infty\) uniformly,
since a bounded subsequence would allow (2) in reverse.

With \(w_u>0\) determined by
\(w_u+\log w_u=2t+u+1/2\), substitution gives
\[
 h(t+u/2)-\tfrac34u
  = \frac{\pi^2}{6}+\frac5{16}+\frac32t
                          -\frac{w_u}{2}-\frac{w_u^2}{4}.          \tag{3}
\]
Indeed the objective is strictly convex and coercive. Its minimizer
is \(c=-\log w_u\), by the derivative equation. The right side
decreases strictly on the whole real line.

Suppose that a sequence of prefixes fails in a proposed success
case. At weight one it suffices to test adjacency, by the
[Pascal reduction](ordinary-new.md). Take a failing adjacent pair
with lower index \(v\ge j\), so \(v\to\infty\). It is enough
to treat \(u=r-W(v)=O(1)\). Indeed for any fixed \(H_0>H_*\),
the increasing threshold \(J_{H_0}\) of the
[critical window theorem](ordinary-critical-window.md) satisfies
\[
 J_{H_0}(r)-J_{H_0}(W(v+1))\gtrsim
      \sqrt r\,\min(u,r/2)
\]
if \(u\to\infty\), by integration over the portion above \(r/2\).
Since \(j-J_{H_0}(r)=O(\sqrt r)\), its prefix theorem then rules
out the offending pair. For bounded \(u\), pass to a limit. By
(2) and (3) the strict local condition (19) of the same theorem
persists, or the phase escapes while the height stays bounded.
Both give adjacent strict interlacing, a contradiction. The
Pascal reduction also extends this successful prefix to all
singleton weights at least one. The implication for \(H<h(t)\)
is the cited single-row nonreal theorem.

For each fixed real \(u\) consider
\(v=\lfloor(r-u)e^{r-u}\rfloor\), so \(v/N\to e^{-u}\) and
\(W(v)=r-u+o(1)\). Apply the prefix test just proved to \(v\).
If \(D>0\), the right side of (3) crosses \(H\) at
\(u_*=w+\log w-2t-1/2\). For every fixed \(\epsilon>0\),
\(u_*+\epsilon\) gives a successful prefix and
\(u_*-\epsilon\) a nonreal last row. This squeezes both indices
as in (1). For finite \(t\) with \(D\le0\), every fixed \(u\) gives a successful
prefix. Letting \(u\) tend to minus infinity proves the claim.
The same argument for escaping phase gives both ratios tending
to infinity whenever \(|\tau_N|\to\infty\) and \(H_N\) is
bounded, by taking subsequences with a limiting \(H\).

All pairs \(H,t\) in this statement are attainable. For half-integers
\(q\to\infty\) solve
\[
              r/2-q\sqrt r-\tfrac18\log r=t-H
\]
near \(4q^2\). The derivative is asymptotic to \(1/4\) throughout
a neighborhood of width \(O(\log q)\), and an interval of that
size with a sufficiently large constant brackets the value.
Round \(r e^r\) and \(\sqrt r(r/2-\tfrac38\log r+H)\) to the
nearest integers. These roundings change the target parameters
by \(o(1)\), since the unrounded phase tends to a half-integer.

## Leading order away from the upper envelope

If \(j/r^{3/2}\to b\in(0,1/2)\), then every sufficiently late
prefix contains a nonreal row. Take the least half-integer
\(q>j/r\), put \(r'=j/q=r-O(\sqrt r)\), and take
\(v=\lfloor r'e^{r'}\rfloor\le N\). The limiting phase there is
\(1/2\), so the
[angular competition theorem](../../quartic-colouring/threshold/critical-phase.md)
applies. In particular the prefix may already have failed when
the last window strictly interlaces. Such sequences exist by
taking \(j\) to be the nearest integer to
\(r\lfloor b\sqrt r\rfloor\), with limiting phase zero.

Together with the upper envelope this recovers the leading order
for the first nonreal row from [Corollary 7 of the growing-threshold paper](../../../../papers/editions/growing-blocks/growing-blocks.tex)
and gives the same order for the first failure of a strict window.
\[
 W(N_{\rm win}(j))\sim W(N_{\rm nr}(j))\sim (2j)^{2/3}
                       \quad(j\to\infty).
\]
Indeed choose row numbers with Lambert coordinates
\((1\pm\epsilon)(2j)^{2/3}+o(1)\) and let \(\epsilon\downarrow0\).
The leading order also covers prefixes with
\(j\to\infty\) and \(\limsup j/W(N)^{3/2}<1/2\), since
\(W(N_{\rm nr})<W(N)\) eventually. It does not control the ratio of the original row
numbers. Formula (1) gives that stronger precision in the specified
two-parameter regime. \(\square\)
