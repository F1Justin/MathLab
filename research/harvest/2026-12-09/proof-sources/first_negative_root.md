# An effective upper bound for the first negative real root of the four-block-threshold rows

Let \(P_n(t)=n![z^n]\exp(A(z)+tB(z))\), where \(A(z)=z+z^2/2+z^3/6\) and \(B(z)=e^z-1-A(z)\). Let \(r>0\) solve \(r+r^2+r^3/2=n\). Write \(q=r^{-1/3}\), \(a=r+1-q\) and \(H=13/4\). For every integer \(n\ge1928\) define
\[
 U_n=e^{-a}\frac{A'(a)-(n+1)/a+H/q}{1-e^{-a}A'(a)}.
\]
Then \(P_n(-U_n)<0\). In particular the least positive real zero of \(P_n(-x)\), denoted \(x_{n,1}\), satisfies
\[
 \tfrac32 f e^{-f}r e^{-r}<x_{n,1}<U_n,\qquad
 f=1-\tfrac15(15/r)^{1/3},\qquad
 U_n=\tfrac{3}{2e}r e^{-r}
     [1+\tfrac53r^{-2/3}+O(r^{-1})].
\]
The lower bound follows from the [existing positive-interval theorem](../../../../snapshot/research/partitions/effective_inner.md). The new upper bound overlaps the certified finite rows through 2004. The statement concerns the order on the real line.

## A finite vertical contour

Here \(r>15\), so \(0<q<13/32\). Put \(x=U_n\), \(X=xe^a\), \(F=A-xB\). Replace the right arc of the circle of radius \(a\), between imaginary parts \(-4\) and \(4\), by the vertical segment from \(a-4i\) to \(a+4i\) and the two horizontal connectors to the circle. The resulting contour is positively oriented. By conjugacy, the coefficient has the sign of the real part of the upper half of the contour integral
\[
 J=\int_a^{-a}\exp(F(z)-F(a))(a/z)^{n+1}\,\frac{dz}{iq},
\]
where the integral follows this deformed contour. On its vertical segment write \(z=a+iqs\). The linear imaginary coefficient in the normalized exponent is \(-Hs\) by the definition of \(X\).

