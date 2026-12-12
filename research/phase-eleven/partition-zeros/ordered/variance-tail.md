# Completing the Gamma window when local variance vanishes

Use the [variance notation](variance-drift.md), including the
ordinary endpoint and root moduli \(x_{v,k}\) in the variable
\(y=t-1\). Suppose
\[
 n\to\infty,\qquad 2\le j\le n,\qquad
 \kappa\to\infty,\qquad S_0(n)/j=O(1).                               \tag{1}
\]
The cutoff and shape are held fixed across the compared rows.
The degree \(d=\lfloor n/j\rfloor\) may stay bounded.

**Theorem.** Under (1) all sufficiently late windows from row \(n\)
through row \(n+j\) consist of simple negative rows with pairwise
strict interlacing, the later rightmost root farther right.
For \(v\in[n,n+j]\) and \(1\le k\le\lfloor v/j\rfloor\),
write \(m=v-jk\). If \(m\) stays bounded or
\(S_k(v)/j\to0\), then
\[
 \log\frac{x_{v,k}}{x_{v+1,k}}
    \sim\log\frac{r(m+1+j)}{r(m+1)},\qquad
 M=\frac{\kappa r(M)e^{r(M)}}{1+\kappa-e^{r(M)}} .                  \tag{2}
\]
Extend the formula defining \(S_k(v)\) to the top rank when
\(m>0\), and put \(S_k(v)=0\) at residual zero. At the ordinary
endpoint \(r(M)=W(M)\). Along subsequences with
\(\liminf S_k(v)/j>0\) the right side of (2) is asymptotic to
\(j/S_k(v)^2\), so (2) in fact holds at every rank. At the full shift, if
\(S_k(v)/j\to0\) or \(k\to\infty\), put \(B=U/H\) as below,
\(r(0)=0\). Then
\[
 \log\frac{x_{v+j,k+1}}{x_{v,k}}\sim
 \log(1+1/k)+\log\frac{B(r(m+j))}{B(r(m))}.                       \tag{2a}
\]
Both formulas also hold in the original mark, with \(x\) replaced
by \(x-1\). The corresponding ordinary case of (2) was already
covered by the [square-root transition](../ordinary/ordinary-transition-outer.md).

The [bounded-variance theorem](../../gamma-phase-diagram/ordered/bounded-variance-gamma.md)
already gives simple negative roots throughout. It also gives a
uniform lower bound strictly greater than one for consecutive
coefficient ratios of ratios when the degree diverges. In bounded
degree use [the diverging-shape comparison](../../../phase-ten/ordered/all-shapes-proportional.md)
for that assertion. These facts apply to all rows through \(n+2j\)
starting at \(n\), by the logarithmic derivative of the saddle
equation and \(n+2j\le3n\). A subsequence argument allows arbitrary
variation of the degree. We prove the new comparisons.

## Ratios at a single residual

