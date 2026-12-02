# Mellin integrals and upper deviations for the inverse-exponential measure

Let \(A_j>0\) have the [inverse truncated-exponential probability law](inverse-truncated-exponential.md), with \(Y_j(w)=\sum_{k\ge j}w^k/k!\). For \(0<p<1\),
\[
 \mathbb E A_j^p=
  \frac{\sin(\pi p)}{\pi(j-1)!}
           \int_0^\infty w^{j-1}Y_j(w)^{p-1}\,dw
 \ \sim\ \frac{\sin(\pi p)}{\pi}(1-p)^{-j}
                         \qquad(j\to\infty).
 \tag{1}
\]
For \(-1/j<p<0\),
\[
      \mathbb E A_j^p=
         -\frac{\sin(\pi p)}{\pi}
                       \int_0^\infty Y_j(w)^p\,dw .
 \tag{2}
\]
In particular the weak convergence \(A_j^{1/j}\Rightarrow{\rm Uniform}[0,e]\) also holds in every real moment order \(s>-1\):
\[
                     \lim_{j\to\infty}\mathbb E A_j^{s/j}
                            =\frac{e^s}{1+s}.
\]

For (1), use the Stieltjes formula for \(W_j'\) to write \(\mathbb E A_j^p\) as \((\sin\pi p)/\pi\) times \(\int_0^\infty t^{p-1}(1-t W'_j(t))\,dt\), by Tonelli and the beta integral. Under \(t=Y_j(w)\) the remaining differential is \((Y_j'-Y_j)dw=w^{j-1}dw/(j-1)!\). For (2) apply the same beta integral to \(t^pW_j'(t)\) and use \(W'_j(t)\,dt=dw\).

For the fixed positive moment choose \(\delta>0\) so small that \(1+\delta<1/(1-p)\) and \(p(1+\log(1+\delta))<-\log(1-p)\). On \(w\le(1+\delta)j\), use \(Y_j(w)\ge w^j/j!\). After division by \((j-1)!\) the integral on this part is at most \([((1+\delta)j)^j/j!]^p/p\), exponentially smaller than \((1-p)^{-j}\) by Stirling's formula. Uniformly above the split, \(e^{-w}Y_j(w)=\Pr({\rm Poisson}(w)\ge j)=1+O_\delta(e^{-c_\delta j})\) by Chernoff's inequality. The integral there after removal of \((1-p)^{-j}\) and of \((j-1)!\) is asymptotic to the upper-range probability for a Gamma variable of shape \(j\) and rate \(1-p\), which tends to one by its mean and variance. This proves (1).

For \(s=-u,\ 0<u<1\), substitute \(w=jz\) in (2). Then \(Y_j(jz)^{1/j}\to ez\) when \(0<z<1\), by the geometric bound for the relative Taylor sum; it tends to \(e^z\) when \(z>1\) by the Poisson bound. The integrands for the negative moment are dominated by \(z^{-u}\) on \(0<z<2\) using \(j!\le j^j\); for \(z\ge2\) they are at most \(C_u e^{-uz}\) using the uniform lower Poisson-tail probability. As \(j\sin(\pi u/j)/\pi\to u\), the limit equals \(u[e^{-u}/(1-u)+e^{-u}/u]=e^{-u}/(1-u)\). For \(s>0\), any fixed moment (1) gives \(\Pr(\log(A_j)/j>z)\le C_p\exp[-pj(z+\log(1-p)/p)]\). For all large \(j\) this gives uniform integrability of \(A_j^{s/j}\), by taking \(pj>2s\) and integrating beyond a fixed \(z\) strictly above \(-\log(1-p)/p\). Weak convergence supplies the limit.

## The positive tail beyond its limiting endpoint

For each fixed \(v>1\), put \(I(v)=v-1-\log v\). Then
\[
 \Pr\{\log A_j>jv\}\sim
    \frac{\sin(\pi/v)}{\pi(v-1)\sqrt{2\pi j}}\,e^{-jI(v)}.
 \tag{3}
\]
Near the transition instead, for fixed real \(z\) and standard normal density and distribution function \(\phi,\Phi\),
\[
      \sqrt j\,\Pr\{\log A_j>j+z\sqrt j\}\longrightarrow
                          \frac{\phi(z)}{\Phi(z)}.                       \tag{4}
\]

To prove (3), set \(t=e^{jv},\,w_0=jv+i\pi,\ P_{j-1}(w)=\sum_{k<j}w^k/k!\). On a fixed unit disk around \(w_0\), \((|P_{j-1}(w)|+|P_{j-1}'(w)|)/t=O_v(\epsilon_j)\), \(\epsilon_j=e^{-j I(v)}/\sqrt j\). Indeed the absolute Taylor terms downward from index \(j\) form a dominated geometric sum there with ratio bounded away from one, and Stirling bounds its top term. Consequently \(w=w_0+\log(1-P_{j-1}(w)/t)\) has a unique solution within \(O_v(\epsilon_j)\) of \(w_0\), and
\[
               w=w_0-P_{j-1}(w_0)/t+O_v(\epsilon_j^2).
\]
Directly dividing \(P_{j-1}(w_0)\) by \((jv)^j/j!\) gives the sum over \(1\le l\le j\) of
\[
    \frac{j^{\underline l}}{(jv)^l}
                  (1+i\pi/(jv))^{j-l}
       \ \longrightarrow\ v^{-l}e^{i\pi/v}
\]
termwise, with constant multiple of \(v^{-l}\) as bound. Its sum tends to \(e^{i\pi/v}/(v-1)\). Since its imaginary part is positive, the inverse point just constructed has \(0<\Im w<\pi\) and \(0<j\arg w<\pi\) for large \(j\). Its image is negative and its unwrapped phase \(j\arg w+\arg F_j(w)\) lies in \((0,2\pi)\); hence it is the principal negative point in the strictly ordered initial strip. The distribution formula \(\Pr(A_j>t)=(\pi-\Im w)/\pi\), together with Stirling, proves (3).

For (4) use the negative point at radius \(r=j+z\sqrt j\), with upper angle \(\theta\) and decreasing absolute-root mark \(a=|Y_j(re^{i\theta})|\). The [Poisson transition estimates](pareto-transition-layer.md) give \(\mu=r+\sqrt j(\phi(z)/\Phi(z)+o(1))\), \(\theta=\pi/\mu+O(1/j^2)\), and \(\log a=j+z\sqrt j+O_z(1)\). It follows that \(r\sin\theta/\pi=1-(\phi(z)/\Phi(z)+o(1))/\sqrt j\). Squeezing between fixed \(z-\delta,z+\delta\) and then taking \(\delta\downarrow0\) gives (4) at the stated marks.
