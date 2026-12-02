# A composition threshold for the actual constant term and its positive saddle

Fix \(j\ge4\), \(r=j-1\), and write \(e\) and \(b=n-e\) for the eligible and ineligible counts. In the exact two-color exponential generating function the coefficient at physical mark zero is
\[
 U_{n,e,\eta}(0)=e!b![x^ey^b]\exp G(x,y),\qquad
 G(x,y)=S(x+y)-\eta x^r/r!,\quad S(z)=\sum_{k=1}^r z^k/k!.
\]
This marks a genuine transition at **eligible density \((r-1)/r\)** at full activity. It occurs both in the number of actual partitions and in the scale of their positive saddle. For \(j=4\) the critical density is \(2/3\). These results concern the constant term and its saddle; a threshold for interlacing at fixed density remains open.

## The logarithmic count

At \(\eta=1\) define \(B_* = \max(\lceil n/r\rceil,\lceil e/(r-1)\rceil)\). Uniformly in the counts,
\[
             \log U_{n,e,1}(0)=(n-B_*)\log n+O_r(n).                   \tag{1}
\]
At every fixed \(0\le\eta<1\), the same formula holds with \(B_* = \lceil n/r\rceil\) and an \(O_{r,\eta}(n)\) error. Consequently at full activity and \(e/n\to\theta\) the limiting quotient by \(n\log n\) is \(1-\max(1/r,\theta/(r-1))\). At fixed activity below one the quotient has limit \(1-1/r\) at every density.

Indeed at full activity the allowed blocks have size at most \(r\), and each contains at most \(r-1\) eligible elements. Both lower bounds on their number are necessary. To achieve \(B_*\), distribute the \(e\) eligible labels among \(B_*\) boxes with at most \(r-1\) in each, filling distinct boxes first. Then place one ineligible label in every empty box and fill the remaining capacity up to \(r\) arbitrarily. This is possible since \(B_*\le n\) and \(n\le r B_*\). Group the boxes by their two color counts and write \(m_{p,q}\) for the number of boxes of each type. The number of labeled partitions of this profile is
\[
       \frac{e!b!}{\prod_{p,q} m_{p,q}!(p!q!)^{m_{p,q}}}
           \ \ge\ \frac{e!b!}{B_*! (r!)^{B_*}}.
\]
If the activity is strictly below one, all blocks of size at most \(r\) are allowed, and a profile of \(\lceil n/r\rceil\) blocks has weight at least \((1-\eta)^{\lceil n/r\rceil}\). For the upper bound at either activity, the number of partitions into \(h\) blocks of size at most \(r\) is at most \(n!2^n/h!\), by ordering the blocks and summing over compositions of \(n\). Sum this over \(h\ge B_*\), and use \(n!2^{-n}\le e!b!\le n!\). The upper and lower logarithms differ from \((n-B_*)\log n\) by \(O_r(n)\) at full activity, as claimed. In particular configurations using at least \(B_*+\epsilon n\) blocks have relative mass at most \(\exp(-\epsilon n\log n+O_{r,\eta}(n))\) for each fixed \(\epsilon>0\) under the normalized constant-term weights.

## Three positive-saddle scales

Suppose \(b/n\to d\in(0,1)\). For positive \(e,b\) there is a unique positive critical point of \(G(x,y)-e\log x-b\log y\). In the logarithmic variables this function is coercive by the singleton terms, and its Hessian is positive definite since every term has a nonnegative coefficient and the two singleton directions span the plane. With \(z=x+y\) the critical equations become
\[
 b=yS'(z),\qquad n=zS'(z)-\eta(z-y)^r/(r-1)!.                        \tag{2}
\]
For fixed \(\eta<1\), let \(p\in(0,1)\) solve \(d=(1-p)/(1-\eta p^r)\). Then
\[
       x/z\to p,\qquad z\sim[(r-1)!n/(1-\eta p^r)]^{1/r}.             \tag{3}
\]
At full activity (3) holds for \(d>1/r\), now with \(d=(1+p+\cdots+p^{r-1})^{-1}\). For \(0<d<1/r\) the full-activity saddle instead satisfies
\[
    z\sim[(r-2)!(1-rd)n]^{1/(r-1)},\qquad
    y\longrightarrow\frac{(r-1)d}{1-rd}.                               \tag{4}
\]
At \(b=n/r+O(1)\) the scale between these two powers is
\[
       z\sim\left[\frac{(r-1)! n}{\sqrt{2r}}\right]^{2/(2r-1)},
                \qquad y\sim\sqrt{2z/r}.                                \tag{5}
\]

For (3), \(z\to\infty\) by (2). On writing \(p_n=x/z\) the equations give \((r-1)!n/z^r=1-\eta p_n^r+(r-1)/z+O_r(1/z^2)\) and \((r-1)!b/z^r=(1-p_n)(1+O_r(1/z))\). The ratio defining \(p\) is strictly decreasing, since \(r p^{r-1}-(r-1)p^r<1\) for \(0<p<1\). At \(\eta=1\), \(p_n\to1\) would force \(\limsup b/n\le1/r\), using the positive lower-order terms in \(S'\). This excludes that endpoint when \(d>1/r\). For (4) solve the first equation (2) exactly by \(y=b/S'(z)\). At a trial \(z=C n^{1/(r-1)}\), \(y\to (r-1)!d/C^{r-1}\), and
\[
  \frac{(z-r y)S'(z)-(z-y)^r/(r-1)!}{n}
                \longrightarrow \frac{C^{r-1}}{(r-2)!}.
\]
At the saddle this left side equals \(1-rb/n\). Opposite signs for trial constants on either side of \([(r-2)!(1-rd)]^{1/(r-1)}\), continuity and uniqueness trap the saddle between them. This also gives the limit of \(y\).

## The critical composition and activity window

Set \(\alpha=1/(2r-1)\). If
\[
 (n-rb)/n^{1-\alpha}\to\lambda\in\mathbb R,\qquad
             (1-\eta)n^{2\alpha}\to\tau\in[0,\infty),
\]
then \(z/n^{2\alpha}\to Z>0\), \(y/n^{\alpha}\to (r-1)!/(rZ^{r-1})\), where \(Z\) is the unique positive solution of
\[
  \lambda=\frac{Z^{r-1}}{(r-2)!}
             -\frac{(r-1)(r-1)!}{2r Z^r}
             +\frac{\tau Z^r}{(r-1)!}.                                 \tag{6}
\]
Indeed for any fixed trial \(z=Z n^{2\alpha}\), the equation \(y=b/S'(z)\) gives that limit for \(y/n^\alpha\). In the difference
\[
  (z-r y)S'(z)-\eta(z-y)^r/(r-1)!,
\]
the top terms in \(z^r\) and \(y z^{r-1}\) cancel at unit activity. The first terms surviving after division by \(n^{1-\alpha}\) are precisely \(z^{r-1}/(r-2)!\), \(-\binom r2 y^2 z^{r-2}/(r-1)!\) and \((1-\eta)z^r/(r-1)!\) in that normalization. Every further term has lower order since \(y/z=O(n^{-\alpha})\) and \(z\to\infty\). This gives (6). Its right side increases strictly from negative infinity to positive infinity, so the same trial comparison proves the asserted limit. When \(\lambda=\tau=0\), (6) gives (5) and the stated constant for \(y/\sqrt z\).
