# The ordinary tag-density range controls every root

Fix \(j\ge4,\ r=j-1,\ E=e+1,\ W=E\log(2E)\). There exist \(c_j>0,n_j\) such that the full marked rows \(U_{n-r,e-r,\eta}\prec U_{n,e,\eta}\) have simple strictly interlacing negative roots whenever
\[
 n\ge n_j,\quad r\le e\le n,\quad W^2\le c_j n,\qquad
                 0<\eta E^r\le c_j n^{j-3}.                            \tag{1}
\]
Every upper root increases strictly with \(\eta\) in this interval. For \(\eta=1\), (1) includes \(e\le c n^{1/3}\) at threshold four and \(e\le c_j\sqrt n/\log n\) at every threshold \(j\ge5\). The onset and constants are qualitative.

It suffices to prove the statement when both ratios in (1) tend to zero, by choosing a sequence of failures with both ratios at most \(1/i\) otherwise. Bounded \(e\) is covered by the fixed-tag theorem. Write \(n=jN+s,\ 0\le s<j,\ B=N^{j-3}/\eta,\ c=j!/j^r\). Thus \(W=o(\sqrt N),\ E^r=o(B)\), and we may suppose \(e\to\infty\). Use \(t=j!c^{-j}N^{j+1}B^j x\) as the physical high coordinate for both rows, including the lower row with ordinary quotient \(N-1\) if necessary. The proof below preserves all \(j\) residues of the high expansion and all descending ordinary coefficients. [Exact coefficient formula (3)–(4)](power-range-tags.md) · [Uniform ordinary intervals and intermediate root](relative-circle-tags.md) · [Mixed-section root theorem](mixed-high-sections.md)

## A common section with slowly varying positive weights

Write \(S(z)=\sum_{k=1}^{j-1}z^k/k!,\ H(z)=j!(e^z-1-S(z))/z^j\). For \(0\le u<j\), let
\[
 D_u(\beta,t)=\frac{(j+1)^u u!}{N^u}
   \sum_{\ell=0}^N (\beta)_{\underline\ell}(j!)^\ell t^{-\ell}
                   [z^{u+j\ell}]e^{S(z)}H(z)^{\beta-\ell}.
                                                                    \tag{2}
\]
Here \(D_u\) uses the **same** \(N\) for both rows. With \(d_u=(c/B)^u/((j+1)^u u!)\), put \(p_{j-1-u}(X)=d_uD_u(N,t(-X))\) for real \(X>0\), and \(p_X(z)=\sum p_v(X)z^v\). Let \(L=c_0E^{-rj}\) for a sufficiently small fixed \(c_0>0\). Uniformly for \(|x|\ge L/2\),
\[
 |D_u(N,t(x))-1|=O_j\big(N^{-1}+N^{j+1}/|t(x)|\big)=o(1).            \tag{3}
\]
The term \(\ell=0\) is a polynomial of degree \(u\) in \(N\) with leading term normalized to one. For \(|\beta-N|\le N/4\), Cauchy on \(|z|=1/N\) bounds \(e^SH^{\beta-\ell}\) by \(C_j\), the falling factorial by \((3N)^\ell\), and the resulting \(\ell\ge1\) tail by a geometric series of size \(O_j(N^{j+1}/|t|)\). The full (2) is uniformly bounded on this \(\beta\)-disk. It follows that \(|D_u(\beta,t)-D_u(N,t)|\le C_j|\beta-N|/N\) on its middle half. For \(|x|\ge L\), Cauchy on disks of radius \(|x|/4\) in (3) gives \(|x\,\partial_xD_u(N,t(x))|=o(1)\). These bounds hold independently of the chosen radius \(X\ge L\). On the real negative ray \(p_v(X)>0\) and \(\max_v|d\log p_v/d\log X|=o(1)\).

