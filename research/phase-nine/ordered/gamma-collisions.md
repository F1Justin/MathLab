# Three double roots in the Gamma row of degree 2046

For $n=18420,j=9$, the nonreal conjugate pair of the unordered partition polynomial becomes two negative simple roots at a unique parameter along an explicitly isolated two-root family. Two further parameter values exhibit the reverse local transition. The signs of the fold derivatives and the entire connection to the unordered pair are certified with integer and rational arithmetic.

Put $A=20{,}000{,}000, x=A/\kappa$, including the unordered endpoint $x=0$. With $S_8(z)=\sum_{i=1}^8z^i/i!, L=e^z-1-S_8, B=S_8+tL$, the row and the positive normalization are
\[
 R(x,t)=18420![z^{18420}](1-xB/A)^{-A/x},
 \qquad J(x,t)=e^{-2285}9^{18420}R(x,t)/18420!.
\]
At zero the generating function is $e^B$. Equivalently each partition with $b$ blocks receives weight $\prod_{r=0}^{b-1}(1+rx/A)$. Thus $R$ is a real polynomial in both parameters. Put $b_0=-482341158783/10^{12}, c=371/1000$, and write
\[
 G(x,v)=J(x,b_0+(v-cx)/10000).
\]

**Theorem 1.** For every $0\le x\le9$, $G(x,\cdot)$ has exactly two zeros counting multiplicity in $|v|<3/2$, with no zero on the boundary. There is precisely one $x_*$ in this interval where they coincide. They are a conjugate nonreal pair for $x<x_*$ and two simple negative marks for $x>x_*$. At $x=x_*$ there is one real root of multiplicity exactly two. Its parameters satisfy
\[
\begin{split}
8.5116815642519190&<x_*<8.5116815642521191,\\
2349711.96337950700&<\kappa_*<2349711.96337956222,\\
-0.48265844242343247615&<t_*<-0.48265844242343227614.
\end{split}
\]
In particular the full row fails real-rootedness for all $\kappa>\kappa_*$. The previously certified nonreal roots at $x=0$, centered at $b_0\pm 0.0000228694059i$ to within $10^{-12}$, belong to this disk. The nonvanishing boundary distinguishes their continuation among the other 2044 roots. The earlier original-row root count and disks are in [the unordered proof](../../../papers/editions/large-blocks/large-blocks.tex).

**Theorem 2.** The same row has distinct further folds in the following rational intervals. Directions are given as $x$ increases, equivalently as $\kappa$ decreases.

| $\kappa$ | $t$ | Local transition |
|---|---|---|
| $(625395.09283682162,625395.09283682554)$ | $(-0.48421238189462900306,-0.48421238189462880305)$ | two real roots become a nonreal pair |
| $(491206.37372709713,491206.37372709956)$ | $(-0.48299782987678924714,-0.48299782987678904713)$ | two real roots become a nonreal pair |

All three roots have multiplicity exactly two at the parameter shown. The two later boxes establish local transitions at their own marks. The proof of the first pair's isolation ends at $x=9$. An independent mark puts the first fold strictly inside the nonreal region of the full row. For every $8.50\le x\le8.52$, at $t=-48113/100000$, the certified ratio $(R_t)^2/(RR_{tt})$ is below $0.051$, with $RR_{tt}>0$. Thus another conjugate pair survives the recovery throughout a neighborhood of the fold. The sign test uses the same contour radii, the $-160$ angular pruning threshold and a single interval in $x$. See [the marker enclosure](neighbour-gap.json). At the other end, all 2046 roots of this row are simple negative whenever $0<\kappa\le2^{-4032}$ by the relative coefficient estimate and circle sign certificates in the adjacent-row proof. Connectedness for this specific row remains open. The [adjacent row](disconnected-shapes.md) has a disconnected full-row real-rooted set.

## Full-row counts inside the fold diagram

The complete row's number of nonreal conjugate pairs is nonmonotone in the shape. All 2046 roots are simple at each of these six rational samples.

