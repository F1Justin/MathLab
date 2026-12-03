# The typical Gamma zero law is completely real from cutoff nine

For **every integer \(j\ge9\)** the typical Gamma zero law after the row and then the shape limit has support exactly \(( -\infty,0]\). The finite physical rows satisfy
\[
 \lim_{\kappa\to\infty}\limsup_{n\to\infty}
   \frac{\#\{\text{nonreal zeros of row }(n,j,\kappa)\}}
        {\lfloor n/j\rfloor}=0.
\]
Multiplicity is counted. At \(j=9\), each sufficiently large **finite** shape still has its [rare nonreal layer](large-shape-complex-edge.md). The conclusion here describes the iterated typical law. No angular grid or full-row computation enters the cutoff-nine proof.

## An exact comparison for every cutoff

Fix \(j\ge2\) and \(r>0\). Put \(Y_j(w)=\sum_{k\ge j}w^k/k!\). Let \(K\) have the truncated Poisson distribution proportional to \(r^k/k!\) on \(k\ge j\). Write \(\mu=\mathbb EK\), \(\sigma^2=\operatorname{Var}K\), \(a=j\Pr(K=j)\), \(\varphi(t)=Y_j(re^{it})/Y_j(r)\) and \(H(t)=|\varphi(t)|^2\). The identities \(\mu=r+a\), \(\sigma^2=r-a(\mu-j)\) follow from size bias. Set \(B=1-\sigma^2/r\). Then
\[
    \frac{d}{dt}\left[e^{2r(1-\cos t)}(H(t)-B)\right]\le0,
                                         \qquad 0\le t\le\pi.          \tag{1}
\]
Indeed \(Y_j'=Y_j+w^{j-1}/(j-1)!\) gives
\[
 H'=-2r\sin(t)H+2a\Im\mathbb E e^{i(K-j)t}
       \le-2r\sin(t)H+2a(\mu-j)\sin t
       =-2r\sin t(H-B).
\]
Here \(\sin(lt)\le l\sin t\) for each integer \(l\ge0\). Thus on the first part of the circle with \(H>B\), the modulus is strictly decreasing. After falling to \(B\) it cannot rise past \(B\) again. The direct quantitative estimate is \(1-H(t)\ge(\sigma^2/r)(1-e^{-2r(1-\cos t)})\).

There is also a uniform geometric enclosure of the principal negative-direction crossing at every \(j\ge2\). Since
\[
  Y_j(w)=\frac{w^j}{j!}F_j(w),\qquad
  F_j(w)=\mathbb E e^{wT},\qquad T\sim{\rm Beta}(1,j),
\]
one has \(0<\arg F_j(x+iy)<y\) whenever \(0<y\le\pi\). Positive averaging of the phases \(e^{iyT}\) gives this strict sector bound, including the open imaginary half-plane at \(y=\pi\). For \(r\sin(\pi/j)\le\pi\), the continuously measured argument of \(Y_j\) is thus larger than \(\pi\) by angle \(t=\pi/j\). If \(r\sin(\pi/j)>\pi\), choose instead \(t=\arcsin(\pi/r)<\pi/j\). There \(e^{r e^{it}}\) is negative real and the subtracted Taylor polynomial through degree \(j-1\) has strictly positive imaginary part. As \(jt+\arg F_j\in(0,2\pi)\), the argument exceeds \(\pi\) there as well. Consequently the first crossing time \(t_*\) is strictly before the appropriate one of these two endpoints.

We show that \(4r\sin^2(t_*/2)<1\) when \(j\ge9\). Here is why it suffices. Independence of two copies of \(K\), and \(|\sin(lt/2)|\le |l|\sin(t/2)\), give
\[
                       1-H(t)\le4\sigma^2\sin^2(t/2).
\]
Thus \(H>B\) at and before \(t_*\). The whole initial modulus is strictly decreasing, and (1) makes every later modulus strictly smaller than \(H(t_*)\). The image argument \(\gamma\) is strictly increasing up to this crossing. In fact \(t\le\pi/9\), and the chord bound gives
\[
 \sigma^2t^2\le rt^2\le
        [\,t/(2\sin(t/2))\,]^2<1.02.
\]
Taking real parts after centering the characteristic function gives \(|\varphi|\ge1-\sigma^2t^2/2>0.49\). The logarithmic derivative then gives \(|\gamma'-\mu|\le\sigma/|\varphi|\), and \(\sigma/\mu\le1/\sqrt\mu\le1/3\). Thus each image direction has a unique maximizing angle, with exactly two conjugate angles for the negative direction. The local Cauchy–Riemann calculation, the strict negative-ray density, the angle endpoints, and the finite-row sign counts now follow exactly as in the [all-radius argument](high-cutoff-global-real-law.md). In particular its minimum-root and full-mass conclusions apply at this explicit cutoff.

## All cutoffs at least ten

From the two angle bounds above, the maximum possible squared chord times \(r\) is at most
\[
           2\pi\tan(\pi/(2j)).
\]
Below \(r_0=\pi/\sin(\pi/j)\) the bounding expression is \(4r\sin^2(\pi/(2j))\), increasing in \(r\); above that crossover it is \(2r(1-\sqrt{1-\pi^2/r^2})\), decreasing. Their common value is the claimed bound. For \(j\ge10\) it is less than one: with \(x=\pi/20\), the elementary estimate \(\tan x\le x/(1-x^2/2)\) already gives \(2\pi\tan x<1\) using \(\pi<355/113\) and \(81(355/113)^2<800\). This proves the chord requirement.

## The threshold-nine transition

At \(j=9\), when \(r\le8\) the bound \(4r\sin^2(\pi/18)\le32(\pi/18)^2<1\) suffices. When \(r\ge\pi^2+1/4\), the second angular bound gives \(2r(1-\sqrt{1-\pi^2/r^2})\le1\); this range starts beyond the crossover because \((\pi^2+1/4)\sin(\pi/9)>\pi\), for instance by \(\sin y\ge y-y^3/6\). The first crossing is strictly before the angular endpoint.

It remains to consider \(8\le r\le\pi^2+1/4\). At \(t_0=2\arcsin(1/(2\sqrt r))\) the circle point is
\[
        w=x+iy=(r-1/2)+i\sqrt{r-1/4},\qquad
           15/2\le x<10,\quad 11/4<y\le\pi .
\]
Under the positive tilt proportional to \(e^{xT}\) put \(m_p(x)=\mathbb E_x T^p\). Each \(m_p\) with \(p\ge1\) increases, because its derivative is the covariance of two increasing functions. The exact scalar estimates below give \(m_1(15/2)>1/5\), \(m_3(10)<9/200\). Thus
\[
 \frac{\Im F_9(x+iy)}{F_9(x)}
     \ge y m_1(x)-\frac{y^3}{6}m_3(x)
     >\frac{11}{20}-\frac{9\pi^3}{1200}
     >\pi-2\sqrt2 .
\]
The last comparison follows from \(\pi<22/7\), \(\sqrt2>707/500\). Since \(|F_9(x+iy)|\le F_9(x)\) and its angle is in \((0,\pi)\), its angle exceeds \(\pi-2\sqrt2\). Also \(r\le\pi^2+1/4<81/8\), whence \(9t_0\ge9/\sqrt r>2\sqrt2\). The unwrapped argument of \(Y_9\) exceeds \(\pi\) by \(t_0\), giving \(t_*<t_0\) as required.

For the two real tilt moments put \(q_l(z)=z^l/(10)_l\); these are the coefficients of \(F_9(z)\) with their powers included. The following are rational comparisons:
\[
 \sum_{l=0}^{12}(2l-3)q_l(15/2)>0,\qquad
 \sum_{l=0}^9 q_l(10)>26/5,\qquad
 \sum_{l=0}^{18}l^{\underline3}q_l(10)+2\cdot19^{\underline3}q_{19}(10)<234.
\]
They follow by multiplying respectively by \(2^{12}(10)_{12}\), \((10)_9\), and \((10)_{19}\). The first omitted coefficients are positive in the first comparison, proving \((15/2)F'_9/F_9>3/2\). Beyond \(l=19\), consecutive terms of \(l^{\underline3}q_l(10)\) have ratio \(10(l+1)/[(l-2)(l+10)]<1/2\). Thus \(10^3 F_9'''(10)/F_9(10)<234/(26/5)=45\). This proves both tilt bounds by exact finite inequalities.
