# Nonnegative autocorrelation forces a strict exponential loss in the exterior moment

There exist constants \(e_0,d>0\), \(d<\rho\), and \(R_0\) with the following property. Let \(V\) be real, even and integrable, supported on \([-R,R]\), with \(B=V*V\ge0\) almost everywhere. Then
\[
  R\ge R_0,\quad \int_{-1}^1|B-A|\le e_0
       \quad\Longrightarrow\quad T=\int_1^{2R}xB(x)\,dx\ge e^{-(\rho-d)R}.          \tag{1}
\]
Thus every normalized complete single-even WT witness satisfies \(\Delta\ge c e^{-(\rho-d)R}\) for large support radius \(R\), and \(\liminf_{\Delta\to0}v/\log(1/\Delta)\ge2/(\rho-d)\) for the normalized declared width. The stability bound \(\int_{-1}^1|B-A|\le55\sqrt\Delta\) ensures the fixed error threshold for every sufficiently small \(\Delta\); the [unconditional moment slack](../../phase-nine/wt/moment-cost.md) gives \(\Delta\ge4T/3\). The [half-height full construction](half-height-endpoint.md) attains moment exponent \(\rho/2\) in window radius. The optimal exponent between these two rates is open. In the signed relaxation the sharp moment scale for small enough interior error is \(R^{-1/2}e^{-\rho R}\). [Signed lower bound and matching example](adaptive-band-moment.md)

## Local recovery of a moving reference root

Otherwise choose a sequence with \(R\to\infty\), \(e=\int_{-1}^1|B-A|\to0\), and \(T\le e^{-\rho R+o(R)}\). Write \(C_R(z)=\int_{-1}^1B(x)e^{-izx}dx\). Fix \(h>\rho\) below the next ramp zero height. The difference \(C_R-\widehat A\) and its first two derivatives on \(0\le\operatorname{Im}z\le h\) are \(O(e)\), uniformly in the real part. For fixed \(0<a<\rho\) put \(M=c_0(e+e^{-aR})^{-1/2}\) with \(c_0>0\) sufficiently small. Then \(M\to\infty\). As in the [expanding frequency interval](band-limited-moment.md), \(|\widehat A(z)|\ge c(1+|\operatorname{Re}z|)^{-2}\) away from two small disks, so in \([-M,M]+i[0,h]\) the only zeros of \(C_R\) are simple, at \(z_R=u_R+iv_R\) and \(-\overline{z_R}\), with \((u_R,v_R)\to(y,\rho)\). Choose the branch \(g_R=\sqrt{C_R}\) positive on the real base and slit upwards. After a possible common sign change of \(V\),
\[
   |\widehat V(x)-g_R(x)|\le C(1+|x|)T\qquad(|x|\le M),\qquad
                      \|\widehat V\|_\infty\le C
\]
on the real axis. In fact \(g_R(x)\ge c/(1+|x|)\) on the base, and \(|\widehat V^2-C_R|\le2T=o(M^{-2})\). On the full line \(|\widehat V|^2\le\|B\|_1\le C\).

Choose a real even nonnegative smooth probability density \(\psi\) of small support radius \(b_0\) whose Fourier transform has no zeros in a fixed neighborhood of the two branch points. Let \(\phi_R\) be its convolution with \(J=\lceil KR\rceil\) uniform probability densities of support radius \(1/M\). Set
\[
  f_M(z)=\sin(z/M)/(z/M),\quad \widehat\phi_R=\widehat\psi f_M^J,\qquad
  F=V*\phi_R,\qquad
  \widehat S=g_R\widehat\phi_R\,\mathbf1_{[-M,M]}.
\]
In particular \(F,S\) are real and even, and \(F\) is supported in \([-R-b_R,R+b_R]\) with \(b_R=b_0+J/M=o(R)\). Also \(F*F=B*\phi_R*\phi_R\ge0\). The supremum of \(|f_M|\) on the complement of the real band and the two vertical sides up to height \(h\) is bounded by a fixed \(q<1\), exactly as in the [compact box filter estimate](adaptive-band-moment.md). Fix \(D>10(1+h)\), then choose \(K\) so that \(q^J\le e^{-2DR}\). Fourier inversion and Plancherel give
\[
        \|F-S\|_\infty+\|F-S\|_2\le C(T+e^{-DR})
                                    \le e^{-\rho R+o(R)}.                     \tag{2}
\]
The fixed \((1+|x|)\widehat\psi(x)\) is integrable and square integrable and \(|f_M|\le1\) on the real line. The identity \(\widehat S^2=C_R\widehat\phi_R^2\mathbf1_{[-M,M]}\), with \(\sup_{\mathbb R}|C_R|\le C\), likewise gives
\[
 \|S*S-(B\mathbf1_{[-1,1]})*\phi_R*\phi_R\|_\infty\le C e^{-DR}.          \tag{3}
\]
The central convolution on the right is supported inside \([-1-2b_R,1+2b_R]\). Also \(\|F\|_\infty\le C\) by Fourier inversion, hence \(\|F\|_1=O(R)\).

