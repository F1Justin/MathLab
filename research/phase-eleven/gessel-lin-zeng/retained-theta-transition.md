# 固定保留数的平方根过渡区

固定保留数 $m\ge1$ 和任意常数 $C>0$。当 $k$ 充分大时，令 $J=\lfloor C\sqrt{k}\rfloor$，则 $P_k=A_{k,k-m}$ 从原点起的前 $J+1$ 个根均为简单负根。记它们为 $a_1>\cdots>a_{J+1}$，记 $E_{k+m-1}$ 从原点起的根为 $e_1>e_2>\cdots$，则

$$
a_j>e_j>a_{j+1}\qquad(1\le j\le J).
$$

这把[先前的小常数平方根带](retained-boundary-interlacing.md)扩大到任意固定倍数。过渡区 $j/\sqrt{k}\to\eta\in(0,\infty)$ 由 Jacobi 三重积控制。

## 系数比的一阶项

沿用[系数估计](retained-boundary-interlacing.md)的 $t=k+m-1$、$b_n=h_t(n)$、$c_n=p_{k,m}(n)/\binom{k}{m}$ 和 $u_n=C_n n^t$。固定任意 $D>0$。对 $1\le n\le D\sqrt k$，有

$$
\frac{c_n}{b_n}
=n-\frac{mn(n-1)}{2k}+O_{m,D}(k^{-1/2}).
\tag{1}
$$

事实上，用几何重数 $B_\ell$ 记各小字母的出现次数，并设
$R_n=\sum_{\ell<n}(1-\ell/n)B_\ell$。由独立性，
$\mathbb E R_n=(n-1)/2$、$\operatorname{Var}(R_n)=(n-1)/2$。
当 $S_n=\sum_{\ell<n}B_\ell\le k$ 时，把各位置上字母除以 $n$ 写成 $1-Y_i$，有 $\sum_iY_i=R_n$。随机选 $m$ 个位置时，其归一化字母乘积的均值等于

$$
\sum_{h=0}^m(-1)^h\frac{\binom mh}{\binom kh}\,e_h(Y_1,\ldots,Y_k)
=1-\frac{mR_n}{k}+O_m(R_n^2/k^2).
$$

余项用 $e_h(Y)\le R_n^h/h!$ 与 $R_n\le k$ 控制。在 $n\le D\sqrt k$，$S_n>k$ 的概率指数小于 $e^{-c_D\sqrt k}$，其截断的 $R_n$ 一阶矩也由 Cauchy–Schwarz 不等式指数控制。故取期望得到

