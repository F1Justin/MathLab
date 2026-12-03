# A sharp two-thirds modulus for the negative mass of the even WT root

Let \(A=w_**\widetilde w_*\) for the mass-one ramp \(w_*(t)=2(1-t)\mathbf1_{[0,1]}(t)\), \(W\) its real even canonical root with \(\widehat W=g=\sqrt{\widehat A}>0\), and \(N(f)=\int f_-\). For every real even integrable mass-one \(V\), with \(\epsilon=\|V*V-A\|_1\) sufficiently small,
\[
                         N(V)\ge N(W)-C\epsilon^{2/3}.                 \tag{1}
\]
The exponent is sharp even if \(V\) must be bounded and compactly supported, have exact energy \(4/3\) and nonnegative autocorrelation at every lag, and admit a complete WT table. For every small budget \(\epsilon>0\) there are such windows with \(\|V*V-A\|_1\le\epsilon\) and \(N(V)\le N(W)-c\epsilon^{2/3}\). Their optimized table excess is of order \(\epsilon\). [Sharp construction](sharp-negative-mass-examples.md)

There is also a quantitative finite Fourier separator. In the notation of the [finite test problem](limit-fourier-negative-mass.md), for \(P\) sufficiently large and \(d\ge P\),
\[
               0\le N(W)-N_{P,d}\le
                   C\{P^{-3/2}e^{-\rho P/2}+(P/d)^2\}.                \tag{2}
\]
Degree \(O(\epsilon^{-1/3}\log(1/\epsilon))\) suffices to certify (1) uniformly for all input windows, using a single nonnegative test bounded by one at each budget. The Fourier coefficients may be taken rational with arbitrarily small extra error.

## Positive smoothing at the three singular locations

Use the convention \(\widehat f(\xi)=\int e^{-i\xi t}f(t)dt\). Choose a fixed even nonnegative Schwartz probability density \(K\) with \(C_c^\infty\) Fourier transform, obtained by squaring and normalizing the inverse transform of a nonzero real even smooth bump. Scale the original bump so that \(\operatorname{supp}\widehat K\subset[-1,1]\), and set \(K_M(t)=M K(Mt)\). The negative sign set of \(W\) is constant in neighborhoods of \(0,1,-1\). Here are proofs including the sign at the two finite singularities.

The explicit formula is \(g(\xi)=2|\xi|^{-1}|1-(1-e^{-i\xi})/(i\xi)|\). Take an even smooth high-frequency cutoff \(\chi\) which vanishes for \(|\xi|\le1\) and is one for \(|\xi|\ge4\). Its expansion is
\[
 g=2\chi/|\xi|-2\chi\sin\xi/(\xi|\xi|)+r,\quad
 |r|+|r'|=O((1+|\xi|)^{-3}).
\]
Indeed the modulus squared inside is \(1-2\sin\xi/\xi+2(1-\cos\xi)/\xi^2\); a first-order Taylor expansion, also differentiated, gives the assertion. The inverse transform of the first term is \(-(2/\pi)\log|t|+O(1)\) near zero, by integrating \(\cos(\xi t)/\xi\) from 1 to infinity with the substitution \(v=|t|\xi\). The other two terms are integrable in frequency. Thus \(W>0\) near zero and is continuous away from zero. At the other two points \(W(1)=W(-1)<-1/(64\pi)\). [Directed certificate and error bounds](canonical-value-one.md)

It follows that \(W\) is a sum of three integrable functions supported in small neighborhoods of these three points and a function \(R\in W^{2,1}(\mathbb R)\). For the first term in the expansion, its inverse and its derivatives of orders up to two decrease faster than any inverse power off a neighborhood of zero, by repeated integration by parts of a smooth order-minus-one symbol. For the second term, the sine translates the inverse of the smooth order-minus-two symbol \(\chi/(\xi|\xi|)\) to \(1,-1\); the same integration by parts works off those two neighborhoods. This argument can be obtained with smooth dyadic cutoffs before summing, including after differentiating twice. Finally \(r\) and \(\xi^2r\), together with their first frequency derivatives, belong to \(L^2\); weighted Cauchy–Schwarz puts both inverse transforms in \(L^1\), and the first spatial derivative is treated identically. Smooth spatial cutoffs split off the three singular functions inside the constant-sign neighborhoods, with a positive gap to their boundaries.

For \(R\), evenness and the finite second moment give \(\|K_M*R-R\|_1\le C M^{-2}\|R''\|_1\) by the integral form of a second difference. For any test \(h\in[0,1]\) constant on the three neighborhoods, integration against each singular piece \(S\) costs \(O_L(M^{-L})\|S\|_1\) for arbitrary fixed \(L\), since \(K_M*h-h\) samples only the Schwartz tail on its support. Consequently
\[
                    \left|\int h(K_M*W-W)\right|\le C M^{-2}.          \tag{3}
\]
This applies to \(h=\mathbf1_{W<0}\), and to its even periodic extension \(h_P\) from \([-P/2,P/2]\) for all sufficiently large \(P\). The bounded trigonometric polynomial \(K_M*h_P\) has degree at most \(MP/(2\pi)\), with values in \([0,1]\). Pairing \(h_P\) itself with \(W\) loses at most \(2\int_{|t|>P/2}|W|\) compared with the true negative mass. This and (3) prove (2), using the [canonical tail](exterior-cut-interpolation.md) and taking \(M=2\pi d/P\). A small mixture with \(1/2\) before rational approximation preserves both pointwise constraints.

## Recovering the smoothed square root in \(L^1\)

Put \(E=V*V-A\). For \(M\ge1\), \(\epsilon M^2\le c_0\) with a sufficiently small absolute \(c_0\), one has
\[
                          \|K_M*(V-W)\|_1\le C M\epsilon .              \tag{4}
\]
The explicit ramp implies \(g\asymp(1+|\xi|)^{-1}\), \(|g'|\le C(1+|\xi|)^{-2}\). For a real even smooth cutoff \(\psi=1\) on \([-1,1]\), supported in \([-2,2]\), the inverse transform of \(\psi(\xi/M)/g(\xi)^p\) has \(L^1\) norm \(O(M^p)\) for \(p=1,2\). Indeed the rescaled symbol \(M^{-p}\psi(s)g(Ms)^{-p}\) and its first derivative have uniformly bounded \(L^2\) norms. The asserted \(L^1\) bound follows by Cauchy–Schwarz with the integrable weight \((1+t^2)^{-1}\). The same holds using \(\widehat K\) in place of \(\psi\).

Set \(\widehat h=\psi(\xi/M)\widehat E/g^2\), so \(\|h\|_1\le C M^2\epsilon<1/2\) by shrinking \(c_0\). In the convolution algebra of finite measures the Taylor series of \((1+\sqrt{1+z})^{-1}\) at zero applied to \(h\) converges in total variation with uniformly bounded norm. On \([-M,M]\), \(\widehat V^2=g^2+\widehat E>0\); by continuity, reality and \(\widehat V(0)=1\), the positive square root is selected. Thus the transform of \(K_M*(V-W)\) is the product of \(\widehat K(\xi/M)/g\), \(\widehat E\), and the transform of this bounded-norm measure. Young's inequality proves (4).

For \(M=\epsilon^{-1/3}\) the smallness condition holds. Pair (3) and (4) with \(h_P\), taking \(P=2\rho^{-1}\log(1/\epsilon)\), and use \(N(V)\ge-\int V(K_M*h_P)\). This proves (1) with a finite admissible Fourier test. The inequality concerns the \(L^1\) autocorrelation error. It does not require an \(L^\infty\) error of comparable size.
