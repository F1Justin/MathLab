# Positive discrete cardinality weights at every deficit

Fix any \(d>k\ge0\). Write \(z=e^{2i\theta}\), \(c=(1+z)/2\) and view the finite terminal correction \(W_{d,k}\) as a polynomial in \(c\). All its degree-\(d\) Bernstein coefficients are nonnegative, increase with their \(c\)-index, and decrease weakly as the allowed cardinality \(k\) increases. The same coefficientwise comparisons in \(k\) hold for its first derivative in \(c\). At the central angle \(r=\cos\theta=0\), \(u=\sin\theta\), one has
\[
          0<\frac{\Im W_{d,k}}{ru}<2,\qquad
          \Re W_{d,k}>0\quad(d\ge2).                                \tag{1}
\]
The quotient is evaluated continuously. For each fixed \(d\) this gives all four strict terminal-group signs in a central angular neighborhood, simultaneously for every allowed cardinality and every positive selected density. At all sufficiently high actual ranks it gives the signs for every true node in a possibly smaller neighborhood and all selected densities, for nonempty feasible long-column selections.

## Replacing the signed Jacobi weight by sampling without replacement

Set \(D=d+1-k\) and \(Q(t)=P_k^{(D,0)}(1-2t)/P_k^{(D,0)}(1)\), as in the [finite disk identity](discrete-cardinality-disk.md). For \(0\le j\le d\), Rodrigues' formula and \(k\) integrations by parts give
\[
 I_j=\int_0^1Q(t)t^j\,dt
      =\frac{(D-j)_k}{(D+1)_k}\,B(j+1,k+1),\qquad
 \frac{I_j}{I_0}=\frac{(d-k)^{\underline j}}{d^{\underline j}}
                       \frac{j!}{(k+2)_j}.                            \tag{2}
\]
Here \(Q(t)=t^{-D}(d/dt)^k[t^{D+k}(1-t)^k]/(D+1)_k\); every boundary term vanishes, with power at least \(j+1\) at zero and at least one at one. This includes the zeros \(I_j=0\) for \(j>d-k\), and \(I_0=D/[(d+1)(k+1)]\).

Choose \(d-k\) available slots uniformly out of \(d\). Independently draw \(Y\sim{\rm Beta}(1,k+1)\), and mark each available slot with conditional probability \(Y\), independently given \(Y\) and the slots. The probability that \(j\) specified slots are all marked is exactly \(I_j/I_0\). Hence whenever \(j+m\le d\), \(\int Q(t)t^j(1-t)^m dt/I_0\) is the probability of the stated \(j\) marks together with \(m\) specified absences at other slots. This follows by expanding the absence indicators. The signed radial Jacobi measure thus acts as a positive functional on the degree-\(d\) Bernstein cone. Write \(q_m\) for the probability of no marks on the first \(m\) slots.

## A binomial walk representation

Condition on the [Poisson angle on the tangent disk](all-cardinality-disk.md) at radius \(v=\sqrt{1-t}\). The first coordinate of the disk point is \(1+v\cos\phi\). Its \(h\)-step factor obeys
\[
 \mathbb E[(v\cos\phi)^h\mid t]=(-1)^h\mathbb E(1-t)^{M_h},
 \qquad M_h=\max(B_h,h-B_h),\quad B_h\sim{\rm Bin}(h,1/2).
\]
In fact the Poisson kernel has Fourier coefficient \((-v)^{|l|}\) at mode \(l\). Expanding \(\cos^h\phi\) binomially gives the powers \(v^{h+|2B_h-h|}\) with the common sign \((-1)^h\). The finite disk test factor is \([c-(1-c)v\cos\phi]^d\). Expanding and using (2) therefore gives
\[
 W_{d,k}=\sum_{h=0}^d\binom dh c^{d-h}(1-c)^h\beta_h,qquad
 \beta_h=A\mathbb E(q_{M_h}-q_d),\qquad
                     A=\frac{d(d+1)}{(d-k)(k+1)}.                    \tag{3}
\]
The subtracted constant is correct since \(q_d=\mathbb E(1-Y)^{d-k}=(k+1)/(d+1)\) and \(Aq_d=d/(d-k)\). Coupling the binomials by successive coin flips makes \(M_h\) nondecreasing with increments zero or one. The Bernstein coefficients \(\beta_h\) are then nonnegative and nonincreasing with \(h\), i.e. nondecreasing in the index \(d-h\).