$$
\frac{c_n}{n u_n}
=1-\frac{m(n-1)}{2k}+O_{m,D}(n^2/k^2+e^{-c_D'\sqrt k}),
\qquad
\frac{b_n}{u_n}=1+O_D(e^{-c_D'\sqrt k}).
$$

这证明 (1)。对所有 $n$ 仍有 $0<c_n\le n u_n$ 和 $0<b_n\le u_n$。

## 过渡区的局部极限和根序号

对两个级数分别取 $d_n=b_n$ 或 $c_n$，令 $L=t$ 或 $t+1$，以及

$$
v_n=C_n n^L,\qquad
w_j=\frac{v_j}{v_{j+1}}=\left(\frac{j}{j+1}\right)^{L+j}.
$$

在 $x=-w_jz$，把级数除以第 $j$ 项的公因子：

$$
\mathcal B_{j,k}(z)
=\frac{\sum_{n\ge1}d_n x^{n-1}}{d_jx^{j-1}}
=\sum_{\ell\ge1-j}(-1)^\ell
\frac{d_{j+\ell}}{d_j}w_j^\ell z^\ell .
$$

设 $\eta=j/\sqrt{k}$ 在 $(0,\infty)$ 的任意固定紧区间内变化。在任一固定的复环域上，该级数一致逼近

$$
\Theta_\eta(z)=\sum_{\ell\in\mathbb Z}(-1)^\ell
e^{-\ell(\ell-1)/(2\eta^2)} z^\ell .
\tag{2}
$$

这里允许 $\eta$ 随 $j,k$ 变化。对固定 $\ell$，$(\log w_s)'$ 在 $s=j+O(1)$ 上一致等于 $1/\eta^2+o(1)$，故

$$
\log\left(\frac{v_{j+\ell}}{v_j}w_j^\ell\right)
=-\frac{\ell(\ell-1)}{2\eta^2}+o(1).
$$

对于任意足够大的固定 $D$，在 $1\le s\le D\sqrt{k}$ 上，$(\log w_s)'$ 有一致正下界，而 $d_n\le v_n$、$d_j/v_j\to1$。因此，只要 $1\le j+\ell\le D\sqrt{k}$，归一化项由常数乘 $e^{-c\ell(\ell-1)/2}|z|^\ell$ 控制。选 $D$ 大于 $\eta$ 上界的两倍。在 $n>D\sqrt{k}$，这一估计已给出 $e^{-c'k}$ 量级的首个尾项；其后由 $w_n$ 单调，项比至多为 $O(e^{-c''\sqrt{k}})$。该尾部即使再乘 $n$ 的任意固定次幂仍可忽略。因而 (2) 一致成立，也允许对原级数的项乘以 $\ell$ 或其他固定次数的 $\ell$ 多项式。

取 $q=e^{-1/\eta^2}$。Jacobi 三重积给出

$$
\Theta_\eta(z)=(q;q)_\infty(z;q)_\infty(q/z;q)_\infty,
\qquad
\Theta_\eta'(1)=-(q;q)_\infty^3<0 .
$$

其零点为 $q^\mathbb Z$，均简单。故在由模长 $\sqrt{w_{j-1}w_j}$ 和 $\sqrt{w_jw_{j+1}}$ 围成的环域中，两级数各有一个根。具体地，在 $z$ 坐标下两界半径分别一致逼近 $q^{1/2}$ 和 $q^{-1/2}$。环域内唯一的极限零点是 $1$，用一致收敛和 Rouché 定理得到唯一简单根 $z=1+o(1)$，它由共轭对称性为实根。该根在原坐标为负。[NIST DLMF，Jacobi 三重积](https://dlmf.nist.gov/17.8)

取先前小常数带内的 $j_0\sim c\sqrt{k}$，其中 $c>0$ 也取小于给定的 $C$。在半径 $\sqrt{w_{j_0}w_{j_0+1}}$ 内，先前的证明对两级数都已数出恰好 $j_0$ 个根，且第 $j_0$ 个根位于对应的环域。对从 $j_0$ 到 $J+1$ 的所有相邻环域应用上述结论，得到 $z=1+o(1)$ 的根确实依次为从原点起的第 $j$ 根，且之前没有漏掉任何根。

## 在比较根处消掉常量扰动

对 $j_0\le j\le J$，取 $x=e_j=-w_j^{(L=t)}z_{j,k}$，其 $z_{j,k}=1+o(1)$。令 $f(n)=n-mn(n-1)/(2k)$。由于 $\sum b_n e_j^{n-1}=0$，有

$$
\sum_{n\ge1}c_n e_j^{n-1}
=\sum_{n\ge1}\bigl(c_n-f(j)b_n\bigr)e_j^{n-1}.
$$

对每个有界的 $\ell=n-j$，(1) 给出 $c_n/b_n-f(j)=\ell+o(1)$。在 $n\le D\sqrt{k}$，同一个括号的绝对值由 $O(1+|\ell|+\ell^2)$ 控制，可用前述高斯尾界求和。在 $n>D\sqrt{k}$，使用 $|c_n-f(j)b_n|\le(n+|f(j)|)u_n$，仍由指数小的尾界控制。因此

$$
\frac{\sum_{n\ge1}c_n e_j^{n-1}}{b_j e_j^{j-1}}
=\Theta_\eta'(1)+o(1)
$$

对 $j_0\le j\le J$ 一致成立。因 $\eta$ 在紧区间内，右侧主项一致严格为负，故 $P_k(e_j)$ 的符号为 $(-1)^j$。

两个尺度之商为 $w_j^{(L=t+1)}/w_j^{(L=t)}=j/(j+1)\to1$，而相邻尺度保持一致分离。因此 $e_j$ 介于 $a_{j-1}$ 和 $a_{j+1}$ 之间。结合 $P_k(0)>0$、上述简单根排序和在 $e_j$ 处的符号，得 $a_j>e_j>a_{j+1}$。$j<j_0$ 已由小常数带处理。∎
