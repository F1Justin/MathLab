# The farthest comparison follows from prior Gamma rows

Let \(j\ge4\), \(0\le\lambda\le1\), and \(a>0\). Use the independent
scale and exponent of the [positive interval theorem](gamma-fold.md).
Write
\[
 X(z)=\sum_{h=1}^{j-1} p_h z^h,\qquad p_h=\lambda^{h-1}/h!,\qquad
 Q(z)=\sum_{l\ge0} q_l z^l,\qquad q_l=\frac{j!\lambda^l}{(j+l)!},
 \qquad F_n(y)=[z^n](1-X(z)-y z^j Q(z))^{-a}.
\]
For the original Gamma rows take \(a=\lambda=\kappa\in(0,1]\),
\(y=t\kappa^{j-1}/j!\). Then \(F_n(y)=\kappa^n R_{n,j}^{(\kappa)}(t)/n!\).
The degree of \(F_n\) is \(\lfloor n/j\rfloor\), with positive
coefficients from the constant term through that degree, by using
singletons and blocks of size \(j\).

**Theorem.** Suppose the rows through index \(N\ge0\) have simple
negative zeros and every existing root, ranked from right to left,
moves strictly right at each consecutive step in this prefix. Then
strict directed interlacing holds for every pair in the prefix at distance
\(1,\ldots,j\). The row \(F_{N+1}\) also has simple negative zeros
and, if \(N+1\ge j\), strictly interlaces \(F_{N+1-j}\) in this
direction. Constants have empty root lists.

In particular, at a first failure of the full window the new row
still has simple negative zeros. Only strict rightward movement
of the existing ranks needs to be proved at each step. Neither an upper bound on the exponent
nor a relation between the exponent and scale is needed.

The [delayed induction of Alexandersson](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-6311422841)
and the [strict ordinary comparison](../ordinary/ordinary-new.md)
concern the exponential family of ordinary partitions. Here a
degree-one multiplier and a weighted maximum estimate handle a
variable-coefficient delay.

## A bound read backwards from a zero

Suppose \(F_m(-b)=0\) with \(m\ge j,\ b>0\). Put
\(D(z)=1-X(z)+b z^jQ(z)\) and \(C(z)=\pm D(z)^{-a}=\sum C_k z^k\),
choosing either common sign and taking \(C_k=0\) for \(k<0\).
Let \(x\) be the unique maximizing point in
\[
 b_*=\max_{u>0}\frac{X(u)-1}{u^j Q(u)}.
\]
The [positive interval theorem](gamma-fold.md) gives \(b>b_*\).
We use \(w=\lambda x\), \(R=3x\) and
\[
 b_* x^j=\frac{x}{j}\left(1+\lambda-\frac{w^{j-1}}{(j-1)!}\right),
 \quad x>.693\frac{j}{j-1},\quad w\le1,\quad
 1+\lambda-\frac{w^{j-1}}{(j-1)!}\ge1.                            \tag{1}
\]
For the lower bound on \(x\) when \(x<1\) see (2) of that proof.
When \(x\ge1\) use \(j\ge4\). To check the other bounds, if
\(\lambda=0\) they are immediate. Otherwise use the increasing
function
\((1+\lambda)u\int_0^1 e^{-\lambda u t}(1-t^{j-1})\,dt\)
whose value at \(x\) is one. At \(u=1/\lambda\) its value is
at least \(2\int_0^1 e^{-t}(1-t^3)\,dt=2(15/e-5)>1\).
Also \(x\le j/(j-1)\). Indeed at \(u=j/(j-1)\) the same function
is at least
\((1+\lambda)\exp(-\lambda j^2/(2(j^2-1)))\ge1\), by Jensen's
inequality for the probability density \(j(1-t^{j-1})/(j-1)\)
and \(\log(1+\lambda)\ge\lambda\log 2\).
Thus \(w^{j-1}/(j-1)!\le w/6\le\lambda\).

We claim that the maximum of
\[
              Z_k=(k+aj)R^k |C_k|,\qquad 0\le k\le m,              \tag{2}
\]
is attained in \(m-j,\ldots,m-1\). In fact it is positive and
\(Z_m=0\). Suppose it is attained at \(k\le m-j-1\) and write
\(n=k+j,\ s=\lambda/(j+1)\). Use the coefficient of degree \(n\) in
\[
               (1-sz)\big(D\,z C'+a zD' C\big)=0 .               \tag{3}
\]
This first-degree multiplier cancels most of the delayed tail.
In detail, let \(d_h=[z^h]D\), with \(d_{-1}=0\). The coefficient
multiplying \(C_\ell\), where \(\ell=n-h\ge0\), is
\[
             d_h(\ell+ah)-s d_{h-1}(\ell+a(h-1)).
\]
At \(h=j\) this is at least \(b(k+aj)\), since \(d_{j-1}\le0\).
For \(h=0,1\) its absolute value divided by \(\ell+aj\) is at
most \(1,1+s\), respectively. For \(2\le h<j\) its absolute
value is
\[
 \frac{p_h}{j+1}\big((j+1-h)\ell+ah(j+2-h)\big)
       \le p_h\left(1-\frac{h-1}{j+1}\right)(\ell+aj).
\]
For \(h=j+l\), \(l\ge1\), the coefficient is
\[
                 \frac{bq_l}{j+1}\big((1-l)\ell+a(2-l)(j+l)\big).
\]
Divide the absolute value by \(b(\ell+aj)\). The result is at
most \(q_1/j\) for \(l=1\) and
\((l-1)(1+l/j)q_l/(j+1)\) for \(l\ge2\).
Multiplying the coefficient equation by \(R^k/(bZ_k)\) now yields
\[
 \begin{split}
 1&\le S+T,\\
 S&=\frac{1+(1+s)R+\sum_{h=2}^{j-1}
                 (1-(h-1)/(j+1))p_hR^h}{b R^j},\\
 T&=\frac{q_1R}{j}+\sum_{l\ge2}
         \frac{l-1}{j+1}\left(1+\frac lj\right)q_lR^l .            \tag{4}
 \end{split}
\]

