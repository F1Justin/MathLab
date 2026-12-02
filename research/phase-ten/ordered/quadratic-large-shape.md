# Three scales of the threshold-two roots at large Gamma shape

Take the large-row limit at fixed \(\kappa>0\), and let \(T\) denote a root magnitude in the **original** marking with this limiting distribution \(\mu_\kappa\). The limits below then take \(\kappa\to\infty\). They describe the typical scale, the exponentially small part of the spectrum, and its lower boundary on the physical scale.

1. The law of \(T/\kappa\) converges weakly to a probability measure \(\sigma\) on \((0,\infty)\). For \(s>0\) put \(Y(w)=e^w-1-w\) and let \(w>0\) solve \(sY(w)=1\). Then
   \[
        \int\frac{s}{s+t}\,d\sigma(t)=\frac{2Y(w)}{wY'(w)},\qquad
        \sigma([0,x])\sim\frac{2}{\log(1/x)}\quad(x\downarrow0).
   \]
2. At every fixed \(0<\beta<1\),
   \[
        \lim_{\kappa\to\infty}\kappa\,\mu_\kappa([0,e^{-\beta\kappa}])
                =\frac{2}{\beta}.                                      \tag{1}
   \]
   At every \(\beta>1\) this interval is eventually below the support.
3. At the boundary let \(x>0\) be fixed. Then
   \[
       \lim_{\kappa\to\infty}\kappa\,\mu_\kappa([0,x e^{-\kappa}])
       =\begin{cases}
          0,&0<x\le e^{-1},\\[2pt]
          2v/\pi,&x>e^{-1},\quad
          x=(v/\sin v)\exp(-v\cot v),\quad 0<v<\pi .
        \end{cases}                                                     \tag{2}
   \]
   As \(x\to\infty\) this limiting mass tends to **two**. The smallest point of the support itself is asymptotic to \(e^{-\kappa-1}\). The geometric mean of the physical root magnitudes is \(2/\kappa\), even though the rescaled typical law in part 1 has positive mass on fixed intervals away from zero. [Exact logarithmic mean and variance](quadratic-log-spread.md)

## Positive-mark calculation

In the original coordinates the [threshold-two transform](fixed-cutoff-zero-measure.md) gives, with the unique positive solution \(w=w_\kappa(s)\) of \(w+sY(w)=\kappa\),
\[
 H_\kappa(s)=\int\frac{s}{s+t}\,d\mu_\kappa(t)
      =\frac{2s Y(w)}{w(1+sY'(w))},\qquad
 L_\kappa(s)=\int\log(1+s/t)\,d\mu_\kappa(t)=2\log(\kappa/w).          \tag{3}
\]
For \(s=\kappa z\), \(z>0\) fixed, \(zY(w)=1-w/\kappa\), so \(w\) converges to the unique positive solution for part 1. The stated transform follows. On the compactification \([0,\infty]\), all subsequential probability limits give this same transform. It tends to 1 as \(z\to\infty\), by \(Y(w)\sim w^2/2\), which rules out mass at infinity. As \(z\downarrow0\) it is asymptotic to \(2/\log(1/z)\) since \(Y'(w)\sim Y(w)\) and \(w\sim\log(1/z)\). This also excludes an atom at zero. Stieltjes uniqueness gives weak convergence. For the distribution-function equivalent, if \(H(z)=\int z/(z+t)\,d\sigma(t)\), \(p>1\) and \(0<q<1\), then
\[
 \sigma([0,z^p])\le(1+z^{p-1})H(z),\qquad
 \sigma([0,z^q])\ge H(z)-z^{1-q}\quad(0<z<1).
\]
Use \(z=x^{1/p}\) and \(z=x^{1/q}\) in the respective bounds and let \(p,q\to1\).

For \(s=e^{-\beta\kappa}\), \(0<\beta<1\), monotonicity of \(w+sY(w)\) in \(w\) gives
\[
    w=\beta\kappa+\log\kappa+\log(1-\beta)+o(1).
\]
Indeed substitution with a fixed additional \(+\epsilon\) or \(-\epsilon\) puts the left side on opposite sides of \(\kappa\), by its leading coefficient \(\beta+(1-\beta)e^{\pm\epsilon}\) in units of \(\kappa\). Hence \(sY(w)\sim sY'(w)\sim(1-\beta)\kappa\), and \(\kappa H_\kappa(s)\to2/\beta\). For \(\epsilon>0\) use \(H_\kappa(e^{-(\beta-\epsilon)\kappa})\) for an upper bound on the mass of \([0,s]\), up to factor \(1+e^{-\epsilon\kappa}\), and \(H_\kappa(e^{-(\beta+\epsilon)\kappa})-e^{-\epsilon\kappa}\) for the lower bound. Let \(\epsilon\downarrow0\) inside \((0,1)\). This proves (1).

## Resolving the lower boundary

Put \(s=\lambda e^{-\kappa}\) and \(w=\kappa-h\). The exact equation is
\[
        h=\lambda e^{-h}-\lambda e^{-\kappa}(1+\kappa-h).
\]
For fixed positive \(\lambda\), the root \(h\) converges to \(W_0(\lambda)\), the nonnegative solution of \(W e^W=\lambda\), by monotonicity and boundedness. Formula (3) therefore gives
\[
 \kappa L_\kappa(\lambda e^{-\kappa})\to2W_0(\lambda),\qquad
 \kappa H_\kappa(\lambda e^{-\kappa})
          \to\frac{2W_0(\lambda)}{1+W_0(\lambda)}
          =2\lambda W_0'(\lambda).
\]
Define the positive measures \(\nu_\kappa(E)=\kappa\mu_\kappa(e^{-\kappa}E)\). The finite measures \((1+t)^{-1}d\nu_\kappa(t)\) have uniformly bounded masses by the preceding limit at \(\lambda=1\). On the compactified half-line take any weak subsequential limit. It gives the transform \(2W_0'(\lambda)=c+\int(\lambda+t)^{-1}d\nu(t)\), where \(c\) is its mass at infinity and the integral uses its finite part after undoing the weight. For \(\lambda\ge1\) dominated convergence and \(W_0'(\lambda)\to0\) force \(c=0\). The transform identifies \(\nu\) uniquely. Its total mass is \(\lim_{\lambda\to\infty}2\lambda W_0'(\lambda)=2\), by monotone convergence, and it has no atom at zero since \(\lambda W_0'(\lambda)\to0\) as \(\lambda\downarrow0\).

The principal Lambert branch is analytic and real on \((-e^{-1},\infty)\). Across \(-x,\ x>e^{-1}\), its upper boundary value is \(-v\cot v+iv\), obtained by writing the imaginary part of \(W e^W=-x\) equal to zero and following the branch upwards from \(W=-1\). The function \(x=(v/\sin v)e^{-v\cot v}\) increases continuously from \(e^{-1}\) to infinity: its logarithmic derivative is \(((v\cot v-1)^2+v^2)/v>0\). Stieltjes inversion of \(2W'_0\), or integration of its Poisson kernel on a finite interval, gives the distribution function \(2\,\operatorname{Im}W_0(-x+i0)/\pi\). At \(e^{-1}\), \(W'_0\) has at most an inverse-square-root singularity, so there is no atom. Thus all finite endpoints are continuity points and the preceding weighted convergence gives (2).

Finally in the scaled Lambert parameterization put \(\alpha_0=-\kappa+d\) at the lower crossing. Its equation is \(d e^{-d}=(1+\kappa)e^{-1-\kappa}\) with the small root \(d\in(0,1)\). Thus \(d\sim(1+\kappa)e^{-1-\kappa}\) and the original lower support endpoint is \(d/(1+\kappa-d)\sim e^{-1-\kappa}\). This also proves the assertion for \(\beta>1\).