Use the coefficients
\[
 C(M,h)=[z^M]H(z)^{-\kappa-h}U(z)^h,\qquad
 a_{v,h}=\frac{(\kappa)_h C(v-jh,h)}{h!\kappa^h(j!)^h},
\]
where \(H(z)=1-(e^z-1)/\kappa,\ U(z)=\sum_{l\ge0}j!z^l/(j+l)!\).
At infinity \(H^{-\kappa-h}=\exp(e^z-1)\).
Define
\[
 u(M,h)=\frac{C(M-1,h)}{C(M,h)},\qquad
 I(M,h)=\frac{C(M,h+1)}{C(M,h)},\qquad
 R_{v,k}=\frac{a_{v,k-1}}{a_{v,k}} .
\]
Take \(h\) a nonnegative integer. Only use ratios with the
indicated indices in their supports.
Write \(r_h(M)\) for the saddle with \(\kappa+h\) in the numerator
in place of \(\kappa\), and put
\[
 w(M)=1+r(M)+M/\kappa,\quad V(M)=M w(M),\quad
 L(M)=\log\frac{r(M+j)}{r(M)}=\int_M^{M+j}\frac{dt}{V(t)}
 \quad(M>0).
\]
All estimates below hold uniformly in the indicated ranges.
The single-residual estimates may be used for
\(1\le M\le n+C_0j,\ 0\le h\le d+C_0\) for any fixed \(C_0>0\).
Use a larger fixed constant when a comparison includes \(M+j\).
The implicit constants may depend on \(C_0\) and the bound in (1).
We have \(d^2=O(\kappa)\), \(d r(n)=O(j)\), \(r(n)\to\infty\).
The function \(w\) is increasing with \(w(b)/w(a)\le b/a\)
for \(b\ge a>0\), by the integral formula. The exact relation
\[
 r_h(M)=r\big(M\kappa/(\kappa+h)\big)
\]
shows that \(1+r_h(M)+M/(\kappa+h)\sim w(M)\) and
\(V(M)\lesssim j^2\). These saddle comparisons allow real \(h\) in range.
Use integer \(h\) for the coefficient and probability arguments. At the ordinary endpoint set \(r_h=r\).

