# A sublinear cutoff range over the whole shape axis

**Theorem.** If \(n\to\infty\), \(d=\lfloor n/j\rfloor\), and
\[
                    d^4\log(d+2)=o(\log j),                           \tag{1}
\]
then for every sufficiently late pair \((n,j)\) all the Gamma rows, simultaneously for every \(0<\kappa\le\infty\), have \(d\) simple negative zeros. The endpoint denotes the ordinary partition row. For example \(j=\lceil n/(\log n)^{1/5}\rceil\) is covered.

We extend the [quantitative hard-rod gaps](quantitative-rod-gaps.md) and their coefficient transfer to the range \(1\le\kappa\le C d^2\), for any fixed \(C\). Put \(B=d+2\) and assume \(d\ge2\). Constants below can depend on \(C\).

The [reciprocal gap estimate](reciprocal-rod-gaps.md) sharpens (1) to \(d^3\log(d+2)=o(\log j)\) using the same moderate-shape coefficient transfer below.

## Moderate shapes

For \(0\le a\le C d^2\), define \(Y_a,x,\lambda_i\) as in the hard-rod gap theorem, with \(d\le x\le d+1\). Its \(k\)-th coefficient for \(k\ge1\) is still at most \(x^k/k!\). The coefficient of \(s^{d-1}\) is at least \(B^{-C d^2}/(d-1)!\), since \(x-d+1\ge1\). Thus all reciprocal roots except possibly the smallest satisfy \(\lambda_{d-1}\ge1/T\), with \(T=B^{2d+C d^2}\). In the intervals used in the repeated mean-value argument one has \(y\ge1+1/8\) and
\[
       w_a(y)\ge 9^{-\max(1,a)}.
\]
This follows from \((y-1)/y\ge1/9\) and \(y+a-1\ge y-1\), using the earlier \(1/9\) lower bound if \(a\le1\).

The derivative bound on the root interval is \(d^2(2T B)^d\le B^{O_C(d^3)}\). Each of at most \(d\) successive mean-value steps amplifies by at most \(2^{d+3}B\,9^{\max(1,Cd^2)}\). Therefore the lower bound in (4) of the hard-rod proof becomes \(B^{-O_C(d^3)}\). The same adjacent-root comparison, including a zero reciprocal root at \(x=d\), gives gaps at least \(B^{-O_C(d^3)}\). The monic reciprocal polynomial consequently has absolute value at least \(B^{-O_C(d^4)}\) at all its consecutive-root midpoints, uniformly in \(x,a\).

## Transfer with a growing singularity order

For \(1\le\kappa\le C d^2\), set \(\rho=\log(1+\kappa)\), \(p=\kappa+k\), and \(m=n-jk\), \(0\le k\le d\). Use \(U_j,H_\kappa,h_\kappa,h\) from the [Gamma coefficient identity](../../phase-nine/ordered/proportional-cutoffs.md). The normalized coefficient there is exactly
\[
 c_k=\frac{h^p}{k!j^{p-1}}\Gamma(p)[w^m]J(w)(1-w)^{-p},
 \qquad J(w)=U_j(\rho w)^k h_\kappa(w)^{-p},\quad
 h_\kappa(w)=\frac{\kappa+1}{\kappa}\frac{1-e^{-\rho(1-w)}}{1-w}.
\]
Here \(h=h_\kappa(1)\le2\rho\), \(\log2\le\rho=O_C(\log B)\), and \(p=O_C(d^2)\).

On the disk \(|w|\le1+\eta\), \(\eta=1/[100(1+\rho)^2]\), the modulus of \(h_\kappa(w)\) is bounded below by \(c/(1+\rho)\) for an absolute \(c>0\). To see this, put \(\xi=\rho(1-w)\). At \(\Re\xi\ge1\) use \(|1-e^{-\xi}|\ge1-e^{-1}\). For \(-1\le\Re\xi\le1\) use
\[
 |1-e^{-\xi}|^2=(1-e^{-\Re\xi})^2+
                    2e^{-\Re\xi}(1-\cos(\Im\xi))
 \ \ge\ c_1\min_{l\in\mathbb Z}|\xi-2\pi i l|^2 .
\]
If zero is the nearest multiple, division by \(|1-w|=|\xi|/\rho\) gives a lower bound \(c_2\rho\), also at the removable point. For each nonzero multiple the disk gives
\[
 |\xi-2\pi i l|\ \ge\
 \frac{4\pi^2}{\sqrt{\rho^2+4\pi^2}+\rho}-\rho\eta
 \ \ge\ \frac{1}{1+\rho}.
\]
Now use \(|1-w|\le3\). These cases cover the disk since \(\Re\xi\ge-\rho\eta>-1\). Consequently, using the analytic real branch and \(|U_j(\rho w)|\le e^{2\rho}\), Cauchy's estimate gives
\[
                     |[w^l]J|\le B^{O_C(d^2)}(1+\eta)^{-l}.           \tag{2}
\]

