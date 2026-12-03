# Gamma rows at proportional cutoffs

**Theorem.** Given \(0<\delta\le1\) and \(0<K<\infty\), there is an \(N(\delta,K)\) such that for every \(n\ge N(\delta,K)\), every integer \(\max(2,\delta n)\le j\le n\), and every real \(0<\kappa\le K\), all \(\lfloor n/j\rfloor\) roots of \(R_{n,j}^{(\kappa)}\) are simple and negative. Further, for each such \(\delta\) there exists \(b_\delta>0\) such that the same conclusion holds at **every** order \(n\) and \(0<\kappa\le b_\delta\) in this range of cutoffs.

The order and cutoff may tend to infinity together, and the shape may depend on both. In particular the first assertion holds simultaneously on the whole shape interval \((0,1]\). The onset and the all-order shape bound here are existential. Schubr's Theorem 1.3 gives the proportional-cutoff result including the full finite interlacing window at the ordered point \(\kappa=1\). The result above extends the real-root conclusion to the Gamma family. The proof below also gives strict interlacing in the continuum limit. [Schubr, edition 1, §7](https://research.luminaryoddities.org/interlacing-windows-ordered-set-partitions-large-blocks/v/1/files/Ordered_Set_Partitions_Interlacing_Windows.pdf)

## A weighted interval of hard rods

For \(x>0\) and \(a\ge0\) set
\[
 E_a(x,s)=\sum_{0\le k<x}\frac{(x-k)^{a+k-1}}{k!}s^k,
 \qquad Y_a(x,s)=x^{1-a}E_a(x,s).
\]
The sum is over integers. We assign \(Y_a=1\) on \(0<x\le1\), including when \(a=0\). For \(x>1\) its degree is \(\lceil x\rceil-1\). The polynomial satisfies
\[
 \partial_x Y_a(x,s)=s w_a(x)Y_a(x-1,s),\qquad
 w_a(x)=\frac{(x+a-1)(x-1)^{a-1}}{x^a}>0.                 \tag{1}
\]
At integers the identity is needed only off the endpoints of the unit intervals. Indeed the coefficient of \(s^k/k!\) in \(x\partial_x E_a-(a-1)E_a\) is \(k(x+a-1)(x-k)^{a+k-2}\) for \(k\ge1\) and zero for \(k=0\). For \(a>0\), \(Y_a\) is continuous at all these endpoints and \(w_a\) is integrable down to 1. For \(a=0\), \(w_0=1\) for \(x>1\), and \(Y_0(1+,s)=1+s\). The polynomial is continuous at every integer \(x\ge2\), since the entering monomial vanishes there.

For \(a>0\), take a positive measure of possible rod right endpoints on \([1,\infty)\) with density \(w_a(u)\,du\). For \(a=0\), take the measure \(du+\delta_1\). In a finite interval \([1,x]\), count unordered configurations of endpoints with mutual distances at least one, using the product of their masses, with \(s\) per endpoint. The empty configuration has weight 1. For \(x>1\), this partition function is \(Y_a(x,s)\). Indeed, decomposing by the rightmost endpoint gives (1) with the stated initial values and right limit at 1. When \(a=0\) an endpoint at 1 gives the extra initial term \(s\). The convention at \(x=1\) has no effect on a density integral. Integration on successive unit intervals gives uniqueness. Equivalently, the coefficient of \(s^k\) is the mass of the ordered domain \(u_1<\cdots<u_k\le x,\ u_{i+1}-u_i\ge1\).

**Continuum interlacing.** For every \(a\ge0\) and \(x>1\), \(Y_a(x,\cdot)\) has simple negative roots. For \(1<y<x\le y+1\), the two polynomials strictly interlace, with the later rightmost root nearer to zero.