By (1), at \(j=4\),
\[
 S\le\frac4{81}\left(\frac1{.924}+3.6+.8\frac{3^2}{2}
                                       +.6\frac{3^3}{6}\right)<.543.
\]
Here \(p_hR^h/x=3^h w^{h-1}/h!\). For \(j\ge5\), use
\[
 S\le\frac5{243}\left(\frac1{.693}+3.5+e^3-4\right)<.434 .
\]
Since \(\lambda R\le3\), the bound on \(T\) is largest at \(j=4\),
by the factorial ratios. There
\[
 T\le\frac3{20}+\frac65\sum_{l\ge2}\frac{(l-1)3^l}{(l+3)!}<.44 .
\]
For instance sum through \(l=8\) and use a geometric upper bound
of ratio \(1/3\) thereafter. The bounds on \(e\) above use
\(e<2.72\) by the exponential series. Thus (4) is impossible,
proving the claim. The [rational checker](check_gamma_window.py)
verifies these constants.

## The signed delayed term

Suppose now that \(C_{m-1},\ldots,C_{m-j}>0\). We claim
\[
       \sum_{l=1}^{m}q_l\big(m-l+a(j+l)\big)C_{m-l}\ge0 .          \tag{5}
\]
At \(\lambda=0\) it is zero. Otherwise multiply by \(R^m\);
the absolute terms become \(v_l Z_{m-l}\) with
\[
 v_l=q_lR^l\left(1+\frac{al}{m-l+aj}\right).
\]
For \(1\le l<m\), \(v_{l+1}/v_l\le3/j<1\) by dropping the
parenthesis in the denominator and bounding the next one by
\(1+(l+1)/j\). The first \(j\) terms are positive, and together
are at least \(v_j\max_k Z_k\) by (2).

If \(m\le j+1\) the tail costs strictly less than this amount.
Otherwise put \(k=m-j\ge2\). In \(v_{j+1}/v_j\), the ratio of the
parentheses equals
\[
 1+\frac{a(k+aj+j)}{(k-1+aj)(k+2aj)}
 \le 1+\frac1j+\frac{aj}{2(1+aj)^2}\le\frac{11}{8}.
\]
Consequently
\[
 \frac{\sum_{l>j}v_l}{v_j}
 \le \frac{11}{24}+\sum_{r\ge2}(2+r/4)3^{-r}
 =\frac{11}{24}+\frac7{16}<1 .
\]
Here each factorial ratio after position \(j\) costs at most
\(3/(2j+1)\le1/3\). This proves (5), strictly at \(\lambda>0\).

## The window

Induct on the later index \(n\le N+1\). For \(n<2j\) the
nonconstant rows have degree one, so the comparisons through \(N\)
follow by transitivity, and the farthest comparison to a constant
is automatic. For \(n\ge2j\), set \(m=n-j\). At a root of \(F_m\)
choose the common sign so \(C_{m-1}>0\). The prior comparisons give
\[
 C_{m-1},\ldots,C_{m-j}>0,\qquad
 C_{m+1},\ldots,C_{m+j-1}<0.
\]
In the coefficient of degree \(m+j\) of \(D\,zC'+azD'C=0\), the
short contribution to \((m+j)C_{m+j}\) is therefore strictly
negative. The delayed contribution is \(-b\) times (5), since
\(C_m=0\). Hence \(C_{m+j}<0\).

At the \(i\)-th root of \(F_m\) from the right, the unadjusted
sign of \(F_{m-1}\) is \((-1)^{i-1}\). Thus \(F_n\) has sign
\((-1)^i\) there. Its degree is one larger, and the signs at zero
and minus infinity give exactly one root in each required open
interval, proving simplicity and the farthest comparison. This
also covers \(n=N+1\).

For \(n\le N\) the same-rank roots move strictly right by hypothesis.
The next-rank roots of \(F_n\) lie strictly to the left of the
corresponding roots of \(F_{n-j}\) by the farthest comparison,
hence also to the left of those of all intervening rows. This
finishes the induction.

At the first failed adjacent step the two rows strictly follow
the same row \(F_{n-j}\) when \(n\ge2j\). Thus their common ranks
are confined to corresponding gaps of this row, including exterior
gaps. For \(n<2j\) there is at most one rank. In particular on a
continuous parameter path from a successful finite prefix, the
first loss of strictness involves an adjacent common negative zero
of the same rank. To see this, take the earliest failed step at
the boundary parameter. The preceding prefix is still strict, and
the extra-row assertion gives simple roots in the new row. Their
order varies continuously there, so some same-rank inequality must
become equality.
