# A single noncentral zero determines the reduced Jack parameter

*Candidate proof generated and internally checked by OpenAI Codex. Independent review is welcome.*

Use the notation and results of [BT-LINEAR.md](BT-LINEAR.md). We extend the root branches to $-1\le\alpha\le1$ using the coefficients

```math
(1-\alpha)^{-\epsilon}c_{\mu,H}(p;\alpha),
           \qquad \epsilon=H\bmod 2,\quad H=2g.
```

At $\alpha=1$ this uses division of polynomials before evaluation. At 0 and 1 the assertions about these extensions concern the normalized coefficients only. Write $p_k(\alpha)$ for the $k$-th interior zero in increasing order and $p_k^\circ(j)$ for the corresponding ordinary zero at integer genus $j=\lfloor H/2\rfloor$. As before put $d=|\mu|,\ n=\ell(\mu),\ m=d-1,\ r=d+n-2+H,\ \lambda=r/m,\ u=d(1-1/m)^r,\ \eta=(1+\lambda)u/d,\ x_k=k/m$.

Define two functions, positive for $x>0$, by

```math
\chi_\sigma(x)=\frac{\sinh x+\sigma x}{\cosh x+\sigma},
            \qquad \sigma\in\{+1,-1\},\quad
            \chi_\sigma(0)=0,\quad\chi_\sigma(\infty)=1 .
```

For real $\alpha$ with $|\alpha|\le1$ put

```math
\mathcal X_H(\alpha)=
   \begin{cases}
      \chi_{(-1)^H}(H\log(1/\alpha)),&0<\alpha\le1,\\
      1,&\alpha=0,\\
      \chi_{-}(H\log(1/|\alpha|)),&-1\le\alpha<0.
   \end{cases}
```

**Theorem S.** For absolute $C,d_0$, all $d\ge d_0,\ r\ge Cm$, all profiles and all $k\ne m/2$, the signed relative displacement satisfies

```math
\frac{\partial_\alpha p_k(\alpha)}
            {p_k^\circ(j+1)-p_k^\circ(j)}
       =\frac{\mathcal X_H(\alpha)}2
                        \left(1+O\left(\eta+\frac{\log(2d)}{d}\right)\right).
                                                                    \tag{S1}
```

The branches are real analytic, with derivative exactly zero at $\alpha=\pm1$. The quotient is strictly positive throughout $(-1,1)$. Thus $p_k(\alpha)$ is strictly increasing for $k<m/2$ and strictly decreasing for $k>m/2$. In the original problem, $b=-2$ maximizes the distance to $x_k$, while the infimum is its limit at $b\to0$. At prescribed profile, genus and noncentral index, two admissible $b$'s give the same zero exactly when $1+b$ is the same or reciprocal.

In contrast to an additive asymptotic for the displacement, the derivative estimate retains its relative precision for parameters arbitrarily close to either endpoint. For example the two small-argument asymptotics are $\chi_+(x)\sim x$ and $\chi_-(x)\sim x/3$. The signs in the theorem are for $p=1/(1-t)$, an increasing coordinate on the negative $t$-axis.

## 1. An exact finite sum and its error

We give details of differentiation since an estimate for the values at real parameters alone would not suffice. We use $Q=\lfloor\delta d\rfloor$ and $Z(\alpha)$ of §2 of [BT-LINEAR.md](BT-LINEAR.md), with $0\le p\le1$. We work with either a single term $a_m(\alpha)$ or a paired term $L_H$ as in (M13). In this proof take the single expression at centers $|\alpha_0|<e^{-v_0}$, the paired one otherwise, with a fixed small $0<v_0<1/12$. Decrease $\delta$ if necessary so that $\delta<(1-e^{-v_0})/3$. Each choice is local on a neighborhood of the center. Define

```math
\mathcal A=
 \begin{cases}
 Z(\alpha), &\text{single},\\
 \displaystyle\frac{a_m(\alpha)Z(\alpha)+(-\alpha)^H a_m(1/\alpha)Z(1/\alpha)}
                  {a_m(\alpha)+(-\alpha)^H a_m(1/\alpha)},&\text{paired}.
 \end{cases}
```

Thus at real parameters there is an exact equality

```math
F(p,\alpha):=\frac{(-1)^m m^{-r}c_{\mu,H}(p;\alpha)}{B_m(p)L_H(\alpha)}
         =\Im(e^{\mathrm i\pi mp}\mathcal A)+E(p,\alpha).             \tag{S2}
```

We will use $F$ at the removable values as well. Let $\chi=\mathcal X_H(\alpha)$. Uniformly when $\lambda$ is sufficiently large, for some absolute $c>0$,

