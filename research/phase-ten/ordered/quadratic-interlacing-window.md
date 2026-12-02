# Two simultaneous row shifts at small Gamma shape

For every \(0<\kappa\le10^{-4}\), the threshold-two Gamma rows have simple negative roots and the pairs \(R_{n,2}^{(\kappa)},R_{n+s,2}^{(\kappa)}\) strictly interlace for both \(s=1,2\) and every \(n\ge2\). Constant initial rows have the empty-root convention. The orientation on the negative mark axis is that of the positive roots of the corresponding Gegenbauer polynomials in increasing cosine. This gives a single interval of shapes for the complete two-shift window.

Use \(a=\eta=\kappa,\ c=\cos\theta\), the common coordinate \(x=-B/A^2\), and \(h=aA\) of the [explicit one-row interval](explicit-quadratic-shapes.md). For \(c>0\), \(0<h\le(5/2)a\) and \(h/c\le(9/2)a\), by the proven derivative bound on \(A\) and \(A(0)=0\). Write
\[
 G_m(c)=[z^m](1-2cz+z^2)^{-a},\quad
 Y_m(c)=A(c)^m P_m(x(c))=G_m(c)+\sum_{k=1}^m u_k(c)G_{m-k}(c).
                                                                    \tag{1}
\]
Here \(u_k=[z^k](H^{-a}-1)\) for the exact cofactor of that proof. On \(|z|\le1/h\) the same positive majorant gives
\[
 |H-1|\le(8/7)(25/24)^2\,\frac{1/3}{1-1/4}<3/5.
\]
Thus \(|u_k|\le2a h^k\). In fact \(u_1<-a h/4\) and \(u_2<0\). To check this, the \(j\)th cofactor coefficient \(v_j\), \(j=1,2\), equals \(B g_j h^j(1+\epsilon_j)\) with \(|\epsilon_j|\le(1-h/4)^{-2}-1<1/1000\). Also \(|B-1|<1/1000\) from the bound on \(T-1\) at \(h\le1/4000\). Hence \(h/4<v_1<0.34h\) and \(v_2>0.08h^2\). Now \(u_1=-a v_1\) and \(u_2/a=-v_2+(1+a)v_1^2/2<0\).

## Comparing five row values at one classical zero

Let \(c\) be a positive root of \(G_d,\ d\ge2\), and divide all the following absolute estimates by \(|G_{d-1}(c)|\). This is nonzero by orthogonality. The recurrence
\[
 (m+1)G_{m+1}=2(m+a)c G_m-(m+2a-1)G_{m-1}
\]
gives \(|G_{d-k}|/|G_{d-1}|\le8^{k-1}\) for \(1\le k<d\) and \(|G_0|/|G_{d-1}|\le3\cdot8^{d-2}/a\). Indeed the two multipliers in a backward step \(m\ge2\) are at most \(6,3\), and \(6+3/8<8\). The last step \(m=1\) costs at most \(2/a\) and \(1/a\) respectively for \(G_1,G_2\). For \(d=2\) the same last step uses \(G_2=0\).

At \(d\ge3\) the leading correction at the anchor is \(u_1G_{d-1}\). The contributions from \(2\le k<d\) and \(k=d\) together, relative to \(|u_1G_{d-1}|\), are at most
\[
        \frac{64h}{1-8h}+24(h/a)(8h)^{d-2}<1,
\]
since \(h\le1/4000,\ 8h\le1/500,\ h/a\le5/2\). For \(d=2\), \(u_1G_1+u_2<0\) at its positive root. Consequently at every such \(c\),
\[
             \operatorname{sgn}Y_d(c)=-\operatorname{sgn}G_{d-1}(c).
                                                                    \tag{2}
\]

For each of the four neighboring rows of nonnegative degree, the sign at this anchor is the unperturbed sign. Here are all required error and comparison bounds, in units of \(|G_{d-1}(c)|\). Set \(L=8h\le1/500\).

| Row \(m\) | Upper bound on \(\lvert Y_m-G_m\rvert/\lvert G_{d-1}\rvert\) | Lower bound on \(\lvert G_m\rvert/\lvert G_{d-1}\rvert\) |
| --- | --- | --- |
| \(d-1\) | \(2aL/(1-L)+6hL^{d-2}\) | \(1\) |
| \(d+1\) | \(2a h^2/(1-L)+6h^3 L^{d-2}\) | \(1/3\) |
| \(d-2,\ d\ge3\) | \(16aL/(1-L)+6L^{d-2}\) | \(c\) |
| \(d+2\) | \(2a h+2a h^3/(1-L)+6h^4 L^{d-2}\) | \(c/3\) |

The upper bounds sum the backward estimates through \(G_1\), then use the separate \(G_0\) estimate. In the upper-neighbor sums the summand containing \(G_d\) vanishes. For the lower bounds, \(G_{d+1}=-(d+2a-1)G_{d-1}/(d+1)\), whose multiplier has modulus between \(1/3\) and one. Also \((d-2+2a)G_{d-2}=2(d-1+a)cG_{d-1}\), and \((d+2)G_{d+2}=2(d+1+a)cG_{d+1}\). Each upper bound is strictly below its lower bound: in the third row use \(L/c\le36a\) and \(L^{d-2}/c\le36a\) for \(d\ge3\); in the fourth use \(h/c\le(9/2)a\). The case \(d=2,m=0\) is exact. Constants or odd rows at their forced zero \(c=0\) require no positive-anchor comparison.

## Interlacing of the actual marks

The zeros of \(G_d\) on \(0<c<1\) are simple. At any of them \((1-c^2)G'_d=(d+2a-1)G_{d-1}\), so (2) gives the sign opposite to the derivative. For consecutive degrees the classical positive roots strictly alternate by orthogonality for the positive Gegenbauer weight \((1-c^2)^{a-1/2}\). For degree difference two, separate even and odd polynomials and put \(y=c^2\); after removing the odd prefactor \(c\), the two parity families are orthogonal on \((0,1)\) for \(y^{-1/2}(1-y)^{a-1/2}\) and \(y^{1/2}(1-y)^{a-1/2}\) respectively. Their adjacent classical roots therefore also strictly alternate. Only positive cosines are used here.

For a selected pair of degrees, merge their ordered lists of positive classical roots. At an anchor \(\alpha\) belonging to row \(d\), \(Y_d\) has sign opposite to \(G'_d(\alpha)\). At the next anchor \(\beta\) of either list, the neighboring-row estimate gives \(\operatorname{sgn}Y_d(\beta)=\operatorname{sgn}G_d(\beta)=\operatorname{sgn}G'_d(\alpha)\). If the list ends at \(\alpha\), use \(\beta=1\), where \(Y_d(1)>0\) by the explicit common-interval proof. Thus each actual row has a root immediately to the right of each of its assigned classical anchors, in mutually disjoint intervals. The case of a sole positive-root list uses the already proved one-row theorem. The count equals the degree in \(x\); each of these roots is simple, and their aggregate order is the classical one. Finally \(x(c)\) increases strictly and the Gamma mark is \(2x/\kappa\), so the order is preserved on the negative mark axis.
