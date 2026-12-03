# A uniform growing range of eligible sets

Fix \(j\ge4\), put \(r=j-1,\ \nu=j-3\), and use the ordinary-weight rows \(M_{n,e}=U_{n,e,1}\) of the [fixed-tag theorem](fixed-tags-all-thresholds.md). There are constants \(c_j>0,\ n_j\), depending **only on the threshold**, such that
\[
 n\ge n_j,\quad r\le e\le c_j\log n
 \quad\Longrightarrow\quad M_{n-r,e-r}\prec M_{n,e}.                    \tag{1}
\]
Both rows have only simple negative roots.

There is also a larger range for the ordinary-scale part. With a possibly different \(c_j>0\), if \(r\le e\le c_j n^{\nu/r}\) and \(n\ge n_j\), then \(M_{n,e}\) has exactly \(\lfloor n/j\rfloor\) roots in \(|t|\le K_j\lfloor n/j\rfloor^{j+1}\), each simple and negative. These roots alternate strictly with all the ordinary-scale roots of \(M_{n-r,e-r}\) in the order of the corresponding ordinary rows. The \(h=\lfloor((n\bmod j)+\lfloor e/r\rfloor)/j\rfloor\) remaining upper roots lie outside the circle. At \(j=4\) this controls the ordinary-scale roots for \(e\le c_4 n^{1/3}\).

## Bounds independent of the insertion order

At every zero \(-x\) of an ordinary row \(P_v\) use the common radius \(R\) and \(I_l=R^lP_{v+l}(-x)/(v+l)!\) from the fixed-tag proof. There are constants \(C_j>1,N_j\) such that, for every integer \(l\) with \(v+l\ge0\), simultaneously at all these zeros and \(v\ge N_j\),
\[
       |I_l|\le C_j^{1+|l|}\min(|I_{-r}|,|I_r|),\qquad
                    (1+x)R^r/v^r\le C_j v^{-\nu}.                      \tag{2}
\]
The second inequality and the lower bounds on the two denominators require only the fixed shifts \(\pm r\). For the new order dependence it suffices to bound the integral absolutely after subtracting a scalar multiple of \(I_0=0\).

In the extreme coordinate \(w=(j+1)u/M,\ R=w\), the arc \(z'=w\zeta e^{z/j}\) is deformed to \(z=z_*(\zeta u/M)+i\theta\), with two bounded connectors. Hence \(K_j^{-1}\le |z'/R|\le K_j\) uniformly. The upper bound on the integral of its absolute scalar density is a constant times the common peak normalization. On each translated arc this follows by integrating \(e^{-cM\theta^2}\) near zero and using the fixed exponential loss away from it. The connector portions also have a fixed exponential loss. There are only \(j\) arcs. In a fixed compact \(u\)-interval containing ordinary zeros the two adjacent exponential sections stay separated at those zeros; farther out the same lower bounds follow from the cosine phase difference \(\pi/j\). Therefore the absolute bound after insertion increases by at most \(K_j^{|l|}\). All insertions are taken in the original \(v\)-row integral, so factorial factors from separately normalizing shifted rows do not enter. [Extreme arc estimates](../../phase-nine/elementary/positive-density-anchors.md) · [Compact extreme section estimates](../../phase-nine/elementary/reachable-edge.md)

