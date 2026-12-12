# The margin at a tied Airy rank

Use the [counting theorem and its short-weight criterion](ordinary-margin-count.md#resolving-cancellations-in-the-short-weights).
Among fixed ranks the only ambiguity in the leading terms occurs when
\[
 p=3k+2,\quad k\ge1,\qquad
 \ell=\beta=2k+1,\qquad
 \alpha_i=-E_\ell(pd)^{2/3}/b_p,\qquad d=d_p=\frac{a_p}{(p-1)!}.
\]
Here \(i\) is fixed and \(-\alpha_i\) is a zero of
\(\mathcal J(v)=\int_{\mathbb R+\mathrm i}e^{\mathrm i(vw+w^3/6)}\,dw\).
Write \(\alpha=\alpha_i\), \(g=DA\), and set
\[
 \begin{aligned}
 P(R)&=p(R+1)g(R)-(R+p)Dg(R)+(p-1)(R+1),\\
 C&=\frac{2(p-1)}3\,\alpha(pd)^{1/3},\\
 F(t)&=(1+pt)^{k-1/3}(1+2t)^{1/3}(1+t)^{-2/3}
      =\sum_{r\ge0}F_r t^r .
 \end{aligned}
\]
The series is taken at zero, with \(F_0=1\).

**Theorem.** Form the polynomial
\[
 \mathcal P(R)=P(R)+C\sum_{r=0}^{k+1} F_r R^{k+2-r}
       -\frac{p-1}{6}\big(R^2+(p+5)R\big)
       +\mathbf 1_{\{k=1\}}\frac{C^2}{300d}R.                   \tag{1}
\]
Its degree \(m\) lies between 1 and \(k+1\). With
\(\kappa=[R^m]\mathcal P(R)\) one has
\[
      M_{n,i}-1/p\sim \frac{\kappa}{p^2d}\,R_f^{\,m-p-1}.
\]
If the coefficients from \(R^{k+1}\) down to \(R^2\) all vanish,
then \(\kappa<0\) and the difference is asymptotic to
\(\kappa/(p^2 n)\).
Consequently the strict and weak counts at \(1/p\) are eventually
both \(i\) for a negative sign and both \(i-1\) for a positive sign,
by the [fixed-rank limits and exclusion of diverging ranks](ordinary-margin-airy.md#resolving-the-minimum).

Every fixed rank can realize every degree in this range, with
either sign at each degree \(m\ge2\). For a prescribed
\(\alpha\), take \(d\) sufficiently large and impose the short-weight
equalities down to \(l=\ell-1\). Then cancel successively the
coefficients of \(R^{k+2},\ldots,R^2\) in (1). At step
\(\ell\le l\le p-1\) the coefficient from \(P\) is
\[
          \frac{l a_{p-l}-p a_{p-l+1}}{(p-l-1)!}.
\]
This determines \(a_{p-l}\) uniquely. Each resulting weight is
\(p^l a_p/l!+O(d^{1/3})\) by induction, hence positive. At the
first step \(p^2d E_\ell=-C\), exactly the required tie.
With all these cancellations the degree is 1. For any
\(2\le m\le k+1\), perturb \(a_{m-1}\) slightly in either direction.
This changes the coefficient of \(R^m\) by a positive multiple
of the perturbation while preserving all higher cancellations.

## A sign test on the exact fold contour

Write \(R=R_f\) throughout the proof. With ordinary derivatives in
\(z\), define
\[
 \begin{gathered}
 E_x(z)=A(z)-xB(z)-n\log z,\qquad E=E_{x_f},\\
 T=-E'''(R)\sim U_f\sim pd R^{3k},\qquad \epsilon=T^{-1/3},\\
 c=-E^{(4)}(R)/T,\qquad b=-E^{(5)}(R)/T.
 \end{gathered}
\]
The fold equations give \(E'(R)=E''(R)=0\). The estimates for \(T\)
and \(c,b\to1\) follow from \(x_f e^R\sim U_f\), \(n\sim dR^p\)
and \(B^{(j)}(R)\sim e^R\) for each fixed \(j\).

Let \(x=x_{n,i}\), \(h=z-R\), and write
\(\Phi(H)=[z^n]H(z)e^{A(z)-xB(z)}\), so \(\Phi(1)=0\).
Use the moments \(\mu_j=\Phi(h^j)/\Phi(h)\). Below we prove
\(\Phi(h)\ne0\), \(\mu_0=0,\ \mu_1=1\), and
\[
 \begin{aligned}
 \mu_2={}&-\alpha(2-2c/3)\epsilon^2
   +\left(\frac{c+c^2-b}{3}+\frac2R+\frac2{R^2}\right)\epsilon^3
   -\frac{8\alpha^2}{135}\epsilon^4+o(\epsilon^4),\\
 \mu_3={}&-2\alpha\epsilon^2-c\epsilon^3+O(\epsilon^4),\\
 \mu_4={}&4\epsilon^3+O(\epsilon^4).                             \tag{2}
 \end{aligned}
\]
In the \(\epsilon^2,\epsilon^3\) terms we keep the dependence on
\(R\) since \(\epsilon\asymp R^{-k}\).

By the [coefficient identity](ordinary-root-margin.md#a-common-multiplier-at-a-zero),
\[
 J(z)=A'(z)-xz^p/p!-(n+1)/z,\qquad \Phi(J)=x\dot C_n(-x).
\]
At our fixed rank \(xe^R\sim U_f\). The estimates below imply
\(\Phi(J)/\Phi(h)\sim J'(R)\sim pdR^{p-2}>0\). Thus \(M_{n,i}-1/p\)
has the sign of
\[
 S=-(R+1)R^2\frac{\Phi(f-xz^p/p!)}{\Phi(h)},\qquad
 f(z)=A'(z)+(p-1)(n+1)/z .
\]
Indeed \(f-xz^p/p!=J+p(n+1)/z\), so
\[
 M_{n,i}-1/p=\frac{S}{p(R+1)R^2\Phi(J)/\Phi(h)},
 \qquad p(R+1)R^2\Phi(J)/\Phi(h)\sim p^2dR^{p+1}.
\]
The term with \(x z^p\) is
exponentially small even after multiplication by any fixed power
of \(R\). Write \(L=(p-1)(n+1)-R^2 A''(R)\). Then
\(-R^2 f'(R)=L\) and \((R+1)L=P(R)+o(1)\) by the short-weight
calculation. Taylor expansion gives
\[
 S=P(R)-(R+1)R^2\left(
       \frac{f''}2\mu_2+\frac{f'''}6\mu_3+\frac{f^{(4)}}{24}\mu_4
                                  \right)+o(1),                 \tag{3}
\]
where the derivatives are at \(R\). The local remainder contributes
\(O(R^{p-3}\epsilon^4)=o(1)\), as justified below.

