# An exact continuous interpolation of the finite Jacobi triangle

Let \(h=\theta\le1/10\), \(U=ah,\ X=Hh,\ Y=Kh\), with \(a\) the last forbidden first row for a raw short mask. Put
\[
 C_h(v)=\frac{\exp(ihv/2)}{\operatorname{sinc}(hv/2)}
       =\frac{hv}2\cot\frac{hv}2+i\frac{hv}2,\qquad C_h(0)=1.
\]
For a Fourier atom \(e^{i\beta s+i\gamma t}\), its **exact** scaled triangular sum over \(a<j\le H,\ j<k\le K\) is
\[
 {\cal T}_h(\beta,\gamma)=\frac{C_h(\gamma)}{i\gamma}
 \left[e^{i\gamma Y}C_h(\beta)\int_U^X e^{i\beta s}ds
        -C_h(\beta+\gamma)\int_U^X e^{i(\beta+\gamma)s}ds\right].       \tag{1}
\]
The expression at \(\gamma=0\) is removable. Indeed \(h\sum_{l=d+1}^b e^{ivlh}=C_h(v)\int_{dh}^{bh}e^{ivt}dt\); apply this geometric identity to both row sums. Formula (1) continues the exact discrete answer in both height coordinates without introducing a quadrature error.

At a genuine node write \(\xi=(n+3/2)h\). The [positive Mehler formula](positive-bessel-dilations.md) puts \(A_j=\int e^{i(jh+3h/2)v}\,d\sigma_h(v)\) on \([-1,1]\), with \(\|\sigma_h\|<1+.283h^2\). The reflected factors use phase \((\xi-jh)v\). The first marked frequency multiplier is \((1-r e^{-ihv})/\sin h\); the double-short mark adds \((\sin h)e^{-2ihv}/4\), and the height-two mark averages the latter marked expression with \(r e^{-ihv}\) times the first one. The additional term here is relative to the same forward phase \(e^{3ihv/2}\). These have uniformly bounded mass: the first multiplier is bounded by \((1-r)/\sin h+rh/\sin h<1.054\), and adding the shift and taking the indicated average keep it below \(1.08\). The four terms of the [scaled exact pair](fourth-node-second-order.md), including its evaluated full drift, therefore give one complex measure of total variation below \(4.5\) on
\[
              |\beta|,\ |\gamma|,\ |\beta+\gamma|\le2 .
\]
In a triple product the frequencies are \(v_1-v_2,v_2-v_3\); the other products have only one nonzero coordinate. Thus integration of (1) gives the actual signed triangle at every height pair. In particular for fixed \(X\), its \(r\)-th terminal derivative for \(r\ge1\) multiplies the first term by \((i\gamma)^r\) and differentiates away the second. The magnitude of the tenth derivative is below \(4.5(1.002)^2 2^9(X-U)\). On either width-two terminal interval the [three-section Hermite rule](fourth-node-hermite.md) can therefore enclose the exact finite sum with remainder \(<.00064(X-U)\), directly at finite \(h\).

There is also a fourth-order uniform approximation to the *lattice* operation. Replace each \(C_h(v)\) by \(P_h(v)=1+ihv/2-(hv)^2/12\) in (1), keeping the finite Jacobi frequency measure itself unchanged. On the physical triangle, the resulting error in the complete group is less than
\[
                         .22h^4\,(\operatorname{area}(D)+X-U).          \tag{2}
\]
To prove it, differentiate (1) in \(X\), writing the exact row as
\[
 C_h(\gamma)C_h(\beta)\int_X^Y e^{i\beta X+i\gamma t}\,dt
 +\frac{C_h(\gamma)[C_h(\beta)-C_h(\beta+\gamma)]}{i\gamma}
                                     e^{i(\beta+\gamma)X}.              \tag{3}
\]
For \(|v|\le2\) the sine product or cotangent partial fractions show
\[
 \|C_h-P_h\|_\infty<.023h^4,\quad
 \|C'_h-P'_h\|_\infty<.045h^4,\quad
 \|C_h\|_\infty,\|P_h\|_\infty<1.002,\quad
 \|C'_h\|_\infty<.54h .
\]
Indeed, with \(t=hv\), after the quadratic term the cotangent remainder is \(-t^4/720\) times a positive weighted average of \([1-(t/2\pi m)^2]^{-1}\), \(m\ge1\). The coefficients of this average are \(m^{-4}/\sum m^{-4}\). On \(|t|\le.2\) this gives \(|{\rm error}|<|t|^4/719\), \(|\partial_t{\rm error}|<|t|^3/179\) by direct differentiation. In (3) the first product costs less than \(.047h^4\) per unit integration length. In the second the divided difference debits at most \(.023h^4(.54h)+1.002(.045h^4)<.047h^4\). The frequencies between \(\beta\) and \(\beta+\gamma\) remain in the same interval. Integrate over \(s\) and use the total variation \(<4.5\) to obtain (2). In particular there is no small divisor when \(\gamma\) approaches zero.

