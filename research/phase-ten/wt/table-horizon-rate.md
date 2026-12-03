# Sharp convergence of the finite-horizon WT table certificates

Use the [exact dual for a fixed compact normalized window](every-window-table-dual.md), its squared-residual objectives \(J_M,J_\infty\), and support radius \(r\) of \(V\). For every large real horizon \(M\),
\[
                  0\le J_\infty-J_M=O_V(M^{-1}).                       \tag{1}
\]
A bounded deterministic symmetric complete table of declared radius \(O_V(M)\) has excess at most \(4D_C/3+(8/3)(J_M+O_V(1/M))\). Thus the lower and upper bounds both apply to actual WT tables for the prescribed window.

The order in (1) is sharp. For the normalized uniform window \(V=L^{-1}\mathbf1_{[-L/2,L/2]}\), \(L=3/4\), one has
\[
             \Delta_{\rm tab}(V)=1/9,\qquad
             J_\infty-J_M=\frac{L^2}{12M}+O_L(M^{-2}).                 \tag{2}
\]
Consequently the exact finite-horizon WT product lower bound falls short of the true optimum by \(1/(8M)+O(M^{-2})\). The window itself has an elementary finite optimal table. The slow convergence concerns this uniform-horizon dual approximation.

## Truncating the finite-horizon optimizer at a favorable point

Write \(d=d_M\) and \(P=\Omega+d\), \(\Omega=K*V/2\), where \(K\) is the one-sided renewal measure. The feasible comparison \(P_0=\mathbf1_{[-r,\infty)}\) in the fixed-window theorem gives \(\|d_M\|_2\le C_V\), uniformly in \(M\). Its finite-horizon dual shows \(d_M=V*\lambda_M\) for a finite measure \(\lambda_M\) supported on \([0,M]\), by minimization of the quadratic Lagrangian. Therefore \(d_M\) is bounded and vanishes left of \(-r\). No uniform bound in the sup norm is needed.

Take \(M/3\le t\le2M/3\), with \(M\) large relative to \(r\). Truncate \(P\) to the value one beyond \(t\). On \([0,t-r]\) the cover is unchanged and on \([t+r,\infty)\) it is one. In the transition \(s\in[t-r,t+r]\), the affected shoulder arguments belong to \([t,t+2r]\). Since \(1-\Omega=O_V(2^{-t})\) there, the absolute cover change is at most
\[
       a_t=C_V\big(\sqrt{T(t)-T(t+2r)}+2^{-t}\big),\qquad
                    T(t)=\int_t^\infty |d(x)|^2dx .
\]
Add \(a_tV*\mathbf1_{[t-3r,t+3r]}\) to the shoulder. Its nonnegative cover is at least \(a_t\) on the transition, since \(V*V\) has mass one and radius \(2r\). The new shoulder is bounded and constant at both ends of an interval of length \(O_V(M)\). Its full normalized half-line objective \(J(t)\) satisfies
\[
        J(t)-J_M\le -T(t)+C_V
                   \big(\sqrt{T(t)-T(t+2r)}+2^{-t}\big).              \tag{3}
\]
Indeed truncation replaces the squared residual tail \(T(t)\) by \(O_V(2^{-2t})\). The correction has \(L^2\) norm \(O_V(a_t)\), and \(a_t=O_V(1)\), so its effect on the squared norm is \(O_V(a_t)\). The cover integral up through \(t-r\) is unchanged before correction, the transition costs \(O_V(a_t)\), and the original surplus on \([t+r,M]\) was nonnegative. The correction's entire cover integral is \(O_V(a_t)\) by its fixed length and bounded renewal density.

Sample \(t_j=M/3+2rj\) over this band, with \(N\asymp_V M\) successive increments. Let \(\delta\) be the smallest \(J(t_j)-J_M\) for the first \(N\) points. This is nonnegative since each candidate is fully feasible. If \(\delta\le2C_V2^{-M/3}\), the asserted bound is immediate. Otherwise put \(T_j=T(t_j)\). By (3),
\[
      (\delta+T_j)^2\le4C_V^2(T_j-T_{j+1}),\qquad
      \frac1{\delta+T_{j+1}}-\frac1{\delta+T_j}
                             \ge \frac1{4C_V^2}.
\]
Summing and using \(T_N\ge0\) gives \(\delta\le4C_V^2/N\). Both reflected copies of the corresponding shoulder give an actual finite table. This proves (1).

## The exactly optimal uniform window table

