# An explicit quadratic interval of cancellation strengths

Put \(A=P_{m+3,4}\), \(B=P_{m,4}\), \(C=P_{m-3,4}\). For every \(m\ge2003\) and every real
\[
                            0<d\le\frac{m^2}{50000},
\]
all roots of \(B-d(1-t)C\) are simple and negative and satisfy \(A(t)C(t)<0\). Thus the first positive-strength contact with \(A\) lies strictly above \(m^2/50000\), whenever there is a contact. The [asymptotic threshold](../../phase-nine/elementary/first-contact.md) is \((m+3)^2/4\) to leading order. The exponent in this explicit all-rank bound is optimal. The coefficient \(1/50000\) comes from the uniform fold estimates.

## A four-step backward identity at a true ordinary root

Take \(N=m+3\) as base for this lemma, \(u=1/N,\ t=-x\). On the ordinary small-radius contour \(250/N\le R\le1/10\), put \(z=Re^{iq}\), \(\tau=x/N\), \(h=zS'\), \(H=zT'\), with \(S=z+z^2/2+z^3/6,\ T=e^z-1-S\), and \(t_0=\tau R^4/24\). The [small-radius certificate](../../priority-frontier/partitions/effective_bulk.md) gives \(0.21<t_0<0.29\). Write \({\cal J}[V]\) for the normalized real coefficient integral with angular multiplier \(V(v)\), with the positive saddle normalization of that certificate. Set \(X_{-k}={\cal J}[e^{ikv}]\), proportional by a positive factor to \(P_{N-k,4}(t)\).

Integration of the derivative of \(e^{S-xT-iNv}e^{2iv}\) over the full coefficient circle gives exactly
\[
  4t_0 X_{-6}=-(1-2u)X_{-2}
       +{\cal J}\big[e^{2iv}\{uh(Re^{iv})-\tau H_{\ge5}(Re^{iv})\}\big],
                                                                    \tag{1}
\]
where \(H_{\ge5}(z)=H(z)-z^4/6\). We bound the correction in peak units.

First the normalized total variation on the upper semicircle satisfies
\[
             \|{\cal J}\|_{\rm TV}\le\sqrt{|\mathcal C|/\Re\mathcal C}+1/2,
             \qquad \mathcal C=uD h(z)-\tau D H(z),\quad
                         D=z\,d/dz.                                  \tag{2}
\]
Indeed, the inherited scalar error \(<1/2\) is the sum of *absolute* bounds on the local difference from the complex Gaussian, the discarded Gaussian extension and the remaining true arcs, including the secondary saddle. On the local arc, use the absolute value of that Gaussian plus the same absolute difference. Its full-line integral in these normalized units is \(\sqrt{|\mathcal C|/\Re\mathcal C}\). The discarded Gaussian extension can be dropped on the resulting upper bound. This proves (2) for the underlying complex measure and hence for its normalized real integrals.

The saddle equation is \(uh-\tau H=1\), so
\[
       \mathcal C-4=u(Dh-4h)-\tau(DH-4H).
\]
Here \(|u(Dh-4h)|\le uR(3+2R+R^2/2)<0.002R\). Termwise summation gives
\[
 |\tau(DH-4H)|\le t_0 R \sum_{j\ge0}(j+1)(R/5)^j<0.303R,\qquad
 |\tau H_{\ge5}|\le t_0 R/(1-R/5).
\]
In these estimates \(24/(j+4)!\le5^{-j}\). Thus \(|\mathcal C-4|<0.04\), implying \(\|{\cal J}\|_{\rm TV}<1.6\). Since \(|uh|\le uR(1+R+R^2/2)<0.001R\), the remainder in (1) is less than \(1.6(0.3)R\le0.048\).

At any \(A\)-root in this interval, the scalar Gaussian estimate gives \(|\sin G|>\sqrt3/2\). The backward normalized centered multipliers of orders 2 and 3 have error \(<4/5\). They follow from the [four-gap tests](../../priority-frontier/partitions/interlacing_four.md) by taking the conjugate angular multiplier: the absolute local derivative and global bounds are the same and its saddle imaginary part changes sign. Accordingly \(X_{-2},X_{-3}\) have the same strict sign, and
\[
                    |X_{-2}|>\sin(2q)(\sqrt3/2-4/5)>0.065.
\]
For the last inequality, set \(H_1=6H(z)/z^4=3\int_0^1(1-v)^2e^{vz}\,dv\). Then \(|H_1-1|\le e^{0.1}R/4<0.28R\) and \(|uh|<0.001R\). The first saddle has \(4q=\pi-\arg H_1+\arg(1-uh)\), so \(|4q-\pi|<0.57R\) and \(\sin(2q)>0.99\). Since \(N\ge2000\), \((1-2/N)0.065>0.048\). Formula (1) therefore gives
\[
                  \frac{C(t)}{B(t)}<0
        \quad \text{at every such zero of }A.                          \tag{3}
\]
This excludes a contact at **any** positive strength on this small-radius interval.

## Covering each possible first contact

Use the [outer order, inner margins and branch motion](effective-all-ranks.md) with \(m\) as base. In the outer coordinate \(X_m\le10.5\), the fixed root ordering excludes contacts for every positive strength. Consider the remaining part of the \(B\)-middle contour \(250/m\le R_B\le13\).

