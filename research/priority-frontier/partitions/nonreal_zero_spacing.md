# Simple nonreal zeros at logarithmic block thresholds

Let \(P_{n,j}(t)\) count ordinary set partitions of \([n]\) by the number of blocks of cardinality at least \(j\). Put \(r=W(n)\), \(Q=e^r/r=n/r^2\) and \(B(z)=\sum_{a\ge j}z^a/a!\). Suppose \(j/r\to c>1\) and \(2c\notin\mathbb Z\). There is a constant \(b_c>0\) such that every sufficiently large row in this sequence has at least \(b_c n/W(n)^2\) **distinct simple nonreal zeros**. The conclusion is uniform over any single sequence with the indicated limit. It includes, for example, \(j=\lfloor4W(n)/3\rfloor\).

One can locate these zeros. Write \(t=1+uQ/B(r)\), \(\lambda=e^{2\pi i c}\), and \(u_*=2\pi^2/(\lambda-1)\). On a sufficiently short line segment through \(u_*\) with \(\Re((\lambda-1)u)=2\pi^2\), the local density in the scaled \(u\)-plane is \((|\lambda-1|/(2\pi)+o(1))Q\) per unit length, in the precise sense given below. The segments through \(u_*\) and \(\overline {u_*}\) contain conjugate families. Their distance from the real axis is positive in the scaled coordinate.

## The two contributing saddle points

Set \(\mu=e^r\) and parametrize the coefficient contour by \(z=r\exp(v/r)\). Removing a common positive factor from the exponential formula gives the integral of \(e^{S(v,u)}dv/i\) over \(v\in i[-\pi r,\pi r]\), where
\[
 S(v,u)=\exp(r e^{v/r})-\mu-\mu v+uQ B(r e^{v/r})/B(r).
\]
The [Bell saddle expansion](logarithmic_alias_counterexample.md), on every fixed compact set of \((v,u)\), is
\[
 S=\mu(e^v-v-1)+Q\{v^2 e^v/2+u e^{cv}\}+o(Q).
\]
Indeed the terms above index \(j\) in \(j!B(r)/r^j\) are bounded by \((r/(j+1))^a\) for excess \(a\), while \(r/(j+1)\to1/c<1\). This proves the compact convergence of the marked term, including derivatives on smaller compact sets. At \(v_h=2\pi i h\) the relative real height is therefore \(Q L_h(u)+o(Q)\), with
\[
 L_h(u)=-2\pi^2h^2+\Re(u\lambda^h).
\]
At \(u_*\) the heights of \(h=0,1\) agree. For \(|h|\ge2\), the inequality \(|\lambda^h-1|\le |h|\,|\lambda-1|\) gives \(L_h-L_0\le -2\pi^2(h^2-|h|)\). For \(h=-1\), \(L_{-1}-L_0=-2\pi^2(1+\cos(2\pi c))<0\). These strict gaps persist on a fixed disk \(U\) about \(u_*\). Shrink \(U\) to keep it disjoint from the real axis and to keep every other height below both \(L_0,L_1\) by a common positive amount. The quadratic cost controls all large \(|h|\) uniformly on this disk.

There are holomorphic critical points \(v_h^*(u)=v_h+O(1/r)\), for \(h=0,1\), with \(S_{vv}(v_h^*,u)=\mu(1+O(1/r))\). This follows from \(S_v/\mu=e^v-1+O(1/r)\), Rouché on a disk of radius \(C/r\), and the implicit function theorem. Set
\[
 a_h(u)=e^{S(v_h^*,u)}\sqrt{2\pi/S_{vv}(v_h^*,u)}
\]
using the principal square root. Uniformly on \(U\), the normalized polynomial has the form
\[
                    a_0(u)+a_1(u)+o(|a_0(u)|+|a_1(u)|).           \tag{1}
\]
For the tail, choose a fixed \(T\) so large that \(T^2/2\) exceeds \(3+3\sup_U |u|+2\pi^2\). On the original circle beyond \(|\Im v|=T\) the unmarked loss is at least \((T^2/2+o(1))Q\), and the marked contribution is at most \(Q|u|\). On the bounded remainder, outside fixed small intervals around the \(2\pi h\), the loss is of order \(\mu\). Inside those intervals the original-contour upper bound is \(Q(L_h+o(1))\): exclude \(|\Im v-2\pi h|>r^{-1/3}\) by the leading quadratic loss, then use the subleading expansion in the surviving interval. For each of the two principal intervals move the contour horizontally to the exact saddle, with exponentially negligible joining segments. There \(\Re S_{vv}\ge\mu/2\), \(|S_{vvv}|=O(\mu)\) on a small fixed neighborhood. Gaussian integration on the vertical through the saddle gives \(a_h(1+o(1))\). The bounds are uniform, including when their complex phases oppose each other. Formula (1) is an absolute error estimate by the sum of the two moduli.

## The zeros in a holomorphic coordinate

Choose the logarithms of \(a_h\) given by the displayed actions and the principal curvature logarithms. Set
\[
       D_n(u)=\{\log a_1(u)-\log a_0(u)+2\pi i\mu\}/Q .
\]
Then \(D_n(u)\to (\lambda-1)u-2\pi^2\) uniformly, including first derivatives on smaller disks. The term \(+2\pi i\mu\) removes the constant contribution of \(-\mu v_1\). Evaluating the actions at the true saddles instead of \(v_h\) costs only \(O(\mu/r^2)=o(Q)\). On a smaller convex disk, \(D_n\) is injective, since integrating the derivative difference from \(\lambda-1\) along any line segment gives a Lipschitz error \(o(1)\). Its image contains a fixed disk \(V\) about zero by Rouché on the boundary. Its inverse converges on smaller disks to \(w\mapsto(w+2\pi^2)/(\lambda-1)\).

Fix a compact interval \([p,q]\) on the imaginary coordinate with \(i[p,q]\) in the interior of \(V\). Choose it with positive length. In the coordinate \(w=D_n(u)\), the zeros of \(a_0+a_1\) occur at
\[
             w_m=i\{2\pi\mu+(2m+1)\pi\}/Q,\qquad m\in\mathbb Z .
\]
Each disk \(|w-w_m|<\epsilon/Q\), with any fixed \(0<\epsilon<1\) and \(\Im w_m\in[p,q]\), contains exactly one simple zero of the original polynomial for all large \(n\). Indeed on its boundary the ratio \(|1+e^{Qw-2\pi i\mu}|/(1+|e^{Qw-2\pi i\mu}|)\) has a positive lower bound depending only on \(\epsilon\). Apply (1) and Rouché there, dividing by the holomorphic nonvanishing factor \(a_0\). The disks are disjoint, so they supply \(Q(q-p)/(2\pi)+O(1)\) distinct simple nonreal zeros. Conversely, on a compact subset of \(V\) outside these disks about all grid points, the same quotient is bounded below by a positive constant, by imaginary periodicity and its limit one for large \(|Q\Re w|\). Thus there are no additional local zeros. Letting \(\epsilon\) decrease gives a displacement \(o(1/Q)\) from the grid in the exact \(w\)-coordinate. Adjacent zeros in the scaled \(u\)-coordinate have difference \(2\pi i/(Q(\lambda-1))+o(1/Q)\) in this ordering, and the limiting segment has length \((q-p)/|\lambda-1|\). This proves the stated density and the root count. \(\square\)
