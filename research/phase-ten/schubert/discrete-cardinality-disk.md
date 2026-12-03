# The exact Jacobi disk for a finite terminal interval

Let \(d>k\ge0\), \(0\le\theta\le\pi/2\), \(u=\sin\theta\), \(r=\cos\theta\), \(a=e^{i\theta}\), \(z_0=a^2\), and \(b=1-z_0\). The finite angular correction \(W_{d,k}\) for the terminal rule \(|D|\le k\) has the exact disk representation
\[
 \frac{\binom{d-1}{k}W_{d,k}+\binom dk}{(d+1)\binom{d+1}{k}}
 =\frac1\pi\iint_{|z-1|<1}
 \left(1-b\frac{\Re z}{2}\right)^d
 \frac{P_k^{(d+1-k,0)}(2|z-1|^2-1)}{P_k^{(d+1-k,0)}(1)}
                  \frac{1-|z-1|^2}{|z|^2}\,dA(z).                    \tag{1}
\]
In particular the continuum radial power \(|z-1|^{2k}\) has an explicit Jacobi replacement at finite \(d\). For odd \(k\) this radial factor is negative at \(z=1\), where it equals \(-1/\binom{d+1}{k}\). Positivity of the continuum area measure thus requires an additional argument before passing directly to all finite deficits.

## Finite Bernstein sampling

Put \(P(y)=\sum_{\ell\ge0}p_\ell y^\ell\), where \(p_\ell=a^\ell A_\ell(r)\). Expand the [cardinality transfer](terminal-cardinality-transfer.md) in full powers \(P^j\). The coefficient of \(P^j\), for \(1\le j\le k+1\), multiplied by \(\binom{d-1}{k}\), is
\[
  (-1)^{j-1}\sum_{m=0}^k\binom{m+1}{j}\binom{d-1-m}{d-1-k}
                 =(-1)^{j-1}\binom{d+1}{k+1-j}.
\]
This is the subset convolution with separator \(m+1\). At \(j=0\) its contribution is \(-\binom dk\) because the separator zero is excluded. Sum the resulting coefficient identity over degrees \(0\le\ell\le d\).

For \(j\ge1\), let \(x\) have the \({\rm Beta}(j+1/2,j+1/2)\) law. The finite Jacobi power identity in the same transfer gives
\[
 \sum_{\ell=0}^d[y^\ell]P^j
 =\binom{d+j}{j}j\int_0^1 v^{j-1}\mathbb E(1-bvx)^d\,dv.
\]
In fact the coefficient of \((-bx)^h\) on both sides after binomial expansion is \(\binom{d+j}{j}\binom dh j/(h+j)\). With \(m=j-1\), divide the whole expression by \((d+1)\binom{d+1}k\). The coefficient of the integral of \(v^m\mathbb E(1-bvx)^d\) becomes
\[
         (-1)^m\binom km\frac{(d+2)_m}{(d+2-k)_m}.
\]
The beta changes of variables in the [continuum disk integral](all-cardinality-disk.md) apply to any integrable test function of \(vx\). They send the integral at index \(m\) to the same disk measure weighted by \((1-|z-1|^2)^m\), with \(vx=\Re z/2\). The radial sum is thus \({}_2F_1(-k,d+2;d+2-k;1-|z-1|^2)\), the normalized Jacobi polynomial in (1).

## One missing terminal rank, at every deficit

For every \(d\ge1\), the selected law \(|D|\le d-1\) has all four strict actual-node signs at every sufficiently large rank, for every selected density and every present group of a nonempty feasible long-column selection. Its limiting correction satisfies
\[
      \Re W_{d,d-1}\ge0,\qquad
             0\le\frac{\Im W_{d,d-1}}{ru}\le 1                         \tag{2}
\]
including the removable endpoint values. In particular the limiting relative group margin is at least \(1/2\).