```math
|E|+|\partial_p E|\le e^{-c r},\qquad
                       |\partial_\alpha E|\le \chi e^{-c r}.         \tag{S3}
```

First, the argument for (Q12) up through division by $(1-\alpha)^\epsilon$ applies at every $r\ge Cm$, with no upper bound on $r$. The contour estimate (P12) is independent of $r$, and each missing row still costs $\exp(Kd)(L/m)^r$ because $0\le r-H\le2d$. The cutoffs ensure inactive rows are never crossed. The numerator of the error in (S2), before dividing by $B_m L_H$, is polynomial in $p$ of degree at most $d$, using the sine identity (M9) and $\deg S_h^\alpha\le h$. For complex $\alpha$, use the pole sums with real sine factors in place of the imaginary-part notation. By (P11) and the maximum modulus argument in (Q12), this error numerator divided by $(1-\alpha)^\epsilon$ is holomorphic and bounded by $(d!)^{-1}\exp(Kd-c_4r)$ throughout the disk $|\alpha-\alpha_0|\le d^{-8}$. The same bound with an extra factor $O(d^2)$ holds for its $p$-derivative by Markov's polynomial inequality on $[0,1]$ (rotate the value of the derivative to the real axis before taking real parts). From (M9), $B_m^{-1}\le 2\pi 4^m$ and $|\partial_p\log B_m|\le Kd\log(2d)$ by the gamma formula.

Here is a lower bound for the remaining denominator on smaller disks. In the paired case set $\alpha=s e^{-v}$ with $s$ the sign of the center. For $0\le v\le v_0$, with holomorphic continuations nearby, write

```math
(-\alpha)^H\frac{a_m(1/\alpha)}{a_m(\alpha)}
                  =\sigma e^{-L(v)},\qquad L(v)=Hv+\ell(v),
 \qquad \sigma=\begin{cases}(-1)^H,&s=1,\\-1,&s=-1.\end{cases}
```

From $a_m(\alpha)=\prod_{k=1}^m(k+\alpha)^{-1}$,

```math
\ell(v)={\bf1}_{s=-1}v+
           \sum_{k=1+{\bf1}_{s=-1}}^m
                    [\log(k+s e^v)-\log(k+s e^{-v})].               \tag{S4}
```

The $k=1$ factor for $s=-1$ has ratio $-e^{-v}$. The logarithms in (S4) are real on the real interval. Hence $\ell$ is odd and its first three derivatives are $O(\log(2d))$ on a fixed neighborhood, by summation of $O(1/k)$. In particular $L(v)\asymp Hv$ for real positive $v$, since $H\ge r-2d$. Also

```math
|1+\sigma e^{-L(v)}|
    \asymp \begin{cases}1,&\sigma=+1,\\
                         \min(1,H|v|),&\sigma=-1
          \end{cases}
```

on disks $|v-v_{\rm real}|\le c'/H$ about these real centers, for small enough $c'>0$. Indeed for $Hv_{\rm real}\le1/4$ use the Taylor bound near zero and $L(v)/v=H+O(\log(2d))$; otherwise $\Re L$ is bounded away from zero there.

It follows that $|L_H/(1-\alpha)^\epsilon|\ge c''/d!$ on all parameter disks of radius $(d+r)^{-10}$ about the real centers, for large $d$. In the paired case a vanishing factor for $\sigma=-1$ is canceled by $1-\alpha$ for $s=+1$ or by the pole of $a_m(\alpha)$ at $-1$ for $s=-1$. All other factors in $a_m$ have product bounded below by a constant times $1/d!$, by comparison with the real center and summing reciprocal distances. The single case is immediate by the same comparison. These observations bound $E,\partial_p E$ on the smaller disks, and Cauchy's inequality gives bounds also on the first two parameter derivatives of $E$ at real parameters, at a cost polynomial in $d+r$. All costs are absorbed into $e^{-cr}$ by choosing $C$ large. In the paired formula both terms defining $E$ in (S2) are unchanged under $v\mapsto-v$, by (M5) and interchange of the two summands. Consequently $\partial_v E(0)=0$, so the real derivative is also $O(v e^{-cr})$ by the second derivative bound. Since $\chi_\sigma(x)\asymp\min(1,x)$ for $x\ge0$, this proves (S3) after reducing $c$.

## 2. Derivatives of the primary logarithm

Put $w(p)=|1-2p|\sin(\pi p)$, and

```math
B(p)=B_d^\circ(p)\sin(\pi p),\qquad
     U=u/d,\quad V=-(u/m)B(p),\quad \kappa=\eta+1/d.
```

