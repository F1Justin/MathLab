# 两行延长中的二项式系数比

**引理。** 给定整数 \(q\ge1,\ W\ge1,\ 0\le S\le W\)，置 \(t_{-1}=0\)，令 \(0\le j<q\) 时
\[
\begin{aligned}
 (q-j)t_j&=\binom{S+1}{j+2}+jt_{j-1},\\
 b_j&=\binom{W+2}{j+2},\\
 d_j&=\binom W{j+1}\left(\frac{q+2}{j+1}+\frac{W+1}{j+2}\right)
                   +\binom S{j+2}-2t_j .
\end{aligned}
\]
则在 \(b_j>0\) 的初段，\(d_j/b_j\) 严格递减。其后 \(d_j\le0\)。

这些系数来自[最高两种列高的剥离公式](two-height-empty-interlacing.md#用同一乘子表示两个剥离项)。证明只用二项式恒等式。关键是把相邻两项作差后在 \(\binom Sk\) 基下展开，唯一可能为负的系数可以由左右两项共同补足。

## 相邻差

尾段显然。取 \(0\le j\le\min(q-2,W-1)\)，记
\[
 p=j+2,\qquad r=q-j\ge2,\qquad E=W-S,\qquad
 B=\frac{p^2-1}{r-1}.
\]
\(d_j\) 的第一项除以 \(b_j\) 等于
\[
 \frac{W-j}{W+2}\left(1+\frac{q+2}{W+1}\frac{j+2}{j+1}\right).
\]
从 \(j\) 到 \(j+1\) 它下降严格多于 \(1/(W+2)\)。把整个相邻差乘以 \((W-j)b_j\)，用
\((W-j)b_j/(W+2)=\binom{W+1}p\) 和 \(b_{j+1}/b_j=(W-j)/(j+3)\)，只需证明
\[
 \mathcal R=\binom{W+1}p+(E+2)\binom Sp
              -2\big((W-j)t_j-(j+3)t_{j+1}\big)\ge0 .                 \tag{1}
\]

展开递推并用 Pascal 恒等式得
\[
 t_j=\sum_{i=0}^j\frac{\binom qi\binom{S+1}{i+2}}{r\binom qj}
     =\sum_{k=1}^p u_k\binom Sk,\qquad
 u_p=\frac1r,\qquad
 u_k=\frac{\binom{q+1}{k-1}}{r\binom qj}\quad(1\le k<p).
\]
括号中的差为
\[
 (S+E-j-B)t_j-\frac{p+1}{r-1}\binom{S+1}{p+1}.
\]
由 \(S\binom Sk=k\binom Sk+(k+1)\binom S{k+1}\) 及 Vandermonde 恒等式，写
\(\mathcal R=\sum_{k=0}^{p+1} a_k\binom Sk\)。令 \(u=u_{p-1}=(q+1)/(r(r+1))\)，则
\[
\begin{aligned}
 a_0&=\binom{E+1}p,\qquad a_{p+1}=\frac{2(p+1)}{r(r-1)},\\
 a_p&=(1-2/r)E+3-4/r+\frac{2u(2p+r+1)}{r-1},\\
 a_k&=\binom{E+1}{\ell}
         -2u_k(E-\ell+2-\delta_k),\qquad \ell=p-k,\quad 1\le k<p,\\
 \delta_k&=B-\frac{k(k-1)}{q+3-k}.
\end{aligned}                                                        \tag{2}
\]
例如 \(a_p=E+3-2[(E+2-B)/r+pu-(p+1)/(r-1)]\)，化简即上式。
由于 \(r(r+1)\ge6(r-1)\) 且 \(2p+r+1\ge q+1\)，有
\[
                              a_p\ge 12u^2.                          \tag{3}
\]

## 较低的系数

记 \(w=(p-2)/(r+1)\)，故 \(u=(1+w)/r\)。总有
\[
       \delta_k\ge\ell w,\qquad u_k\le u w^{\ell-1}.
\]
第一式利用 \(p^2-1-k(k-1)\ge\ell(p-2)\)，第二式逐步用
\(u_{k-1}/u_k=(k-1)/(q+3-k)\le w\)。当 \(\ell\ge2\) 时还有
\[
 \delta_k\ge (p^2-1)\left(\frac1{r-1}-\frac1{r+3}\right)\ge4w^2 .
\]
我们证明此时 \(a_k\ge\frac12\binom{E+1}{\ell}\)。只需考虑 \(T=E-\ell+2>\delta_k\)。这时 \(T\) 为正整数，且
\[
 \binom{E+1}{\ell}=\frac{T(T+1)}2\prod_{i=2}^{\ell-1}\frac{T+i}{i+1}
       \ \ge\ \frac{T(T+1)}2 w^{\ell-2}.
\]
这里每个额外因子均至少为 \(w\)，因为 \(T>\ell w\)。而
\[
 \frac{T(T+1)}{T-\delta_k}\ge1+4\delta_k
       \ge \frac{8(1+w)w}{r}.
\]
第一步用 \((T-2\delta_k)^2\ge0\)。第二步用 \(r\ge2\) 和
\(\delta_k\ge\max(2w,4w^2)\ge w+w^2\)，后一比较可在 \(w=1\) 处分段。代入 (2) 即得结论。

## 补足倒数第二项

对于 \(k=p-1\)，有 \(\delta_k\ge3w\)，因为 \(p^2-1-(p-1)(p-2)=3(p-1)\)。
若 \(E=0,1\)，则 \(2u(E+1-\delta_k)\le E+1\)。括号非正时直接成立，否则用
\((1+w)(E+1-3w)\le E+1\)。若 \(p=2\)，也总有 \(a_{p-1}\ge0\)，因为 \(2u=2/r\le1\)。

余下设 \(E\ge2,\ p\ge3\)。由 \(E=0\) 处的估计及 (2)，\(a_{p-1}\ge-2uE\)，而
\(a_{p-2}\ge E(E+1)/4\)。若 \(S\ge p\)，则
\[
 \frac{\binom S{p-1}^2}{\binom Sp\binom S{p-2}}
       =\frac p{p-1}\frac{S-p+2}{S-p+1}\le3 .
\]
结合 (3) 和算术几何平均不等式，
\[
     a_p\binom Sp+a_{p-2}\binom S{p-2}\ge 2uE\binom S{p-1}.
\]
若 \(S=p-1\)，只用 \(a_{p-2}\) 一项便足够，因为
\((E+1)(p-1)\ge 3(p-1)\ge4(p+1)/3\ge8u\)，最后一步用
\(u=1/r+(p-2)/(r(r+1))\le(p+1)/6\)。
若 \(S<p-1\)，待补的项本身为零。由此 (1) 成立，引理得证。∎
