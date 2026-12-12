# Different equal-radius pairs can be tangent at only finitely many bounded shapes

Fix \(j\ge2,\ p=j-1\), and set
\[
 E(z)=\sum_{\ell=0}^p z^\ell/\ell!,\qquad Y(z)=e^z-E(z),\qquad
 K=1+\kappa>1.
\]
Use the equation \(E(z)+tY(z)=K\), with **real** \(t<0\).
Consider two solutions \(w,v\) of the same minimum modulus, with
\(v\notin\{w,\bar w\}\). Include real solutions as singleton
conjugacy classes. Call the contact exceptional if

* at least one of \(w,v\) is multiple, or
* both are simple and \(\partial_t\log|w|=\partial_t\log|v|\),
  with \(K\) held fixed in these derivatives.

**Theorem.** On each compact subinterval of \(\kappa>0\), there
are only finitely many shapes with an exceptional contact. In fact
there are only finitely many such \((\kappa,t)\) there.

This is a statement about tangency of the logarithmic radii, not
about every switch of the nearest conjugacy class. Transverse
switches between distinct classes can persist over shape intervals.

## Exclusion of an arc varying in shape

Suppose there is a real analytic arc of exceptional contacts
with \(K\) nonconstant. Parametrize all the roots and coordinates
on a smaller open arc analytically, then complexify its real
parameter. Use stars for reflection in that parameter, so
\(w^*=\bar w,\ v^*=\bar v\) on the arc and
\[
                ww^*=vv^*.                                      \tag{1}
\]
We may take one of the two alternatives in the definition throughout.
For simple roots differentiation of (1) along the real arc, using
the equality of the \(t\)-partials and \(K'\ne0\), also gives
equality of the \(K\)-partials of the logarithmic radii.

The special algebra here is the derivative **on** the equation.
With \(A=(1-t)/(p!K)\) we have
\[
 E'(z)+tY'(z)=K(1-Az^p),\qquad
 \partial_K\log|z|=\frac1K\Re\frac1{z(1-Az^p)}.                   \tag{2}
\]
In the multiple case \(A\) is algebraic over the field
\(L=\mathbb C(w,w^*,v,v^*)\), since \(Az^p=1\) for one root.
In the simple case put \(G(z,U)=1/[z(1-Uz^p)]\). Then \(A\)
is a zero of
\[
             G(w,U)+G(w^*,U)-G(v,U)-G(v^*,U).
\]
This rational function over \(L\) is not zero. Its value at
\(U=0\) is \((w+w^*-v-v^*)/(ww^*)\), nonzero by (1) and the
distinct classes. Thus \(A\) is again algebraic over \(L\).

Let \(r\) be the rational linear rank of the four germs modulo
constants. If \(r=0\), then \(t\) must vary, and the two constant
roots satisfy both \(E(w)=E(v)\) and \(Y(w)=Y(v)\). Equality
of their exponentials gives the same real part. Equal modulus
then gives the same conjugacy class, a contradiction. Hence
\(r\ge1\). Write the four germs as affine forms, with rational
slopes, in \(r\) of them making a basis modulo constants.
At least one root varies and both moduli agree. The
[differential theorem of Ax](gamma-branch-rigidity.md) gives
\[
         r+1\le\operatorname{trdeg}_{\mathbb C} L(A,K)
             \le \operatorname{trdeg}_{\mathbb C} L+1\le r+1.             \tag{3}
\]
Indeed every exponential of a listed germ \(z\) is
\[
         e^z=\frac{K(1-p!A E(z))}{1-p!AK},                       \tag{4}
\]
since \(1-p!AK=t\ne0\). Consequently the \(r\) basis germs are
algebraically independent, and \(K\) is transcendental over \(L(A)\).

Equation (1) must now hold as a polynomial identity for the
affine forms in \(r\) independent variables. None of them can
be constant. If one were constant its reflection would also
be constant, so the opposite product could not be a nonconstant
product of linear polynomials. By unique factorization, \(v\)
is proportional to \(w\) or \(w^*\). The multiplier is rational
by the slopes. It has modulus one on the real arc and the two
classes differ, so it is \(-1\). After reflection if needed,
\(v=-w\). Multiplying (4) at \(w,-w\) gives
\[
       K^2(1-p!A E(w))(1-p!A E(-w))=(1-p!AK)^2 .
\]
The nonzero constant term on the right contradicts transcendence
of \(K\) over \(L(A)\). This excludes the arc.

## Finiteness

For shapes in the specified compact interval, the two end charts
of the [angle formula](gamma-physical.md#a-finite-subdivision-of-the-real-marking-axis)
put every contact inside a fixed compact negative marking interval.
All relevant roots are bounded there. The contact conditions,
including minimality and the two alternatives, are globally
subanalytic on these boxes. Here the derivative in \(t\) is given
by implicit differentiation, using (2). If infinitely many shapes
occurred, analytic cell decomposition with definable choice would
supply a real analytic arc of contacts over an open shape interval,
contrary to the first part. At each fixed shape there are only
finitely many markings where two different minimal classes occur,
by the real-interval argument of the angle formula. This proves
both assertions. \(\square\)

Only the finiteness step needs the global minimum restriction.
The exclusion of a varying arc works for arbitrary roots subject
to the stated equality and tangency or multiplicity conditions.
