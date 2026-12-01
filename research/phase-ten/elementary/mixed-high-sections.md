# Mixed residue sections with a common interlacer and a preserved root mesh

For \(0\le q<j\), write \(T_q P(x)=\sum_{i\ge0}[z^{q+ji}]P(z)x^i\). Take \(p(z)=\sum_{v=0}^{j-1}p_vz^v\) with every \(p_v>0\), and \(J(z)=\prod_{\ell=1}^m(1+a_\ell z)\) with distinct \(a_\ell>0\). At every \(q\) put
\[
     G=T_q(pJ),\qquad K=T_q(p\,zJ'),\qquad D=T_q(zp'J).
\]
Then \(G(0)>0\), every root of \(G\) is simple negative, and \(K/G\) has a simple pole at each root \(\alpha\) with
\[
                1\le-\operatorname*{res}_{\alpha}(K/G)/|\alpha|\le j .
                                                                    \tag{1}
\]
Its numerator and denominator therefore strictly alternate on their finite nonzero roots, including the possible endpoint \(K(0)=0\). If the consecutive log-moduli of the roots of \(J\) have gap at least \(h>0\), the same is true of \(G\). The positive polynomial \(p\) may have complex roots. For the matching polynomial \(J_e(z)=\sum_k (e)_{\underline{rk}}z^k/((r!)^k k!)\), \(r=j-1\), one can take \(h=\pi/(\lfloor e/r\rfloor+1)\). The conclusions about pole locations and mesh are vacuous for constant \(G\).

## Phase order of the sections

In the upper half-plane set \(\theta=\arg x\in(0,\pi)\). The sections \(f_0,\ldots,f_{j-1}\) of \(p\) start as positive constants. After multiplying by any number of factors \(1+az\), \(a>0\), they remain nonzero there and admit phases satisfying
\[
    \psi_0\ge\psi_1\ge\cdots\ge\psi_{j-1}\ge\psi_0-\theta.
                                                                    \tag{2}
\]
Indeed the new sections are \(f_0+axf_{j-1}\) and \(f_i+af_{i-1}\) for \(i>0\). Their phases lie in \([\psi_0,\theta+\psi_{j-1}]\) and \([\psi_i,\psi_{i-1}]\), respectively. All sums lie in cones of width less than \(\pi\), and the new extreme phases differ by at most \(\theta\). Conjugation and positive coefficients now give real negative zeros. The same reasoning starting with \(p=1\) gives (2) for the sections of \(J\) alone wherever they are nonzero, by first taking \(p=1+\epsilon(z+\cdots+z^{j-1})\) and then passing to the limit. Empty sections contribute zero to sums.

For fixed \(q\) the nonzero quantities \(p_v T_q(z^vJ)(x)\) thus appear in increasing phase as \(v\) increases, in a cone of width at most \(\theta\). Before wrapping in the residues these are \(p_v T_{q-v}J\), and after wrapping they are \(p_v xT_{j+q-v}J\). For any nondecreasing real weights \(c_v\), the imaginary part of
\[
              \frac{\sum_v c_v p_vT_q(z^vJ)}{G}
                                                                    \tag{3}
\]
is nonnegative. After multiplying by \(|G|^2\) it is the sum of \((c_v-c_w)\operatorname{Im}(h_v\bar h_w)\) over \(v>w\), with \(h_v=p_vT_q(z^vJ)\). If \(0\le c_v\le C\), the ratio on the positive axis belongs to \([0,C]\).

A rational real function of this kind has the expansion \(b+\sum_\lambda d_\lambda x/(x+\lambda)\), \(\lambda>0,\ b,d_\lambda\ge0,\ b+\sum d_\lambda\le C\). In fact every actual pole is simple and has a negative residue: the imaginary part of a higher-order principal part changes sign in the upper half-plane, as does a simple pole with positive residue. The polynomial part has no positive degree by boundedness on the positive axis. Evaluating at zero and at positive infinity gives the expansion and the total bound. This argument permits repeated zeros in the arbitrary denominator before its common factors are cancelled. Applying it to \(c_v=v\) proves that \(D/G\) uses total pole mass at most \(j-1\).

## Simplicity and residues