To prove this, first take a finite regular grid of spacing \(1/m\), with \(m\ge2\), and positive masses \(c_i\). Write \(P_i\) for configurations on the first \(i\) consecutive sites. Splitting by the final site gives
\[
 P_i=P_{i-1}+s c_iP_{i-m},\qquad P_i=1\quad(i\le0).
\]
Here \(\deg P_i=\lceil i/m\rceil\) for \(i>0\). We prove the directed strict interlacing for \(P_i,P_{i+h}\), \(1\le h\le m\), by induction on the later index. When \(i>0\), telescoping gives
\[
 \frac{P_{i+h}(r)}{P_i'(r)}
 =r\sum_{q=1}^{h}c_{i+q}\frac{P_{i+q-m}(r)}{P_i'(r)}<0
\]
at each simple root \(r\) of \(P_i\). In fact, every earlier ratio is positive by the induction hypothesis and the positive leading coefficients. A constant earlier row can occur only when \(P_i\) has degree one. The term with \(q=m\) is zero and the term with \(q=1\) is strict. The alternating signs, the value 1 at zero and the leading sign at minus infinity when the degree increases give all the required roots and intervals. The initial degree-one case follows directly from the recurrence. In particular an earlier row evaluated at the simple roots of a later row has positive ratio to the later derivative.

Use sites \(1+i/m\), \(i\ge1\), up to \(x\), assigning each its preceding cell's mass and putting the possible atom at 1 into the first cell. At each fixed \(x>1\), the coefficients converge to the continuum configuration weights. One can round each endpoint up to its next grid site (the atom goes to the first site). The ordered-domain indicators then converge almost everywhere. A collision at distance exactly one has zero product measure because each such pair has at least one nonatomic coordinate. Ties at the atom already violate the distance condition. A cutoff endpoint has zero mass when \(x>1\). Dominated convergence applies on a bounded box. Degrees are eventually \(\lceil x\rceil-1\), including integer \(x\). With \(x-y\le1\), the corresponding grid indices differ by at most \(m\). Passing to the limit thus gives real negative zeros and weak directed interlacing for every pair \(1<y<x\le y+1\). The constant coefficient is 1. The positive limiting leading coefficient keeps the roots bounded at each fixed length.

Suppose \(r\) is a repeated zero at a length \(x\). Necessarily \(x>2\) and \(r<0\). Weak interlacing places a zero of \(Y_a(v,\cdot)\) between two equal adjacent zeros at \(r\) for **every** \(x-1<v<x\). Thus \(Y_a(v,r)=0\) on an open interval. From (1), any open subinterval \(I\subset(1,\infty)\) on which this function vanishes gives vanishing on \(I-1\), away from integer endpoints. Choose a noninteger point of that interval and a smaller open neighborhood contained between consecutive integers. Repeatedly translating the neighborhood back by one yields an interval in \((0,1)\), where \(Y_a=1\). This proves simplicity and also proves that a fixed negative \(r\) cannot vanish on any open interval of lengths.

For strict interlacing at distinct lengths, let \(r\) be a zero at \(y>1\), and integrate (1) from \(y\) to \(x\le y+1\). For \(y<u<x\), the weak interlacing just proved implies \(Y_a(u-1,r)/\partial_sY_a(y,r)\ge0\). For \(u-1\le1\), the same inequality holds because then \(y<2\) and \(Y_a(y,\cdot)\) is linear. Equality of the values at \(x\) and \(y\) would force \(Y_a(u-1,r)=0\) on an open interval, since the density is positive and the function is continuous away from the isolated initialization endpoint. The preceding argument forbids this. The integral therefore gives a strict sign at every root.

## The Gamma coefficient limit

Write \(L_j(z)=\sum_{\ell\ge j}z^\ell/\ell!\), \(H_\kappa(z)=1-(e^z-1)/\kappa\) and \(U_j(z)=j!z^{-j}L_j(z)\), with \(U_j(0)=1\). With \((\kappa)_k\) the rising factorial, the marking EGF gives the exact identity
\[
 \frac{[v^k]R_{n,j}^{(\kappa)}(1+v)}{n!}
 =\frac{(\kappa)_k}{k!\kappa^k(j!)^k}
       [z^{n-jk}]U_j(z)^k H_\kappa(z)^{-(\kappa+k)}.                \tag{2}
\]
Indeed the EGF is \(\big(H_\kappa(z)-v L_j(z)/\kappa\big)^{-\kappa}\). Put
\[
 \rho=\log(1+\kappa),\quad h_\kappa(w)=\frac{H_\kappa(\rho w)}{1-w},\quad
 h=h_\kappa(1)=\frac{(1+\kappa)\rho}{\kappa},\quad
 C_{\kappa,j}=\frac{(1+\kappa)\rho\, j!}{j\rho^j}.
\]
For fixed \(K\), take \(j\to\infty\), \(n/j\to x>1\), and \(0<\kappa\le K\) with \(\kappa\to a\in[0,K]\). Then coefficientwise in \(s\),
\[
 \frac{R_{n,j}^{(\kappa)}(1+C_{\kappa,j}s)}
 {n!\rho^{-n}j^{\kappa-1}h^{-\kappa}/\Gamma(\kappa)}
 \ \longrightarrow\ E_a(x,s).                                           \tag{3}
\]
We include the transfer at shapes arbitrarily close to zero. For all \(0<\kappa\le K\) a fixed disk \(|w|<r_0\), \(r_0>1\), contains no zero of \(h_\kappa\). Indeed its possible zeros are \(1+2\pi i l/\rho\), \(l\ne0\). The value at 1 is removable, and \(h_\kappa\to1\) uniformly on compact disks as \(\kappa\to0\), by the power series of the exponential. Choose the logarithm with value zero at \(w=0\). With \(p=\kappa+k\) set
\[
 J(w)=U_j(\rho w)^k h_\kappa(w)^{-p}.
\]
For fixed \(k\), these functions are uniformly bounded on any fixed smaller disk, and \(U_j(\rho w)=1+O_K(j^{-1})\) there. For an \(r>1\) inside this disk, \(|[w^l]J|\le C r^{-l}\). At \(k=0\), the bound improves to \(C\kappa r^{-l}\) for \(l\ge1\), since \(J=h_\kappa^{-\kappa}\) and \(\log h_\kappa\) is uniformly bounded there.

For \(m\to\infty\) convolution with \((1-w)^{-p}\) gives, uniformly in these parameters,
\[
 \Gamma(p)[w^m]J(w)(1-w)^{-p}
  =m^{p-1}\big(J(1)+o(1)\big).                                      \tag{4}
\]
Here are details for the endpoint \(p\downarrow0\). For \(q\ge1\) the normalized binomial coefficient is \(d_q(p)=\Gamma(q+p)/\Gamma(q+1)\), and \(d_q(p)/q^{p-1}\to1\) uniformly for \(p\) in the bounded closed interval \([0,K+k]\), by the uniform Stirling ratio. In the sum of \([w^l]J\,d_{m-l}(p)/m^{p-1}\), every fixed-\(l\) factor following \([w^l]J\) tends to 1 uniformly. For \(l\le m/2\) these factors are uniformly bounded. For \(m/2<l<m\) polynomial growth in \(m\) is dominated by \(r^{-m/2}\). At \(l=m\) the factor before division is \(\Gamma(p)\). It is bounded when \(k\ge1\), and when \(k=0\) the preceding \(O(\kappa r^{-m})\) coefficient cancels the simple pole of \(\Gamma(\kappa)\). This proves (4). The same calculation for \(k\ge1\), also at \(m=0\), gives an upper bound \(C(1+m)^{p-1}\) for the absolute unscaled left-hand side of (4).

On applying (2), the normalized coefficient in (3), for \(m=n-jk\ge0\), is exactly
\[
 \frac{h^{p}}{k!j^{p-1}}\,\Gamma(p)[w^m]J(w)(1-w)^{-p}.
\]
For \(k<x\), \(m/j\to x-k>0\) and \(h^pJ(1)=U_j(\rho)^k\to1\). If \(x=M\ge2\) is an integer, the coefficient at \(k=M\) is zero when \(m<0\). When \(m\ge0\) its absolute value is bounded by \(C((1+m)/j)^{\kappa+M-1}\to0\), since \(m=o(j)\) and \(M-1\ge1\). All larger indices are eventually absent. This proves (3), including the boundary degree drop. For \(n/j\to1\) the rows are eventually linear, so a coefficient limit at \((x,a)=(1,0)\) is unnecessary.

## Back to the entire finite row

If the first assertion failed, a sequence of bad rows would have \(n\to\infty\). Pass to a subsequence with \(n/j\to x\in[1,1/\delta]\) and \(\kappa\to a\in[0,K]\). The linear case covers \(x=1\). At every other \(x\), (3) and the continuum theorem give precisely \(d=\lceil x\rceil-1\) simple negative limiting zeros. Take disjoint disks about them, symmetric about the real axis and excluding zero. Rouché's theorem gives exactly one zero counting multiplicity in each disk for all sufficiently late rows. Conjugation makes each zero real. If \(x\) is nonintegral, these are all roots. At an integer \(x=M\ge2\), the finite degree is either \(M-1=d\) or \(M=d+1\). In the second case conjugation forces the one remaining root to be real and simple as well. It leaves every bounded disk along this subsequence by (3) and the degree count. In the original \(t\) variable all these real roots are strictly negative, since the Gamma weights on partitions are positive, singletons give a positive constant term and \(R_{n,j}^{(\kappa)}(t)>0\) for \(t\ge0\). This contradicts the bad-row choice, proving the first assertion.

Apply the first assertion at \(K=1\). For each of the finitely many orders \(n<N(\delta,1)\) and allowed cutoffs \(j\), the circle limit at shape zero gives a positive shape interval of simple negative zeros. Taking the minimum of their endpoints and 1 proves the all-order small-shape assertion. [Finite-order circle theorem and explicit bounds](strong-mixing.md)

This leaves the fixed-cutoff classification for general Gamma shapes, including an all-order theorem at \(j=2\) throughout \(0<\kappa\le1\), and the regime \(j\to\infty\) with \(j/n\to0\). The argument for whole finite rows does not yet locate the finite onset or prove the full discrete window through shift \(j\) for nonordered shapes.
