# The circle maximum changes at threshold nine

For the ordinary unordered partition polynomial put
\[
 A(z)=\sum_{h=1}^{j-1}z^h/h!,\qquad B(z)=e^z-1-A(z),\qquad D=z\partial_z .
\]
Thus \(P_{n,j}(-x)=n![z^n]\exp(A-xB)\). On the upper semicircle
\(z_\theta=R e^{i\theta}\), \(0\le\theta\le\pi\), write
\[
 a(\theta)=\Re A(z_\theta),\qquad b(\theta)=\Re B(z_\theta),\qquad
 E(\theta)=\Re e^{z_\theta},\qquad H_x(\theta)=a(\theta)-xb(\theta).
\]
Let \(q_B\) be the first positive zero of \(\Im DB(z_\theta)\).
The first maximum \(q_x\) is the unique maximizer of \(H_x\) on
\([0,q_B]\), possibly zero.

**Theorem.** For integers \(j\ge2\), the first maximum is the unique
upper-semicircle maximum for every \(R,x>0\) exactly when \(j\le8\).
For every \(j\ge9\), take \(R=6j/5\), \(L=R^{j-1}/(j-1)!\) and
\[
 q=\frac{5\pi}{12j},\qquad \psi=\frac{29\pi}{12j},\qquad
 I_j=\left[q-\frac{1}{125j^2},q\right].
\]
For each \(\theta\in I_j\) there is an \(x>0\) with \(q_x=\theta\) and
\[
 H_x(\psi)-H_x(\theta) > \frac{0.032(1+x)L}{j}.                 \tag{1}
\]
The associated real saddle indices \(n=D(A-xB)(z_\theta)\) fill an
interval of length greater than \(0.7(j-1)L/(125j^2)>2\). Thus at least
two consecutive integer rows exhibit the loss of dominance at every
such threshold, with \(x\) allowed to vary by row.

The [earlier circle theorem](../../../priority-frontier/partitions/exact_first_saddle.md)
proved dominance at \(j=5,6,7,8\) and supplied the example
\(j=9,\ R=10.76,\ n=60000\). The earlier [sublogarithmic asymptotics](../../../priority-frontier/partitions/sublogarithmic_alias.md) also describe competing angular periods as the threshold tends to infinity. Here the same two angular formulas work for
**all** \(j\ge9\). The calculation uses no partition coefficients.
The [published classification](../../../../papers/editions/large-blocks/large-blocks.tex)
proves the corresponding cutoff for real zeros by separate integral and
finite-row arguments. A height comparison alone leaves the phases and
cancellation of the Cauchy integral undetermined. In particular (1) makes
no assertion about the zeros of the particular rows in this interval.
The Touchard case \(j=1\) has no short-block part or first arc of this kind.

## Removing the tilt from the comparison

