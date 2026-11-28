# An arcsine law for Schubert boards of bounded rook number

Let \(B\) be the Ferrers board of a positive Schubert shape of rank \(n\), with the [Motzkin–rook formula of Alexandersson](https://www.symmetricfunctions.com/schubertMatroidZ.htm). A placement uses strictly increasing row indices and strictly decreasing column indices. Write \(r(B)\) for the largest size of such a placement. Each column can carry an arbitrary nonnegative multiplicative weight. The empty placement has weight one. The ordinary \(Z\)-polynomial uses unit weights.

**Theorem.** For every fixed \(D\), uniformly over all boards with \(r(B)\le D\) and all choices of column weights, \(n-o_D(n)\) zeros of \(Z\) are simple and strictly negative. For every fixed \(0\le a<b\le\pi\), the number of simple negative zeros \(t\) with
\[
 a<2\arctan\sqrt{-t}<b
\]
is \(n(b-a)/\pi+o_D(n)\), uniformly over the same class. Thus \(x=(1+t)/(1-t)\) has the arcsine limiting distribution. Equivalently the limiting density of \(-t>0\) is \(1/[\pi\sqrt{-t}(1-t)]\) with respect to \(d(-t)\). In particular all boards of bounded width are covered, with completely arbitrary column heights. Both dimensions of a board of bounded rook number can grow.

There is a quantitative version for tall columns. If every column has height at least \(h_0\ge1\) and \(r(B)\le D\), the number of zeros other than simple negative ones, counted with multiplicity, is at most \(C_D(1+n/h_0)\). In particular at most \(O_{D,\delta}(1)\) exceptions occur if every height is at least \(\delta n\). Empty boards have all \(n\) simple negative zeros. The proof allows any nonnegative weight for each selected *set of columns*, kept constant over all permitted choices of its rows.

## Averaging over the rows of long columns

Use \(A_m=P_m^{(1,1)}/(m+1)\), \(x=\cos\phi\), \(u=\sin\phi\), and \(L_m=(1+mu)^{-3/2}\). The transformed polynomial \(F_n=Z(t)/(1-t)^n\) is a positive weighted sum of specified path polynomials \(F_{n,J}\). For a fixed set \(J\) of occupied times, deleting paths which visit zero at a specified time gives
\[
 F_{n,J}=\sum_{I\subseteq J}(-1)^{|I|}\prod_{\ell=0}^{|I|} A_{i_{\ell+1}-i_\ell},\quad
 0=i_0<i_1<\cdots<i_{|I|}<i_{|I|+1}=n .
\]
For a selected set with heights \(p_1\le\cdots\le p_s\), sum this expression over the strictly increasing \(j_i\le p_i\). Let \(N_{\bf p}\) denote the number of such choices. Each has equal weight within this group.

If all \(p_i\ge h_0\ge 2D\) and \(1\le s\le D\), then
\[
 (2s)^{-s}\prod_{i=1}^s p_i\le N_{\bf p}\le \prod_{i=1}^s p_i .
\]
For the lower bound, choose \(j_i\) in \(((i-1)p_i/s,\,ip_i/s]\). These ordered intervals contain at least \(p_i/(2s)\) integers each. In a uniform choice of rows it follows that the probability of any specified integer value for \(j_i-c\), \(c-j_i\), or \(j_i-j_k\) for \(i\ne k\), is at most \(C_D/h_0\). Indeed fixing all variables except \(j_i\) leaves at most one choice of \(j_i\). These bounds increase by at most a factor two upon conditioning \(j_1>m\) for any fixed \(0\le m\le H\), when \(h_0\) is sufficiently large in terms of \(D,H\), since the excluded probability is at most \(C_D H/h_0\).

The uniform Jacobi estimate is \(|A_m|\le C L_m\) on \(0\le\phi\le\pi\), including \(m=0\). For example the continuous energy argument in the [Jacobi convolution note](wide_ferrers_prefix.md) gives the estimate for \(mu\ge2\), and the Gegenbauer integral gives \(|A_m|\le1\) elsewhere. Consider an inclusion–exclusion product with at least one selected long cut. Its last bounded cut (if present) is at \(m\le H\); use \(m=0\) if none. The gaps from \(m\) to \(n\) contain long cuts and there are at least two such gaps. If \(n>2H\), a largest one contributes at most \(C_D L_n\) in absolute value. Each of the other factors is bounded by an absolute constant. In addition, any other one of these gaps, say \(g\), gives a factor \(L_g\). To dispense with which gap is largest, bound by \(C_D L_n\) times the sum of \(L_g\) over all the gaps from \(m\) to \(n\). Each gap has at least one long endpoint except for the two fixed endpoints \(m,n\), which are never consecutive. Thus the mean of each \(L_g\) is at most
\[
 \frac{C_D}{h_0}\sum_{k\ge1}(1+ku)^{-3/2}\le\frac{2C_D}{h_0u},\qquad 0<u\le1 .
\]
This proves an absolute error bound \(C_D L_n/(h_0u)\) for the mean of all the terms using a long cut. The estimate also holds with \(H=0\) and no conditioning whenever \(h_0\ge2D\). All constants can absorb the at most \(2^D\) subsets in a group. The bounded row choices may be held fixed throughout: the long rows are then uniform subject to their first row exceeding the last occupied bounded row. The \(m\) appearing in a cut product can be smaller than this conditioning cutoff. Both are bounded by \(H\).

## Quantitative count at the Jacobi extrema

At the interior extrema of \(A_n(\cos\phi)\) with \(nu\ge2\),
\[
 |A_n(\cos\phi)|\ge c L_n .
\]
For clarity, by parity take \(\phi\le\pi/2\) and set \(Y=u^{3/2}A_n(\cos\phi)\), \(q=(n+3/2)^2-3/(4u^2)\), \(E=Y'^2+qY^2\), where primes are in \(\phi\). The Jacobi equation gives \(E'=q'Y^2\). On the interval from the extremum to \(\pi/2\), \(q\asymp n^2\) and \(0\le E'/E\le q'/q\). Hence \(E(\phi)\asymp E(\pi/2)\asymp 1/n\); the last estimate follows from \(A_{2l}(0)=(-1)^l(3/2)_l/[l!\binom{2l+2}{2}]\) and \(A'_n(0)=nA_{n-1}(0)\) for odd \(n\), now differentiating \(A_n\) in \(x\). At the extremum \(Y'=(3/2)\cot\phi\,Y\), giving the asserted lower bound.

With all columns of height \(\ge h_0\), the empty cut contributes exactly \(A_n\) to every normalized group. The previous bound shows that every group, and hence their weighted sum, has the sign of \(A_n\) at every such extremum with \(h_0u>K_D\) for a sufficiently large fixed \(K_D\). The empty selection contributes \(A_n\) exactly. There are \(O_D(1+n/h_0)\) discarded extrema at the two ends. Indeed \(A'_n\) is a constant multiple of \(P_{n-1}^{(2,2)}\), whose angular equation after multiplication by \(u^{5/2}\) has potential \((n+3/2)^2-15/(4u^2)\). Sturm comparison bounds the number of its zeros in an interval of length \(\alpha\) by \(1+(n+3/2)\alpha/\pi\). The discarded arcs have length \(O_D(1/h_0)\) for \(h_0>2K_D\), and smaller \(h_0\) are absorbed by the trivial degree bound. Signs alternate at the consecutive retained extrema, so the number of distinct odd-multiplicity roots is at least \(n-O_D(1+n/h_0)\). The degree is \(n\): the leading \(x\)-coefficient is \(2^{-n}Z(1)>0\). An odd root which is not simple spends at least two additional degrees. This proves the quantitative assertion.

## Arbitrary mixtures of bounded and growing heights

Consider an arbitrary sequence of boards with ranks tending to infinity and \(r(B)\le D\). There are at most \(D\) columns of height \(>D\), since \(D+1\) such columns can be occupied in rows \(1,\ldots,D+1\). After taking a subsequence, the number of these columns is fixed and each height is fixed or tends to infinity. All other columns have height at most \(D\), without any bound on their number. Thus all bounded column heights together lie below a fixed \(H\), while the least growing height \(h_0\) tends to infinity if any growing column exists.

Divide the transformed polynomial by its total placement weight, including all permitted rows of every selected column set. This positive normalization gives a convex average. Condition first on the column set and on the occupied bounded rows \(J_0\). Discard the terms of inclusion–exclusion whose set \(I\) contains a growing cut. Their total mean, by the first section, is \(o(n^{-3/2})\) on every closed subinterval of \(0<\phi<\pi\), uniformly in these choices. The terms remaining in each group give exactly \(F_{n,J_0}\). There are only finitely many possibilities \(J_0\subseteq[H]\). The normalized full polynomial is therefore, on these subintervals, \(\sum_{J_0}\alpha_{J_0,n}F_{n,J_0}+o(n^{-3/2})\) for convex weights. Pass to a subsequence on which these weights converge.

The [Darboux formula for Jacobi polynomials](https://dlmf.nist.gov/18.15#i) gives, on the same subintervals and for each fixed \(l\),
\[
 A_{n-l}(\cos\phi)=n^{-3/2}\frac{2^{3/2}}{\sqrt\pi\,u^{3/2}}
 \{\cos((n+3/2)\phi-3\pi/4-l\phi)+o(1)\}.
\]
Putting \(s=e^{2i\phi}\), the inclusion–exclusion identity thus gives the normalized full polynomial, divided by the positive factor \(2^{3/2}n^{-3/2}/(\sqrt\pi\,u^{3/2})\), as
\[
 \Re\big[e^{i((n+3/2)\phi-3\pi/4)}\,\overline{H(e^{2i\phi})}\big]+o(1),
 \qquad H=\sum_{J_0}\alpha_{J_0}H_{J_0}.
\]
Here \(H_J(s)=\sum_{I\subseteq J}(-1)^{|I|}\prod_{\ell=1}^{|I|}D_{i_\ell-i_{\ell-1}}(s)\), with \(D_l(e^{2i\phi})=e^{il\phi}A_l(\cos\phi)\). These are polynomials. Every \(H_J(0)>0\): by the [birth–death chain representation](rook_jacobi.md#boundary-polynomials-for-a-fixed-board-and-an-explicit-mixed-height-theorem), this is the probability of being positive at every time in \(J\) for the lazy chain with \(s=0\). For a nonempty \(J\), one can move up at time one and hold up to its last marked time, with positive probability. Thus \(H(0)>0\) and \(H\) has only finitely many circle zeros.

On a compact arc avoiding these zeros and the two endpoints, the phase \((n+3/2)\phi-3\pi/4-\arg H(e^{2i\phi})\) has derivative \(n+O(1)\). Its successive integral multiples of \(\pi\) are alternating sign tests for the actual polynomial, since \(|H|\) has a positive lower bound there. Each interval of length \(l\) on such an arc contains at least \(nl/\pi-O(1)\) distinct sign-changing roots. Remove arbitrarily small neighborhoods of the finite exceptional set. This gives a lower limit of \((b-a)/\pi\) for the proportion of distinct odd roots in every fixed angular interval. Applying the same lower bounds to its complement and using the degree gives equality. Over the whole angular range only \(o(n)\) degrees remain beyond the distinct odd roots, so the same asymptotic counts hold for simple roots. If either assertion were not uniform over boards and weights, a counterexample sequence would have the subsequence just analyzed. The change of variables \(-t=\tan^2(\phi/2)\) gives the stated density.

The [sparse paving and uniform matroid theorem of Matthew H. Y. Xie and Philip B. Zhang](https://arxiv.org/abs/2609.07636) proves complete real-rootedness in those classes. The bounds here concern bounded rook number across arbitrary Schubert shapes, and the interior of a fixed-angle interval may contain a vanishing fraction of exceptional roots.
