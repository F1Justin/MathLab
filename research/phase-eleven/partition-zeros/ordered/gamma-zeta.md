# A left half-plane for the zeta function of the large-block series

The exponential series for a block of size at least \(N\) is
\[
 Y_N(z)=e^z-\sum_{\ell=0}^{N-1}\frac{z^\ell}{\ell!}.
\]
Its reciprocal occurs in the hypergeometric zeta function of
Hassen and Nguyen. For an integer \(N\ge2\), put \(p=N-1\) and
\[
 \zeta_N(s)=\frac1{\Gamma(s+p)}
          \int_0^\infty \frac{x^{s+p-1}}{Y_N(x)}\,dx,
            \qquad \Re s>1 .
\]
Write the upper zeros of \(Y_N\) as \(w_k=r_ke^{i\theta_k}\)
in increasing order of imaginary part, and put
\(\alpha_k=\pi-\theta_k\). The [spacing and angle theorem](gamma-kummer.md)
orders both the moduli and the angles strictly. The first zero
determines the spacing below, and the second determines the rate
of approach to that spacing.

**Theorem.** Set \(d=\pi/\alpha_1\) and \(\sigma_m=1-md\).
Choose any positive integer \(M\) satisfying
\[
       Md>\max\left\{p,\;1+\frac{r_1}{2\pi\sin\theta_1}\right\}.
                                                                    \tag{1}
\]
In \(\Re s\le\sigma_M\) all zeros of \(\zeta_N\) are real and
simple. There is exactly one, \(s_m\), in each
\((\sigma_{m+1},\sigma_m)\) for \(m\ge M\), and none on the boundaries.
For \(D_m=(m+1/2)d\), \(x_m=1-D_m\), and \(\rho_k=r_1/r_k\),
\[
 s_m-x_m=
 -\frac{\rho_2^{D_m}}{\alpha_1}
       \sin\big((\theta_2-\theta_1)D_m\big)
       +O_N\big(\rho_2^{2D_m}+\rho_3^{D_m}\big).                      \tag{2}
\]
In particular \(\limsup_m|s_m-x_m|^{1/m}=\rho_2^d\).

One can choose \(M\) without computing any zero. Indeed the
angle theorem gives \(\Im w_1<2\pi+p\theta_1\) and
\(\sin\theta_1>2\sqrt{p+1}/(p+2)\). Using
\(\theta_1/\sin\theta_1<\pi/2\) yields
\[
 \frac{r_1}{2\pi\sin\theta_1}
 <\frac{(p+2)^2}{4(p+1)}+\frac{p(p+2)}{8\sqrt{p+1}} .
\]
Thus (1) holds if \(M\) exceeds both \(p\) and one plus this
last bound, since \(d>1\).

## Mellin continuation

