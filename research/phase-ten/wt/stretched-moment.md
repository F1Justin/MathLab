# A stretched-exponential correction to the WT exterior-moment lower bound

Use $B=V*V$, $e_B$, $T_B$, $\zeta_B$ and the fixed small threshold $e_*$ of the [central-zero theorem](superpolynomial-moment.md). There are constants $c>0$ and $R_0<\infty$, depending only on the target ramp, such that every even integrable window supported in $[-R,R]$ with $R\ge R_0$ and $e_B\le e_*$ satisfies
\[
 T_B\ \ge\ \exp\left(-2R\operatorname{Im}\zeta_B
                         +c\frac{R^{1/4}}{\sqrt{\log R}}\right).       \tag{1}
\]
Since $|\zeta_B-z_0|\le C e_B$, one may replace the first exponent by $-2\rho R-C R e_B$. Thus the positive correction persists with order $R^{1/4}/\sqrt{\log R}$ whenever $R e_B=o(R^{1/4}/\sqrt{\log R})$. All estimates below hold for signed $B$ with the absolute exterior moment.

**Uniform truncation bound for the tilted exterior transform.** Set $\rho_R=\operatorname{Im}\zeta_B$, $a_R=C_B'(\zeta_B)$, $M=T_B e^{2\rho_R R}$, $S(v)=R\widehat B(\zeta_B+v/R)$. There are $a_*,a^*>0$ with $a_*\le |a_R|\le a^*$, uniformly over all the windows under consideration. For every integer $d\ge1$ the exterior Taylor polynomial $P$ of degree at most $d$ from the central-zero proof satisfies, whenever $|v|\le c_1R$ for a fixed sufficiently small $c_1$,
\[
\begin{split}
 |[v^j]P|&\le C M(C_1/R)^j,\\
 |S(v)-a_R v-e^{-2iv}P(v)|
 &\le C |v|^2/R+RT_B+C M e^{2\operatorname{Im}v}(C_1 |v|/R)^{d+1}. \tag{2}
\end{split}
\]
The constants are independent of $d$. Indeed for $s=2R-x$, $1\le x\le2R$, one has
\[
 \sup_{0\le s\le2R-1}\frac{R}{2R-s} e^{-\rho s/8}\le C,
 \qquad s^j e^{-\rho s/8}\le j!(8/\rho)^j.
\]
The first bound follows from $2R-s\ge R$ up to $s=R$ and exponential decay afterwards. Together they give $\int s^j e^{|v|s/R}d|\mu_R|(s)\le C M j!(8/\rho)^j$ for the tilted measure of the linked proof, since $\rho_R\ge\rho/2$ and $c_1\le\rho/4$. Taylor's remainder divided by $(d+1)!$ gives (2). The negative exterior interval costs at most $RT_B$, and Taylor's formula at the central zero costs $C|v|^2/R$.

Choose a fixed sufficiently small $\kappa>0$, to be specified by constant inequalities below, and put
\[
 d=\left\lfloor \frac{\kappa R^{1/4}}{\sqrt{\log R}}\right\rfloor,
 \qquad W=1000d^2\log(d+2),\qquad J=20d\log(d+2).
\]
Suppose $M\le e^d$. Then $RT_B\le R\exp(d-\rho R)=o(1)$. With $b_0=\min(1/2,a_*/(8\exp(1)))$, first consider $\|P\|_{|v|\le1}<b_0$. On $|v|=1/2$, the exponential polynomial perturbation of $a_R v$ is at most $e b_0$. All errors in (2) there are $o(1)$, so Rouché would give one zero of the square $S$. We may therefore take $\|P\|\ge b_0$.

If $b_0\le\|P\|\le1$, set $s=0$. If $\|P\|>1$, choose $s\in[0,d]$ with $e^{-2s}\|P(\cdot-is)\|_{|v|\le1}=1+s$. Such a point exists since the left side at $s=d$ is at most $2C M e^{-2d}=o(1)$ by the coefficient bound in (2) and $C_1(d+1)/R<1/2$. Write
\[
 U(w)=a_R(w-is)/(1+s),\qquad Q(w)=e^{-2s}P(w-is)/(1+s),
 \qquad H(w)=U(w)+Q(w)e^{-2iw}.
\]
In both cases $b_0\le\|Q\|_{|w|\le1}\le1$. The corresponding exact function is $S(w-is)/(1+s)$ and has only even-multiplicity zeros.