## The moments at a fixed rank

Use \(x(v)=x_f-v/(\epsilon B'(R))\). The root parameter
\(v_n=(x_f-x)B'(R)\epsilon\) tends to \(v_0=-\alpha\)
by the [fixed-rank contour limit](ordinary-margin-airy.md#the-fixed-contour-and-the-first-roots).
For \(x=x(v)\) normalize the positively oriented coefficient integral by
\[
 K_j(v)=\frac R{\mathrm i\epsilon}\oint
       (h/\epsilon)^j e^{E_{x(v)}(z)-E_{x(v)}(R)}\,\frac{dz}{z}.
\]
Thus \(\mu_j=\epsilon^{j-1}K_j(v_n)/K_1(v_n)\).
We give the estimates needed to expand \(K_0\) through order two.

In the circle of radius \(R\), replace the arc
\(|\arg z|\le\delta/R\) by the vertical segment
\(h=-\epsilon+\mathrm i y,\ |y|\le R\sin(\delta/R)\), with horizontal
connectors. Here \(\delta>0\) is fixed sufficiently small.
The [separated arcs](ordinary-contact.md#large-radii) lose
\(\gg T\) at the fold. On the circle the perturbation costs at
most \(O(\epsilon^{-1})\) for \(v\) in any fixed compact set.
On the connectors \(\Re h=o(1),\ |\Im h|\to\delta\), so the
quartic term gives a loss \(\gg T\) there as well. In detail,
on a fixed small disk one has
\[
 E_{x(v)}(R+h)-E_{x(v)}(R)
 =-T\left(\frac{h^3}6+\frac{ch^4}{24}+\frac{bh^5}{120}
                         +O(h^6)\right)
    +\frac v\epsilon\left(h+\frac{h^2}2+\frac{h^3}6+
                O(h^4)+O(e^{-R/2}|h|^2)\right).
\]
The analytic remainders follow from the explicit derivatives, with
\(B^{(j)}(R)/B'(R)=1+O(e^{-R/2})\) for fixed \(j\ge1\).
On the vertical segment the real cubic term is
\(1/6-T\epsilon y^2/2\). The quartic and higher terms together
are bounded above by
\(-c_0 T y^4+O(T\epsilon^2 y^2+T\epsilon^4)\) for some \(c_0>0\).
With \(h=\mathrm i\epsilon w\), the integral on \(w\in\mathbb R+\mathrm i\)
therefore has the majorant
\(C_0(1+|w|)^j e^{C_0|w|-c_0(\Re w)^2}\), adjusting constants.
In particular \(K_j(v)\to\mathcal J^{(j)}(v)\) locally uniformly
and \(K_1(v_n)\to\mathcal J'(v_0)\ne0\).
Any local multiplier bounded by \(C_R |h|^j\) contributes
\(O(C_R\epsilon^{j-1})\) after division by \(\Phi(h)\), apart
from exponentially small tails for multipliers growing at most
polynomially in \(R\) on those arcs. This proves the bounds used
in (3) and in the estimate for \(\Phi(J)\).

Expand the exponential together with \(R/z=(1+h/R)^{-1}\).
One may truncate at \(|\Re w|\le\log(1/\epsilon)\), where
the third-order error is bounded by \(\epsilon^3\) times a fixed
polynomial in \(|w|\) against the Gaussian majorant. The rest
is smaller than any fixed power of \(\epsilon\). In the next
display each derivative acts on \(\mathcal J\) alone.
\[
 \begin{aligned}
 K_0(v)&=\mathcal J(v)+\epsilon P_1(v)+\epsilon^2 P_2(v)
                                      +o(\epsilon^2),\\
 P_1&=-\mathcal J'/R+(v/2)\mathcal J''-(c/24)\mathcal J^{(4)},\\
 P_2&=(v/6)\mathcal J'''-\mathcal J^{(5)}/120
       +(v^2/8)\mathcal J^{(4)}-(v/48)\mathcal J^{(6)}
                                  +\mathcal J^{(8)}/1152 .
 \end{aligned}
\]
Only in \(P_2\) have we taken \(c,b\to1\) and \(1/R\to0\).
At \(v_0\), the derivatives divided by \(\mathcal J'(v_0)\)
for orders 0 through 8 are
\[
    0,\ 1,\ 0,\ 2v_0,\ 4,\ 4v_0^2,\ 24v_0,\quad
                        40+8v_0^3,\ 96v_0^2,
\]
by \(\mathcal J''=2v\mathcal J\).
Consequently \(P_1(v_0)/\mathcal J'(v_0)=-c/6-1/R\),
\(P_1'(v_0)/\mathcal J'(v_0)\to5v_0^2/6\), and
\(P_2(v_0)/\mathcal J'(v_0)=23v_0^2/60\).
The simple zero of \(K_0\) thus satisfies
\[
 v_n=v_0+(c/6+1/R)\epsilon
                   -\frac{47}{90}v_0^2\epsilon^2+o(\epsilon^2). \tag{4}
\]

To compute the moments use the integral of
\((h^r e^{E_x(z)}/z)'\) around the closed contour. For
\(0\le r\le3\), set \(v=v_n\). The preceding bounds and the
Taylor expansion of the derivative give
\[
 \begin{aligned}
 \mu_{r+2}+\frac c3\mu_{r+3}+\frac b{12}\mu_{r+4}
                           +\frac1{60}\mu_{r+5}
  ={}&2\epsilon^3\left(r\mu_{r-1}-\frac{\mu_r}R+
                                   \frac{\mu_{r+1}}{R^2}\right)\\
    &+2v\epsilon^2\left(\mu_r+\mu_{r+1}+\frac{\mu_{r+2}}2+
                                      \frac{\mu_{r+3}}6\right)
        +o(\epsilon^4).                                         \tag{5}
 \end{aligned}
\]
Omit \(r\mu_{r-1}\) when \(r=0\). Here \(-E^{(6)}(R)/T\to1\),
and the next amplitude error is \(O(\epsilon^{r+4}/R^3)\).
Starting with \(\mu_j=O(\epsilon^{j-1})\) for \(j\ge1\),
the first two equations give
\(\mu_2\sim(4v_0/3)\epsilon^2,\ \mu_3\sim2v_0\epsilon^2\).
The equations for \(r=3,2,1\), in that order, now yield
\[
 \begin{aligned}
 \mu_5&=4v_0^2\epsilon^4+o(\epsilon^4),\\
 \mu_4&=4\epsilon^3+(16/3)v_0^2\epsilon^4+o(\epsilon^4),\\
 \mu_3&=2v\epsilon^2-(4c/3+2/R)\epsilon^3
                   +(23/9)v_0^2\epsilon^4+o(\epsilon^4)\\
      &=2v_0\epsilon^2-c\epsilon^3
                  +(68/45)v_0^2\epsilon^4+o(\epsilon^4).
 \end{aligned}
\]
Substitute these and (4) into (5) at \(r=0\). The coefficient
of \(v_0^2\epsilon^4\) in \(\mu_2\) is
\(-47/45-68/135-4/9-1/15+2=-8/135\). This proves (2).

## Collecting the powers of the fold radius

In (3) the terms of orders \(\epsilon^2,\epsilon^3\) from (2) give
\[
 \begin{aligned}
 S_2&=\alpha(R+1)R^2\epsilon^2
               \left(f''(1-c/3)+f'''/3\right),\\
 S_3&=-\frac{(R+1)R^2}{6T}\left[
   f''(c+c^2-b+6/R+6/R^2)-cf'''+f^{(4)}\right].
 \end{aligned}
\]
Only the \(\epsilon^4\) term of \(\mu_2\) can still contribute
at order \(R\), since \(R^{p-1}\epsilon^4=O(1)\). It gives
\[
 S_4=\frac4{135}(R+1)R^2 f''\alpha^2\epsilon^4 .
\]
Thus \(S=P(R)+S_2+S_3+S_4+o(R)\), using
\(R^p\epsilon^4=O(R^{2-k})\).

The cancellations before \(l=\ell\) imply
\(g(z)=g_*(z)+O(z^{k+1})\) at infinity, with
\(g_*(z)=d z(z+p)^{p-1}\). For the three terms \(S_2,S_3,S_4\)
replace \(A'\) by \(g_*/z\), replace \(n,n+1\) by \(n_*\),
and \(x_f B^{(j)}(R)\) for \(j\ge1\) by \(X_*\), where
\[
 n_*=g_*(R)-\frac{Dg_*(R)}{R+1}=dR^2(R+p)^{p-2},\qquad
 X_*=\frac{Dg_*(R)}{R(R+1)}=pd(R+p)^{p-2}.
\]
Indeed the fold gives \(n-n_*=O(R^{k+1})\) and
\(x_f B^{(j)}(R)-X_*=O(R^{k-1})\). In units of their natural
sizes \(R^{p-2}\) for \(T\), 1 for \(c,b\), and \(R^{p-1-j}\)
for \(f^{(j)}\), each error is \(O(R^{-2k-1})\).
The largest term before any cancellations is \(O(R^{k+2})\),
so these replacements cost only \(O(R^{1-k})=o(R)\).

For the replacements, denoted by a subscript \(*\), direct
differentiation at fixed \(n_*,X_*\) gives
\[
 \begin{gathered}
 T_*=pd(R+p)^{p-3}(R+1)(R+2)/R,\qquad
 f_*''=(p-1)T_* /(R+1),\\
 c_*-\frac{f_*'''}{f_*''}=1+\frac2{R+1}.
 \end{gathered}
\]
For the last identity one can substitute
\(-c_*T_*=A_*^{(4)}-X_*+6n_*/R^4\),
\(f_*'''=A_*^{(4)}-6(p-1)n_*/R^4\), with
\(A_*'(z)=d(z+p)^{p-1}\).
It follows that
\[
 S_2=\frac{2(p-1)}3\,\alpha\frac{R^3 T_*^{1/3}}{R+1}+o(R)
       = C R^{k+2}F(1/R)+o(R).
\]
Both \(c_*\) and \(b_*\) are \(1+(p-3)/R+O(R^{-2})\).
Thus \(f_*'''/f_*''=(p-5)/R+O(R^{-2})\), and
\(f_*^{(4)}/f_*''=O(R^{-2})\). Substitution gives
\[
 \begin{aligned}
 S_3&=-\frac{p-1}{6}\left(R^2+(p+5)R\right)+o(R),\\
 S_4&=\frac{4(p-1)}{135}\alpha^2 R^2 T_*^{-1/3}+o(R)
            =\mathbf 1_{\{k=1\}}\frac{C^2}{300d}R+o(R).
 \end{aligned}
\]
Hence \(S=\mathcal P(R)+o(R)\).

## The last possible cancellation

The tie cancels the coefficient of \(R^{k+2}\) in (1).
To determine what happens if every power above \(R\) cancels,
first note \(F_{k+1}<0\). Indeed write
\[
 \frac{(1-2t)^{1/3}}{(1-t)^{2/3}}
       =\left(1-\frac{t^2}{(1-t)^2}\right)^{1/3}
       =1-\sum_{j\ge2}c_j t^j .
\]
All \(c_j>0\) by the binomial expansion. Logarithmic differentiation
gives \((j+1)c_{j+1}=3jc_j-(2j-4/3)c_{j-1}\) for \(j\ge2\),
with \(c_1=0\), so \(c_{j+1}<3c_j\).
In \(F_{k+1}\) the term \(p^{k+1}\binom{k-1/3}{k+1}\) is negative.
The remaining terms indexed by \(2\le j\le k+1\) have alternating
signs beginning with a negative term. The ratio of successive
magnitudes is
\[
    \frac{c_{j+1}}{c_j}\frac{k+1-j}{p(j-1/3)}<1 .
\]
This proves the assertion. For \(k\ge2\) the linear coefficient
in (1) is therefore \(C F_{k+1}-(p-1)^2/6<0\).

For \(k=1\) we have \(p=5,\ F_1=10/3,\ F_2=-28/9\),
\(a_3=300d\). The leading tie and cancellation of the quadratic
term give
\[
       3a_2=1500d-C,\qquad 4a_1=2500d-5C+2/3 .
\]
The linear coefficient is
\[
               -8/3-28C/9+C^2/(300d).
\]
If \(C\le1\), positivity of \(a_2\) gives \(C/(300d)<5\),
so this coefficient is at most \(-8/3+17/9<0\). If \(C>1\),
positivity of \(a_1\) gives \(C/(300d)<25/13<28/9\), again
giving strict negativity. This proves that (1) always determines
the sign, including after every higher coefficient has vanished.