We give the contour justification of
[Hassen and Nguyen's formula (4.6)](https://arxiv.org/pdf/math/0509637#page=14)
to specify its domain here. Let \(F(s)\) be \(1/(2\pi i)\) times
the integral of \((-z)^{s+p-1}/Y_N(z)\), with principal
\(\log(-z)\), from \(+\infty\) on the lower bank of the positive
axis to a small circle about zero, clockwise around the circle,
then out along the upper bank. Take the radius below \(r_1\).
This defines an entire function of \(s\). For \(\Re s>1\) the
circle shrinks away and the difference of the two bank values
gives \(F(s)=\zeta_N(s)/\Gamma(1-s-p)\) by reflection. Hence
\(\Gamma(1-s-p)F(s)\) continues the given integral normalization.

For \(\Re s<0\) close the contour counterclockwise along
\(|z|=R_\ell=2\pi\ell+p\pi/2+\pi\), with \(\ell\to\infty\).
On those circles \(|Y_N(z)|\gg_p R_\ell^p\). In fact
\(E(z)=e^z-Y_N(z)=z^p(1+O_p(1/R_\ell))/p!\).
Outside \(|\Re z-p\log R_\ell+\log(p!)|\le1\), the modulus
of \(e^z/E(z)\) stays separated from one. Inside this band,
\(\Im z=\pm(R_\ell+o(1))\) and \(\arg z=\pm(\pi/2+o(1))\)
with matching signs, so the argument of \(e^z/E(z)\) tends
to \(\pi\) modulo \(2\pi\). Thus the outer integral is
\(O_{s,p}(R_\ell^{\Re s})\). At a nonzero root
\(Y_N'(w_k)=w_k^p/p!\). Pairing conjugate residues gives
\[
 F(s)=2(-1)^p p!\sum_{k\ge1}r_k^{s-1}
                        \cos\big(\alpha_k(s-1)\big),\qquad \Re s<0 .
                                                                    \tag{3}
\]
The series converges locally absolutely since \(\Im w_k>2\pi k\).
In the half-plane of the theorem, \(\Re(1-s-p)\ge Md-p>0\),
so the gamma factor is finite and nonzero.

## Counting and locating the zeros

The real parts of the \(w_k\) increase and their consecutive
imaginary gaps exceed \(2\pi\). Projecting onto the direction
of \(w_1\) gives
\[
 r_k> r_1+2\pi(k-1)\sin\theta_1,\qquad k\ge2.
\]
Thus for \(h=1-\Re s\ge Md\),
\[
 \sum_{k\ge2}\rho_k^h
 \le\int_0^\infty \left(1+\frac{2\pi\sin\theta_1}{r_1}x\right)^{-h}dx
 \le \frac{r_1}{2\pi\sin\theta_1(Md-1)}=:Q<1 .
\]
Divide (3) by \(2(-1)^p p!r_1^{s-1}\). On \(\Re s=\sigma_m\)
the first cosine has modulus \(\cosh(\alpha_1\Im s)\).
All later cosines have modulus at most this large because
\(0<\alpha_k<\alpha_1\). On \(|\Im s|\ge T\) the ratio of any
later cosine's modulus to the first is at most
\(\coth(\alpha_1 T)\). Choose \(T\) with \(Q\coth(\alpha_1 T)<1\).
The first term dominates on the vertical boundaries and everywhere
above or below this height. Rouché's theorem on each intervening
rectangle gives one zero counted with multiplicity. Conjugation
then makes it real and simple.

Put \(u=s_m-x_m\), so \(|\alpha_1 u|<\pi/2\). The first cosine
is \((-1)^m\sin(\alpha_1u)\). At \(s_m\) the remaining sum is
\(O_N(\rho_2^{D_m})\), since \(|u|\le d/2\) and
\(\sum_{k\ge2}(r_2/r_k)^2<\infty\). Thus \(u=O_N(\rho_2^{D_m})\).
The sum from \(k=3\) on is similarly \(O_N(\rho_3^{D_m})\),
and replacing \(s_m\) by \(x_m\) in the second term costs
\(O_N(\rho_2^{2D_m})\). Now
\(\cos(\alpha_2 D_m)=(-1)^m\sin((\theta_2-\theta_1)D_m)\),
which gives (2). The successive sine arguments have common
difference \(d(\theta_2-\theta_1)\in(0,\pi)\). Their sines
cannot tend to zero, by the sine subtraction formula. This gives
the stated upper limit. \(\square\)

## Scope and earlier work

Hassen and Nguyen proved the left half-plane result at orders
two and three in Theorems 2.1–2.4, gave midpoint asymptotics
at order two in Remark 2.1 and identified missing bounds for
higher orders in §3 of
[*A zero-free region for hypergeometric zeta functions*](https://doi.org/10.1142/S1793042111004678).
The contour and first-term comparison follow their approach.
The all-order input here is the ordering and separation of the
large-block zeros. Equation (2) additionally gives the first
oscillating correction and its sharp exponential rate.
The sufficient cutoff (1) is not asserted optimal.

For the left half-plane see also
[Birmech and Geleta, Theorem 3.1, pp. 83–87](https://journals.ju.edu.et/index.php/ejes/article/download/5017/1797#page=7)
and [Birmechu and Geleta, Theorem 3.2 of the preprint](https://arxiv.org/pdf/2211.10074v1#page=7).
Although a subtracted continuation is displayed, the positivity
step on p. 86 uses the unsubtracted sine integral. At zero the
weight of \(\sin(t\log x)\) is asymptotic to \(x^{\sigma-2}\),
so that integral diverges for \(\sigma\le1,\ t\ne0\).
Also the listed fractional zeros \(1-a,-a,\ldots\) cannot be
specialized directly to integers \(a=N\). For example
\(1/Y_2(x)=2/x^2-2/(3x)+1/18+O(x)\), so the Mellin pole at \(s=-1\)
cancels against \(1/\Gamma(s+1)\) and \(\zeta_2(-1)=1/18\).
The theorem here concerns integer orders and only the half-plane
specified in (1).
