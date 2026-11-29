# Twelve outer zeros at every order for partition thresholds five through eight

29 November 2026

Let $P_{n,j}(t)=\sum_{\mathcal P}t^{\#\{C\in\mathcal P:|C|\ge j\}}$, summed over set partitions of $[n]$. Its degree is $m=\lfloor n/j\rfloor$.

**Theorem.** For $j=5,6,7,8$ and every $n\ge0$, the $\min(12,m)$ zeros of $P_{n,j}$ of largest modulus are negative and simple. If $m>12$, their moduli are strictly larger than the moduli of all remaining zeros.

The finite rows through 2000 and the eventual whole-row theorem came from phase two. The new assertion is uniform in the row index, including the gap between those results. The proof uses an exact compactification of the reciprocal coefficients, an inherited coefficient inequality and a finite interval certificate. The subsequent [all-row classification](partition_classification.md) also covers every interior root. [Alexandersson's question](https://mathoverflow.net/questions/462360/set-partitions-with-big-blocks-real-rooted-polynomials) · [Eventual theorem](../priority-frontier/partitions/fixed_threshold_rows.md) · [Threshold-four precedent](../priority-frontier/partitions/effective_bulk.md)

## Compactifying the row index

Write $n=jm+s,\ 0\le s<j$, and set

$$
A(z)=\sum_{a=1}^{j-1}z^a/a!,\qquad
e^z-1-A(z)=z^jH(z)/j!,\qquad c=j!/(j+1)^j .
$$

The exponential formula gives $P_{n,j}(t)=n![z^n]\exp(A(z)+tz^jH(z)/j!)$. For $m\ge m_0=\lfloor2000/j\rfloor$, put $w=v/(cm^{j+1})$ and form

$$
Q(v)=\frac{m!(j!)^m}{n!}\left(\frac{j+1}{m}\right)^s
       w^mP_{n,j}(1/w)=\sum_{\ell=0}^m b_\ell v^\ell .
$$

With $(m)_\ell$ denoting a falling factorial, coefficient extraction gives

$$
b_\ell=\frac{(m)_\ell}{m^\ell}[u^{s+j\ell}]
\exp A((j+1)u/m)\,H((j+1)u/m)^{m-\ell}.
$$

Let $y=m_0/m,\ \lambda=(j+1)/m_0,\ D(u)=\exp A(\lambda u),\ T(u)=m_0(H(\lambda u)-1)$. Define $f_a(y)=\prod_{r=0}^{a-1}(1-r y/m_0)$ and $C_{d,i}=[u^d]D(u)T(u)^i/i!$. Expanding the power of $H(\lambda yu)=1+T(yu)/m_0$ gives the polynomial identity

$$
b_\ell(y)=\sum_{i=0}^{d} C_{d,i}\,y^{d-i} f_{\ell+i}(y),\qquad d=s+j\ell .
$$

For integer $m$ a falling factorial vanishes when $\ell+i>m$. Only $0\le\ell\le32$ are evaluated. A single real parameter interval $0\le y\le1$ consequently covers every required integer $m$. The code builds $D$ from $D'=\lambda A'(\lambda u)D$, and builds $DT^i/i!$ by repeated truncated multiplication.

## Signs and the disk count

The coefficients of every $P_{n,j}$ are positive through its degree and log-concave. Reversal and geometric rescaling preserve log-concavity, so $b_{\ell+1}/b_\ell$ is nonincreasing for each actual row. For $L=32$ and $v=V>0$, if $r=Vb_L/b_{L-1}<1$, the omitted terms in $Q(Vz)$ have coefficient $\ell^1$-norm at most

$$
E=b_LV^L\,r/(1-r).
$$

This uses only a coefficient theorem for the original partitions. [Coefficient inequality and its proof](../../snapshot/research/partitions/coefficient_ladder.md)

On each accepted dyadic interval in $y$, the verifier finds twelve strictly increasing positive rational numbers $x_k$. At $V_k=x_k^j$ it proves

$$
(-1)^k\sum_{\ell=0}^{L} b_\ell(y)(-V_k)^\ell>E_k,\qquad 1\le k\le12 .
$$

All bounds use outward rounding. The full polynomial is positive at zero, so these tests give twelve distinct negative zeros in $(-V_{12},0)$.

To count every zero by modulus, let $F=\sum_{\ell\le L} b_\ell(y)V_{12}^\ell z^\ell$ and $G(F)(z)=F(\sqrt z)F(-\sqrt z)$. This polynomial squares the zeros and preserves multiplicity. If the omitted coefficient norm is at most $E$, then the transformed error has norm at most $E(2\|F\|_1+E)$ by submultiplicativity. After zero to three iterations, some retained polynomial has its degree-12 coefficient strictly larger in absolute value than the sum of all its other coefficient magnitudes plus the propagated error. Rouché's theorem on the unit circle gives exactly twelve zeros inside and none on the boundary. The twelve distinct real zeros exhaust this count, including multiplicities. Inversion and the positive change of scale return the theorem for $P_{n,j}$.

## Certificate and independent checks

The frozen 30 KiB certificate contains the dyadic cell indices and the twelve rational sign-test points per cell. Replaying it needs Python and python-flint 0.9.0. The verifier checks that the cells tile $[0,1]$ without gaps or overlaps and rechecks every sign, tail and disk inequality at 192-bit precision. An independent API referee reviewed scaling, coefficient construction, truncation error and winding-free disk counts by inspection. The tail inequality uses log-concavity only at $y=m_0/m$ for integer $m$. The independent arithmetic check below builds integer rows and verifies containment of all 33 exact rational coefficients for every residue and each $m=m_0,m_0+1,2m_0$.

~~~sh
python3 outer_roots.py --replay outer_cells.json.gz
python3 audit_outer.py
for j in 5 6 7 8; do
    python3 ../priority-frontier/partitions/check_small_threshold_rows.py "$j" 2000
done
~~~

Running `python3 outer_roots.py` with NumPy rediscovers the cells. Floating-point scores only propose rational points; different successful proposals can change the subdivision.

| $j$ | $m_0$ | Certified dyadic intervals by residue $s=0,\dots,j-1$ |
|---|---:|---|
| 5 | 400 | 32, 32, 34, 41, 47 |
| 6 | 333 | 64, 64, 66, 73, 79, 84 |
| 7 | 285 | 122, 126, 130, 137, 144, 149, 156 |
| 8 | 250 | 218, 226, 233, 247, 261, 276, 292, 312 |

For $m<m_0$ the original integer-row verifier isolates every root, with strict interlacing at each row gap up to $j$. All four finite runs through 2000 were repeated. We also extended each one to 4096, with strict interlacing for every comparison whose larger index is at most 4096, by replacing 2000 with 4096 in the command above. At threshold eight the finite check was subsequently extended to 6000. The all-order calculation certifies the stated twelve outer roots and their separation in modulus. Row-to-row inequalities at unrestricted $n$ require additional estimates.