If \(R_B<1/20\), then \(m>5000\) and \(R_A=1/10\) is available on the \(A\)-contour. At the same physical \(x\), use \(x=24N t_0/R_A^4\) on \(A\) and its counterpart on \(B\). The lower bound for \(x\) at \(R_B\le1/20\) exceeds the upper bound at \(R_A=1/10\), since \(16(0.21)m>(0.29)(m+3)\). Thus \(t\) is to the left of this \(A\)-cut. If \(t\) is before the \(A\)-contour starts, \(X_A<9.3\) by the inherited outer comparison, hence \(X_m<1.003(9.3)<10.5\). Otherwise \(250/N\le R_A\le1/10\), and (3) applies to any \(A\)-zero there.

For \(1/20\le R_B\le1/4\) we have
\[
             (1+x)R_B^3\le(1/4)^3+24(0.29)20m<140m .
\]
On \(1/4\le R_B\le13\) the [radius bound](effective-middle.md) gives
\[
         (1+x)R_B^3<13^3+48(4m+1+13+13^2/2)<196m .
\]
Hence the coefficient \(\lambda=d(1+x)R_B^3/(m)_3\) is less than \(200d/m^2\le1/250\). The pointwise middle pencil proof requires only \(\lambda<1/100\), so \(AC<0\) at every pencil root in this whole range.

On the inner contour \(\lambda<13d/m^2\le13/50000\). At each \(A\)-root the absolute normalized ratio is less than \(3600\), with \(3600(13/50000)<1\). At the terminal cut the base scalar exceeds \(7/300\) and the absolute backward insertion is less than \(89\), with \(89(13/50000)<7/300\). These inequalities exclude every inner contact and keep the rightmost moving root strictly before the negative terminal cut. Every branch starts with \(AC<0\), including the extra branch from \(-\infty\) when the ordinary degrees coincide. Its simplicity, strict monotonicity, and exclusion of \(C\)-poles give persistence up to the asserted strength.

## Three actual label transfers and the first three-block boundary

In the [two-label recurrence](../../phase-six/partitions/elementary.md) write \(n=m+3\). After cancelling a tag from \(p\) eligible labels set \(c=\binom{p-1}{3}\), \(d=\binom{p-4}{3}\), \(s=1-t\). The updated pair is \(U^*=M_{n,p-1}\), \(F=M_{n-3,p-4}\). For **every \(7\le p\le9\)** one has
\[
            U^*=A-csB+\tfrac12 cd s^2 C,\qquad F=B-dsC.               \tag{4}
\]
Indeed, the two updated rows have \(p-1\le8\) and \(p-4\le5\) eligible labels. They contain at most two and one disjoint all-eligible triples, respectively. Expansion in the chosen triples gives (4) including \(p=9\), where the row *before* cancellation can already have three. More generally the same two-block formula holds at the endpoint \(p=3r\) for tagged blocks of size \(r\): the updated numbers of eligible labels are \(3r-1,2r-1\).

On a zero of \(F\), \(U^*C=AC-\frac{c}{2d}B^2\). The three ratios \(c/(2d)\) are \(10,35/8,14/5\), and the corresponding strengths are \(1,4,10\). All three strengths are allowed for \(n\ge2006\). At those roots,
\[
                U^*(t)C(t)<0,\qquad F'(t)/C(t)=(B/C)'(t)+d>0 .
\]
The derivative inequality also follows from \(H'>0\) at a positive level, since \(F=(1-t)C(H-d)\) there. As \(\deg U^*=\deg F+1\), the signs at the ordered simple roots of \(F\), the positive constant term and the leading sign of \(U^*\) place exactly one \(U^*\)-root in each intervening gap and one on each outside interval up to zero. This proves the strict directed interlacing of each of the three actual updated pairs.

At the new endpoint \(n=p=9\), the stronger comparison \(AC<0\) already fails while the actual label-transfer comparison holds. Here \(A=12644+8062t+441t^2,\ B=166+37t,\ C=5\). The coefficients can be obtained directly: the \(441\) partitions with two blocks of size at least four comprise \(315\) of type \(4+4+1\) and \(126\) of type \(5+4\); the total number of marked choices of one large block is \(8944\). At the root \(t=-4/3\) of \(F=B-10(1-t)C\),
\[
       AC=40180/3>0,\qquad (14/5)B^2-AC=222460/9>0.
\]
This supplies an exact reachable finite boundary case for the distinction between the uniform sign and the required sampled inequality.

The strength-four endpoint in the first two \(p=8\) rows can be checked exactly. In row eight \(A=2780+1325t+35t^2,\ B=46+6t,\ C=2\). Its unique pencil root at \(d=4\) is \(-19/7\) and \(A(-19/7)=-27370/49\). In row nine that root is \(-146/57\) in \((-3,-2)\). The above quadratic \(A\) is convex and has values \(-7573,-1716\) at these endpoints. In both rows \(A\) has two simple negative roots and \(C\) is positive constant. The increasing pencil branch begins and ends strictly between the two \(A\)-roots, giving \(AC<0\) for the entire interval \(0<d\le4\). Together with the \(n=p=9\) calculation this accounts for the exceptional low rows when finite separators are replayed at the larger common strength ten starting from row ten.