The following variables permit interval evaluation at \(q=0\) as well as positive \(q\). Write \(d=q^3,\ e=1-q,\ b=1+ed,\ C=1/2+d+d^2+d^3\), so that \(a=b/d,\ n+1=C/d^3\). Then
\[
 G=e[3/2+d(2+3e/2)+d^2(1+e+e^2/2)]-d^2,\qquad
 D=q^3X=\frac{G/b+Hq^2}{1-e^{-a}A'(a)}.
\]
For the quadratic coefficient put
\[
 c=q^2[(1+x)(1+a)-X+(n+1)/a^2]
   =c_*-\tfrac12D b^2e^{-a}q^{-7},
\]
\[
 c_*=
 \frac{-q^{12}/2+2q^{11}-3q^{10}+q^9+7q^8/2-6q^7+5q^6+q^5-3q^4+5q^3+3/2}{b^2}
 -Hq .
\]
Both identities follow by substituting \(a=b/d,\ n+1=C/d^3\). In the second identity one can first use \(X=A'(a)-(n+1)/a+H/q+xA'(a)\). For \(r\ge15\),
\[
 0<e^{-a}A'(a)\le e^{-r}[1+(r+1)+(r+1)^2/2]<1/20000 .
\]
Thus \((1-e^{-a}A'(a))^{-1}\) is in \([1,1+1/10000]\). Substitution into \(D\) on the 128 intervals below gives \(0<D<8/5\). Consequently \(x<(8/5)r e^{-r}<1/100000\) and \(0<c_*-c<1/3000\), using \(b<1.068\) and the decrease of \(r^{7/3}e^{-r}\) for \(r\ge15\). The same interval evaluation with this error gives \(c>1/4\). Finally, \(D=(3/2)(1-q)+Hq^2+O(q^3)\); multiplication by \(e^{q-1}\) in \(U_n/(r e^{-r})\) proves the expansion in the statement.

Set \(t=qs\), \(y=(t/a)^2=q^8s^2/b^2\). With continuous definitions at zero put
\[
 C_4(t)=(\cos t-1+t^2/2)/t^4,\quad S_3(t)=(t-\sin t)/t^3,
\]
\[
 L_2(y)=(y-\log(1+y))/y^2,\qquad
 A_3(y)=(\sqrt y-\arctan\sqrt y)/y^{3/2}.
\]
The real and imaginary exponents on the vertical segment are exactly
\[
 R=-cs^2/2-Dq s^4 C_4(t)+\frac{Cq^7}{2b^4}s^4 L_2(y),\qquad
 I=-Hs+D s^3S_3(t)-(1+x)q^3s^3/6+\frac{Cq^3}{b^3}s^3 A_3(y).
\]
These expressions follow by taking real and imaginary parts of \(F(a+it)-F(a)-(n+1)\log(1+it/a)\). In particular they avoid cancellation between large powers of \(r\).

## A uniform negative sign

The [Arb verifier](check_first_negative_root.py) encloses the integral of \(e^R\cos I\) over \(0\le s\le9\) by interval Riemann sums. It divides \([0,13/32]\) into 128 equal \(q\)-slabs and uses intervals of width \(1/128\) in \(s\). For \(k=4,3\), it sums the terms \((-1)^it^{2i}/(2i+k)!\) through \(i=8\), adding an error of absolute value \(4^{18}/(18+k)!\) since \(9q<4\). For \(L_2\) it uses \(1/2-y/3+y^2/4+[-1/5,0]y^3\), and for \(A_3\) it uses \(1/3-y/5+y^2/7+[-1/9,0]y^3\). These bounds follow from the alternating series with \(y<16/a^2<1\). Each subinterval contribution is enclosed by multiplying the upper and lower integrand enclosure by the width. The verifier establishes the strict rational upper bound \(-1/25\) on every slab. The largest computed upper endpoint is approximately \(-0.04682229\).

For \(9\le s\le4/q\), the inequalities \(C_4(t)\ge0,\ L_2(y)\le 1/2\) imply
\[
 R\le [-1/8+4Cq^5/b^4]s^2< -0.09s^2,
\]
using \(C<0.573\), \(b\ge1\). Thus the remainder of the vertical segment costs at most \(e^{-0.09\cdot81}/(2\cdot0.09\cdot9)<0.00043\).

On the upper connector \(z=\xi+4i\) one has \(a-1\le\xi\le a,\ |z|\ge a\). Since \(\Re A(\xi+4i)=A(\xi)-8(1+\xi)\) and \(X<(8/5)r\), the real exponent is at most \(-8a+3.2r<-4r\). Its integral costs at most \(q^{-1}e^{-4r}\).

On the circle \(|z|=a\), the term \(-xe^z\) costs at most \(2X\) relative to its value at \(a\). The real loss from \(A\) between \(\theta_0=\arcsin(4/a)\) and \(\pi/3\) is at least \(3a^3\theta^2/\pi^2\ge48a/\pi^2\), by \(1-\cos(3\theta)\ge2(3\theta)^2/\pi^2\). From \(\pi/3\) to \(5\pi/6\) the quadratic term alone loses \(a^2\sin^2\theta\ge a^2/4\). From \(5\pi/6\) to \(\pi\) the cubic loses at least \(a^3/6\). The total circle error is at most
\[
 \pi(r+1)r^{1/3}
 \max\{e^{-1.6r},\ e^{3.2r-(r+0.59)^2/4},\ e^{3.2r-r^3/6}\}
 <0.001 .
\]
Each product decreases for \(r\ge15\), as logarithmic differentiation shows. The central integral and these three errors give \(\Re J<0\). The polynomial has positive constant term, so a real zero lies strictly between the stated endpoints.