The normalized consecutive probability differences have the exact formula
\[
       A(q_m-q_{m+1})=
       \frac1d\sum_{a=0}^{d-1}(a+1)
          \frac{(d-k-1)^{\underline a}(d-m-1)^{\underline a}}
               {((d-1)^{\underline a})^2},\qquad 0\le m<d.           \tag{4}
\]
Indeed the total number \(S\) of marks satisfies \(\Pr(S=s)=(k+1)(d-k)^{\underline s}/[(d+1)d^{\underline s}]\) for \(0\le s\le d-k\), by its conditional binomial law and the beta integral. Given \(S=s\ge1\), the required next slot is marked with probability \(s/d\) and the designated \(m\) slots contain none of the other \(s-1\) marks with probability \((d-m-1)^{\underline{s-1}}/(d-1)^{\underline{s-1}}\). Multiplication by \(A\) and summation gives (4), including \(a=0\).

Every summand in (4) is nonnegative and nonincreasing in \(k\), and the \(a=0\) summand makes the total strictly positive. Thus (3) and
\[
     \beta_h-\beta_{h+1}=
       \mathbb E\big[\mathbf1_{M_{h+1}=M_h+1}\,A(q_{M_h}-q_{M_h+1})\big]
\]
give the claimed comparisons for \(W\) and its derivative by the elementary Bernstein derivative formula. Each latter difference is strictly positive since the walk has positive probability of increasing its maximum count. For \(d\ge2\), the walk has positive probability of \(M_d<d\), giving \(\beta_d>0\).

## The central true-node margin