The polynomial multipliers in (3) are constant-coefficient spatial derivatives of order at most four when applied to the finite Mehler kernels. The remaining dependence on the rank is confined to \(h,\xi\) and the common one-dimensional frequency weight. The two angular directions in (1) have already been summed exactly. Further control of those finite Mehler kernels, or of the three terminal sections directly, is required to close the remaining intermediate ranks.

## Removing the finite Jacobi measure

Let \(\mu\) be the standard semicircle measure on \([-1,1]\) and define
\[
 d\sigma^*_h(v)=\left[1+\frac{h^2}{24}(7-v^2)\right]d\mu(v),
 \qquad \xi^*=c+\frac{3(1-h\cot h)}{8c}.
\]
For \(0\le h\le.1\),
\[
 0\le\frac{d\sigma_h}{d\mu}-\frac{d\sigma^*_h}{d\mu}<.055h^4.
\]
At \(h=0\) the difference is zero; the strict error comparison is for \(h>0\). Indeed set \(a=h(1+v)/2,\ b=h(1-v)/2\). The original density relative to \(\mu\) is \((\operatorname{sinc}h)^{-2}[\operatorname{sinc}a\,\operatorname{sinc}b]^{1/2}\). In its logarithm the order-two term is \(h^2(7-v^2)/24\). By the sine product the successive even terms of \(-\log\operatorname{sinc}h\) are \(\zeta(2m)h^{2m}/(m\pi^{2m})\); each of the net remaining terms is nonnegative and no larger than twice the original one. Thus the higher logarithmic tail is bounded by \(2h^4/[180(1-h^2/\pi^2)]<.0112h^4\). Exponentiation adds at most \((7/24+.000112)^2 e^{.003}h^4/2\), giving the claimed bound. The [corrected true-node phase bracket](positive-bessel-dilations.md) gives \(|\xi-\xi^*|<5h^4/c^3<.0022h^4\).

Under these replacements a forward Jacobi frequency measure changes in total variation by at most \(.055h^4\); a marked one by \(.060h^4\); a reflected one by \(.058h^4\). The marked drift changes by at most \(.063h^4\): its phase is evaluated at \(\xi\), and the same normalized mask multiplier is bounded by 1.08. Set the empty drift to its exact zero throughout. The corresponding total masses of forward, reverse and marked factors are at most \(1.003,1.003,1.084\). Tensor-product telescoping in the two singles and the triple therefore bounds the change of the whole pair-frequency measure by
\[
 [.063+2(.060\cdot1.003+1.084\cdot.058)
       +.060(1.003)^2+1.084\cdot.055\cdot1.003
       +1.084\cdot1.003\cdot.058]h^4 <.50h^4 .
\]
Integrating this against the actual integer sum costs at most \(.50h^4 A\), because the number of pairs times \(h^2\) is \(A-Lh/2\). Now replace \(C_h\) by \(P_h\) in (1) for the surrogate measure, which still has total variation \(<4.5\). If \(T_*\) denotes this explicitly smoothed Bessel answer, the true group \(T_n\) satisfies the uniform error bound
\[
                        |T_n-T_*|<h^4(.72A+.22L).                      \tag{4}
\]
Every surrogate forward factor is simply
\(\big[1+h^2(7+\partial_s^2)/24\big]g(s+3h/2)\), with the stated finite marked shifts. Every surrogate reflected factor is the same differential polynomial applied to \(g(\xi^*-s)\). Thus (4) has removed the rank-dependent Jacobi functions entirely. For the largest fourth-node triangle at \(h=.1\) its absolute error is below .0067; it decreases quadratically in \(h^2\).

