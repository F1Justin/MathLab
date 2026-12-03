# A unique limiting frequency for the first failing critical point

Let \(I(s)=\int_0^s g'(v)\cos v\,dv,\ g(v)=2J_1(v)/v\). The function \(I(s)/s^2\) has a unique global maximizer \(s_*\) on \(s>0\). It lies in \((\pi/2,3\pi/2)\), is positive in value and has strictly negative second derivative there. Equivalently, \(s_*\) is the unique root in that interval of
\[
 s g'(s)\cos s=2I(s).
\]
The limiting switching constant has the simpler value
\[
 C_*=\frac{s_*^2}{I(s_*)}=-\frac{s_*^2}{J_2(s_*)\cos s_*}.
\]
These conclusions follow from ordinary Bessel estimates without interval subdivision.

Put \(q(s)=8J_2(s)/s^2,\ p(s)=I'(s)/s=-q(s)\cos s/4\) and \(E(s)=sI'(s)-2I(s)\). Then \(E'(s)=s^2p'(s)\). The power series gives \(q=1-s^2/12+O(s^4)\), and \(q>0\) through \(3\pi/2\) by the alternating Bessel lower bound through \(5.1\). The equation \((s^5q')'=-s^5q\) gives \(q'<0\) up to its first zero. Writing \(L=(\log q)'\), its derivative obeys \(L'=-1-5L/s-L^2\) and starts negative. At a first zero of \(L'\) its derivative would be \(L''=5L/s^2<0\), inconsistent with first contact from below. Thus \(q\) is strictly log-concave. [Positive first Bessel lobe](free-outer-decorated-pairs.md)

The function \(p\) increases on \((0,\pi/2)\). On \((\pi/2,3\pi/2)\) it is positive and strictly log-concave, since both \(q\) and \(-\cos s\) are. Its derivative has positive sign just after the first endpoint and negative sign just before the second. Hence \(E\), starting at zero, first increases strictly, and then decreases strictly up to \(3\pi/2\).

Here is an elementary pointwise lower bound for the attained maximum. Differentiating the right hand side using the order-one Bessel equation gives
\[
 I(s)=1-2[J_1'(s)\cos s+J_1(s)\sin s].
\]
At \(s=4\), the alternating series bounds give
\[
 -2/5<J_0(4)<-39/100,\qquad -7/100<J_1(4)<-6/100.
\]
For the first, truncate \(\sum_k(-1)^k4^k/(k!)^2\) after \(k=7,6\); for the second truncate \(2\sum_k(-1)^k4^k/[k!(k+1)!]\) after \(k=5,6\). The absolute terms decrease in the respective tails. Consequently \(-2/5<J_1'(4)=J_0(4)-J_1(4)/4<0\). Also \(|\cos4|<2/3\), since \(4-\pi>6/7\) and \(1-(6/7)^2/2+(6/7)^4/24<2/3\). Thus
\[
 I(4)>1-2[(2/5)(2/3)+7/100]>8/25,\qquad I(4)/16>1/50.
\]
Since \(p>0\) from \(4\) to \(s_0=3\pi/2\), \(E(s_0)=-2I(s_0)<0\). The monotonicity of \(E\) now gives precisely one zero \(s_*\) on \((0,s_0]\). There \(p'<0\), so the second derivative of \(I(s)/s^2\) is \(p'(s_*)/s_*<0\).

For \(s\ge s_0\), the standard order-two energy bound gives
\[
 \frac{|p(s)|}{2}=\frac{|J_2(s)\cos s|}{s^2}
 \le \frac{\sqrt{2/\pi}}{s^{5/2}\sqrt{1-15/(4s^2)}}<\frac1{50}.
\]
Indeed \(s>14/3,\ \sqrt{s}>21/10,\ \sqrt{1-15/(4s^2)}>9/10,\ \sqrt{2/\pi}<4/5\). The constant follows by multiplying these rational bounds. For every \(s>s_0\) the ratio \(I(s)/s^2\) is a weighted average of \(I(s_0)/s_0^2\) and the values \(p(v)/2\), \(s_0\le v\le s\), with weights \(s_0^2/s^2\) and \(2v\,dv/s^2\). Both components have a strict upper bound below the maximum on the first interval. This proves uniqueness and the stated formula for \(C_*\). [Order-two Bessel energy](free-outer-decorated-pairs.md)

In the successive limit of the [truncated fixed-fraction theorem](truncated-column-critical-phase.md), every minimizing ordinary critical index \(l\) consequently satisfies
\[
 \beta c_l\longrightarrow s_*,\qquad \beta l\longrightarrow s_*/\pi
                        \quad(\beta\downarrow0).
\]
Indeed \(c_l/l\to\pi\) follows by Sturm comparison on every late half-line, where the order-two potential tends uniformly to one.

In the genuinely [joint limit](joint-critical-height-scale.md), for every first-failing node \(x=\cos\phi\ge0\) of index \(l\) from the right,
\[
 K\phi\longrightarrow s_*,\qquad \frac{lK}{n}\longrightarrow s_*/\pi.
\]
For the index statement, fix \(0<\delta<1\). On \([\delta\phi,\phi]\) the critical Jacobi angular potential is \(n^2(1+o(1))\) uniformly because \(n\phi\to\infty\). Constant-potential comparison therefore counts \((1-\delta)n\phi(1+o(1))/\pi+O(1)\) zeros there. On the omitted interval the upper bound on the potential by \((n+3/2)^2\) allows at most \((n+3/2)\delta\phi/\pi+1\) zeros by minimum gap. Let \(\delta\downarrow0\) to obtain \(l/(n\phi)\to1/\pi\), as asserted. The limiting frequency is independent of the relative speeds of \(H/K\) and \(K/n\).
