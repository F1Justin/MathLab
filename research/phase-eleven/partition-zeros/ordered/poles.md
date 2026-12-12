# A uniform two-pole bound for small negative marks

**Lemma.** Let \(B\ge1,\ S\ge 10+\log(2B)\), and suppose that
\[
 j\ge 10^6 S^3,\qquad n\ge 100 S^2\log(S)\, j,\qquad 1\le k\le j .
\]
For \(0\le\lambda\le1\) choose \(\rho>0\) so that
\[
 X(z)=\sum_{m=1}^{j-1}\lambda^{m-1}(\rho z)^m/m!,\qquad X(1)=1,
 \qquad U(z)=\sum_{m\ge0}\frac{j!}{(j+m)!}(\lambda\rho z)^m .
\]
Then \(C_n\) and \(C_{n+k}\), where
\[
 C_m=[z^m](1-X(z)+b z^jU(z))^{-1},
\]
have no common zero on \(0\le b\le B/j\). For \(B=10^9\) one can take
\(S=32,\ j\ge4\cdot10^{10},\ n\ge4\cdot10^5 j\).

The key combination at two poles \(z_i=\exp(w_i/j)\) is
\(z_2^k C_{n+k}-C_n\). It cancels one pole and the numerator at the
other supplies the factor \(w_2-w_1\) needed at coalescence.

## Scaled denominator