For \(m\ge1\), the coefficient comparison is
\[
 \left|\Gamma(p)[w^m]J(w)(1-w)^{-p}-m^{p-1}J(1)\right|
          \le B^{O_C(d^2)}m^{p-2}.                                  \tag{3}
\]
Indeed, for integers \(q\ge1\), the gamma-ratio bound in the [phase-nine quantitative proof](../../phase-nine/ordered/proportional-onset.md) gives
\(\big|\Gamma(q+p)/\Gamma(q+1)-q^{p-1}\big|
 \le (1+\lceil p\rceil)^{\lceil p\rceil}q^{p-2}\).
Its constant and \(\Gamma(p)\) are at most \(B^{O_C(d^2)}\). For \(l\le m/2\) take \(q=m-l\). The mean value theorem gives
\(|q^{p-1}-m^{p-1}|\le2p l m^{p-2}\), while \(q^{p-2}\le2m^{p-2}\) since \(p\ge1\). Sum with (2), whose geometric first moment is \(O(\eta^{-2})\). For \(m/2<l<m\), bound the ratio of each difference to \(m^{p-2}\) by \(B^{O_C(d^2)}m\), using \(p\ge1\). The \(l=m\) term with \(\Gamma(p)\) has the same bound, as does each term of the omitted comparison tail \(l>m\). In this range the sum of the geometric factors times \(m\) is \(O(\eta^{-2})\). Since \(\eta^{-2}=O_C((1+\log B)^4)\), this proves (3).

After scaling by \(x^{1-\kappa}h^p/(k!j^{p-1})\), the error from (3) is at most \(B^{O_C(d^2)}/j\). In fact \(h^p\le B^{O_C(d^2)},\ x^{1-\kappa}\le1\). If \(p\ge2\), then \((m/j)^{p-2}\le B^{O_C(d^2)}\). If \(p<2\), then \(k=0\) and \(m/j=x\ge2\). The main term has the extra factor \(U_j(\rho)^k\), whose difference from one is \(O_C(d\log B/j)\) for \(j\gg_C d\log B\) by the positive geometric bound on \(U_j\). The coefficient it multiplies is at most \(x^k/k!\). At \(m=0\) necessarily \(k=d\ge2\), and \(p\ge3\), so \(h^p\Gamma(p)/(k!j^{p-1})\le B^{O_C(d^2)}/j\), with zero continuum coefficient. We have thus proved the uniform error \(B^{O_C(d^2)}/j\) for each coefficient of \(Y_\kappa\). Multiplying by the at most \(d\)-th powers of the reciprocal midpoints, which are at most \(B\), preserves this bound. It is smaller than the strict midpoint margin whenever \(j\ge B^{A_C d^4}\) for some constant \(A_C\).

## Covering all shapes

In a counterexample sequence satisfying (1), bounded degree is excluded by the [all-shapes proportional theorem](all-shapes-proportional.md). We may thus pass to \(d\to\infty\). Shapes through one are covered by the explicit bound \(j\ge B^{32d^3}\). On any remaining subsequence where \(\kappa/d^2\) stays bounded, the moderate-shape result just proved applies. An unbounded ratio has a further subsequence tending to infinity. Then \(n/(j\sqrt{\kappa})\le(d+1)/\sqrt{\kappa}\to0\) and \(j/\sqrt{n\log(2n)}\to\infty\) by (1) and \(n<(d+1)j\). The [negative-binomial concentration theorem](growing-degrees.md) covers this subsequence and the ordinary endpoint. These alternatives exclude every failing sequence.
