# Reduction to the outermost sixteen nodes below rank 51,200

**Theorem.** The weighted single-column theorem holds at every height in every rank \(n\ge51{,}200\). At any smaller rank, the node-sign condition is established whenever \(r\le19/20\) or \(n\sqrt{1-r^2}\ge50\). There are at most sixteen positive Jacobi nodes outside these two regions; the [largest node](extreme-node.md) has its own all-height proof.

The [central theorem](central-all-ranks.md) treats \(0<r\le1/2\). We can assume \(n\ge257, H\ge129, H>n/8\) by the inherited rank, height and short-prefix results. Put \(u=\sqrt{1-r^2}\), \(\nu=nu\), \(h=H/n\). We use the orthonormal recurrence, weights \(\gamma_l\), states \(w_l,w_l^0\), and differences \(E_l=X_l-U_{l-1}\) from the central theorem. The bounds on \(e_k,b_k,\gamma_l\) are independent of \(r\).

## Free sums away from the origin

On \(r\ge1/2\) the integral representation gives the following bounds for each height. Write \(S\) for any grouped forward correction with free values \(V_j=U_{j-1}\), and \(S^R\) for a reflected free partial sum \(\sum_{l=1}^D A_l W_l^0/r\). For the single groups 1 and 12, and the combined group 2 respectively, they give
\[
\begin{array}{c|cc}
 &1,12&2\\\hline
 S&[-B,B+5/4]&[1-2B-C,\ 9/4+2B+C]\\
 S^R&[1-B-u^2/2,\ 9/4+B]&[3-2B-C-u^2/2,\ 25/4+2B+C]
\end{array}\qquad B=2/(ru),\quad C=2/u.                                 \tag{1}
\]
Indeed, with the beta variables of [the free limit, §2](large-rank-theorem.md), \(z=e^{2i\theta}\), \(w=1-t+tz\), we have \(\mathbb E(1/t)=4\). The exact sum for \(C_1^*\) gives \(|C_1^*|\le B\), since the constant in the numerator is real. The shifted sum \(J=\sum_{j=2}^H D_{j-1,1}U_{j-1}\) equals
\[
 (2u)^{-1}\operatorname{Im}\big(e^{i\theta}\mathbb E[(2t-1)(w^{H-1}-1)/t]\big).
\]
The constant term gives 1, since \(\mathbb E[(2t-1)/t]=-2\). Thus \(|J-1|\le C\). The grouped corrections are \(C_1^*,\ C_1^*-yD^*,\ 2C_1^*+J-yD^*\) with \(0\le-yD^*\le5/4\).

For the reflected sums use \(U_{l-1}-rU_l=-\cos((l+1)\theta)\). The complex sum through \(D\), starting at \(l=0\), equals \(\sum e^{il\theta}A_l=(4-\mathbb E[w^{D+1}/t])/(1-z)\), and \(1/(1-z)=i e^{-i\theta}/(2u)\). Therefore \(-\sum_{l=1}^D A_l\cos((l+1)\theta)/r=1+O(B)\) and \(-\sum_{l=1}^D A_l\cos((l+2)\theta)=2+\cos(2\theta)+O(C)\), with constants one. The combined free parenthesis is \(-2\cos((l+1)\theta)-r\cos((l+2)\theta)-yU_{l+1}\). The \(-y U_{l+1}\) correction after summation and division by \(r\) is \(-y(D^*(D+2)-2)\in[-u^2/2,5/4]\). This proves (1).

For \(H\le n/2\) the true forward main sum is obtained by weighting these free summands by \(\gamma_j\). A prefix range \([L,U]\) containing zero gives a lower bound \(\gamma_H L-(\gamma_H-1)U\) by Abel summation. When \(H>n/2\), start at the exact full quotient and delete \(D=n-1-H\) rows as in the central theorem. The corresponding reflected weighted free sum is at most \(\gamma_D U-(\gamma_D-1)L\). The full correction to the constant drift is positive on \(1/2\le r\le19/20\) from its three explicit formulas in [the central proof](central-all-ranks.md), using \(nu^2\ge257(39/400)\). At larger \(r\), it is bounded below by \(-12/(nu^2)\) for groups 1 and 12, and \(-37/(nu^2)\) for group 2.

## Interior positive nodes at every rank

For \(1/2\le r\le 0.8\) we have \(u\ge0.6, ru>0.433\). For \(0.8\le r\le19/20\), \(u>0.312, ru>0.296\). Formula (1) and \(\gamma<2.83\) show that the losses in the forward main sum and the reflected main sum are bounded as follows. Each entry is an upper bound for both orientations.

| Spectral interval | Groups 1 and 12 | Group 2 |
|---|---:|---:|
| \([1/2,0.8]\) | 27 | 73 |
| \([0.8,19/20]\) | 37 | 107 |

For example on the second interval the reflected combined range is contained in \([-17.2,26.2]\), giving \(2.83(26.2)+1.83(17.2)<107\). The smallest available drifts on the two intervals are respectively greater than 79 and 104 for groups 1 and 12, and greater than 143 and 267 for group 2 (use \(2<\alpha<2.012\)).

In the orthonormal state, \(\|C_l\|\le 7/n^3+3.2r/(n^2u)\) from the central recurrence. Telescoping therefore gives \(|E_i|\le c i/(n^2u)\) through \(i\le n/2+2\), with \(c=4.5\) on the first interval and \(c=10.3\) on the second. Indeed the corresponding pre-telescoping coefficients are at most \(4.3,9.8\), and the full product has norm at most \(\exp[c_0(n/2+2)/n^2]\) for each such \(c_0\). Each grouped forward mask has absolute value at most \(1.54u\), since \(|D_{j,1}|\le3u/7\) and \(D_{j,2}=D_{j,1}+rD_{j-1,1}-yA_{j-2}\). With \(\gamma_i<3\), the summed forward error is below 13 on both intervals, using \(\sum_{i\le n/2}(i+2)<0.13n^2\).