Write \(A=X'(1),\ H=(1-X)/(1-z),\ \beta=jbU(1)/A\). We have
\(\rho\le1,\ \lambda\rho\le3/4\), since
\(\lambda\ge\lambda\rho+(\lambda\rho)^2/2\). With \(x_m=[z^m]X\),
\[
 A-1=\sum (m-1)x_m\le X''(1)/2\le (\lambda\rho)A/2.
\]
Thus \(1\le A\le8/5\). The polynomial \(H\) has constant term 1,
nonnegative coefficients and \(H(1)=A\). On \(|z|\le1.01\),
\[
 |H'|\le\tfrac12\sum_{m\ge2}m(m-1)1.01^{m-2}/m!< 2,\qquad
 1/4\le |H|\le2,\qquad |U|\le 2,\quad |U'|\le1.
\]
The last two bounds follow by geometric series. In particular
\(0\le\beta\le2B\).

For \(w=x+it,\ z=e^{w/j}\) put
\[
 D(w)=\frac jA(1-X(z)+b z^jU(z))=-wK(w)+\beta e^w L(w),\qquad
 K(w)=\frac{H(z)}{A}\int_0^1e^{sw/j}\,ds,\quad L(w)=\frac{U(z)}{U(1)}.
\]
Both factors are 1 at zero. For \(x\le3\),
\[
 |K|\le4,\quad |K'|\le30/j,\qquad |L|\le2,\quad |L'|\le 3/j.
 \tag{1}
\]
On \(-2S\le x\le3,\ |t|\le\pi j\) one also has \(|K|\ge1/40\).
Indeed for \(s=w/j\) the modulus of \((e^s-1)/s\) is at least
\(2e^{\Re s/2}/\pi\) by the half-angle identity.

## A circle separating the principal poles

Write \(f(w)=-w+\beta e^w\). We choose two abscissae \(c'<c\).

* For \(0\le\beta\le3/10\), use \(c'=9/10,\ c=1\).
* For \(3/10<\beta<1/e\), use \(c'=19/10,\ c=2\).
* For \(\beta\ge 1/e\), take \(0\le y<\pi\) and \(u=y\cot y\) with
  \(\beta=(y/\sin y)e^{-u}\), using the limits at zero. This uniquely
  specifies \(y\) since the logarithmic derivative is
  \(((u-1)^2+y^2)/y\). Put \(u_-=\max(0,-u)\),
  \(\delta=1/(2(1+u_-^2)),\ c'=u+\delta/2,\ c=u+\delta\).

In all cases
\[
 -S<c'<c\le2,\quad c-c'\ge1/(4S^2),\qquad \beta e^c\le S .
 \tag{2}
\]
For the last case use \(u_-\le\log(2B)\), \(e^\delta\le1+2\delta\)
and \(\sqrt{u^2+y^2}\le |u|+\pi\). In particular for \(u<0\),
\((|u|+\pi)/(1+u^2)\le1/2+\pi\).

On each of the lines \(x=c',c\) we claim
\[
                         |f(x+it)|\ge1/(200 S).                    \tag{3}
\]
By symmetry take \(t\ge0\), and write \(R=\beta e^x,\ r=|x+it|\).
The first case follows from \(r-R\ge x-0.3 e^x>0.1\). In the second
case \(R-r>0.08\) for \(t\le1/10\) and \(r-R>3\) for \(t\ge6\).
In between, \(t-\arg(x+it)\in[0.04,6]\), so
\(|f|\ge2\sqrt{Rr}\,|\sin((t-\arg(x+it))/2)|\) suffices.

In the last case let \(d=x-u\in[\delta/2,\delta]\), \(v^2=R^2-x^2\).
Then
\[
 v^2-y^2=(e^{2d}-1)(u^2+y^2)-2ud-d^2\ge1/16,\qquad v^2<28 .
 \tag{4}
\]
For \(u\ge0\), use \(1\le u^2+y^2\le\pi^2/4\), \(u\le1\)
and \(d\ge1/4\) to bound the difference below by \(d^2\).
For \(u\le0\), the difference is at least \(2d(u^2+1)\), and
\(e^{2d}-1\le(e-1)/(1+u^2)\) yields \(v^2\le e\pi^2+1/2<28\).
For \(t\le y+1/128\), (4) gives \(R^2-r^2>1/80\), which suffices
since \(R\le S\). For \(t\ge6\), \(r-R\) increases from a value
greater than \(8/(3S)\).

For \(y+1/128\le t\le6\), the phase
\(\phi(t)=t-\arg(x+it)\) satisfies \(\phi(y)\ge0\), and
\(\phi'(t)=1-x/(x^2+t^2)\ge1/5\) on \([y,6]\).
Indeed if \(u\ge0\),
\[
 x/(x^2+y^2)\le (u+d)/(1+2ud+d^2)\le1/(1+d)\le4/5.
\]
If \(u\le0\) use \(y\ge\pi/2\) and \(x\le1/2\).
Thus \(1/640\le\phi(t)\le6\), \(r,R\ge1\), and
\(|f|\ge2\sqrt{Rr}\sin(\phi/2)>1/2000\). This proves (3).

There is exactly one zero of \(f\) to the left of either line in
the first case and two, with multiplicities, in the other cases.
Indeed any such zero has \(|w|\le S\) and \(|t|<6\). For the latter
bound use \(\beta^2 e^{2x}-x^2<32\) for \(x\le c\), which follows
from (4) by monotonicity for \(c\le0\) and from
\(\beta^2 e^{2c}=v^2+c^2\) for \(c>0\) in the last case.
In the first two cases \(\beta e^c<3\).
Positive imaginary parts therefore lie in \((0,\pi)\) by
\(t=\beta e^x\sin t\), giving exactly the parametrization above.
Real roots are counted from \(x e^{-x}=\beta\). For \(\beta>3/10\)
the larger real root, when present, is less than \(19/10\).
The double root at \(1/e\) has multiplicity two.

By (1), throughout \(-2S\le x\le c,\ |t|\le2S\),
\[
 |D-f|\le300 S^2/j\le 3/(10^4S).                                  \tag{5}
\]
On the three sides \(x=-2S\) or \(t=\pm2S\) one has \(|f|\ge S\).
Rouché on the two rectangles ending at \(c',c\) gives the same counts
for \(D\). There are no other denominator zeros in \(|z|\le e^{c/j}\).
In fact any zero there satisfies
\[
 |1-z|\le \frac{A\beta e^c |L|}{j|H|}\le16 S/j ,
\]
so its principal logarithm gives \(|w|\le32S\). In this range (1)
gives \(|K|\ge0.99,\ |L|\le1.01\), forcing \(|w|<2S\).
By (5), the zeros satisfy \(|t|<6\) as before, since
\(t^2\le(\beta e^x+3/(10^4 S))^2-x^2<33\). In fact
\[
                          |t|<\pi-1/(10 S) .                      \tag{6}
\]
For \(\pi-1/(10 S)\le t\le6\) one would have
\(\beta e^x\sin t\le1/10\), contradicting (5).

## Residues, including a double pole

Write \(N=n/j\), and order the enclosed roots \(w_i\) by increasing
real part. In the two-root case put \(h=k/j,\ P(w)=e^{h(w_2-w)}-1\)
and \(T=e^{h w_2} C_{n+k}-C_n\). In the one-root case put
\(h=1,\ P(w)=1,\ T=C_n\). Moving the coefficient circle gives
\[
 AT=-\sum\operatorname{Res}\frac{e^{-Nw}P(w)}{D(w)}
       +\frac1{2\pi}\int_{-\pi j}^{\pi j}
                   e^{-N(c+it)}\frac{P(c+it)}{D(c+it)}\,dt .        \tag{7}
\]
On the segment joining the roots, or at the single root, Cauchy's
estimate on unit circles and (1) give
\(|D'|\le25 S,\ |D''|\le50 S\).

For distinct roots the second residue vanishes, and Taylor's formula
gives \(|D'(w_1)|\le25S|w_2-w_1|\). If the roots are real,
\(|P(w_1)|\ge h|w_2-w_1|\). For a conjugate pair (6) gives
\[
 \frac{|P(w_1)|}{h|w_2-w_1|}=
 \frac{\sin(h|\Im w_1|)}{h|\Im w_1|}\ge 1/(50S)
\]
by the elementary chord bound for sine. At a double root the residue
equals \(-2h e^{-Nw_1}/D''(w_1)\). Thus in every case, including
one simple pole, the absolute residue sum is at least
\[
               \frac{h\, e^{-N\Re w_1}}{1250 S^2}.                \tag{8}
\]

## A uniform circle error retaining the shift

We bound the integral term of (7) by
\[
                         10^8 h S^3 e^{-Nc}.                       \tag{9}
\]
On \(|t|\le2S\), (3) and (5) give \(|D|\ge1/(250 S)\), while
\(|P|\le6 h S\) since \(\Re w_2<c\). For \(|t|\ge2S\),
\(|D|\ge |t|/100\). Indeed up to \(200 S\) use
\(|K|\ge0.99,\ |L|\le1.01\) by (1), then use
\(|K|\ge1/40,\ |L|\le2\).

In the two-root case write
\[
 P(w)=h V(w)\int_0^1 e^{s h(w_2-w)}\,ds,\qquad V(w)=w_2-w.
\]
In the one-root case take \(V=1\) and omit the exponential.
On each tail \(2S\le\pm t\le\pi j\), set \(a(t)=\beta e^c L(w)\),
\(F=V/(wK),\ G=a/(wK)\). The identity
\[
 \frac{V}{D}=-F-e^{it}FG+e^{2it}FG\frac{a}{D}
\]
allows one integration by parts on each of the first two terms.
The frequencies \(N+sh\) and \(N+sh-1\) are at least 1, and the
constant factor from the extra exponential has modulus at most 1.
The third term is bounded absolutely by
\(120\cdot80\cdot200\, S^2/t^2\).

For detail, on either tail the bounds for the supremum norm and
total variation respectively are
\[
 \begin{array}{c|rrrrr}
  & V/w & a/w & 1/K & F & G\\ \hline
 \|\cdot\|_\infty &3&1&40&120&40\\
 \operatorname{Var} &2&6&160000&500000&200000 .
 \end{array}
\]
For \(V/w\) integrate \(3S/t^2\). For \(a/w\) integrate
\(3S/(j|t|)+2S/t^2\), using \(|t|\ge2S\) in the first term.
For \(1/K\) use \(40^2\cdot30/j\) from (1). The last two columns
follow by the product rule. Thus the oscillatory integrals on each
tail cost at most \(5\cdot10^7\) by the endpoint and variation
bounds. Adding the absolute remainder and central interval proves
(9).

Finally \(N(c-\Re w_1)\ge N/(4S^2)\ge25\log S\), so (9) is strictly
smaller than (8), with ratio at most \(1.25\cdot10^{11}S^{-20}\). Hence \(T\ne0\), as required.
