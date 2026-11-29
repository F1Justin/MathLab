# The real-rootedness threshold for unordered set partitions

29 November 2026

Let $P_{n,j}(t)$ count all set partitions of $[n]$, giving weight $t$ to each block of size at least $j$. For every integer $j\ge1$,

$$
     P_{n,j}\text{ has only real zeros for every }n\ge0
                       \quad\Longleftrightarrow\quad j\le8 .
$$

The new assertion proved below is that **every** row at each of $j=6,7,8$ has exactly $\lfloor n/j\rfloor$ distinct negative roots. The threshold-five proof is available [separately](all_rows_five.md). At $j=1$ the polynomial is a Touchard polynomial, with a zero at the origin in positive degree. The results for $j=2,3$ are recorded by Alexandersson. Phase two proved [threshold four](../priority-frontier/partitions/all_rows_four.md) and [a nonreal row at every threshold from nine onward](../priority-frontier/partitions/every_threshold_from_nine.md). A fixed threshold can still have every sufficiently late row real-rooted, as proved in the [eventual-row theorem](../priority-frontier/partitions/fixed_threshold_rows.md). These are different orders of quantification. [Zhan's 2023 thesis](https://kurser.math.su.se/pluginfile.php/16103/mod_folder/content/0/2023/2023_K17_report.pdf) · [Alexandersson's original question](https://mathoverflow.net/questions/462360/set-partitions-with-big-blocks-real-rooted-polynomials) · [Small thresholds and antecedents](https://www.symmetricfunctions.com/realRootedOpenProblems.htm)

There is a probabilistic interpretation. In a uniformly chosen set partition, the count of blocks of size at least $j$ has the distribution of a sum of independent Bernoulli variables for every $n$ exactly when $j\le8$. Indeed its probability generating function is $P_{n,j}(t)/P_{n,j}(1)$. Every nonpositive root $r$ contributes the normalized factor $1-p_r+p_rt$ with $p_r=1/(1-r)$, and the converse follows by multiplying such factors. At $j=5,6,7,8$ the success probabilities are distinct and lie strictly between zero and one. This applies the classical factorization described by [Pitman](https://www.stat.berkeley.edu/~pitman/453.pdf).

## The coefficient and its phase

Put $m=j-1$, $A(z)=\sum_{h=1}^m z^h/h!$, $B=e^z-1-A$, and $E=A-xB-n\log z$. Then $P_{n,j}(-x)=n![z^n]\exp(A-xB)$. On the genuine upper saddle write $z=Re^{iq}=a+iy$. The [first-saddle theorem](../priority-frontier/partitions/exact_first_saddle.md) gives $0<q<\pi/j$, $q+y<\pi$, $E'(z)=0$. Its phase $\Theta=\Im E$ traverses $( -n\pi/j,0)$ strictly monotonically. At each $\Theta=-l\pi$ with $1\le l<\lfloor n/j\rfloor$ we prove sign $(-1)^l$. Together with the positive constant term and the leading sign $(-1)^{\lfloor n/j\rfloor}$, these signs exhaust the degree. This argument uses no assumption of row interlacing.

Use $N=4097$ for all three thresholds. The [finite-row verifier](../priority-frontier/partitions/check_small_threshold_rows.py) directly isolates the roots below $N$. Henceforth $n\ge N$. For $R<1/4$, repeat the [small-disk argument](sector_ranks.md) with $V=(j-1)!DB/z^j$, $D=z\partial_z$. The factorial series gives $|V-1|\le (1/24)/(1-1/24)$ and $|DA/n|\le e^{1/4}/(4N)$. Thus $w=z[V/(1-DA/n)]^{1/j}$ has $|w|<0.255$, its argument differs from $q$ by less than $0.02$, and $w^j=-n(j-1)!/x$ forces $\arg w=\pi/j$. The unique analytic sector saddle equals $z$. Since $(1+1/8)0.255<(1-1/8)j/13$, all these integer-phase cuts are covered by the small-disk sign theorem. If $n=jM+s$, its reciprocal-polynomial cut has index $M-l$. Multiplication by the sign $(-1)^M$ of $w^{n-s}$ gives $(-1)^l$ for the original polynomial.

## Middle radii below the large-real-part cut

For $1/4\le R\le9$ and $a<8$, use the [compact-circle proof at threshold five](all_rows_five.md#the-compact-circles). Its Gaussian replacement and tail estimates use $f(v)=A(Re^{iv})/n-(x/n)B(Re^{iv})-iv$. Only the arithmetic enclosures of derivatives and heights depend on $j$ here. The [circle verifier](check_circles_five.py) encloses $D^k B$ after dividing by $R^j/j!$. It uses the terms $h=0,\ldots,55$ with coefficients $j!(h+j)^k/(h+j)!$. After the rotation by $e^{ijv}$ the tail in each complex component is bounded by $2 j!(56+j)^3 9^{56}/(56+j)!<10^{-17}$ for $0\le k\le3$, by the successive term ratio.

For completeness put $u=1/n$ and $H=\Im[(1-uDA)\overline{DB}]$ at angle $q$. True saddles satisfy $H=0$ and $(uDA-1)/DB>0$. A positive real part of $DB$ excludes a box only if $u\Re DA<1$. Near zero the verifier may use that
$$
        H' = \Re[-uD^2A\,\overline{DB}-(1-uDA)\overline{D^2B}].
$$
A strict derivative sign throughout $[0,q_{\max}]$ and $H(0)=0$ exclude all positive roots there. The radius-dependent cutoff removes only boxes entirely in $a\ge8$. For the remaining angles the verifier proves the same core and remote inequalities as at threshold five, bounding the third derivative over eight subintervals of the Gaussian window. Every point of each parameter rectangle is either excluded by an exact necessary condition or covered by a sign estimate.

A [second compact-circle verifier](audit_circle_heights.py) works in $(R,q)$ coordinates and eliminates $1/n$. Set $b_0=R^j/j!$, $\gamma=1/(xb_0)$, $U=DA$, $V=DB/b_0$ and $L=\gamma\Re U-\Re V$. The two saddle equations are $\gamma\Im U=\Im V$, $L=n\gamma>0$. Thus $(N-\Re U)\gamma+\Re V\le0$, and the angular exponent divided by $n$ has harmonic weights $\gamma R^h/(Lh!)$ below $j$ and $-R^h/(Lb_0h!)$ from $j$ on. At $q=0$ the imaginary parts divided by $q$ use the sinc series. This proof uses 62 harmonics, a Gaussian window of half-width $3/50$, and a uniform normalized loss of at least $1/500$ outside that window ($3/2000$ for $j=8$ on $R\le2$). A box meeting the window boundary can certify the loss just on its exterior part by the local Taylor bound. Strict full-circle dominance supplies the height at any trial angle. At $N=4097$ the second method certifies 91, 97, 142 and 421 feasible boxes for thresholds five through eight. At threshold eight the first verifier runs from row 4500, where the second accepts 280 feasible boxes. The second verifier alone supplies the compact estimate on rows 4097 through 4499 of that threshold. The coefficient bounds, angular search and subdivisions are independent of the first verifier.

## The fold at every $a\ge8$

This includes every remaining radius $R>9$, since $y<\pi$. Set $p=1/a$, $Z=1+ipy$, $s=\sin(y)/y$, $L=\Im A'(z)/y$, and
$$
 K=\Re A'(z)+aL,\qquad d=(\cos y+a s)/K,\qquad Q=s-dL,\qquad \Lambda=xe^a .
$$
The two real stationary equations give $1+x=\Lambda d$, $\beta=1/\Lambda=d-e^{-a}>0$, and $n=\Lambda R^2Q$. Write $K_s=p^{m-1}K$ and $d_0=d/p^{m-2}=(s+p\cos y)/K_s$. Positivity of $K_s$ on the full rectangle is verified before use. We compactify $0\le p\le1/8$, $0\le y\le\pi$, including the corner at infinity.

Let $C=E''(z)/\Lambda=dA''(z)-e^{iy}+Q\bar z/z$. Set $\eta=\sqrt{\beta/y}$, $k=\eta/y$. Taylor expansion at the saddle gives
$$
 \frac{E(z+b)-E(z)}{\Lambda}=Cb^2/2+b^3G(b),
$$
$$
 G(b)=d\sum_{h=3}^{m}\frac{A^{(h)}(z)b^{h-3}}{h!}
 -e^{iy}\frac{e^b-1-b-b^2/2}{b^3}
 -\frac{pQ\bar Z}{Z^2}\frac{\log(1+w)-w+w^2/2}{w^3},\qquad w=pb/Z .
$$
At $b=-iy$ this yields $\Theta k^2=\Im(C/y)/2-\Re G(-iy)$. Direct interval bounds for that right-hand side give $k<0.62$ at every required integer phase. The cancellation-free real and imaginary parts used for $C/y$ are
$$
 y\left[\frac{s-\cos y}{y^2}
 +d\frac{\Re A''(z)-L}{y^2}-\frac{2Qp^2}{1+p^2y^2}\right],\qquad
 d\frac{\Im A''(z)}{y}-s-\frac{2pQ}{1+p^2y^2}.
$$
These polynomial quotients have removable singularities. To see the divisibility explicitly put $T=p^2y^2$ and $R_h=\Re Z^h$, $I_h=\Im Z^h/(py)$. Then $K_s=\sum_{h=0}^{m-1}p^{m-1-h}(R_h+I_h)/h!$. In the curvature correction the coefficient of $T^b$ in $R_h-I_{h+1}/(h+1)$ is $(-1)^b\binom h{2b}2b/(2b+1)$, with zero constant term. The factor $d A^{(h)}(z)$ for $h\ge3$ is $d_0\sum_{b=0}^{m-h}p^{m-2-b} Z^b/b!$. All evaluations now have nonnegative powers of $p$. The [exact symbolic audit](audit_remaining_folds.py) expands the original polynomials independently and checks these identities.

The local path uses $D=v-y$, $0\le v\le6$ and $b=iD-\delta\operatorname{sgn}(D)\min(|D|,(2-|D|)_+)$ with $\delta=(1-y/2.8)_+/2$. The proof of the [tilted integral bounds](all_rows_five.md) applies with the new $C,G$. In detail the first interval cover bounds the real exponent by $-(D/\eta)^2/40$. Writing $S=D/\eta$, $W=b/\eta$, the second proves a lower sum greater than $1/2$ for the real part of
$$
       \frac{1+i\delta\sigma}{Z+pb}
       \exp\bigl((C/y)W^2/2+k W^3G(b)\bigr)
$$
on $-12\le S\le12$. Here $\sigma=1,-1,0$ on the three consecutive ranges of $|D|$ separated by 1 and 2. The program imposes $\beta=y^3k^2$, includes zero on bins meeting $v=0$, and checks $y+12\eta<6$ on every nonempty accepted box. The omitted tails cost less than $0.11$ in the normalization $a/\eta$, as in the threshold-five proof. The following estimate keeps the closing error below $0.28$.

## Uniform bounds on the closing pieces

From $a+6i$ return horizontally to $\xi+6i$, $\xi=\sqrt{R^2-36}$, then follow the circle to $-R$. We have $|z'|\ge R$, so the logarithmic term can only decrease the real exponent. The total logarithmic length is at most $\pi+1$. Write $\rho=R/a$, $X=\xi/a$, $J=(36-y^2)/(1+X)$, so $a-\xi=pJ$. A sufficient lower bound for the exponent loss *after division by* $\Lambda$ is either

$$
      0.4p+0.1d_0p^{m-4}\quad\text{or}\quad
      \beta\log\!\left(\frac{(\pi+1)\sqrt\pi}{0.28p\sqrt\beta}\right).
$$

The first implies loss at least $0.10a^2+0.4\Lambda/a$ before division, since $\beta\le d$. Maximizing $\sqrt\Lambda e^{-0.4\Lambda/a}$ bounds the normalized closing error by $0.20$. The second directly bounds $(\pi+1)a\sqrt{\Lambda y}$ times the closing exponential by $0.28$. For the second bound the program requires $p_{\min}>0$ and $0<\beta_{\max}<1$, where its right-hand side is increasing in $\beta$ and decreasing in $p$. A box can use either sufficient inequality.

On the horizontal segment put $\Re z'=at$ with $t=1-\lambda p^2J$, $0\le\lambda\le1$. The exact normalized polynomial loss $[\Re A(z)-\Re A(z')]/a^{m-2}$ is
$$
 F=\lambda J\sum_{h=1}^m\frac{p^{m-h}}{h!}\sum_{b=0}^{h-1}t^b
       +V(6,t)-V(y,1),
$$
$$
 V(v,t)=\sum_{h=2}^m\sum_{k=1}^{\lfloor h/2\rfloor}
 \frac{(-1)^{k+1}}{h!}\binom h{2k} v^{2k}p^{m-h+2k-2}t^{h-2k}.
$$
Thus the upper bound for the signed change divided by $\Lambda$ is $-d_0F+\cos y-e^{-p\lambda J}\cos6$.

If the initial circular angle is below $\pi/m$, all the first $m$ cosines decrease up to $\pi/m$. The same lower polynomial loss works with $\lambda=1$. The exponential increase is at most $\cos y+e^{-pJ}$. Put $b=1.29$ when $y\ge2$, otherwise $b=2$. Then $1+\cos y\le b s$, $1-e^{-pJ}\ge6.4p$ for $a\ge8$, and $s=d_0K_s-p\cos y$. The verified inequality $F>bK_s+0.1p^{m-4}$ implies the first sufficient bound above. Indeed the net loss is at least $0.1d_0p^{m-4}+(6.4+b\cos y)p\ge0.1d_0p^{m-4}+4.4p$. This form handles $p\to0,\ y\to\pi$ without subtracting two vanishing quantities.

On the far circular arc $\pi/m\le v\le\pi$ the normalized polynomial loss is $F_v-y^2H$, where
$$
 F_v=\sum_{h=1}^m\frac{p^{m-2-h}\rho^h(1-\cos hv)}{h!},\qquad
 H=\sum_{h=1}^m\frac{p^{m-h}}{h!}\frac{\rho^h-\Re Z^h}{p^2y^2}.
$$
In $H$ use $(\rho^h-1)/(\rho^2-1)=\sum_{b<h}\rho^b/(\rho+1)$ and the binomial expansion of $\Re Z^h$. For the two negative powers in $F_v$ substitute $1/p_{\max}$ for $1/p$ in the nonnegative terms. The exponential increase is at most $\cos y+\exp[(\rho\cos v-1)/p]$. On boxes bounded away from $p=0$ we also use the actual term $-\exp[(\rho\cos v-1)/p]\cos(\rho\sin v/p)$ in place of its absolute bound. On every accepted box $\rho\cos v-1<0$, so a uniform upper bound remains available all the way to $p=0$. These tests prove the asserted closing estimates throughout the parameter domain.

The reflected closed contour has winding one. Since $1/2-0.11-0.28>0$, the normalized upper integral has positive real part at each required integer phase. This gives the remaining signs and proves the theorem.

### A direct bound at infinity

All the closing pieces admit an analytic bound for $a\ge1024$, including $m=4$. First, $K=\sum_{h=1}^m\Im z^h/[y(h-1)!]>0$ because $m q\le7\arctan(\pi/8)<\pi$. In $KQ=s\Re A'(z)-\cos(y)L$, the term from $z^k/k!$ is $R^k\sin(y-kq)/(yk!)>0$, since $kq\le6y/8<y$. The near-arc reasoning above applies to any closing point $w$ for which $p^{m-2}\Re(A(z)-A(w))\ge2K_s+0.1p^{m-4}$. On the horizontal piece its exponential term has favorable sign, and on the circular pieces $\Re w\le\xi$.

Set $V_h=p^{m-h}\rho^h/h!$. A geometric sum gives $\sum_h V_h\le \rho^m/[m!(1-mp)]<1.01/m!$. Hence $K_s\le\sum_h h^2V_h\le1.01m^2/m!$ by $\sin(hq)\le h\sin q$. The normalized saddle deficit $S=p^{-2}\sum_h V_h(1-\cos hq)$ is below $5m^2/m!$ since $q\le py$. For $\pi/m\le v\le\pi$,

$$
   (1-\cos mv)+(1-\cos((m-1)v))
       \ge 2(1-\cos(v/2))\ge 2(1-\cos(\pi/14))>1/20 .
$$

The two weights $V_m,V_{m-1}$ are at least $mp/m!$. Consequently $F_v-S\ge(m/(20p)-5m^2)/m!>2K_s+0.1p^{m-4}$. Here $S=y^2H$ in the earlier notation. On the horizontal segment $\Re A'(t+6i)>0$ for $\xi\le t\le a$, since $(m-1)\arctan(6/\xi)<\pi/2$. The polynomial loss is smallest at $a+6i$. For $0\le t\le6$, $\Re A''(a+it)\ge0.99a^{m-2}/(m-2)!$ by the top term and positivity of all other terms. Integrating first from $0$ to $u$ for $\Im A'(a+iu)$ and then from $y$ to $6$ gives normalized loss greater than $12/(m-2)!>2K_s+0.1p^{m-4}$. The near circular arc inherits the bound at its join by angular monotonicity. The [scalar verifier](check_remaining_folds.py) checks the constants at $p=1/1024$ for each $m=4,5,6,7$; the inequalities improve as $p$ decreases. The [rational audit](audit_remaining_folds.py) also obtains these constants using $157/50<\pi<22/7$, $1-z^2/2\le\cos z\le1-z^2/2+z^4/24$ for $0\le z\le1$, and $\arctan z\le z$. This second proof needs no interval subdivision at the noncompact endpoint.

A model referee independently rederived the losses and proposed the last-two-degree and horizontal positivity argument for $a\ge4096$ at $m=5,6,7$. Its review used the mathematical definitions and did not execute the programs. The calculation here reduces that cutoff to 1024, includes the quartic case and overlaps the full interval proof.

The choice of the return path matters. For $j=6$, take $a=6$, $n=336$, $q_*=(690-n)/(6-ne^{-a})$, $\rho_*=\sqrt{a^2+4\pi^2}$ and $w=1+i\sqrt{\rho_*^2-1}$. For $\mathcal H(z)=A(z)-q_*e^{z-a}-n(1-q_*e^{-a})\log(z/a)$ we have $\mathcal H'(a)=0$ and $\Re\mathcal H(w)-\mathcal H(a)>120$. The point $w$ lies on the circular return beginning at $a+2\pi i$. A separate research API supplied this obstruction to that alternative contour. The [fold verifier](check_remaining_folds.py) checks the strict comparison directly.

## Certificates and scope

| Threshold | Circle boxes (first row) | Harmonic boxes (first row) | Horizontal / near / far | Envelope | Positive core |
|---|---:|---:|---:|---:|---:|
| 6 | 2,588 (4097) | 97 (4097) | 454 / 17 / 3,513 | 1,354 | 280 |
| 7 | 6,084 (4097) | 142 (4097) | 1,055 / 14 / 7,016 | 2,046 | 292 |
| 8 | 9,204 (4500) | 421 (4097) | 4,333 / 27 / 36,134 | 3,464 | 354 |

Run the following in the directory containing this note, with python-flint 0.9.0 and SymPy. Change the threshold argument to 6 or 7 for the other two cases and set the first circle row to 4097. The fold verifier was also run with <code>--bins 32 --precision 128</code>. Halving the quadrature mesh and increasing the working precision gave 259, 283 and 339 positive core boxes respectively.

~~~sh
python3 ../priority-frontier/partitions/check_small_threshold_rows.py 8 4096
python3 sector_ranks.py
python3 audit_remaining_folds.py
python3 check_circles_five.py 8 --first-row 4500
python3 audit_circle_heights.py 8 --first-row 4097
python3 check_remaining_folds.py 8
~~~

The same compactified fold verifier also works at $j=5$ over the entire range $0<y<\pi$. It accepts 253 horizontal, 5 near and 2,148 far closing boxes, 1,064 envelope boxes, and 303 positive core boxes (279 on the half-width mesh). This gives a second treatment of the quartic folding and closing pieces, using the same quadrature machinery and a different closing estimate.

[PartitionClassification.lean](PartitionClassification.lean) proves the near-arc lower bound with coefficient $4.4$, the conversion of normalized loss into the unscaled exponent, and the implication from a full set of separated negative sign brackets to splitting over $\mathbb R$, simple roots and strict negativity. Run <code>lake env lean ../research/phase-three/PartitionClassification.lean</code> in the repository’s <code>formal</code> project with its pinned mathlib and Lean 4.35.0. The three declarations use the standard axioms <code>propext</code>, <code>Classical.choice</code> and <code>Quot.sound</code>. The analytic estimates and bracket hypotheses are supplied by the proof and the Arb verifiers.

The integer recurrence certified every admissible row gap through row 4096 at thresholds five, six and seven, and through row 6000 at threshold eight. The last run is reproduced by replacing 4096 with 6000 in the finite command. In particular it independently checks the transition from the finite to the analytic region, with 1904 overlapping rows at threshold eight. The analytic sign argument proves the unrestricted simple-root assertion. A proof of interlacing at every row of thresholds five through eight remains open here. The asymptotic first-saddle work of Alexandersson, the earlier project results, the threshold-five quartic derivation, and the new normalized polynomial and closing estimates have distinct roles in the proof. Derivation and computation were AI-led. These continuum contour certificates have not been formalized in Lean or independently reviewed by a human.

[Typeset manuscript](../../papers/partitions/threshold-classification.pdf) · [Standalone LaTeX source](../../papers/partitions/threshold-classification.tex)
