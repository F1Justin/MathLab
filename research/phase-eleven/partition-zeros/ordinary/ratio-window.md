# An explicit full interlacing window from adjacent coefficient ratios

For integers \(N\ge j\ge 2\), let
\[
 P_{n,j}(c,t)=n![z^n]\exp\left(cz+\sum_{h=2}^{j-1}z^h/h!
                      +t\sum_{h\ge j}z^h/h!\right).
\]
Use the directed order in which the newer rightmost root lies farther
right. Constant rows have empty root lists.

**Theorem.** If
\[
                  j^2\ge 8N(1+\log(2N)),                         \tag{1}
\]
then for every \(c\ge1\), all rows \(0\le n\le N\) have exactly
\(\lfloor n/j\rfloor\) simple negative roots. Any two rows in this
prefix at distance \(1,\ldots,j\) strictly interlace in the directed
order. There is no further lower bound on \(N\).

The main step is a sign test at **every** old root. We subtract a
multiple of the old row from its successor. Of the two resulting
alternating tails, the one on the lower powers strictly dominates.
To retain strictness even for two close roots of the two rows, the
test compares the increments of consecutive coefficient ratios.

The [upstream coefficient argument](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-7139029318)
gives individual simple negative rows for \(n\ge64\) and
\(j(j+1)>24n(1+\log(2n+1))\), as well as for \(n<5j\).
The [earlier growing-cutoff argument](../../../priority-frontier/partitions/growing_threshold.md)
uses the same translated coefficient coordinates as below. It gives
full windows for sufficiently large \(N\) at
\(j\ge3\sqrt N\log N\) and individual real-rooted rows further down.
The [two-insertion argument](../../../priority-frontier/partitions/coefficient_row_shifts.md)
also centers the multiplier at an old zero in its analytic
comparison. Its [logarithmic-window extension](../../../priority-frontier/partitions/logarithmic_window_interlacing.md)
assumes \(j=o(\sqrt n)\). The [Gamma concentration](../../../phase-ten/ordered/growing-degrees.md)
and [all-shape growing-degree bounds](../../../phase-ten/ordered/all-shapes-growing-degrees.md)
concern individual rows. Here the finite estimate (1) yields all
adjacent signs directly from positive coefficients and their ratios.

## An adjacent sign criterion

