# Fixed singularities and the spacing of exponential-tail zeros

For an integer \(p=j-1\ge1\) write
\[
 E(w)=\sum_{h=0}^p\frac{w^h}{h!},\qquad Y(w)=e^w-E(w).
\]
A fixed singularity in the [Gamma family](gamma-branch-rigidity.md)
satisfies \(E(w)+tY(w)=1+\kappa\) for every marking \(t\).
Equivalently \(E(w)=e^w=1+\kappa\).

**Theorem.** For each \(j\ge2\), at most \(\lfloor(j-2)/4\rfloor\)
positive values of \(\kappa\) admit a fixed singularity. Each such
value is transcendental, exceeds \(e^{j-1}-1\), and gives exactly one
conjugate pair. In particular there are none for \(2\le j\le5\).
The bound leaves open whether any exception occurs.

The key is an ordering of *all* zeros of \(Y\) in the upper half-plane.
They are simple and can be enumerated as
\[
 w_m=L_m+i(2\pi m+\delta_m),\qquad m=1,2,\ldots,
 \qquad p<L_1<L_2<\cdots,\qquad
 0<\delta_1<\delta_2<\cdots\longrightarrow p\pi/2.                 \tag{1}
\]
In particular consecutive imaginary parts differ by more than \(2\pi\).

## The two integral formulas

