# Uniform convolution bounds at finite central Jacobi nodes

Let \(A_j=P_j^{(1,1)}/(j+1)\), \(A_n(r)=0\), \(0<r=\cos\theta\le1/2\), \(u=\sin\theta\), and \(V_i=A_{n-i}(r)/A_{n-1}(r)\). For every two heights \(3\le H\le K<n\), the absolute value of the actual mixed three-piece term
\[
 \sum_{s<j\le H,\ j<k\le K} F_{j,S} A_{k-j}V_k/r
 \tag{1}
\]
is below **1,500** for the empty mask and below **5,000** for each decorated group at every \(n\ge257\). The combined group sums the original masks \(\{1\},\{2\}\), each with its own lower endpoint \(s=\max S\). More generally the corresponding cut convolution for any fixed number of long columns is uniformly bounded at all central positive nodes, independently of rank and heights.

## A bound for sums on lattice intervals

Write \(z=e^{i\theta}\), \(p_j=z^j A_j(r)\), \(P=3.8,\ L=1.4\). The [semicircle and central energy identities](free-frequency-cutoff.md) give, on the entire angular interval,
\[
 \sum_{j\ge1}|p_j|<P,\quad (j+1)|p_j|\le L,\quad
 p_j'=\beta j(p_{j-1}-p_j),\qquad |\beta|=1/u .
\]
Let \(\Omega\subset\mathbb Z_{>0}^{m}\) be any finite set whose intersections with lines parallel to each coordinate axis are integer intervals or empty. For \(T_\Omega=\sum_{\mathbf h\in\Omega}\prod_{i=1}^m p_{h_i}\),
\[
 |T_\Omega|\le P^m,\qquad |T_\Omega'|\le m(P^m+2L P^{m-1})/u. \tag{2}
\]
Indeed for any nonempty interval \([b,e]\),
\[
 \sum_{h=b}^{e} h(p_{h-1}-p_h)=\sum_{h=b}^{e}p_h+b p_{b-1}-(e+1)p_e.
\]
The last two terms each cost at most \(L\). Sum the other \(m-1\) factors absolutely, then sum over the differentiated coordinate. At \(m=2\) (2) gives \(|T_\Omega'|<58\).

At the central angle \(\pi/2\) every \(p_h\) is real, by parity of \(A_h\). In a shifted mask term \(t_v(r)z^v T_\Omega\), the coefficients \(t_v\) are real with parity \(v\). Its imaginary part vanishes at that angle, also for odd \(v\) since \(t_v(0)=0\). Integration to \(\theta\) and division by \(ru\) therefore cost at most \(\arcsin(r)/(ru)\le2\pi/(3\sqrt3)<1.21\) times the angular derivative bound. Over the original shifts in any group \(\sum |t_v|\le2.75\), \(\sum|(t_v z^v)'|\le2.75\), as in the [free convolution estimate](free-frequency-cutoff.md). These bounds apply with different sets \(\Omega\) for different shifts, since they bound the separate scalar functions. Thus on each such region the normalized free convolution costs less than \(71\) for the empty group and \(242\) for any decorated group.

## The longest of the excursion pieces

For each shift \(v\le s\le2\) in \(F_{j,S}=\sum_v t_v A_{j-v}\), the three lengths \(j-v,k-j,n-k\) are positive and sum to \(n-v\). Assign each pair to the first length, in this fixed order, at least \(\lceil(n-v)/3\rceil\). Normalizing that factor by \(A_{n-1}\) leaves two positive forward lengths \(a,b\) and gives reverse index \(d=a+b+v\le 2n/3+2\). Each assigned region is an intersection of integer half-spaces in \(a,b\). The substitution of \(n-v-a-b\) for the chosen length is affine, and prior lengths below the threshold impose integer upper bounds. The physical inequalities on \(j,k\) are included in these half-spaces. In particular (2) applies, also after imposing any further lower or upper bound on \(d\).

Write \(V_d=\gamma_d(U_{d-1}+E_d)\) with the [orthonormal reverse recurrence](../../phase-nine/schubert/central-all-ranks.md), \(\gamma_d=d_{n-1}/d_{n-d}\) in that paper's notation. On \(d\le 2n/3+2\) and \(n\ge257\),
\[
 1\le\gamma_d<5.4,\qquad |E_d|\le5d/n^2 .                         \tag{3}
\]
For the first bound use \(\gamma_d\le[n/(n-d+1)]^{3/2}\). At every used transition \(k\ge n/3-2\). Put \(q_k=3/[(2k+1)(2k+3)]\). Directly \(q_k<7/n^2\). The reverse coefficients satisfy \(e_k=2(1-q_k)^{-1/2}-2<7.1/n^2\) and \(0<b_k\le(q_k-q_{k+1})/[2(1-q_k)]<22/n^3\). The error in one rotated state step has operator norm at most \(b_k+e_k r/u<4.2/n^2\). Telescoping the product gives a state error at most \(4.2d\exp(4.2d/n^2)/n^2\). Its second component divided by \(u\) gives (3).

For the free part \(\sin(d\theta)/u\), multiplying the two forward factors by \(z^a,z^b\) leaves the explicit phase \(z^v\). The increase of \(\gamma_d\) costs only a factor of \(5.4\). Expand it as \(\gamma_1+\sum_{h=2}^d(\gamma_h-\gamma_{h-1})\). Each added term sums over the same lattice set intersected with \(d\ge h\), so (2) and its imaginary-part bound still apply.

At every actual positive node \(1/r\le n+3/2\). Indeed the normal-form potential is bounded above by \(M^2=(n+3/2)^2\). From \(\pi/2\) the even-degree solution has Neumann data and the odd-degree one has Dirichlet data. The first possible positive-node distance from the center is at least \(\pi/(2M)\) in either case, by the phase equation \(\phi'=M-(3/(4M\sin^2\theta))\sin^2\phi\). Hence \(r=\sin(\pi/2-\theta)\ge1/M\). Consequently \(|\gamma_d E_d|/r<28d/n\). The central bound \(|A_j|<2.16j^{-3/2}\) gives \(\sum_{j\le n}j|A_j|<4.32\sqrt n\). The summed error on one region and one shift of unit coefficient is at most
\[
 \frac{28}{n}\sum_{a,b\le n}(a+b+2)|A_a A_b|
   <28(33/\sqrt n+29/n)<62 .
\]
There are three regions. Thus (1) costs less than \(3(5.4\cdot71+62)<1500\) or \(3(5.4\cdot242+2.75\cdot62)<5000\), respectively.

For \(m\) cuts the sum of the \(m+1\) positive pieces is again \(n-v\). Choose the first piece at least \(\lceil(n-v)/(m+1)\rceil\), and eliminate it. The original cuts are partial sums of the pieces plus a fixed offset. Their constraints, and all threshold conditions, remain affine inequalities in the other \(m\) integer coordinates. On this set \(d\le mn/(m+1)+2\), so the same recurrence gives \(\gamma_d=O_m(1)\), \(|E_d|=O_m(d/n^2)\) once \(n\) exceeds a constant depending on \(m\). Equation (2) bounds the free part and the summed absolute error is \(O_m(n^{-1/2})\) by summing one first moment and \(m-1\) absolute masses. The finitely many lower ranks change only the constant. This proves the asserted fixed-\(m\) bound for the convolution where all chosen cuts are imposed. When fewer cuts are imposed, summing over any omitted marked rows introduces additional multiplicities in the full inclusion–exclusion polynomial.
