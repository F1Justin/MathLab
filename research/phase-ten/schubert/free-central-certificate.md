# Certifying the central free spectrum with rational samples

**Theorem.** For every \(3\le H\le K\), every \(0\le r\le1/2\) and every present free mixed group of the two long columns, \(Q^*_{G,H,K}(r)>0\). Kanako certified all 74,501 required whole-interval inequalities at \(26\le K\le749\). The remaining cases follow from the stated analytic bounds, the exact diagonal identity and the bounded-height certificates at \(K\le25\). This result covers the entire central half of the free spectrum at arbitrary heights. [All batches and their lower enclosures](../verification/free-central-all.json)

The [bounded-frequency theorem](free-frequency-cutoff.md) reduces \(0\le r\le1/2\) to finitely many heights. The [worker entry point](check_free_central.py) and [integer kernel](check_free_central.cpp) certify whole intervals of \(r\) for a chosen batch of second heights. The compiled calculation uses integer arithmetic throughout. This document gives the error and coverage argument independently of the numerical minima returned by a successful batch.

For \(26\le K\le749\), test the empty group whenever \(K<337\) and a decorated group whenever
\[
 (K-H-1)H+2(H-2)(H-1)-56H-2064<0,
 \qquad 3\le H<K .
\]
Every other pair in that range is already covered by the strict analytical lower bound. For \(H=K\) use \(Q^*_{K,K}=Q^*_{K-1,K}\). Smaller heights have the bounded-height all-rank certificate including their strictly positive leading free coefficient.

## Exact integer sample errors

With a batch of maximum second height \(L\) and a positive integer panel density, set \(M=L\cdot\mathrm{density}\). For \(m=0,\ldots,M-1\) choose the exact rational point
\[
 t_m=\frac{2m+1}{2M},\qquad r_m=\frac{1-t_m^2}{2(1+t_m^2)} .
\]
All sample coordinates are positive, and \(r_m>1/(4M)\). Let \(S=2^{46}\), and let a stored integer denote its value divided by \(S\). Every division during recurrence and multiplication truncates towards zero, with absolute residual less than \(1/S\). Compute the forward \(A_j\) and free reverse \(V_j=U_{j-1}\) using the *exact* rational \(r_m\) in each recurrence, with exact \(A_0=V_1=1,\ V_0=0\) and a one-unit truncation for \(A_1=r_m\).

For either recurrence the new value is \(x_{j+1}=r_m x_j+\rho_j(r_m x_j-x_{j-1})\), with \(\rho_j=j/(j+3)\) in the forward sequence and \(\rho_j=1\) in the reverse. The state \((r_m x_j-x_{j-1},u x_j)\), \(u=\sqrt{1-r_m^2}\), is advanced by a rotation times \(\mathrm{diag}(\rho_j,1)\). Its operator norm is at most one. A residual of magnitude \(e\) in the next value perturbs the state by \((r_m e,ue)\), of norm \(|e|\). Iterating gives errors in either scalar through index \(k\) bounded by \(k/(uS)<2k/S\). The integral and trigonometric representations bound the exact scalars by \(1\) and \(1/u<1.16\), respectively.

Write \(y=(r_m^2-1)/4\), \(b=r_m^2+y\). Constructing the masks from the rounded \(r_m\) incurs less than two fixed-point units in its square, two additional units in \(y\) and four units in \(b\). The sum of the absolute true short-mask coefficients is at most \(2.75\), including the combined group. The two multiplications in a grouped mask each cost at most one unit, and its coefficient errors times the bounded forward values cost fewer than ten units in total. Consequently the error in each stored \(F_j\), \(j\le k,\ k\ge26\), is at most \(8k/S\). Also \(|F_j|\le2.75\), and the rounded \(A,V\) are bounded by 1.01 and 1.17. A single product \(F_j V_j\) then has error less than \(16k/S\). A product \(F_j A_{k-j}\) has error below \(15k/S\), and its subsequent multiplication by \(V_k\) gives total error below \(24k/S\). The stored raw drift \(r_m C\), with \(C=0,1,1+2b,1+2y\) as applicable, costs fewer than 16 units.

The kernel sums \(r_m Q^*\) before dividing by the exact positive sample coordinate. Each physical new pair contributes its drift, two single products, and one triple product. The total error is below \(100K/S\) per pair through height \(K\), including pairs formed earlier than 26 by taking the upper index bound \(K\ge26\) in the same estimates. At first row 2 only the first original mask is counted in the combined group, with the same two single products and drift as the first group. The column at second row \(k\) is accumulated over first rows \(j\); adding its prefix through \(H\) to the previous height gives \(Q^*_{H,k}\). A newly appearing first row copies the previous diagonal since it had no earlier permissible second row. At most \(HK\) physical row pairs contribute. Hence adding and subtracting \(100HK^2\) integer units to the raw total, dividing by \(Sr_m\), and rounding outwards to a multiple of \(2^{-16}\) gives a rigorous sample enclosure.

In the supported ranges \(M\le16\cdot749\), the unreduced coordinate numerator and denominator are below \(2^{32}\). The scalar arrays and each single or triple product fit signed 64-bit after rescaling. Before rescaling, their signed 128-bit products are below \(2^{98}\). The forward recurrence before its rational division is below \(2^{92}\), and the total before any sample output has magnitude below \(20S HK\). Multiplication by the coordinate denominator and \(2^{16}\) stays below \(2^{120}\). The sample enclosure itself fits signed 64-bit by \(r_m>1/(4M)\). No floating-point evaluation enters these decisions.