Taylor's formula gives
\[
 Y(w)=\frac{w^{p+1}}{p!}J(w),\qquad
 J(w)=\int_0^1(1-u)^p e^{wu}\,du .
\]
Write \(w=L+ib\), \(b>0\). For \(L\le p\), the weight
\((1-u)^p e^{Lu}\) decreases strictly on \([0,1]\), so \(\Im J(w)>0\).
Indeed, extend the weight by zero and pair each positive half-period
of \(\sin(bu)\) with the following negative one. Each pair contributes
a nonnegative integral and the first contributes strictly. Thus every
upper zero has \(L>p\). Real \(w\) give \(J(w)>0\), and
\(Y'(w)=Y(w)+w^p/p!\) gives simplicity away from zero.

For \(L\ge p\), direct integration of a polynomial gives
\[
 H(w)=\frac{p!\,E(w)}{w^p}
     =1+p\int_0^\infty (1+u)^{p-1}e^{-wu}\,du .
\]
For \(b>0\) the same half-period argument gives \(\Im H(w)<0\).
We also have \(\Re H(w)>1\) for every real \(b\).
In fact the even extension of the weight in this integral is
\[
 e^{-(L-p+1)|u|}\big[(1+|u|)e^{-|u|}\big]^{p-1}.
\]
With kernel \(e^{-ibu}\), the transforms of \(e^{-a|u|}\) for \(a>0\)
and of \((1+|u|)e^{-|u|}\) are \(2a/(a^2+b^2)\) and
\(4/(1+b^2)^2\). Both are integrable and strictly positive. The
transform of the product is a positive multiple of their repeated
convolution, with just the first factor when \(p=1\).
This transform equals \(2(\Re H-1)/p\).

## One curve containing every upper zero

For \(L\ge p\) use principal logarithms in
\[
 h(w)=w-p\log w-\log H(w)+\log(p!),\qquad
 e^{h(w)}=\frac{e^w}{E(w)},\qquad h'(w)=\frac1{H(w)} .
\]
The derivative follows from \(E-E'=w^p/p!\). For \(b>0\), both
parts of \(h'\) are positive. At each \(L\ge p\) the real part
of \(h(L+ib)\) strictly decreases from \(L-\log E(L)>0\) to
\(-\infty\) as \(b\) runs from zero to infinity. This defines a
unique \(b=b(L)>0\) with \(\Re h=0\). The implicit function theorem
gives \(b'(L)=\Re h'/\Im h'>0\). On that curve
\[
 s=\Im h(L+ib(L)),\qquad \frac{ds}{dL}=\frac{|h'|^2}{\Im h'}>0.
\]
The parameter \(s\) is positive since \(\partial_b\Im h=\Re h'>0\)
and \(h(L)\) is real.

We check the starting index. On \(L=p,\ 0<b\le b(p)\), one has
\(\Re h\ge0\). If \(\Im h\) reached \(2\pi\) there, then
\[
 e^{h(w)}-1=\frac{wJ(w)}{H(w)}
\]
would be nonnegative real. The quotient is nonzero, and
\(\arg w+\arg J-\arg H\) lies strictly between \(0\) and \(2\pi\)
since the three terms lie in \((0,\pi/2)\), \((0,\pi)\) and
\((0,\pi/2)\), respectively. Thus \(s(p)<2\pi\).

As \(L\to\infty\), the equality \(e^L=|E(w)|\) gives
\(L=p\log|w|-\log(p!)+o(1)\), so \(b\to\infty\),
\(\arg w\to\pi/2\) and \(H(w)\to1\). Hence \(s\to\infty\) and
\[
 \delta(s)=b-s=p\arg w+\arg H(w)\ \longrightarrow\ p\pi/2.
\]
Since \(h(w(s))=is\), differentiation yields
\[
 \frac{dw}{ds}=iH(w),\qquad
 \frac{d\delta}{ds}=\Re H(w)-1>0 .
\]
Also \(b-\Im h(L+ib)\) is positive for every \(b>0\), since
it vanishes at zero and \(\Re(1/H)<1\).
The zeros are exactly the points with \(s=2\pi m\), proving (1).

## The exceptional parameters

A fixed upper zero has \(L_m=\log(1+\kappa)\) and
\(2\pi m+\delta_m\in2\pi\mathbb Z\). Thus
\(\delta_m=2\pi q\) for an integer \(1\le q<p/4\).
Each \(q\) is attained at most once and the \(L_m\) are distinct.
Conversely any such equality gives the parameter
\(\kappa=e^{L_m}-1\). If this \(\kappa\) were algebraic, the
equation \(E(w_m)=1+\kappa\) would make \(w_m\) algebraic, whereas
its imaginary part \(2\pi(m+q)\) is transcendental. This proves the
theorem. \(\square\)

The search over \(m\) can also be bounded explicitly. Any equality
above requires
\[
                  2\pi(m+q)<8p^2(1+\log p).                         \tag{2}
\]
Indeed, for \(b\ge B=8p^2(1+\log p)\) the polynomial expansion in
\(1/w\) gives \(|H-1|\le p/(b-p)\le1/7\).
On the curve, \(p!\ge(p/e)^p\) and \(|H|<2\) give
\(L\le p\log(4e\max(L,b)/p)\). This forces \(L<b\), as
\(x>\log(4ex)\) for \(x\ge8\). Consequently
\[
 0<p\pi/2-\delta
 \le pL/b+|\arg H|
 \le \frac{p^2}{b}\log(4eb/p)+\frac17
 \le \frac{\log(32e)}8+\frac17<1.
\]
Here \(|\arg H|\le|\Im H|/\Re H\le1/7\). The last bound uses
monotonicity in \(b\ge B\) and
\(\log(1+\log p)\le\log p\). At an exceptional point the left
side is a positive integer multiple of \(\pi/2\), proving (2).

## What a fixed pair can contribute on a real interval

Let \(w_*=Re^{i\theta}\) be a fixed upper zero and \(H_*=H(w_*)\).
At this zero
\[
 (E+tY)'(w_*)=\frac{w_*^p}{p!}(t+H_*-1).
\]
Its only multiple marking \(t_*=1-H_*\) lies in the open upper
left quadrant. At \(t_*\) the second derivative equals
\(-H_*w_*^{p-1}/(p-1)!\), so the multiplicity is exactly two.
The conjugate zero has the conjugate multiple marking.

For \(a>0\) put
\[
 D_t(w)=1-\{E(w)-1+tY(w)\}/\kappa,\qquad P_n(t)=[w^n]D_t(w)^{-a}.
\]
Suppose that on a compact real interval \(I=[u,v]\), \(u<v\),
the fixed pair is strictly smaller in modulus than every other
zero of \(D_t\). For all sufficiently large \(n\), the number
\(N_n(I)\) of zeros of \(P_n\) on \(I\) is at most \(\lceil a\rceil\),
and each is simple. In fact
\[
 \lim_{M\to\infty}\frac1M\sum_{n=1}^M N_n(I)
   =\frac{a}{\pi}\int_u^v
            \frac{-\Im H_*}{|t+H_*-1|^2}\,dt .                       \tag{3}
\]

To prove this, let \(A(t)=(-w_* D_t'(w_*))^{-a}\), using the branch
of \((D_t(w)/(1-w/w_*))^{-a}\) continued radially from its value one
at the origin, and write
\(\phi=\arg A\) continuously along \(I\). Then
\[
 \phi'(t)=\Im\frac{-a}{t+H_*-1}
          =\frac{a\Im H_*}{|t+H_*-1|^2}<0 .
\]
The integral of \(-\phi'\) over the entire real axis is \(a\pi\).
Consequently \(\Delta=\phi(u)-\phi(v)<a\pi\).

With \(b_n(a)=[z^n](1-z)^{-a}\), the two singularities give
\[
 \frac{R^n P_n(t)}{2 b_n(a)|A(t)|}
       =\cos(\phi(t)-n\theta)+o(1)                                  \tag{4}
\]
uniformly with one real derivative on \(I\). Indeed, on a complex
neighborhood of \(I\) one can choose a slightly larger disk with
only those two simple zeros, by compactness and persistence of the
fixed zeros. Slit this disk radially outwards from each zero.
Subtract the two terms \(A_\pm(t)(1-w/w_\pm)^{-a}\), where
\(w_+=w_*,\ w_-=\overline{w_*}\) and the amplitudes are conjugate
for real \(t\). Near each slit endpoint the remainder is
\(O(1+|1-w/w_\pm|^{1-a})\). Deforming the coefficient contour along
the slits with indentations of radius \(R/n\) gives a bound
\(O(R^{-n}(n^{-1}+n^{a-2}))\) for its coefficient. On either
bank at \(w=w_\pm(1+x)\) this follows by integrating
\((1+x^{1-a})(1+x)^{-n-1}\) from \(1/n\) to a fixed positive
endpoint. The same bound holds for a marking derivative on \(I\)
by Cauchy's estimate. Since \(b_n(a)\sim n^{a-1}/\Gamma(a)\),
this proves (4).

Choose \(0<\epsilon<\pi/2\) with \(\Delta+2\epsilon<a\pi\).
All large-row zeros in (4) lie within phase distance \(\epsilon\)
of \(\pi/2+\pi\mathbb Z\), and the derivative has strict constant
sign in each such window. Each window contributes at most one
zero, necessarily simple. At most \(\lceil a\rceil\) windows
meet the phase interval.

Finally \(\theta/\pi\) is irrational. Otherwise \(e^{i\theta}\)
would be a root of unity and \(\Im E(Re^{i\theta})=0\) would give
a polynomial equation for \(R\) with algebraic coefficients and
nonzero linear coefficient. This would make \(\Im w_*\) algebraic.
Thus \(n\theta\) is equidistributed modulo \(\pi\) by Weyl's
criterion, since the averages of \(e^{2ikn\theta}\) tend to zero
by geometric summation for every nonzero integer \(k\). Every window
contained in the phase interval contributes one zero by its opposite
endpoint signs. The rows where a window touches an endpoint have
upper density at most \(4\epsilon/\pi\). Letting \(\epsilon\downarrow0\)
therefore gives the mean count of lattice points of spacing \(\pi\)
in a uniformly translated interval of length \(\Delta\), namely
\(\Delta/\pi\). This is (3).

## Earlier work

The normalized tail \((p+1)!Y(w)/w^{p+1}\) is the Kummer function
\(M(1,p+2,w)\). The [NIST Digital Library of Mathematical Functions,
§13.9(i)](https://dlmf.nist.gov/13.9#i) gives large-index asymptotics
for Kummer zeros.
[Hassen and Nguyen, Appendix I, Lemmas 5.1–5.4](https://arxiv.org/pdf/math/0509637#page=17)
discuss localization, simplicity and large-index phases for the
same exponential remainder, including individual strips for the
first two orders. C. Y. Yıldırım's [*On the tails of the exponential
series*](https://doi.org/10.4153/CMB-1994-041-5), Canadian Mathematical
Bulletin **37** (1994), 278–286, studies the scaled zero region,
least-modulus asymptotics and relations to the partial sums.
[Fang, §4](https://hexagonmath.org/pdf/2612.00306v1#page=5) allows
for fixed conjugate pairs in the limiting Gamma zero measure.
The irrational-angle argument above is also used in Part IV of
[its proof companion](https://github.com/F1Justin/MathLab/releases/tag/gamma-large-blocks-v1.0.0)
to distinguish the two amplitudes.
The argument here uses the strict increase of the offsets in (1) at
every index to bound the possible fixed pairs. It makes no claim
that such a pair is ever of smallest modulus.
