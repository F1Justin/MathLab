# Two penultimate-height columns with arbitrarily many full-height columns

**Theorem.** At every rank \(n\), a board with at most two columns of height \(n-2\) and arbitrarily many columns of height \(n-1\) has \(n\) simple negative \(Z\)-zeros. Give each set of selected columns an arbitrary finite nonnegative weight shared by its placements, with weight one for the empty set. The result includes independent column weights.

More generally, there is no bound on either number of columns when the nonzero selections that consist entirely of columns of height \(n-2\) have size in \(\{1,2,n-2\}\). For each such feasible selection the gamma contribution divided by \(y\) strictly interlaces the empty-board gamma polynomial.

Write \(E_n(y)\) for the empty-board gamma polynomial and \(S_{n,m}(y)\) for the stripped contribution of a specified set of \(m\) columns of height \(n-2\). A selected set including a full-height column is counted as full-height throughout. In fact only the last of its ordered time marks can be \(n-1\), and the last selected column has height \(n-1\). The signs of these contributions follow from the [full-height theorem](full-height-gamma-interlacing.md). The single shortened column is the [single-column theorem](https://hexagonmath.org/pdf/2612.00305v1#page=1). We treat the two remaining selection sizes.

## Two shortened columns

Put \(N=n-2\), \(J=N-1\) and \(D_N(y)=\sum_q\binom{N-q}{q}y^q/(N-q)\) for \(N\ge2\). For a polynomial \(P\) in the Laguerre variable \(\xi\), let \(\mathcal T_N P\) multiply the coefficient of \(y^q\) in \(P(-y)\) by \(q![y^q]D_N\). Write \(L_j^{(a)}\) for the generalized Laguerre polynomial, taken as zero for \(j<0\). The [penultimate reduction](penultimate-selected-column-gamma-roots.md) at \(m=2\) gives
\[
 S_{n,2}=\frac N2\mathcal T_N
 \left[J L_J^{(3)}-2 L_{J-1}^{(4)}
      +\frac4N\left(J L_{J-1}^{(3)}-2 L_{J-2}^{(4)}\right)\right].
 \tag{1}
\]
Indeed \(\mathcal L_1=\mathcal L_3+2\partial_\xi\), and the Laguerre derivative raises the parameter by one and lowers the degree by one.

Let \(A_\ell^{(a)}(x)=P_\ell^{(a,a)}(x)/P_\ell^{(a,a)}(1)\), \(A_\ell=A_\ell^{(1)}\) and \(y=(x^2-1)/(4x^2)\). Put
\[
 X=x^2,\qquad f=A_N^{(3)},\qquad
 B=(N+7)f+x f',\qquad
 S_j^*=N-2-2j+NX+x(1-X)\partial_x.
\]
Here \(S_j^*\) is twice the conjugated operator \(N-1-j-y\partial_y\) under \(g(y)\mapsto x^N g((x^2-1)/(4x^2))\). Also \(A_N^{(4)}=8B/[(N+7)(N+8)]\) by the Gegenbauer raising identity. [Jacobi and Gegenbauer contiguous identities](https://dlmf.nist.gov/18.9)

For the transfer in (1), \(x^N\mathcal T_N L_J^{(3)}=(N+1)(N+2) f/6\). This follows by comparing the coefficient \((N+2)!/[(N-2q)!q!(q+3)!]\) with the symmetric beta moment formula with parameter \(3\). Taking one step from \(L_J^{(3)}\) to \(L_{J-1}^{(3)}\) multiplies the transferred coefficient by \((N-1-q)/(N+2)\). Taking the step from \(L_J^{(3)}\) to \(L_{J-1}^{(4)}\) instead multiplies it by \((N-1-q)/(q+4)\). The factor \(4/(q+4)\) corresponds to replacing \(A_N^{(3)}\) by \(A_N^{(4)}\). The final step from \(L_{J-1}^{(4)}\) to \(L_{J-2}^{(4)}\) multiplies the coefficient by \((N-2-q)/(N+2)\). Thus, with \(D=(N+7)(N+8)\), the normalized value at any positive node \(A_n(x)=0\) is
\[
 \frac{S_{n,2}(y)}{(N/2)\mathcal T_N L_J^{(3)}(y)}
  =J+\frac{2J}{N(N+2)}\frac{S_0^* f}{f}
       -\frac{2}{D}\frac{S_0^*B}{f}
       -\frac{4}{N(N+2)D}\frac{S_1^* S_0^* B}{f}.
 \tag{2}
\]

Because \(f\) is a positive scalar times \(A_n''\), the Jacobi equation gives
\[
 (1-X) A_n''=4x A_n',\qquad
 \frac{x f'}{f}=\frac{6X}{1-X}-\frac{(N+1)(N+6)}4
 \quad\text{at } A_n(x)=0.
\]
The first equality gives \(f(x)\ne0\) and its outward sign. To compute the numerator of (2), represent each polynomial as \(a(X)f+b(X)xf'\). Set \(s_j=N-2-2j+NX\). The equation of \(f\) transforms this pair under \(S_j^*\) to
\[
 \left(s_j a+2X(1-X)a'- XN(N+7)b,\quad
       (s_j+1+7X)b+(1-X)a+2X(1-X)b'\right),
 \tag{3}
\]
where the primes on \(a,b\) denote \(X\)-derivatives. At the node the pair, divided by \(f\) and multiplied by \(4(1-X)\), becomes \(4(1-X)a+[24X-(N+1)(N+6)(1-X)]b\). Equations (2) and (3) give the ratio \(P(N,X)/[4(1-X)N(N+2)D]\), with coefficients of \(P\) in \(N\) in ascending order as follows.

| Power of \(X\) | Coefficients |
|---|---|
| \(0\) | \(-96,-1124,-34,302,82,6\) |
| \(1\) | \(1152,4120,1804,156,-28,-4\) |
| \(2\) | \(-3360,-5492,-2634,-554,-54,-2\) |

This quadratic is strictly concave in \(X\) for \(N\ge2\). Put \(L=(N+2)(N+5)\). Both endpoint values on \(0\le X\le1-13/L\) are positive. The coefficients of \(P(N,0)\) in \(N-2\) are \(1440,5468,4226,1198,142,6\). The coefficients of \(L^2 P(N,1-13/L)\) in \(N-2\) are \(1582560,2877932,1836138,558942,91814,8366,400,8\). Concavity proves positivity on the whole interval.

For rank \(n\ge9\), every positive node is in this interval. In the [same-index Sturm comparison](../../../phase-nine/schubert/sturm-transfer.md#same-index-spectral-comparison), \(x=\cos\theta\) and \(M\theta\ge j_{1,1}\) with \(M=n+3/2\). The first positive zero \(j_{1,1}\) of \(J_1\) exceeds \(\sqrt{14}\). In fact the alternating series of \(2J_1(2\sqrt z)/(2\sqrt z)\) on \(0\le z\le7/2\) has lower bound \(\sum_{j=0}^{5}(-z)^j/(j!(j+1)!)\). Its derivative is bounded above by \(-1/2+z/6-23z^2/1440<0\), and its value at \(7/2\) is \(52853/2764800>0\). Therefore
\[
 1-X\ge \sin^2(\sqrt{14}/M)>
 \frac{14}{M^2}\left(1-\frac{14}{3M^2}\right)>
 \frac{13}{M^2-9/4}=\frac{13}{L}.
\]
For the last step \(M^2\ge(21/2)^2>97\) suffices after clearing denominators. At the feasible ranks \(4\le n\le8\) the outward signs are included in the [finite-height two-column theorem](../../short-height-interlacing/schubert/double-through-86.md), whose mixed-coefficient check is at the actual positive Jacobi nodes. This proves the required signs for the size-two shortened selection at every rank.

## Maximum occupancy and the weighted board

For \(m=N\) every time \(1,\ldots,n-2\) must be positive. The first return then either uses the final step or leaves a final horizontal step. Removing the outer up and down steps gives \(S_{n,N}=E_N+E_{N-1}\). When \(N\ge2\), the Jacobi recurrence at \(A_{N+2}(x)=0\) gives
\[
 \frac{x^N S_{n,N}(y)}{xA_{N+1}(x)}
   =\frac{N^2+N-3+(2N+3)(2N+5)X}{N(N+1)}>0 .
\]
The denominator \(xA_{N+1}(x)\) has the sign of \(A_{N+2}'(x)\) there. The rank-three case is a positive stripped constant.

At a zero \(y_j\) of \(E_n\) all feasible stripped terms considered here have the sign of \(E_n'(y_j)\). Their common degree is \(\lfloor n/2\rfloor-1\), so this is strict interlacing. Indeed the signs give one zero in every successive gap of \(E_n\), exhausting that degree. A nonzero nonnegative mixture \(S\) preserves the same signs. Then \(E_n+yS\) has opposite signs at successive \(y_j\), takes a negative value at the largest \(y_j\) and has value one at zero. The alternating signs give \(\lfloor n/2\rfloor\) simple negative roots. With all nonempty weights zero, \(E_n\) already has simple negative roots. Substitution \(y=t/(1+t)^2\) gives the asserted \(Z\)-zeros, with the additional simple zero \(-1\) at odd rank. ∎
