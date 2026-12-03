# A real support annulus joining the microscopic and typical Gamma scales

Fix \(j\ge2\), let \(m=j-1\), \(X(w)=\sum_{k=1}^{m}w^k/k!\), \(Y(w)=e^w-1-X(w)\), \(X(\eta)=\kappa\), \(s_\kappa=X'(\eta)e^{-\eta}\). There are constants \(A_j>1\) and \(\kappa_j\) such that for all \(\kappa\ge\kappa_j\), on the whole annulus
\[
                    A_j s_\kappa\le |x|\le \kappa/A_j                  \tag{1}
\]
the [physical large-row Gamma zero law](fixed-cutoff-zero-measure.md) is supported **exactly on the negative real part of the annulus**. At every negative mark there are precisely two simple conjugate least-modulus denominator roots, with a transverse crossing. At every other mark there is one simple least-modulus root. The endpoints in (1) are radial cutoffs for the statement; the negative segment carries positive density locally also at those endpoints.

In particular for \(2\le j\le5\), adding the [finite-shape inner-layer theorem](critical-cutoff-real-layer.md) gives, in the full disk \(|x|\le\kappa/A_j\), just the real segment from \(-\kappa/A_j\) to the true inner fold \(s_\kappa\lambda_c(\eta)\). For \(j\ge6\) this annulus separates the newly proved inner nonreal arcs from marks of order \(\kappa\). All these statements concern the zero law after taking the row limit at each fixed finite shape.

It suffices to prove the classification along arbitrary sequences with \(\kappa\to\infty\), \(R=|x|\), \(R/s_\kappa\to\infty\), \(R/\kappa\to0\). Failure for every constant in (1) would give such a sequence by sending the annular constant and the starting shape to infinity. Let \(b>0\) be the unique solution of \(X(b)+R Y(b)=\kappa\); existence and uniqueness follow from the positive coefficients. Then \(b\to\infty\), since both terms divided by \(\kappa\) tend to zero on a bounded positive interval. Also \(t_0=\eta-b\to\infty\): if it stays bounded, \(\kappa-X(b)\le t_0 X'(\eta)\) and \(Y(b)\sim e^b\) give \(R/s_\kappa\le(1+o(1))t_0e^{t_0}\). Define
\[
 P=\kappa-X(b),\quad q_1=X'(b)/P,\quad q_2=X''(b)/P,\quad
                    D=b^{-1}+q_1^2+q_2 .                               \tag{2}
\]
Here \(q_1\le1/t_0=o(1)\), \(q_2=O_j(q_1/b)\), \(D=o(1)\). For \(m=1\) put \(q_2=0\).

## The inverse map at a positive radial reference

On each fixed disk about \(b\) let
\[
 \Psi(w)=-\log\frac{(\kappa-X(w))/Y(w)}{R}
 =(w-b)-\log\frac{\kappa-X(w)}{P}
     +\log\frac{1-e^{-w}(1+X(w))}{1-e^{-b}(1+X(b))} .                 \tag{3}
\]
Use real logarithms at the center. The expression is analytic there for all sufficiently large parameters, and \(\Psi(w)=(w-b)+o(1)\) uniformly on each such disk, with first derivative \(1+o(1)\). Denote its inverse by \(w=W(z)\), with \(W(0)=b\). Rouché on a disk of any fixed larger radius gives existence and uniqueness for all \(|z|\le T\) for any preassigned finite \(T\), and \(W(z)=b+z+o(1)\) there.

Uniformly on each fixed disk one has
\[
             \Psi''(w)=q_1^2+q_2+o(D),\qquad
             \Psi'(w)=1+o(1).                                          \tag{4}
\]
For the polynomial logarithm the exact second derivative is \(X''(w)/(\kappa-X(w))+(X'(w)/(\kappa-X(w)))^2\). At bounded displacement the denominators have relative error \(O(q_1)\) and each nonzero fixed derivative \(X',X''\) varies by relative \(O_j(1/b)\). The exponential correction and its derivatives are \(O_{j,T}(e^{-b}(1+b)^m)=o(1/b)\). These estimates also cover \(m=1\). Consequently for \(F(z)=\log(W(z)/b)\),
\[
 F''(z)=-\frac1{W(z)^2\Psi'(W(z))^2}
        -\frac{\Psi''(W(z))}{W(z)\Psi'(W(z))^3}
        =-D/b+o(D/b)                                                    \tag{5}
\]
uniformly on \(|z|\le T\). As \(F\) has real Taylor coefficients, \(d\log|W(i t)|/dt=-\int_0^t\Re F''(i v)dv\). The modulus is an even function of \(t\), strictly increasing for \(0<t\le T\) once the parameters are sufficiently large. Taking \(t\in[-\pi,\pi]\) with \(e^{-it}=x/R\) gives an actual denominator root \(W(it)\) of modulus at most \(b+C D\), by integrating (5) twice and \(D/b=o(1)\). This does not yet assume that all minimizers are in these inverse charts.

## Tightness of the imaginary coordinates of all competitors

Every denominator root obeys \(|w|\ge b\), by coefficient positivity and \(\kappa=|X(w)+xY(w)|\le X(|w|)+R Y(|w|)\). Consider any with \(b\le b'=|w|\le b+C D\), writing \(w=b+u+i v\). Let \(\epsilon_b=e^{-b}(1+b)^m\). Since \(b'-b=O(D)\),
\[
 \kappa-X(b')\ge P(1-O(q_1D)),\qquad
 |Y(w)|/Y(b)\le[e^u+O(\epsilon_b)]/(1-O(\epsilon_b)).
\]
The left inequality is positive. The equality \(|\kappa-X(w)|/P=|Y(w)|/Y(b)\), together with \(|\kappa-X(w)|\ge\kappa-X(b')\), gives \(u\ge-O(q_1D+\epsilon_b)\), while \(u\le C D\). Thus \(|u|=O(D)\) and \(v^2/b=O(D)\), the latter from \(b'^2-(b+u)^2\). In particular \(|v|/b\to0\).

At \(B_0=b+u\), the fixed polynomial now gives
\[
 \Re X(B_0+iv)\le X(B_0)-c X''(B_0)v^2,
 \qquad |\Im X(B_0+iv)|\ge c X'(B_0)|v| .
\]
Indeed on this range the ratio of every higher even term to \(X''(B_0)v^2\), or of every higher odd term to \(X'(B_0)|v|\), is \(O_j((v/b)^2)\). The first inequality for the linear polynomial simply has zero quadratic correction. Since \(\kappa-X(B_0)\ge P(1-O(q_1|u|))\), squaring real and imaginary parts gives
\[
  |\kappa-X(w)|^2/P^2\ge1-O(q_1|u|)+c(q_2+q_1^2)v^2.
\]
The bound for \(|Y(w)|/Y(b)\) gives an upper bound \(1+O(|u|+\epsilon_b)\) for this same quantity. Hence \((q_2+q_1^2)v^2=O(D)\). Together with \(v^2/b=O(D)\) and (2), this proves \(v^2=O(1)\). This step controls the case \(\eta-b\ll\sqrt b\), where the elementary modulus estimate on its own would allow an unbounded imaginary displacement.

All competitors with \(|w|\le b+C D\) therefore lie in a fixed disk on which (3) and its inverse are valid. Their possible inverse coordinates are exactly \(i(-\arg x+2\pi k)\) within a bounded interval. By (5) the smallest absolute value of that phase is strictly preferred, except at \(x<0\), where the tied phases are \(\pm\pi\). Both inverse values are simple and conjugate there, and the derivative in angular direction of their log-modulus difference has magnitude \(2(d/dt)\log|W(it)|_{t=\pi}>0\). For nonnegative-radius complex marks off the negative real line, the unique simple minimizer continues locally analytically, so its logarithmic modulus is harmonic. On the negative real part of (1), the transverse equal-modulus crossing gives strictly positive line density by the [two-branch zero-law formula](fixed-cutoff-zero-measure.md). The sequential argument proves the uniform annular statement; if needed apply it first on a slightly larger annulus so its endpoint circles are inside its domain.

## Pointwise density and the change at square-root distance

For any intermediate sequence \(R/s_\kappa\to\infty\), \(R/\kappa\to0\) as above, the density at \(-R\) with respect to logarithmic radius satisfies
\[
 \frac{d\mu_{j,\kappa}}{d\log R}(-R)
 =\frac{j}{\pi}\left.\frac d{dt}\log |W(it)|\right|_{t=\pi}
 =j\left[\frac1{b^2}+\frac1b\left(\frac{X''(b)}{P}
                         +\frac{X'(b)^2}{P^2}\right)\right](1+o(1)).     \tag{6}
\]
Indeed in the conformal coordinate \(\log(x/(-R))\), the jump in the normal derivative of the potential \(-j\log r\) is twice \(j\) times this positive angular derivative. The real direction in that coordinate has length \(d\log R\). Dividing by \(2\pi\) gives the first identity, and (5) gives the second by integration from zero to \(\pi\).

When \(t_0=\eta-b=o(b)\), one has \(P=t_0 X'(b)(1+O_j(t_0/b))\) by integration over \([b,\eta]\). For all \(t_0\) one has \(q_1\le1/t_0\) and \(q_2=O_j(q_1/b)\). Consequently the three regimes of (6) are
\[
 \frac{d\mu_{j,\kappa}}{d\log R}(-R)\sim
 \begin{cases}
    j/(b t_0^2),& t_0/\sqrt b\to0,\\
    j(1+c^{-2})/b^2,& t_0/\sqrt b\to c\in(0,\infty),\\
    j/b^2,& t_0/\sqrt b\to\infty .
 \end{cases}
\]
For instance at \(R=\kappa e^{-L}\), \(L\to\infty\), \(L=o(\eta)\), the identity \(b=L+\log(1-X(b)/\kappa)+o(1)\) first gives \(b\le L+o(1)\), then \(X(b)/\kappa=o(1)\) and \(b=L+o(1)\). The pointwise density is therefore \(j/L^2(1+o(1))\) throughout this range.