Every internal return is forbidden at a pivotal position for this ceiling. Hence \(W_{d,d-1}\) sums the first-return series through degree \(d\). This series has first coefficient \(1-b/2\), and subsequent coefficients \(b^2p_{\ell-2}/16\), by the excursion decomposition or \((P-1)/P\). Write \(T\sim{\rm Beta}(3/2,3/2)\); then \(p_\ell=\mathbb E(1-bT)^\ell\) and \(\mathbb E(1/T)=4\). Summing the geometric progression (empty when \(d=1\)) gives
\[
        W_{d,d-1}=1-\frac b4-\frac b4G(z_0),\qquad
 G(z_0)=\mathbb E(1-V+Vz_0)^{d-1},\quad V\sim{\rm Beta}(1/2,3/2).
                                                                         \tag{3}
\]
Thus \(\Re W\ge(3+\cos(2\theta))/4-u/2=1-(u^2+u)/2\ge0\). Write \(G(z)=\sum_{m=0}^{d-1}g_m z^m\). These are probabilities and are decreasing, since the ratio of consecutive beta-binomial coefficients is
\[
       g_m/g_{m-1}=\frac{m-1/2}{m}\frac{d-m}{d-m+1/2}\qquad(1\le m<d).
\]
For every \(M\ge0\) the absolute value of \(\sum_{m=0}^M\cos((2m+1)\theta)\) equals \(|\sin(2(M+1)\theta)|/(2u)\le(M+1)r\). Decomposing \((g_m)\) as a probability mixture of uniforms on initial integer intervals proves \(|\Re(aG(a^2))|\le r\). Since \(b=-2iua\), (3) gives \(\Im W/(ru)=(1+\Re(aG)/r)/2\), proving (2).

For the [full-group inequality](one-exceptional-full-height.md), the multiplier is \(1+\gamma W\) with \(0\le\gamma\le\tau\). Thus its relative signed value is at least \(1-(1+\tau)u^2/4\ge1/2\). For fixed \(d\), the usual positive-density transfer and the [dilute result](dilute-mixed-terminal-heights.md) give the assertion at true nodes.

## Two missing terminal ranks, at every deficit

For every \(d\ge2\) the selected law \(|D|\le d-2\) also has all four strict actual-node signs at all sufficiently large ranks and all selection densities. We have the following bounds for \(d\ge3\):
\[
 \Re W_{d,d-2}\ge\tfrac12-1/\sqrt6>0,\qquad
  0<\Im W_{d,d-2}/(ru)\le1+2/(d-1)\le2 .                          \tag{4}
\]

Let \(C(y)=(P(y)-1)/P(y)\) be the first-return series and \(S_{d,q}=\sum_{\ell\le d}[y^\ell]C(y)^q\). If exactly \(h=d-1-k\) internal positions are left available at a pivot, a sequence of \(q\) primitive excursions can contribute when all its \(q-1\) internal returns are available. A fixed such subset is contained in the uniform \(h\)-subset with probability \(\binom h{q-1}/\binom{d-1}{q-1}\). Thus
\[
 W_{d,d-1-h}=\sum_{q=1}^{h+1}
        \frac{\binom h{q-1}}{\binom{d-1}{q-1}} S_{d,q}.               \tag{5}
\]
Put \(c=1-b/2=ra\), \(e=b^2/16\), \(v=1-b/4\), and write \(G_m\) for (3) with exponent \(m\). From \(C=cy+ey^2P\) and \(ey^2P^2=P-1-cyP\) one gets \(C^2=(c^2-e)y^2+ey^2(1+cy)P\). The finite geometric sum gives
\[
 S_{d,2}=v^2-\tfrac b4(G_{d-1}+cG_{d-2}),\qquad
 W_{d,d-2}=v+\frac{v^2}{d-1}
     -\frac{b}{4(d-1)}(dG_{d-1}+cG_{d-2}).                           \tag{6}
\]

For \(m\ge2\), the beta variable in (3) satisfies \(\mathbb E[V(1-V)]=1/8\), so \(|G_m|\le \mathbb E|1-V+Vz_0|^2=1-u^2/2\). Moreover \(\Re v\ge1/2\), \(\Re v^2=1-5u^2/4+u^4/2\ge1/4\), and \(u|c|=ur\le1/2\). Applying these estimates to (6), with \(\max_{0\le u\le1}u(1-u^2/2)=2\sqrt{2/27}\), gives
\[
       \Re W\ge\tfrac12-\frac d{d-1}\sqrt{2/27}\ge\tfrac12-1/\sqrt6 .
\]
For the imaginary coordinate, put \(Q_m=\Re(aG_m)/r\). We proved \(|Q_m|\le1\) using the decreasing beta-binomial probabilities. The singleton initial interval has mixture mass \(g_0-g_1\), so in fact \(Q_m\ge-1+2(g_0-g_1)\) for \(m\ge1\). Since \(g_1/g_0<1/2\) and \(g_0\ge1/(m+1)\), the latter gain exceeds \(1/(m+1)\). Equation (6) gives
\[
 \frac{\Im W}{ru}=\frac12+\frac{\Re v}{d-1}
              +\frac{d Q_{d-1}+\Re(z_0G_{d-2})}{2(d-1)}.
\]
Its upper bound is \(1+2/(d-1)\); its lower bound is strictly greater than \((\Re v-1/2)/(d-1)\ge0\). All estimates extend to the two endpoints. The group inequality therefore gives a positive relative value. Even at \(\tau=u=1\), where the universal subtraction can equal one, the term \(\gamma\Re W\) is strictly positive if \(\gamma>0\); if \(\gamma=0\) the relative value is one. At \(d=2,k=0\) direct substitution gives \(\Re W=(10r^4-3r^2+1)/4>0\), and \(u^2\Im W/(ru)=(1-r^2)(1+5r^2)/2\le9/10\). The same fixed-deficit transfer proves the claim.

