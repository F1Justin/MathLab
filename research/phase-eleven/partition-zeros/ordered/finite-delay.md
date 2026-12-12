# A quantitative finite window for the ordered delay equation

Use \(X,U,C_m,H,A,\beta,b,\lambda\) as in the [two-pole lemma](poles.md).
Thus \(X(1)=1,\ H=(1-X)/(1-z),\ A=H(1),\ \beta=jbU(1)/A\),
and
\[
 C_m=[z^m]\,(1-X+bz^j U)^{-1}.
\]

**Lemma.** For real \(B\ge1\), integer \(D\ge2\), put \(K=10^5 B(D+3)\).
If \(j\ge K^{100D}\), \(0\le b\le B/j,\ 0\le\lambda\le1\),
then \(C_n,C_{n+k}\) cannot vanish together for \(0\le n\le Dj,\ 1\le k\le j\).

The scale in this lemma is very large. The point is effective control of
*every* separation down to a single lattice step, independently of the mark.
The continuum equation is the \(a=1\) case of the
[hard-rod flow](../../../phase-nine/ordered/proportional-cutoffs.md).
We use its evolution in length, including at lengths where the degree changes.

## An estimate along the real time axis

Put
\[
 E(x)=1+\sum_{1\le m<x}(-\beta)^m(x-m)^m/m!\qquad(x\ge0).
\]
It equals one through time 1, and \(E'(x)=-\beta E(x-1)\) for \(x>1\).
Two successive zeros are more than one unit apart: from the first zero the
derivative keeps its strict sign for the next open unit interval, and the
argument repeats from each subsequent zero. Thus after any zero \(y\),
\(|E|\) increases through time \(y+1\).

Throughout \(0\le x\le D+2\) the function has norm and Lipschitz constant
at most \(M=K^{3D}\). Indeed \(0\le\beta\le2B\), and integration of the delay
equation costs at most a factor \(1+2B\) on each unit interval.
If \(\beta<1/(4(D+2))\), then \(|E(x)-1|\le e^{1/4}-1<1/2\).
Otherwise every unit interval in this time range has
\[
                       \int |E|\ \ge K^{-4D}=:L .                              \tag{1}
\]
Take a half-unit subinterval in a single band with integer part \(m\).
There \(E\) has degree \(m\) and leading coefficient \((-\beta)^m/m!\).
For \(h=1/(2(m+1))\) its order-\(m\) forward difference with step \(h\)
is \((-\beta h)^m\). Integrating its absolute value over the first
subinterval of length \(h\) gives \(h(\beta h)^m\le2^m\int|E|\).
The lower bound is at least
\([2(D+2)]^{-1}[16(D+2)^2]^{-D-1}\ge K^{-4D}\).
This proves (1), also for \(m=0\), using \(m\le D+1\).

We claim that if \(1<x\le D\) and \(|E(x)|\le K^{-40D}\), then
\[
        \left|\frac{E(x+v)-E(x)}{v}\right|\ge K^{-16D}
                         \qquad (0<v\le1).                                    \tag{2}
\]
In fact \(|E(x-1)|\ge K^{-6D}\). For \(x\le2\) this is immediate.
For \(x>2\), if \(|E(x-1)|< K^{-6D}\), the signed integral over
\([x-2,x-1]\) has magnitude at most \(2K^{-6D}/\beta<L/4\).
By (1) both signs then have area greater than \(L/4\).
There is exactly one sign change, and the final part has magnitude bounded
by \(|E(x-1)|\) since it follows a zero by at most one unit. This contradicts
its area bound.

Set \(h_0=K^{-10D}\). On \([x-h_0,x+h_0]\), the derivative has constant
sign and magnitude at least \(K^{-7D}\), by the Lipschitz estimate and
\(\beta\ge1/(4(D+2))\). The interval stays above 1 since a small value at
\(x\) forces \(x-1\ge1/(4B)\) by the explicit first band.
For \(v\le h_0\) this proves (2). For larger \(v\) take the actual zero
\(y\) within \(K^{-33D}\) of \(x\), which exists by this same derivative
bound. For \(w=v\) the change from \(y\) to \(y+w\) has magnitude
at least
\[
 \beta\,\min(w,K^{-9D}/4)\, K^{-6D}/2
\]
because the integrand has one sign on \([y-1,y]\) and magnitude at least
\(K^{-6D}/2\) over its first \(K^{-9D}/4\). Shifting both endpoints
from \(y\) to \(x\) costs at most \(2M K^{-33D}\) by the global Lipschitz
bound. After division by \(v\le1\), use
\(\min(v,K^{-9D}/4)/v\ge K^{-9D}/4\) and \(v\ge h_0\) for the
error. Since \(\beta\ge1/(4(D+2))\), the main term exceeds twice
\(K^{-16D}\) and the error is below \(K^{-16D}\). This proves (2).

## Transfer with a first difference

Write \(c=1/A,\ R=1.01,\ T=U/H,\ a_m=[z^m](1-X)^{-1}\) and
\(q_m=[z^m]T/(1-z)\). On using the coefficient norm
\(\|P\|_R=\sum_i |P_i|R^i\), the bounds in the two-pole lemma give
\(\|H-1\|_R\le0.62,\ \|H^{-1}\|_R\le3,\ \|T\|_R\le6\).
In particular
\[
 |a_m-c|\le3R^{-m},\quad |q_m-T(1)|\le6R^{-m},\quad |q_m|\le6.
\]
For \(m\le(D+1)j\),
\[
 C_m=a_m-b\sum_{i=0}^{m-j}q_{m-j-i}C_i,\qquad
 |C_m-cE(m/j)|\le3R^{-m}+K^{6D}/j.                                            \tag{3}
\]
Here and below a sum with negative upper endpoint is empty.
For details let \(e_m=|C_m-cE(m/j)|\). Replacing \(C_i\) in the convolution
by its model costs at most \(6b\sum_{i=0}^{m-j}e_i\). Replacing \(q\) by
\(T(1)\) in that model costs at most \(606bM\), and the remaining Riemann
sum differs from \(c\beta\int_0^{m/j-1} E\) by at most
\(2B(D+2)M/j\) for \(m\ge j\), including the extra endpoint. For \(m<j\)
both the integral term and sum are set to zero. Inducting over the successive
bands of length \(j\), the bound \(3R^{-m}+P/j\) for previous indices becomes
\(3R^{-m}+(K M+6B(D+2)P)/j\) on the next band. Starting with \(P=0\)
below \(j\), at most \(D+1\) updates give \(P\le(D+1)K^{D+1}M\le K^{6D}\), proving (3).

If \(C_n=0\), then \(n\ge j\) by positivity below \(j\).
For \(x=n/j\), (3) gives \(|E(x)|\le K^{-40D}\), so \(x-1\ge1/(4B)\).
At \(n<m\le n+j\) subtract successive exact recurrences to obtain
\[
 j(C_m-C_{m-1})
  = j[z^m]H^{-1}-jb\sum_{i=0}^{m-j}T_i C_{m-j-i}
  =-c\beta E(m/j-1)+O_* (K^{10D}/j),                                          \tag{4}
\]
where \(T_i=[z^i]T\) and \(O_*(r)\) means an absolute error at most \(r\).
Indeed, putting \(l=m-j\), the error in the last equality is bounded by
\[
 3jR^{-m}+B\left(18R^{-l}+6K^{6D}/j+606M/j+6MR^{-l}\right).
\]
Here \(\sum i|T_i|\le606\) and the omitted tail costs at most \(6R^{-l}\).
Use \(R^{-u}\le 10^9/u^3\) for \(u\ge1\), from the exponential series
with \(\log R>1/200\), and \(l\ge j/(4B)\).

Average (4) from \(n+1\) through \(n+k\). Writing \(v=k/j\), the resulting
quantity \(j(C_{n+k}-C_n)/k\) differs from
\(c(E(x+v)-E(x))/v\) by at most \((K^{10D}+2BM)/j\), by the Lipschitz
bound. The absolute model value is at least \(K^{-16D}/2\) by (2). This excludes a second zero. \(\square\)