## From the samples to the closed interval

For a fixed pair and group, the free quotient is a polynomial in \(r^2\) of degree at most \(D=K-1\), by the [mixed degree bound](double-large-height.md). Set \(r=\tfrac12\cos(\alpha/2)\). The resulting \(q(\alpha)\) is an even real trigonometric polynomial of degree at most \(D\), and its extrema on the circle are attained on \([0,\pi]\). At the sample sites \(\alpha_m=4\arctan t_m\). Since \(|d\alpha/dt|\le4\), every \(\alpha\in[0,\pi]\) is within \(2/M\) of a sample, including the two endpoints.

The trigonometrical Bernstein bound gives \(\|q''\|_\infty\le D^2\|q\|_\infty\). One elementary proof first obtains \(\|q'\|_\infty\le D\|q\|_\infty\). If a larger derivative occurred, take a cosine of frequency \(D\) and amplitude slightly larger than \(\|q\|_\infty\) whose value agrees there and whose slope points in the same direction. At the cosine's alternating extrema the difference changes sign in every half-wave. In the half-wave containing the prescribed point the derivative of the difference there points against the required change of sign, forcing at least three zeros in that half-wave. This exceeds the zero count \(2D\) on one circle. Applying the first derivative bound again proves the stated second derivative estimate.

Let \(m_*\) be the least sample lower endpoint and \(A_*\) the largest absolute sample enclosure endpoint. The derivative vanishes at each true extremum, even at \(0,\pi\). Taylor's bound gives \(\|q\|_\infty\le A_*+\lambda\|q\|_\infty\) and \(\min q\ge m_*-\lambda\|q\|_\infty\), with \(\lambda=2D^2/M^2<1\). The checker therefore records the rigorous whole-interval lower bound
\[
                   m_*-\frac{2D^2 A_*}{M^2-2D^2},
\]
rounded down to the sample output scale. A strictly positive final bound proves that height pair and group on all of \([0,1/2]\).

## Upper angular bands

The optional `--band L R` uses rational endpoints \(a=L/64,b=R/64\) with \(32\le L<R\le63\). The three adjacent choices \([32,48],[48,60],[60,63]\) have last potentially required second heights 193, 367 and 726, respectively. Indeed whenever \(K^2(4096-R^2)\ge128^2\cdot4096\) the [large-frequency theorem](free-frequency-cutoff.md) makes every second-height increment positive on the whole band. The [short-first theorem](free-scaled-polynomials.md) already covers every point in the band when \(400H^2(4096-L^2)\le17^2\cdot4096\). For all other pairs with \(26\le K\) up to the indicated limits the checker tests each full group polynomial. The exact same diagonal identity propagates signs on the infinite tail.

At \(t_m=(2m+1)/(2M)\) choose \(r_m=a+(b-a)t_m^2(3-2t_m)\), which is rational. The contracted Jacobi states give scalar errors at most \(6k/S\) since \(u\ge\sqrt{127}/64>1/6\). Here \(|V|<6\), the sum of the absolute grouped mask coefficients is at most 4, and the rounded \(A,V\) have magnitude below 1.01 and 6.01. The mask error is then below \(26k/S\) through any \(k\ge26\): the rounded short coefficients contribute at most 14 additional integer units after multiplication. In particular the rounded square has error below three units, \(y\) below two, \(b\) below five; there are at most two rounded products in a mask. The two single terms each cost below \(183k/S\); the first product in the triple costs below \(52k/S\) and its final multiplication below \(338k/S\) in total. The drift error is below 20 units. The kernel consequently uses an allowance of \(1000HK^2\) integer units for each accumulated raw quotient. It rounds outwards at scale \(2^{-16}\) before and after dividing by \(r_m\). With the supported mesh the coordinate denominator \(64(2M)^3\) is below \(2^{50}\); its product with \(k+3\) fits signed 64-bit. The undivided recurrence numerator is below \(2^{110}\). The two-stage output rounding keeps the largest intermediate below signed 128-bit throughout.

To enclose the band let \(r=a+(b-a)(1+\cos\alpha)/2\) for \(0\le\alpha\le\pi\). The polynomial in \(r\) has degree at most \(2(K-1)\). For \(w=t^2(3-2t)=(1+\cos\alpha)/2\),
\[
 |d\alpha/dt|=\frac{6}{\sqrt{(3-2t)(1+2t)}}\le2\sqrt3 .
\]
Thus the nearest site is at angular distance at most \(\sqrt3/M\). The same curvature argument as above gives the bound with \(\lambda=6(K-1)^2/M^2\), strictly below one at permitted density at least three. The estimator accounts for the full curved band between the samples.

The three protected interval runs cover respectively 71,568 group inequalities in 11 batches, 264,708 in 29 batches, and 1,045,892 in 67 batches. In the last run the integer ranges start at 26 and end at 726 with no gap; every batch has positive minimum and zero failures. The four worker peaks for that band were at most 116,523,008 bytes. Together with the central proof they give **\(Q^*_{G,H,K}(r)>0\) for every height pair and every \(0\le r\le63/64\)**. These are free-limit polynomials. By the first half-wave, short-first, high-frequency and small-angle theorems the remaining free question lies at \(r>63/64,\ \theta>1/1000,\ K\theta>\pi,\ Hu>17/20,\ Ku<25\), after using the increment induction. [Band 32–48](../verification/free-band-32-48.json) · [Band 48–60](../verification/free-band-48-60.json) · [Band 60–63](../verification/free-band-60-63.json) · [Upper triangle reductions](free-scaled-polynomials.md)
