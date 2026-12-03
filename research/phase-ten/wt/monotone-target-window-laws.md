# Exact slack and finite attainment for all compact laws with a decreasing spectral factor

Let \(u\) be a [compact decreasing window](monotone-window-cost.md) on \([0,\infty)\) with mass one and mean \(m\). Fix *any* finite compact window law \(w_i,p_i\) of bounded real mass-one windows with
\[
           \sum_i p_i w_i*\widetilde w_i=B=u*\widetilde u .
\]
Write \(P_{i,L},P_{i,R}\) for its finite left and right shoulders, each rising from zero to one. The aggregated covers on \([0,\infty)\), minus one, are \(F_L=\sum p_iw_i*P_{i,L}-1\) and \(F_R=\sum p_i\widetilde w_i*P_{i,R}-1\). In centered coordinates \(\alpha=\sum_i p_i\int(P_{i,L}^2+P_{i,R}^2-2H)\), where \(H=\mathbf1_{[0,\infty)}\). Conditional averaging reduces random tables to such shoulders at no greater cost.

Let \(\mu=2K_\Lambda/u(0+)\) be the positive renewal measure of the decreasing factor in the cited result. Define
\[
      S_{i,L}=\widetilde w_i*\mu/2,\qquad S_{i,R}=w_i*\mu/2 .
\]
Then every finite deterministic table satisfies the exact identity
\[
 \boxed{\displaystyle
 \alpha-2m=
  \sum_i p_i\big(\|P_{i,L}-S_{i,L}\|_2^2+\|P_{i,R}-S_{i,R}\|_2^2\big)
        +\int_{[0,\infty)}(F_L+F_R)\,d\mu .}                           \tag{1}
\]
In particular the two optimal shoulders are determined in every branch. For **each** realizing law a finite table can attain the exact optimum if and only if \(u\) is uniform on an interval.

When \(u\) is nonuniform, let \(z_0\) be any nonreal zero of \(\widehat u\), necessarily of height \(\rho_0=\Im z_0>0\), and let its multiplicity be \(q\). There exist \(a>0\) and an integer \(0\le j\le\lfloor q/2\rfloor\), depending on the factorization and this zero, for which every finite feasible table with centered transitions in \([-R,R]\) has
\[
          \alpha-2m\ \ge\ a(1+R)^{-2j}e^{-2\rho_0 R}                  \tag{2}
\]
for large \(R\). Translation of a fixed window origin changes only the constant. This is a lower bound relative to the actual optimum of the specified target. The general near-ramp logarithmic width bound of Akwei and Williams concerns the original optimum \(8/9\).

## Identification and recovery of the two shoulders

The renewal measure has uniformly bounded mass on translates of every fixed bounded interval. Indeed if \(S_n\) are the sums of independent waiting times, stop on first entering \([x,\infty)\). The expected number of subsequent sums in \([x,x+d]\), counting the first one if it belongs, is at most \(K_\Lambda([0,d])\). This local mass is finite by \(\Pr(S_n\le d)\le e^{sd}(\mathbb E e^{-sX})^n\) for \(s>0\). Thus each displayed \(S_{i,\bullet}\) is bounded, and vanishes sufficiently far left.

Each is the step plus an \(L^2\) function. To see this, let \(w=\widetilde w_i\) or \(w_i\), \(S=w*\mu/2\), and note \(u*S=w*H\) on the entire line by \(u*\mu/2=H\). Put \(\phi=\widehat w/\widehat u\). On the real axis \(|\phi|\le p_i^{-1/2}\) wherever the denominator is nonzero, by the aggregate spectral identity and reality. At every real zero the numerator therefore has at least the same order, and the quotient extends analytically. The derivative transform of \(S\) is \(\phi\) as a real-line distribution. For detail, \(S\) is bounded and supported in a fixed left-bounded interval, so its differentiated transform is the distributional boundary value from the lower half-plane. There \(u*S=w*H\) gives the ordinary quotient, since \(\widehat u=d(1-\widehat\Lambda)/(iz)\) has no zeros in that half-plane. The local analytic continuation through each real zero shows that the boundary distribution is the ordinary function there as well. Now \((\phi-1)/(i\xi)\in L^2\) by \(\phi(0)=1\), local analyticity and the global bound. Its inverse transform has derivative \(S'-H'\), and any additive constant is zero since both \(S,H\) vanish sufficiently far left and the inverse transform is \(L^2\). This proves the claim. The aggregated reference covers are exactly one on the positive half-line by \(B*\mu/2=1\).

For two finite shoulder pairs, expand the difference of the right sides of (1). Their shoulder differences have compact support. Thus Fubini converts the linear cross terms \(2\sum p_i\int S_{i,L}\delta P_{i,L}\) into \(\int\delta F_L\,d\mu\), and likewise on the right. The remaining difference is exactly the difference of \(\alpha\). It follows that subtracting the two nonnegative terms on the right of (1) from \(\alpha\) produces the same constant for all finite pairs.