Take \(q=j-1-s,\ J=J_e\) and the two polynomials in a fresh variable \(y\),
\[
        G_X(y)=T_q(p_XJ)(y),\qquad K_X(y)=T_q(p_X zJ')(y).
                                                                    \tag{4}
\]
The coefficient of \(y^i\) in \(G_X\) is \(\sum_u p_{j-1-u}a_{ji-s+u}\), with invalid \(a_k\) set to zero. In \(K_X\) each term acquires the factor \(ji-s+u\). Since \(k a_k=\binom er a'_{k-1}\) for the matching coefficients \(a'\) on \(e-r\) labels, \(K_X/\binom er\) is the lower mixed section for residue \(s+1\) when \(s<j-1\). At \(s=j-1\) it is \(y\) times the lower mixed section for residue zero. In statements about the lower physical row use this lower mixed section, removing the forced factor when present.

The theorem for positive mixed sections gives simple nonzero roots, same-row log spacing at least \(c/E\), and strict cross interlacing. The nonzero cross gaps in log modulus are at least \(c/W\) uniformly in \(X\). In detail \(K_X/G_X=b+\sum d_\lambda y/(y+\lambda)\) where \(1\le d_\lambda\le j\), \(0\le b=K_X(0)/G_X(0)\le q\) by the degree-\(q\) coefficient at zero. At a nonzero numerator root within \(c|\xi|/E\) of a denominator root \(\xi\), the other summands are bounded absolutely in total by \(C_j W\) using the denominator log mesh. Isolating the \(\xi\) summand gives distance at least \(c|\xi|/W\). Other cross gaps already suffice. The weight-sensitivity bound of the same theorem shows that all nonzero root log-moduli of both sections have derivative \(o(1)\) with respect to \(\log X\).

The high ranks of each row are well defined on the whole ray. If \(h_i\) denotes its coefficient of \(y^i\), (3) and the matching factorials give, for the row's own residue \(s'\),
\[
 h_0\asymp B^{-s'},\qquad h_1\asymp E^{r(j-s')},\qquad
 h_2/h_1\le C_j E^{rj}.
                                                                    \tag{5}
\]
Here \(s'=0\) gives \(h_0\asymp1\). Indeed each fixed valid \(a_k\asymp_j E^{rk}\), and successive terms with \(u\) increasing have upper geometric factor \(O_j(E^r/B)=o(1)\). All comparisons are for a fixed row and use the same harmless normalization. For \(s'=0\), every root modulus is at least \(h_0/h_1\gg E^{-rj}\). For \(s'>0\), let the decreasing inverse moduli be \(v_1\ge v_2\ge\cdots>0\). The identity \(2\sum_{i<k}v_i v_k=\sum_i v_i(\sum v_k-v_i)\) gives \(\sum_{k\ge2}v_k\le2h_2/h_1\). Since \(\sum v_k=h_1/h_0\gg E^{rj}\), just one modulus is \(o(E^{-rj})\), while the rest are at least \(cE^{-rj}\). These constants can be chosen independently of a fixed \(c_0\): for every such choice (3) eventually places all \(D_u\) between \(1/2\) and \(2\), and (5) then has fixed matching-factorial constants. Choose \(c_0\) below one quarter of the resulting high-root lower bound. This identifies exactly the nonzero pure-section high ranks of both rows. The remaining small rank when \(s'>0\) is the intermediate rank already isolated below.