| Shape $\kappa$ | Simple negative roots | Nonreal conjugate pairs |
|---:|---:|---:|
| [2,500,000](census-2500000.json) | 2040 | 3 |
| [2,349,700](census-2349700.json) | 2042 | 2 |
| [2,000,000](census-2000000.json) | 2040 | 3 |
| [1,000,000](census-1000000.json) | 2032 | 7 |
| [250,000](census-250000.json) | 2002 | 22 |
| [1](census-1.json) | 2046 | 0 |

In each replay the [width-nine recurrence](finite-width-recurrence.md) regenerates every original row coefficient through $n=18420$ with 7400-bit Arb enclosures. For each increasing positive dyadic $p$ in its input, the checker requires $R(-p)$ to alternate strict sign from $R(0)>0$. The final leading sign at negative infinity completes the indicated negative-root count. For each upper-half-plane rational disk with center $c$ and radius $r=10^{-12}$ it expands the original polynomial $R(c+rw)=\sum b_iw^i$ and checks $|b_1|>|b_0|+\sum_{i\ge2}|b_i|$. These disks and their conjugates are pairwise disjoint and have one zero each by Rouché. The finite sign intervals and the disks exhaust the degree; hence all counted zeros are simple. Graeffe iterations and Newton steps were used to propose the regions; neither transformation enters the acceptance conditions.

With python-flint installed, replay each sample from this directory, substituting its shape integer for $\kappa$ in both arguments. For example:

~~~sh
python3 -B phase_probes.py --shape 2349700 --verify census-2349700-probes.json.gz
~~~

## Isolating a double root

At a proposed center $(X,T)$, write $v=10000(t-T)$, taking $x$ derivatives at fixed $t$. In each closed rectangle of half-widths $h_x=10^{-13}$ and $h_v=10^{-12}$, the checker bounds $J_x>0$, $J_{vv}$ of constant strict sign, and $J_{xv}$. Let $m=\inf |J_{vv}|>0, s=\inf J_x>0$, $M_{ij}=\sup |J_{ij}|$, and let $p,d$ bound the absolute central values of $J,J_v$. The exact checks are
\[
 d+M_{xv}h_x<mh_v,\qquad
 p+h_v(d+M_{xv}h_x+M_{vv}h_v)<s h_x .
\]
The first inequality gives opposite strict signs of $J_v$ on the two horizontal edges, with orientation determined by $J_{vv}$. In each vertical slice there is a single critical point, real analytic in $x$ by the implicit function theorem. The second inequality gives opposite strict signs of $J$ on the two vertical edges, by first integrating $J_x$ on the center line and then $J_v$ within the slice. At the critical point the extremal value has derivative $J_x>0$, so it passes through zero exactly once. At the solution $J_{vv}\ne0$ gives order exactly two. A local Weierstrass factorization, or inversion of the analytic graph $x=x(t)$ given by $J_x\ne0$, proves two real simple roots on one side and a nonreal conjugate pair on the other. The absolute leading coefficient of the change in $t$ per square root of the change in $x$ is $10^{-4}\sqrt{2J_x/|J_{vv}|}$. Its enclosures for the three folds, in increasing $x$, are
\[
 (0.00004513784203741,0.00004513784203950),\quad
 (0.00010998256421610,0.00010998256421720),\quad
 (0.00011905384023510,0.00011905384023632).
\]
Only the first fold has $J_{vv}<0$, so it is the recovery as $x$ grows. A point Newton step proposes the final centers; every rectangle inequality is verified again with interval arithmetic at the new center. Exact run details are in [the fold certificate](fold-certificate.json).

## Fourier enclosures