For empty one also has the relative terminal interpolation bound at the smallest heights. For integer \(X=Hh\) the exact \(r\)-th terminal derivative for \(r\ge1\) contains \(h\sum_{j=1}^H e^{i\beta jh}\); the remaining factor depends only on \(\gamma\). Since the exact empty pair kernel vanishes identically at \(s=0\), its frequency measure projected onto the \(\gamma\)-coordinate is zero. Replace each \(e^{i\beta jh}\) in the sum by \(e^{i\beta jh}-1\). Its absolute sum is at most \(2h^2\sum_{j=1}^Hj=X(X+h)\). This gives the tenth-derivative bound \(4.5(1.002)2^9X(X+h)\), respecting the genuine mass of the first lattice row.

## Three terminal sections without a Fourier quadrature

For \(L_v=1+(h/2)\partial_v+(h^2/12)\partial_v^2\), let \(M_*(s,t)\) be the four-term pair kernel with the explicit surrogate Bessel factors. Formula (3) for the polynomial multiplier becomes the local identity
\[
 \partial_X T_*(X,Y)=\int_X^Y L_sL_tM_*(X,t)\,dt
  -\left[\frac h2+\frac{h^2}{12}(2\partial_s+\partial_t)\right]
                             L_t M_*(s,t)\big|_{s=t=X}.                \tag{5}
\]
Indeed \([P_h(\beta)-P_h(\beta+\gamma)]/(i\gamma)=-h/2-ih^2(2\beta+\gamma)/12\), giving exactly the diagonal term. For \(r\ge1\), \(\partial_X\partial_Y^r T_*=\partial_t^{r-1}L_sL_tM_*(X,Y)\). This turns all positive-order Hermite data into local jets of elementary combinations of one-variable Bessel functions.

For the zeroth-order section in (5), integration of \(\partial_t,\partial_t^2\) already gives endpoints. Every remaining nonconstant integral is a finite linear combination of
\[
 I_{r,p}(\ell,u;C)=\int_\ell^u g^{(r)}(w)g^{(p)}(C-w)\,dw .
\]
Here the forward shifts are the fixed usual mask offsets. Substitution \(w=t-X+3h/2\) in the triple term gives \(C=\xi^*-X+3h/2>0\) on the physical triangle; the single terms have \(C=\xi^*+O(h)>0\). For arbitrary real endpoints the [incomplete Bessel primitive](incomplete-convolution.md) gives
\[
 I_{0,p}=\partial_C^p[J(u,C)-J(\ell,C)],\qquad
 I_{r,p}=[g^{(r-1)}(w)g^{(p)}(C-w)]_\ell^u+I_{r-1,p+1}.
\]
The derivative in the first formula holds \(\ell,u\) fixed, and the second is integration by parts. Thus every row of the three-section test in (5) has finite endpoint expressions. Its residual (4) applies to every physical finite rank in the stated angular interval and does not grow with the number of potential row pairs at fixed \(X,Y\).

## Removing the rank coordinate

For each fixed real \(0\le X,Y\le13.324\) take \(U=ah,\ a=0,1,2\). The surrogate \(T_*\) is holomorphic in complex \(h\) on \(|h|\le1\), with the removals at zero in all mask quotients and in \(h\cot h\). Its terminal Hermite polynomial on each of the two bands has an \(h\)-Taylor polynomial of degree 17 with **uniform error below \(6\cdot10^{-9}\)** for \(0\le h\le.1\). Thus one can certify the remaining physical signs with a single real first-cut coordinate and fixed bidegree \(17,9\) in angle and terminal cut; it is unnecessary to enumerate the ranks or introduce an angle mesh. The Taylor coefficients are the jets at zero of (5), with the lower endpoint \(U=ah\) differentiated as well.

