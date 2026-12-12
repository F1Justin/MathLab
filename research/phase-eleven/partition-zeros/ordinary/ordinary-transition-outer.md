# Strict interlacing across the square-root transition

For \(j\ge2\) put
\[
 P_{n,j}(c,t)=n![z^n]\exp\left(cz+\sum_{2\le h<j}z^h/h!
                   +t\sum_{h\ge j}z^h/h!\right).
\]
Order root magnitudes \(x_{n,i}\) from zero, keeping \(c,j\) fixed.

**Theorem.** For every fixed \(a>0\) there exists \(N_a\) such that
for all \(N\ge N_a\), all integers \(a\sqrt N\le j\le N\), and every
real \(c\ge1\), every row \(0\le n\le N\) has exactly
\(\lfloor n/j\rfloor\) simple negative roots. Whenever
\(0\le v<w\le N\) and \(w-v\le j\),
\[
                    x_{w,i}<x_{v,i}<x_{w,i+1} .                 \tag{1}
\]
Each comparison is required when both indices exist.

For \(c=1\) there is a uniform adjacent displacement estimate.
Put \(L=\log n,\ m=n-ij,\ m_0=j^2/(1000L^2)\). As \(n\to\infty\),
uniformly for \(a\sqrt n\le j\le n,\ 1\le i\le\lfloor n/j\rfloor\)
with \(m\ge m_0\),
\[
 \frac{1+x_{n+1,i}}{1+x_{n,i}}
       =1-(1+o(1))\frac{j}{m(1+W(m))},\qquad W(m)e^{W(m)}=m .   \tag{2}
\]
For **all** \(m=n-ij\ge0\) in this range of \(n,j,i\), and uniformly
in \(1\le\ell\le j\), the unshifted roots at \(c=1\) satisfy
\[
 \log\frac{x_{n,i}}{x_{n+\ell,i}}
  =(1+o(1))\sum_{h=1}^{\ell}
                \log\frac{W(m+h+j)}{W(m+h)} .                   \tag{3}
\]
The relative error here is on the logarithmic displacement. This
includes the last rank when \(j\) divides \(n\), bounded \(i\),
and \(ij^2/(nL)\to\infty\) alike.

The [finite ratio theorem](ratio-window.md)
already gives (1) for \(j^2\ge8N(1+\log(2N))\), with no asymptotic
restriction. The [earlier window proof](../../../priority-frontier/partitions/logarithmic_window_interlacing.md)
already covers the outer ranks \(ij^2/(nL)\to\infty\) for
\(j=O(\sqrt n)\) above the superlogarithmic cutoff. Its
[two-insertion method](../../../priority-frontier/partitions/coefficient_row_shifts.md)
uses a two-sided coefficient cutoff \(30/d+C_1\sqrt{L/d}+O(1)\).
For \(j^2\asymp nL\), even an outer index \(i\to\infty\) may be
smaller than that cutoff. Here a finite reference polynomial retains
the lower endpoint exactly. We adapt the
[reference-circle comparison](../../../../papers/editions/growing-blocks/growing-blocks.tex)
to two circles very close to one reference root, and apply it also
to a scaled difference of rows. Removing that one root factor lets
us continue the error bounds to the old zero itself. The
[prefix and singleton theorem](ordinary-new.md)
then turns adjacent signs into (1).

## Adjacent rows and the end of the support

