# Simultaneous variation of cutoff, rank and shape at the finite edge

**Theorem.** In the [finite-edge expansion](unit-edge.md), (1), (2)
and the logarithmic endpoint estimate hold with the constants,
the positive rank fractions and the
lower bounds on \(N=n/j\) independent of every integer \(j\ge2\).
In particular, for fixed derivative order \(d\), arbitrary
\(0\le a\le A_{\max},\ 0\le\lambda\le1,\ 1\le e\le j\), as both \(j\)
and \(N\) tend to infinity,
\[
\begin{aligned}
 \frac{N^2}{\xi_k^2}\left(\frac{b_{n,k}}{b_*}-1\right)&\longrightarrow\tfrac12,\\
 \frac{N^2(b_{n,k+1}-b_{n,k})}{b_*(\xi_{k+1}^2-\xi_k^2)}
                                      &\longrightarrow\tfrac12,\\
 \frac{N^3(b_{n,k}-b_{n+e,k})}{h b_*\xi_k^2}&\longrightarrow1
\end{aligned}
\]
for all \(k=o(N)\), without a comparison between \(j\) and \(N\).
Here \(h=e/j,\ \xi_k\) depends on \(a+d\), and each displayed
error is \(O(j^{-1}+N^{-1}+(k/N)^2)\).