For \(M\to\infty\) the common-radius formula gives
\[
\begin{aligned}
 \log u(M,h)&=\log r_h(M)+o(V(M)^{-1/2}),\\
 I(M,h)&=\frac{U(r_h(M))}{H(r_h(M))}
 \left[1+O\left(\kappa^{-1/2}+
                  \frac{r_h(M)}{j\sqrt{V(M)}}\right)\right].        \tag{3}
\end{aligned}
\]
For completeness, take the probability \(P_h\) of the
[local difference estimates](variance-drift.md#local-probabilities-with-row-differences)
at the center \(r_h(M)\).
Here \(r_h(M)\to\infty\), \(r_h(M)\le\log(2M)\) eventually,
and \(\sigma^2=M(1+r_h(M))+M^2/(\kappa+h)\sim V(M)\).
At this center the Fourier proof of (5) there gives
\(\sigma P_h(M)\to\varphi(0)>0\),
\(\sigma^2\Delta P_h(M-1)=o(1)\) and
\(\sup_l|\Delta P_h(l)|=O(\sigma^{-2})\). To check the scope,
the exponent is exactly the central one, the extra mean
\(O(h r_h(M)/j)\) from \(U\) is bounded, and
\(\sigma/M\to0,\ r_h(M)/\sigma\to0,\ M/((\kappa+h)\sigma)\to0\).
Thus the central Taylor remainder still tends to zero.
The same inverse-power bound off the central arc applies with
\(M\) replacing \(n\), since \(\kappa+h\to\infty\). This use
needs no lower bound on \(\sigma/j\). It gives the first part
of (3). Adding one independent summand of mean
\(M/(\kappa+h)+O(r_h(M)/j)\) and using the supremum bound gives
the second. When \(M\) stays bounded, \(u(M,h)\) is bounded above
and away from zero and \(I(M,h)\to1\) (including \(M=0\) for
\(I\)). Indeed \(h/\kappa\to0,\ h/j\to0\), so on fixed disks
the generating functions converge to \(\exp(e^z-1)\).

Two consequences will be used repeatedly. First,
\[
 \eta(M,k)=\log\frac{u(M+j,k-1)}{u(M,k)}=(1+o(1))L(M)
                                      \qquad(M\ge1,\ k\ge1).         \tag{4}
\]
For \(M\to\infty\), integration with the same shape index gives
\((1+o(1))L(M)\), uniformly by comparison of \(w\)'s.
The unit change in the shape index at \(M+j\) costs
\(O(1/(\kappa w(M+j)))=o(L(M))\), since
\(L(M)\ge j/V(M+j)\) and \((d+4)/\kappa\to0\).
For \(M\ge j\) use \(L(M)\gtrsim j/V(M)\gtrsim1/\sqrt{V(M)}\)
to absorb (3). For \(M<j\) use \(L(M)\gtrsim1/w(M)\)
by integrating to \(2M\), and \(w(M)=o(M)\) when \(M\to\infty\).
For bounded \(M\), \(L(M)\to\infty\) and the formula follows
directly from the bounds just obtained.

Second, for \(M'\ge M\ge0\),
\[
 I(M',k-1)/I(M,k)\ge1-o(1).                                       \tag{5}
\]
Indeed the saddle is larger at \((M',k-1)\), \(U/H\) is increasing,
and for bounded \(M\) use \(I(M,k)\to1\) and \(I(M',k-1)\ge1\).
Whenever \(M\to\infty,\ M\ge j\),
\[
 \log\frac{I(M+j,k-1)}{I(M,k)}
       \le O\left(\frac{j}{M}+\frac1d\right).                      \tag{6}
\]
The relative error in (3) is \(O(1/d)\). The derivative of
\(\log(U/H)\) in log radius is
\(O(r_h(M)/j)+M/(\kappa+h)\) at the saddle, bounded by a constant
times \(1+r_h(M)+M/(\kappa+h)\).
Integrate in \(\log M\) and then in \(\log(\kappa+h)\), using
the saddle identity.

## An exact monotonicity

For every integer \(h\ge1\), every finite positive shape and
the ordinary limit, the sequence \(C(M,h)\) is log-concave in \(M\).
For finite shape write \(b_i(p)=[z^i]H(z)^{-p}\). Its
log-concavity criterion is a special case of
[Xia and Lv, Proposition 4.3](https://doi.org/10.1017/S0269964823000293).
Indeed tilt by \(0<s<\log(1+\kappa)\). Then
\(H(sz)^{-p}/H(s)^{-p}\) is a compound negative-binomial generating
function with shape \(p\), failure probability \(q=e^s/(1+\kappa)\)
and Poisson jump probabilities \(f_i=e^{-s}s^i/i!\).
The condition \((p-1)q f_1^2\ge2(1-q f_0)f_2\) reduces to
\(p\ge\kappa+1\). Here is a short direct proof of sufficiency.
We prove
log-concavity simultaneously for all real \(p\ge\kappa+1\).
In the exact derivative formula
\[
 l b_l(p)=\frac{p}{\kappa}\sum_{s=1}^l\frac{b_{l-s}(p+1)}{(s-1)!}
\]
let \(E_l\) denote expectation under the normalized summands.
Since \(p(1+1/\kappa)H^{-p-1}=pH^{-p}+(H^{-p})'\), separating
the first summand at index \(l+1\) and solving gives
\[
 \frac{b_{l+1}(p)}{b_l(p)}
  =\frac{p/\kappa+(1+1/\kappa)l E_l(1/s)}{l+1}.
\]
Assume log-concavity through \(l\) for all the exponents.
For \(l\ge2\), by the hypothesis at \(p+1\), the ratio of
the weights at \(l\) to those at \(l-1\) increases weakly in
\(s\), with the extra endpoint at \(l\). Thus
\(E_l(1/s)\le E_{l-1}(1/s)\).
The displayed expression decreases weakly in \(l\) even at fixed
expectation in \([0,1]\), because \(p\ge\kappa+1\). This includes
the first step from \(b_1/b_0=p/\kappa\). Induction proves the
claim for \(b\). Convolve with \(h\) copies of the log-concave
coefficients of \(U\), as in the
[coefficient-ratio proof](../ordinary/ratio-window.md).
At infinity take a limit for fixed indices.

Consequently \(I(M,h)\) increases weakly in \(M\) for \(h\ge1\):
it is a positive combination of \(C(M-l,h)/C(M,h)\).
Also \(I(M,h+1)\le I(M,h)\) for \(h\ge1\), by convolving
\(C(M,h) I(M,h)\le C(M,h) I(M_0,h)\) for \(M\le M_0\) with
\(U/H\) and evaluating at \(M_0\). Thus the left side of (5)
is at least one for \(k\ge2\). In particular at \(m=v-kj\),
\[
 \frac{R_{v+j,k+1}}{R_{v,k}}=
 \frac{(k+1)(\kappa+k-1)}{k(\kappa+k)}
 \frac{I(m+j,k-1)}{I(m,k)}
                 \ge 1+\frac{1}{2k}                              \tag{7}
\]
eventually, including \(k=1\) by (5). At infinity take the
shape quotient to be one.

## The spacing product

We use \(q_{v,k}=R_{v,k+1}/R_{v,k}\) when both ratios exist,
with missing gaps assigned \(+\infty\). For \(m=v-kj\ge j\),
\[
 q_{v,k}=
 \frac{(k+1)(\kappa+k-1)}{k(\kappa+k)}
 \frac{I(m,k-1)}{I(m-j,k)}
               \exp\left(\sum_{b=m-j+1}^m\eta(b,k)\right).             \tag{8}
\]
This follows by telescoping the two products of \(u\).
For \(M=m+1\) the adjacent ratio satisfies
\(R_{v,k}/R_{v+1,k}=\exp(\eta(M,k))\).
Thus if the next rank occurs in the successor,
\[
 \frac{R_{v+1,k+1}}{R_{v,k}}
 \ge (1-o(1))\exp\left((1-o(1))\sum_{b=M-j+1}^{M-1}L(b)\right).       \tag{9}
\]
All errors in the exponent are relative, using positivity in (4).

Consider a sequence of ranks with \(V(m+j)=o(j^2)\), allowing
\(m=0\). This is equivalent to vanishing local variance ratio:
\(V(m+j)\lesssim V(m)+V(j)\), \(V(j)=o(j^2)\).
Every existing gap in (8) at these ranks or one index earlier
tends to infinity, for either of the rows \(v,v+1\).
Indeed the sum is bounded below by a constant times
\(j^2/V(m+3j+1)\to\infty\), and (5) applies.
The same assertion holds at the aligned rank \(k+1\) in row \(v+j\).

We need a stronger version of (9). For \(M\ge j\) it gives
\[
 \frac{R_{v,k}}{R_{v+1,k+1}}
 \left(1+\min\left\{\frac1{\eta(M,k)},
               \frac{\eta(M-j,k+1)}{\eta(M,k)}\right\}\right)=o(1),  \tag{10}
\]
where the second argument of the minimum is omitted at \(M=j\).
For \(M\ge2j\), \(L(M-j)/L(M)\) is bounded since
\(V(M+j)/V(M-j)\le9\). The same reasoning applies if \(M-j\)
is a positive fraction of \(j\). If \(t=M-j=o(j)\), then for
\(t\ge1\) we have \(L(t)/L(M)\le V(M+j)/V(t)\le(3j/t)^2\).
For \(t=0\) use \(1/L(M)\le V(2j)/j=O(j)\).
On the other hand, along these last subsequences,
\[
 \sum_{b=t+1}^{M-1} L(b)\gtrsim\sum_{b=t+1}^{j-1}\frac1{w(b)},
 \qquad
 \frac{\sum_{b=t+1}^{j-1}1/w(b)}{\log(j/(t+1))}\longrightarrow\infty .
\]
Indeed \(b/w(b)\) exceeds any fixed constant for all sufficiently
large \(b\) and \(\kappa\), by \(r(b)\le W(b)\). Discard a fixed
number of terms and compare with the harmonic sum. Thus the
exponential in (9) dominates every fixed power of \(j/(t+1)\).
This proves (10), even when \(j\) grows faster than every power
of the shape.

## The smallest shift

At any rank \(k\) in the vanishing case just considered, the
\(k\)-th root of the old translated row has modulus
\(X=R_{v,k}(1+o(1))\). Indeed both neighboring gaps tend to
infinity. At radii \((1\pm\epsilon)R_{v,k}\) with any small
fixed \(\epsilon>0\), terms \(k-1,k\) dominate all others by
log-concavity and those gaps. The larger of the two dominates
the entire remaining sum, giving counts \(k-1,k\).
The same argument gives
\(X'=x_{v+1,k}=R_{v+1,k}(1+o(1))\).
If \(\eta=\eta(m+1,k)\) stays bounded away from zero,
\(\log(X/X')=\eta+o(1)\) suffices.

Suppose \(\eta\to0\). Write \(f,g\) for the translated rows
divided by the respective label factorials,
\(a_i=a_{v,i},\ b_i=a_{v+1,i},\ r_i=b_i/a_i\),
\(\lambda_i=R_{v,i},\ \mu_i=R_{v+1,i}\), and
\(\eta_i=\log(r_i/r_{i-1})=\eta(v+1-ij,i)>0\).
At \(y=-X\) compare \(g-r_k f\) to \(b_k y^k\).
The contribution at \(k-1\) is
\[
                   (\lambda_k/X)(1-e^{-\eta})\sim\eta .
\]
All lower terms together cost \(o(\eta)\). Indeed at \(k-h\)
the relative coefficient change is \(1-r_{k-h}/r_k\le
\sum_{l=k-h+1}^k\eta_l\lesssim h\eta\) by (4) and decreasing \(L\).
The old terms decrease geometrically from \(k-1\) outwards
with ratio at most \(\lambda_{k-1}/X=o(1)\) if that side exists.

For the upper terms use the
[opposite-tail comparison](../ordinary/ratio-window.md#an-adjacent-sign-criterion).
The size at \(k+1\) divided by the size at \(k-1\) is bounded by
\[
 \frac{X^2}{\lambda_k\mu_{k+1}}
 \left(1+\min\{1/\eta_k,\eta_{k+1}/\eta_k\}\right)=o(1)
\]
by (10). If this is a new top degree, omit the second argument of
the minimum. Likewise the successive outward ratios at \(l+1,l\)
for \(l>k\) are bounded by
\[
 \frac{X}{\mu_{l+1}}
 \left(1+\min\{1/\eta_l,\eta_{l+1}/\eta_l\}\right)=o(1).
\]
Indeed \(X\le(1+o(1))\lambda_l\), and all these ranks still have
vanishing variance ratio. Thus the estimates are uniform and
the entire upper side is \(o(\eta)\). Empty tails cost zero.

Consequently \(g(-X)/(b_k(-X)^k)\sim\eta>0\).
Both \(X,X'\) are asymptotic to \(\mu_k\). Throughout the interval
between them, the derivative of \(g(-z)/(b_k(-z)^k)\) in \(\log z\)
is \(\mu_k/z+o(1)=1+o(1)\). This follows by the same geometric
bounds beyond the two dominant terms, now with a factor equal
to the distance from \(k\). The mean value theorem gives (2)
and its strict sign. In the complementary case where \(V(m)/j^2\)
is bounded away from zero, \(m/j\to\infty\), since \(w(Cj)=o(j)\)
for fixed \(C\). The degree diverges and \(L(m+1)\sim j/V(m)\).
Use [the positive-variance displacement](variance-drift.md).
This completes the adjacent comparison for all ranks.

## One whole cutoff

We now show \(x_{v+j,k+1}>x_{v,k}\) in the vanishing case.
Let \(Q\) be the minimum of the two neighboring gaps
\(q_{v,k-1},q_{v,k}\) and the two aligned gaps
\(q_{v+j,k},q_{v+j,k+1}\) (missing ones count as infinite).
Thus \(Q\to\infty\). The two dominant terms as above locate each
of these two roots to relative error \(O(1/Q)\), by using radii
\((1\pm 10/Q)\) times the corresponding ratio. In particular
(7) suffices if \(Q/k\to\infty\).

Pass to the remaining case \(Q=O(k)\), so \(k\to\infty\).
Equation (8) and monotonicity of \(V\) imply
\[
 \log Q\gtrsim j^2/V(m+3j),\qquad
 m\gtrsim n/\log Q .
\]
In fact for \(M\le n+3j\), \(V(M)\lesssim Mj^2/n\)
by (1) and \(w(n+3j)\le4w(n)\).
Thus \(m+3j\gtrsim n/\log Q\), and \(j=o(n/\log Q)\).
In particular for \(|h|\le H_0=\lceil4\log k\rceil\) the new
residual \(m-jh\) is asymptotic to \(m\), and both rows contain
all the indicated terms.

Put \(A_l=a_{v+j,l+1}/a_{v,l}\) for the common range of aligned
indices. Then
\[
 \delta_l=\log(A_{l-1}/A_l)=\log(R_{v+j,l+1}/R_{v,l}).
\]
By (6) and (7), throughout \(|l-k|\le H_0\),
\[
                 c/k\le\delta_l\lesssim (1+\log Q)/k               \tag{11}
\]
for a fixed \(c>0\). At the old root \(y=-X\), compare
\[
                  \frac{F_{v+j}(y)}{A_k y}-F_v(y),\qquad
                  F_v(y)=\sum_l a_{v,l}y^l ,
\]
dividing by \(a_{v,k}y^k\). The term \(k\) cancels. The term at
\(k-1\) is \(-(\lambda_k/X)(e^{\delta_k}-1)\le-c'/k\)
with \(c'>0\).
For \(1\le|h|\le H_0\), (11) gives
\[
                  |A_{k+h}/A_k-1|\lesssim |h|(1+\log Q)/k
\]
since \(H_0(1+\log Q)/k=o(1)\). The other terms in this range
are therefore \(O((1+\log Q)/(kQ))=o(1/k)\) in total.
Indeed both tails beyond the terms \(k-1,k\) of the old row
decrease geometrically by factors at most \(2/Q\).
The omitted tails of **both** rows cost \(o(1/k)\) even without
subtraction. By (11), \(X/R_{v+j,k+1}\to1\), so the same
geometric bounds hold for the aligned new row, including its
possible term of power \(-1\) after division by \(y\). The center
at \(k\) has the same size by definition of \(A_k\).

We conclude
\(F_{v+j}(-X)/[A_k a_{v,k}(-X)^{k+1}]\sim-\delta_k\).
Throughout the interval between the two roots the log-radius
derivative of the same normalized expression is \(1+o(1)\),
by the two dominant terms and the same geometric bound as for
the adjacent comparison. Thus
\(\log(x_{v+j,k+1}/X)\sim\delta_k>0\). This holds also when
\(Q/k\to\infty\) by the location error \(o(1/k)\) and (7).
When the variance ratio stays positive use the
[nondegenerate full shift](variance-drift.md).

## Explicit full-shift gap

To replace the coefficient ratios in (7), strengthen (3) to
\[
                 I(M,h)=B(r_h(M))(1+o(1/d)).                       \tag{12}
\]
For \(M\to\infty\) the same Fourier estimates used in (3) give
\(\Delta P_h(M)=o(\sigma^{-2})\) and
\(\sup_l|\Delta^2 P_h(l)|=O(\sigma^{-3})\). Indeed a second
difference inserts a factor bounded by the squared angle.
Let \(T\) have probability generating function
\(B(r_h(M)z)/B(r_h(M))\). Then
\[
 \frac{{\bf E}T}{\sigma}=O(1/d),\qquad
 \frac{{\bf E}T^2}{\sigma^2}
   =O\left(\frac1{\kappa+h}+\frac{r_h(M)}{j V(M)}\right)=o(1/d).
\]
For the \(1/H\) summand its mean is \(M/(\kappa+h)\) and
variance \(\sigma^2/(\kappa+h)\). For the \(U\) summand the
second moment is \(O(r_h(M)/j)\) by its series. Use \(d^2=O(\kappa)\),
\(d/j=O(1/r(n))\) and \(r_h(M)\le w(M)\) for the little-oh.
Discrete Taylor expansion of \({\bf E}P_h(M-T)/P_h(M)\) proves
(12). At bounded \(M\), the positive-degree coefficients of
\(B\) through that order are \(O_M(1/\kappa+1/j)=o(1/d)\).
The fixed-order bounds following (3) and boundedness of the
radii give (12) there too, since
\(B(r_h(M))=1+O_M(1/\kappa+1/j)\).

Write \(F(s)=\log B(r(s))\). For \(0<s\le n+3j\) and \(0\le z\le r(n+3j)=o(j)\),
\[
 D(s)=s F'(s)=\frac{s/\kappa+\nu(r(s))}{w(s)},\qquad
 \nu(z)=zU'(z)/U(z)=\frac{z}{j+1}(1+O(z/j)).
\]
This derivative with respect to \(\log s\) is bounded.
In (12) the replacement of \(r_{k-1}(m+j)\) by \(r_k(m+j)\)
therefore costs \(O(1/\kappa)=o(1/d)\) in the logarithm.
Put \(c=\kappa/(\kappa+k)\to1\), taking \(c=1\) at infinity.
Both \(r(cs)/r(s)\) and \(w(cs)/w(s)\) lie in \([c,1]\).
Hence \(D(cs)/D(s)\to1\) uniformly for \(0<s\le n+3j\).
Integrate the positive quantity \(D(cs)/s\) from \(m\) to \(m+j\);
at zero its continuous limit is \(c(1/\kappa+1/(j+1))\).
This replaces \(F(c(m+j))-F(cm)\) by \((1+o(1))(F(m+j)-F(m))\).
The shape factor in (7) costs another \(O(1/\kappa)\).
Since \(\log(1+1/k)\gtrsim 1/d\), this proves (2a) for
vanishing variance ratios.

If \(S_k(v)/j\) stays bounded below and \(k\to\infty\), then
\(m\asymp n,\ V(m)\sim S_k(v)^2\). In the integral for the
difference of \(F\), the \(\nu\) part contributes
\(O(1/m)=o(1/k)\), and the remaining part is
\((1+o(1))jm/((\kappa+k)S_k(v)^2)\), interpreted as zero at infinity.
This agrees with the nondegenerate formula and proves (2a).
Passing to subsequences covers oscillations of the variance ratio.

For any pair \(v<w\le v+j\), same-rank monotonicity gives
\(x_{w,k}<x_{v,k}\) and, if rank \(k+1\) exists at \(w\),
\(x_{w,k+1}\ge x_{v+j,k+1}>x_{v,k}\). The estimates apply also
to the intervening adjacent steps up to \(n+2j\): starting at
any such row preserves (1) since it is at most \(3n\). This
proves both inequalities. Summation of (2) gives the corresponding
same-rank displacement at every intermediate distance with uniform
relative error. To transfer the asymptotics back, use Viète's
formula and (3) to bound the reciprocal of the least modulus by
\[
 \frac{a_{v,1}}{a_{v,0}}
 =\frac{I(v-j,0)}{j!}\prod_{l=0}^{j-1}u(v-l,0)
 \le O(n)\frac{(C\log(2n))^j}{j!}=o(1).
\]
Here \(1/H(r(M))=(1+M/(\kappa r(M)))/(1+1/\kappa)\)
for \(M>0\), with the continuous interpretation at zero,
and \(j\gtrsim\sqrt n\). Replacing \(x\) by \(x-1\) now
changes every log displacement by a relative \(o(1)\), by
the mean value theorem. \(\square\)
