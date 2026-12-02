# A quadratic-order transfer for the actual fourth-node triangle

Let \(h=\theta\le1/10\) at the fourth actual node, \(c=j_{1,4}\), \(g=2J_1(x)/x\), and \(d=g'(c)\). For a raw mask, let \(f_i^n=A_i\) if empty and \(f_i^n=D_{i,S}/(m_S\sin h)\) otherwise. The corresponding continuous pair \(M\) is the one in the [three-section theorem](fourth-node-hermite.md). The following first-order sampling formulas hold on all admissible rows with \(s=ih\):
\[
 \begin{array}{c|c|c|c|c}
 S& f(s)&\eta(s)&a_f&\eta_n\\ \hline
 \varnothing&g&3g'/2&0&0\\
 \{1\}&g'&g''+g/2&d&-g''(c)/2\\
 \{1,2\}&g'&g''+3g/4&d&-g''(c)/2\\
 \{2\}&g'&g''/2+5g/8&d&-g''(c)
 \end{array}
\]
Their remainder bounds are \(|f_i^n-f(s)-h\eta(s)|<.57h^2\) for empty and \(<3h^2\) for marked. At full rank \(f_n^n=a_f+h\eta_n+O(4.2h^2)\) for marked and is exactly zero for empty. Throughout \(|A_{n-i}-g(c-s)|<.312h^2\).

Indeed the [positive dilations](positive-bessel-dilations.md) and the true phase bound \(|(n+3/2)h-c|\le h^2/c\) give the reflected estimate and the ordinary expansion \(A_i=g(s)+1.5hg'(s)+O(.57h^2)\). The forward deformation costs at most \(9h^2/(32-9h^2)<.283h^2\); the Taylor remainder for the argument shift costs at most \(1.125\|g''\|_\infty h^2\le.28125h^2\).

For the first mark write \(b(s)=8J_2(s)/s^2\), \(g'=-sb/4\). Its exact value is \(-(s-h)(\sin h/h) B_{i-2}/4\) for \(i\ge2\), with the zero value at \(i=1\). The raised quantity differs from \(b(s+h/2)\) by at most \(25h^2/(48-25h^2)<.525h^2\). Since \(|b'|\le1/\sqrt6<.409,\ |b''|\le1/6,\ s<13.36\), expansion at \(s\) gives remainder at most
\[
 \left\{\frac{13.36}{4}\left(.525+\frac1{48}
                      +\frac{1+.05(.409)}6\right)+\frac{.409}8\right\}h^2
 <2.5h^2 .
\]
The first-order term is \(b/4-sb'/8=g''/2-3g'/(2s)=g''+g/2\), by the Bessel equation, including the removable origin. The same expansion at \(i=1\) follows from the factor \(s-h=0\). For \(\{1,2\}\) add \(\sin(h)A_{i-2}/4=hg(s)/4+O(.06h^2)\) using its argument \(s-h/2\). For \(\{2\}\) average this with \(r f_{i-1,\{1\}}^n\). The shift on the latter adds \(-hg''\) to its first-order term and costs at most \((\|g'''\|_\infty/2+\|g'''+g'/2\|_\infty)h^2\le.5625h^2\). The cosine costs at most \(.25h^2\), since \(|f_{i-1,\{1\}}^n|\le.375+.1(.75)+2.5(.1)^2<.5\). These give the three marked bounds. At \(i=n\), use \(nh=c-1.5h+O(h^2/c)\), \(\|g''\|,\|g'''\|\le1/4\), \(\|\eta'\|<.54\) and \(g(c)=0\). The exact node relation identifies this sampled value with the full signed drift. This proves the table and all constants.

Put \(s=jh,t=kh\). For \(M=a_f-f(s)g(c-s)-f(t)g(c-t)+f(s)g(t-s)g(c-t)\), define the explicit correction
\[
 N(s,t)=\eta_n-\eta(s)g(c-s)-\eta(t)g(c-t)
    +[\eta(s)g(t-s)+\tfrac32 f(s)g'(t-s)]g(c-t).
\]
The exact scaled pair \(M_n=f_n^n-f_j^n A_{n-j}-f_k^n A_{n-k}+f_j^n A_{k-j}A_{n-k}\) satisfies
\[
                 |M_n-M-hN|<16h^2 .
\]
In fact each single product costs at most \((3+.312)h^2\) using \(|f_i^n|\le1\). In the forward pair of the triple product the bounds are \(3h^2\) for the first replacement, \(1.1(.57)h^2\) for the second and \(1.5\|\eta\|\|g'\|h^2\le.563h^2\) for the cross term. Reinstating its reverse factor costs another \(.312h^2\), since the original forward product has modulus at most one. Adding the drift remainder \(4.2h^2\) gives less than \(16h^2\). At empty mask one may use \(4h^2\) instead. The latter uses \(\|\eta\|\le.563\) and both forward remainder constants .57.

For \(a=\max S\) or zero, let \(U=ah,\ X=Hh,\ Y=Kh\), \(L=X-U\), and let \(D=\{U<s<X,\ s<t<Y\}\) have area \(A\). Then the scaled actual sum satisfies
\[
 \left|h^2\sum_{a<j\le H,\ j<k\le K}M_n(jh,kh)
 -\iint_D (M+hN)\,ds\,dt-\frac h2 B_M\right|
                  \le h^2(44A+7L),                                   \tag{1}
\]
where all first-order edge terms are retained with their signs:
\[
 B_M=\int_X^Y M(X,t)\,dt-\int_U^Y M(U,t)\,dt
           +\int_U^X [M(s,Y)-M(s,s)]\,ds .
\]
To prove (1), first use the right-endpoint trapezoid identity in \(t\) on each discrete row. Its remainder summed in \(s\) is at most \((8/12)Ah^2\), since \(|M_{tt}|\le8\). Applying the same identity in \(s\) to \(W(s)=\int_s^YM(s,t)dt\) produces the first two boundary pieces; \(|W''|\le12+8(Y-U)\) and \(L(Y-U)\le2A\). The resulting remainder is at most \(h^2(L+4A/3)\). The correction \(M(s,Y)-M(s,s)\) has derivative in \(s\) bounded by 12, so changing its right-endpoint sum to the stated integral costs \(3Lh^2\) after multiplication by \(h/2\). For \(hN\) an ordinary lattice estimate suffices. The unit bounds on \(g\) and its derivatives and the explicit table give \(\|N_s\|,\|N_t\|\le12,\ |N|<4\), using \(|\eta|\le1,\ |\eta'|<.54\). The area discrepancy along \(t=s\) is \(Lh/2\); the mesh error here is at most \(h^2(24A+2L)\). Finally the number of pairs times \(h^2\) is \(A-Lh/2\le A\). Adding the four errors yields the claimed bound with room to spare.

Every term on the right side of (1) is a continuum Bessel pair integral or a one-dimensional boundary primitive. As functions of the terminal coordinate, the new integrands have Fourier frequencies of modulus at most two. Consequently the terminal Hermite reduction still needs only a fixed list of sections when the signed first correction is retained. Equation (1) itself supplies a uniform second-order approximation down to \(h=1/10\); the signs of the corrected expressions at the smaller ranks require further bounds.

## An analytic reduction of the comparable-height rank floors

**Theorem.** At the actual fourth node, every present group has the strict outward sign for all \(n\ge1300,\ K-H\le .11n\), and for all \(n\ge950,\ K-H\le .028n\). This uses the archived one-dimensional diagonal certificate. Assume \(Y>3\pi\), since the lower frequencies have previously been proved at all ranks.

In (1) the remainder can be sharpened to \(h^2(10A+6L)\) for empty and \(h^2(23A+6L)\) for marked. For empty, \(\|\eta\|\le.563,\|\eta'\|\le.375\); differentiating \(N\) gives
\[
 \|N_s\|\le2(.375+.563\cdot.375)+1.5(.375^2+.25)<1.76,\qquad
 \|N_t\|\le .375+.563(.375)+.563(.375)+1.5(.25)+1.126(.375)<1.60 .
\]
For marked use \(\|\eta\|\le1,\|\eta'\|<.54,\|f\|\le.375,\|f'\|\le.25\) in the same product rule, giving \(\|N_s\|<2.12,\|N_t\|<1.89\). Combined with the exact per-pair remainders \(4h^2,16h^2\) and the previous trapezoid errors, these prove the sharpened bounds.

On the half-line write \(J=\int_0^\infty g^2=16/(3\pi)\). Plancherel applied to the semicircle density gives
\[
 \int_0^\infty (g')^2=J/5,\qquad \int_0^\infty(g'')^2=3J/35.
\]
Indeed the ratios are the second and fourth moments of the density proportional to \(1-v^2\) on \([-1,1]\). Thus \(\|g'\|_2\|g\|_2<.76,\ \|\eta\|_2\|g\|_2<1.78\) for every marked mask, and \(\|g'\|_2^2<.34\). For any common single-row function \(v\), its two appearances in the triangle sum integrate to \((Y-X)\int_U^Xv+(X-U)\int_U^Yv\). Each prefix with \(v=\eta(s)g(c-s)\) is bounded by \(\|\eta\|_2\|g\|_2\). In each of the two triple integrals in \(N\), fix the final row \(t\): the first two factors are bounded in their \(s\)-convolution by the product of their half-line \(L^2\) norms. The outer integral costs at most \(\int_0^\infty|g|<5\). Finally \(|\eta_n|\le3d/c<.0077\), \(A<89\). We obtain
\[
 \left|\iint_D N_{\varnothing}\right|
     \le1.5(.76)(Y+10)<26.6,\qquad
 \left|\iint_D N_{\rm marked}\right|
     <.0077(89)+1.78Y+5(1.78+1.5\cdot.34)<36 .
\]
These estimates bound the whole signed first-order correction even though a raw fourth-wave marked pair can have the opposite sign.

Let \(\delta=Y-X\). The last boundary piece of \(B_M\) is exactly
\[
 -g(c-Y)\left[(X-U)f(Y)-\int_U^X f(s)g(Y-s)\,ds\right].
\]
Its absolute value is below \(2.36\) in the empty case and \(1.74\) when marked. This follows from Cauchy–Schwarz and \(Y|g(Y)|\le2/\sqrt Y,\ Y|g'(Y)|\le3/\sqrt Y\). The upper row is bounded by \(3\delta\) or \(1.16\delta\). At \(U=0\) the lower empty row vanishes identically. For marked, \(U\le2h<.029\); uniformly through these small \(s\), \(|g'(s)|\le s/4,\ |g(c-s)|<.04s\) by the near-node estimate in the [origin proof](fourth-node-hermite.md). Its row satisfies
\[
 \left|\int_s^Y M(s,t)\,dt\right|
 \le Y(.034+.01s^2)+.76+(s/4)(1.7)<1.25 .
\]
This bounds the lower row in \(B_M\), and the omitted continuous first strip from zero to \(U\) costs at most \(1.25U\le2.5h\).

Combining (1) with the [diagonal bounds](fourth-diagonal-primitive.md), the total losses from the lower reserves \(0.604955,1.182797\) are, respectively, at most
\[
 C_0(\delta)+h[26.6+(3\delta+2.36)/2]+970h^2,\qquad
 C_1(\delta)+h[36+(1.16\delta+3)/2+2.5]+2128h^2 .
\]
Here \(10A+6L<970,\ 23A+6L<2128\). In the first range insert \(\delta<1.5,\ h<.01028\) and \(C_0<.185,\ C_1<.280\), giving losses below \(0.597,0.928\). In the second insert \(\delta<.38,\ h<.0141,\ C_0<.008,\ C_1<.014\), giving losses below \(0.601,1.006\). Thus all four comparisons are strict.