Write \(r=L/2\). For a centered finite shoulder \(P\), put \(Q(u)=P(u-r)\) on \(u\ge0\). The cover constraint at \(s=jL\) gives
\[
            L^{-1}\int_{jL}^{(j+1)L}Q(u)\,du\ge1,\qquad j\ge0 .
\]
Thus \(\int_{jL}^{(j+1)L}Q^2\ge L\). Since the intervals partition the ray and \(Q\) eventually equals one, the least squared table mass is attained at \(P_*=\mathbf1_{[-r,\infty)}\). Values before \(-r\) cannot improve any positive-half-line cover. Equivalently, for any finite shoulder its actual table surplus exceeds the surplus of this step by \(2\int_{\mathbb R}(P^2-P_*^2)\), from the two reflected shoulders. This is nonnegative by the disjoint interval bound. The step is attained with declared width \(L\) and actual table surplus \(L\). Its mass-one window has energy \(1/L=4/3\), giving product one and excess \(1-8/9=1/9\).

The step has exactly unit cover everywhere on \([0,\infty)\). It is also \(V*\tau_*/2\) almost everywhere for the locally finite positive measure
\[
                       \tau_*=2L\sum_{j\ge0}\delta_{jL},
\]
since the translates of the width-\(L\) window tile \([-r,\infty)\). Write \(d_*=P_*-K*V/2\). This residual vanishes below \(-r\) and decays exponentially at positive infinity. For every horizon test \(\lambda=(\nu-K_M)/2\), \(\nu\ge0\) on \([0,M]\), the square completion at the exact step gives
\[
                      J_\infty-L_\lambda(C)=\|d_*-V*\lambda\|_2^2 .    \tag{4}
\]

## The spectral lower bound and matching positive taper

At every \(\xi_k=2\pi k/L\), \(k\in\mathbb Z\setminus\{0\}\), one has \(\widehat V(\xi_k)=0\), hence
\[
        \widehat{d_*-V*\lambda}(\xi_k)=
              \widehat d_*(\xi_k)=\frac{e^{ir\xi_k}}{i\xi_k}.
\]
This follows either by differentiating the step and the renewal convolution or by their Fourier transforms away from zero. Take \(I=[-r,NL-r]\) with \(N=\lceil(M+2r)/L\rceil\). It contains the entire support of \(V*\lambda\). The residual omitted to its right is just the exponentially small tail of \(d_*\). Its Fourier sample sequence at \(\xi_k\) has \(\ell^2(\mathbb Z)\) norm \(O_L(2^{-M})\), since its periodization on \([0,L]\) is uniformly \(O_L(2^{-M})\) by summing the exponential tail, and Parseval applies. The exponentials \(e^{i\xi_kx}/\sqrt{|I|}\) are orthonormal on \(I\). Bessel's inequality and \(\sum_{k\ne0}|\xi_k|^{-2}=L^2/12\) now give
\[
 \|d_*-V*\lambda\|_2^2\ge
       \frac{L^2/12-O_L(2^{-M})}{NL}
        \ge \frac{L^2}{12M}-O_L(M^{-2}).                              \tag{5}
\]

Conversely put \(\chi(t)=(1-t/M)_+\) for \(t\ge0\), and use the positive measure \(\tau=\chi\tau_*+(1-\chi)K\), which agrees with \(K\) beyond \(M\). Then \(\lambda=(\tau-K)/2\) is a horizon test. With \(b=1-\chi\), its residual in (4) equals \(V*[b(\tau_*-K)]/2\). For \(r\le x\le M-r\), the cell has the unique lattice node \(jL\in[x-r,x+r]\) almost everywhere, and \(b(t)=t/M\) throughout. Writing \(K=\delta_0+(2+g_0)\mathbf1_{t>0}\,dt\) gives
\[
 d_*(x)-(V*\lambda)(x)
       =\frac{jL-x}{M}
            -\frac1{2LM}\int_{x-r}^{x+r}t g_0(t)\,dt
       =\frac{jL-x}{M}+O_L((1+x)2^{-x}/M).
\]
On \([-r,r]\) the residual is \(O_L(1/M)\) because all sampled arguments are bounded and \(b(0)=0\). On \([M-r,M+r]\) it is \(O_L(1/M)\) by the Lipschitz constant \(1/M\) of \(b\), the same one-node identity for its comparison with \(L^{-1}\int_{x-r}^{x+r}b(t)dt\), and the exponentially small renewal remainder. Above \(M+r\) it is exactly \(d_*\). The squared sawtooth \((jL-x)^2\) has mean \(L^2/12\) over each complete cell. Squaring and integrating the last display, with its integrable remainder and the two bounded end intervals, yields
\[
                 \|d_*-V*\lambda\|_2^2
                       =\frac{L^2}{12M}+O_L(M^{-2}).
\]
Combined with (4) and (5), this proves (2). Multiplication by \(8/3\) converts the error to the complete WT product scale, giving the stated \(1/8\) coefficient.