For each high branch let \(\ell_i(Y)\) be the log-modulus of that root of \(G_{\exp Y}\) or of the lower mixed section. It maps \([\log L,\infty)\) into itself by (5), and is a contraction there for large \(N\), by the uniform derivative \(o(1)\). Hence there is a unique real center \(Y_i=\ell_i(Y_i)\). The ordering and gaps of all upper and lower centers persist. If \(\ell_b(Y)-\ell_a(Y)\ge c/W\) for two successive high branches, then
\[
 Y_b-Y_a\ \ge\ c/W-o(1)|Y_b-Y_a|.
\]
Thus \(Y_b>Y_a\) and their difference is at least \(c' /W\). This uses the same \(p_X\) for the two rows. The moduli \(X_i=e^{Y_i}\) define disjoint circles around \(-X_i\) of radii \(c_1 X_i/W\), with \(c_1>0\) sufficiently small.

## Comparing the true row on a moving center's circle

Fix such a center \(X_i\), and now freeze \(p^*=p_{X_i}\). Write \(G^*\) for the appropriate upper or lower mixed section. On its circle, partial fractions and the log mesh yield
\[
 \frac{|G^*(x e^z)|}{|G^*(x)|}\le C e^{CW|z|},\qquad
 \frac{|h_v^*(x e^z)|}{|G^*(x)|}\le C W e^{CW|z|}\quad(|z|\le1),       \tag{6}
\]
where \(h_v^*\) is any single weighted component of \(G^*\). For the first inequality factor the polynomial and use \(\sum_\lambda |x|/|x+\lambda|\le CW\) as on the relative circles. For the second, the ratio of a tail of the components to \(G^*\) is a nonnegative bounded complete-Bernstein rational function from (3) of the mixed-section theorem, with normalized pole masses summing to at most one. A component is the difference of two such tails. Cancel the denominator factor at \(xe^z\) in each summand before estimating the other factors, paying at most \(CW\) for \((|x|+\lambda)/|x+\lambda|\). The lower components use the original matching polynomial \(J_{e-r}\) and its own residue, so this proof applies unchanged there. Cauchy at \(|z|=d/(CW)\) for \(1\le d\le e\) gives factors \((CW)^d\) in their Euler derivative bounds, without a remaining \(d!\). Also \(G^*(|x|)/|G^*(x)|\le e^{CE}\), from the relative mesh and the product of the two factorials on the sides of the enclosed root.

Choose \(W\ll T\ll\sqrt N\), and consider the exact coefficient-index formula at a fixed \(x\) on the circle. After division by the row-wide factor \(T_{N'}t^{N'}N'^{s'}c^{-s'}(B')^{s'}\), where \(N',s',B'\) are that row's parameters, equations (3)–(4) of the power-range proof express the result as a sum in which each component \(h_{j-1-u}^*(x)\) has its \(i\)-th monomial multiplied by an analytic function. Uniformly on \(|i|\le T\), that function can be written as
\[
           C(i;x)+R_u(i;x),\qquad
 \sup|C-1|=o(1),\qquad
 \sup|R_u|=O_j((T+1)/N)+o(1/W).                                      \tag{7}
\]
Here \(C\) is common to all \(u\) of the given row. To verify (7), take the two normalized Gamma factors and \((1-1/t)^k\) in the cited exact formula with \(k=ji-s'\), the value at \(u=0\). Uniform Stirling bounds their product by \(1+O_j((1+T)^2/N+(1+T)/|t|)\). Shifting \(k\) by \(u<j\) and \(\beta=\lfloor n'/j\rfloor-k+i\) by \(-u\) changes the normalized Gamma product by \(1+O_j((1+T)/N)\): the quotients are products of at most \(ru+u\) normalized linear factors or their inverses. The power contributes the factor \((1-1/t)^u=1+O_j(1/|t|)\). The ordinary coefficient multiplier is (2) with \(\beta=N+O_j(T+1)\), hence equals \(D_u(N,t)+O_j((T+1)/N)\). Within the circle (3) and its Cauchy derivative give \(D_u(N,t(x))=D_u(N,t(-X_i))+o(1/W)\). Its frozen value stays bounded away from zero.

For a lower row with quotient \(N'=N-1\), take \(C\) with its own Gamma parameters. The exact lower coordinate \(x'\) satisfies \(x'/x=(N/N')^{j+1+j(j-3)}=1+O_j(1/N)\), and the common factor \((x'/x)^i\) is analytic and \(1+O_j(T/N)\). Its \(B'\) in \(d_u\) introduces a factor \(1+O_j(1/N)\), and the normalization \(N'^{-u}\) in (2) does the same. The missing term \(\ell=N\) in the finite sum is at most \(C(C_jN^{j+1}/|t|)^N\) on \(|i|\le T\), by the same geometric bound. These adjustments prove (7) for the lower row using the same physical center and the same frozen weights. For either row the exact overall normalizing denominator is nonzero on the closed circle disk.

Taylor expand (7) in the coefficient index through degree \(e\). Apply the polynomial from \(C-1\) to \(G^*\) itself, using the first inequality in (6), and the polynomial from each \(R_u\) to its component, using the second inequality. Dividing the errors by \(|G^*(x)|\) gives
\[
 C_j\!\left(o(1)+W\big[O_j((T+1)/N)+o(1/W)\big]\right)
             \sum_{d=0}^{e}(C_jW/T)^d=o(1).
\]
For every real index \(i\le e\) the Taylor remainder is \(O((E/T)^{e+1})\) by Cauchy. All components have positive coefficients summing to \(G^*\), so the envelope bound \(e^{CE}\) absorbs the remainder since \(T/E\to\infty\). The true row thus has exactly one simple real zero on the interior of every high disk, by Rouché and conjugation. In particular both rows realize the high ordering of their common mixed sections.

## The remaining ranks

For each residue \(s'>0\) the intermediate root of the actual row has modulus comparable to \(N^{j+1}(B/E^r)^{j-s'}\). Its leading terms at the two sign-test points are \(1/((j+1)^{s'}s'!)+a_{j-s'}y\). The other terms there are \(O_j(E^r/B)\), by the remaining exponents \(s'(i-1)+u\). The factorial error is \(O_j(E^2/N)=o(1)\) and the ordinary tail has relative size \(O_j(N^{j+1}/|t|)=o(1)\). Each high radius is at least \(cN^{j+1}(B/E^r)^j\); the two intermediate scales when both are present differ by a factor comparable to \(B/E^r\). For \(s=0\) only the lower intermediate rank is present, for \(1\le s<j-1\) the upper intermediate root precedes the lower, and for \(s=j-1\) only the upper intermediate rank is present. These are precisely the ranks excluded from (5). The ordinary contour signs and root count require \(E^r/B=o(1)\). At \(t=0\) the correction is bounded by \(\exp(C_j E^r\eta/n^{r-1})-1=o(1)\) also for \(\eta>1\). Thus the previously proved ordinary intervals and their degree count join the high and intermediate roots. The lower row has degree one less and positive leading coefficient, so the eligible-block derivative identity gives strictly positive root velocity in \(\eta\). [Ordinary signs, constant term and orientation](relative-circle-tags.md) · [Intermediate signs and exponents](growing-tags.md)
