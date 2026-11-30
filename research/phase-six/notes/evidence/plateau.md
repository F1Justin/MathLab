# Strict subdivision at a plateau of maximizing translations

Let the coarse cells be $[i,i+1)$, $0\le i<n$. On them take
$0\le f_i\le1$, $\sum f_i=n/2$, and $g_i=1-f_i$. Extend both
sequences by zero. Define
$$
 C(t)=\int_{\mathbb R}f(x)g(x-t)\,dx,\qquad M=\max_t C(t).
$$
In the usual interval of length 2 the overlap value is $2M/n$.
For a uniform subdivision the overlap interpolates its knot values linearly,
since on each translation interval the lengths of intersection of cell pairs
are affine. Write $I=\{i:0<f_i<1\}$,
$S=\{k\in\mathbb Z:C(k)=M\}$, and $E=\{k:k,k+1\in S\}$.
A refinement here preserves every coarse-cell mean. At the saturated cells
this forces the new height to agree with the old height almost everywhere. Existence of
any strict measurable improvement preserving these means implies existence
on a finite dyadic subdivision. Indeed, conditional averages on the nested
dyadic subcells of each coarse cell converge in $L^1$, retain feasibility
and those means, and the overlap changes by at most twice the $L^1$
distance. The latter bound follows by expanding a difference of products
and using that both profiles and their complements lie between zero and one.

## A sufficient condition that permits adjacent maxima

For $i\in I$ and $k\in E$ put
$$
 U_{ki}=g_{i-k-1}-g_{i-k},\quad
 V_{ki}=f_{i+k+1}-f_{i+k},\quad D_k=U_k+V_k.
$$

**Theorem.** Suppose every $k\in S$ is the difference of two indices of
$I$, allowing the same index twice at zero. If there is a vector
$b\in\mathbb R^I$ with $D_k b<0$ for all $k\in E$, some finite
dyadic subdivision strictly lowers the maximum. The height changes can be
arbitrarily small. Conversely, the difference condition is necessary for any
strict improvement preserving the coarse-cell means. A finite step profile
locally minimizing against all such refinements and satisfying the difference
condition must have nonempty $E$ and numbers $\lambda_k\ge0$ with
$\sum_{k\in E}\lambda_k=1$ and $\sum_{k\in E}\lambda_kD_k=0$.

**Proof.** Write the new height as $f+\delta h$. On cell $i$, let
$h_i(s)=h(i+s)$, $H_i(s)=\int_0^s h_i(r)\,dr$, so $H_i(0)=H_i(1)=0$.
Take $h_i=0$ outside $I$. For $0\le s\le1$, direct expansion gives
$$
 C_{f+\delta h}(k+s)=C(k+s)+\delta L_k(s)-\delta^2R_h(k+s),\qquad
 R_h(t)=\int h(x)h(x-t)\,dx,
$$
$$
 L_k(s)=U_k H(s)+V_k H(1-s).
$$
Indeed the $h(x)g(x-t)$ integral on cell $i$ changes the coefficient of
$H_i(s)$ from $g_{i-k}$ to $g_{i-k-1}$. In the $f(x)h(x-t)$ term
the split occurs at $1-s$ on cell $i$ of $h(x-t)$, with coefficients
$f_{i+k}$ then $f_{i+k+1}$. The minus sign gives $V_k$ as stated.
These formulas define $U,V$ also for other integer $k$. All aligned
first variations vanish. For $k\in S$ without an interior pair, the
aligned $R_h(k)$ vanishes as well, proving necessity.

Let $p=1$ on the first half-cell and $p=-1$ on the second. Its primitive
$P(s)=\min(s,1-s)$ is symmetric. Define
$$
 h_i(s)=b_ip(s)+Aq_N(s),\quad i\in I.
