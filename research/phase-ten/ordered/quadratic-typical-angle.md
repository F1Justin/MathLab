# An explicit typical density and physical-row sign count at cutoff two

For \(0<y<\pi\) set
\[
 x(y)=\log(y/\sin y),\qquad
 a(y)=1+x(y)-y\cot y,\qquad
 \theta(y)=\arctan\frac{y}{x(y)} .
\]
Then \(a\) runs increasingly from zero to infinity, \(\theta\) runs decreasingly from \(\pi/2\) to zero, and the typical Gamma law at cutoff two satisfies
\[
              \nu_2\{0<|s|\le1/a(y)\}=2\theta(y)/\pi .
\]
Its density on the whole negative half-line is positive. The physical polynomials satisfy \(\lim_{\kappa\to\infty}\limsup_{n\to\infty}N_{n,2,\kappa}/\lfloor n/2\rfloor=0\), where \(N\) counts actual nonreal roots with multiplicity.

Write \(Y_2(w)=e^w-1-w\). At a negative real target \(-a,\ a>0\), there are no real preimages, by \(e^x\ge1+x\). For a preimage \(w=x+iy\) in the upper half-plane the imaginary equation gives \(q=e^x=y/\sin y\ge1\). The real part is \(q\cos y=1+\log q-a\), hence
\[
      y^2=q^2-(1+\log q-a)^2,\qquad
      |w|^2=q^2-2(1-a)\log q-(1-a)^2 .
\]
Both expressions increase strictly with \(q\ge1\). For the first use \(q^2\ge1+\log q\); the second has derivative \(2q-2(1-a)/q>0\). There is just one upper root with \(0<y<\pi\), since
\[
     a'(y)=\frac{(1-y\cot y)^2+y^2}{y}>0
\]
and the endpoint limits of \(a(y)\) are zero and infinity. Every other upper root has \(y>2\pi\) by \(\sin y>0\). Therefore the displayed branch and its conjugate are the unique pair of smallest-modulus roots at every negative mark \(s=-1/a\). They are simple since \(Y_2'=e^w-1=0\) implies \(w\in2\pi i\mathbb Z\), incompatible with a negative real target.

The sign of \(\theta'(y)\) is the sign of \(x-yx'\), which starts at zero and has derivative \(-yx''<0\), since \(x''=\csc^2y-1/y^2>0\). As \(y\downarrow0\), \(x\sim y^2/6\) and \(\theta\to\pi/2\); as \(y\uparrow\pi\), \(x\to\infty\) and \(\theta\to0\). The jump of the least-modulus potential at this transverse pair has mass \((2/\pi)|d\theta|\), which integrates to one. This proves the distribution and exact support.

Two independent finite-row arguments give the iterated nonreal fraction. First, the [bounded-shape theorem](quadratic-bounded-shapes.md) states that for each finite \(K>0\) some \(N(K)\) makes every original row \(R_{n,2}^{(\kappa)}\) simple and negative-rooted for \(0<\kappa\le K,\ n\ge N(K)\). Thus for each fixed \(\kappa\), the inner nonreal count actually vanishes eventually.

Second, on each \(0<y_1\le y\le y_2<\pi\), the principal pair is uniformly separated from every other root, is simple, and its angle has nonzero derivative of fixed sign. At the physical mark \(\kappa s\), \(s=-1/a(y)\), the true denominator is \(1-w/\kappa-sY_2(w)\). For all sufficiently large finite \(\kappa\) the pair and its first derivative persist uniformly, by the implicit theorem and the gap on a compact interval. At each such fixed \(\kappa\), the two-singularity expansion of the coefficient of the denominator to exponent \(-\kappa\) has nonvanishing conjugate amplitudes. The resulting alternating signs give at least \(n|\theta_\kappa(y_2)-\theta_\kappa(y_1)|/\pi-O_\kappa(1)\) distinct real roots on that interval. Divide by \(\lfloor n/2\rfloor\), take \(n\to\infty\), then \(\kappa\to\infty\), and exhaust \((0,\pi)\). The lower real fraction tends to one. This second proof counts genuine roots directly from the limiting pair, independently of the fixed-shape eventual theorem. [Uniform two-branch sign argument](high-cutoff-typical-pareto.md)
