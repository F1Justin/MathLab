# Marked interlacing up to the ordinary insertion scale

Fix \(j\ge4\) and write \(r=j-1\). There are \(c_j>0\) and \(n_j\) such that, for \(n\ge n_j,\ r\le e\le n,\ 0<\eta\le1\),
\[
 \frac{e+1}{n}\le c_j,\qquad
 \frac{\eta(e+1)^{j-1}}{n^{j-2}}\le c_j
 \quad\Longrightarrow\quad
              U_{n-r,e-r,\eta}\prec U_{n,e,\eta}.                    \tag{1}
\]
Both rows have only simple negative roots. Each upper root increases strictly with \(\eta\) throughout the stated activity interval. In particular at full activity the four-threshold result includes \(e\le c n^{2/3}\), and at threshold \(j\) the exponent is \(1-1/(j-1)\). The constants here are existential.

Here \(U\) is the partition generating polynomial that marks every block of size at least \(j\) by \(t\) and gives an entirely eligible block of size \(r\) weight \(1-\eta+\eta t\). Other blocks have weight one. We use the [finite small-activity starting theorem](exact-first-activity.md), the [ordinary sign comparisons](growing-tags.md), and the [matching variance and finite-edge results](matching-variance-tags.md). The two integration variables in the proof have different origins. One is the angle of the coefficient contour and one is the radial variable in the exact Gamma integral for marking eligible blocks. Both move when many labels are eligible.

It suffices to exclude sequences of first failures with \(n\to\infty,\ e/n\to0,\ \eta(e+1)^r/n^{r-1}\to0\). A failure for every choice of \(c_j,n_j\) would furnish such a sequence. Bounded \(e\) is covered by the fixed-tag theorem for \(0<\eta\le1\), so take \(e\to\infty\). For each \(n,e\) the cited starting theorem gives strict interlacing at all sufficiently small positive activities, since \(n\ge2e+2rj\) eventually and the ordinary rows already strictly interlace. Leading coefficients are positive and degrees fixed for positive activity. Constant terms are positive since the all-singleton partition has weight one and \(0<\eta\le1\). By continuity a first failure occurs at a repeated upper root or a common negative root. In fact before failure every two consecutive lower roots have an upper root between them, forcing any first repeated lower root to be common. All estimates below use the activity at this first failure or a smaller one on the same path.

Write \(n=jN+s,\ 0\le s<j,\ m=\lfloor e/r\rfloor,\ A=1/(j+1)\), and put
\[
 h=\frac{j!\eta}{j^rN^{j-3}},\quad
 a_1=\binom er,\quad D=a_1h=o(n),\quad
 t=-\frac{j!N^{j+1}}{x^j},\quad
 \lambda=\frac{h}{x},\quad q=a_1\lambda .
 \tag{2}
\]
Thus \(x>0\) at a possible loss. The [matching polynomial](label-activity.md) is
\(J_e(y)=\sum_{\ell=0}^m a_\ell y^\ell=\prod_i(1+b_i y)\), where \(a_\ell=(e)_{\underline{r\ell}}/((r!)^\ell\ell!)\), \(b_i>0\), and \(\sum b_i=a_1\). Write
\[
 \theta=\pi/j,\quad G=\sum_i\frac{\lambda b_i}{(1+\lambda b_i)^2},
 \qquad H_e(y)=yJ'_e(y)/J_e(y).
\]

## The two moving saddles

Consider \(x=o(n)\), \(x+G\to\infty\). Then \(|t|/n\to\infty\), \(G\le m/4=o(n)\). Set \(Q=1+x+G\). Choose the integer \(k\) nearest to \(\Re H_e(\lambda e^{-i\theta})\), using either nearest integer at a tie. It belongs to \([0,m]\), since the real part of each summand is between zero and one. Hold this integer fixed when differentiating at the chosen point. Define
\[
 n_0=n-rk,\quad \bar N=n_0/j,\quad
 R=(j!\bar N/|t|)^{1/j},\quad X=\bar N R,\quad
 \lambda_0=\eta(1+|t|)R^r/n_0^r,\quad L(y)=y^{-k}J_e(y).
\]
In particular \(X/x\to1,\ R=o(1)\), and
\(\lambda_0/\lambda=(jN/n_0)^r(\bar N/N)^{r/j}(1+1/|t|)=1+O_j((e+1)/n+1/|t|)\).
The [exact Gamma formula](diverging-density-tags.md) now reads
\[
 U_{n,e,\eta}(t)=(\eta(t-1))^k n_0!\,[z^{n_0}]
   e^{S(z)+tT_j(z)}
       \mathbb E L\big(\eta(t-1)z^r/T^r\big),\quad
              T\sim{\rm Gamma}(n_0+1,1).
 \tag{3}
\]
Laurent powers are allowed inside this coefficient operator. Term \(\ell\) gives precisely the factorial \((n-r\ell)!\), including when \(\ell<k\).