$$
Here $N\ge3$ is an integer and $q_N$ alternates $+1,-1$ on
intervals of width $2^{-N}$ inside the central half-cell. It vanishes
elsewhere. Each central quarter contains an even number of intervals.
Hence $\int q_N=\int p q_N=0$, $\int q_N^2=1/2$, and its primitive
$Q_N$ vanishes outside the central half and satisfies
$\|Q_N\|_\infty\le2^{-N}$. It follows that
$$
 R_h(k)=\sum_{i,i-k\in I} b_i b_{i-k}
       +\tfrac12 A^2\,\#\{i:i,i-k\in I\}.
$$
Choose $A$ large enough to make this positive for all $k\in S$.
On any plateau the $b_ip$ contribution to $L_k(s)$ is
$(D_k b)P(s)$. For $s\in[1/4,3/4]$ this is bounded above by
$D_k b/4<0$. The remaining linear contribution is bounded in absolute
value by $A2^{-N}(\|U_k\|_1+\|V_k\|_1)$, and vanishes outside the
central half. Choose $N$ large enough that all plateau interiors have
$L_k(s)<0$. For $E=\varnothing$ take $b=0$ and omit this step.

At old active knots the change is strictly negative of order $\delta^2$.
At the finitely many refined knots inside old plateaus the negative linear
coefficient dominates for small $\delta>0$. All other refined knots have
strict initial slack. Feasibility follows from finiteness of $I$ and
boundedness of the chosen perturbation. Linear interpolation gives strict
descent on the entire line. Separation of the convex hull of the finitely
many rows $D_k$ from zero gives the alternative with weights $\lambda$.
This proves the theorem.

In fact the row test characterizes when a mean-preserving direction can
make the first variation negative throughout every open plateau. Sufficiency
uses $h_i=b_ip$ alone. Necessity follows on integrating the first variation
over $s$, giving $D_k\int_0^1 H(s)\,ds<0$. A plateau with $D_k=0$
can still descend at second order, as the twelve-cell example below shows.

## Plateau averages and an obstruction for one common waveform

For a bounded perturbation as above define
$$
 \Omega_{ij}=\int_0^1 h_i(s)H_j(s)\,ds,\qquad
 B_d=\sum_{i-j=d}\Omega_{ij}.
$$
Integration by parts gives $\Omega_{ij}=-\Omega_{ji}$, so
$B_{-d}=-B_d$. There is an exact identity
$$
 \int_k^{k+1} R_h(t)\,dt=B_k-B_{k+1}.
$$
Indeed, setting $x=i+u, y=j+v, t=x-y$, the part with $i-j=k$
integrates over $v\le u$ and contributes $\Omega_{ij}$. The part with
$i-j=k+1$ integrates over $v\ge u$ and contributes
$-\Omega_{ij}$, since $H_j(1)=0$.

Whenever the dual weights in the theorem exist, every perturbation of the
form $h_i(s)=a_i\phi(s)$ with a single bounded zero-mean waveform
preserves the weighted average $\sum_{k\in E}\lambda_k\int_k^{k+1}C(t)\,dt=M$
at every feasible amplitude. The integrated linear term cancels by the
weighted row relation, and every $\Omega_{ij}=0$ because the two primitives
are proportional. Consequently no such perturbation strictly improves the
supremum, even with arbitrarily many subcells.

The difference condition alone does guarantee simultaneous strict descent at
all old active knots **and in the mean on every old plateau**. To see this,
require $\int_0^1 H_i=0$ for each $i$ so all integrated linear terms
vanish. For each distinct positive magnitude $d=|k|, k\in S$, choose one
free pair with $i-j=d$, prescribe $\Omega_{ij}=-d$, and set all other
independent entries to zero. Then $B_k=-k$ for every $k\in S$, including
zero by skew symmetry. Thus $B_k-B_{k+1}=1$ on every active edge.