In the reflected orientation split the error into \(\sum c_i\gamma_{l+i}E_{l+i}\) and \(\sum c_i(\gamma_{l+i}-\gamma_l)U_{l+i-1}\), with the three coefficient choices defining \(W_l\) in the central proof. After multiplication by \(A_l/r\) and summation, the first error is at most \(0.13(3)c\sum|c_i|/(ru)\). Here \(\sum|c_i|\le4\) for the grouped mask. For the singles it is at most 2 on the first interval and 2.04 on the second: in fact \(1+r+u^2/4\le1.99\) there on the first and \(\le2.04\) on the second. The second error is at most
\[
 \frac{17}{nu^2}\left(9+\frac{18|b|}{r}\right)
\]
for the grouped mask, by \(\sum |A_l|<17/u\) and \(\gamma_{l+i}-\gamma_l\le9i/n\). For the singles use \(|y|\) in place of \(|b|\). Since \(|b|\le r^2\) on these intervals, both reflected errors together are below 22 and 74 for group 2 on the first and second intervals, respectively. For the singles they are below 22 and 36, respectively, using \(u^2/r\le0.36/0.8\) in the second interval. Every main loss plus its error is strictly smaller than its drift.

## All remaining nodes with \(\nu\ge50\)

Suppose \(r\ge19/20,\nu\ge50\), so \(u<0.313\). Here \(\|C_l\|\le3.3/(n^2u)\), every relevant product has norm below \(1.04\), and \(\|w_l-w_l^0\|\le3.5l/(n^2u)\) by telescoping. In the forward orientation (1) gives \(|S|\le2.5/u\) for groups 1 and 12 and \(|S|\le7/u\) for group 2. For \(1/8\le h\le1/2\), \(2\gamma_H-1\le 2(1-h)^{-3/2}-1\le12h\) by convexity and the two endpoints. Consequently the main losses divided by \(H\) are bounded by \(30/\nu\) and \(84/\nu\). The forward mask bounds now improve to \(0.51u\) for the singles and \(1.54u\) for the combined group. Using \(|E_j|\le3.5j/(n^2u^2)\), the forward errors divided by \(H\) are at most \(1.5/\nu,4.4/\nu\), respectively, since \(H+1\le0.504n\). The drifts divided by \(H\) exceed 0.93 and 2.70, respectively, for \(H\ge129\).

In the reflected orientation (1) gives \(|S^R|\le2.82/u\) for the singles and \(|S^R|\le8.2/u\) for the grouped mask. The Abel multipliers satisfy \(2\gamma_D-1<4.66\). To estimate the true-state errors without a second inverse power of \(u\), put \(M_l=X_l-rX_{l+1}\). In terms of the state it equals \(u(w_l)_2-r(w_l)_1-r(C_l w_l)_1\). Hence
\[
 |M_l+\cos((l+1)\theta)|\le3.5(l+1)/(n^2u),\qquad
 |uE_l|\le3.5l/(n^2u).
\]
The grouped parenthesis in the \(X\) variables is \(2M_l+rM_{l+1}-yX_{l+2}\). The two singles use \(M_l\) and \(M_l-yX_{l+2}\). Their errors from the free parentheses are bounded by \(11(l+2)/(n^2u)\) and \(3.8(l+2)/(n^2u)\), respectively. Multiply by \(\gamma_l A_l/r\) and sum: the grouped cost is below \(4.6/u\) and the single costs below \(1.6/u\). The shift in amplitudes contributes \(\sum c_i(\gamma_{l+i}-\gamma_l)X_{l+i}\). Since \(|X_{l+i}|\le1.04/u\) and \(D<n/2\), its total cost after multiplication by \(A_l/r\) is at most \(1.04(9r+18|b|)/(2ru)<14.8/u\) for the grouped mask and \(1.04(9r+18|y|)/(2ru)<5.0/u\) for the singles. Include the possible negative part of the full correction bounded after (1). The total single loss is at most
\[
 [4.66(2.82)+1.6+5.0+12/50]/u<20/u,
\]
and the grouped loss is at most \([4.66(8.2)+4.6+14.8+37/50]/u<59/u\). As \(H>n/2\) these are below \(0.8H\) and \(2.36H\), respectively. This finishes the high-frequency range at every rank.

## Quantitative conclusion

In the remaining region \(\theta\le u/r< (1000/19)/n\), and \(c\le(n+3/2)\theta<53\) for \(n\ge257\), where \(c\) is the same-index Bessel zero. By the spacing bound \(c_i>i\pi\) there are at most sixteen such positive nodes. For \(n\ge51{,}200\), the [same-index transfer, (1)–(7)](sturm-transfer.md) applies with \(c<53\). Its numerical inputs are \(n\theta>3\), \(\theta<0.002\), \(c^{3/2}/n<0.12\), and \(1.5/n<0.001\), which all hold here. In particular \(120\theta<120(1000/19)/51200<1/8\). The certified Bessel prefix bound is strict at \(1/8\), proving all height-group signs. The alternating sign count and profile extension are as in the single-column theorem. For the unresolved finite ranks only positive nodes of indices 2 through 16 can still require a sign proof.