Fix \(c=1,\ a\sqrt n\le j\le n\). Constants may depend on \(a\).
Use \(y=t-1\) and set
\[
 F_v(y)=P_{v,j}(1,1+y)/v!=\sum_k a_{v,k}y^k,\quad
 a_{v,k}=\frac{C(v-jk,k)}{k!(j!)^k},\quad
 C(M,K)=[z^M]\exp(e^z-1)H(z)^K,\quad
 H(z)=\sum_{h\ge0}\frac{j!z^h}{(j+h)!}.
\]
For integer \(M<0\) take \(C(M,K)=0\). Write
\(D=\lfloor n/j\rfloor\), \(R_{v,k}=a_{v,k-1}/a_{v,k}\).
We will locate the old zero of absolute rank \(i\) and show that
\(F_{n+1}\) there has sign \((-1)^i\), for every \(1\le i\le D\).
The sequences \(C(\cdot,K)\) and \(a_{v,\cdot}\) are log-concave
by the convolution arguments in the
[shifted-coefficient proof](../../../../papers/editions/growing-blocks/growing-blocks.tex).

Here is the modification to the
[finite ratio estimate](ratio-window.md)
needed when \(j^2/(nL)\) is small. Put \(R=\log(2(n+1))\),
\(u_{M,K}=C(M-1,K)/C(M,K)\) and \(p(u)=ue^u\). Uniformly for integers
\(1\le M\le n+1,\ 0\le K\le(n+1)/j\),
\[
 u_{M,K}<R,\quad p(u_{M,K})=M+O_a(\log(2M)),\quad
 \log u_{M,K}=\log W(M)+O_a(1/M).                              \tag{4}
\]
Indeed let \(R_M=\log(2M)\), \(J_M=\lceil4R_M\rceil\) and
\(b=M+J_M-1\). In the identity
\[
 bC(b,K)=\sum_{h\ge1}C(b-h,K)/(h-1)!
        +K\sum_{h\ge1}h[z^h]H\,C(b-h,K-1)
\]
the second sum is absent when \(K=0\). Divide by \(C(b,K)\).
The first sum through \(h=J_M\) is at least the
corresponding truncation of \(p(u_{M,K})\), by log-concavity.
For \(M\) sufficiently large, at \(R_M\) the omitted tail is at
most \(2R_M(eR_M/J_M)^{J_M}=o(1)\), and \(p(R_M)>b+1\).
This gives \(u_{M,K}<R_M\) and \(p(u_{M,K})<M+J_M\).
At \(b=M\) the
first sum is at most \(p(u_{M,K})\) after division, and the second
including \(K\) is at most
\(K\sum_{h\ge1}h(R_M/(j+1))^h=O_a(\log(2M))\),
using \(C(M-h,K-1)\le C(M-h,K)\). The estimate on \(\log u\)
follows by integrating \((\log W)'(q)=1/(q(1+W(q)))\).
For bounded \(M\), log-concavity gives \(u_{M,K}\ge u_{1,K}
=1/(1+K/(j+1))\gg_a1\) and the \(h=1\) term at \(b=M\) gives
\(u_{M,K}\le M\), which completes (4).

Since \(j/L\to\infty\), (4) yields \(p(u_{M,K})\le M+j/4\).
If two first indices differ by \(j\), the corresponding \(p\)-values
differ in the same direction by at least \(2j/3\).
As \(dp/d\log u=(1+u)p(u)\),
\[
 \log\frac{R_{n,i}}{R_{n+1,i}}
 =\log\frac{u_{m+1+j,i-1}}{u_{m+1,i}}
 \ge \frac{2j}{3(1+R)(m+1+5j/4)}\gg \frac{j}{nL}.             \tag{5}
\]
For \(v=n,n+1\) and existing \(R_{v,k},R_{v,k+1}\), let
\(M=v-(k-1)j\). Convolution with \(H\) puts
\(C(M',K+1)/C(M',K)\) between \(1\) and \(1/(1-R/(j+1))\),
including \(M'=0\). Hence
\[
 \begin{split}
 \frac{R_{v,k+1}}{R_{v,k}}
 &\ge (1-R/(j+1))\frac{k+1}{k}
       \prod_{h=0}^{j-1}\frac{u_{M-h,k-1}}{u_{M-j-h,k}}\\
 &\ge (1-R/(j+1))
      \exp\left(\frac{2j^2}{3(1+R)(M+j/4)}\right).             \tag{6}
 \end{split}
\]
All first indices of \(u\) in the product are positive.

Suppose \(m<m_0\). For \(k=i-1,i\) wherever (6) applies,
\(M+j/4\le m+1+9j/4\le 2m_0\) eventually because \(m_0/j\to\infty\).
Thus (6) exceeds \(n^{30}\). On the circles of radii
\(R_{v,i}(1\pm8n^{-30})\) the terms of indices \(i-1,i\)
have magnitude difference \(8n^{-30}\) times the former term.
The other tails start at most \(2n^{-30}\) times the nearer term
and decrease geometrically, by log-concavity. Rouché gives counts
\(i-1,i\), with missing tails empty. The single zero in each
annulus is simple and negative by conjugation and positivity.
Equation (5) puts the successor bracket wholly inside the smaller
old radius. To see the successor sign there, use log-concavity
to obtain \(u_{M,K}\ge u_{1,K}=1/(1+K/(j+1))\gg_a1\).
Thus (4) gives \(R_{n,i}/R_{n+1,i}=O_a(L)\).
At the old root, in the successor the term of index \(i-1\) has
relative size \(R_{n+1,i}/|y|\le1-\Omega_a(j/(nL))\) compared
with index \(i\), while all other terms apart from these two cost
\(O_a(L n^{-30})\) in total by (6) and log-concavity. This gives
the required sign even at \(m=0\) or a jump of degree.

## A two-variable interpolation

For \(m\ge m_0\) we have
\[
 m\gg_a n/L^2,\quad j\le \sqrt{1000n}\,L,\quad
 v_0=D-i=\lfloor m/j\rfloor\gg_a \sqrt n/L^2,\quad r=W(m)\sim L .
\]
Set
\[
 d=\frac{j^2}{m(1+r)},\qquad \lambda=\frac{d}{j},\qquad
 c_a/L\le d\le C L,\qquad
 \frac{c_a}{\sqrt n L}\le\lambda\le C_a L/\sqrt n .
\]
In particular \(v_0\) exceeds every fixed power of \(L\).
We require analytic estimates for \(|s|\le B=L^9\), including the
case \(i<B\). First interpolate \(C(M,K)\) in the larger polydisk
\[
             |M-m|\le m/L^5,\qquad |K-i|\le\sqrt n .
\]
Let \(w=W(M)\) continue the positive branch and put
\(T(M)=e^w-1-M\log w\). The equation \(w+\log w=\log M\)
gives \(w-r=O(L^{-5})\) by contraction. On \(|z|\le2L\),
\(\log H(z)=O(L/j)\) and \((\log H)'(z)=O(1/j)\), by the
defining series. Define
\[
 C_*(M,K)=\frac{e^{T(M)}H(w)^K}{2\pi}
   \int_{-\pi}^{\pi}\!
   \exp\left(e^{w e^{\mathrm i\theta}}-e^w-\mathrm iM\theta
    +K[\log H(w e^{\mathrm i\theta})-\log H(w)]\right)d\theta .
\]
It is holomorphic and equals \(C(M,K)\) at nonnegative integer
pairs. Uniformly on the polydisk it has a logarithm
\[
 \log C_*(M,K)=T(M)+U(M,K),\quad
 U=K\log H(w)-\tfrac12\log(2\pi M(1+w))+o(1)=O_a(L).           \tag{7}
\]
All branches continue from the real center.

For detail, on \(|\theta|\le c_0/L\) the exponent in the integral
is
\[
 -M(1+w)\theta^2/2+O(mL^2|\theta|^3)+O_a(L|\theta|).
\]
Here \(\Re(M(1+w))\asymp mL\), the linear Bell term cancels, and
\(|K|=O_a(\sqrt n)\). On \(|\theta|\le L/\sqrt m\) both errors
are \(o(1)\). Up to \(c_0/L\) past that cutoff the real part is
\(\le-c_1mL\theta^2\) by choosing \(c_0\) small. On the remaining
arc, at \(w=r\) the Bell loss is at least
\(e^r(1-e^{-r(1-\cos\theta)})\gg m/L^2\). Moving \(w\) and \(M\)
changes the Bell exponent including \(-\mathrm iM\theta\) by
\(O(m/L^5)\), and the \(H\) term costs \(O_a(L)\). Gaussian
integration proves (7), since its relative error is uniformly
\(o(1)\) on the entire polydisk. In the half-sized polydisk Cauchy
therefore gives
\[
             U_M=O_a(L^6/m),\qquad U_K=O_a(L/\sqrt n).         \tag{8}
\]

Throughout \(|s|\le B\), take \(M=m-js,\ K=i+s\). These points,
also with \(M\) replaced by \(M+1\), lie in the half-sized polydisk.
We use \(T'=-\log W,\ T''=-1/(M(1+W)),\
T'''=O(1/(m^2L))\). Write \(O_a(n^{-1/2}L^{O(1)})\) for bounds
with an absolute fixed logarithmic power. From (7)–(8),
\[
 \log\frac{C_*(M,K)}{C_*(m,i)}
    =js\log r-ds^2/2+O_a(n^{-1/2}L^{O(1)}).                    \tag{9}
\]
Indeed the Taylor error is \(O(j^3B^3/(m^2L))\) and the two
variations of \(U\) cost \(O_a(jBL^6/m+BL/\sqrt n)\).
The adjacent multiplier satisfies
\[
 A(s)=r\,\frac{C_*(M+1,K)}{C_*(M,K)},
 \qquad
 \frac{A(s)-1}{\lambda}=s+O_a(n^{-1/2}L^{O(1)}).              \tag{10}
\]
In fact
\[
 \log A(s)=\lambda s+
       O_a\left(\frac{L^6}{m}+\frac{(1+jB)^2}{m^2 L}\right)
\]
by integrating \(\partial_M\log C_*\) over length one. The error
divided by \(\lambda\) is \(O_a(n^{-1/2}L^{O(1)})\), and
\(\lambda B^2\) has the same bound. This precision uses the
derivative in (8) before dividing by the small adjacent slope.

## Two circles around a single rank

Let \(G(y)=\sum_{k=0}^D b_k y^k\) have coefficients
\[
 b_k=\mathrm{const}\,\binom Dk \beta^k e^{-dk(k-1)/2},
 \qquad \beta=\frac{r^j e^{d(i-1/2)}}{v_0j!},\qquad b_i=a_{n,i}.
\]
The factorial \((i+h)!\) cancels exactly in \(a_{n,i+h}/b_{i+h}\).
For all supported integers \(|h|\le B\) that ratio equals
\(\Phi(h)\), where
\[
 \Phi(s)=
 \frac{C_*(m-js,i+s)}{C_*(m,i)}
 e^{-js\log r+ds^2/2}\,
 \frac{\Gamma(v_0+1-s)v_0^s}{\Gamma(v_0+1)} .
\]
The last factor has logarithm \(O((B+B^2)/v_0)\) by Stirling's
formula on \(|s|\le B\). Set
\[
 Y(y)=\frac{rF_{n+1}(y)-F_n(y)}{\lambda},\quad
 \Psi(s)=\Phi(s)\frac{A(s)-1}{\lambda}-s,\quad
 \mathcal D=y\partial_y .
\]
Then \(\Phi-1,\Psi\) are analytic on \(|s|\le B\), and (9)–(10) give
\[
          \sup_{|s|\le B} (|\Phi(s)-1|+|\Psi(s)|)
                      =O_a(n^{-1/3}).                          \tag{11}
\]
At the supported offsets the coefficients of \(F_n-G\) and
\(Y-(\mathcal D-i)G\) are respectively \(b_{i+h}(\Phi(h)-1)\)
and \(b_{i+h}\Psi(h)\). No extension of \((i+s)!\) to the left
of the support is used.

Write \(-\rho_1,\ldots,-\rho_D\) for the roots of \(G\), in
increasing order of modulus. They are simple negative and
\(\rho_{k+1}>e^d\rho_k\). Indeed with \(q=e^{-d}\), adding one
input factor \(1+\beta y\) replaces the deformed polynomial \(Q\)
by \(Q(y)+\beta yQ(qy)\). For old moduli \(p_k\) with
\(p_k/q<p_{k+1}\), the signs give one new modulus in \((0,p_1)\),
in every \((p_k/q,p_{k+1})\), and in \((p_{\rm last}/q,\infty)\).
These exhaust the degree and preserve the gaps, starting with
degree one. Also with \(\widetilde R_i=b_{i-1}/b_i\),
\[
       (1-q)\widetilde R_i\le\rho_i\le\widetilde R_i/(1-q).
\]
In the elementary symmetric sums of inverse moduli, remove the
largest index of an \(i\)-subset for the upper bound and add one
missing index at most \(i\) to each \((i-1)\)-subset for the lower
bound. The resulting sums of inverse moduli or moduli are geometric
upper bounds with ratio \(q\).

Put \(\varepsilon=L^{-4}\) and use both circles
\(|y|=u_\pm=\rho_i e^{\pm\varepsilon}\). On either, writing \(u=|y|\),
\[
 \frac{|G(y)|}{G(u)}\ge
 \tanh(\varepsilon/2)\prod_{\ell\ge1}
       \tanh((\ell-1/2)d/2)^2
 \ge \tanh(\varepsilon/2)e^{-\pi^2/(2d)}\ge e^{-O_a(L)}.         \tag{12}
\]
The first bound follows from the individual root factors, since
\(\varepsilon<d/2\). By concavity, the midpoint sum of
\(\log\tanh(x/2)\) is at least its integral \(-\pi^2/4\) divided
by \(d\), as in the reference-circle proof. On both circles,
\[
 |(\mathcal D-i)^p G(y)|
      \le (e\max(p,M_*))^p|G(y)|,\qquad M_*=O_a(L^4),\quad p\ge1. \tag{13}
\]
To check this, assign the \(i\) factors of \(e^{-w}\) in
\(e^{-iw}G(ye^w)/G(y)\) to the roots numbered \(1,\ldots,i\),
where \(i\) in \(e^{-iw}\) denotes the integer rank. Each resulting
factor differs from one for \(|w|\le1\) by at most \(e|w|\)
times \(1/|1+y/\rho_k|\) for \(k\le i\), or
\(|y/\rho_k|/|1+y/\rho_k|\) for \(k>i\).
The exceptional factor at \(k=i\) costs \(O(|w|/\varepsilon)\)
on either circle. The remaining bounds sum to
\[
 O\left(|w|\sum_{\ell\ge1}\frac1{e^{(\ell-1/2)d}-1}\right)
          =O_a(|w|L\log(2L)).
\]
The product has modulus at most \(e^{M_*|w|}\).
Cauchy with radius \(\min(1,p/M_*)\) proves (13).

We claim, on both circles,
\[
    |F_n-G|+|Y-(\mathcal D-i)G|\ll_a n^{-1/3}|G|.               \tag{14}
\]
For either multiplier of (11), take its Taylor polynomial \(Q\)
of degree \(J=\lceil L^6\rceil\). The coefficient of \(s^p\)
is \(O_a(n^{-1/3}B^{-p})\), so (13) gives
\(|Q(\mathcal D-i)G|\ll_a n^{-1/3}|G|\).
For \(|h|\le J\) the summed Taylor remainder in the coefficient
comparison costs \(O_a((J/B)^{J+1})G(u)\). Both rows and \(G\)
have the same support there, including any left truncation.

For the tails, \(|\log(u/\widetilde R_i)|=O_a(\log(2L))\), and
the reference log-curvature is at least \(d\). Thus at \(|h|\ge J\)
its term relative to \(b_i u^i\) is at most
\[
 \exp\big(O_a(|h|\log(2L))-d|h|(|h|-1)/2\big)\le e^{-dh^2/3}.
\]
Even multiplied by \(1+|h|+|Q(h)|\) this is at most \(e^{-dh^2/4}\),
since the extra logarithm is \(O(JL)\) on \(|h|\le n\) and
\(dJ^2\gg_a L^{11}\). At each supported cutoff \(\pm J\) and its
inward neighbor the true terms for \(F_n,r F_{n+1}\) are within
a factor two of the reference by (9)–(11). The outward reference
ratio into the cutoff is at most
\(\exp(O_a(\log(2L))-d(J-1))=o(1)\). Thus log-concavity of each
row gives a geometric bound with ratio at most \(1/2\) from there
on, also for any extra top term of the successor. An unsupported
left cutoff has no tail. The factor \(1/\lambda\) costs at most
\(O_a(\sqrt n L)\). All tails and the central remainder together
are \(o(n^{-1/3})|G(y)|\) by (12). This proves (14).

## Continuing the comparison through the old root

By (13)–(14) and \(\lambda L^4=o(1)\), both \(F_n\) and
\(r F_{n+1}=F_n+\lambda Y\) differ from \(G\) by \(o(|G|)\) on
both circles. Their respective counts are \(i-1\) on the inner
circle and \(i\) on the outer circle. Hence each has exactly one
simple negative zero in this annulus, of the stated absolute rank.

Let \(H_i(y)=G(y)/(1+y/\rho_i)\). It has no zero on the closed
annulus. Since \(|G/H_i|\le3\) on its boundary, (14) and the
maximum modulus principle give throughout the annulus
\[
 \frac{F_n}{H_i}=1+y/\rho_i+O_a(n^{-1/3}),\qquad
 \frac{Y}{H_i}=\frac{(\mathcal D-i)G}{H_i}+O_a(n^{-1/3}).
                                                                    \tag{15}
\]
On its negative real segment,
\[
 \frac{(\mathcal D-i)G}{H_i}
 =-1+(1+y/\rho_i)
       \left(\frac{\mathcal D H_i}{H_i}-(i-1)\right)
 =-1+O_a(\varepsilon L\log(2L)).
\]
Indeed the centered logarithmic derivative is bounded by the sum
over the nonexceptional root factors used in (13), uniformly on
this segment. Also \(\operatorname{sgn}H_i=(-1)^{i-1}\) there.
Thus \(F_{n+1}\) has sign \((-1)^i\) at the old root.

For (2), write \(y=-\rho_i s\) on this segment and let \(s_0,s_1\)
mark the old and new zeros. By (15) both satisfy
\(s_b=1+O_a(n^{-1/3}+\lambda)=1+o(\varepsilon)\).
On \(|s-1|\le\varepsilon/3\), Cauchy's estimate on the first
error in (15) gives derivative \(O_a(n^{-1/3}/\varepsilon)=o(1)\)
in \(s\). The derivative of \(F_n/H_i\) is therefore \(-1+o(1)\).
At \(s_1\) this quotient is \(-\lambda Y/H_i=\lambda(1+o(1))\).
The mean value theorem gives \(s_1-s_0=-\lambda(1+o(1))\).
The shifted magnitude ratio is \(s_1/s_0\), proving (2).

## Exhaustion and the displacement at every rank

The circle counts for every \(i=1,\ldots,D\) label the old roots
by absolute rank among all complex roots with multiplicity. Thus
they give \(D\) distinct simple negative roots. The successor signs
at these roots alternate starting with a negative sign, while its
value at zero is positive. They force one root in every intervening
interval starting from zero, and one more beyond the last old root
if the degree jumps, by the leading sign. This exhausts the successor
degree. Positivity of the original polynomials at \(t\ge0\) puts all
shifted roots below \(-1\). Translation therefore preserves the rank
order and yields strict adjacent interlacing in \(t\).

For \(M=m+1\), let
\[
 \Delta(M,j)=\log\frac{W(M+j)}{W(M)}
            =\int_M^{M+j}\frac{dq}{q(1+W(q))}>0.
\]
We first prove the adjacent version of (3) for shifted magnitudes.
If \(m\ge m_0\), then \(j/m\le 1000L^2/j=o(1)\), so
\(\Delta(M,j)=(1+o(1))j/(m(1+W(m)))\), and (2) applies.
If \(m<m_0\), both brackets and (4)–(5) give
\[
 \log\frac{1+x_{n,i}}{1+x_{n+1,i}}
   =\log\frac{u_{M+j,i-1}}{u_{M,i}}+O(n^{-30})
   =\Delta(M,j)+O_a(1/M).
\]
For \(M<L^2\), \(\Delta(M,j)\to\infty\) uniformly since
\(W(M+j)\gg_a L\) and \(W(M)=O(\log L)\).
For \(M\ge L^2\), the integral is \(\gg j/((M+j)L)\), so the
relative error is \(O_a(L/j+L/M)=o(1)\). Thus in both cases the
adjacent logarithmic displacement is \((1+o(1))\Delta(M,j)\).

For any \(n\le v\le n+j\) we have \(j\ge(a/\sqrt2)\sqrt v\).
Apply the adjacent estimate at the same rank in each intervening
row, now with \(a/\sqrt2\). All summands are positive, so summing
preserves the uniform relative error even for \(\ell=j\).
Finally, in these rows (4) with \(K=0\) gives
\[
 \frac1{1+x_{v,1}}
 \le\frac{a_{v,1}}{a_{v,0}}
 =\sum_{h=j}^v\frac{C(v-h,0)}{h!\,C(v,0)}
 \le\sum_{h\ge j}\frac{(\log(4n+2))^h}{h!}=o(1).
\]
The first inequality uses the factorization into the roots just
proved. The change from \(\log(1+x)\) to \(\log x\) has derivative
\((1+x)/x=1+o(1)\) uniformly throughout the intervening range.
The mean value theorem proves (3) in the original coordinate.

## Full prefixes

For \(a\sqrt N\le j\le N\), every adjacent pair through \(N\)
with old row \(n\ge j\) has \(j\ge a\sqrt n\) and
\(n\ge a\sqrt N\to\infty\), so the preceding bounds hold
simultaneously. Earlier rows are constant or the successor is
linear. The prefix and singleton theorem gives (1) for every
\(c\ge1\), with no additional asymptotic condition on \(c\).

**Corollary.** There exist absolute constants \(A,N_0>0\) such
that for every \(N\ge N_0\) and every integer
\(A(\log N)^{3/2}\le j\le N\), the full simple-root and
interlacing conclusion (1) holds for every \(c\ge1\).

Otherwise, for each positive integer \(b\) choose a counterexample
with \(N\ge b\) and \(j\ge b(\log N)^{3/2}\). Thus \(N\to\infty\)
and \(j/(\log N)^{3/2}\to\infty\). Select an offending adjacent edge at
\(c=1\) by the prefix theorem. Its lower index \(n\ge j\) tends
to infinity, and \(j/(\log n)^{3/2}\to\infty\). Pass to a
subsequence where \(j/\sqrt n\) is bounded below positively or
tends to zero. The first case contradicts the adjacent proof
above and the second the
[earlier logarithmic-window theorem](../../../priority-frontier/partitions/logarithmic_window_interlacing.md).
The corollary gives no explicit constant \(A\). The displacement
estimates (2)–(3) here assume \(c=1,\ j\ge a\sqrt n\).
