# Eventual whole-row strict interlacing at every sufficiently large fixed shape for cutoffs three through five

For each \(j=3,4,5\) there is a finite \(K_j\) such that every fixed \(\kappa\ge K_j\) has a row floor \(N(j,\kappa)\) with the following property. For \(n\ge N(j,\kappa)\), all of \(R_{n,j}^{(\kappa)},\ldots,R_{n+j,j}^{(\kappa)}\) have simple negative zeros, and every two of these rows strictly interlace. No upper bound on shape is imposed, and the row floor may depend on shape. The same proof applies to every independent fixed coefficient exponent \(a>0\) of the same denominator. For cutoff two [eventual interlacing](quadratic-bounded-shapes.md) holds at every positive shape. At every \(j\ge6\), each sufficiently large finite shape has a [positive limiting fraction of nonreal zeros](finite-shape-nonreal-expansion.md).

The finite-shape denominator for the rows is \(D_x(w)=1-(X(w)+xY(w))/\kappa\). The [additive bulk theorem](additive-bulk-and-real-shapes.md) and the [finite rare-fold theorem](critical-cutoff-real-layer.md) give a single negative cut \(x\le x_c\). Off that cut the smallest denominator root is unique and simple. At every \(x<x_c\) it is a simple conjugate pair, with nonzero derivative of its upper angle in the real marking. The angle increases from zero to \(\pi/j\) as the physical marking decreases from \(x_c\) to \(-\infty\). Near the fold this follows from the real square-root normal form; on compact rare intervals away from the fold, \(\partial_v\arg w_+=1/\eta+O(\eta^{-2})>0\); on the overlapping bulk interval it follows from the strict character-function and Cauchy–Riemann signs. The next denominator root is separated at each such point, including the fold.