That constant equals the infimum. Truncate the bounded reference shoulders to one above \(t\), keeping their zero left ends. The \(L^2\) change tends to zero. With a fixed common window radius \(r\), the possible cover deficit is confined to \([t-r,t+r]\) and is bounded by a number \(e_t\to0\) by weighted Cauchy–Schwarz. Add \(e_t\widetilde w_i*\mathbf1_{[t-3r,t+3r]}\) on the left and \(e_t w_i*\mathbf1_{[t-3r,t+3r]}\) on the right. The added aggregate cover is everywhere nonnegative and at least \(e_t\) on that interval because \(B\) has support in \([-2r,2r]\) and mass one. The squared residuals tend to zero. The final nonnegative surpluses have supremum \(O(e_t)\) on fixed-length translates and vanish elsewhere, so their \(\mu\)-integrals tend to zero by the local renewal mass bound. These are ordinary finite tables after a sufficiently large common declaration. The [capacity law](interval-capacity-and-window-laws.md) and the [decreasing-window cost](monotone-window-cost.md) identify the infimum for this factorization with \(2m\), proving (1).

## The nonreal zero obstruction

Every nonuniform decreasing factor has a nonreal zero. If its waiting law is nonarithmetic in the sense that its support lies in no \(h\mathbb Z\) with \(h>0\), then \(\widehat\Lambda(\xi)=1\) for real \(\xi\) only at zero, by equality in the triangle inequality. Thus \(\widehat u\) has no real zeros. If it had none anywhere, it would have an entire logarithm. Its real part is bounded above by \(O(1+|z|)\) since \(u\) has compact support. Borel–Carathéodory on disks of increasing radius and the Cauchy derivative bound make this logarithm affine. A pure exponential of a linear function cannot tend to zero at both real infinities as \(\widehat u\) does. If the waiting law is arithmetic, choose its exact span \(h\) and write \(P(Z)=\sum_{k=1}^d p_kZ^k\), \(p_d>0\). On the unit circle \(P(Z)=1\) only at \(Z=1\) by the gcd-one condition, and that root is simple. When \(d>1\), \(1-P\) has another finite nonzero root, necessarily off the unit circle. Substituting \(Z=e^{-ihz}\) gives a nonreal zero of \(\widehat u\). When \(d=1\) the waiting time is constant and \(u\) is uniform. Every nonreal zero lies in the upper half-plane by the lower-half-plane inequality already used.

Take such a zero \(z_0\) of order \(q\). The entire identity
\[
      \widehat u(z)\widehat u(-z)=
                 \sum_i p_i\widehat w_i(z)\widehat w_i(-z)
\]
has a zero of exact order \(q\) at \(z_0\) since \(\widehat u(-z_0)\ne0\). At least one summand therefore has vanishing order at most \(q\). One of that branch's two oriented numerators \(\widehat w\) has vanishing order \(j\le\lfloor q/2\rfloor\). The reference derivative quotient \(\widehat w/\widehat u\) has a genuine pole, whereas the derivative of a finite shoulder is a compactly supported distribution with entire transform. Hence a finite shoulder cannot equal this branch's reference in (1).

For the quantitative assertion write \(P\) for this oriented finite shoulder, \(S=w*\mu/2\), and \(D=u*(P-S)=u*P-w*H\). This difference is compactly supported in \([-R-O(1),R+O(1)]\), since both convolutions equal one sufficiently far right and zero sufficiently far left. On the punctured complex plane
\[
            \widehat D(z)=\frac{\widehat u(z)\widehat{P'}(z)
                                                   -\widehat w(z)}{iz}.
\]
Its derivative of order \(j\) at \(z_0\) is thus the fixed nonzero \(-\widehat w^{(j)}(z_0)/(iz_0)\). The support bound and Cauchy–Schwarz give its absolute value at most \(C(1+R)^j e^{\rho_0 R}\|D\|_2\), and \(\|D\|_2\le\|u\|_1\|P-S\|_2=\|P-S\|_2\). The corresponding positive branch weight in (1) proves (2).

For the uniform target of length \(h\), \(\mu=2h\sum_{n\ge0}\delta_{nh}\). Each \(\widehat w_i\) vanishes at every \(2\pi k/h\), \(k\ne0\), by the aggregate real spectral identity. Therefore \(h\sum_{n\in\mathbb Z}w_i(x-nh)=1\) almost everywhere by Fourier series, and likewise after reflection. Far enough to the right the one-sided periodizations defining \(S_{i,L},S_{i,R}\) equal these full periodizations by compact support. Thus all reference shoulders already reach the exact plateau in finite distance and attain (1). The covers, as convolutions of compactly supported bounded windows with step-plus-\(L^2\) profiles, are continuous, yielding every required lag.
