# The two extreme Schubert zeros and a Bessel limit for shallow boards

Let \(M_\lambda\) be the Schubert matroid of a positive partition \(\lambda\) with \(n\) rows, in the [Motzkin–rook convention](https://www.symmetricfunctions.com/schubertMatroidZ.htm). Its Ferrers board has row lengths \(\lambda_{j+1}-1\) for \(1\le j<n\). The following statements use that model.

* There exists an absolute \(N\) such that at every rank \(n\ge N\), for **every** such partition, the zeros of \(Z_{M_\lambda}\) of smallest and largest complex modulus are each unique, simple, and strictly negative. They are reciprocals. Board widths and heights are unrestricted.
* If the number \(h\) of nonempty board rows satisfies \(h=o(n)\), the same holds for any fixed number of ranks at **both** extremes, with strict ordering by modulus. A Bessel function and its derivative determine their locations below. In this assertion arbitrary nonnegative weights are allowed on individual rook placements, with the empty placement of weight one.
* On any sequence of weighted boards with \(\gamma_1/n^2\to\infty\), the smallest zero has value \(t_{\min}=-(1+o(1))/\gamma_1\). Its reciprocal is the largest. There are no further zeros with \(|t|=o(n^{-2})\).

Here \(\Gamma(u)=\sum\gamma_k u^k\) and \(Z(t)=(1+t)^n\Gamma(t/(1+t)^2)\). Zero parts of the shape, when present, independently introduce factors \(1+t\). The first assertion measures rank by the positive parts.

## Two counts of noncrossing matchings

In Alexandersson's formula, \(\gamma_k\) counts noncrossing partial matchings of \(k\) arcs on \([n]\), each with the total weight of the rook placements whose row times it covers. An arc \((a,b)\) covers \(a\le i<b\). On any specified \(2k\) endpoints there are \(C_k=(2k)!/(k!(k+1)!)\) noncrossing perfect matchings.

Fixing the extreme endpoints of a nonempty matching replaces all its arcs by one arc that covers every previously covered row. There are at most \(C_k\binom{n-2}{2k-2}\) choices for the original matching at these endpoints. Nonnegative weights therefore give
\[
       \gamma_k\le \gamma_1 C_k\binom{n-2}{2k-2},\qquad k\ge1 .
\]
Write \(w_J\) for the total weight of placements on exactly the set of times \(J\). Counting single arcs gives the exact formula
\[
       \gamma_1=\binom n2+\sum_{J\ne\varnothing}w_J\,(\min J)(n-\max J).
\]
Consequently \(\Gamma(v/\gamma_1)\to1+v\) locally uniformly whenever \(\gamma_1/n^2\to\infty\), by the coefficient bound and \(C_k\le4^k\). One also has an explicit isolating circle. At \(|u|=1/(16n^2)\), the sum of the terms of degree at least two, divided by \(\gamma_1|u|\), is at most
\[
       \sum_{k\ge2}\frac{4^k16^{-(k-1)}}{(2k-2)!}
                    =4(\cosh(1/2)-1)<0.52 .
\]
If \(\gamma_1\ge40n^2\) the constant term costs at most another \(0.4\), so Rouché gives precisely one zero in the disk. Its simplicity and reality follow from conjugation, and its negativity from the nonnegative coefficients. The near-zero solution of \(t/(1+t)^2=u\) has \(t=u+O(u^2)\); the other is its reciprocal. Any \(|t|=o(n^{-2})\) has \(|u|=o(n^{-2})\). This also separates the two extreme roots from all other roots in the high-\(\gamma_1\) assertion.

## Shallow boards

For \(J\ne\varnothing\), let \(s=\min J\) and \(\gamma_k(J)\) be the matching count with every time of \(J\) covered. For \(k\ge1\),
\[
      s C_k\binom{n-h}{2k-1}\ \le\ \gamma_k(J)\
                \le\ s C_k\binom{n-1}{2k-1}.
\]
For the lower bound choose one endpoint in \([1,s]\) and all remaining endpoints beyond \(h\). The arc from the first endpoint covers every required time in every noncrossing pairing. For the upper bound, some first endpoint must belong to \([1,s]\), after which at most \(\binom{n-1}{2k-1}\) choices remain. Empty placements contribute \(C_k\binom{n}{2k}\).

Put \(S=\sum_{J\ne\varnothing}w_J\min J\), and define
\[
       F(v)=\sum_{k\ge0}\frac{v^k}{k!(k+1)!},\qquad
       F(-x)=J_1(2\sqrt x)/\sqrt x .
\]
If \(h=o(n)\), along any subsequence \(S/n\to\lambda\in[0,\infty]\), locally uniformly on the complex plane,
\[
        \frac{\Gamma(v/n^2)}{1+S/n}\longrightarrow
        \begin{cases}
         (F(v)+2\lambda vF'(v))/(1+\lambda), &\lambda<\infty,\\
         2vF'(v), &\lambda=\infty.
        \end{cases}                                                   \tag{1}
\]
Indeed the two bounds for \(\gamma_k(J)\) agree asymptotically after division by \(s n^{2k-1}\) at each fixed \(k\), uniformly over \(J\). The upper bounds give the summable coefficient majorant \(C_k/(2k)!+C_k/(2k-1)!\) on substituting any fixed radius to the \(k\)-th power. The factor \(2k\) in the contribution of \(S/n\) produces \(2vF'(v)\). The same limits hold for \(Z(v/n^2)/(1+S/n)\) by the gamma substitution and \((1+v/n^2)^n\to1\).

Every limit in (1) has infinitely many simple negative zeros; the last limit has one additional simple zero at zero. Indeed the [Bessel product](https://dlmf.nist.gov/10.21#iii) gives \(F(v)=\prod_{\ell\ge1}(1+v/a_\ell)\) with \(a_\ell>0\) strictly increasing and \(\sum a_\ell^{-1}<\infty\). For \(\lambda>0\) finite, \(1+2\lambda vF'/F=1+2\lambda\sum v/(v+a_\ell)\) has positive imaginary part in the upper half-plane and positive derivative on every real gap. Its opposite infinite boundary limits give one simple zero in each gap and between \(-a_1\) and zero. The old zeros are removed by the derivative term. Likewise \(F'/F=\sum(v+a_\ell)^{-1}\) has one simple zero between successive \(-a_\ell\), none in the upper half-plane, and \(F'(0)>0\). For \(\lambda=0\) one has \(F\) itself.

Choose a circle centered at zero beyond any fixed finite number of the limit zeros and before the next one. The argument principle and disjoint small disks about those zeros give exactly one zero of \(Z(v/n^2)\) per disk and none elsewhere inside the circle, for sufficiently large \(n\). Disks centered on the real axis are invariant under conjugation, so these zeros are real and simple, including the one converging to zero when \(\lambda=\infty\). Positivity of \(Z\) on \([0,\infty)\) makes them negative. The bounds separate their moduli. Reciprocity gives the other extreme. Compactness of the extended interval of possible \(\lambda\) proves the shallow-board assertion without requiring that \(S/n\) converge along the full sequence.

## Uniformity over the board

If a sequence of unit-weight Ferrers boards stays tall along a subsequence, say \(h\ge\epsilon n\), it contains every single rook in its first column through row \(h\). Thus
\[
       \gamma_1\ge\sum_{i=1}^h i(n-i)\gg_\epsilon n^3 .
\]
The high-\(\gamma_1\) theorem applies. Every remaining sequence has a subsequence with \(h/n\to0\), on which the shallow-board theorem applies. An infinite sequence of counterexamples to the first assertion would contradict one of these alternatives. This yields the absolute, existential onset as claimed. The proof determines the two extreme zeros for unrestricted positive shapes but leaves the middle ranks of general boards open.
