# A compulsory first row and the order of full-column gamma coefficients

Fix \(n\ge3\). Let \(N_{p,h}\) count length-\(n\) Motzkin excursions with \(p\) up steps and exactly \(h\) positive interior times. Write \(N^1_{p,h}\) for the number with positive height at time one. The matrix \((N^1_{p,h})_{1\le p\le\lfloor n/2\rfloor,\,1\le h\le n-1}\) is totally nonnegative. Its last two columns are equal when \(n\ge3\). The matrix \((\sum_h N^1_{p,h}\binom{h-1}{m})_{p,m}\) is therefore totally nonnegative, also for arbitrary \(m\). These are the gamma coefficients of the mixed terms in which row one is compulsory and the remaining \(m\) specified columns have full height.

There is a strict comparison in the actual weighted board. Fix any number of full-height columns with independent nonnegative weights. Add any number of height-one columns. Increasing their total weight strictly increases the ratio of the new to old gamma coefficients with the up-step index, for every index \(0\le p\le\lfloor n/2\rfloor\). Thus their gamma-polynomial ratio is strictly increasing on the positive axis.

## Counting and factoring the first-row kernel

Put \(a_p=(n-p-1)!/(p!(n-2p)!)\). For \(p\ge1\) the [second-largest-element law](full-columns-total-positivity.md) gives \(N_{p,h}=a_p(n-h)\binom{h-1}{p-1}\). Removing a horizontal first step preserves the up-step count and number of positive times. Subtract its count at rank \(n-1\), interpreted as zero when \(n=2p\). We obtain for \(p\le h\le n-1\)
\[
 N^1_{p,h}
 =\frac{a_p}{n-p-1}\binom{h-1}{p-1}\big[(p-1)(n-h)+n-2p\big].         \tag{1}
\]
The denominator is positive for \(n\ge3\). Values with \(h<p\) vanish. The special rank \(n=2\) has a single feasible positive up-step index and can be read directly.

To factor the matrix, remove its positive row scales and put \(k=p-1,\ d=n-k-2\). Its resulting entries are
\[
             g_k(h)=\binom{h-1}{k}\big[d+k(n-h-1)\big].
\]
At \(h=1\) this is \(n-2\) if \(k=0\), otherwise zero. For \(1\le h\le n-2\),
\[
                 g_k(h+1)-g_k(h)
              =(k+1)(n-h-2)\binom{h-1}{k-1}.                         \tag{2}
\]
For \(k=0\) use a zero binomial with lower index \(-1\). For \(k\ge1\) this follows by the one-step Pascal identity and \(k\binom{h-1}{k}=(h-k)\binom{h-1}{k-1}\). Thus the matrix with first column \(g_k(1)\) and later columns the forward differences is a positive scalar block followed by a scaled transposed Pascal block, with the final column zero. It is totally nonnegative. Cumulative summation amounts to right multiplication by the totally nonnegative matrix \((\mathbf 1_{i\le h})\), whose minors are zero or one by subtracting successive columns. This proves the first assertion and the equality of the last two columns. Multiplying by the Pascal matrix \((\binom{h-1}{m})\) proves the assertion for all specified full-height selections.

## A height-one weight on an arbitrary weighted rectangle

For the fixed full-height columns put \(w_m=e_m(\mathbf w)\), \(W(h)=\sum_m \binom hm w_m\), with \(w_0=1\). The integer sequence \(W(h)\) is strictly positive and log concave. Indeed
\[
    W(h+1)/W(h)=1+\sum_m \nu_h(m)\,w_{m+1}/w_m,\qquad
    \nu_h(m)=\binom hm w_m/W(h),
\]
with terms restricted to the positive support of the weights \(w_m\). The ratios \(w_{m+1}/w_m\) decrease by Newton's inequalities, including the final ratio zero. The laws \(\nu_h\) increase in likelihood-ratio order as \(h\) increases, by the two-by-two minors of the Pascal matrix. The displayed expectation therefore decreases. This also follows by pairing two summation indices directly. Thus \(W(h-1)/W(h)\) is nondecreasing for \(h\ge1\).

Let the total height-one weight be \(v\ge0\). At most one of these columns can be used. If it is used, time one must be positive, leaving \(h-1\) positive times for the full-height columns. Consequently \(\gamma_p(v)=\gamma_p(0)(1+v\,b_p)\), where \(b_0=0\) and
\[
 b_p=\mathbb E_{\mu_p}\left[
  \left(1-\frac{n-2p}{n-p-1}\left(1-\frac1{n-h}\right)\right)
                 \frac{W(h-1)}{W(h)}\right],\qquad
 \mu_p(h)=\frac{N_{p,h}W(h)}{\sum_z N_{p,z}W(z)} .
\]
The factor in parentheses is \(N^1_{p,h}/N_{p,h}\) by (1). It is nondecreasing in \(h\) and increases strictly in \(p\) whenever \(h<n-1\) and both probabilities are defined. For comparing \(p\) and \(p+1\), use the same displayed formula down to \(h=p\) for the latter as an extension; its values there are nonnegative and monotone. The factor \((n-2p)/(n-p-1)\) decreases strictly in \(p\) since \(n>2\). The conditional laws \(\mu_p\) increase in likelihood-ratio order by (1) of the order-statistic theorem and the order-preserving column tilt \(W(h)\). Therefore \(b_{p+1}>b_p\): when \(1\le p<\lfloor n/2\rfloor\), \(\mu_p\) gives positive mass to \(h=p<n-1\), and \(b_1>0\) by an excursion starting with an up step. Finally \((1+v'b)/(1+vb)\) is strictly increasing in \(b\) for \(v'>v\). This proves the stated strict comparison at every up-step index, and summing the positive two-by-two derivative terms proves it on the positive gamma axis.