Use \(u=z\{j!T_j(z)/z^j\}^{1/j}\), \(z=\psi(u)\), \(M(u)=u/\psi(u)=1+(A/j)u+O(u^2)\), and \(K(u)=e^{S(\psi(u))}\psi'(u)M(u)\), with \(S=\sum_{i=1}^{j-1}z^i/i!\). These functions and their required logarithms are analytic near zero and \(M(0)=K(0)=1\). For each \(\omega^j=-1\), put \(u=R\omega e^{i\phi},\ |\phi|\le\pi/j,\ T=n_0 e^v\). Up to one nonzero real factor common to all directions, the row is
\[
 \sum_{\omega^j=-1}\omega^{-n_0}
 \iint e^{B(\phi,v)}M(u)^{n_0}K(u)e^v L(y)\,d\phi\,dv,\qquad
 \begin{split}
 B&=\bar N(e^{ij\phi}-1-ij\phi)+n_0(v-e^v+1),\\
 y&=\lambda_0\omega^{-1}e^{ir\phi-rv}M(u)^{-r}.
 \end{split}                                                        \tag{4}
\]
The sign in the formula for \(y\) uses \(r=j-1\) and \(t-1<0\).

For the two directions \(\omega_\pm=e^{\pm i\theta}\), choose the local logarithm
\(P_\omega=n_0\log M(u)+\log K(u)+v+\log L(y)\) on a small fixed complex bidisk about zero. It exists because \(y\) stays in a fixed sector strictly separated from the negative axis. Its first, second and third derivatives are \(O_j(Q)\) there, uniformly in the sequence. Indeed, for \(p_i=\lambda_0 b_i,\ w_i=p_i/(1+p_i)^2\), write \(G_0=\sum_iw_i\asymp G\). Every fixed positive logarithmic derivative of \(H_e\) is \(O_j(G)\) on the slightly enlarged sector and annulus \(|y|\asymp\lambda_0\). This follows termwise from \(y b_i/(1+y b_i)\), whose derivatives of positive order are \(O_j(\min(p_i,p_i^{-1}))\). Also \(H_e(\lambda_0/\omega_\pm)-k=O_j(1+G)\): the imaginary part is \(O_j(G)\), the real center changes by \(O_j(G|\log(\lambda_0/\lambda)|)\), and the rounding costs at most \(1/2\). Thus first derivatives of \(\log L\) cost \(O_j(1+G)\). Derivatives of \(n_0\log M(u)\) cost \(O_j(X)\).

The analytic phase \(B+P_\omega\) has a critical point \(z_\omega=(\phi_\omega,v_\omega)\) with \(|z_\omega|=O_j(Q/n)\). Indeed \(\nabla B(0)=0,\ B''(0)=-n_0\operatorname{diag}(j,1)\). The mapping \(z\mapsto z+n_0^{-1}\operatorname{diag}(j^{-1},1)\nabla(B+P_\omega)(z)\) maps a ball of radius \(C_jQ/n\) into itself and has derivative \(O_j(Q/n)\) there. At its fixed point
\[
 (B+P_\omega)(z_\omega)=P_\omega(0)+O_j(Q^2/n),\qquad
 (B+P_\omega)''(z_\omega)=-n_0\operatorname{diag}(j,1)+O_j(Q).
 \tag{5}
\]
The implicit function theorem gives local analytic dependence when \(k\) is held fixed.

The contribution of the leading direction is
\[
 C_\omega(1+o(1)),\qquad
 C_\omega=\omega^{-n_0}\frac{2\pi}{n_0\sqrt j}
                 \exp((B+P_\omega)(z_\omega)),\qquad C_-=\overline{C_+}.
 \tag{6}
\]
To see this on a sufficiently small fixed real square about zero, shift each of its contours through the corresponding coordinate of \(z_\omega\). The connectors have a loss \(e^{-c_j n+O_j(Q)}\) relative to \(e^{\Re P_\omega(0)}\). On any connector at least one real coordinate stays at a fixed distance from zero, the imaginary translations are \(O(Q/n)\), and the other real coordinate is inside the square up to \(o(1)\). The integral on the translated square has no linear term. On it the real part of the quadratic and cubic remainder, relative to the critical value and along real displacements \(w\), is bounded above by \(-c_j n|w|^2\), by (5) and the \(O_j(n)\) third derivative bound. Dilating by \(\sqrt{n_0}\) and using dominated convergence gives the prefactor in (6). In particular the error remains relative even when the critical value differs from the real-center value by an unbounded amount.

## The remaining directions and the two derivatives

Put \(d_i=|1+p_i e^{-i\theta}|\asymp_j 1+p_i,\ V_*=\lambda_0^{-k}\prod_i d_i\) and \(k_i=\Re(p_i e^{-i\theta}/(1+p_i e^{-i\theta}))\). On the small real square let \(d=ir\phi-rv-r\log M(u)\), so \(|d|\le C_j(|\phi|+|v|+R)\). In each other direction
\[
 \frac{|1+p_i/\omega|}{d_i}\le e^{-c_jw_i},\qquad
 \left|\frac{d}{dd}
  \frac{e^{-k_i d}(1+p_i e^d/\omega)}{d_i}\right|\le C_j w_i .
 \tag{7}
\]
The squared moduli in the first inequality differ by \(2p_i(\cos\theta-\Re\omega)\). The second follows from \(k_i=O_j(p_i/(1+p_i))\) and \(1-k_i=O_j(1/(1+p_i))\), uniformly for bounded small complex \(d\). Thus the perturbed modulus is at most \(\exp(-c_j w_i+C_jw_i|d|)\). For a leading direction the same statement holds with gap zero. The residual factor after multiplying is \(\exp[(\sum_i k_i-k)\Re d]\), with \(|\sum_i k_i-k|\le 1+C_jG|\log(\lambda_0/\lambda)|\). For the ordinary part,
\[
 n_0\log|M(R\omega e^{i\phi})|
       = AX\Re\omega +O_j(XR+X|\phi|).
\]
In the leading direction \(\Re P_+(0)=\log V_*+AX\cos\theta+O_j(QR)\), by analytic variation of \(\log L\) in its sector from \(y=\lambda_0/\omega_+\). For every other direction the integral on the small square, normalized by \(|C_+|\), is consequently
\[
        O_j\!\left(\exp[-c_j(X+G)+O_j(QR+Q^2/n+1)]\right)=o(1).
 \tag{8}
\]
Here the integral of \(\exp[-c n(\phi^2+v^2)+C_j Q(|\phi|+|v|)]\) contributes at most \(C_j n^{-1}\exp(C_jQ^2/n)\). This order-\(G\) estimate for the variation of the factors is needed when most of the eligible blocks are already present.

The outer tails, for any direction, have relative size \(e^{-c n+o(n)}\). Indeed \(J_e(\lambda_0)/\prod_i d_i\le C_j^m\). Expand \(L(y)\) termwise in the Gamma integral on \(|v|\) outside a fixed small interval. For \(d'=r(\ell-k)\) the full positive moment has ratio
\[
 \frac{n_0^{d'}(n_0-d')!}{n_0!}\le\exp(C_j(e+1)^2/n)
\]
by its factorial product, also for negative \(d'\). The Gamma law after this shift has shape \(n_0-d'+1=n+O(e)\). Its probability outside that interval in \(v=\log(T/n_0)\) is \(O(e^{-c n})\) by exponential Markov bounds. On \(|\phi|\) outside a fixed small interval \(\Re[\bar N(e^{ij\phi}-1)]\le-c_j n\) all the way to the endpoints \(\pm\pi/j\); the same complete moments suffice. Uniformly on the real arcs the remaining factors and their changes in the individual powers are at most \(\exp(C_j(X+eR+1))\) relative to the corresponding positive coefficient sum. Since \(e,X=o(n)\), this proves the tail bound after (5). The real factor converting the Gamma integrand in (4) to a probability or back grows at most polynomially in \(n\) by Stirling.

At a zero we may subtract any real scalar from a logarithmic derivative multiplier in (4). Put \(y_c=(\lambda_0/\omega_+)M(R\omega_+)^{-r}\), \(\widehat K=\Re H_e(y_c)\). The centered activity multiplier is \(H_e(y)-\widehat K\), since the activity factor extracted in (3) restores the \(k\) removed from \(L\). On the two leading saddles its value in (6) is
\[
          \mp i\sin\theta\sum_i\frac{p_i}{d_i^2}+o(G).
 \tag{9}
\]
Indeed \(\Im H_e(\lambda_0 e^{-i\theta})=-\sin\theta\sum_i p_i/d_i^2\). The move to \(y_c\) costs \(O_j(GR)\); the move to the true saddle or a bounded number of Gaussian widths costs \(O_j(G(Q/n+n^{-1/2}))\). Throughout the small leading bidisk the multiplier and its derivatives are \(O_j(G)\), by centering and the derivative bounds for \(H_e\). The same translated Gaussian integration therefore has error \(o(G|C_+|)\) after this insertion.

To retain the factor \(G\) in (8), expand \((H_e-\sum_i k_i)L\) as a sum of products with one factor \(1+b_i y\) replaced by \((1-k_i)b_i y-k_i\). Its normalized absolute value is \(O_j(w_i)\), as in (7). Removing that factor loses at most \(c_j/4\) from the exponent gap. The residual scalar \(\sum_i k_i-\widehat K\) costs \(O_j(G R)\). This gives \(o(G|C_+|)\) in every other direction. On the far tails the coefficient multiplier costs at most \(2e\), which suffices if \(G\) is bounded below. If \(G\to0\) in the present range, \(x\to\infty\), \(\lambda=h/x\to0\), and \(q\to0\). In fact \(q\to\infty\) together with \(m/\lambda\to\infty\) would give \(G\to\infty\) by the [mode estimate](matching-variance-tags.md); if \(q\) stays bounded, \(\max_i b_i\le C_j e^{r-1}\) gives \(\max_i\lambda b_i=O_j(q/e)\), so \(G\sim q\). Then \(k=0\), \(\widehat K=O_j(q)\); using \(a_\ell\le a_1^\ell/\ell!\), the centered absolute coefficient sum is \(O_j(q)e^{C_jq}\) including the \(M(u)^{-r\ell}\) variation on the real arcs. The Gamma tail estimates above now retain \(G\) even for arbitrarily small positive \(\eta\).

For the physical Euler derivative \(x\partial_x\) at fixed activity the common scalar in (4) drops out at a zero. The multiplier equals
\[
 Z(u,y)= n_0\,\frac{uM'}M +\frac{uK'}K
       +(H_e(y)-k)\left(-1+\frac{j}{1+|t|}-r\frac{uM'}M\right).
 \tag{10}
\]
Subtract \(\Re Z(R\omega_+,y_c)\). At the upper real-center point the imaginary part is
\[
          AX\sin\theta+\sin\theta\sum_i p_i/d_i^2+o(x+G).
 \tag{11}
\]
Here \(n_0 uM'/M=AX\omega_++O_j(XR)\), \(uK'/K=O_j(R)\), \(H_e(y_c)-k=O_j(1+G)\), and \(R+1/|t|\to0\). The multiplier at the lower point is its conjugate. Its first derivatives on the leading bidisk are \(O_j(Q)\). The Gaussian and center-shift errors are \(o(Q|C_+|)\), and the nondominant products obey (8) with an additional \(O_j(Q)\) by the same one-factor expansion. The far coefficient tails have at most an extra \(O_j(x+e+1)\), absorbed by their exponential loss.

At an actual upper zero (6) and (8) give \(\Re(C_+/|C_+|)=o(1)\), hence \(|\Im(C_+/|C_+|)|=1+o(1)\). Formula (9) gives a nonzero activity derivative there since \(\sum_i p_i/d_i^2\asymp G>0\). By
\(\partial_\eta U=\binom er(t-1)U_{n-r,e-r,\eta}\)
the lower row cannot vanish there. Formula (11) similarly gives a nonzero physical derivative, excluding a repeated upper root. This treats every \(x=o(n)\) with \(x+G\to\infty\).

## Compact regimes and the saturated edge

Suppose \(x+G\) stays bounded. Pass to subsequences with limits in the extended positive ray. If \(x\to x_0>0\), then \(m/\lambda\to\infty\) because \(h=O_j(N^{-(j-3)})\). Thus \(q\) is bounded by the variance mode estimate. In particular \(D=xq\) is bounded, and the [compact bilateral transfer](critical-density-edge.md) excludes a multiple or common root at this location. At \(D\to0\) use the pure exponential sections in the same argument; neighboring sections have no common nonzero zero.

If \(x\to0\) with \(q\) bounded, the [two-small-variable proof](matching-variance-tags.md) still applies for \(e=o(n)\). In detail take \(x,q\) as independent complex variables with \(h=xq/a_1\). On any fixed bidisk, the normalized row \(F_n=x^s U/(T_N N^s t^N)\), \(T_N=n!/((j!)^NN!)\), converges to \(j^{-1}\sum_{\omega^j=-1}\omega^{-s}\exp(Ax\omega+q/\omega)\). On \(n/2\le T\le2n\) this follows from (3) at \(k=0\), or the equivalent arcs of radius \(x/N\): \(\max_i b_i/a_1=O_j(1/e)\), so \(J_e((q/a_1)z)\to e^{qz}\) uniformly for bounded \(q,z\); the normalized Gamma and angular variables concentrate at \(T/n=1,\phi=0\). The same holds for complex \(x\), using the analytic contour radius proportional to \(x\) on punctured disks. The tails are uniform by the previous factorial moment bound \(\exp(C_j e^2/n)=\exp(o(n))\) against the exponential Gamma tail, and \(a_\ell\le a_1^\ell/\ell!\). The extension to the axes follows from the integral after normalization or the polynomial coefficient expansion. The exact allowed monomials \(x^a q^b\) have \(a-b\equiv s\bmod j,\ a,b\ge0\). Thus at \(x=0,q\to q_0>0\) a nonzero section root is simple in \(q\), giving nonzero activity and physical derivatives as in the cited proof. If both variables tend to zero, the leading terms for \(s>0\) are \(A^s x^s/s!-q^{j-s}/(j-s)!\); Cauchy bounds give \(o(x^s+q^{j-s})\), also for both Euler derivatives of the remainder. At a real zero these two terms must balance. Then \(q\partial_qF_n\) and \((x\partial_x-q\partial_q)F_n\) are both nonzero. For \(s=0\) the constant term tends to one.

It remains that \(x\to0,\ q\to\infty,\ G\) stays bounded. The variance mode estimate forces \(m/\lambda\) bounded after passing to a subsequence. Put \(Y=r!m/\lambda=r!m x/h\), \(\ell=e-rm\) and \(d_0=(s+m)\bmod j\); take residues fixed. Use the exact identity
\[
 J_e(y)=a_m y^m K_{m,\ell}(r!m/y),\qquad
 K_{m,\ell}(z)=\sum_{i=0}^m
       \frac{(m)_{\underline i}}{m^i}\frac{\ell!z^i}{(ri+\ell)!}.
 \tag{12}
\]
Now take **\(k=m\)** in (3), recentering both variables by the full number of matching blocks. For complex \(Y\) on a fixed disk, set \(x=hY/(r!m)\), \(R=(x/N)(\bar N/N)^{1/j}\) analytically. On the punctured disk define the normalized row
\[
 V_n(Y)=
 \frac{\sqrt{2\pi\bar N}e^{-\bar N}R^{n_0}}
          {a_m(\eta(t-1))^m n_0!}\ U_{n,e,\eta}(t).
\]
The denominator is nonzero there for large \(n\), since \(|t|\to\infty\) uniformly. This extends holomorphically at zero and has order exactly \(d_0\), by the physical degree \(N+\lfloor(s+m)/j\rfloor\). Insert (12) in (3). Since \(x\to0\) uniformly on compact \(Y\)-disks, \(M(u)^{n_0}K(u)=1+o(1)\) there, uniformly in the real angle. The argument of \(K_{m,\ell}\) equals
\[
 Y\omega e^{-ir\phi}(T/n_0)^r\,M(u)^r\,
       (n_0/(jN))^r(N/\bar N)^{r/j}(1-1/t)^{-1}.
\]
Its last three factors, starting with \(M(u)^r\), tend uniformly to one. The Gamma law has mean \(n_0+1\) and the angular Gaussian is centered at zero with width \(O(n^{-1/2})\) by the choice \(j\bar N=n_0\). In absolute value the reverse polynomial is bounded by \(C\exp(C T/n_0)\) on each disk, using \(\sum_{i\ge0}|z|^i/(ri+\ell)!\le C\exp(C|z|^{1/r})\). The Gamma exponential moment at twice that fixed constant is uniformly bounded. Hence (12) converges under the integral to \(\ell!E_{r,\ell}(Y\omega)\), \(E_{d,b}(z)=\sum_{i\ge0}z^i/(di+b)!\). Each arc has mass \(1/j+o(1)\) in this normalization, by its Gaussian integral. Thus up to a global sign fixed on a residue subsequence,
\[
 V_n(Y)\ \longrightarrow\ \ell!Y^{d_0} E_{rj,rd_0+\ell}(-Y^j)
 \tag{13}
\]
locally uniformly, by the root filter with the weights \(\omega^{-n_0}\). The exact recentering removed the potentially large Gamma factorial multiplier and angular phase drift that occur with a fixed real center. The limit after division by \(Y^{d_0}\) is nonzero at zero, by Cauchy's formula on a larger circle and the known order of \(V_n\). Thus a nonzero actual root cannot tend to \(Y=0\). Every nonzero real limit root is simple by the [exponential-section theorem](../ordered/fixed-cutoff-exterior.md), so a repeated upper root is excluded.

To test the lower row, at a fixed physical \(x\) replace \(\eta\) by \(z\eta\) on a complex disk about \(z=1\). Retain the factor \((z\eta(t-1))^m\) in the normalization. The proof of (13) is uniform on this disk, the only new argument in its limit being \(Y/z\). Thus at an actual upper zero with \(Y\to Y_0>0\) the normalized \(z\)-derivative converges to \(-Y_0\) times the derivative of the right side of (13), which is nonzero. A common root would make the value and its activity derivative vanish. This finishes the compact regimes.

## The ordinary intervals

The preceding arguments handle the full exterior portion \(x=o(n)\). To see that it joins the rest of the negative ray, it suffices to consider \(x/\max(1,D)\to\infty\), \(x\to\infty\). Choose
\(\max(1,D)\ll L\ll\min(x,n)\); this is possible because \(D=o(n)\).
For each of the fixed neighboring ordinary rows there is an ordinary root at reciprocal coordinate \(L+O_j(1)\). Indeed take (4) with \(k=0,J=1\). The saddle estimates (5)–(8) use only \(1\ll X=o(n)\). For fixed row size use \(X=\bar N R\) as variable. With \(\omega_+=e^{i\theta}\) the derivative in \(X\) of the imaginary part of \((B+P_+)(z_+)\) is
\[
  \Im\!\left[\frac1X
       \left(n_0\frac{uM'}M+\frac{uK'}K\right)\right]_{z_+}
        =A\sin\theta+O_j((1+X)/n).
\]
The terms differentiating the moving saddle vanish by stationarity. The phase \(-n_0\theta\) is constant. Taking opposite signs of the leading cosine gives the root in a bounded-length interval. For these ordinary rows \(X/x=1+O_j(1/n)\), and changing among their finitely many quotients \(N+O_j(1)\) changes \(L\) by \(O_j(L/n)=o(1)\). Thus the nearest ordinary bracketing anchors surrounding the putative loss have coordinates at least \(L/2\), apart from the possible endpoint \(t=0\).

At all these anchors the ordinary contour bound for the actual insertion is \(O_j(D/n+D/L)=o(1)\), for the whole activity path. More explicitly, in the inner or ordinary Gaussian ranges \((1+|t|)R_{\rm ord}^r=O_j(n)\). In the exterior ordinary saddle with \(R_{\rm ord}=w=O_j(1)\), \(|t|=j!M_0/w^j,\ M_0\asymp_j n\), and \(nw\asymp_j x\), giving \((1+|t|)R_{\rm ord}^r=O_j(1+n^2/x)\). Multiply by \(\eta(e+1)^r/n^r\) to get the assertion. At a root of either ordinary row the four sign comparisons follow by [the uniform shift bound](growing-tags.md): the \(i\)-th shift costs a factor \(C_j^i\) and the physical factorial ratios use \(n-e-r\ge n/2\), so the remaining eligible terms after the first nonzero term are a vanishing relative geometric-exponential sum. Thus both endpoints of each surrounding ordinary sign interval stay free of roots during the path. At its small-activity start the open interval contains the designated single upper or lower root and no root of the other row. Before the first loss roots are real, their number in each interval is preserved, and continuity keeps the count with multiplicity at the first loss itself. This excludes a common or a repeated root, including an alleged loss at a boundary anchor by its strict sign. These are the [ordinary bracketing arguments](bounded-density-tags.md) with the enlarged location of the guaranteed left anchor.

If \(x\) is outside the ordinary-interval case, pass to a subsequence with \(x\) bounded or \(x=O(1+D)=o(n)\); the saddle and compact arguments apply. This excludes every first failure. Directed interlacing and the eligible-block derivative identity give positive upper-root velocity, proving (1). For full activity the sufficient condition is \((e+1)^{j-1}\le c_j n^{j-2}\) with a possibly smaller \(c_j\).