Let \(f(y)=\sum_{i=0}^d a_i y^i,\ g(y)=\sum_{i=0}^{d'} b_i y^i\)
have strictly positive coefficients, \(d'\in\{d,d+1\}\). Put
\[
 \lambda_i=a_{i-1}/a_i\ (1\le i\le d),\qquad
 \mu_i=b_{i-1}/b_i\ (1\le i\le d'),
\]
\[
 r_i=b_i/a_i \ (0\le i\le d),\qquad
 \eta_i=\log(r_i/r_{i-1})\ (1\le i\le d).
\]
Assume the successive \(\lambda_i\)'s and the successive \(\mu_i\)'s
each increase by factors greater than \(80\). Assume \(\eta_i>0\)
for \(1\le i\le d\) and \(\eta_l\le 2\eta_{l+1}\) for \(1\le l<d\).
For \(1\le l\le d\) such that \(l+1\le d'\), suppose
\[
 \frac{\mu_{l+1}}{\lambda_l}>
  \frac32\min\left\{1+\frac{\eta_{l+1}}{\eta_l},
                          1+\frac1{\eta_l}\right\},             \tag{2}
\]
where the first entry of the minimum is omitted for \(l=d\).
Then \(f\prec g\).

Indeed the \(k\)-th root magnitude of \(f\), counted from zero, lies in
\((10\lambda_k/11,11\lambda_k/10)\). At the left endpoint the term of
index \(k-1\) dominates. The neighboring terms have sizes at most
\(10/11\) and \(11/800\) of its size, and beyond those neighbors each
further outward step costs a factor at most \(11/800\).
At the right endpoint the same argument applies to term \(k\).
The intervals are disjoint and the sign changes exhaust the degree.
The same proof applies to \(g\).

At such a root \(-x\) evaluate \(g(-x)-r_k f(-x)\). Index \(k\)
vanishes. Read the terms on either side outwards from \(k\).
The nonempty lower list starts with sign \((-1)^k\), and the upper
list, if present, starts with sign \((-1)^{k+1}\). Both alternate.
In the lower list the ratio of sizes at \(l-1,l\), where \(1\le l<k\),
is
\[
 \frac{\lambda_l}{x}\frac{r_k-r_{l-1}}{r_k-r_l}
 \le \frac{\lambda_l}{x}\left(1+\frac{\eta_l}{\eta_{l+1}}\right)
 < \frac{33}{800}.
\]
Here \(1-e^{-v}\le v\le e^v-1\) for \(v\ge0\). In the upper list
the ratio at \(l+1,l\), \(k<l\le d,\ l+1\le d'\), is
\[
 \frac{x}{\mu_{l+1}}\frac{1-r_k/r_{l+1}}{1-r_k/r_l},
\]
with \(1/r_{d+1}=0\) if needed. The second factor is at most
\(1+1/\eta_l\), since \(r_k/r_l\le e^{-\eta_l}\).
When \(l<d\) it is also at most \(1+\eta_{l+1}/\eta_l\), by
subtracting 1 from the factor. Thus (2) makes this ratio less than
one as well, since \(x<11\lambda_k/10\le11\lambda_l/10\).

It remains to compare the first terms of the two lists. If the upper
list occurs, its first magnitude divided by the first lower magnitude
is exactly
\[
 \frac{x^2}{\lambda_k\mu_{k+1}}\,
 \frac{1-e^{-\eta_{k+1}}}{1-e^{-\eta_k}}
  <\left(\frac{11}{10}\right)^2\frac23=\frac{121}{150}.
\]
At a degree jump with \(k=d\), take the numerator of the last
fraction to be 1. Indeed \(1/(1-e^{-\eta_k})\le1+1/\eta_k\),
while the numerator is at most 1 and, when defined, at most
\(\eta_{k+1}\). Thus (2) applies at \(l=k\).
The alternating lower sum retains at least \(1-33/800\) of its
first term in magnitude, strictly more than the whole upper sum.
Hence \(\operatorname{sgn}g(-x)=(-1)^k\).
The signs at the old roots, at zero, and at the far left prove the
criterion. The constant cases follow from the degrees.

## A finite ratio estimate for the remaining labels

First take \(c=1\) and translate \(t=1+y\). With
\[
 U(z)=\exp(e^z-1),\quad H(z)=\sum_{a\ge0}\frac{j!z^a}{(j+a)!},
 \qquad A_{m,k}=[z^m]U(z)H(z)^k ,
\]
the coefficient of \(y^k\) in \(P_{v,j}(1,1+y)/v!\) is
\[
                       a_{v,k}=\frac{A_{v-jk,k}}{k!(j!)^k}.
                                                                    \tag{3}
\]
Use \(A_{m,k}=0\) for \(m<0\). For fixed \(k\) the sequence
\(A_{m,k}\) is log-concave in \(m\). Here are details to keep the
estimate self-contained. Write \(b_m=[z^m]U\). Then
\[
 m b_m=\sum_{h=1}^m b_{m-h}/(h-1)! .
\]
For \(m\ge1\) let \(E_m\) denote expectation under the probabilities
\(b_{m-h}/((h-1)!m b_m)\) on \(1\le h\le m\). If \(m\ge2\) and
log-concavity holds through \(m\), the ratio of these probabilities to those at
\(m-1\) increases weakly in \(h\) on the common support, with the
extra mass at \(m\). Thus \(E_m[1/h]\le E_{m-1}[1/h]\), by
pairing the two sums in the difference of expectations. As
\[
 \frac{b_{m+1}}{b_m}=\frac{1+m E_m[1/h]}{m+1},
\]
and each expectation is at most 1, this proves the next step from
\(b_0=b_1=b_2=1\). The coefficients of \(H\) are log-concave
by their ratios. Convolution preserves the property because
nonnegative sequences on interval supports are log-concave exactly
when their lower triangular Toeplitz matrices have nonnegative
two-by-two minors. Apply Cauchy–Binet to the product.

For \(N<2j\) the positive-degree rows are linear. For \(j\le v<2j\)
their linear coefficient divided by their constant coefficient in
the translated variable is \(\sum_{h=j}^v b_{v-h}/(h! b_v)\).
This strictly increases at each step by log-concavity and the new
term. Translation preserves order and the original rows are positive
at \(t\ge0\). This proves adjacency in the linear case.

Suppose now \(N\ge2j\). Set \(R=\log(2N)\) and \(L=\lfloor j/4\rfloor\).
By (1), \(j\ge16(1+R)\), \(R>4\) and \(L>4R\). Put
\[
                 u_{m,k}=A_{m-1,k}/A_{m,k},\qquad p(u)=u e^u .
\]
For \(1\le m\le N,\ 0\le k\le N/j\) we claim
\[
          u_{m,k}<R,\qquad m-\tfrac14 <p(u_{m,k})<m+j/4.         \tag{4}
\]
The exact insertion identity is
\[
 b A_{b,k}
   =\sum_{h\ge1}\frac{A_{b-h,k}}{(h-1)!}
     +k\sum_{h\ge1} h\,[z^h]H\, A_{b-h,k-1},                    \tag{5}
\]
where the last term is absent if \(k=0\).
Take \(b=m+L-1\). For \(1\le h\le L\), the ratio
\(A_{b-h,k}/A_{b,k}\) is a product of \(h\) ratios at indices
at least \(m\), hence at least \(u_{m,k}^h\). If \(u_{m,k}\ge R\)
then (5) gives \(b\ge R e^R(1-R/L)>N+L\), a contradiction.
Indeed the omitted sum of \(R^h/h!\) for \(h\ge L\) is at most
\(R e^R/L\).
For \(u=u_{m,k}<R\), the same truncation gives
\[
 p(u)\le m+L-1+\frac43 R(eR/L)^L<m+L .
\]
Here \(L!\ge (L/e)^L\), the successive tail ratios are below
\(1/4\), and \((4/3)R(3/4)^{4R}<1\) for \(R>4\).
For the lower bound apply (5) at \(b=m\). The first sum after
division is at most \(p(u)\) by log-concavity. Since \(H(0)=1\),
\(A_{m-h,k-1}\le A_{m-h,k}\). The last sum after division,
including its factor \(k\), is bounded by
\[
 k\sum_{h\ge1}h(R/(j+1))^h \le \frac{2NR}{j^2}<\frac14 .
\]
This proves (4).

## Separation and the adjacent increments

Write \(\lambda_{v,i}=a_{v,i-1}/a_{v,i}\).
For \(v\le w\le\min(v+1,N)\) and \(i\ge1\) such that both
\(\lambda_{v,i},\lambda_{w,i+1}\) exist, let \(M=v-(i-1)j\).
Then
\[
 \frac{\lambda_{w,i+1}}{\lambda_{v,i}}>
 \frac{15}{16}\exp\left(\frac{2j^2}{3(1+R)(M+j/4)}\right)>80.      \tag{6}
\]
Indeed, for \(m\ge0\) in range,
\[
  1\le A_{m,k+1}/A_{m,k}
    \le \sum_{h\ge0}(R/(j+1))^h<16/15
\]
by (4) and convolution. Apply the lower bound to \(a_{v,i}/a_{v,i-1}\)
and the upper bound to \(a_{w,i+1}/a_{w,i}\) in (3). The quotient
in (6) is at least
\[
 \frac{15}{16}\frac{i+1}{i}
       \prod_{h=0}^{j-1}\frac{u_{M-h,i-1}}{u_{w-ij-h,i}} .
\]
All ratio indices are positive. Each numerator index exceeds the
corresponding denominator index by \(j\) or \(j-1\), so their
\(p\)-values differ by at least \(2j/3\) by (4). Since
\(dp/d\log u=(1+u)p(u)\), each log ratio is at least
\(2j/[3(1+R)(M+j/4)]\). This proves the first bound.
For the second, \(M+j/4\le 9N/8\) and (1) give an exponent at
least \(128/27>9/2\), with \((15/16)e^{9/2}>80\).

Use the criterion on rows \(n,n+1\le N\), taking
\(a_i=a_{n,i},\ b_i=a_{n+1,i}\). Let \(m_i=n+1-ij\) and
\(p_i=p(u_{m_i,i})\) for \(0\le i\le d=\lfloor n/j\rfloor\).
Then \(r_i=1/u_{m_i,i}\). From (4),
\[
 \tfrac23j\le p_{i-1}-p_i\le \tfrac43j,\qquad
 \eta_i=\int_{p_i}^{p_{i-1}}\frac{dq}{D(q)},\quad
 D(p(u))=(1+u)p(u).
\]
Since \(D\) increases, \(\eta_i>0\) and
\(\eta_i/\eta_{i+1}\le2\) wherever both exist.

If \(m_l\ge2j\), the index \(l+1\) occurs in the old row and
\[
 \frac{\eta_{l+1}}{\eta_l}
 \le 2\frac{D(p_{l-1})}{D(p_{l+1})}
 \le 2\left(\frac{p_{l-1}}{p_{l+1}}\right)^2
 \le 2\left(\frac{m_l+5j/4}{m_l-j-1/4}\right)^2<25 .
\]
For the middle inequality use
\((1+v)/(1+u)\le v/u\le p(v)/p(u)\) for \(v\ge u>0\).
Thus (6) proves (2).

If \(m_l<2j\), then \(p_{l-1}<13j/4\), giving
\(\eta_l>1/(5(1+R))\). For \(R\le8\), the bound 80 in (6)
exceeds \((3/2)(1+5(1+R))\). For \(R\ge8\) apply (6) with
\(M=m_l+j-1<3j\). Its exponent is greater than
\[
 \frac{j}{5(1+R)}
 \ge\frac{2e^{R/2}}{5\sqrt{1+R}}\ge\frac34 R .
\]
The last comparison holds at 8 and the ratio increases thereafter.
Likewise \((15/16)e^{3R/4}>(3/2)(1+5(1+R))\) for \(R\ge8\).
This proves (2), including a jump of degree. The same-row cases in
(6) give the separate ratio gaps needed by the criterion.

Thus all adjacent rows through \(N\) interlace strictly at \(c=1\).
Translation preserves simplicity and direction, and positivity of the
original coefficients excludes \(t\ge0\). The
[prefix and singleton theorem](ordinary-new.md)
now gives all distances through \(j\) and all \(c\ge1\).

This proof uses no asymptotic input or finite search. Its scale comes
from the lower bound on the neighboring ratio gaps in (6). It does
not give unrestricted adjacency at a fixed threshold, or an extension
of the rightmost-root induction for all histories outside (1).
