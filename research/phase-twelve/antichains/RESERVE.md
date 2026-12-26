# A reserve for the middle-layer cap

Let $L_{n,K}$ be the minimum Lubell weight of a maximal antichain of the whole Boolean lattice on $n$ points whose members all have size at most $K$. The weight is $\sum_{A\in\mathcal F}\binom n{|A|}^{-1}$. We address [Horn, Paprzycki and Walsh, Section 6, Question 4](https://arxiv.org/pdf/2612.22488v1#page=21).

**Theorem.** For $K=\lfloor n/2\rfloor$,

```math
L_{n,K}\le 2^{-67n/200+O(\log n)}.                    \tag{R1}
```

In fact the argument has a positive margin in the exponent. The exact exponential rate at this cap remains undetermined.

The comparison with [Theorem 7 on independent tests](rank.md) concerns the **expected** weight under its original column distribution. Its best exponent is below $1/3$. Here we set the same columns to zero in every test and exclude unusually short positive witnesses when choosing a realization. The reason for the common zero columns is that every inclusion-maximal failure *below* the cap contains their entire index set. At the cap there is a different cost, from failures omitting an arbitrary fraction of those indices.

## 1. Construction

Choose the exact rational parameters

```math
\begin{aligned}
 \delta&=0.05517,\qquad \tau=1-\delta,\qquad A=1/2-\delta,\qquad w=0.06190,\\
 (a_1,\ldots,a_8)&=(0.32977,0.32977,0.41488,0.43420,\\
 &\hspace{34mm} 0.44059,0.44301,0.44400,0.44444).
 \end{aligned}
```

Take a fixed set $D$ of $d=\lfloor\delta n\rfloor$ points and write $m=n-d$. In test $i$ take independent uniform columns in the vector space of dimension $r_i=\lfloor a_i n\rfloor$ over the field of two elements for the $m$ points outside $D$. On $D$ put zero columns. Take the eight matrices independently and fix one nonzero target in each space. It suffices to take $n$ large.

Call a set positive if its columns span the target in at least one test, and negative otherwise. Use all inclusion-minimal positive sets, together with the inclusion-maximal members of the family of negative sets of size at most $K$. Delete any of the latter lying below a minimal positive. The positive witnesses have size at most $\max_i r_i<K$ by linear independence in a successful test. The two retained families form an antichain. Every set of size at most $K$ contains a minimal positive or extends to a maximal negative, and a deleted negative still extends to a retained positive. Thus each $K$-set contains a member, and the antichain is maximal in the whole lattice.

Throughout write $H(x)=-x\log_2 x-(1-x)\log_2(1-x)$ by continuous extension at the endpoints. We use

```math
\log_2\binom Nj=N H(j/N)+O(\log(N+1))
```

uniformly, by taking the modal term of the binomial law at parameter $j/N$. Integer rounding in the resulting entropy exponents costs $O(\log n)$ uniformly, since changing a count by one changes factorial logarithms by at most that much.

## 2. Short positive witnesses

A minimal positive avoids $D$ and in some test the sum of its columns equals the target. Indeed all its columns must occur with nonzero coefficient in a representation of that target. For each fixed nonempty subset of the $m$ indices and each test the sum is uniform. Therefore the probability of any positive witness of size at most $\lfloor wn\rfloor$ is at most

```math
2^{\,n(\tau H(w/\tau)-a_1)+O(\log n)}=o(1).               \tag{R2}
```

The expected weight of the minimal positives above this size is at most

```math
8\,2^{-r_1}\sum_{\lfloor wn\rfloor<j\le K}\binom mj/\binom nj
 \le 2^{-nE_++O(\log n)},\qquad
 E_+=a_1+H(w)-\tau H(w/\tau),                                         \tag{R3}
```

since the binomial ratio decreases with $j$. We will bound negative costs without conditioning on (R2).

## 3. Maximal failures below the cap

Such a failure contains all of $D$. Fix its remaining $j$ points and put $x=j/n$. Its probability of failing all eight tests is at most

```math
2^{-\sum_i(j-r_i)_+}.
```

In each failed test some functional vanishing on the chosen columns takes value one at the target. A union bound over the $2^{r_i-1}$ functionals and test independence give the estimate.

Expose just those $j$ columns in each test and suppose they fail. The probability that a new outside point passes test $i$ upon addition is at most $2^{-\max(1,r_i-j)}$. Its column must lie in the target translate of the current span, which has dimension at most $\min(j,r_i-1)$. With $u=\lceil\log_2 n\rceil$ and $s=\#\{i:r_i\le j+u\}$, the chance of a positive extension is at most $1-2^{-s}+8/n$. The $m-j$ outside points use independent columns. All of them must give positive extensions.

If $s=0$ the probability is at most $(8/n)^{m-j}$ with $m-j\ge n-K$. Otherwise $s\ge2$ because the first two dimensions coincide. Set

```math
b_s=-\log_2(1-2^{-s}),\qquad
 \Phi(x)=H(\delta+x)-\tau H(x/\tau).
```

Summing over the $\binom mj$ choices with weight $1/\binom n{d+j}$, the expected contribution is at most $2^{-nE_s(x)+O(\log n)}$, where

```math
E_s(x)=\sum_{i\le s}(x-a_i)+b_s(\tau-x)+\Phi(x).
```

Here we used $\sum_i(j-r_i)_+\ge sj-n\sum_{i\le s}a_i$, even when the last active test has dimension just above $j$. We have $x\ge a_s-O(\log n/n)$ and

```math
E_s'(x)=s-b_s+\log_2\frac{x}{\delta+x}>0\qquad (x\ge 0.32,\ x<\tau).
```

Thus $E_s(a_s)$ is a sufficient lower bound up to $O(\log n/n)$.

## 4. All failures at the cap

A $K$-set can omit any $l$ of the reserved points. It then has $J+l$ active points, $J=K-d$. All $r_i<J$ for large $n$. The same bound using functionals now gives expected weight at most

```math
\begin{aligned}
 &\frac{2^{-\sum_i(J-r_i)}}{\binom nK}
      \sum_{l=0}^d\binom dl\binom m{J+l}2^{-8l}\\
 &\qquad\le
 \frac{2^{-\sum_i(J-r_i)}\binom mJ}{\binom nK}
       \left(1+\frac{m-J}{256(J+1)}\right)^d
 =2^{-n E_{\rm cap}+O(\log n)},\\
 & E_{\rm cap}=\sum_i(A-a_i)+\Phi(A)-
             \delta\log_2\left(1+\frac{1}{512 A}\right).
 \end{aligned}                                                       \tag{R4}
```

The inequality uses decreasing consecutive binomial ratios. Counting only those sets containing $D$ would omit the last term of this exponent.

## 5. Numerical margins and existence

The exponents admit the following lower bounds.

```math
\begin{array}{c|cccc}
 & E_+ & E_2(a_2)&E_3(a_3)& E_4(a_4)\\ \hline
 \text{lower bound} & .335006 & .335018 & .335026 & .335033\\
 \hline
 & E_5(a_5)&E_6(a_6)&E_7(a_7)&E_8(a_8)\\ \hline
 \text{lower bound} & .335049 & .335044 & .335082 & .335246
 \end{array}
```

Also $\tau H(w/\tau)<.32971<a_1$ and $E_{\rm cap}>.33512$. For reproducible rational bounds, first write $y=2^e z$, $1\le z<2$, then use

```math
\log_2 y=e+\frac{\log z}{\log 2},\qquad
 0\le\log z-2\sum_{j=0}^{11}\frac{v^{2j+1}}{2j+1}
 \le \frac{2v^{25}}{25(1-v^2)},\quad v=\frac{z-1}{z+1}.
```

The same sum and error apply at $z=2$, with $v=1/3$, and the error in the natural logarithm is below $1.1\cdot10^{-13}$.

The short-witness event in (R2) has vanishing probability. On its complement, the conditional expected total cost is bounded by the sum of the unconditional estimates in (R3), Sections 3 and 4, divided by the probability of that complement. The division costs a factor $1+o(1)$. Taking some realization at most that conditional average gives (R1). $\square$