The [exterior theorem](fixed-cutoff-exterior.md) already deals with all sufficiently large \(|x|\) including genuinely complex zeros. On compact off-cut regions the uniform one-root coefficient estimate excludes zeros at large \(n\). At a point of the open cut, the two simple transverse branches give analytic local coordinates \(t=(2i)^{-1}\log(w_+/w_-)\) and \(B=(w_+w_-)^{1/2}\). They are real on the cut, \(B>0\) there, \(t'_x\ne0\). After dividing the coefficients of \(D_x^{-a}\) by \(b_n(a)B^{-n}\), the uniform two-singularity estimate is
\[
  A_+(t)e^{-int}+A_-(t)e^{int}
          +O\big(n^{-1}(|e^{int}|+|e^{-int}|)\big);
\]
the two nonvanishing amplitudes are conjugate on the real line. In a small neighborhood, \(|n\Im t|\) sufficiently large gives a strict unique dominant term. Within the bounded strip, absorb \(A_+/A_-\) into the analytic phase \(t-(2in)^{-1}\log(A_+/A_-)\). After a positive real normalization this gives cosine with \(O(1/n)\) error. Its simple zero disks contain exactly one true zero by Rouché; reflection makes it real and simple. The compact portions of the open cut have finite such covers. This leaves only the finite real fold.

## An exact count near a separated quadratic fold

This argument works at any real analytic separated first fold of this type. Use the real uniformizer \(\sqrt{x_c-x}\) on its oscillating side. The inverse root pair at the fold \(w_c>0\) is \(w_c\pm iA\sqrt{x_c-x}+O(x_c-x)\) with \(A>0\). The odd analytic phase parameter \(t=(2i)^{-1}\log(w_+/w_-)\) has positive derivative in that uniformizer at zero. Thus \(x=x(t)=x_c-c t^2+O(t^4)\), \(c>0\), is holomorphic and even, with \(x'(t)<0\) for small \(t>0\). The positive geometric radius \(B(t)=\sqrt{w_+w_-}\) extends as an even nonzero holomorphic function. Factor
\[
       D_{x(t)}(B(t)z)=(1-ze^{it})(1-ze^{-it})H(z,t).
\]
Here \(H\) is even in \(t\), holomorphic and zero-free on a fixed disk \(|z|\le1+\epsilon\) for \(t\) near zero by the separated fold and division by the two true zeros, including their double value at \(t=0\). It has \(H(0,t)=1,\ H(1,0)>0\); use its logarithm from zero. Put
\[
 C_n(t)= B(t)^n [w^n]D_{x(t)}(w)^{-a},\qquad
 A_+(t)=H(e^{it},t)^{-a}(1-e^{2it})^{-a},\qquad
 b_n(a)=(a)_n/n! .
\]
For real \(t>0\) take the continuous angle
\(\alpha(t)=\arg A_+(t)=a(\pi/2-t)-a\Im\log H(e^{it},t)\), extending smoothly to \(\alpha(0+)=a\pi/2\).

Fix a sufficiently small \(s_0>0\). For all large \(n\) there are \(s_n=s_0+O(1/n)\) and an integer \(k\) such that \(ns_n-\alpha(s_n)=k\pi\), since that phase has strictly positive derivative near \(s_0\). On the upper semicircle \(|t|=s_n\), the quotient
\[
                   C_n(t)/(b_n(a) A_+(t)e^{-int})
 \tag{1}
\]
has strictly positive real part, including both endpoints. Away from fixed small neighborhoods of the real endpoints the root \(e^{it}\) is strictly nearest, with fixed gap, so (1) tends uniformly to one. Near either endpoint the two roots are separated in angle since \(|\Re t|\) is bounded away from zero. The fixed-gap two-root slit estimate above applies uniformly. If \(n\Im t\ge D\), the other normalized main term has magnitude \(O(e^{-2D})\), and \(D\) can be fixed sufficiently large. If \(n\Im t\le D\), the circle gives \(|\Re t\mp s_n|=O_D(n^{-2})\). At each real endpoint \((A_-/A_+)e^{2int}=1\) exactly by the choice of \(s_n\) and conjugation. On the short intervening arc the same expression is \(e^{-2n\Im t}(1+O_D(1/n))\). This proves (1), with a positive real value at each endpoint because both numerator and reference main term are real there. All branch powers in the reference are continued from the real interior of the \(z\)-disk; on the upper semicircle \(1-e^{2it}\) has positive real part in its interior. At \(t=is_n\), both factors defining \(A_+\) are real and positive for small \(s_0\).

The continuous change of argument of \(A_+\) along this upper semicircle from \(s_n\) to \(-s_n\) equals \(-2\alpha(s_n)\): its chosen logarithm at the imaginary midpoint is real, and reflection gives the opposite endpoint values. The exponential contributes \(2ns_n\), and the quotient (1) has argument change zero. Thus \(C_n\) has upper semicircle argument change \(2k\pi\), and by conjugation the full circle has change \(4k\pi\). The disk contains **exactly \(2k\) zeros in \(t\)** with multiplicity.

All are on the real axis. At \(t=v/n\), uniformly on bounded complex \(v\)-disks,
\[
   C_n(v/n)/b_n(2a)\ \longrightarrow\ H(1,0)^{-a}\Phi_a(v),
 \qquad
   \Phi_a(v)=\mathbb E e^{iv(2U-1)},\quad U\sim{\rm Beta}(a,a).
 \tag{2}
\]
This is the beta-binomial convolution for the two quadratic factors, followed by the exponentially summable Taylor coefficients of the analytic multiplier. In particular \(C_n(0)>0\) for large \(n\). For sufficiently large fixed \(L\), \(\Phi_a\) has exactly \(L\) simple positive zeros below \(v_L=(L+a/2)\pi\), and \(\operatorname{sgn}\Phi_a(v_L)=(-1)^L\), by the [endpoint exponent homotopy](quadratic-bounded-shapes.md). One may also see its nonzero zeros are real and simple directly: \(f(y)=\Phi_a(zy)\) satisfies \((y^{2a}f')'=-z^2y^{2a}f\), so integration against its conjugate from zero to a zero at \(y=1\) forces \(z^2>0\); ODE uniqueness excludes multiplicity. Formula (2) supplies \(L\) distinct signs-changing positive roots before \(v_L/n\).

For real \(v_L/n\le t\le s_n\), the [coalescing-pair real slit estimate](quadratic-bounded-shapes.md) applies with the present uniformly zero-free analytic \(H\). It gives
\[
 C_n(t)=2 b_n(a)|A_+(t)|\{\cos(nt-\alpha(t))+O(1/(n\sin t))\}.
 \tag{3}
\]
Choose \(L\) so large that the error is smaller than \(1/2\). At the left endpoint the phase is \(L\pi+O_L(1/n)\) and its actual sign is \((-1)^L\) by (2). Each successive phase mark \((L+1)\pi,\ldots,k\pi\) through \(s_n\) has the alternating sign in (3), giving a further \(k-L\) positive roots. Evenness gives the same \(k\) negative roots. These \(2k\) distinct roots exhaust the full argument-principle count, and hence every one is simple. The even degree-two map \(x(t)\) identifies the \(\pm\) pair, taking it to a simple point strictly to the left of \(x_c\). The image of the disk contains a fixed neighborhood of the fold for large \(n\). Combined with the exterior bound and the compact analytic covers this proves eventual whole-row simple negative-rootedness.

## Signs at neighboring rows

Fix \(0<|h|\le j\). We show \(\operatorname{sgn}(P_{n+h}(x)/P_n'(x))=-\operatorname{sgn}h\) at every root of \(P_n=[w^n]D_x^{-a}\) for large \(n\). The [full exterior-window theorem](exterior-interlacing-window.md) already gives this outside the fixed disk. On compact subintervals of the open cut the local two-root estimate gives the leading phase shift \(h t\), with \(0<t<\pi/j\) and \(t'_x<0\); thus \(\sin(ht)\) has the sign of \(h\) with a uniform strict margin, proving the stated sign by the same simple-cosine-zero comparison.

Near the fold take any subsequence of real positive root parameters \(t\to0\). If \(nt=v\) stays bounded, every subsequential limit of \(v\) is a positive simple zero of \(\Phi_a\). Besides (2) and its derivative one has, on compact complex \(v\)-disks,
\[
 n\left(\frac{C_{n+h}(v/n)}{b_{n+h}(2a)}
                   -\frac{C_n(v/n)}{b_n(2a)}\right)
       \longrightarrow h H(1,0)^{-a}v\Phi_a'(v).
 \tag{4}
\]
Indeed the degree-\(l\) normalized quadratic kernel is \(\mathbb E(\cos t+i(2U-1)\sin t)^l\). In the difference its factor \((\cos t+i(2U-1)\sin t)^h-1\), multiplied by \(n\), converges uniformly in \(U\) to \(hi(2U-1)v\). For the analytic convolution term of index \(d\), the difference of ratios \(b_{n+h-d}(2a)/b_{n+h}(2a)-b_{n-d}(2a)/b_n(2a)\) is \(O_{a,h}(d/n^2)\) for \(d\le n/2\), by their product formula. The exponentially small cofactor tail absorbs all larger \(d\), including the finitely many new top indices when the degree changes. This gives (4). At a root it shows that \(C_{n+h}/\partial_t C_n\) has the sign of \(h\).

If \(nt\to\infty\), use the conjugate upper and lower cut amplitudes \(M_n,\overline{M_n}\) of the same real slit estimate. Normalized by \(b_n(a)\), the leading expression is \(2\Re(e^{-int}M_n)\) with exponentially small remainder, \(M_n=A_+(t)+O(t^{-a}/(nt))\). Taking the small-circle radius \(1/n\) for both degrees gives
\[
                   M_{n+h}-M_n=O_{a,h}(t^{-a}/(n^2t)).
\]
This is the [two-degree slit bound](quadratic-bounded-shapes.md): after subtracting the frozen root multiplier, the difference on the slit has the extra factor \(O(|z/e^{it}-1|+1/n)\); the argument is unchanged for each fixed signed \(h\). At a root, \(\Im(e^{-int}M_n)\) has magnitude comparable with \(t^{-a}\). Its sign agrees with \(\partial_t C_n\): the root lies within \(o(1)\) in phase of a cosine zero, and the exact count above gives just one simple real root in its successive sign-mark interval, with the cosine signs on the two sides. At degree \(n+h\) the main real part is consequently \(\sin(ht)\Im(e^{-int}M_n)\) up to \(O(t^{-a}/(n^2t))\) and an exponentially small term. Since \(nt\to\infty\), this error is \(o(t^{1-a})\) and the resulting sign relative to \(\partial_tC_n\) is the sign of \(h\). In both fold regimes \(x'(t)<0\), and the normalizing powers of \(B(t)\) and \(b_n\) are positive at the zero. This proves the claimed physical derivative sign.

The sign rule applied in either row gives strict alternation, since the degrees of any two rows within the window differ by at most one and every root is already real and simple. This completes the full-window theorem for each fixed sufficiently large shape.