Here are explicit complex bounds. On \(|h|\le1\), \(|h/\sin h|\le1/(2-\sinh1)<1.213\) by the power series, so \(|\xi^*-c|<.082\). The quadratic semicircle measure has variation below 1.292, the shifted ordinary forward measure below \(1.292e^{1.5}<5.80\), and a reflected measure below \(1.292e^{.082}<1.41\). For the first mask write its forward multiplier as
\[
 \frac{e^{1.5ihv}-
       [e^{i(.5v+1)h}+e^{i(.5v-1)h}]/2}{\sin h}.
\]
The numerator divided by \(h\) has modulus at most \(3e^{1.5}\) by an integral of its derivative from zero. The first forward marked measure has variation below 21.1, adding the two-short shift costs \(1.292(\sinh1)e^{.5}/4<.63\), and multiplying the first mask by \(r e^{-ihv}\) costs at most \((\cosh1)e\) before the final averaging. Hence every marked forward measure has variation below 56. Evaluating the last at \(nh=\xi^*-1.5h\) gives drift size below \(56e^{1.582}<273\). The whole pair measure therefore has complex total variation below \(273+2(56)(1.41)+56(5.80)(1.41)<900\).

In (3) for the surrogate polynomial, \(|P_h|\le7/3,\ |P'_h|\le5/6\). Integrate in \(s\) along the segment \(U\) to \(X\) and in \(t\) along \(s\) to the real \(Y\). Both lengths are below 15.4, both imaginary parts have magnitude at most 2, and the two Fourier exponentials together cost at most \(e^8\). The diagonal exponential alone costs \(e^4\). Consequently
\[
 |T_*|\le900\left[(7/3)^2(15.4)^2e^8
                    +(7/3)(5/6)(15.4)e^4\right]<4\cdot10^9 .
\]
For terminal derivatives of order \(1\le r\le4\) at any of the three real cuts the bound is \(900(7/3)^2\,2^{r-1}(15.4)e^4<3.4\cdot10^7\). The absolute sum of the five endpoint-to-Bernstein jet weights at any of the ten terminal coefficients is below three. In particular every terminal Hermite coefficient has modulus below \(5\cdot10^9\) on the complex unit circle. Cauchy's estimate gives an order-17 tail at most \(5\cdot10^9 h^{18}/(1-h)<6\cdot10^{-9}\).

On the real interval the tenth terminal derivative of the surrogate is bounded by \(4.5(1.002)^2 2^9(X-U)\), just as for the exact transfer, using the polynomial multipliers. Combining the two interpolation steps with (4), comparison of the fixed-bidegree polynomial against
\[
            h^4(.72A+.22L)+.00064L+6\cdot10^{-9}
\]
is sufficient throughout the physical domain. The remaining finite proof obligation is strict positivity after these debits.

An even smaller degree avoids differentiating in \(h\). Sample each of the ten terminal Bernstein coefficients only at the 13 rational sections \(h_j=j/120,\ 0\le j\le12\), and interpolate in \(h\) with degree 12. On \([0,.1]\), letting \(\omega(h)=\prod_{j=0}^{12}(h-h_j)\),
\[
               \max |\omega(h)|\le \frac{12!}{4\cdot120^{13}} .
\]
Indeed for \(120h\in[r,r+1]\) the nearest two factors have product at most \(1/4\); the others have product at most \((r+1)!(12-r)!\le12!\). Cauchy's contour formula for Lagrange interpolation on the unit circle then bounds the full error by
\[
 \frac{5\cdot10^9}{(.9)^{14}}\frac{12!}{4\cdot120^{13}}
                         <2.5\cdot10^{-9}.
\]
The factor \((.9)^{13}\) bounds the contour nodal product from below, and the last .9 bounds the evaluation denominator. This replaces the degree-17 zero jet by a polynomial of bidegree \(12,9\), with 39 fixed angle/terminal sections in the scalar first-cut variable and a smaller final interpolation debit. Only ordinary Bessel endpoint evaluations from (5) are needed.

## The exact first-row divisors

At fixed true \(h>0\) and terminal \(Y\), the continuous function (1) is entire in the first cut \(X\). For a marked mask it vanishes at \(X=U\). For empty it vanishes at **both** \(X=0\) and \(X=-h\). In fact \(C_h(\beta)\int_0^{-h} e^{i\beta s}ds=-h\) at every \(\beta\), as also holds for \(\beta+\gamma\). Thus at \(X=-h\) the atom in (1) depends only on \(\gamma\). As above the projection of the exact empty measure onto that coordinate is zero. It follows that \(T_{\rm empty}(X,Y)/[X(X+h)]\) and \(T_{\rm marked}(X,Y)/(X-U)\) have removable values on their entire first-cut lines. At \(X=Hh\) these denominators are the exact first-row mass \(H(H+1)h^2\) and the admitted length \((H-a)h\), respectively. The vanishing at the second, negative cutoff explains the mass-preserving cells used in the finite-to-Bessel comparison.

## A uniform transfer over all nodes

Equations (1)–(3), including the absolute bound on the spectral measure, are independent of node index. For \(h\le.1\) and any true positive node, let \(c_i\) be its same-index Bessel zero, and replace the reflected phase by \(c_i+3(1-h\cot h)/(8c_i)\). Its error is below \(5h^4/c_i^3<.090h^4\), since \(c_i>3.83\). Thus in the construction of (4) one may use reflected error \(.146h^4\), marked drift error \(.159h^4\), and unchanged forward errors .055 and .060 times \(h^4\). Telescoping the same two singles and triple gives pair measure error below \(.89h^4\). Consequently for **every** positive node and all cuts, the corresponding two-cut transfer obeys
\[
             |T_n-T_{*,i}|< h^4(1.12 A+.22L).
\]
At \(i\ge4\) the original sharper .72 coefficient applies. Signs of the unscaled quotient still use the true anchor orientation. This absolute transfer remains valid for Bessel index growing along the rank sequence. In particular its error tends to zero uniformly in both cuts when \(c_i=o(n^{2/3})\), since \(h=O(c_i/n)\) and \(A+L=O(c_i^2)\).

More generally fix \(p\ge2\). Truncate the even part of \(C_h\) and the even density \(d\sigma_h/d\mu\) at degree \(2p-2\) in \(h\), retaining the linear imaginary term of \(C_h\). Both even series are analytic on a common complex disk \(|h|<1\) uniformly in \(|v|\le2\) for \(C_h(v)\) and \(|v|\le1\) for the density. The density coefficients are polynomials in \(v\), by the logarithmic sine product. Cauchy estimates on a fixed circle of radius greater than .1 bound each remainder by \(C_p h^{2p}\); the derivative in the bounded real frequency of the cotangent remainder has the same order, directly from its even series. Real marked multipliers stay below 1.08 at every order. Retaining the exact true phase gives a finite ordinary Bessel differential expression with absolute error \(O_p(h^{2p}(A+L))\) by the proof of (2) and product telescoping. Using instead the explicit phase above adds \(O_p(h^4 A/c_i^3)\). In either case the absolute error vanishes uniformly in the cuts whenever \(c_i=o(n^{p/(p+1)})\): the first term is \(O_p(c_i^{2p+2}/n^{2p})\), and the explicit-phase term is \(O_p(h^4/c_i)\). This is a transfer of the signed values; establishing a sign still requires the corresponding finite Bessel expression to dominate the error.

## A geometric transfer on the full positive spectrum

For every node index, every angle \(0<h\le\pi/2\), every pair of integer cuts, every original mask and every integer \(p\ge1\), the exact signed sum \(T_n\) admits an explicit ordinary-Bessel approximation \(T_{p,i}\) with
\[
 |T_n-T_{p,i}|\le 100000\,(A+L)\frac{q^p}{1-q},\qquad
           q=25h^2/144\le25\pi^2/576<.429.                          \tag{6}
\]
Use the degree-\((2p-2)\) even truncations of the lattice multiplier and of the Jacobi Fourier density, keep the linear imaginary lattice term, and use \(c_i+\sum_{m<p}b_m(1/c_i)h^{2m}\) for the reflected and drift phases. The \(b_m\) are the [rational Bessel phase polynomials](all-order-jacobi-phase.md), with the sum starting at one. Thus (6) has no rank-dependent Jacobi evaluation or implicit phase and no residual of fixed order as \(p\) increases. The sign orientation at an odd or even index is still the original one. Since \(A+L=O((n+1)^2)\), choosing \(p\) proportional to \(\log(n+1)\) gives any fixed inverse power of the rank as uniform absolute accuracy.

For the constants put \(R=12/5,\ \varepsilon=q^p/(1-q)\). The sine product gives \(|\operatorname{sinc}w|\ge\operatorname{sinc}R>5/18\) for \(|w|\le R\). On that disk \(|\sin w|,|\cos w|<7\) and \(|\operatorname{sinc}w|\le\sinh R/R<3\). The Mehler density relative to the semicircle law therefore has modulus below \((18/5)^2 3<40\) for \(|h|\le R,\ |v|\le1\). At real \(h\le\pi/2\) all Taylor coefficients in \(h^2\) of that density are nonnegative. Indeed the logarithmic coefficient is the positive coefficient of \(-\log\operatorname{sinc}h\) times \(2-[(1+v)/2]^{2m}/2-[(1-v)/2]^{2m}/2\). Thus both the true measure and its truncation have total mass at most \((\pi/2)^2<2.5\), while their variation difference is at most \(40\varepsilon\) by Cauchy's estimate.

For \(x=hv/2,\ |v|\le2\) the even lattice multiplier \(\cos x/\operatorname{sinc}x\) has modulus below 26 on the same complex \(h\)-disk. Its derivative with respect to \(v\) has modulus below 420: \(|\operatorname{sinc}'x|\le\sinh R/2<3.5\) by its cosine integral, so the quotient rule gives \((R/2)[7(18/5)+7(3.5)(18/5)^2]<420\). Thus the respective errors in the multiplier and its frequency derivative are bounded by \(26\varepsilon,420\varepsilon\). On the real interval the nonconstant even coefficients of \(x\cot x\) are negative, and \(0\le x\cot x\le1\). The truncated even part belongs to \([0,1]\), so both full multipliers have modulus below two. The absolute derivative in \(x\) of the full even part increases up to \(\pi/2\) on \([0,\pi/2]\), by the same series, and dominates the truncated derivatives. Restoring the linear imaginary part gives a uniform real \(v\)-derivative bound below three.

The first mark multiplier has modulus at most \(\tan(h/2)+h\cot h\le2\), and each of the other original marks is bounded by \(9/4\). Every marked measure therefore has mass at most \(45/8\); each ordinary or reflected measure has mass at most \(5/2\). The entire surrogate pair has mass below 70. The phase discrepancy is below \(9\varepsilon/c_i<3\varepsilon\) by the spectral estimate. Consequently the ordinary, marked, reflected and scalar drift errors are at most \(40,90,48,108\) times \(\varepsilon\), respectively. This uses \(|e^{iav}-e^{ibv}|\le|a-b|\) for real phases and \(|v|\le1\). Tensor telescoping in two singles and one triple costs less than
\[
 108+2[90(2.5)+(45/8)48]+90(2.5)^2+(45/8)40(2.5)+(45/8)(2.5)48<3000
\]
times \(\varepsilon\) for the pair measure. In the unaltered true lattice formula this debits at most \(3000\varepsilon A\).

Finally replace the lattice multipliers using row formula (3). In its integral term the product error is at most \(104\varepsilon\); the divided difference at the diagonal costs at most \([26(3)+2(420)]\varepsilon\) by the frequency derivative bound. The one-dimensional mean-value integral applies also at \(\gamma=0\). Multiplication by the surrogate pair mass and integration in the first cut give (6). All powers retained in either frequency variable become ordinary Bessel derivatives or the endpoint operators of (5).
