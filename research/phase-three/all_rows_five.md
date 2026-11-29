# All rows of the threshold-five set-partition polynomial are real-rooted

29 November 2026

**Theorem.** For each $n\ge0$, let $P_n(t)$ count all unordered set partitions of $[n]$, with weight $t$ for each block containing at least five elements. Then all $\lfloor n/5\rfloor$ zeros are simple, real and negative. Strict interlacing for each of the five row gaps has been checked up to row 4096. The unrestricted interlacing question is open here.

This answers the threshold-five real-rootedness part of [Alexandersson's question](https://mathoverflow.net/questions/462360/set-partitions-with-big-blocks-real-rooted-polynomials). It uses the previous [first-pair and full-circle dominance theorem](../priority-frontier/partitions/exact_first_saddle.md), the [outer sector proof](sector_ranks.md), and a quartic replacement for the [threshold-four fold argument](../priority-frontier/partitions/all_rows_four.md).

## What signs suffice

Let $A=\sum_{h=1}^4 z^h/h!$, $B=e^z-1-A$, $D=z\partial_z$ and $E=A-xB-n\log z$ for $t=-x<0$. Then $P_n(-x)=n![z^n]\exp(A-xB)$. At its genuine upper saddle write $z=Re^{iq}=a+iy$, $\Theta=\Im E(z)$. The first-pair theorem gives $0<q<\pi/5$, $0<q+y<\pi$, and a branch on which $\Theta$ strictly decreases from zero to $-n\pi/5$ with increasing $x$. We prove that $P_n(-x)$ has sign $(-1)^l$ at every test $\Theta=-l\pi$, $1\le l<\lfloor n/5\rfloor$. Together with the positive constant term and the sign of the positive leading coefficient at $t\to-\infty$, these signs exhaust the degree.

The [integer-row certificate](../priority-frontier/partitions/check_small_threshold_rows.py) covers $n\le4096$. Assume $n\ge4097$. For $R<1/5$, let $w=z[V(z)/(1-DA/n)]^{1/5}$ with $V=24DB/z^5$. The factorial series bounds $|V-1|\le(1/25)/(1-1/25)$ and $|DA/n|\le (1/5)e^{1/5}/4097$ imply $|w|<0.204$. The small logarithmic branch changes the argument by less than $0.02$. As $w^5=-24n/x$, this chooses $\arg w=\pi/5$. The root of the sector saddle equation is unique in $|z|<2/5$ on the small disk. Its phase therefore satisfies $\Im\Phi(w)=\Theta+n\pi/5$. Write $n=5m+s$. At the required test, $k=m-l\ge1$ and $\Im\Phi=\pi(k+s/5)$. This cut lies in the range of the small-disk proof since $(1+1/8)0.204<(1-1/8)5/13$. The factor $w^{n-s}$ has sign $(-1)^m$ on this ray, giving $(-1)^{k+m}=(-1)^l$ for $P_n$. The small-disk estimates apply at every $n\ge2000$, including above 10000.

## The compact circles

For $1/5\le R\le9$ with $a<8$, put $u=1/n$, $\tau=x/n$ and

$$
       f(v)=u A(Re^{iv})-\tau B(Re^{iv})-iv,\qquad C_0=-f''(q).
$$

The exact saddle gives $f'(q)=0$, $\tau=(uDA(z)-1)/DB(z)>0$ and $\Re C_0>0$. Take $h=1/16$, let $M$ bound $|f'''|$ for $|v-q|\le h$, and put $\kappa=\Re C_0-Mh/3$. Both the true real exponent difference and its quadratic approximation are at most $-\kappa(v-q)^2/2$ there. At integer phase the Gaussian main term on the upper semicircle, normalized by $\sqrt{n|C_0|/(2\pi)}$, has real part $\cos(\arg C_0/2)>1/\sqrt2$. Its errors from the cubic remainder and omitted Gaussian tail sum to at most

$$
 E_c=\sqrt{\frac{n|C_0|}{2\pi}}
 \left[\frac{4M}{6n\kappa^2}
       +\frac{2e^{-n\kappa h^2/2}}{n\kappa h}\right].
$$

The integral of $|v-q|^3$ against the Gaussian gives the first term. This estimate uses $|e^v-e^w|\le|v-w|\max(e^{\Re v},e^{\Re w})$. For any fixed trial angle $q_*$, dominance gives $\Re f(q)\ge\Re f(q_*)$. On a portion of the complementary arc let $g$ be a lower bound for $\Re(f(q_*)-f(v))$. Our certificate checks, everywhere on both tails, with $N=4097$,

$$
     Ng>1/2,\qquad E_c(N)+\pi\sqrt{N|C_0|/(2\pi)}\,e^{-Ng}<0.70.
$$

Both error contributions decrease for $n\ge N$ with the enclosed parameters held fixed. Using the maximum tail bound and total length at most $\pi$ proves the sign.

The [compact-circle verifier](check_circles_five.py) covers $3/16\le R\le9$, $0\le u\le1/N$. On each parameter box it searches the *entire* angular interval $[0,81/128]$ containing $[0,\pi/5]$. An interval is discarded if $\Re DB>0$ or $\Im((1-uDA)\overline{DB})$ excludes zero. The first test is valid since $DA(9)<N$. The first and last potentially feasible subintervals enclose every true saddle, including if extra candidates remain. Intervals with $a\ge8$ use the next proof. At $R\le2$ all $D^k B$ are divided by $R^5/120$. The resultant power series keep 26 terms. For $0\le k\le3$ the tail is at most $2\cdot120\cdot31^3 2^{26}/31!<10^{-19}$. The factor used with the normalized derivatives is computed from the same stationary quotient. The run accepts 11,875 parameter boxes. A second 128-bit computation covered the same interval using $N=4000$, a different angular grid, and core radii $1/15$ up to $R=8$ and $1/17$ above it. All trigonometric, polynomial, division and exponential tests use outward-rounded balls.

## Closing the contour for $a\ge8$

Write $s_0=\sin(y)/y$, $L=1+a+a^2/2-y^2/6$ and

$$
 K=1+2a+3a^2/2+2a^3/3-(1/2+2a/3)y^2,\quad
 d=(\cos y+a s_0)/K,\quad Q=s_0-dL,\quad
 \Lambda=xe^a,\quad \beta=1/\Lambda .
$$

Separating real and imaginary parts of $E'=0$ gives $1+x=\Lambda d$, $\beta=d-e^{-a}$ and $n=\Lambda R^2 Q$. In particular $d>0$ and $0<Q\le s_0$. Also $2/3\le K/a^3<0.889$ follows by expanding with $a\ge8$, $0\le y\le\pi$.

Start on the real axis. Use a vertical segment to $a+6i$, then a horizontal segment to $\xi+6i$, $\xi=\sqrt{R^2-36}$, then the radius-$R$ circle to $-R$. Reflecting gives a coefficient contour with winding one. The positive-axis start may move within the right half-plane in the deformation used below. On both closing pieces we have

$$
              \Re(E(z')-E(z))\le -0.10 a^2-0.4\Lambda/a.                 \tag{1}
$$

Indeed $|z'|\ge R$. On the horizontal segment the polynomial loss $\Re(A(z)-A(z'))$ is at least $9\xi^2+18\xi-36-(1+a+a^2/2)y^2/2$, by direct expansion. This exceeds $1.33a^2$ for $y\ge2$, using $\xi^2\ge a^2-32$, and $2.64a^2$ for $y\le2$, using $\xi^2\ge a^2-36$. These bounds persist on the circle up to $\pi/4$ where the four cosines decrease. On these pieces the exponential increase is at most $\Lambda(e^{\xi-a}+\cos y)$, using $\cos 6>0$ on the horizontal part. With $b=1.29$ for $y\ge2$ and $b=2$ otherwise, $1+\cos y\le b s_0$ and $a(1-e^{\xi-a})\ge a(1-e^{-13/a})>6.4$. Hence the increase is at most $(1+x)bK/a-(6.4-b)\Lambda/a$. Together the inequalities give (1).

On the remaining circle, $e^{R\cos v-a}<0.15$ for $\pi/4\le v\le\pi$. We use
$$
 A(R)-\Re A(z)\le0.45a^2 y^2,\qquad A(R)-\Re A(Re^{iv})>1.70a^2 .
$$
For the first bound the four contributions are at most $y^2/(2a),y^2,(3R/2+3a)y^2/6,a^2 y^2/3$. For the second, outside distance $0.30$ of $\pi/2,\pi$, the quartic term gives $64(1-\cos1.2)/24$ after normalization. Near $\pi$ use the cubic term. At distance in $[l,h]$ of $\pi/2$, bound the normalized loss below by $64(1-\cos4l)/24+8(1-\sin3h)/6+(1+\cos2h)/2$, splitting the interval at $0.11,0.20$. Finally with $p=1/a$ and $k_0=K/a^3$ a one-variable interval cover verifies, uniformly in the indicated ranges of $p,k_0$,
$$
 (0.45 y^2-1.60)(s_0+p\cos y)+(0.20+\cos y)k_0<0 .
$$
Use $da^2=(s_0+p\cos y)/k_0$; the exponent loss is at least $0.10(1+x)a^2+0.05\Lambda$, which gives (1). [Scalar and fold verifier](check_fold_five.py)

## The vertical Gaussian, $2\le y<\pi$

Let $C=E''(z)/\Lambda=d A''(z)-e^{iy}+Q\bar z/z$. At every $y>0$,
$$
 C/y=y\left[(s_0-\cos y)/y^2-d/3-2Q/R^2\right]
       +i\left[(1+a)d-s_0-2aQ/R^2\right].                           \tag{2}
$$
For $y\ge2$ we have $d\le1.5 s_0/a^2<0.684/a^2$, $\Lambda>93$, $\Re C>0.78$, $|C|<1.55$ and $\Im C<0$. For the real bound use $s_0-\cos y>0.86$, $y\sin y<2$ and (2). For the modulus use $|A''|-L\le(2/3+1/16)y^2$ and $Q=s_0-dL$. On $a+iv$, $0\le v\le6$, the third derivative divided by $\Lambda$ has modulus at most $1+0.684(1+\sqrt{a^2+36})/a^2+2(0.456)(1+\pi^2/a^2)/a<1.27$.

For $|v-y|\le h=3/4$ the true real exponent difference and its quadratic approximation are at most $-\Lambda\kappa(v-y)^2/2$, $\kappa=0.46$, since $0.78-1.27h/3>\kappa$. Outside the core the same bound holds with $h^2$ replacing $(v-y)^2$. In fact the vertical real phase at $s=v^2$, up to a constant, is
$$
 (1+x)[-(1+a+a^2/2)s/2+s^2/24]-\Lambda\cos\sqrt{s}-(n/2)\log(a^2+s).
$$
Its second derivative divided by $\Lambda$ is at most $d/12-1/(4\pi^2)+(a^2+\pi^2)Q/(2a^4)<0$ up to $s=\pi^2$. Here $(\sin v-v\cos v)/v^3$ decreases to $1/\pi^2$ by its integral representation $\int_0^1 t^2\operatorname{sinc}(vt)\,dt$. The critical point is $y^2$. From $v=\pi$ to 6 the real phase decreases term by term. This proves both tail estimates.

Normalize the upper integral of $e^{E(z')-E(z)} dz'/(iz')$ by $a\sqrt{\Lambda|C|/(2\pi)}$. The Gaussian gives $(a/z)e^{-i\arg C/2}$, with real part greater than $0.65$. The cubic remainder, the amplitude derivative bounded by $1/8$, and the two tails have combined error at most
$$
 \sqrt{\frac{\Lambda|C|}{2\pi}}
 \left[\frac{4(1.27)}{6\Lambda\kappa^2}
 +\frac{2}{8\Lambda\kappa}
 +\left(6+\frac{2}{\Lambda\kappa h}\right)e^{-\Lambda\kappa h^2/2}\right]<0.25 .
$$
The prefactor is below $\sqrt\Lambda/2$ and the upper bounds decrease above 93. On the closing pieces $\int |dz'/z'|\le\pi+1$. Maximizing $\sqrt\Lambda e^{-0.4\Lambda/a}$ in (1) bounds the normalized closing error by $(\pi+1)a\sqrt{a/(0.8e)}e^{-0.10a^2}/2<0.055$. The positive real part proves the sign at integer phase.

## Tilted integration through the fold, $0<y\le2$

Set $Z=1+ipy$, $\eta=\sqrt{\beta/y}$, $k=\eta/y$. For a displacement $b$ set $w=pb/Z$. Taylor expansion at stationarity gives
$$
 \frac{E(z+b)-E(z)}{\Lambda}=Cb^2/2+b^3 G(b),
\qquad
 G(b)=d[(1+z)/6+b/24]
 - e^{iy}\frac{e^b-1-b-b^2/2}{b^3}
 - \frac{pQ\bar Z}{Z^2}\frac{\log(1+w)-w+w^2/2}{w^3}.
$$
The quotients at zero use their Taylor series. Taking $b=-iy$ gives $\Theta k^2=\Im(C/y)/2-\Re G(-iy)$. Since $d\le1.69/a^2$, $|\Im(C/y)|\le1.25$. At $-iy$ the three terms of $G$ have modulus at most $0.052,1/6,1/18$ by the integral exponential remainder and $|w|\le1/4$. Thus $|\Theta|\ge\pi$ implies $k<0.54$.

For $D=v-y$, $0\le v\le6$, tilt to $b=iD-\delta\operatorname{sgn}(D)\min(|D|,(2-|D|)_+)$ with $\delta=(1-y/2.8)/2$. The endpoint is again $a+6i$. Write $\omega=b/D$ by continuity. The verifier first certifies that the normalized real exponent is at most $-s^2/40$ for $s=D/\eta$. For $D=-yu$, $0\le u\le1$, the test is $\Re[(C/y)\omega^2/2]-u\Re[\omega^3G(b)]<-1/40$. For positive $D$ it checks $y(\Re[(C/y)\omega^2/2]+1/40)+D\Re[\omega^3G(b)]\le0$. These inequalities extend continuously to $p=0$ after writing
$$
 d=p^2\frac{s_0+p\cos y}{2/3+3p/2+2p^2+p^3-(2p^2/3+p^3/2)y^2}
$$
and cancelling negative powers of $p$ before interval evaluation.

Normalize the integral now by $a/\eta$. With $T=s\omega$, $H=(C/y)T^2/2+kT^3G(b)$, its local density is $\Re[(1+i\delta\sigma)e^H/(Z+pb)]$, where $\sigma=1,-1,0$ on $|D|<1$, $1<|D|<2$, $|D|>2$. On $[-12,12]$ the verified lower sum exceeds $1/2$. The program retains $0\le p\le1/8$, $0\le y\le2$, $0\le k\le0.54$ and the constraint $d-e^{-a}=y^3k^2$. Each interval bin has width $1/16$. Values below $v=0$ contribute zero, and a bin meeting that cutoff includes zero in its lower enclosure. Each surviving box independently proves the upper cutoff $y+12\eta<6$. The envelope closes on 460 boxes. Of the final integral boxes, 320 are empty by the constraint and 236 certify the positive lower sum. The previously certified envelope bounds $\Re H$ in these sums. The Taylor remainders are bounded for every accepted evaluation by $2\cdot7^{25}/28!$ for the exponential quotient and $(4/5)^{30}/[33(1-4/5)]$ for the logarithmic quotient.

The omitted tails cost at most $(16/15)\sqrt{5/4}(40/12)e^{-144/40}<0.11$, using the normalized amplitude bound on the tilted path. The closing pieces cost at most $(\pi+1)\sqrt\pi\,a\sqrt{a/(0.8e)}e^{-0.10a^2}<0.20$ by (1). Thus the normalized real part is positive. This handles all remaining large radii since $R>9$ and $y<\pi$ give $a>8$. Reflection of the upper contour turns its real part into the real coefficient with positive factor, and removing $e^{i\Theta}$ gives the required alternating sign. Degree saturation proves the theorem.

## Reproduction and attribution

Run these commands in this directory using Python with python-flint 0.9.0 and NumPy.

~~~sh
python3 ../priority-frontier/partitions/check_small_threshold_rows.py 5 4096
python3 sector_ranks.py
python3 check_circles_five.py
python3 check_fold_five.py
~~~

The first-saddle branch and strict dominance are inherited from phase two. The effective outer sector is documented separately in phase three. A commissioned reasoning API derived the quartic coordinates, the closing estimate and the sign for $y\ge2$. Its tilted core and compact circle criteria were conditional. The project implemented and ran both uniform certificates, rederived the derivative identities and independently checked the real-part estimates. The fold check also passed with 120-bit precision, half-width quadrature bins and a slightly enlarged parameter rectangle. The polynomial in this note sums over all unordered set partitions. Available results for ordered partitions and for partitions restricted to specified block sizes address different generating functions. The [problem catalogue](https://www.symmetricfunctions.com/realRootedOpenProblems.htm), [original discussion](https://github.com/PerAlexandersson/RealRooted/issues/1773), and [earlier Hexagon paper](https://hexagonmath.org/2611.01129v2) provide the prior-work record. This computer-assisted analytic proof has not been formalized in Lean or reviewed by a human.

A subsequent [classification proof](partition_classification.md) gives a second quartic closing estimate and checks the tilted contour across the full range $0<y<\pi$. Its separate harmonic certificate also covers the compact circles here.

[Typeset manuscript](../../papers/partitions/all-rows-five.pdf) · [Standalone LaTeX source](../../papers/partitions/all-rows-five.tex)
