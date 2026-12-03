# A small obstruction to the natural bivariate stability route

For the genuine ordered family, introduce total block activity:

\[
 H_{n,j}(u,t)=\sum_{\pi\text{ ordered partition of }[n]}
                 u^{b(\pi)}t^{k_j(\pi)}.
\]

**Proposition.** This bivariate family is already non-stable at \((n,j)=(3,2)\).

The six orders of three singleton blocks contribute \(6u^3\). The three
choices of a two-element block and the two possible block orders contribute
\(6u^2t\). The one three-element block contributes \(ut\). Thus

\[
 H_{3,2}(u,t)=u(6u^2+(6u+1)t).
\]

Take

\[
 u=-\frac16+\frac{i}{12},\qquad
 t=\frac13+\frac i4.
\]

Then \(6u+1=i/2\), \(6u^2=1/8-i/6\), and
\((6u+1)t=-1/8+i/6\). Both arguments have strictly positive imaginary
parts and \(H_{3,2}(u,t)=0\), proving the assertion. At \(u=1\), the
same polynomial reduces to \(6+7t\) and has its one negative real root.

The precise proposed invariant ruled out by this witness is real stability
of the total-block/large-block refinement itself. The univariate ordered
conjecture remains untouched by this obstruction. A successful algebraic
proof through insertion would need another refinement or an invariant
restricted to the positive-activity orbit, rather than stability of this
whole two-variable polynomial.

The witness was derived directly in this session. It is an elementary
obstruction, not a claimed resolution of a catalogue problem or a priority
claim over unpublished observations.