These prescriptions can be realized by step functions on a finite equal
grid. Assign disjoint rational subintervals of a cell to the chosen pairs.
On the first half of its interval, run the primitive coordinates
$(H_i,H_j)$ round the polygon
$(0,0),(1,0),(1,1),(0,1),(0,0)$ with equal segment durations. On the
second half run the negative of that polygon. Both primitive integrals vanish,
and $\int H_i'H_j=-2$ over the slot. Rescaling one coordinate produces
the prescribed value. Different slots give zero cross integrals. In a spare
rational interval add the same nonzero piecewise linear primitive to all free
coordinates, taking first a positive tent then an equal negative tent so its
integral is zero. This leaves every $\Omega_{ij}$ unchanged. Multiplying
the common tent pair by a sufficiently large constant makes $R_h(k)>0$ at
every old active knot by the free-pair hypothesis and disjointness of slots.
Differentiating the primitives gives bounded step functions. At sufficiently
small amplitude the heights are feasible, the scores at the old knots drop,
and each old plateau average drops by $\delta^2$ in unit-cell coordinates.
This construction controls averages. A subcell maximum may exceed the old
maximum without an additional pointwise argument.

## Two exact trisections

In both examples all cell indices start at 0. Values below are normalized to
the interval of length 2. For $n$ equal cells with heights $x_i/d$, the
score at lag $k$ is $2\sum_i x_i(d-x_{i-k})/(nd^2)$, with summation
restricted to pairs of indices in range.

**Six cells.** Take $f=(0,2,2,3,2,0)/3$. Its active lags are
$-2,-1,1,2,3$, and on free coordinates $1,2,4$ the rows
$3D_{-2},3D_1,3D_2$ are $(1,1,4),(-2,1,1),(-1,-5,0)$.
The strict row test holds with $b=(1,1,-1)$.

Every mean-preserving bisection has the form $h_i=(a_i,-a_i)$. To
improve the three old active magnitudes, the three pairwise products of
$a_1,a_2,a_4$ must be positive since each lag has a unique free pair.
Thus all three amplitudes have the same strict sign. With positive
amplitudes $D_{-2}a>0$, and with negative amplitudes $D_2a>0$.
At the corresponding plateau midpoint,
$L_k(1/2)=D_ka/2>0$ and
$R_h(k+1/2)=-[R_h(k)+R_h(k+1)]/2<0$. Both terms increase the score.
For the autocorrelation identity, the two half-cell overlaps at this shift
pair opposite signs, one with coarse lag $k$ and one with lag $k+1$.
Thus every feasible bisection fails at arbitrary amplitude. Trisecting each
coarse cell and adding, on the three free cells respectively,
$(2,-2,0),(1,-2,1),(0,-2,2)$ divided by 21 reduces
$11/27=1617/3969$ to $1616/3969$, attained at fine lag 7.

**Twelve cells.** Take
$$
 f=(0,0,1,0,2,1,1,0,2,1,2,2)/2.
$$
The only maximizing interval is $[3,4]$ in unit-cell coordinates. On free
indices $2,5,6,9$, $2U_3=(0,1,-1,0)=-2V_3$. Thus $D_3=0$.
Every common-waveform perturbation preserves the average over this whole
plateau and hence fails to improve the supremum. Both active lags occur
between free cells. Trisect and add $h/16$, using the following three
entries of $h$ in each free cell in order.
$$
 (-4,4,0),\quad (-2,0,2),\quad (1,0,-1),\quad (-4,4,0).
$$
At the four fine lags $9,10,11,12$ all first variations vanish
and the unweighted discrete sums $\sum_jh_jh_{j-t}$ all equal 4.
The peak stays on the same entire plateau and decreases from
$7/12=672/1152$ to $671/1152$. Bisection always uses one common
waveform, so three is the exact smallest equal subdivision factor in both
examples. Here a zero first-order row still allows a strict second-order
improvement of the entire plateau.

Run `python3 plateau_verify.py` from this directory to verify all reported
active lags, rows, height constraints and maxima by exact sums. The examples
test the geometry of refinement. The values themselves are above Haugland's
published upper bound. His paper uses step densities for upper bounds, and
White develops a Fourier convex-programming approach to lower bounds.
[Haugland (2016)](https://arxiv.org/abs/1609.08000),
[White (2022)](https://arxiv.org/abs/2201.05704).