**A uniformly isolated simple zero of $H$.** There is a $t\in\pi\mathbb Z\cap[W,2W]$ at distance at least $2J$ from every zero of $Q$. Each of its at most $d$ roots removes at most $4J/\pi+2$ candidates, while the interval contains at least $W/\pi-1$ candidates. On $|w-t|\le J$ choose an analytic logarithm $\ell(w)=\log(-U(w)/Q(w))$ whose imaginary part at $t$ is in $[-\pi,\pi]$. Throughout the disk
\[
     |\ell'(w)|\le 1/(W-J)+d/J\le1/5
\]
for large $d$, by the logarithmic derivatives of the two polynomials.

We record bounds on the value of this logarithm. Cauchy's coefficient bound gives $|Q(t)|\le(d+1)(2W)^d$. Choose $z$ in the unit disk with $|Q(z)|\ge b_0$. Comparing factors at $t$ and $z$ gives $|Q(t)|\ge b_0(5W)^{-d}$. A root $\xi$ with $|\xi|\le4W$ gives a ratio at least $1/(5W)$ by separation. A root farther than $4W$ gives a ratio at least $1/3$. Also $a_*/\sqrt2\le |U(t)|\le a^*(2W+1)$, directly from $t\ge1$. Since $\log(5W)=(2+o(1))\log d$, it follows that $|\ell(t)|\le 6d\log(d+2)$ for large $d$, uniformly in $Q$ and $s$. The map $w\mapsto t+i\ell(w)/2$ sends the closed disk of radius $J$ into the disk of radius $J/2$ and is a contraction there. Its fixed point $w_*$ solves $e^{-2iw_*}=-U(w_*)/Q(w_*)$ because $t\in\pi\mathbb Z$.

Fix $h=1/8$. At $w=w_*+u$, $|u|\le h$, write
\[
       H(w)=U(w)\big[1-\exp(-2iu-\ell(w)+\ell(w_*))\big].
\]
The exponent inside the brackets has modulus between $(2-1/5)|u|$ and $(2+1/5)|u|<1/2$. Hence $w_*$ is the only zero in this disk and is simple. On its boundary $|H|\ge c_2>0$ uniformly, since $|1-e^v|\ge|v|/2$ for $|v|\le1/2$ and $|U(w)|\ge a_*(W-J)/(1+d)\ge a_*/2$ for large $d$.

The exponential factor on this particular boundary has a better bound than on the full radius-$J$ disk. At $w_*$, the factor comparison for $Q(t)$ still gives $|Q(w_*)|\ge b_0(5W)^{-d}$: every root of modulus at most $4W$ is still at distance at least $J$ and all farther roots give ratios at least $1/3$. Therefore on $|w-w_*|=h$,
\[
 e^{2\operatorname{Im}(w-is)}
       \le e^{2h}|U(w_*)/Q(w_*)|\le C W(5W)^d .                     \tag{3}
\]

**Comparison with the square.** On this circle $|w-is|\le3W$ for large $R$ and $W/R\to0$. Applying (2) and (3) and dividing by $1+s\ge1$ bounds the difference between $H$ and the exact square up to normalization by
\[
       C_2 W^2/R+RT_B+C_3 M(C_4 W^2/R)^{d+1}.                       \tag{4}
\]
There is an absolute $C_5$ with $W^2/R\le C_5\kappa^4$ for all large $R$, by the choices of $W,d$. Fix $\kappa$ so that $C_2 C_5\kappa^4<c_2/3$ and $C_4 C_5\kappa^4<e^{-3}$. Under $M\le e^d$ the other two summands in (4) tend to zero. Rouché would again count exactly one zero of an entire square. This contradiction gives $M>e^d$ for all sufficiently large $R$, proving (1) with any $c<\kappa$.

The correction in (1) quantifies the local simple-zero obstruction. The global [band-limited argument](band-limited-moment.md) obtains exponent $\rho$ for vanishing interior errors and the sharp polynomial factor in the signed relaxation for exponential interior errors. The corresponding optimality question under the full WT covers remains open.
