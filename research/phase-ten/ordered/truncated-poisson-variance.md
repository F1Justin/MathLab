# The relative variance of a lower-truncated Poisson law

Fix an integer \(j\ge1\). For \(r>0\), let \(K\) have probabilities proportional to \(r^k/k!\) on the integers \(k\ge j\). Its mean and variance are denoted by \(\mu,\sigma^2\). Then
\[
             v(r)=\frac{\sigma^2}{r}
\]
is strictly increasing from \(1/(j+1)\) to \(1\).

In the beta remainder integral put \(F(r)=\mathbb E e^{rT}\) for \(T\sim{\rm Beta}(1,j)\). Under the tilt proportional to \(e^{rT}\), write \(\alpha=\mathbb E_r T\) and \(\beta=\operatorname{Var}_r T\). The mean identity for the [truncated Poisson law](cutoff-nine-global-real.md), logarithmically differentiated in the two representations \(Y_j=r^jF/j!\) and \(Y_j'=Y_j+r^{j-1}/(j-1)!\), gives
\[
    \mu=j+r\alpha=r+a,\qquad a=j/F(r),\qquad
    v=\mu'=1-a\alpha,\qquad v'=a(\alpha^2-\beta).
\]
The tilted density \(f(x)\propto e^{rx}(1-x)^{j-1}\) on \(0<x<1\) is log-concave. Its survival function \(S(x)=\Pr_r(T>x)\) is log-concave on the nonnegative half-line. Indeed
\[
      S(x)/f(x)=\int_0^\infty f(x+h)/f(x)\,dh
\]
decreases, using log-concavity of \(f\) and its extension by zero above one. Hence the hazard \(f/S\) increases and \(\log S\) is concave. As \(S(0)=1\), this gives \(S(x+y)\le S(x)S(y)\). The inequality is strict on a set of positive area since \(S>0\) below one and \(S=0\) above one. Integrating on \(x,y\ge0\) gives
\[
          \mathbb E_r T^2/2=\int_0^\infty uS(u)\,du
                    <\left(\int_0^\infty S(u)\,du\right)^2=\alpha^2 .
\]
Thus \(\beta<\alpha^2\), so \(v'>0\). At zero \(\alpha(0)=1/(j+1)\) and \(a(0)=j\). At infinity \(a\to0\) and \(0<\alpha<1\). This proves both endpoint values.

## A radius-dependent modulus bound

Let \(\varphi(t)=Y_j(re^{it})/Y_j(r)\) and \(t_*\) be its first negative-ray angle. If a known bound \(t_*\le b\) obeys
\[
  rb^2< \frac{2}{1+\sqrt{1-v(r)}},
  \qquad 1-\frac{rv(r)b^2}{2}>\frac{\sigma}{\mu},
\]
then the modulus strictly decreases and the argument strictly increases up to \(t_*\). Every point with \(t_*<t\le\pi\) has strictly smaller modulus than \(\lvert\varphi(t_*)\rvert\). In fact centering the characteristic function gives \(\lvert\varphi(t)\rvert\ge1-rv(r)t^2/2\). The first inequality places this lower bound above \(\sqrt{1-v(r)}\) for \(0\le t\le b\). Apply the differential comparison for \(H=|\varphi|^2\) and the bound \(\lvert(\arg\varphi)'-\mu\rvert\le\sigma/|\varphi|\) in the [cutoff-nine proof](cutoff-nine-global-real.md). The permitted upper value of \(rb^2\) increases strictly with \(r\).