Write \(U=\Im DA(z_\theta)\) and \(V=\Im DB(z_\theta)\).
We use the [first-saddle theorem](../../../../papers/editions/large-blocks/large-blocks.tex#L1600-L1719)
for every \(j\ge2\). It gives \(q_B<\pi/j\), \(q_B+R\sin q_B<\pi\)
and \(U,V>0\) on \((0,q_B)\). There \(U/V\) has strictly positive
derivative and increases to infinity. Since \(H_x'=-U+xV\), the first
maximum is zero for \(x\le D^2A(R)/D^2B(R)\), and otherwise it is the
unique solution of \(x=U/V\) in \((0,q_B)\). At such a solution
\(\Re D^2(A-xB)>0\).

For \(j\ge4\), the [angular minimum theorem](../../../../papers/editions/large-blocks/large-blocks.tex#L962-L1141)
gives the unique upper minimum of \(b\) in \((0,\pi/j)\).
It agrees with \(q_B\). Indeed the minimizer depends continuously on
\(R>0\) by uniqueness and compactness. For small \(R\) its angle plus
its imaginary coordinate is below \(\pi\). It cannot reach \(\pi\),
since at that boundary \(V=\Im(z e^z)-U=-U<0\). We verify the same
minimum property for \(j=2,3\) below.

Here is an exact test on each circle. For every \(\phi>q_B\) with
\(a(\phi)>a(q_B)\), let \(t\) be the unique angle in \((0,q_B)\) with
\(a(t)=a(\phi)\). The strict decrease of \(a\) on the first arc and
\(a(\phi)<a(0)\) give existence and uniqueness. Then
\[
 \boxed{\quad \text{Dominance for all }x>0
      \quad\Longleftrightarrow\quad E(t)<E(\phi)
      \text{ for every such }\phi .\quad}                            \tag{2}
\]
Indeed \(E(t)<E(\phi)\) is exactly \(b(t)<b(\phi)\) at equal \(a\).
It puts \(\phi\) below \(t\) for all \(x>0\). Angles with
\(a(\phi)\le a(q_B)\) are already inferior to \(q_B\) by the strict
minimum of \(b\). Conversely at \(x=U(t)/V(t)\) the angle \(t\) is the
first maximum, so strict dominance requires \(b(t)<b(\phi)\).

## One pair of angles for every \(j\ge9\)

Put \(c=5\pi/12\). The angular difference \(2\pi/j\) is one period of
the first term of \(B\). Measured backwards from degree \(j\), the
short-block weights are
\[
 w_s=\frac{R^{j-s}}{(j-s)!\,L},\qquad
 w_1=1,\qquad w_{s+1}=\frac{5(j-s)}{6j}w_s \quad (1\le s\le j),
\]
where \(w_{j+1}=0\). Include the constant term, which cancels in the
difference. With \(M_k=\sum_{s=1}^j s^k w_s\), subtraction of cosines gives
\[
 \Delta_j=\frac{a(\psi)-a(q)}{L}
   =2\sum_{s=1}^j w_s\sin(\pi s/j)
                       \sin\bigl(c-(c+\pi)s/j\bigr).                 \tag{3}
\]
For \(0\le u\le1\),
\[
 \operatorname{sinc}(\pi u)\sin(c-(c+\pi)u)
             \ge \sin c-(c+\pi)u,\qquad
 \operatorname{sinc}(v)=\frac{\sin v}{v},\quad \operatorname{sinc}(0)=1.
\]
In fact the left side is the average over \(-1\le v\le1\) of
\(\sin(c-(c+\pi+\pi v)u)\). Use the Lipschitz constant one of sine and
\(c+\pi+\pi v>0\). Consequently
\[
 \Delta_j\ge\frac{2\pi M_1}{j}
       \left(\sin c-(c+\pi)\frac{M_2}{jM_1}\right),\qquad
 \frac{M_2}{jM_1}=\frac{6M_0/M_1-1}{5}.                            \tag{4}
\]
The identity follows by summing \(s w_{s+1}\). The ratio \(M_1/M_0\)
increases strictly with \(j\). On the common support the ratio
\(w_s(j+1)/w_s(j)\) increases with \(s\), by the successive weight
formula. Reweighting therefore increases the mean by the nonnegative
covariance of \(s\) and that ratio divided by the mean ratio. The new
point \(s=j+1\) increases it strictly.

At \(j=20\) the rational sum gives \(M_2/(jM_1)<0.211\). Hence for
\(j\ge20\), (4), \(M_1\ge1\), \(\sin c>0.96\) and \(c+\pi<4.46\)
give \(\Delta_j>0.11/j\). For \(j=9,\ldots,19\), respective lower
bounds for \(1000\Delta_j\) are
\[
 10,\ 174,\ 320,\ 451,\ 566,\ 669,\ 760,\ 840,\ 911,\ 974,\ 1030 .
\]
The [rational calculation](check_circle_split.py) uses Machin's identity
and alternating arctangent bounds to enclose \(\pi\) within \(10^{-12}\)
of \(3.14159265359\). The degree-40 cosine Taylor polynomial at each
argument in (3) before cosine subtraction has error bounded, including
the replacement of \(\pi\), by
\(8^{42}/42!+(29/12)10^{-12}<3\cdot10^{-12}\).
In particular \(\Delta_j>0.08/j\) throughout \(j\ge9\).

The weights give \(M_0<6\) and \(|a'(\theta)|\le6(j-1)L\). Throughout
\(I_j\) we therefore have \(a(\psi)-a(\theta)>0.032 L/j\).
With \(y=R\sin\theta\) we have \(0<y<\pi/2\), whereas
\[
 \frac{5\pi}2<R\sin\psi=\frac{29\pi}{10}\operatorname{sinc}\psi<3\pi
\]
by \(\operatorname{sinc}\psi\ge1-\psi^2/6\) and \(\psi\le29\pi/108\).
Thus \(E(\theta)>0>E(\psi)\).
On the whole interval \(0<j\theta\le c\) and \(j\theta+y<11\pi/12\).
The integral
\[
 DB(z)=\frac{z^j}{(j-2)!}\int_0^1 (1-u)^{j-2}e^{uz}\,du
\]
has positive imaginary part there and at every smaller positive angle.
Each term of \(DA\) has argument \(h\theta\in(0,\pi/2)\), since
\(1\le h\le j-1\). Hence \(\Re DA>0\), \(U>0\), and \(x=U/V\)
gives \(q_x=\theta\). Now
\[
 H_x(\psi)-H_x(\theta)
 =(1+x)\bigl(a(\psi)-a(\theta)\bigr)+x\bigl(E(\theta)-E(\psi)\bigr),
\]
which proves (1).

## Integer saddle indices

On \(I_j\) set \(v=\theta+y\). Then
\[
 \pi/2<v<\pi/2+0.146,\qquad \sin v>0.98,\qquad
 j\theta>1.308,\qquad \sin(j\theta)>0.96.
\]
For the first lower bound use
\(v-\pi/2\ge c/j-(1+R)/(125j^2)-\pi c^2/(12j^2)>0\)
from \(\sin\theta\ge\theta-\theta^3/6\). The remaining bounds follow
from \(\theta\le c/j\) and the quadratic lower bound for cosine.
Since \(\Re(z e^z)<0<\Re DA\), also \(\Re DB<0\).
The saddle equation \(U=xV\) gives a real positive index and the bound
\[
 0<\frac{n}{1+x}=\Re DA-U\cot v
   =\sum_{h=1}^{j-1}\frac{hR^h}{h!}\frac{\sin(v-h\theta)}{\sin v}
   \le \frac{6(j-1)L}{0.98}.
\]
Differentiating the truncated exponential gives the exact curvature
\[
 K=D^2(A-xB)=(1+z)n-(1+x)\frac{z^j}{(j-2)!}.
\]
In particular
\[
 -\Im K\ \ge\ (1+x)(j-1)L\left(0.96R-\frac{3\pi}{0.98}\right)
             >0.7(j-1)L .
\]
Along the arc \(x'=\Re K/V>0\) by the first-saddle theorem. Taking
the real part of the derivative of \(n\) yields
\(n'=-\Im K-x'\Re DB>0.7(j-1)L\). Integration gives the claimed
interval length. It exceeds two already at \(j=9\), where \(L>4500\),
and increases since \(L_{j+1}/L_j=(6/5)(1+1/j)^j>2\).

## Two distinct tilts with tied global maxima

**Corollary.** At \(R=6j/5\) for every \(j\ge9\) there are at least two
distinct positive values of \(x\) for which the first maximum and a
point beyond \(q_B\) are both global maxima on the upper semicircle.
One such tilt lies below the interval \(x(I_j)\) and one above it.

Indeed the difference
\[
 g(x)=\max_{q_B\le\phi\le\pi}H_x(\phi)
            -\max_{0\le\theta\le q_B}H_x(\theta)
\]
is continuous as the difference of maxima over fixed compact sets.
At \(x=0\) it is negative since \(a\) is maximized uniquely at zero.
On \(x(I_j)\) it is positive by (1), since \(\psi>\pi/j>q_B\).
Just to the right of \(q_B\) we have \(U>0>V\) by the simple crossing
of \(V\) in the first-saddle theorem. Hence there is an \(\epsilon>0\)
such that \(H_x\) decreases on \([q_B,q_B+\epsilon]\) for all \(x>0\).
On \([q_B+\epsilon,\pi]\) the continuous function \(b-b(q_B)\) has
strictly positive minimum, so \(H_x<H_x(q_B)\) there for all sufficiently
large \(x\). Thus \(g(x)<0\) again, because \(q_x<q_B\) and
\(H_x(q_x)>H_x(q_B)\) for every finite \(x>0\).
The intermediate value theorem gives both ties, and that same strict
inequality places every tied second maximum strictly beyond \(q_B\).

## The lower thresholds

The [full-circle comparison for \(5\le j\le8\)](../../../priority-frontier/partitions/exact_first_saddle.md#the-genuine-pair-dominates-its-entire-circle)
supplies those four cases. Here are direct comparisons for \(2,3,4\).

**Thresholds two and three.** Put \(u=\Re z\), \(y=\sqrt{R^2-u^2}\).
Then \(a=u\) or \(a=u+u^2-R^2/2\), respectively. In both cases
\(a\) decreases strictly in angle on the right half of the upper
semicircle. On the part of this half with \(y\le\pi\), the function
\(b\) increases strictly after \(q_B\). Indeed \(b'=-V\), and in
the first sector the first-saddle comparison gives \(V<0\) after
its unique zero. For \(\theta+y\ge\pi\), use
\(V=Re^u\sin(\theta+y)-U<0\), since \(\theta+y\le3\pi/2\).
For \(j=3,\ \theta\ge\pi/3,\ \theta+y<\pi\), the integral for \(DB\)
has angles \(3\theta+s y\) between \(\pi\) and \(2\pi\) for \(0<s<1\),
giving the same sign. Thus this right-hand arc has the desired
minimum of \(b\) and maximum of \(H_x\).

If \(R\ge\pi\), every point with \(y\ge\pi\) is dominated by the
right-hand point \(u_0=\sqrt{R^2-\pi^2},\ y_0=\pi\), except for that
point itself. Indeed \(|u|\le u_0\), so \(a\) increases on moving to
that point (at \(j=3\) the difference is
\((u_0-u)(1+u_0+u)\)), and \(E\ge-e^{u_0}\).

It remains to treat \(u\le0,\ y\le\pi\). For \(j=2\) the derivative
\(db/du=e^u(\cos y+u\operatorname{sinc} y)-1\) is strictly negative
for \(u<0\). The largest allowed \(u\) dominates that interval.
For \(j=3\), \(a\) is convex in \(u\) and \(b\) is strictly concave,
since
\[
 \frac{d^2 b}{du^2}
 = e^u\left(\cos y+(2u+1)\operatorname{sinc} y
        +u^2\frac{\operatorname{sinc} y-\cos y}{y^2}\right)-2<0 .
\]
Indeed \(0\le\sin y-y\cos y=\int_0^y t\sin t\,dt\le y^3/3\) on
\([0,\pi]\). The bracket is at most \(2+u^2/3<2e^{-u}\) for \(u<0\),
with removable quotients at \(y=0\). At \(u=0\), \(\cos y<1\).
Both the minimum of \(b\) and the maximum of \(H_x\) occur
at endpoints. The endpoint \(u=0\) or \(y=\pi\) is covered above.
At \(u=-R\) and \(R\le2\), compare with angle \(\pi/3\). The gain
in \(a\) is \(3R/2-3R^2/4\ge0\), and \(b(\pi/3)-b(\pi)<0\). In
the difference of the two Taylor series group the terms in blocks
starting at \(h=4+6l,\ l\ge0\). The nonzero cosine differences at
offsets \(0,1,3,4\) are \(-3/2,3/2,3/2,-3/2\), respectively.
Dropping the final negative contribution bounds each group above by
\[
 -\frac32\frac{R^h}{h!}
 \left(1-\frac R{h+1}-\frac{R^3}{(h+1)(h+2)(h+3)}\right)<0,
\]
since the bracket is at least \(1-2/5-8/210>0\).
For \(R\ge2\) use the right-hand point
\(y=\min(\sqrt{2R-1},\pi)\). It has \(u\ge R-1\), so its \(a\) is
at least the value at \(-R\), and \(E<0<e^{-R}\).
This proves both claimed extrema.

**Threshold four.** On this circle \(a(\theta)=p(u)\) with
\[
 p(u)=u+u^2-R^2/2+2u^3/3-uR^2/2,\qquad
 \frac{p(u)-p(w)}{u-w}
  =\frac58+\frac u2-\frac{y^2}{2}
      +\frac23\left(w+\frac u2+\frac34\right)^2 .                   \tag{5}
\]
First take \(u=R\cos q_B,\ y=R\sin q_B\). For any later angle its
real coordinate \(w\) is smaller than \(u\). When \(w\ge-1/2\) the
right side of (5) is at least \((u+2)^2/6-y^2/2>0\). Indeed
\(\sqrt3\,y-u=y(\sqrt3-\cot q_B)<2\): for
\(\pi/6<q_B<\pi/4\) use
\((\pi-q_B)(\sqrt3-\cot q_B)\le (3\pi/4)(\sqrt3-1)<2\)
by differentiation, and for smaller angles the expression is nonpositive.
If \(R\le12/5\), the first three terms in (5) are already strictly
positive for all \(w\), since \(y<u\) and
\(y^2-y<5/4\) on \([0,12/(5\sqrt2)]\).
In both cases \(q_B\) beats the later angle by the strict minimum of \(b\).

In the remaining range \(R\ge12/5,\ w<-1/2\), take the right-hand
trial point with \(y=17/10\), so \(u=\sqrt{R^2-y^2}>1.69\). The
first three terms in (5) are positive. Also
\(e^u\cos(17/10)<-e^{-1/2}\le E(\phi)\) at the later angle \(\phi\)
with real coordinate \(w\), since \(\cos(17/10)<-1/8\) and
\(e^{2.19}>8\) by Taylor bounds. Thus the trial increases \(a\) and
decreases \(b\). If its angle lies after \(q_B\), its positive real
coordinate puts it in the case \(w\ge-1/2\) already covered. Otherwise
it is on the first arc. This completes the comparison.
