# Failure at every critical constant below one half

Let \(P_{n,j}\) count ordinary set partitions by their number of blocks of size at least \(j\), let \(r=W(n)\), and put \(Q=n/r^2\). For every \(0<b<1/2\) there are constants \(c_b>0\) and \(1/2<\alpha_b<1\) such that for every sufficiently large integer \(n\) the choice
\[
       j=\lfloor r(\lfloor b\sqrt r\rfloor+\alpha_b)\rfloor
\]
gives at least \(c_b n/r^2\) nonreal zeros counted with multiplicity. In particular these thresholds satisfy \(j\sim b(\log n)^{3/2}\). The proof also works uniformly for \(\alpha_b\) in some fixed open interval. The [explicit small-constant version](critical_alias_counterexample.md) gives numerical lower bounds at \(b=10^{-4}\). [Original conjectures](https://mathoverflow.net/questions/462360/set-partitions-with-big-blocks-real-rooted-polynomials)

## The contribution from each period of the Bell exponent

Write \(B(z)=\sum_{k\ge j}z^k/k!\). For now take fixed \(a,b>0\), \(0<\alpha<1\), \(x=a Q/(b^2 B(r))\), and \(j\) as in the theorem with \(\alpha\) in place of \(\alpha_b\). The modulus will be tested at \(1+xe^{i\omega}\). For \(-\pi\le\phi\le\pi\) put
\[
 W=W_0(ae^{i\phi}),\qquad
 \Phi_a(\phi)=\Re\{W+W^2/2\},\qquad
 H_h(\omega)=-2\pi^2h^2+b^{-2}\Phi_a(\omega+2\pi\alpha h).
                                                               \tag{1}
\]
Use the principal Lambert function, the limiting upper-bank value at \(\pi\), and even \(2\pi\)-periodic continuation for \(\Phi_a\). The formulas below use \(a>1\). The real values at the two ends of the cut agree by conjugation.

We first show that, on a compact interval of angles on which the phases of all potentially contributing stationary points avoid \(\pi\bmod 2\pi\) and the maximizing \(h\) is unique,
\[
 \frac1Q\log\left|\frac{2\pi r^n}{n!} e^{1-e^r}
           P_{n,j}(1+xe^{i\omega})\right|
                  =\max_{h\in\mathbb Z}H_h(\omega)+o(1)            \tag{2}
\]
uniformly. Only finitely many phases must be avoided, with that finite set allowed to depend on \(a,b\). In particular the interval may always be shortened to avoid them.

Use the coefficient integral and action \(S_\omega\) of the [critical-scale proof](critical_alias_counterexample.md), now with marked amplitude \(aQ/b^2\). Put \(\theta_h=2\pi h/r,\ \psi=\omega+2\pi\alpha h,\ v=ib r^{3/2}(\theta-\theta_h)\). On every bounded \(v\)-disk there are purely imaginary constants \(iT_{n,h}\), independent of \(v,\omega\), such that
\[
 \frac{S_\omega(\theta)- (e^r-1)-i T_{n,h}}{Q}
    =-2\pi^2h^2+b^{-2}\big(v^2/2+a e^{i\psi+v}\big)+o(1).        \tag{3}
\]
This expansion is locally uniform with derivatives for each fixed \(h\). The imaginary constants are the values of the imaginary parts of the unmarked action at \(\theta_h\). The canceled linear derivative there is \(O(n/r)\); the unmarked angular second derivative is \(-nr(1+o(1))\) on the scaled disk. For the marked part write \(B=z^jH/j!\); \(H(z)=1+O(r/j)\) there, and \(j/(b r^{3/2})\to1\). These give (3) including its normalization by \(Q\).

Here are details of the global cutoff in (2). Choose fixed \(K\) sufficiently large depending on \(a,b\). For \(|r\theta|\ge K\) the unmarked radial loss is \((K^2/2+o(1))Q\) or more. The marked real exponent is at most \(aQ/b^2\) on the original circle. Choose \(K\) so this portion lies below \(\min_\omega H_0(\omega)-2\) in normalized real height, and also so the same strict bound holds for all the heights in (1) with \(|2\pi h|>K-1\); one can take \(K=2\pi(H+1/2)\) for an integer \(H\). In \(|r\theta|<K\), wherever the distance of \(r\theta\) to \(2\pi\mathbb Z\) exceeds \(L/\sqrt r\), the unmarked loss is at least \((2L^2/\pi^2-o(1))Q\) by \(r\sin\theta=r\theta+O_K(r^{-2})\) and the elementary cosine lower bound. Enlarge the fixed \(L\) so that these arcs also lie strictly below the same height bound. Each surviving interval has \(|\Im v|\le bL\) on the imaginary axis, for \(|h|\le H\). For these finitely many \(h\), an interval of angles avoiding \(\psi=\pi\bmod 2\pi\) is now sufficient.

For the limiting action \(E(v)=v^2/2+a e^{i\psi+v}\), the saddle \(v_0=-W_0(ae^{i\psi})=u-iy\) is simple. On the vertical \(\Re v=u\) its real part has a unique maximum, precisely at \(v_0\), with strict negative second derivative in the vertical direction. Here is a direct check for \(0<\psi<\pi\); use conjugation for negative \(\psi\) and the real saddle for zero. The inverse equation \(W e^W=a e^{i\psi}\) on the principal branch gives \(0<y=\Im W<\psi\): continuation from \(\psi=0\) stays in the upper half-plane, and \(\arg W+y=\psi\). The height at \(u+it\), up to a constant, is \(-t^2/2+a e^u\cos(\psi+t)\). Folding \(t\) into \([-\pi,\pi]\) increases it weakly, reflecting positive \(t\) to \(-t\) increases it strictly in the interior. For \(s=-t\) the derivative is \(-s+a e^u\sin(\psi-s)\), negative if \(s\ge\psi\); \(\sin(\psi-s)/s\) is strictly decreasing on \((0,\psi)\) because \(\sin h+(\psi-h)\cos h>0\) for \(0<h<\psi<\pi\). The latter follows directly for \(\cos h\ge0\); otherwise bound below by \(\sin h+(\pi-h)\cos h>0\). This also proves strict curvature at the unique maximum. Equivalently \(\Re E''(v_0)>0\). [Principal Lambert branch](https://dlmf.nist.gov/4.13)

By (3) the exact saddle continues near \(v_0\) with \(o(1)\) error, uniformly on the finitely many compact parameter intervals in use, and its normalized height tends to \(H_h\). Move the vertical segment in each such cell to the real coordinate of its exact saddle. At its two horizontal connectors of imaginary height \(\pm bL\), all real coordinates remain bounded by a fixed constant depending only on \(a,b\) and the angle interval. The limiting real part in (3) is bounded above there by \(-L^2/2+O_{a,b}(1)\), including uniformly over all real coordinates on those segments: the limiting principal \(W\)'s real part is bounded everywhere on the compact argument circle, independently of how close the phases approach the cut. Increase \(L\) further until the connectors lie below \(\min H_0-2\) and below all individual stationary heights by a fixed positive margin. Since \(a,b,H\) are fixed, (3) applies on the resulting bounded complex disks. On each shifted vertical the limiting strict height gap away from the saddle persists; near the exact saddle the real loss in normalized exponent is at least a positive constant times the squared distance, and third derivatives stay bounded. The oriented Gaussian integral on the \(Q^{-1/2}\) scale thus gives for this cell a nonzero factor of order \(r^{-3/2}Q^{-1/2}\) times the exponential of the exact saddle action, with relative error \(o(1)\). This factor has log modulus \(o(Q)\). A unique maximizing \(h\) has a positive uniform margin on the compact angle interval; hence all other cells and the remote arcs are negligible. This proves (2). No approximation of a stationary value at a point on the branch cut is needed.

## Determining which term wins

On the principal interval, differentiating the action at the saddle gives
\[
     \Phi'_a(\phi)=-\Im W_0(ae^{i\phi}),\qquad
       -\phi<\Phi'_a(\phi)<0\quad(0<\phi<\pi).
\]
Moreover as \(a\to\infty\),
\[
     \Phi_a(\phi)-\Phi_a(0)\ \longrightarrow\ -|\phi|^2/2
                                  \quad(-\pi\le\phi\le\pi)          \tag{4}
\]
uniformly. Indeed \(|\Im W|\le\pi\), and \(|W|e^{\Re W}=a\) implies \(\Re W\to+\infty\) uniformly on the circle (on the principal branch \(\Re W\) is bounded below for large \(a\), or directly note that \((|u|+\pi)e^u\) is bounded for all \(u\) bounded above). Thus \(\Im W=\phi-\arg W\to\phi\) uniformly on either bank. Integration proves (4). We also have the exact range bound \(\Phi_a(0)-\Phi_a(\pi)<\pi^2/2\).

At \(\alpha=1/2\), (4) gives, after subtracting \(\Phi_a(0)/b^2\), only two possible winning height functions in the large-\(a\) limit on \(0<\omega<\pi\):
\[
       -\frac{\omega^2}{2b^2}\quad(h=0),\qquad
       -2\pi^2-\frac{(\pi-\omega)^2}{2b^2}\quad(h=\pm1).
\]
Other even indices trail \(h=0\) by at least \(8\pi^2\), and other odd indices trail \(h=\pm1\) by at least \(16\pi^2\). The crossing occurs at \(\omega_*=\pi/2+2\pi b^2\). For \(b<1/2\), select two different angles strictly between \(\omega_*\) and \(\pi\). The odd height wins at both and increases strictly between them. By (4) these two strict inequalities over the even competitors and the positive height change persist at the two angles and their small neighborhoods for all sufficiently large **fixed** \(a\).

Choose \(\alpha=1/2+\epsilon\), with a sufficiently small fixed positive \(\epsilon\). This makes \(h=1\) beat \(h=-1\) at both neighborhoods, since its principal phase is \(\omega-\pi+2\pi\epsilon\), closer to zero than \(\omega-\pi-2\pi\epsilon\); both lie in \((-\pi,0)\). Every other index stays strictly below, and the height difference between the two chosen angles stays positive by continuity. Only finitely many indices ever need this continuity argument, since \(\Phi_a\) is bounded and the penalty grows as \(h^2\). There are also only finitely many excluded cut angles for the application of (2). Choose a first closed interval \(I\) of positive length inside the first neighborhood and a translate \(I+\Delta\) within the second so that all the required phases avoid these cuts in both. The strict margins and height change persist for all \(\alpha\) in a smaller open interval about the chosen value. Equation (2) gives some \(\delta_b>0\) and for all large \(n\)
\[
 \log|P_{n,j}(1+xe^{i(\omega+\Delta)})|
       -\log|P_{n,j}(1+xe^{i\omega})|\ge\delta_b Q\quad(\omega\in I).
\]
Both intervals lie in \((0,\pi)\). The [angular integral over linear factors](critical_alias_counterexample.md) makes the contribution of every real root nonpositive and bounds that of each nonreal root by 10, on taking \(|I|\le1\). It follows that at least \(\delta_b |I|Q/10\) roots are nonreal as claimed.

Within this variational formula, \(1/2\) is sharp. If \(b\ge1/2\), the range bound on \(\Phi_a\) gives \(H_h(\omega)<H_0(\omega)\) for every \(h\ne0\), every fixed \(a>1\), every \(\alpha\) and every \(\omega\), including the one-sided limiting heights at the branch cut. This is a comparison of heights for fixed amplitudes. A full statement about the zeros in this range requires further estimates when the relevant amplitudes vary with \(n\).

## Distinct simple nonreal zeros and their local spacing

The \(c_b Q\) roots in the existence statement can in fact be taken **distinct and simple**, after decreasing \(c_b\). They lie near a smooth arc in the upper half-plane and near its conjugate. There is a holomorphic coordinate in which consecutive roots in this family differ by \(2\pi i/Q+o(Q^{-1})\).

Fix \(b<1/2\) and first use \(\alpha=1/2\). Choose a compact angular interval strictly inside \((0,\pi)\) crossing \(\omega_*=\pi/2+2\pi b^2\) in its interior. For all sufficiently large fixed \(a\), \(H_1-H_0\) at its endpoints has opposite strict signs by (4), and its derivative is strictly positive throughout: \(H_1\) uses the strictly negative principal phase \(\omega-\pi\), \(H_0\) the strictly positive phase \(\omega\). The height gap from all \(|h|\ge2\) to their corresponding parity winners is uniform. At a sufficiently small fixed \(\alpha-1/2>0\) all these properties persist on a shorter interval about the crossing if necessary, while \(H_1>H_{-1}\). There is a unique crossing \(\omega_c\) with \(H_0=H_1\), every other height separated below, and \(H'_1-H'_0>0\). The strict conditions also persist in a neighborhood of \(\alpha\).

Put \(\zeta_c=e^{i\omega_c}\) and replace \(e^{i\omega}\) by the complex variable \(\zeta\) in the polynomial \(P_{n,j}(1+x\zeta)\). Take a sufficiently small complex disk about \(\zeta_c\) disjoint from the real axis. In the cells \(h=0,1\), their true saddles, actions and principal curvature logarithms are holomorphic on the disk: (3) and analytic inversion apply with \(a e^{i\psi}=a\zeta e^{2\pi i\alpha h}\) staying away from the cut. Their exact Gaussian main terms are denoted \(A_0(\zeta),A_1(\zeta)\), with common factors removed. The cell estimates give, uniformly on a possibly smaller disk, the polynomial up to a common nonzero constant as
\[
                 A_0+A_1+o(|A_0|+|A_1|).                          \tag{5}
\]
Here the error estimate holds through cancellation of the two main terms. For each losing cell use the vertical at the limiting saddle's real part at \(\zeta_c\), including for nearby complex \(\zeta\). Its real exponent remains strictly below both leading heights by continuity and the compact-segment bounds in (3); the connector and remote bounds persist after shrinking the disk. If its phase at \(\zeta_c\) is exactly \(\pi\), use the upper-bank saddle \(v=u-iy,\ 0<y<\pi\). Both \(\pm y\) maximize the limiting height on that same vertical. Indeed reflection preserves the height and on \(s>0\) its derivative is \(-s+ae^u\sin s\) up to \(s=\pi\), with the unique positive maximizer \(y\), and folding treats all other \(s\). This proves the required upper bound also in this case. For the two leading cells the perturbation of the exact saddle and Gaussian estimates are uniform on the disk, proving (5).

Let \(W_h(\zeta)=W_0(a\zeta e^{2\pi i\alpha h})\) for \(h=0,1\), and set
\[
 \begin{split}
 D(\zeta)&=-2\pi^2+
       b^{-2}\{W_1+W_1^2/2-W_0-W_0^2/2\},\\
 D_n(\zeta)&=Q^{-1}\{\log A_1(\zeta)-\log A_0(\zeta)
                                  -i(T_{n,1}-T_{n,0})\},
 \end{split}
\]
where \(W_0\) on the first line denotes the \(h=0\) value, and \(T_{n,h}\) are the unmarked imaginary action constants in (3). The logarithms use the actual saddle actions and the principal log curvatures. Then \(D_n\to D\) holomorphically, by (3). At the crossing \(\Re D(\zeta_c)=0\) and \(D'(\zeta_c)\ne0\) because the derivative of \(\Re D(e^{i\omega})=H_1-H_0\) is positive there. On a sufficiently small disk \(D_n\) is univalent for all large \(n\), and its image contains a fixed open disk about \(D(\zeta_c)\). Indeed on the smaller convex disk the derivatives \(D_n'\) are uniformly close to the fixed nonzero \(D'(\zeta_c)\), giving injectivity by integration along segments; contour comparison with the limiting univalent \(D\) gives the common interior image.

Set \(w=D_n(\zeta)\) and fix a closed segment \(i[p,q]\) of strictly positive length interior to that common image. In this coordinate the zeros of \(A_0+A_1\) are precisely the grid points
\[
                w_m=i\{(2m+1)\pi-T_{n,1}+T_{n,0}\}/Q .
\]
For fixed \(0<\epsilon<1\), on the boundary \(|w-w_m|=\epsilon/Q\) the modulus of \(A_0+A_1\) divided by \(|A_0|+|A_1|\) has a positive lower bound depending only on \(\epsilon\); this follows from \(A_1/A_0=\exp(Qw+i(T_{n,1}-T_{n,0}))\). By (5) and Rouché, each such disk with \(\Im w_m\in[p,q]\) contains one root with multiplicity one. The same ratio is bounded below off the union of the disks on compact subsets of the common image, by periodicity in \(Q\Im w\) and its limit one for \(|Q\Re w|\to\infty\). Thus there are no additional roots locally, and the displacement from each grid point is \(o(1/Q)\) uniformly by taking arbitrarily small fixed \(\epsilon\). The number along the segment is \(Q(q-p)/(2\pi)+O(1)\). In the original scaled \(\zeta\)-coordinate consecutive roots \(\zeta_m\) have displacement
\[
              \zeta_{m+1}-\zeta_m
                  =\frac{2\pi i}{Q D'(\zeta_m)}+o(Q^{-1}),
\]
by convergence of the univalent maps with derivatives and their locally bounded second derivatives. The limiting arc is \(D^{-1}(i[p,q])\), and its density per unit arc length is \(Q|D'(\zeta)|/(2\pi)\) to leading order. The affine transformation to \(t=1+x\zeta\) preserves simplicity and the upper half-plane. The conjugate family follows from the real coefficients.