At \(r=0\) one has \(c=0\), so \(\Re W=\beta_d\). As \(\Im c=ru\), the continuous imaginary quotient there equals \(d(\beta_{d-1}-\beta_d)>0\). Its maximum over \(k\) is at \(k=0\), by (4). For that unrestricted first-return sum the beta geometric identity gives
\[
 W_{d,0}(z)=\frac{4[1-G_{d+1}(z)]}{1-z}-1,\qquad
 G_m(z)=\mathbb E(1-V+Vz)^m,\quad V\sim{\rm Beta}(1/2,3/2).
\]
Thus the central imaginary quotient is \(2W'_{d,0}(-1)=2-2G_{d+1}(-1)-4G'_{d+1}(-1)\), with the derivative here in \(z\). Under \(v=1-2V\) the density becomes \((1+v)\,d\omega(v)\) for the symmetric arcsine probability \(\omega\). Therefore \(G_m(-1)=\int (1+v)v^m\,d\omega>0\), while \(G'_m(-1)=(m/2)\int (1-v^2)v^{m-1}d\omega\ge0\). This proves (1), including \(d=1\) where \(W_{1,0}=c\).

For fixed \(d\ge2\), continuity and the finitely many \(k\) give a central neighborhood on which both angular coordinates are positive and \(\Im W/(ru)<2\). For \(d=1\) use its explicit polynomial. The full-group relative bound with \(0\le\gamma\le\tau\) is at least \(1-(1+\tau)u^2\Im W/(4ru)>0\), uniformly on a smaller closed neighborhood and \(0<\tau\le1\). The fixed-profile transfer covers positive limiting densities, and the [common dilute theorem](dilute-mixed-terminal-heights.md) covers sequences of vanishing selected density. This gives the stated actual-node conclusion.

One may even choose a single central strip \(0\le r\le r_*\) of positive width for the **four signed groups** at every fixed deficit. All sufficiently large fixed deficits already satisfy these groups throughout the angular interval by the [all-cardinality disk theorem](all-cardinality-disk.md). There are only finitely many smaller deficits, so take the minimum of their strictly positive central widths. The actual rank floor can depend on the fixed deficit, and this argument gives no value for \(r_*\).

## Sharp central bounds and the limiting group margin

Write \(l=\lfloor d/2\rfloor\), \(a_l=4^{-l}\binom{2l}{l}\), and \(I=\Im W/(ru)\) at the central endpoint. The following extrema hold over **all** \(0\le k<d\):
\[
 \begin{split}
  (1-a_l)/2&\ \le\ \Re W\ \le\ 1-2a_{l+1},\\
  (1+\mathbf1_{d\ {\rm odd}}a_l)/2&\ \le\ I\ \le\
       2-2(1+\mathbf1_{d\ {\rm even}})a_{l+1}.                       \tag{5}
 \end{split}
\]
Both lower values occur at \(k=d-1\), and both upper values at \(k=0\). This follows by (4) once these endpoints are evaluated. For even \(m\), the preceding arcsine formulas give \(G_m(-1)=a_{m/2}\) and \(G'_m(-1)=0\). For odd \(m\), \(G_m(-1)=a_{(m+1)/2}=2G'_m(-1)\), because \(a_{q+1}/a_q=(2q+1)/(2q+2)\). At \(k=0\) substitute \(m=d+1\) in the geometric sum above. At \(k=d-1\), formula (3) of the [first-return calculation](discrete-cardinality-disk.md) gives \(\Re W=(1-G_{d-1}(-1))/2\) and \(I=(1+G_{d-1}(-1)-2G'_{d-1}(-1))/2\). These are exactly (5), also at \(d=1\).

Every limiting relative signed group at the center is at least \(1/2\), independently of the deficit, ceiling, and density. Indeed minimizing the full-group lower bound over \(0\le\gamma\le\tau\) reduces to one or \(1-I/4+\tau(\Re W-I/4)\). This last affine function at \(\tau=0\) exceeds \(1/2\); at \(\tau=1\), (5) yields \(1+\Re W-I/2\ge1/2+a_{l+1}-a_l/2\ge1/2\). The constant is optimal: take the empty short mask, \(k=0\), and send \(d\to\infty\) and \(\tau\downarrow0\). Here \(\gamma=\tau\), the full-group inequality is equality at the center by its empty numerator, and (5) gives \(I\to2\) while \(\Re W\) remains bounded.

In (4) each falling factorial in \(d-1-k\) has nonnegative alternating forward differences through every order on its available integer grid. Explicitly its order-\(j\) alternating difference is \(a^{\underline j}(d-1-k-j)^{\underline{a-j}}\) for \(j\le a\), and zero thereafter. Thus all the Bernstein coefficient comparisons in the first paragraph in fact hold for alternating differences of any available order in the ceiling.

## A Boolean Fourier square certificate for the ordinary polynomial

Every coefficient of \(W_{d,k}(z)\) in the **ordinary powers of \(z=e^{2i\theta}\)** is nonnegative. The same holds after any available alternating finite difference in \(k\). An explicit sum of squares follows from (4).

First sum (4) over \(m=M_h,\ldots,d-1\), using \(\sum_{m=M}^{d-1}(d-m-1)^{\underline a}=(d-M)^{\underline{a+1}}/(a+1)\). Now let \(U,V\subset[d]\) be uniform Boolean subsets whose coordinate pairs are independent, with single-coordinate sign correlation \(z\in[-1,1]\). Equivalently the bits agree with probability \(c=(1+z)/2\) and each of the two disagreement orientations has probability \((1-c)/2\). Conditional on there being \(h\) disagreements, the two disagreement counts have distribution \(B_h,h-B_h\). Therefore the Bernstein average in (3) becomes
\[
 W_{d,k}(z)=\frac1d\sum_{a=0}^{d-1}
   \frac{(d-k-1)^{\underline a}}{((d-1)^{\underline a})^2}
   \mathbb E_z\big[\,|D(U)\cap D(V)|^{\underline{a+1}}\,\big],
 \qquad D(U)=U\sqcup[d-|U|]' .                                      \tag{6}
\]
The primed set is the indicated initial interval in a separate copy of \([d]\). Indeed
\[
 |D(U)\cap D(V)|=|U\cap V|+\min(d-|U|,d-|V|)
                =d-\max(|U\setminus V|,|V\setminus U|).
\]
Both sides of (6) are polynomials, so the identity holds for complex \(z\) as well.

For any \(L\subset[d]\sqcup[d]'\) define \(f_L(U)=\mathbf1_{L\subset D(U)}\) and its standard Walsh coefficient \(\widehat f_L(S)=2^{-d}\sum_U f_L(U)(-1)^{|S\cap U|}\). The intersection falling factorial in (6) counts ordered distinct common labels. Independence across coordinates and the uniform one-coordinate marginals give
\[
 [z^j]\mathbb E_z\big[|D(U)\cap D(V)|^{\underline t}\big]
   =t!\sum_{|L|=t}\sum_{|S|=j}\widehat f_L(S)^2 .                   \tag{7}
\]
This also proves positive semidefiniteness of the intersection kernel before noise averaging, since its feature coordinates are \(\sqrt{t!}f_L\). Every multiplier in (6) is nonnegative and its alternating differences in \(k\) are nonnegative. Equations (6)–(7) give the claimed square certificate at all finite deficits.

In fact every ordinary coefficient, including after an alternating difference of any admissible order \(b\), is **strictly** positive. In that difference take the summand \(a=b\) in (6), whose falling factorial has nonzero order-\(b\) difference. Among its \(b+1\) primed labels choose one to be \(d'\). The corresponding feature is exactly \(\mathbf1_{U=\varnothing}\), with every Walsh coefficient equal to \(2^{-d}\). For \(b=0\) this yields the simple bound \([z^j]W_{d,k}\ge\binom dj/(d4^d)\) simultaneously in all ceilings.

## An explicit outer angular range for every deficit

For every \(d\ge1\), every ceiling \(0\le k<d\), and \(0\le d\theta\le\pi/2\), all four limiting signs have relative margin at least \(1/4\). This covers every selection at each fixed deficit, and transfers to all sufficiently high actual ranks on this closed angular range. There is no unknown lower threshold on the deficit.

Write \(W(z)=\sum_{l=0}^d a_l z^l\). Equations (6)–(7) give \(a_l\ge0\), with \(a_1>0\) since at \(t=1\) an unprimed singleton feature is a nonconstant Boolean coordinate. The finite disk integral gives
\[
  \sum_l a_l=W(1)=\frac d{k+1},\qquad
  \sum_l l a_l=W'(1)=\frac{d(d+1)}{2(k+1)(k+2)}.                     \tag{8}
\]
Indeed at radial variable \(t\) the mean of \(\Re z_{\rm disk}/2\) is \(t/2\) by the Poisson first harmonic. Differentiating the disk polynomial at the spectral variable one thus gives \(Ad I_1/(2I_0)\), which equals (8) by (2).

For \(d\ge2\) every \(2l\theta\in[0,\pi]\). Consequently the imaginary coordinate \(I=\Im W/(ru)\) is strictly positive by the \(l=1\) term, including its limiting value from (8) at zero. Moreover \(|\sin(2l\theta)|\le l\sin(2\theta)\) gives \(I\le2W'(1)\). On this band \(d(d+1)u^2\le3\): for \(d=2,3\) its maximum is 3, for \(d=4\) it is \(10-5\sqrt2<3\), and for \(d\ge5\) it is at most \(6\pi^2/20<3\). Hence \(u^2 I\le3/2\).

On \([0,\pi]\) one has \(1-\cos y\le4y/5\). A possible interior minimum of \(4y/5-1+\cos y\) with nonnegative second derivative lies at \(y=\pi-\arcsin(4/5)>2\), since \(\sin 2>4/5\); there its value exceeds \(8/5-1-3/5=0\). The endpoints also satisfy the bound. It follows from (8) that
\[
 \frac{\Re W}{W(1)}\ge1-\frac45\,\frac{\theta(d+1)}{k+2}
           \ge 1-3\pi/10>0\qquad(d\ge2).
\]
The full-group lower inequality with \(\gamma\le\tau\) now yields relative value at least \(1-(1+\tau)(3/2)/4\ge1/4\). At \(d=1\), \(W=c\), \(I=1\) and \(\Re W=r^2\) give the stronger lower bound \(1/2\). The positive-density and dilute fixed-deficit transfers used for (1) apply uniformly on the stated band.

There is also a completely explicit central neighborhood. For every \(d\ge2\), all ceilings and densities have relative margin at least \(5/16\) when
\[
   0\le r^2\le\frac{3(k+1)(k+2)}{16d(d+1)(d^2-1)} .
\]
To verify this let \(R_0,I_0^*\) be the two central values in (5) and \(\epsilon=\pi/2-\theta\). By (7)–(8) and \(|\sin(l\epsilon)|\le l r\),
\[
 |\Re W-R_0|\le2r^2\sum_l l^2 a_l\le2r^2 d W'(1)\le1/8.
\]
Further \(I=2\sum_{l\ge1}a_lU_{l-1}(2r^2-1)\), with \(U\) the Chebyshev polynomial of the second kind. Its first derivative has absolute value at most \(l(l^2-1)/3\) on the interval: sum the exponentials of modes \(l-1,l-3,\ldots,1-l\) as cosines, and apply \(|T_h'|\le h^2\) to each term. Hence
\[
 |I-I_0^*|\le\tfrac43r^2(d^2-1)W'(1)\le1/8 .
\]
In particular \(I>0\) and \(u^2 I\le I_0^*+1/8\). The full-group lower expression at the same \(\gamma,\tau\) loses at most \(1/8+1/16\) from the sharp central \(1/2\) bound, proving the claim.

## An all-angle selected-cardinality interval

At every \(d\ge2\) and every ceiling satisfying
\[
                    6d(d+1)\le7(k+1)(k+2),                              \tag{9}
\]
all four relative limiting group values are at least \(5/12\) throughout the entire angular and selected-density ranges. In particular this holds whenever \(k+1\ge25d/27\). At each fixed such deficit the strict signs transfer to every actual node and selected density at sufficiently high rank. This improves the previous explicit all-angle interval based on the first-return quadratic recurrence.

For the first-return ceiling \(k=d-1\) we shall prove the uniform bound \(I_{d,d-1}\ge1/6\) at **all** angles. Use \(m=d-1\) and \(Q_m=\Re(e^{i\theta}G_m(e^{2i\theta}))/r\) from the [first-return identity](discrete-cardinality-disk.md), so \(I_{d,d-1}=(1+Q_m)/2\). With \(g_j=[z^j]G_m(z)\), the initial-interval decomposition gives
\[
 Q_m=\sum_{l=1}^{m+1}\omega_l\frac{\sin(2l\theta)}{l\sin(2\theta)},
 \qquad \omega_l=l(g_{l-1}-g_l)\ge0,\quad\sum_l\omega_l=1,
\]
taking \(g_{m+1}=0\). At the endpoint \(\theta=\pi/2\) each summand reduces to \((-1)^{l-1}\). The total mass on odd \(l\) is consequently at least one half: the difference of the odd and even masses is exactly \(Q_m(\pi/2)=G_m(-1)-2G'_m(-1)\ge0\) by the arcsine evaluations for (5).

For odd \(l\), the normalized sine quotient is at least \(-1/3\) on \([0,\pi]\). By reflection it suffices to take its argument \(y=2\theta\) in \([0,\pi/2]\). At \(l=1\) it equals one; at \(l=3\) it equals \(1-(4/3)\sin^2y\). For \(l\ge5\) the bound holds directly if \(l\sin y\ge3\). Otherwise \(ly<l\arcsin(3/l)\le5\arcsin(3/5)<13/4\), by monotonicity of \(\arcsin(v)/v\) and \(\sin(13/20)>3/5\). If \(ly\le\pi\) the sine is nonnegative, and for \(\pi<ly<13/4\) its absolute negative part is less than \(13/4-\pi<1/4\) while \(l\sin y\ge(2/\pi)ly>2\). Even \(l\) always has quotient at least \(-1\). Hence \(Q_m\ge-2/3\) and \(I_{d,d-1}\ge1/6\).

By (7), the ordinary coefficients of \(E=W_{d,k}-W_{d,d-1}\) are nonnegative. At all angles, (8) gives
\[
 |\Re E|\le E(1)=\frac d{k+1}-1,qquad
 \frac{|\Im E|}{ru}\le 2 E'(1)=
                  \frac{d(d+1)}{(k+1)(k+2)}-1.
\]
Under (9) both errors are at most \(1/6\), since \(k+2\le d+1\). For \(d\ge3\) the [beta second-moment estimate](discrete-cardinality-disk.md) gives \(\Re W_{d,d-1}\ge1/2-\sqrt{2/27}>1/5\); at \(d=2\), its explicit value \(((3+z)/4)^2\) has real part at least \(1/4\). It follows that \(\Re W_{d,k}>1/30\), \(0\le I_{d,k}\le7/6\). The full-group inequality yields the claimed \(5/12\) margin. Finally \(k+1\ge25d/27\) gives \(k+2\ge25(d+1)/27\), and \((27/25)^2<7/6\).
