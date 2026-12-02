# A convergent rational Bessel phase for the whole Jacobi spectrum

Write \(c_i=j_{1,i}\) and let \(\xi_i(h)\) be the positive continuous-frequency Jacobi zero of the same index. At the corresponding true node \(r=\cos h\) of rank \(n\) this is \((n+3/2)h\). For every \(i\ge1\) there are **the same rational odd polynomials** \(b_m(w)\), of degree at most \(2m-1\), such that
\[
 \xi_i(h)=c_i+\sum_{m\ge1} b_m(1/c_i)h^{2m},\qquad 0\le h\le\pi/2.       \tag{1}
\]
They can be computed from rational polynomial operations and the Bessel differential equation. The error after keeping \(m<p\), at every genuine node of every rank, satisfies
\[
 \left|\xi_i(h)-c_i-\sum_{1\le m<p}b_m(1/c_i)h^{2m}\right|
 \le \frac9{c_i}\frac{(25h^2/144)^p}{1-25h^2/144}.                    \tag{2}
\]
In particular the geometric ratio is below 0.429 throughout the positive spectrum. For \(0\le h<1\) one may also use \(h^{2p}/[3c_i(1-h^2)]\).

The first three coefficients of the squared phase have the particularly simple form
\[
 \left|\xi_i(h)^2-c_i^2-\frac{h^2}{4}-\frac{h^4}{60}
           -\frac{h^6}{630}\left(1-\frac4{c_i^2}\right)\right|
                          <.0016 h^8,\qquad 0<h\le1.                 \tag{3}
\]
Thus the positive square root of the explicit expression has error below \(.0008h^8/c_i\). It uses just one same-index Bessel zero.

## One complex perturbation bound for every node

By the [continuous Jacobi Sturm representation](positive-bessel-dilations.md), the squared zeros are the regular Dirichlet eigenvalues of
\[
 H_0+W_h=-\partial_v^2+\frac3{4v^2}+W_h(v),\qquad
 W_h(v)=\frac3{4v^2}\left[\left(\frac{hv}{\sin(hv)}\right)^2-1\right],
                  \quad 0<v<1.
\]
The bounded multiplier is analytic and even in complex \(h\) for \(|h|<\pi\). The positive even-power expansion of \((z/\sin z)^2\) gives, with \(R=12/5\),
\[
 \sup_{|h|\le R}\|W_h\|_\infty
 \le \frac34[(R/\sin R)^2-1]<9 .
\]
Here \(\sin R\ge R-R^3/6+R^5/120-R^7/5040>2/3\). The positive even coefficients follow from the cotangent partial fractions by differentiation. At \(|h|\le1\) the same bound is below \(1/3\), using \(\sin1>5/6\).

The unperturbed bounds \(i\pi<c_i<(i+1/4)\pi\) in the same Sturm theorem give a gap \(c_{i+1}^2-c_i^2>24\). On the circle of radius ten about \(c_i^2\), the resolvent norm of \(H_0\) is exactly \(1/10\). The Neumann series therefore gives a holomorphic Riesz projection on the whole complex \(h\)-disk with rank one, by continuity from zero. The corresponding eigenvalue \(\lambda_i(h)\) is analytic and even there. For example it is the trace of the contour integral of \(z(z-H_0-W_h)^{-1}\). Resolvent inclusion for a bounded perturbation of the self-adjoint \(H_0\) gives \(|\lambda_i(h)-c_i^2|\le\|W_h\|\). Other unperturbed eigenvalues are further than 14 from this contour's interior point \(\lambda_i\). In particular \(\Re\lambda_i>c_i^2-9>0\). Its principal square root is analytic, agrees with the same-index positive zero on the real interval, and obeys
\[
 |\sqrt{\lambda_i(h)}-c_i|
    = |\lambda_i(h)-c_i^2|/|\sqrt{\lambda_i(h)}+c_i|
    \le9/c_i .
\]
The same numerator is at most \(1/3\) on the unit disk. Cauchy's estimates at both radii followed by the geometric tail bound prove (2) and its smaller-radius variant.

## The rational polynomials