Use the published 144-bit dyadic disk primitive and half-angle rotations on the $N=2^{17}$ grid from [the original square-error verifier](../../../papers/editions/large-blocks/check_laguerre_dyadic.py). Integration is on $|z|=9$. Denote $u=xB/A$, $d=L/(10000(1-u))$ and $f=e^{-2285}(1-u)^{-A/x}$. The formulas used at each node are
\[
\begin{split}
 f &=\exp\left(B-2285+B\sum_{m\ge1}\frac{u^m}{m+1}\right),\\
 D&=\partial_x\log f=\frac{B^2}{A}\sum_{m\ge0}\frac{m+1}{m+2}u^m,\quad
 q=\partial_x\log d=\frac{B}{A(1-u)},\\
 (f,f_v,f_{vv},f_x,f_{xv})&=(f,fd,f(1+x/A)d^2,fD,fd(D+q)).
\end{split}
\]
All the local derivatives in this display keep the center $T$ fixed. The sums are truncated at $m=15$. The disk for each sum is enlarged by $2/Q^{16}$ with $Q=200$ or $64$ after the node check $Q|u|<1$. For the reciprocal, the center of $1/w$ is computed by rationalizing the center of $w=1-u$. If $\Re w\ge3/4$ throughout the input disk, a radius $e$ expands by at most $16e/9$ before coordinate rounding. The checker uses $2e$ plus two last binary units.

For $|t|<0.53$, positive-coefficient comparison gives $|B|<6100$, $|L|<4500$ at radius nine and $|B|<16000$ at radius ten. For example $|B|\le 0.47S_8(9)+0.53(e^9-1)$. With $|x|\le43$, the gamma correction to the exponent on the larger circle is bounded by
\[
 |x|16000^2/(2(A-|x|16000))<300.
\]
The Fourier sum multiplying by the phase of degree $18420$ differs from $J$ by the higher coefficients of indices $18420+kN, k\ge1$. Cauchy on the larger circle bounds their sum by
\[
 \frac{e^{16000+300-2285}(9/10)^{18420+N}}{1-(9/10)^N}<2^{-130}.
\]
The strict comparison follows from $\log(10/9)>1/10$ and $N=131072$. The domains used below have margins of at least one in the scaled mark and in $x$ when derivatives are bounded this way. Cauchy for one derivative, one in each variable, or the second mark derivative costs at most a factor two. A common $2^{-96}$ covers these alias errors. For real parameters the lower semicircle supplies conjugate summands.

A dyadic angular block around index $k$ with all indices within $d_k$ of its center has radius inflation $63d_k/N$ on the circle, since $18\pi<63$. The program discards a block only when the whole disk satisfies $\Re(S_8+b_0L-2285)\le-110$ for the moving tube, or at most $-160$ for the three fold tests. For the tube's nodal values and their $x$ derivatives use the unit Cauchy disks about the $x$-node and $v=0$. The exponent shift from this baseline is bounded by
\[
 (10c+1)4500/10000+10\cdot6100^2/(2(A-10\cdot6100))<13.
\]
For the other two folds one can use $|x|\le43, |t-b_0|<0.0021$ with the unit Cauchy margins, giving exponent shift less than 51. Thus an omitted normalized value has modulus at most $e^{-97}$, and all relevant nodal mark coefficients and first $x$-derivatives have the same bound there by Cauchy. A factor two covers the local second derivative. The code charges $2^{-120}$ after averaging. All other nodes are integrated explicitly.

## Enclosing the complete moving tube

Let $a_k(x)=[v^k]G(x,v)$. At the moving real mark $t=b_0-cx/10000$, its nodal integrand is
\[
 f d^k \frac{\prod_{r=0}^{k-1}(1+rx/A)}{k!}.
\]
The moving $x$ derivative of this integrand multiplies it by
\[
 D-cd+k(q-cxd/A)+\sum_{r=0}^{k-1}\frac{r}{A+rx}.
\]
This formula remains valid termwise even if $d=0$, using the displayed polynomial product before differentiating. The verifier evaluates $a_0,\ldots,a_{22}$ at $x=m/15, 0\le m\le135$; for $8\le x\le9$ it also evaluates $a_k'$. The inverse Fourier normalization throughout is independent of $x,v$.