On the compact and growing Gaussian contours away from this extreme, center by subtracting \(\cos(lq)\), where \(Re^{iq}\) is the upper saddle. At the saddle the centered multiplier divided by \(\sin(rq)\) has magnitude at most \(C_j(1+|l|)\), since \(0<q<\pi/j\) and \(|\sin(lq)|\le |l|q\). On the compact contours the scalar absolute integral is bounded in peak units and \(\sin(rq)\) has a positive lower bound. On the growing and folded contours write \(y=\Im(Re^{iq})\), so \(\sin(rq)\asymp_j y/R\). All paths lie in \(K_j^{-1}\le|z'/R|\le K_j\). Near the saddle the normalized change in \((R/z')^l\) is bounded by \(C_j^{1+|l|}|z'-Re^{iq}|/y\) by factoring the power difference (or its reciprocal); the same bound holds at the conjugate saddle. The scalar Gaussian absolute mean of this displacement divided by \(y\) is \(O_j(1)\), including the near-fold region where it is \(O_j((Ly^3)^{-1/2})\) above the fixed Airy cutoff. The remaining arcs permit the global multiplier \(C_j^{1+|l|}R/y\), whose factor \(R/y\) is already absorbed by the scalar exponential losses in the centered-insertion proof. The constants in those scalar majorants are independent of \(l\).

At the finitely many remaining Airy ranks, center by subtracting one. On the central vertical segment the divided insertion \(((a/z')^l-1)/(\delta_A/a)\) is bounded by \(C_j^{1+|l|}(1+|\Im z'|/\delta_A)\), by the same difference-of-powers bound and the bounded real offset in units of the Airy length \(\delta_A\). The complementary arcs allow \(C_j^{1+|l|}a/\delta_A\) and the scalar tails absorb \(a/\delta_A\). The two fixed shifts divided by the common Airy normalization times \(\delta_A/a\) have nonzero limits at each of these simple Airy roots. These bounds prove (2). [Common contour with signed shifts](arbitrary-fixed-tags.md) · [Absolute Gaussian and fold estimates](../../../papers/editions/large-blocks/large-blocks.tex)

## The ordinary intervals at polynomially many tags

Set \(N=\lfloor n/j\rfloor,\ s=n-jN,\ m=\lfloor e/r\rfloor\) and \(a_k=e!/((r!)^k k!(e-rk)!)\). In the claimed range \(e=o(n)\). Each additional shift by \(r\) in a physical coefficient ratio costs at most \(C_j R^r/n^r\), since its \(r\) denominator factors are all at least \(n-e-r\ge n/2\) for large \(n\). Write \(a_1=\binom er\); choosing ordered disjoint subsets gives \(a_k\le a_1^k/k!\). At an \(A=P_n\)-root, divide the correction to its leading linear contribution \((t-1)a_1 P_{n-r}\) by that contribution. By (2) its absolute value is at most
\[
           C_j\sum_{k\ge2}\frac{(C_j a_1 n^{-\nu})^{k-1}}{k!}.
\]
The correction in \(M_{n-r,e-r}/P_{n-r}\) there has the analogous bound starting at its first extra shift. At a \(P_{n-r}\)-root compare \(M_{n,e}\) to \(P_n\) using \(I_r\) in (2): the linear term vanishes, and the error begins at \(k=2\). The first nonzero shift of the lower row has the same relative estimate with \(a_1\) replaced by \(\binom{e-r}{r}\); if this number is zero the lower row is ordinary. Taking \(c_j\) small makes all these errors less than \(1/2\). Both constant terms are positive by the all-singleton partition. Hence the ordinary alternating gaps contain the real roots in the order proved in the fixed-tag argument.

To count them uniformly, expand the leading coefficient of each \(a_k(t-1)^kP_{n-rk}\) exactly as in that argument. Put \(\delta=\lfloor(s+k)/j\rfloor,\ u=s+k-j\delta\), \(T_N=n!/((j!)^N N!)\). Relative to \(T_NN^st^N\), on the circle \(|t|=K_jN^{j+1}\) the leading monomial is bounded by
\[
                      C_j a_k(C_{j,K_j} N^{-\nu})^k .
\]
Indeed \((n-rk)!/n!\le(n-e)^{-rk}\), \(N!/(N-k+\delta)!\le N^{k-\delta}\), and the fixed residual coefficient is \(O_j(N^u)\). The geometric bound on the ordinary coefficient tail is uniform over these rows, since their quotients are comparable to \(N\). Also \(|1-1/t|^k\le\exp(e/|t|)\). First choose fixed \(K_j\) so the ordinary tail is less than one quarter of its leading term. Then choose \(c_j\) smaller, bounding the sum for \(k\ge1\) by another quarter using \(a_k\le a_1^k/k!\). Rouché gives exactly \(N\) roots inside. The ordinary alternating intervals lie inside the circle by the same ordinary bound, enlarging \(K_j\) once at the outset to cover both consecutive row sizes. Each of their roots is therefore simple and unique. The same applies to the lower row. This proves the polynomial-range assertion independently of any information on its exterior roots.

## Uniform separation of the remote roots

We first establish (1) on all sequences with
\[
                         e=o(\log n).                                   \tag{3}
\]
Bounded \(e\) is covered by the fixed-tag theorem. All implicit constants below depend only on \(j\). In particular we can take \(e=o(\sqrt N)\). For the leading term indexed by \(k\) the two factorial approximations in the fixed-tag proof have relative errors \(O_j(e^2/N)\) uniformly for \(0\le k\le m\), by summing \(\log(1+O_j(e/N))\) over \(O(e)\) factors. The order-\(u\) coefficient \([z^u]e^SH^{N-k+\delta}\), \(0\le u<j\), has relative error \(O_j((e+1)/N)\) from its leading term \(N^u/((j+1)^u u!)\), by the explicit degree-\(u\) polynomial. Thus (2) of the fixed-tag theorem has a relative error \(O_j((e+1)^2/N)\) in every leading monomial, now with \(B_N=N^\nu\).

The integer outer section \(f(x)=\sum a_{q+jv}x^v,\ q=(-s)\bmod j\), has simple negative roots. Its matching lower section is \(b=(q f+jx f')/\binom er\). We claim that every distinct root in these two sections, also counting zero for separation, is at least \((e+1)^{-C_j}\) from the others, and all their absolute values are at most \(C_j(e+1)^j\). Only positive-degree sections require an argument.

First consider the diagonal operations in the fixed-tag coefficientwise Rolle proof. Multiplication of coefficient \(k\) by \((\alpha)_{\underline k}\), \(\alpha>D-1\), in fact preserves all real-rooted degree-\(D\) polynomials, including mixed-sign roots. In the same recurrence \(H_{d+1}=(y-b(\alpha-d))H_d-byH_d'\) the real factor parameter \(b\) can have either sign. Division by \(byH_d\) makes the equation for the new roots
\[
               (\alpha-d)/y+\sum_{\xi:H_d(\xi)=0}1/(y-\xi)=1/b .
\]
All residues are positive, the poles are real, and the nonzero level is attained once in every internal gap and once on the appropriate outside. Nonzero simple roots persist at each step because the pole at zero is distinct and \(H_{d+1}(0)=-b(\alpha-d)H_d(0)\ne0\). This proves the claim for factorizations with finite nonzero roots; limits include zero roots and degree drops. Reversal proves the same for the reciprocal rising-factor operation.

Each such diagonal operation preserves a lower bound on the ratios of successive absolute roots of a real negative-rooted input. Indeed, if the minimum ratio is \(\lambda_0>1\), then \(P(x),P(\lambda x)\) strictly interlace for \(1<\lambda<\lambda_0\), and all their real linear combinations are real-rooted by the alternating signs or the partial-fraction test. The operations commute with \(x\mapsto\lambda x\), so all output combinations remain real-rooted. For generic \(\lambda\) the two simple output root sets do not meet. The output ratio maps the open upper half-plane into a single open half-plane: it is analytic there, and a real value would give a nonreal root of a real linear combination. Its real simple poles therefore have residues of one sign, forcing the two sets to interlace. As these sets differ by a multiplicative dilation, every successive output root ratio is at least \(\lambda\). Letting generic \(\lambda\) increase to \(\lambda_0\) proves the assertion.

Choose one of the falling parameters \(\alpha=D+\gamma\) distinct from \(D\) in the section factorization. Its \(\gamma\) satisfies \(-1+1/(rj)\le\gamma\le1-1/(rj)\). Apply it first to \((1+x)^D\). The monic reciprocal on the positive axis is the generalized Laguerre polynomial
\[
 Y(y)=\sum_{h=0}^D (-1)^{D-h}\binom Dh(\alpha)_{\underline{D-h}}y^h .
\]
Its coefficients directly give \(yY''+(\gamma+1-y)Y'+DY=0\). All roots are positive and simple by Rolle. In coordinates \(y=e^v\), \(Z(v)=Y(e^v)\) solves \(Z''+(\gamma-e^v)Z'+De^vZ=0\). Multiplying \(Z\) by \(\exp((\gamma v-e^v)/2)\) removes the first derivative and gives potential
\[
 Q(v)=(D+(\gamma+1)/2)e^v-e^{2v}/4-\gamma^2/4\ \le\ (D+1)^2 .
\]
On an interval of length \(h\) between successive zeros, integration by parts and the Dirichlet Wirtinger inequality give \((\pi/h)^2\le\sup Q\). The consecutive logarithms of root moduli are therefore separated by at least \(\pi/(D+1)\). Positive reciprocation and dilation preserve the spacing, as do all remaining coefficient multipliers by the preceding argument. Degree one needs no spacing estimate.

For \(f\) itself the sum of reciprocal absolute roots is \(a_{q+j}/a_q\le (e+1)^{rj}\), and the sum of absolute roots is \(a_{q+j(D-1)}/a_{q+jD}\le(r!)^j(e+1)^j\), by the matching factorials. Thus every section root has magnitude bounded above and below by fixed powers of \(e+1\). This also applies to the nonzero roots of \(b\), which are roots of a section of \(J_{e-r}\). The ratio estimate now bounds the distances *within* either section from below by \((e+1)^{-C_j}\). For a nonzero \(b\)-root \(y\) close to an \(f\)-root \(\xi\), the identity \(q+j y f'(y)/f(y)=0\) gives
\[
           \frac1{|y-\xi|}\le \frac{q}{j|y|}
                          +\sum_{\zeta\ne\xi:\, f(\zeta)=0}\frac1{|y-\zeta|}.
\]
If the distance is less than half the minimal \(f\)-gap, all denominators in this last sum exceed half that gap. For a linear \(f\) the sum is empty. This bounds the reciprocal distance by another fixed power of \(e+1\). For \(q=0\) the additional root at zero was already separated by the lower modulus bound.

Choose \(\rho_e=(e+1)^{-C'_j}\) smaller than one quarter of all these separations and all nonzero root moduli. Around each nonzero section root \(\xi_i\) take a circle of this radius. The high limiting polynomial \(g\) is either the section or \(x\) times a section with strictly positive constant. Its positive-coefficient envelope is \(g(|x|)\). The local root factor gives \(|x-\xi_i|/(|x|+|\xi_i|)\ge(e+1)^{-C_j}\) on the circle. The factor for any other nonzero root \(\xi_k\) contributes at least one half of
\[
 \frac{||\xi_k|-|\xi_i||}{|\xi_k|+|\xi_i|}
   =\tanh\!\left(\frac{|\log|\xi_k|-\log|\xi_i||}{2}\right)
   \ \ge\ c\,|k-i|/D,
\]
with the nonzero roots indexed in order of modulus and \(D\) their number. Here the circle offset is at most one quarter of the gap, and the final bound uses the logarithmic spacing and the positive minimum of \(\tanh(s)/s\) on \([0,\pi/2]\). A factor \(x\) has modulus ratio one. Products on the two sides of \(i\) yield at least \(\exp(-C D)\): indeed \((i-1)!(D-i)!\ge (D-1)!/2^{D-1}\) and \((D-1)!/D^{D-1}\ge\exp(-C D)\). Thus throughout the circle,
\[
                   |g(x)|\ \ge\ \exp(-C_j(e+1))\,g(|x|).
\]
Each circle lies in the annulus \((e+1)^{-C_j}\le |x|\le C_j(e+1)^j\).

In these coordinates the actual normalized function differs from \(g\) by at most \(N^{-1}(e+1)^{C_j}g(|x|)\). For every \(\delta\) with \(k_0=j\delta-s\ge0\), its leading term has weight \(a_{k_0}\). Every other contributing \(k=k_0+u,\ 1\le u<j\), has \(a_{k_0+u}/a_{k_0}\le(e+1)^{ru}\) directly from the matching factorials and carries \(B_N^{-u}\). The residual constants involve only \(j,u\). If \(s>0,\delta=0\), then \(k_0<0\); all its at most \(j\) coefficients are polynomial in \(e\) and carry at least \(B_N^{-1}\) after normalization. In this case \(g(|x|)\ge a_{j-s}|x|\ge(e+1)^{-C_j}\). These termwise comparisons, together with the relative leading factorial error \(O_j((e+1)^2/N)\), give the bound for the leading monomials. Replacing each ordinary row by its leading monomial costs \(O_j(N^{j+1}/|t|)\le N^{-j\nu}(e+1)^{C_j}\) relatively and \((1-1/t)^k\) has relative error \(O(e/|t|)\). The lower row can use the **same** high coordinate as the upper row: replacing \(N\) by \(N-1\) dilates \(x\) by \(1+O_j(1/N)\), changing each monomial by a relative \(O_j((e+1)/N)\). Under (3) the error is smaller than the circle lower bound. The normalization has no pole on or inside these disks. Rouché gives exactly one actual root in each. Conjugation makes it real and simple, and the relative order between both rows is preserved.

For a positive residue \(s\) with an intermediate root put \(q=j-s\ge1\). In its coordinate \(y\) the limiting linear polynomial is \(L_s(y)=1/((j+1)^s s!)+a_q y\). At \(y=(1\pm1/4)y_0\), \(y_0=-1/((j+1)^s s!\,a_q)\), its absolute value is fixed and positive. For growing \(e\), \(a_q\asymp_j e^{rq}\), while \(a_k\le e^{rk}/k!\). For \(\delta\ge1\), \(k=j\delta-s+u\), the remaining size of the normalized leading term is thus at most \(C_j^{\delta+1}(e^r/B_N)^{s(\delta-1)+u}\), using \(k-q\delta=s(\delta-1)+u\). The terms other than \(\delta=1,u=0\) sum to \(O_j(e^r/B_N)\) by a geometric series; terms with \(\delta=0,k\ge1\) satisfy the same total bound. The relative factorial and ordinary-tail errors tend uniformly to zero on these two points. There is consequently a sign change, with the root magnitude equal to \(N^{j+1}B_N^{j-s}\) times a factor between \((e+1)^{-C_j}\) and \((e+1)^{C_j}\). All nonzero high roots exceed this scale, because \(B_N^s/(e+1)^{C_j}\to\infty\). For two consecutive intermediate roots, the ratio of scales is \(B_N\); their polynomial-in-\(e\) factors cannot reverse the ordering. The ordinary circle lies strictly below both. The outer root counts from the residue split now exhaust the remaining degrees, making the intermediate roots simple, and their order joins the ordinary intervals as in the fixed-tag theorem.

Finally, failure of (1) for all positive choices of \(c_j\) and \(n_j\) would give \(n_i\ge i\) and \(e_i\le(\log n_i)/i\) violating the strict interlacing. This contradicts (3) and proves (1). The explicit growth orders in these two conclusions are lower bounds on the covered range. The constants and the best possible tag growth for all roots remain open.
