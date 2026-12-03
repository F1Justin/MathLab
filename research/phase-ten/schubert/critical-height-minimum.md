# The unique critical frequency and switching constant

The minimum in the [joint small-height theorem](joint-critical-height-scale.md) and the [truncated-column phase law](truncated-column-critical-phase.md) is achieved at exactly one positive frequency, denoted \(s_*\). Strict enclosures are
\[
 3.7140425<s_*<3.7140438,\qquad 38.5391294<C_*<38.5391297.
\]
Thus in the joint limit **every** first-failing angular node satisfies \(K\phi\to s_*\), and its index \(l\) from the right satisfies \(Kl/n\to s_*/\pi\). In the successive limit the minimizing indices satisfy \(\beta l\to s_*/\pi\). These exclude separated competing subsequential frequencies.

Write \(F(s)=I(s)/s^2,\ I(s)=\int_0^s g'(v)\cos v\,dv\), \(g=2J_1(s)/s\). There is a short endpoint formula valid at all real \(s\):
\[
             I(s)=1-2[J_1'(s)\cos s+J_1(s)\sin s].                     \tag{1}
\]
Indeed the derivative of \(J_0(s)\cos s+J_1(s)\sin s\) equals \(-J_1(s)\sin(s)/s\), by the two Bessel recurrences. Integrating \(g'\cos\) by parts now proves (1), using \(J_1'=J_0-J_1/s\). The integer-order Fourier representation gives \(|J_1|,|J_1'|\le1\). In particular \(F(s)<4/169\) for \(s\ge13\).

For a standard semicircle variable \(V\in[-1,1]\), symmetry gives \(I'(s)=\mathbb E[V\sin((1-V)s)]\). Two integrations of the cosine kernel therefore give
\[
 F(s)=\mathbb E\left[V(1-V)\int_0^1(1-y)\cos((1-V)sy)\,dy\right],
 \qquad
   |F^{(j)}(s)|\le\frac{2^{j+1}}{(j+1)(j+2)} .                         \tag{2}
\]
The bound also holds at zero. Since \((1-V)/2\) has the beta law with parameters \(3/2,3/2\), the coefficient of \(s^{2k}\) is \((-1)^{k+1}a_k\), where
\[
 a_0=1/8,\qquad
 \frac{a_{k+1}}{a_k}
  =\frac{(2m+3)(2m+5)}{m(m+3)(m+4)(m+5)},\qquad m=2k+1 .
\]
In fact \(-\mathbb E[V(1-V)^m]=2^m(3/2)_m\,m/[(3)_m(m+3)]\), and the series divides this by \((2k+2)!\). The signs and low-order derivatives thus follow from one rational recurrence.

The [directed binary64 verifier](check_critical_height_constant.py) uses the terms \(0\le k<60\), bounding the error by the absolute first omitted term. For \(s\le13,\ m\ge121\), the ratio of successive term magnitudes is at most \(169(2+5/m)^2/m^2\). For derivatives of order one and two this is increased by a factor at most \((2k+2)(2k+1)/[(2k)(2k-1)]<1.04\); the resulting bound is less than one. Thus the alternating remainder applies on the full interval, also after differentiating. All integer inputs to individual floating operations are exactly representable, including the denominator below \(2^{29}\). The verifier rounds every multiplication, division and signed accumulation outwards. Its nodes are dyadic.

On \([0,7/2]\cup[4,13]\) linear interpolation on intervals of width \(1/32\) costs at most \(1/(12\cdot32^2)\) by (2). The endpoints plus that cost give \(F<105/4096\) throughout. The same bound holds above 13 by (1), while \(F(15/4)>105/4096\). On \([7/2,4]\) the verifier bounds \(F''\) on each panel of width \(1/64\) by its midpoint value plus \(1/128\), since (2) gives \(|F'''|<1\). Every panel has negative second derivative, and the first derivatives at the two outside endpoints have opposite signs. Thus the sole stationary point there is the unique global maximum. Twenty bisections with strict derivative signs bracket it. The reciprocal of its value is enclosed by bounding \(F\) at the midpoint and adding one third times the squared half-width, from Taylor's theorem around the maximizer. [Raw hexadecimal enclosures](../verification/critical-height-minimum.log)

For the angular-index conclusion put \(M=n+3/2\). The raised Jacobi equation in the [joint-limit proof](joint-critical-height-scale.md) bounds the number of zeros in \((0,\phi]\) above by \(M\phi/\pi+1\) through Sturm spacing. For fixed \(0<d<1\) its potential on \([d\phi,\phi]\) is \(M^2(1+o(1))\) uniformly, since \(n\phi\to\infty\). Comparison from below with a constant potential bounds the zero count there below by \((1-o(1))(1-d)M\phi/\pi-O(1)\). Let \(d\) decrease to zero to obtain \(l\sim n\phi/\pi\). The consecutive gaps of \(c_l=j_{2,l}\) tend to \(\pi\) by the same comparison on the Bessel half-line, proving \(c_l/l\to\pi\) for the successive limit.