For each index \(\ell\), put \(J_\ell=J/(1+a_\ell z)\) and \(L_\ell=T_q(p zJ_\ell)\). By (2) the ratio \(L_\ell/T_q(pJ_\ell)\) has nonnegative imaginary part in the upper half-plane, including at \(q=0\) where \(L_\ell=xT_{j-1}(pJ_\ell)\). The real Möbius map \(z\mapsto z/(1+a_\ell z)\) preserves this property. Thus \(L_\ell/G\) has at most simple poles, with nonpositive residues. If \(G\) had a repeated root \(\alpha\), every \(L_\ell(\alpha)\) would vanish. The polynomials \(J_\ell\) are a basis of all polynomials of degree at most \(m-1\), by evaluation at \(-1/a_k\). Therefore \(T_q(p z)(\alpha)=0\) by taking the constant member of that space. For \(q>0\) this is \(p_{q-1}\), and for \(q=0\) it is \(\alpha p_{j-1}\), both nonzero. The constant term of \(G\) is at least \(p_q\). This proves simplicity, including the case \(m=1\); \(m=0\) gives constant \(G\).

Since \(K=\sum_\ell a_\ell L_\ell\), \(K/G\) also has nonnegative upper-half-plane imaginary part. The ordinary Euler identity
\[
                   K+D=qG+jxG'                                      \tag{4}
\]
now proves (1). The right-hand side after division by \(G\) has residue \(j\alpha\) at \(\alpha\), whereas \(D/G\) can contribute at most \((j-1)|\alpha|\) in magnitude at that pole. In particular \(K\) cannot share a root with \(G\). For \(m\ge j\), \(K/G\) is bounded with nonnegative constant term and positive value at infinity; it is strictly increasing between its poles. Its roots occur to the right of those of \(G\), with a possible final root at zero. The same assertion holds for smaller \(m\) whenever \(G\) has positive degree, since then its leading coefficient uses some term of positive \(J\)-degree. The endpoint \(K(0)=0\) occurs at \(q=0\) (also for \(m=0\)). 

## A dilation retains the log mesh

Let \(1<c<\exp h\). The roots of \(J(z)\) and \(J(cz)\) strictly alternate, with each dilated root to the right of its original root and before the next. Every nonzero real pencil between them therefore has real roots with at least \(m-1\) negative ones: pick one zero in each of the \(m-1\) intervals supplied by the same strict residue signs on consecutive poles. This includes the degree drop to \(m-1\). Such a member is a product of negative-root factors and at most one additional real linear factor, up to an overall scalar. Multiplying the negative factors into \(p\) produces (2). The last real linear factor takes an arbitrary real combination of two adjacent sections, with \(x f_{j-1}\) at the wrap. Their quotient has nonnegative imaginary part by (2), so the combination has all real roots unless identically zero. This follows also when the imaginary part vanishes at an interior point, since then the ratio is a real constant by the open mapping theorem. Consequently \(T_q(pJ)\) and \(T_q(pJ(cz))\) weakly interlace by the real-pencil criterion. One can alternatively use its elementary proof via the absence of nonreal preimages of the real line for their rational quotient. Both endpoint polynomials have the same degree and a positive leading term.

As \(J\) is dilated by \(e^t\), the derivative of \(G\) with respect to \(t\) is \(K\) at that parameter. A simple root solves \(d\alpha/dt=-K(\alpha)/G'(\alpha)\). Hence (1) shows its logarithmic modulus decreases with derivative between \(-j\) and \(-1\). In particular for adjacent positive moduli ordered \(x_1<x_2\), the inward motion and weak interlacing force \(x_2/c\ge x_1\) for every \(c<\exp h\). Passing to the endpoint gives the required mesh, irrespective of coincidences there.

For \(J_e\), group \((e)_{\underline{rk}}\) into \(r\) falling-factorial progressions with parameters \((e-v)/r,\ 0\le v<r\). One equals \(m=\lfloor e/r\rfloor\) and pairs with \(k!\) to give \(\binom mk\). Each remaining parameter is in \((m-1,m+1)\). Applying the first remaining multiplier to \((1+z)^m\) gives a reciprocal, dilated generalized Laguerre polynomial with parameter in \((-1,1)\); its log-coordinate Sturm equation gives mesh at least \(\pi/(m+1)\). The remaining diagonal multipliers preserve the mesh by applying their real-root preservation to the pencil of a polynomial and its positive dilation. This uses the same coefficient multipliers and the same Dirichlet interval bound as for a pure matching section. [Multiplier, mesh argument and differential equation](growing-tags.md)

Finally the roots are stable in the positive weights. In logarithmic coordinates a variation of all \(p_v\) has root speed at most \(C_j\max_v |d\log p_v|\). Indeed the contribution of a tail indicator \(c_v=\mathbf1_{v\ge k}\) in (3) has each normalized pole mass between zero and one. A variation of the logarithmic weights is a constant plus a sum of at most \(j-1\) such indicators, with coefficients bounded by twice its maximum. Taking the residue at the simple root proves this speed bound. It applies also to \(T_q(pzJ')\) after ignoring the mandatory factor \(x\) at \(q=0\), since \(J'\) itself has distinct negative roots.