Here is an explicit analytic interpolation error. The discrete average of $|e^{S_8+b_0L-2285}|$ is certified at most $1/100$ over the full circle grid including discarded nodes. When $|x|\le14, |v|\le12$, the change of the exponent from this baseline has modulus at most
\[
 (14c+12)4500/10000+14\cdot6100^2/(2(A-14\cdot6100))<21.
\]
The discrete average bound, $e^{21}<2^{31}$, and the alias bound imply $|G|<M=2^{25}$. Cauchy in the mark gives $|a_k(x)|\le M12^{-k}$. For $|x|\le13$ the same bound holds for $a_k'(x)$, by Cauchy with radius one in $x$. For either chosen coefficient $h(x)$, every real $x\in[0,9]$ therefore admits the Cauchy bound $|h^{(16)}(x)|/16!\le M12^{-k}4^{-16}$, using the complex disk of radius four about $x$.

On each unit interval use degree-15 Lagrange interpolation at its 16 equally spaced nodes. Each real node function here has real values, so the real interpolation remainder applies. The product of the distances to the nodes is at most $15!/15^{16}$. Indeed for a point between successive nodes indexed $m,m+1$, the numerator after scaling by $15^{16}$ is at most $(m+1)!(15-m)!$. Thus the error for $a_k$ or $a_k'$ is bounded uniformly by
\[
 \frac{M15!}{12^k4^{16}15^{16}}.
\]
The checker converts the Lagrange basis into Bernstein coefficients by exact rational arithmetic, then uses four rounds of de Casteljau subdivision. The extrema of the interval Bernstein coefficients, enlarged by the last error, enclose the true functions throughout each of the resulting 144 closed $x$-intervals.

For $r\le3/2$ the mark-series tail after degree 22 has modulus at most
\[
 T(r)=M\sum_{k\ge23}(r/12)^k.
\]
Its second mark derivative is bounded by $T''(r)$; both expressions are evaluated as rational functions. The same $T$ applies to the moving-$x$ derivative on the final unit interval. The following statements give conservative decimal bounds for the rational inequalities actually checked:

- On each box $a_2<0$. At $r=3/2$, the sum of the bounds for all other terms, including $T(r)$, divided by $|a_2|r^2$ is at most $0.4400154023$. Rouché gives exactly two roots, and both ends of the real diameter have negative value.
- Bounding $G_{vv}$ by $2a_2+\sum_{k=3}^{22}k(k-1)|a_k|r^{k-2}+T''(r)$ shows $G_{vv}\le-m<-0.000033029847$ on the whole diameter, taking the separate bound $m$ in each parameter box.
- On $0\le x\le8$, concavity gives $G(x,v)\le a_0+a_1^2/(2m)\le-0.000003285480$ for every real $v$ in the disk. Both zeros must therefore be nonreal.
- On $8\le x\le9$ the unique critical point $v(x)$ lies in $|v|<0.0852157417<1/5$, since $|a_1|/m$ bounds its distance to zero and the derivative has opposite signs at $v=\pm1/5$. Throughout $|v|\le1/5$, the lower bound $a_0'-\sum_{k=1}^{22}|a_k'|(1/5)^k-T(1/5)$ exceeds $0.000031434311$. The unique maximum thus grows strictly with $x$. The first certified double-root box lies in this interior tube; for instance its moving $v$ satisfies $-0.016<v<-0.014$. At its $x_*$ this maximum is zero. Strict monotonicity, negative endpoint values and the two-root count give Theorem 1.

The boxwise calculations and uniform numerical bounds are recorded in [the moving-tube certificate](pair-tube-certificate.json). The proof associates an isolated cluster with a particular parameter transition without evaluating thousands of other roots. Classifying those exterior roots at intermediate values remains a different computation.

## Reproduction

From this directory run the two standard-library programs under ordinary Python, with assertions enabled. Both generate the Fourier grid and compute the enclosures anew.

```sh
python3 certify_fold.py --output fold-certificate.json
python3 certify_pair_tube.py --output pair-tube-certificate.json
```

[Shared dyadic Fourier code](gamma_fourier.py) · [Fold checker](certify_fold.py) · [Continuous isolation checker](certify_pair_tube.py)
