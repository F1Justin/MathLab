# Two covariance sign changes are both sufficient and attained on actual Schubert nodes

Write \(A_t=A_t^{[\lambda]}\) for the normalized Gegenbauer polynomial, \(t\) its degree, and fix a real angle \(0<\theta<\pi/2\). Given \(j=1,\ldots,\lfloor k/2\rfloor\), let
\[
          C_j=A_j(\cos\theta)A_{k-j}(\cos\theta)-A_k(\cos\theta).
\]
Suppose \(s\ge2\) and \(\lambda\) is a positive integer or \(\lambda>s-2\). If
\[
                   (k+\lambda-1)\theta\le j_{\lambda+1/2,s},
\]
where the right side is the \(s\)-th positive Bessel zero of that order, the sequence of balances \(C_j\) changes sign at most \(s-1\) times after zeros are omitted. When all \(s-1\) changes occur its last sign is positive. The same assertion holds if the actual largest raised degree \(k-2\) has fewer than \(s\) angular zeros up to \(\theta\), taking an endpoint zero by continuity as needed.

For the Schubert parameter \(\lambda=3/2,\ s=3\) this implies that the negative entries of the balanced sequence form a single interval after zero entries are deleted. This conclusion is sharp on genuine nodes. In every rank \(n\ge8100\), at the fourth positive Jacobi node from the right, at least \(\lfloor n/3340\rfloor\) different admissible integers \(k<n\) give **exactly two** changes \(+,-,+\).

## Passing from the raised sequence to the balanced sequence

The [covariance expansion](true-second-wave.md) expresses each \(C_j\) as a strictly positive scalar times the row average of \(A_{k-2q-2}^{[\lambda+1]}(\cos\theta)\) under the [raised kernel](raised-covariance-classification.md). The sequence in \(q\) has at most \(s-1\) sign changes and ends positive. Indeed the normalized degree \(m\) raised polynomial is positive at angle zero, all its angular zeros are simple, and consecutive degrees interlace. The count of its zeros before \(\theta\) is nonincreasing as degrees are reduced. Starting with at most \(s-1\) zeros gives the asserted bound including when degrees are reduced by two. The last degree is zero or one. At a zero endpoint take a small generic decrease in \(\theta\); all signs of nonzero entries under discussion persist.

For the Bessel sufficient condition, the regular angular solution satisfies
\[
 -v''+\frac{\lambda(\lambda+1)}{\sin^2 t}\,v
                      =(m+\lambda+1)^2v .
\]
Scale a Dirichlet interval from zero to \(\theta\) onto \((0,1)\). Its potential is strictly larger than \(\lambda(\lambda+1)/u^2\), the regular Bessel potential of order \(\lambda+1/2\). The min-max rule and Sturm oscillation give \((m+\lambda+1)\theta>j_{\lambda+1/2,s}\) at the \(s\)-th positive angular zero of a raised degree \(m\). Apply this to every \(m\le k-2\). [Singular-end comparison at \(s=2\)](balanced-covariance.md)

For clarity the variation assertion follows from minors alone. Group the nonzero inputs into \(b\le s\) consecutive sign blocks. Multiply each column by the input magnitude and sum within each block. First sandwich the kernel by strictly totally positive Gaussian matrices tending to the identity. All minors through the needed order are then strictly positive by Cauchy–Binet and the original positive triangular diagonal. The matrix \(D\) of block sums still has all its minors of order at most \(b\) strictly positive by multilinearity on disjoint ordered column sets. Its output is \(D\) times the vector of alternating signs. On \(b+1\) output rows a strictly alternating sequence is impossible: the column-span relation has coefficients \((-1)^i\det D_{\widehat i}\) with all cofactors positive. On \(b\) rows an alternating sequence with the opposite orientation is also impossible, by the checkerboard signs of the inverse of that \(b\)-row square matrix. This includes \(b=1\) by direct positivity. If either strict sign pattern occurred in the original output, the same strict signs would persist under sufficiently small smoothing. Thus at most \(b-1\) changes occur, with preserved orientation when that bound is attained. For \(s=3\), a negative, positive, negative pattern would require exactly two changes with final sign negative; it is excluded.

## A positive proportion of attained double changes at the fourth node

Set \(g(x)=2J_1(x)/x\). The following seven strict rational bounds follow from the even series through index 40 and its next alternating term:
\[
 g(1)>.8,\quad g(9)>.04,\quad g(3.5)>.05,\quad g(6.5)<-.02,\quad
 g(5)<-.12,\quad .008<g(10)<.009 .
\]
The absolute consecutive-term ratio after index 40 is at most \(100/(4\cdot41\cdot42)<1\), and decreases. [Exact scalar verifier](check_two_covariance_changes.py)

At every fourth node \(n\ge8100\), the [true angular bracket](fourth-node-aggregate.md) gives \(13<n\theta<13.36\), so \(\theta<1/600\). For each integer \(k\) with \(|k\theta-10|\le .002\), select the three increasing balances
\[
     j_1=\lfloor 1/\theta\rfloor,\qquad
     j_2=\lfloor 3.5/\theta\rfloor,\qquad j_3=\lfloor k/2\rfloor .
\]
They lie in the physical half range, and \(k<n\). For each factor \(A_m\) at these balances and at \(k\), compare to \(g\) at the relevant targets in the displayed scalar inequalities. The largest discrepancy in argument \((m+3/2)\theta\) is at most \(.002+2.5\theta\), including the partner degrees \(k-j_i\) and both central degrees for odd \(k\). The [positive finite blow-up formula](positive-bessel-dilations.md) gives \(|A_m-g((m+3/2)\theta)|\le9\theta^2/(32-9\theta^2)\); \(\|g'\|_\infty\le3/8\). The combined error is less than \(1/400\) at every indicated factor. In particular \(.0055<A_k<.0115\). The first product exceeds \((.8-.0025)(.04-.0025)>.0115\); the second is strictly negative; at the central balance both factors are below \(-.1175\) and the product exceeds \(.0115\). Hence \(C_{j_1}>0,\ C_{j_2}<0,\ C_{j_3}>0\).

The [raised zero gap](balanced-covariance.md) gives \(j_{2,3}>67/8+\pi>11\), whereas \((k+1/2)\theta<10.003\). The first part of this theorem therefore excludes any further changes. Finally the closed \(k\)-interval has length \(.004/\theta>n/3340\), proving the stated multiplicity of actual second cuts. The assertion concerns their covariances; the outward sign involves the other terms in the full double-column increment as well.