## An explicit interval of cardinalities for every deficit

For all integers \(1\le h=d-1-k\le(d-1)/128\), without a lower cutoff on \(k\) besides this inequality, one has
\[
     \Re W_{d,k}>1/10,\qquad
       1/30<\Im W_{d,k}/(ru)<11/10 .                                  \tag{7}
\]
In particular the limiting relative four-group margin exceeds \(9/20\). For every fixed such \(d\) all sufficiently large ranks have the corresponding strict signs at every selection density. The case \(h=0\) at every deficit is covered by (2).

First we bound each first-return power in (5). For a complex angular quantity write \(\|w\|=|\Re w|+|\Im w|/(ru)\), including continuous endpoint values. This norm is submultiplicative since \((ru)^2\le1\). The first-return equation gives the quadratic
\[
           C^2=(1+cy)C-(cy+ey^2).
\]
Multiplying it by \(C^{q-2}\) and taking partial coefficient sums bounds \(M_q=\sup_{d,\theta}\|S_{d,q}\|\) by \(3M_{q-1}+(11/4)M_{q-2}\), since \(\|c\|\le2\), \(\|e\|\le3/4\); use zero sums at negative degree cutoffs. We have \(M_0=1\) and \(M_1\le5/2\) by (2)–(3), including the empty partial sum. Thus \(M_2\le41/4\) and induction gives \(M_q\le(2/3)4^q\) for \(q\ge1\). Write \(p=h/(d-1)\). The coefficients of (5) are at most \(p^{q-1}\), so
\[
       \|W_{d,k}-S_{d,1}\|\le\frac{32p}{3(1-4p)}\le8/93.             \tag{8}
\]

Here \(m=d-1\ge128\). The second-moment estimate used in (6) gives \(\Re S_{d,1}\ge1/2-\sqrt{2/27}>1/5\). We claim \(\Im S_{d,1}/(ru)\ge1/8\). For \(0\le\theta\le\pi/4\), the initial-interval cosine averages for \(Q_m\) equal \(\sin(2l\theta)/(l\sin(2\theta))\), \(l\ge1\). These are bounded below by \(-1/2\) since \(2\theta/\sin(2\theta)\le\pi/2\) and \(\sin y/y\ge-1/\pi\). For \(\pi/4\le\theta\le\pi/2\), write \(L(t)=1-t+tz_0\). Now \(|L(t)|\le e^{-t(1-t)}\) and \(|\Im L(t)^m|\le2mru t\,|L(t)|^{m-1}\). Hence
\[
 |Q_m|\le \mathbb E|L(V)|^m+2m\mathbb E[V|L(V)|^{m-1}]
 \le \frac{2\sqrt{2/\pi}}{\sqrt m}
        +\frac{4}{\sqrt\pi\,m^{3/2}}
        +8\sqrt{2/\pi}\,\frac{m}{(m-1)^{3/2}}<\frac34.
\]
For these integrals split the density \(2\sqrt{1-t}/(\pi\sqrt t)\) at \(1/2\), bound \(t(1-t)\ge\min(t,1-t)/2\), and integrate the powers through infinity. The three numerical terms decrease after \(m=128\); at that endpoint their sum is below \(3/4\) using \(\pi>3\), \(\sqrt{128}>113/10\), and \((128/127)^{3/2}<51/50\). By (3), \(\Im S_{d,1}/(ru)=(1+Q_m)/2\ge1/8\) on both strips. Applying (8) proves (7), and the full-group inequality and fixed-deficit transfer give the stated consequences.