The ordered case \(a=\lambda=1,\ d=0\) has an earlier
[joint inner-edge theorem of ProgramComputer](https://github.com/ProgramComputer/open-math-research/blob/1bbb9d75ce0c8d1917d1b019fa155a6e85e948df/topics/ordered-large-blocks/joint-inner-zeros.md#L3-L23).
It gives the fixed-rank constant \(\pi^2 k^2/2\) in the centered
normalization \(q=j! b\) with divisor \(1+q_*\), and treats
consecutive order and competing complex roots. Since \(q_*\to\infty\),
the first limit here agrees at that point. Its
[logarithmic rescaling](https://github.com/ProgramComputer/open-math-research/blob/1bbb9d75ce0c8d1917d1b019fa155a6e85e948df/topics/ordered-large-blocks/joint-inner-zeros.md#L25-L42)
also yields the same limiting denominator.
Differentiating the earlier
[locally uniform sinc limit](https://github.com/ProgramComputer/open-math-research/blob/1bbb9d75ce0c8d1917d1b019fa155a6e85e948df/topics/ordered-large-blocks/joint-inner-zeros.md#L163-L172)
in the scaled mark and using the zero count as in the
[fixed-cutoff derivative argument](https://github.com/ProgramComputer/open-math-research/blob/1bbb9d75ce0c8d1917d1b019fa155a6e85e948df/topics/ordered-large-blocks/sharp-edge.tex#L177-L189)
also gives the ordered fixed-rank constants at fixed \(d\).
The [analytic phase in that proof](https://github.com/ProgramComputer/open-math-research/blob/1bbb9d75ce0c8d1917d1b019fa155a6e85e948df/topics/ordered-large-blocks/joint-inner-zeros.md#L75-L139)
retains the adjacent-row scale and implicitly permits expansion to higher
orders for the original ordered rows. The
[ordered compact-interval argument](https://github.com/ProgramComputer/open-math-research/blob/1bbb9d75ce0c8d1917d1b019fa155a6e85e948df/topics/ordered-large-blocks/growing-outer-ranks/compact-start.md#L3-L7)
continues the pole count farther. Our assertions concern the
positive real roots in \(b\). For the diagonal unit shapes the
[all-row theorem](unit-theorem.md) already identifies the whole spectrum.

## The common double-zero neighborhood

Only the local geometry and the two outer estimates in the proof of
the finite-edge expansion used fixed \(j\). We verify their uniform
versions for large \(j\). All bounds below allow the indicated
independent shape and scale ranges.

Let \(\rho\) solve \(X(\rho)=1\) and put
\(U(z)=Y(z)/z^j\). The [double-zero identities](gamma-fold.md#the-double-zero)
give
\[
 b_*r^j=\frac rj\left(1+\lambda-
         \frac{(\lambda r)^{j-1}}{(j-1)!}\right),\qquad
 \gamma=\frac{r(1+\lambda)(j-1)}{2j^2}.
\]
We have \(r>\rho\ge\log 2\) and \(r\) bounded above by the maximum
of the cutoff-two radii on \([0,1]\), since the integral in the
double-zero identity increases with \(j\) at fixed radius.
Uniformly on bounded disks \(U=1+O(j^{-1})\), with the same
error after any fixed positive number of differentiations by
Cauchy's formula. Thus
\[
 X(r)-1=b_*Y(r)=\frac{r(1+\lambda)}{j}(1+O(j^{-1})),\qquad
 \frac{c}{b_*}=\tfrac12+O(j^{-1}),\qquad
 L=d-\alpha/3+O(j^{-1}).                                      \tag{1}
\]
Since \(X'\ge1\) on the positive axis, \(r-\rho=O(j^{-1})\).
The identity \(X'(z)=1+\lambda X(z)-(\lambda z)^{j-1}/(j-1)!\)
then gives \(j\log(r/\rho)=1+O(j^{-1})\).

In the local coordinate \(w=j\log(z/r)\), uniformly on compact
sets of \(w,y\in\mathbb C\),
\[
 \frac{D_{b_*+cy}(re^{w/j})}{\gamma}
       =2(e^w-1-w)+y e^w+O(j^{-1}).                            \tag{2}
\]
Indeed \(Y(re^{w/j})/Y(r)=e^w(1+O(j^{-1}))\). Expand \(X\) at \(r\)
using the preceding estimates and the bounded second derivative.
The error in (2) has the same order under any fixed number of
derivatives on smaller compact sets.

For \(y=0\) the only limiting zero in \(\Re w\le0\) is the double
zero at zero. Any other one would satisfy
\(\int_0^1 e^{sw}\,ds=1\), impossible by the equality condition
for the triangle inequality. Zeros of the limiting denominator
with \(\Re w\le1,\ |y|\le1\) lie in a bounded disk by its formula.
The same boundedness holds for the exact denominator in one
principal period. In fact \(|(b_*+cy)Y(re^{w/j})|=O(1/j)\)
throughout this half-strip. The
[renewal factor bound](poles.md#scaled-denominator) gives
\[
 \left|\frac{1-X(\rho z)}{1-z}\right|\ge\tfrac14
     \qquad(|z|\le1.01)
\]
for large \(j\). Apply it at \(z=(r/\rho)e^{w/j}\) to any zero.
Then \(|1-z|=O(1/j)\), whence \(|w|=O(1)\) in the stated period.

Choose a small circle about zero and then a positive abscissa
separating the limiting double zero at \(y=0\) from all other
zeros. Compact convergence and Rouché's theorem leave just two
zeros, counted with multiplicity, to its left for all large \(j\)
and all sufficiently small complex \(y\). Their neighborhood
admits the coordinate construction of (3) in the finite-edge proof
with uniform radii. Indeed the normalized inverse mark is
\(-w^2(1+O(w))\) with a common analytic bound on a fixed disk by
(2). The square root and both inverse maps have derivative 1 at
zero and derivatives within \(1/2\) of 1 on smaller fixed disks,
so they are injective there and their images contain common disks.
Division by \(v^2+\tau^2\) on a fixed surrounding circle shows that
\(H\) and its reciprocal have the required uniform bounds through
coalescence. The bounds for \(C\) follow from the formula for \(U\).
Thus a common small \(\eta>0\) can be used for the line
\(\Re v=\eta\) in (4) of the finite-edge proof, decreasing the
allowed radius of \(\tau\) once more so both roots stay strictly
to its left. On bounded portions of this line \(|f|\) is bounded
away from zero by the same compactness argument.

## Outer estimates with the mark derivative

We use the [outer vertical estimate](gamma-poles.md#uniform-bound-on-the-outer-vertical-pieces)
for the logarithmically differentiated integrand. We record the
changes needed for complex \(\tau\) and the extra numerator \(C\).
In the notation of the finite-edge proof, on \(v=\eta+i t\)
put \(w_0=j\log(r/\rho)+u(\tau)+v\). The
[scaled denominator](poles.md#scaled-denominator) gives
\[
 f=F+e^{it}R,\qquad
 F=\frac{1-X(\rho e^{w_0/j})}{\gamma},\qquad
 R=\frac{b(\tau)\sigma^j e^\eta}{\gamma}U(\sigma e^{v/j}).
\]
For \(T_0\le|t|\le\pi j\), with \(T_0\) sufficiently large,
\[
 |F|\asymp|t|,\qquad F'=O(1),\qquad F''=O(1/j),\qquad
 R=O(1),\qquad R'=O(1/j),\quad R''=O(j^{-2}),
\]
where primes here denote \(t\)-derivatives. More precisely
\(F=w_0 K_0\), with \(K_0,1/K_0=O(1)\) and
\(K_0'=O(1/j)\). This follows by factoring \(1-X(\rho z)\)
at 1 as above and using \((e^s-1)/s\) at \(s=w_0/j\) in a
small fixed neighborhood of \(i[-\pi,\pi]\). The latter factor
has no zero there. These bounds allow the bounded complex shift
\(u(\tau)\) and complex \(b(\tau)\) in the entire neighborhood.
Similarly \(C=e^{idt}C_0(t)\) and \(C_v=e^{idt}C_1(t)\), where
both amplitudes are \(O(1)\) with derivatives \(O(1/j)\).

For the integral difference divided by \(h>0\), insert
\[
 \frac{e^{-hv}-1}{h}=-v\int_0^1e^{-shv}\,ds .
\]
The basic integral uses 1 instead. Thus it suffices to allow a
factor \(V=1\) or \(v\) with a frequency \(N+sh\).
In \(-C f_v f^{-1-\alpha}\) the argument of the cited estimate
applies unchanged after shifting the frequencies by \(d\) and
multiplying the amplitudes by \(C_0\). Indeed \(|R/F|\le1/2\)
on these tails, \(V/F\) is bounded with derivative
\(O(t^{-2}+j^{-1})\) by the formula for \(K_0\), and the variation
of \(F^{-\alpha}\) costs at most
\(C\int_{T_0}^\infty\alpha t^{-1-\alpha}dt=O(1)\), including
the constant case \(\alpha=0\). Choose the logarithm of \(F\)
on each tail consistent with that of \(f\) as in the cited estimate.
Complex parameters pose no change in the modulus of real powers.

The remaining term \(C_v f^{-\alpha}/\alpha\) occurs only when
\(d\ge1\), hence \(\alpha\ge1\). After multiplication by \(V\)
it is
\[
 \frac{e^{idt}C_1}{\alpha}\,\frac{V}{F}F^{1-\alpha}
 \left(1-\alpha e^{it}R/F+O(t^{-2})\right).
\]
The new power \(F^{1-\alpha}\) has bounded supremum and total
variation by the preceding argument with \(\alpha-1\). The last
error is absolutely integrable. All other amplitudes are uniformly
bounded in supremum and variation, and the frequencies in the two
terms of the differentiated integrand are at least \(N-d-2\).
One integration by parts bounds their integrals uniformly.
The bounded portions of the line obey the same bounds immediately.
Restoring \(e^{-N\eta}\) gives the two required errors
\(O(e^{-N\eta})\) and \(O(h e^{-N\eta})\). In particular no
factor depending on the period length \(2\pi j\) remains.

All hypotheses of the finite-edge proof are now uniform above
an absolute cutoff. For the finitely many smaller cutoffs take
the weakest constants in the fixed-cutoff proof. Substituting (1)
of this note into (1) of the finite-edge expansion gives the
three limits claimed above. \(\square\)
