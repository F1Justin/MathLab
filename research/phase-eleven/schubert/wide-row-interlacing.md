# Schubert row interlacing after a common horizontal extension

**Theorem.** For each rank \(n\ge2\) there is an effectively computable integer \(Q(n)\) with the following uniform property. Start with any rank-\(n\) positive partition and any extension by one admissible positive part. Add the same integer \(q\ge Q(n)\) to every part of both partitions. The two resulting \(Z\)-polynomials have simple negative zeros and strictly interlace. This holds with arbitrary finite nonnegative weights on the original columns, consistently inherited by the common columns, and unit weights on the \(q\) added full-height columns. The conclusion includes Alexandersson's row-difference polynomial \(Q_{n+1}(t)=[Z_{n+1}(t)-(1+t)Z_n(t)]/t\), which strictly interlaces the old row. The bound depends only on the rank, with no restriction on the initial widths, corner counts or column weights.

For any fixed original weighted board of rank \(m\ge2\), its negative root closest to zero after this extension satisfies
\[
                        t_{
m near}(q)\sim -(m-1)!\,q^{-(m-1)}.       \tag{1}
\]
The single-row real-rootedness of wide boards is known, with a quantitative quadratic width bound. The comparison here concerns the actual two adjacent rows, including the order of their extreme roots. [Previous horizontal-extension theorem](../../priority-frontier/schubert/horizontal_extension.md) · [Alexandersson's question](https://www.symmetricfunctions.com/schubertMatroidZ.htm#adding-a-row-and-real-rootedness)

## The limiting curves and the size of their coefficients

In rank \(m\), use \(x=(1+t)/(1-t)\), \(y=(x^2-1)/4\) and let \(F_{m,q}\) be the weighted Motzkin–rook sum. Thus \(Z_m(t)=(1-t)^mF_{m,q}(x)\). Put \(h=m-1\), and let \(W_{m,q}\) be the total weight of placements occupying all \(h\) rows. The polynomial for a fixed placement with those rows is
\[
                         L_m(x)=y A_{m-2}(x),\qquad
                 A_i=P_i^{(1,1)}(x)/(i+1).
\]
Indeed the path must start with an up-step and finish with a down-step. Translating its interior down by one unit leaves an arbitrary length-\(m-2\) excursion. The full-row placements therefore contribute exactly \(W_{m,q} L_m\).

Place the added columns after all original columns in the order of rook selection. Group placements by a fixed admissible selection of \(t\) original columns. It can occupy the first \(t\) rows, since shifting any admissible row list down in index to \(1,\ldots,t\) respects the height bounds. Thus there are exactly \(\binom q{h-t}\) completions to a full placement with this selection. A placement missing \(d\ge1\) rows has at most \(\binom hd\binom q{h-t-d}\) completions, with zero for unavailable numbers of columns. Count by choosing the missing rows and the newly selected columns, since their ordered matching is forced. For \(q\ge h\), the ratio to the full count is at most \(\binom hd(h/(q-h+1))^d\). Original-column products are shared by both counts. Hence, summing over all original selections, the incomplete weight divided by \(W_{m,q}\) is at most
\[
                 E_m(q)=\left(1+\frac h{q-h+1}\right)^h-1.         \tag{3}
\]
This comparison also proves \(W_{m,q}\ge\binom qh\) by taking no original columns.

On \([-1,1]\) each Motzkin term \(x^{m-2p}y^p\) has absolute value at most one and derivative bounded in absolute value by \(m\). There are at most \(3^m\) paths. Equation (3) consequently bounds both the value error and the derivative error of \(F_{m,q}/W_{m,q}-L_m\) by \(m3^m E_m(q)\), uniformly over all starting boards and weights.

## Comparison of adjacent ranks

The interior zeros of \(L_n\) and \(L_{n+1}\) are the zeros of \(A_{n-2}\) and \(A_{n-1}\), respectively. They are simple and strictly alternate, with the newer row having the first and the last interior zero. Choose disjoint rational intervals around these zeros in this order, with strict sign changes at their endpoints. These can be found using the Jacobi recurrence and exact Sturm isolation. On common exterior neighborhoods of \(1\) and \(-1\), separate from the interior intervals, choose the first one so that \(L_m'\in[1/4,3/4]\) for \(m=n,n+1\), using \(L_m'(1)=1/2\). Let its inner endpoint be a rational \(x_0<1\) where both \(L_m(x_0)<0\); reflect for the other endpoint.

Choose \(q\) large enough that the two bounds \(m3^m E_m(q)\) are less than \(1/8\) and less than the minimum absolute value of the corresponding \(L_m\) at all nominated endpoints. These are finite rational comparisons and persist as \(q\) increases. The interior intervals then each contain a simple zero by sign and degree exhaustion. The two remaining intervals contain the extreme zeros by the signs at \(\pm1\), where \(F_{m,q}(\pm1)=(\pm1)^m\), and at the interior boundary \(\pm x_0\). On the right interval the derivative of \(F_{m,q}/W_{m,q}\) lies between \(1/8\) and \(1\). Thus its root \(r_{m,q}\) has
\[
                   \frac1{W_{m,q}}\le1-r_{m,q}\le\frac8{W_{m,q}}.   \tag{4}
\]

For adjacent ranks, every original column selection admissible in the old board is still admissible in the new board. For that same selection of size \(t\) the ratio of full completions is
\[
 \frac{\binom q{n-t}}{\binom q{n-1-t}}
 =\frac{q-n+t+1}{n-t}\ge\frac{q-n+1}{n}.
\]
Consistency of the weights yields \(W_{n+1,q}\ge W_{n,q}(q-n+1)/n\). Requiring \(q\ge9n\) makes this ratio strictly greater than eight. The rightmost new root is therefore strictly to the right of the rightmost old root by (4). Parity gives the reverse ordering on the left. Together with the disjoint interior intervals, this proves strict interlacing. Rank one to rank two is direct. The increasing change of variable preserves the interlacing on the negative axis. Evaluating the row difference at successive old roots gives alternating signs, since \(Q_{n+1}(t)=Z_{n+1}(t)/t\) there. The constant and leading coefficients of the two \(Z\)'s are one, so the row difference has degree at most \(n-1\), which completes the strict count.

Finally fix a weighted original rank-\(m\) board. In its full count, only the empty original selection contributes degree \(h\) in \(q\). Thus \(W_{m,q}\sim q^{m-1}/(m-1)!\), and the derivative on the shrinking right interval in (4) tends to \(1/2\) after normalization. The mean value theorem gives \(1-r_{m,q}\sim2/W_{m,q}\). Undoing the variable change gives (1).