## The moving cuts

Fix \(b>0\) small enough that both slit segments of length \(2b\) are contained in the two disjoint zero disks and \(v_R+2b<h\). Deformation of the finite integral for \(S(p)\), \(p\ge0\), up to \(v_R+b\) gives
\[
 S(p)=2e^{-v_Rp}\operatorname{Re}\!\left[e^{iu_Rp}
      \int_0^b s^{1/2}D_R(s)e^{-sp}\,ds\right]
       +O\big(e^{-(v_R+b)p+o(R)}+e^{-DR}\big).                         \tag{4}
\]
The vertical sides cost \(O(q^J)\); the top costs the first error since \(|f_M(x+it)|^J\le e^{hJ/M}=e^{o(R)}\), \(|g_R|\le C\), and \(\widehat\psi\) has uniform integrable strip decay. On a fixed complex neighborhood of \([0,b]\), \(D_R(s)\) is the product of \(f_M(z_R+is)^J\) and a uniformly nonvanishing analytic function with bounded first derivative and bounded modulus. Indeed the analytic nonzero square root of \(C_R(z)/(z-z_R)\) has these bounds on the zero disk, after shrinking the disk, from uniform convergence to the corresponding simple zero factor of \(\widehat A\). The factor \(\widehat\psi\) has the same properties locally. The other slit gives the conjugate term by reality and evenness. On that fixed neighborhood \(|\log f_M|+|(\log f_M)'|=O(M^{-2})\); consequently
\[
 \sup (|D_R|+|D_R|^{-1})\le e^{o(R)},\qquad
 |D_R(s)/D_R(0)-1|\le C(1+J/M^2)s\,e^{C(1+J/M^2)s}\quad(0\le s\le b).   \tag{5}
\]
In particular (4) bounds \(e^{v_R|p|}|S(p)|\) by \(e^{o(R)}\) for \(|p|\le2R+o(R)\). For \(p/R\) in a compact subset of \((0,2)\), integration of (5) against \(e^{-sp}s^{1/2}\) gives
\[
 e^{v_Rp}S(p)=p^{-3/2}
     \big(c_R e^{iu_Rp}+\bar c_R e^{-iu_Rp}+o(|c_R|)\big),\qquad
 c_R=\Gamma(3/2)D_R(0),\quad e^{-o(R)}\le |c_R|\le e^{o(R)}.            \tag{6}
\]
The relative error of the integral is \(O((1+J/M^2)/p)=o(1)\); the remainders in (4) are exponentially smaller than its main scale.

## Transfer of the alternating moments

We give the parameters for applying the [phase-nine moment extraction and Gaussian propagation](../../phase-nine/wt/strict-loss.md), whose scalar inequalities are independent of the specific root. Put \(h_R=\pi/u_R\), \(N=\lceil(R+b_R)/h_R\rceil\), \(X=Nh_R=R+o(R)\), and
\[
 P_N(w)=\int_{-X}^Xe^{(v_R-iu_R)t}F(t)e^{-w(X-t)}dt .
\]
Its modulus on \(\operatorname{Re}w\ge0\), and the total variation of its defining weighted measure, are \(\le e^{o(N)}\). This follows from (2), (4), and \(v_RX-\rho R=o(R)\). At \(x=X+(m+\theta)h_R\), \(N/4\le m\le3N/4\) and \(\theta=0,1/2\), every \(x-t\ge X/4\) on the support of \(F\). Insert (4) into \(S*F(x)\). After division by \(e^{-v_Rx}\) the shifted-line error is \(e^{-bX/4+o(N)}\) by the weighted measure bound. The vertical error is \(O(e^{-DR+v_Rx}\|F\|_1)\). By (3), \(S*S(x)=O(e^{-DR})\) here. By (2), \(|(F-S)*(F-S)(x)|\le e^{-2\rho R+o(R)}\). Since \(x\le 7X/4+O(1)\), all of these errors after division by \(e^{-v_Rx}\) are \(O(e^{-cN})\) for a fixed \(c>0\). Using \(F*F=2S*F-S*S+(F-S)*(F-S)\ge0\) gives
\[
 (-1)^{N+m}\mu_m^{(\theta)}\ge-e^{-c'N},\qquad
 \mu_m^{(\theta)}=\int_{e^{-h_Rb}}^1 \omega_R(t)t^m H_N^{(\theta)}(t)dt ,
\]
where \(s=-\log t/h_R\), \(\omega_R=s^{1/2}/(h_Rt)\) and \(H_N^{(\theta)}=t^\theta\operatorname{Re}(e^{i\pi\theta}D_R(s)P_N(s))\).

The analytic step in the cited proof gives \(\sup_J |P_N|\le e^{-c_1N}\) on a fixed nondegenerate \(J\subset(0,b)\). Its uniform hypotheses can be checked directly. The weights have uniformly bounded integrals because \(h_R\to\pi/y>0\). The functions \(H_N\) have modulus \(e^{o(N)}\) on the real intervals and on a fixed complex disk about each fixed interior point of the limiting interval, by (5), \(\operatorname{Re}s>0\) and analytic reflection. Binomial averaging of order \(\lfloor N/8\rfloor\) then gives \(|\mu_m^{(\theta)}|\le e^{-c_2N}\) for \(N/3\le m\le2N/3\), as the factor \(((1-t)/2)^{\lfloor N/8\rfloor}\) and the weight of the central binomial term are independent of the moving lower endpoint. Choose the same fixed small \(\ell\) and \(t_*=(1+2\ell)^{-1}\) in the limiting interior. The normalized weight \(t^{\lceil N/2\rceil}(1-t)^{\lceil\ell N\rceil}\) is exponentially concentrated near \(t_*\) uniformly on the moving intervals. The Taylor polynomial argument on a fixed disk gives \(\int\omega_R K_N|H_N|^2\le e^{-c_3N}\) with that normalized weight \(K_N\), exactly as in the cited proof. On a fixed smaller interval \(\omega_R\) is bounded below and Cauchy's derivative bound is \(e^{o(N)}\), so both \(H_N^{(0)},H_N^{(1/2)}\) are exponentially small there. The image under \(t\mapsto-\log(t)/h_R\) contains a common fixed nondegenerate \(J\), and division by \(D_R\) there only costs \(e^{o(N)}\) by (5).

The same positive harmonic barrier \(\int_J\log|(z+t)/(z-t)|dt\) on the slit right half-plane gives \(\sup_{|s|\le3}|P_N(1+is)|\le e^{-c_4 X}\) for a fixed \(c_4>0\). Consequently the pairing of \(q_X(v)=e^{(v_R-iu_R)(X-v)}F(X-v)\mathbf1_{[0,2X]}(v)\) with a Gaussian of mean and variance \(\lambda X\) is exponentially small for fixed \(0<\lambda<\min(1/4,2c_4/3)\). Indeed on the inversion line \(1+is\) the Gaussian weight has modulus \(e^{(3-s^2)\lambda X/2}\). Outside \(|s|\le3\) use the subexponential transform bound and integrate the Gaussian tail.

On \(|v-\lambda X|\le\lambda X/2\) let \(p=X-v\). Replacing \(F(p)\) by \(S(p)\) after multiplication by \(e^{v_Rp}\) costs \(e^{-c_5X}\) by (2). The omitted Gaussian region also costs exponentially little by the total variation bound. Equation (6) now gives the same pairing as
\[
            ((1-\lambda)X)^{-3/2}(c_R+o(|c_R|)).
\]
Indeed replacing \(p^{-3/2}\) by its central value costs a relative \(O(X^{-1/2})\) by the Gaussian first absolute moment. The Gaussian average of the second oscillation has modulus \(e^{-2u_R^2\lambda X}\), uniformly exponentially small since \(u_R\to y>0\). By (6) the resulting expression cannot be exponentially small. This contradicts the assumed sequence. The negation of (1) would provide such a sequence by taking \(e_0,d\downarrow0\) and \(R_0\to\infty\), completing the proof.

## Mass required at distant lags

The argument actually gives \(\int_{|x|>1} B(x)\,dx\ge e^{-(\rho-d)R}\), with the same form of uniform quantifiers and possibly different constants. Indeed this exterior mass bounds \(\sup_{\mathbb R}|\widehat V^2-C_R|\), and it can replace \(T\) in the contradiction sequence and in (2). Every subsequent estimate uses that real-frequency error and (3). In particular every nonnegative moment with weight at least one outside the unit interval inherits an exponential loss.

Suppose additionally \(\int B=1\) and \(e\le e^{-\kappa R}\) for fixed \(\kappa>0\). For each fixed \(0<\alpha<\min(1,\kappa/\rho)\) there are \(d_\alpha>0,R_\alpha\) (also depending on \(\kappa\)) such that
\[
        \int_{|x|>\alpha R}B(x)\,dx\ge e^{-(\rho-d_\alpha)R}
                                             \qquad(R\ge R_\alpha).            \tag{7}
\]
The half-height construction supplies examples for every \(\kappa<\rho/2\). For \(\kappa>\rho-d\) the first exterior mass bound already excludes normalized sequences at arbitrarily large radii since that exterior mass is at most \(e\).
To see this, choose the strip height \(h>\rho\) below the next zero with \(\alpha h<\kappa\). The mass outside one is \(1-\int_{-1}^1B=\int_{-1}^1(A-B)\le e\), by nonnegativity and mass normalization. Replace the central density throughout the proof by \(B\mathbf1_{[-\alpha R,\alpha R]}\), for \(\alpha R>1\). On the strip its transform differs from \(\widehat A\) by at most \(e^h e + e^{\alpha hR}e\); this is exponentially small. Its first two derivative differences cost at most an additional \((\alpha R)^2\), still exponentially small. Thus the same pair of simple zeros exists on a growing frequency interval, using this upper estimate in the definition of \(M\). The real-axis error of the full square is bounded by precisely the left side of (7). Were (7) false along a critical sequence, the filtered root would satisfy (2). In (3) the central comparison is now supported through \(\alpha R+2b_R\). Every sampled lag is at least \(5X/4\), which exceeds that support for large \(R\). These are the only two uses of the central density; (4)–(6), alternating extraction and the Gaussian contradiction apply. Consequently for normalized windows in this regime the one-sided cost moment satisfies \(T\ge(\alpha R/2)e^{-(\rho-d_\alpha)R}\).

## Every signed optimum must have a negative exterior band

Drop the sign condition on \(B\) and put \(T_{\rm abs}=\int_1^{2R}x|B(x)|dx\). For every fixed \(\alpha,\eta>0\) there exist \(d,e_0>0,R_0\) such that \(R\ge R_0\) and \(e\le e_0\) imply
\[
       T_{\rm abs}\ge e^{-(\rho-d)R}\qquad\text{or}\qquad
       M_-(R,\alpha):=\int_R^{(1+\alpha)R}\max(0,-B(x))dx
                                 \ge e^{-(\rho+\eta)R}.                   \tag{8}
\]
Thus along every sequence with \(R\to\infty\), \(e\to0\), and \(T_{\rm abs}\le e^{-\rho R+o(R)}\), each fixed relative exterior band has \(-\log M_-(R,\alpha)/R\to\rho\). The upper mass bound needed for this limit follows from \(M_-\le T_{\rm abs}/R\). In particular, every sequence attaining the signed relaxed moment rate exhibits negative values beyond its support radius, within any fixed relative enlargement of that radius.

Suppose (8) fails along a critical sequence with \(e\to0\), \(T_{\rm abs}\le e^{-\rho R+o(R)}\), \(M_-\le e^{-(\rho+\eta)R}\). The real-frequency comparison, filter, reference root, (2)–(6) and subexponential weighted measure all hold with \(T_{\rm abs}\). Pick fixed \(c>0\) with \(4c<\min(\alpha,1,\eta/\rho)\). Use the same lattice and phase samples, now at \(cN\le m\le3cN\) instead of \(N/4\le m\le3N/4\). The smoothing probability \(\phi_R*\phi_R\) has support radius \(2b_R=o(R)\) and supremum at most \(\|\psi\|_\infty\). For every such lag \(x\), the entire translated support lies in \([R,(1+\alpha)R]\) for large \(R\). Therefore \(F*F(x)\ge-\|\psi\|_\infty M_-\). After multiplication by \(e^{v_Rx}\) this new error is \(O(e^{-c_1R})\) since \(3c\rho<\eta\). In the other three errors one has \(x-t\ge cX\) on the support of \(F(t)\) and \(x\le(1+3c)X+O(1)<2X\) with a fixed margin. The alternating inequalities thus persist throughout the new range.

Use binomial order \(\lfloor cN/4\rfloor\) in windows centered at \(3cN/2\le m\le5cN/2\); all indices stay within the new range. This gives fixed exponential decay of those moments. In the localization step replace the central power \(\lceil N/2\rceil\) by \(\lceil2cN\rceil\). The maximizing point of \(2c\log t+\ell\log(1-t)\) is \(2c/(2c+\ell)\). It lies in the limiting interval for sufficiently small fixed \(\ell>0\), and the negative of the maximum tends to zero as \(\ell\downarrow0\). Choose \(\ell\) there and then the Taylor degree fraction small enough that all expanded moment indices lie inside \([3cN/2,5cN/2]\). This supplies the same exponentially small transform on a fixed real interval. The harmonic propagation and central Gaussian test use only that interval and the subexponential bound, hence give the same contradiction. This establishes (8).