Thus $|V|\asymp Uw(p)$, and $B$ has a uniform Lipschitz constant by (Q17). We use the following bounds for $Y(\alpha)=\log Z(\alpha)$, with the branch chosen below. For $|\alpha|\le 5/4$,

```math
|Y|\le Ku,\qquad |\partial_\alpha Y|\le KU,\qquad
    |\partial_p Y|\le Ku\log(2d),\qquad
    |\partial_p\partial_\alpha Y|\le KU\log(2d).                      \tag{S5}
```

On the real parameter interval $[-6/5,6/5]$,

```math
|\Im\partial_p Y|\le Ku,\qquad
  \Im Y(\alpha)=c(p)+\alpha V+D(\alpha,p),\qquad
   \max_{0\le i\le3}|\partial_\alpha^i D|\le K\kappa |V|               \tag{S6}
```

where the last two assertions involving $D$ are needed only at $w(p)\ge c_0/d^2$, for a fixed $c_0>0$. We may use $c(p)=\Im Y(0)$.

For (Q9), (Q13) gives $Y=P_\alpha+\log(1+O(e^{-c'd}))$ with a holomorphic error on $|\alpha|\le 7/5$, using the branch near 1 and increasing the lower bound on $\lambda$ to absorb $e^{Ku}$. The same exponential precision with possibly smaller $c'$ holds after one $p$-derivative. In detail, the tail bound for $Z$ uses (Q8), also valid for $\partial_p S_h^\alpha$ by applying Cauchy in the larger $p$-disk. Further, $|\partial_p\log R_h|\le Kh\log(2d)$ by multiplying consecutive ratios as in (Q17). The tail of $e^{P_\alpha}$ is estimated on the same argument circle of radius $h_*$ as in (Q13), where the derivative of the polynomial exponent at fixed argument is $O(h_*)$ by (Q10). Differentiating $T_p^h$ in the tail adds a factor $O(h\log(2d))$ inside its geometric majorant. These factors cost only a polynomial in $d$ in the tail estimates. This proves the derivative claim, also for the logarithm by division and the bound on $P_\alpha$.

Termwise (Q10) now gives (S5), using the parameter derivative gain $1/d$. For real parameters the sine estimates before (Q14) and (Q17) bound the imaginary $p$-derivative by $Ku$. They also give for the sum from $h=2$ onward in $\Im P_\alpha$, after one through three parameter derivatives, the bound $K U\eta w(p)$. For the extra parameter derivatives use Cauchy's inequality on the holomorphic coefficients and their $p$-derivatives, preserving parity. The first term is

```math
u B(p)\frac{m+\alpha}{m-1+2\alpha},
      \qquad \frac{m+\alpha}{m-1+2\alpha}
                       =1+\frac{1-\alpha}{m}+O(d^{-2})
```

with the same last error bound for its first three derivatives. Subtracting the value at zero and using the lower bounds on $u$ in (Q9) and on $w(p)$ proves (S6).

For $\lambda>K_1\log(2d)$, take $K_1\ge12$. Equations (Q8) and (M9) give directly

```math
Y=-uR_1 e^{-\mathrm i\pi p}S_1^\alpha/d+O(u^2).
```

Indeed $Z$ is now near 1, with tail from $h=2$ bounded by $\sum_{h\ge2}(Ku/h)^h$ since $1-h/m\le(1-1/m)^h$. The error costs at most $K u^2\log(2d)$ after a $p$-derivative as above. All these estimates hold on the larger parameter disk, so they may also be differentiated up to three times in $\alpha$ on the smaller one. Now $u\le d(2d)^{-12}$, hence $u^2=O(Uw(p)/d)$ on the required range of $w$. The same first-term calculation proves (S5)–(S6) here too.

## 3. The logarithm after pairing

For the following calculation $p$ is fixed. In the single case write $Y_{\rm eff}=Y$. In the paired case use $v$ and $\sigma$ as in §1 and put

```math
\begin{aligned}
 A(v)&=\tfrac12[Y(se^{-v})+Y(se^{v})],\\
 G(v)&=\frac{Y(se^{-v})-Y(se^{v})}{2v},\\
 h_\sigma(x)&=\frac{1-\sigma e^{-x}}{1+\sigma e^{-x}},
       \qquad T(v)=v h_\sigma(L(v)).
 \end{aligned}
```

These definitions are continuous at 0 for $A,G,T$. Each is even, by (S4). In particular $h_+=\tanh(x/2)$, $h_-=\coth(x/2)$, and

```math
(x h_\sigma(x))'=\chi_\sigma(x).
```

We will use the uniform estimates

```math
T=O(v+1/H),\qquad
   T'=\chi_\sigma(Hv)\left(1+O(\log(2d)/H)\right).                   \tag{S7}
```

The first follows from $L\asymp Hv$. For the second write

```math
T'=\chi_\sigma(L)+(vL'-L)h_\sigma'(L).
```

By (S4) and oddness, $vL'-L=O(v^3\log(2d))$. The explicit formulas give $|x\chi_\sigma'(x)|\le K\chi_\sigma(x)$, since near zero the functions have nonzero linear term, at infinity they approach 1 exponentially up to a polynomial, and elsewhere are positive and smooth. Thus $L=Hv(1+O(\log(2d)/H))$ allows replacement of $\chi_\sigma(L)$ as claimed. For $0<L\le1$, $|h_\sigma'(L)|\le K/L^2$, and for $L\ge1$ it is $O(e^{-L})$. These give the stated relative error also for the second term.

With $\operatorname{sinhc}(z)=\sinh(z)/z$, continued at zero, set

```math
Y_{\rm eff}= A(v)+\log W(v),\qquad
  W(v)=\cosh(vG(v))+T(v)G(v)\operatorname{sinhc}(vG(v)).
                                                                    \tag{S8}
```

Direct expansion gives $e^{Y_{\rm eff}}=\mathcal A$. By (S5), $|G|\le KU,\ |G'|\le KvU$ on this interval, since $G$ is even and the next two derivatives of $\partial_\alpha Y$ are bounded by $KU$ on a slightly smaller disk by Cauchy. Similarly $|A'|\le KvU$. Since $U\le e^{-\lambda}$,

```math
|W-1|\le K(v+1/H)U<1/2.
```

Take the logarithm near 1. Throughout both cases,

```math
\begin{aligned}
 |Y_{\rm eff}|&\le Ku,\qquad
 |\partial_p Y_{\rm eff}|\le Ku\log(2d),\qquad
 |\Im\partial_p Y_{\rm eff}|\le Ku,\\
 |\partial_\alpha Y_{\rm eff}|&\le KU\chi .
 \end{aligned}                                                       \tag{S9}
```

For the paired case $|\partial_p G|\le KU\log(2d)$ by (S5), giving that bound on the $p$-derivative of $\log W$, which is $O(u)$. For the parameter derivative use $v\le K\chi,\ |T'|\le K\chi$, then $|\partial_v W|\le K\chi U$, and $|dv/d\alpha|\le e^{v_0}$. In the single case $\chi=1+O((1+H)e^{-Hv_0})$ uniformly, and the assertions follow from (S5)–(S6).

### 3.1. Keeping the small imaginary factor

We prove for $w(p)\ge c_0/d^2$

```math
\Im\partial_\alpha Y_{\rm eff}
                  =\chi V\left(1+O\left(\kappa+\frac{\log(2d)}H\right)\right).
                                                                    \tag{S10}
```

The single case follows directly from (S6). In the paired case (S6) gives

```math
\begin{aligned}
 \Im A'&=s V\sinh v+O(v\kappa |V|),\\
 \Im G&=-s V\operatorname{sinhc}(v)+O(\kappa |V|),\\
 \Im G'&=-s V\operatorname{sinhc}'(v)+O(v\kappa |V|).
 \end{aligned}                                                       \tag{S11}
```

For the error in $G'$, the centered difference of the error in (S6) is the average of its derivative in the signed $v$-coordinate over $[-v,v]$. Its first derivative is zero at zero by evenness and its second derivative is bounded using the third derivative from (S6). This explains the factor $v$.

The nonlinear part of the logarithm obeys

```math
\left|\Im\frac{d}{dv}\big(\log W-TG\big)\right|
                                      \le K \chi U |V| .              \tag{S12}
```

To see this, view

```math
\log(\cosh(vz)+Tz\operatorname{sinhc}(vz))-Tz
```

as an analytic function near $z=0$ for the real $v,T$ in their bounded ranges. Its Taylor series starts at $z^2$, has real coefficients even in $v$ at fixed $T$, and the coefficients of $z^k$ and their first two partial derivatives are bounded by $K^k$ on a common smaller domain by Cauchy's inequality. Their derivatives along $v\mapsto(v,T(v))$ are therefore $O(K^k(v+\chi))$. Use $|\Im G^k|\le k|G|^{k-1}|\Im G|$, and the bound

```math
|(\Im G^k)'|\le k |G|^{k-1}|\Im G'|
              + k(k-1)|G|^{k-2}|\Im G|\,|G'|
```

with (S11) and the bounds before (S9). Summing with $KU$ small proves (S12).

Substituting (S11) in (S8) and using $d/d\alpha=-s e^v d/dv$ now yields

```math
\Im\partial_\alpha Y_{\rm eff}
       =V e^v\left[-\sinh v+ T'\operatorname{sinhc}(v)
                              +T\operatorname{sinhc}'(v)\right]
                          +O(\chi\kappa |V|).                         \tag{S13}
```

We verify that the factor multiplying $V$ equals $\chi(1+O(\log(2d)/H))$. For $Hv\le1$, (S7) and $v=O(\chi/H)$, $T=O(1/H)$, give this immediately. For $x=Hv\ge1$, first replace $T,T'$ by $v h_\sigma(x),\chi_\sigma(x)$, respectively. The error for $T'$ is covered by (S7), while the error in $T$ is $O(v\log(2d)/H)$ because $|x h_\sigma'(x)|\le K$ for $x\ge1/2$. With these replacements the factor is

```math
e^v[-\sinh v+\cosh v\,h_\sigma(x)+H\sinh v\,h_\sigma'(x)].
```

Subtract $\chi_\sigma(x)=h_\sigma(x)+x h_\sigma'(x)$. The difference is

```math
(e^v\cosh v-1)(h_\sigma(x)-1)
       +(e^v\operatorname{sinhc}(v)-1)x h_\sigma'(x),
```

which is $O(v(1+x)e^{-x})=O(1/H)$. Since $\chi_\sigma(x)$ is bounded below away from zero here, this proves (S10). At the endpoint it holds by evenness of (S8).

## 4. Differentiating the zeros

Put $\Phi=\pi mp+\Im Y_{\rm eff}$, and divide (S2) by $\exp(\Re Y_{\rm eff})$. The result is

```math
e^{-\Re Y_{\rm eff}}F=\sin\Phi+\widetilde E .
```

The bounds (S3) still hold for $\widetilde E$ after decreasing $c$, by (S9). The derivative $\partial_p\Phi$ is $\pi m+O(u)$. Also $\Phi(0)=0,\ \Phi(1)=m\pi$, since the sine contributions vanish, with the specified logarithm branches. One can see this directly for (Q9) from the real exponent at each endpoint and the exponentially small relative error in (Q13). For the longer lengths the logarithm of $Z$ is taken near 1. Thus each of the $m-1$ interior roots satisfies

```math
\Phi(p_k)=k\pi+O(e^{-cr}).
```

This follows by the half-integer phase test in Theorem Q, which applies to the normalized polynomials also at $\alpha=0,1$. At a root $|\cos\Phi|\ge1/2$. The same test and the degree bound give simplicity, so these ordered roots are real analytic by the implicit function theorem, including at both ends by the local continuation of the normalized polynomial.

By (Q19) and its large-length counterpart (N1), $|p_k-x_k|\le K U w(x_k)$, so $w(p_k)\asymp w(x_k)\ge 2/m^2$ and $B(p_k)=B(x_k)(1+O(U))$ for noncentral roots. This justifies the lower bound used in (S6) and (S10), with a sufficiently small absolute $c_0$. At a root differentiate the last sine equation implicitly using (S9)–(S10). Since $e^{-cr}=o(u d^{-A_0})$ for every fixed $A_0$ uniformly in $r\ge Cm$ as $d\to\infty$, the errors are negligible even relative to $\chi |V|$ for arbitrarily small positive $\chi$. We obtain

```math
\partial_\alpha p_k(\alpha)
         =\chi\,\frac{u B(x_k)}{\pi m^2}
                     \left(1+O\left(\kappa+\frac{\log(2d)}H\right)\right).
                                                                    \tag{S14}
```

For $\chi=0$, the vanishing is exact by (M5), or by the evenness already proved. Applying (Q18)–(Q19) to a length change by two at the ordinary parameter, at starting length $r-\epsilon$, gives

```math
p_k^\circ(j+1)-p_k^\circ(j)
                    =\frac{2u B(x_k)}{\pi m^2}(1+O(\kappa)).
```

For lengths above (Q9) use (N1) at the two even excesses: $q^{-\epsilon}(1-q^2)=2/m+O(m^{-2})$ for $q=1-1/m$, and the two individual relative errors are $O(1/(mH))$. The ranges overlap by the choice of $K_1$. Dividing proves (S1), since $H\gg d$. The signs are strict on the entire open interval after increasing $C,d_0$. The extrema and the identification of $1+b$ up to inversion follow from these signs, Theorem Q and (M5). $\square$