The [Mehler Fourier density](finite-fourier-triangle.md) relative to the semicircle law is
\[
 (\operatorname{sinc}h)^{-2}
 \sqrt{\operatorname{sinc}(h(1+v)/2)\operatorname{sinc}(h(1-v)/2)}.
\]
Its term of degree \(2j\) in \(h\) is a polynomial \(d_j(v)\in\mathbb Q[v^2]\) of degree at most \(2j\) in \(v\), with \(d_0=1\). This follows successively by multiplication, inversion and square root at formal-series constant one. Hence the Fourier transform has coefficient \(\sum_{l=0}^j d_{jl}(-1)^l g^{(2l)}(z)\), where \(g(z)=2J_1(z)/z\). It vanishes at the true continuous-frequency zero. The joint series is analytic on a neighborhood of each \((0,c_i)\); its zero there is simple.

Write \(g^{(k)}(z)=P_k(w)g(z)+Q_k(w)g'(z),\ w=1/z\). Starting with \(P_0=1,Q_0=0\), its differential equation gives
\[
 P_{k+1}=-w^2P_k'-Q_k,\qquad Q_{k+1}=P_k-w^2Q_k'-3wQ_k.
\]
In particular \(Q_k\) has parity \(k-1\) and degree at most \(k-1\) for \(k\ge1\). Substitute (1) formally, setting \(g(c_i)=0\) and dividing by \(g'(c_i)\). At order \(h^{2m}\) the sole term with unknown \(b_m\) is \(b_m\) itself. Any other term is a rational multiple of
\[
 Q_{2l+r}(w)\prod_{a=1}^r b_{k_a}(w),\qquad l\le j,\quad
           j+\sum_{a=1}^r k_a=m.
\]
The order-zero derivative contributes zero. Inductively the displayed product is odd and its degree is at most \((2l+r-1)+2(m-j)-r\le2m-1\). This proves the asserted rational polynomial construction without rank-specific data. It also gives \(\lambda_i(h)-c_i^2\) coefficients in \(\mathbb Q[c_i^{-2}]\) of degree at most \(m-1\) at order \(2m\).

## Moments of the Bessel eigenstates and the first terms

Let \(u(v)\) be the real \(L^2(0,1)\)-normalized multiple of \(\sqrt v J_1(c_iv)\), and write \(M_{2m}=\int_0^1v^{2m}u(v)^2\,dv\). The following exact recurrence holds for all \(m\ge1\):
\[
  (2m+1)M_{2m}=1-\frac{2m(m^2-1)}{c_i^2}M_{2m-2},\qquad M_0=1.      \tag{4}
\]
Indeed multiplying the eigen-equation by \(2f u'+f'u\) and integrating by parts yields
\[
 f(1)u'(1)^2=\int_0^1[2c_i^2 f'+f'''/2-2f'V-fV']u^2\,dv,
                  \qquad V=3/(4v^2).
\]
For \(f=v^{2m+1}\) the boundary terms at zero vanish since \(u=O(v^{3/2}),u'=O(v^{1/2})\). The choice \(f=v\) gives \(u'(1)^2=2c_i^2\); the other odd powers now give (4). Thus \(M_2=1/3\) at every index and \(M_4=(1-4/c_i^2)/5\).

To justify the numerical constant in (3), put \(E=W_h-h^2/4\). Positivity of the Taylor coefficients and \(\sin1>4241/5040\) give on \(|h|\le1\)
\[
 \|E\|<.060|h|^4,\qquad
 \|E-h^4v^2/20-h^6v^4/126\|<.0014|h|^8
\]
for \(h\ne0\), by bounding the two tails with their values at one. Let \(Q\) be the projection onto the orthogonal complement of \(u\) and \(\mu=\lambda_i-h^2/4\). The same perturbation argument gives \(|\mu-c_i^2|\le\|E\|\). The inverse of \(Q(H_0+E-\mu)Q\) on the range of \(Q\) has norm below \(1/(24-2\|E\|)<1/23\). Eliminating the complementary component of the eigenvector then gives
\[
 |\mu-c_i^2-\langle u,E u\rangle|\le \|E\|^2/23<.00016|h|^8 .
\]
Taking the expectation of the two displayed potential terms proves (3) by (4). For real \(h\), both squared phases compared there are at least \(c_i^2\), giving the stated square-root bound.

## A signed trace at every angle

Put \(B=1-h\cot h\), \(\overline W=3B/4=\int_0^1W_h(v)\,dv\). At every \(0<h\le\pi/2\) and every \(N\ge1\),
\[
 \sum_{i=1}^N[c_i^2+\overline W-\xi_i(h)^2]
       >\frac{2h^6}{315}\sum_{i=1}^N\frac1{c_i^2}.                  \tag{5}
\]
The full sum converges absolutely and has an elementary evaluation:
\[
 \sum_{i\ge1}[\xi_i(h)^2-c_i^2-\overline W]
       =\frac{15B-5h^2-3B^2}{16}
       =\frac34\overline W-\frac12W_h(0)-\frac14W_h(1).            \tag{6}
\]
In particular its expansion starts at \(-h^6/1260\). Inequality (5) controls the cumulative shift at every spectral cutoff.

For (5), use the span of the first \(N\) unperturbed normalized eigenfunctions as a test space for the sum of the lowest \(N\) eigenvalues. Its unperturbed trace is exactly \(\sum_{i\le N}c_i^2\). The Taylor coefficients of \(W_h(v)\) are positive multiples of \(h^{2j}v^{2j-2}\). By (4) every Bessel eigenstate has the uniform moments for the first two terms, \(M_0=1, M_2=1/3\), and satisfies \(M_{2m}<1/(2m+1)\) for every \(m\ge2\). The \(h^6v^4/126\) term alone has expectation deficit \(4h^6/(630c_i^2)\) from the uniform spatial mean, and each higher-order term has strictly positive deficit. This proves (5).

For (6) let \(F_h\) be the regular Sturm characteristic normalized as in the [positive Mehler transform](positive-bessel-dilations.md), so \(F_0=g\). Both are even entire functions of exponential type, with all zeros exactly their real Dirichlet frequencies and their negatives: a complex zero would give a Dirichlet eigenfunction with eigenvalue \(z^2\), and the positive real operator has only positive eigenvalues. Their zeros are simple, and their values at zero are positive. The paired Hadamard products therefore have constant prefactors, since any residual linear exponential would violate evenness. Write \(\Delta_i=\xi_i^2-c_i^2\). For \(t>0\) the product ratio can be written as a positive constant times \(\prod_i[1+\Delta_i/(t^2+c_i^2)]\). Here \(\Delta_i\) are uniformly bounded by the bounded-potential comparison and \(\sum c_i^{-2}<\infty\). The product tends to one as \(t\to\infty\). The Mehler formula also gives \(F_h(it)/g(it)\to1\), since its normalized density multiplier \(H(1-v^2)\) tends to one at the dominant endpoint \(v=-1\). Hence the constant is one. This proves in addition the determinant product \(F_h(0)=\prod_i\xi_i^2/c_i^2\).

The [same-index phase estimate](positive-bessel-dilations.md) yields \(\Delta_i=\overline W+O_h(c_i^{-2})\), so the sum of the centered shifts is absolutely convergent. Taking logarithms of the previous product gives
\[
 \log \frac{F_h(it)}{g(it)}
 =\overline W\sum_i\frac1{t^2+c_i^2}
  +\frac1{t^2}\sum_i(\Delta_i-\overline W)+o(t^{-2}).               \tag{7}
\]
Indeed the sum of the quadratic log errors costs \(O_h(\sum_i(t^2+c_i^2)^{-2})=O_h(t^{-3})\), and dominated convergence applies to the centered linear sum.

For the other side use the variable \(s=1+v\in[0,2]\). The positive weight for the unaltered ratio is proportional to \(e^{-ts}s^{1/2}\sqrt{2-s}\,ds\). Its first two normalized moments are
\[
 \mathbb E_t s=\frac{3}{2t}-\frac{3}{8t^2}+O(t^{-3}),\qquad
 \mathbb E_t s^2=\frac{15}{4t^2}+O(t^{-3}).
\]
These follow by expanding \(\sqrt{2-s}/\sqrt2=1-s/4+O(s^2)\) on \([0,1]\) and integrating the resulting powers against the exponential. The complementary interval costs exponentially little. With \(a=H'(0), b=H''(0)\), expand \(H(2s-s^2)=1+2as+(2b-a)s^2+O_h(s^3)\). Consequently the logarithm on the left of (7) is
\[
 3a/t+[-9a/2+15b/2-9a^2/2]t^{-2}+O_h(t^{-3}).
\]
The product for \(g\), or its logarithmic derivative and the same first-moment computation, gives \(2t\sum_i(t^2+c_i^2)^{-1}=1-\mathbb E_t s\). Now \(a=B/8\), so \(\overline W=6a\). Matching both orders in (7) yields \(\sum_i(\Delta_i-\overline W)=(15b-9a^2)/2\). Finally the elementary Mehler multiplier satisfies
\[
 H(y)^2=\frac{2[\cos(h\sqrt{1-y})-\cos h]}{h\sin h\,y}
       =1+\frac{B}{4}y+\left(\frac{B}{8}-\frac{h^2}{24}\right)y^2+O_h(y^3).
\]
Thus \(b=B/8-h^2/24-B^2/64\), which gives (6). Substitution of the endpoint values of \(W_h\) gives its last equality. The regularized trace and the strict finite-prefix bounds both include \(h=\pi/2\), where \(\xi_i=(i+1/4)\pi\).

## A strict upper bound for individual nodes

The strict inequality
\[
                         \xi_i(h)^2<c_i^2+\overline W                 \tag{8}
\]
holds at **each of the first seven nodes, for the entire interval** \(0<h\le\pi/2\). For every other index it holds at least when
\[
               h^2 c_i^2\le (3200/315)(2\pi c_i-11.4).               \tag{9}
\]
Thus it also applies to every growing sequence of actual indices \(i=o(n^{2/3})\) eventually, using \(h=O(c_i/n)\).

For its proof, keep the full real multiplier \(E=W_h-h^2/4\) in the Schur complement. Its positive Taylor coefficients and its value at \(h=\pi/2, v=1\) give
\[
 0\le E(v)-h^4 v^2/20<.03h^4v^4,\qquad \|E\|<.08h^4<.5.
\]
For the numerical coefficient it suffices to substitute \(h=\pi/2\) into \([3(h^2-1)/4-h^2/4]/h^4<.08\). For an eigenstate \(u_i\), (4) gives \(\operatorname{Var}_{u_i}(v^2)\le1/5-1/9=4/45\), and \(\mathbb E_{u_i}v^8<1/9\). The triangle inequality applied to centered factors therefore yields
\[
 \left\|Q E u_i\right\|=\sqrt{\operatorname{Var}_{u_i}(E)}
 \le h^4\left[\frac1{20}\sqrt{4/45}+.03/3\right]<h^4/40 .
\]
For \(b_i=(i+1/4)\pi\) the [elementary spectral brackets](positive-bessel-dilations.md) give \(\pi^2/16\le b_i^2-c_i^2<1.101\). Each squared gap to a neighboring Bessel zero is therefore greater than \(2\pi c_i-10.4\): for the preceding index use \(b_i^2-b_{i-1}^2=2\pi b_i-\pi^2\), with less than .485 lost in the two bracket endpoints; for the next index the unperturbed gap is larger. The first index has only the upper neighbor. The real Schur inequality now gives
\[
 \xi_i^2-c_i^2-\overline W
  <-\frac{2h^6}{315c_i^2}+\frac{h^8}{1600(2\pi c_i-11.4)} .
\]
Indeed the diagonal expectation deficit comes from the proof of (5), and the two off-diagonal factors are both \(Q E u_i\) by self-adjointness. This proves (9). For the first seven indices we have \(3<c_i<(29/4)\pi\). The difference \((3200/315)(2\pi c-11.4)-(\pi^2/4)c^2\) is concave in \(c\), and positive at each endpoint of this interval (using \(3.1415<\pi<3.1416\)). Thus the sufficient comparison holds even at the largest angle for all seven indices.

## Every sufficiently high index, uniformly in the angle

There is an absolute \(i_0\) such that (8) holds for **every** \(i\ge i_0\) and **every** \(0<h\le\pi/2\). In fact the uniformly signed first spectral correction is
\[
 \xi_i(h)^2-c_i^2-\overline W
     =\frac{C(h)}{c_i^2}+O(h^8 c_i^{-3}),\qquad C(h)\le-2h^6/315,
 \quad C(h)=\frac{-45B+15h^2+54B^2-21B^3-15Bh^2}{64}.              \tag{10}
\]
Here the absolute implied constant applies over the entire angular interval. Together with the first seven indices and (9), this reduces any remaining one-node mean-shift question to finitely many index curves bounded away from \(h=0\). The value of \(i_0\) is existential.

Fix the complex disk \(|h|\le8/5>\pi/2\). The spectral perturbation theorem above gives \(x=\xi_i(h)=c+O(c^{-1}),\ c=c_i\), uniformly. The identity \(F_h(x)=0\) extends from real \(h\) by analytic continuation. The multiplier \(H_h(y)\) is holomorphic with uniformly bounded derivatives on a neighborhood of \(y\in[0,1]\) there: its squared ratio has removable values at \(h=0,y=0\); for real \(y\) the two sinc factors of the cosine difference and the denominator are nonzero on this complex disk. Compactness and the branch normalized at zero give the same property on a smaller uniform neighborhood. Write \(a=H_h'(0), b=H_h''(0), d=H_h'''(0)\).

Taylor expand \(H_h(1-v^2)\) in \(1-v^2\) through degree four. The Fourier transform of its term of degree \(j\) is
\[
  \frac{H_h^{(j)}(0)}{j!}(3/2)_j\frac{2^{j+1}J_{j+1}(x)}{x^{j+1}},
\]
by the semicircle moment integral, also valid at complex \(x\). After restoring the semicircle density the remainder is \((1-v^2)^{11/2}\) times a smooth function with bounded first six derivatives, uniformly in \(h\). Its first five derivatives vanish at the two endpoints, and its sixth derivative is integrable with bounded norm. Six integrations by parts enclose the transform by \(O(c^{-6})\) since \(|\Im x|=O(c^{-1})\). At \(x=c+O(c^{-1})\) the normalized solution with initial data \(g(c)=0,\,g'(c)/g'(c)=1\) in the Bessel ODE has \(g'(x)/g'(c)=1+O(c^{-1})\) and \(g(x)/g'(x)=O(c^{-1})\), by its bounded ODE coefficients on a unit neighborhood. Also \(|g'(c)|\ge c^{-3/2}\) by the [Bessel node energy bound](interior-triangle.md). Thus the integral remainder divided by \(g'(x)\) is \(O(c^{-9/2})\).

The first three nonconstant terms are \(6aJ_2/x^2,15bJ_3/x^3,35dJ_4/x^4\). The degree-four term after division by \(g'(x)\) is \(O(c^{-5})\), since the Bessel recurrence gives \(J_5=(6-96/x^2)g'+(x/2-24/x)g\). Using also
\[
 J_2=-xg'/2,\qquad J_3=-2g'-xg/2,\qquad
                    J_4=(x/2-12/x)g'-3g,
\]
the root identity becomes, for \(k=3a\),
\[
 \frac{g(x)}{g'(x)}=\frac{k}{x}
       +\frac{15kb/2+30b-35d/2}{x^3}+O(c^{-4}).
\]
On the other hand \(s=g/g'\) satisfies \(s'=1+s^2+3s/x\). At \(x=c+v,\ |v|=O(c^{-1})\), this gives \(s=v+3v^2/(2c)+v^3/3+O(c^{-4})\). All remainders here are uniform on the chosen complex \(h\)-disk by the bounded derivatives of the normalized initial-value solution. Substituting \(v=k/c+O(c^{-3})\) and collecting terms shows that the coefficient at \(c^{-2}\) in \(x^2-c^2-2k\) is
\[
       -4k^2-2k^3/3+(15k+60)b-35d .
\]
The error is \(O(c^{-3})\). The next elementary Taylor coefficient of \(H_h^2\) is \([5B/64-(5+B)h^2/192]y^3\), so \(d=15B/64-(5+B)h^2/64-3ab\). Substituting this and the values of \(a,b\) from the trace proof gives exactly \(C(h)\) in (10).

For its sign expand \(B=\sum_{m\ge1}a_m h^{2m}\), \(a_m=2\zeta(2m)/\pi^{2m}\), with \(a_1=1/3\). The Riccati identity \(hB'=h^2-B+B^2\) gives \([h^{2m}]B^2=(2m+1)a_m-\mathbf 1_{m=1}\). Its product with \(2B\) gives \([h^{2m}]B^3=(m+1)[h^{2m}]B^2-a_{m-1}\), taking \(a_0=0\). Thus \(C\) has zero coefficients through degree four and, for \(m\ge2\),
\[
        64[h^{2m}]C=(-42m^2+45m-12)a_m+6a_{m-1}.
\]
The coefficient at \(m=3\) is \(-2/315\). For every \(m\ge3\), \(6a_{m-1}/a_m\le6\pi^2\zeta(4)<65\) while \(42m^2-45m+12\ge255\); all subsequent coefficients are strictly negative. This proves the signed bound on the full positive angular interval.

Finally \(G_i(h)=\xi_i(h)^2-c_i^2-\overline W-C(h)/c_i^2\) is holomorphic and uniformly \(O(c_i^{-3})\) on \(|h|\le8/5\). Its Taylor expansion vanishes through degree six, by (3), the expansion of \(B\), and the coefficient of \(h^6\) just computed. The maximum principle applied to \(G_i(h)/h^8\) gives \(G_i=O(h^8 c_i^{-3})\) uniformly through \(\pi/2\). Since \(h^2\le\pi^2/4\), (10) proves (8) at all sufficiently high indices at once.

## An exact determinant and resolvent order at every energy

For every real \(0<h\le\pi/2\), the convergent determinant ratio
\[
  D_h(s)=\prod_{i\ge1}\frac{s+\xi_i(h)^2}{s+c_i^2+\overline W},
                     \qquad s\ge0,
\]
is strictly below one, strictly increasing, and tends to one. Its logarithmic derivative is strictly positive, including at zero. In operator terms,
\[
 \operatorname{Tr}[(H_0+W_h+s)^{-1}-(H_0+\overline W+s)^{-1}]>0,
                         \qquad s\ge0.                              \tag{11}
\]
This comparison involves all indices, including those outside the separate individual bounds above.

The constant-mean potential has Mehler multiplier \(K(y)=\sinh(\sqrt{\overline W y})/\sqrt{\overline W y}\) in place of \(H(y)\). In fact, against the semicircle law the term of \(K(1-v^2)\) of degree \(j\) in \(\overline W\) has Fourier transform \(2^{1-j}J_{j+1}(z)/(j!z^{j+1})\). This follows from the raised moment formula above and \((3/2)_j=(2j+1)!/(4^j j!)\). The same coefficients follow by Taylor expanding \(g(\sqrt{z^2-\overline W})\) in the squared argument. Thus the transform with the constant potential is exactly this shifted Bessel function.

The first two coefficients of \(H(y)^2\) and \(K(y)^2\) coincide, and their coefficient ratios \([y^m]K^2/[y^m]H^2\) strictly increase from \(m=1\) onward. To prove this let \(j_m\) denote the spherical Bessel function, so \(j_0(h)=\sin h/h\). Successive differentiation of \(\cos(h\sqrt{1-y})\), or the spherical Bessel derivative recurrence, gives
\[
 [y^m]H^2=\frac{h^m j_m(h)}{2^m(m+1)!j_0(h)},\qquad
 [y^m]K^2=\frac{2^{2m+1}\overline W^m}{(2m+2)!}.
\]
All coefficients are positive. The ratios of consecutive coefficients of these two series compare through
\[
 R_m=\frac{(2m+1)j_m(h)}{h j_{m-1}(h)},\qquad
 \frac{([y^m]K^2)/([y^{m-1}]K^2)}{([y^m]H^2)/([y^{m-1}]H^2)}
                       =\frac{4\overline W}{h^2R_m}.
\]
Here \(R_1=3B/h^2=4\overline W/h^2\). The spherical Bessel recurrence gives \(R_m=(1-\alpha_m R_{m+1})^{-1}\), \(\alpha_m=h^2/[(2m+1)(2m+3)]<1/6\). The regular sequence is bounded in \([1,2]\): the normalized \((2m+1)!!j_m(h)/h^m\) is the Fourier transform of the probability density proportional to \((1-v^2)^m\), and belongs to \([1-h^2/(2(2m+3)),1]\). This bounds its ratio with the preceding order by two; the recurrence gives the lower bound one. The maps \(t\mapsto(1-\alpha_m t)^{-1}\) preserve \([1,2]\) and have Lipschitz constant at most \(3/8\). Starting from a constant tail of ones and taking successive levels therefore converges uniformly to the regular solution. Each finite approximation decreases in \(m\), since \(\alpha_m\) decreases. The limiting sequence decreases strictly, by the recurrence and the strict decrease of \(\alpha_m\). This proves the coefficient-ratio claim.

It follows that \(K(y)/H(y)\) is strictly increasing for \(y>0\), with value one at zero. Indeed multiplying the derivative of \(K^2/H^2\) by \(H^4\) gives pair contributions \((m-l)(K_m H_l-K_l H_m)y^{m+l-1}\) for \(m>l\), where \(K_m,H_m\) here denote the coefficients of the squares. They are nonnegative, and strictly positive pairs occur. Both power series converge throughout the required \(0\le y\le1\).

At \(s=t^2\) the normalized determinant product equals \(F_h(it)/g(i\sqrt{t^2+\overline W})\), by the same paired product proof as for (7): both transforms have leading endpoint multiplier one, so their ratio tends to one and fixes the constant. This ratio is the expectation of \(H(1-v^2)/K(1-v^2)\) under the positive law with density proportional to \(K(1-v^2)\cosh(tv)\,d\mu(v)\). The integrand is strictly less than one in the interior and strictly increasing in \(|v|\). For \(t>0\) its derivative with respect to \(t\) is its covariance with \(|v|\tanh(t|v|)\), strictly positive by the two-copy covariance identity. At \(s=0\) the derivative with respect to \(s\) is the covariance with \(v^2/2\), again strictly positive. Taking the logarithmic derivative of the locally uniformly convergent product now gives (11).

The prefix estimate (5) gives a second proof of (11) and strengthens it to **strict heat and resolvent inequalities at every spectral cutoff**. Set \(e=2h^6/315\) and \(b_i^*=c_i^2+\overline W-e/c_i^2\), an increasing positive sequence. For every \(t>0\) and \(N\ge1\),
\[
 \sum_{i=1}^N e^{-t\xi_i^2}>\sum_{i=1}^N e^{-t b_i^*}
      \ge e^{-t\overline W}\sum_{i=1}^N e^{-tc_i^2}(1+te/c_i^2).     \tag{12}
\]
Indeed for any increasing list \(a_i\), \(\sum_{i\le N}(v-a_i)_+=\max_{0\le k\le N}(kv-\sum_{i\le k}a_i)\). The prefix bounds show that the hinge sum for \(\xi_i^2\) dominates that for \(b_i^*\), strictly at every \(v>b_1^*\). Integrate this comparison against \(t^2e^{-tv}\,dv\) to obtain the first strict inequality. The same hinge proof applies to every twice differentiable decreasing convex test tending to zero with its derivative at infinity, via its nonnegative second derivative. Strictness holds whenever that second derivative is positive on some interval above \(b_1^*\). In particular this covers \((s+x)^{-p}\) at all \(s\ge0,p>0\) for every finite cutoff. Infinite heat traces follow by the same proof or by the explicit lower gain over the uncorrected comparison in (12).

For the full determinant, \(-\log D_h(s)\) is completely monotone and all alternating derivatives are strict on \(s\ge0\). In fact
\[
 -\log D_h(s)=\int_0^\infty e^{-st}
 \left[\sum_i e^{-t\xi_i^2}-e^{-t\overline W}\sum_i e^{-tc_i^2}\right]
                            \frac{dt}{t}.
\]
The bracket is strictly positive by (12). Passage from the scalar log identity to the sum is justified absolutely: \(\sum_i|\xi_i^2-c_i^2-\overline W|<\infty\), and a summand divided by \(t\) is bounded by the absolute shift times \(\exp[-t\min(\xi_i^2,c_i^2+\overline W)]\). The same bound with powers of \(t\) justifies every derivative at zero. Consequently \(D_h(s)^{-a}\) is completely monotone for each \(a>0\): exponentiating the Laplace transform of the displayed finite positive measure times \(a\) gives the Laplace transform of its positive convolution exponential.
