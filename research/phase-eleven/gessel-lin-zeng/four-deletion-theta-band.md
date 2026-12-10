# 四删等权比较的右端对数带

令 $r=k-2$，写

$$
G=A_{r,0},\qquad F=D_{3r-1}A_{r+1,4}.
$$

这是 Ma–Wang 四删充分条件的比较对。固定任意 $D>\pi^2$。当 $r$ 充分大时，取

$$
J=\left\lfloor\sqrt{\frac{2r\log r}{D}}\right\rfloor .
$$

$G,F$ 从原点起的前 $J+1$ 根均为简单负根。若分别依次记为 $g_j,f_j$，那么

$$
g_j>f_j>g_{j+1}\qquad(1\le j\le J).
$$

这把四删比较自身的右端间隙推进到 $\sqrt{r\log r}$ 量级。Schubr 的公开摘要已给出 $J^2\log(J+1)=o(k)$ 右端间隙。此处使用固定删除数的平方型几何分布，并保留过渡的 Jacobi 三重积。[Ma–Wang，四删充分条件](https://arxiv.org/html/2610.03111v1#S4.SS5) · [Schubr，Extreme zeros and boundary interlacing](https://research.luminaryoddities.org/all-research?edition=1&paper=extreme-zeros-boundary-interlacing-jacobi-stirling-descent-polynomials)

## 比较对的系数比

本稿记 $p_{N,i}(n)=[z^i]\operatorname{JS}(n+N,n;z)$，下标 $i$ 计删除数。令

$$
b_n=p_{r,0}(n),\qquad
c_n=\frac{n\,p_{r+1,4}(n)}{\binom{r+1}{4}}.
$$

两级数 $\sum_{n\ge1}b_n x^{n-1}$ 和 $\sum_{n\ge1}c_n x^{n-1}$ 的分子分别为 $G$ 和 $F/\binom{r+1}{4}$，分母同为 $(1-x)^{3r+1}$。这是因为对 $x A_{r+1,4}(x)/(1-x)^{3r}$ 求导，分子恰为 $D_{3r-1}A_{r+1,4}$。[Gessel–Lin–Zeng，式 (2.6)](https://arxiv.org/pdf/1201.0622#page=5)

令

$$
B_n=\prod_{\ell=1}^{n-1}\left(1-\frac{\ell^2}{n^2}\right)^{-1}
=\frac{n^{2n-1}}{(2n-1)!},\qquad u_n=B_n n^{2r}.
$$

取独立几何重数 $X_\ell$，其中 $\Pr(X_\ell=a)=(1-(\ell/n)^2)(\ell/n)^{2a}$。记 $S_n=\sum_{\ell<n}X_\ell$、$R_n=\sum_{\ell<n}(n/\ell-1)X_\ell$。在 $b_n$ 的完全齐次对称函数中，先指定较小字母的重数，余下的都取 $n$，从而 $b_n/u_n=\Pr(S_n\le r)$。

对 $c_n$，在 $r+1$ 个位置中抽取四个被删除带横线字母的位置。归一化后，各被抽位置的因子为 $n/\ell$，最大字母的位置因子为 $1$。按偏差 $n/\ell-1$ 展开均值，其首两项为 $1+4R_n/(r+1)$。对 $1\le h\le4$，有 $\mathbb E R_n^h=O_h(n^h)$。例如令 $q=(\ell/n)^2$，几何重数满足 $(\mathbb E X_\ell^h)^{1/h}\le C_h q^{1/h}/(1-q)$。因此每项的 $L^h$ 范数至多 $C_h(n/\ell)^{1-2/h}$，求和后由 Minkowski 不等式得到矩界。又

$$
\gamma_n=\mathbb E R_n=\sum_{\ell<n}\frac{\ell}{n+\ell},\qquad
\frac{\gamma_{n+1}}{n+1}-\frac{\gamma_n}{n}=\frac1{2n(2n+1)}.
$$

几何重数的参数 $(\ell/n)^2$ 小于 $\ell/n$，所以[原估计](retained-boundary-interlacing.md)给出 $\Pr(S_n>d)\le\exp(-d/(2n)+2H_{n-1})$。在 $n=O(\sqrt{r\log r})$，截断概率以及截断的一阶矩都指数小。高于一阶的抽取项由矩界控制。于是这一范围的一致比值为

$$
\frac{c_n}{b_n}=
\frac1n+\frac{4\gamma_n}{n(r+1)}
+O\!\left(\frac{n}{r^2}+e^{-c\sqrt{r/\log r}}\right).
\tag{1}
$$

另外对所有 $n$ 有 $b_n\le u_n$、$c_n\le n^3u_n$。后一不等式只需把每个被抽位置的绝对权重 $1/\ell$ 上界为 $1$。

## 环域根计数与定号

分别用 $v_n=B_n n^L$ 拟合 $b_n$ 与 $c_n$，其中 $L=2r$ 或 $2r-1$。相邻尺度是

$$
w_j=\frac{v_j}{v_{j+1}}
=\frac{2j(2j+1)}{(j+1)^2}
\left(\frac{j}{j+1}\right)^{L+2j-1}.
$$

两个尺度之商 $w_j^c/w_j^b=(j+1)/j$。此外 $(\log w_s)'$ 至少为 $(L-3)/(s(s+1))$，因为 $\log(1+1/s)\le1/s$，而前面有理因子的对数导数为正。对 $j\ge c_0\sqrt r$、$|\ell|\le K\log r$，用导数比较得

$$
\log\left(\frac{v_{j+\ell}}{v_j}w_j^\ell\right)
=-\frac{a\ell(\ell-1)}{2}
+O_{c_0,K}\bigl(r^{-1/2}(1+|\ell|)^3\bigr),\qquad
a=\frac{2r}{j^2}.
$$

在 $n=O(\sqrt{r\log r})$，$b_n/v_n$ 和 $c_n/v_n$ 分别都等于 $1+O(\sqrt{\log r/r})$；在此范围外，$n^4$ 的额外系数上界被几何尾吸收。因此在 $x=-w_j z$、$q=e^{-a}$、$q^{3/4}\le|z|\le q^{-3/4}$，两归一化级数和其一次导数都以 $O(r^{-1/2}(1+\log r)^6)$ 的绝对误差逼近

$$
\Theta(z)=\sum_{\ell\in\mathbb Z}(-1)^\ell
q^{\ell(\ell-1)/2}z^\ell .
$$

这里完全沿用[对数带的高斯尾比较](retained-theta-log-band.md)，将有效指数 $k$ 换成 $2r$，单调尺度和对数导数估计已如上验证。取 $\pi^2<D_*<D$，由[三重积环域下界与相对导数](retained-theta-log-constant.md)，有 $|\Theta'(1)|\ge r^{-\pi^2/(2D_*)}$。选 $0<\alpha<1/2-\pi^2/(2D_*)$；Rouché 定理在各相邻尺度的几何中点所围环域内，给出唯一简单负根 $x=-w_j(1+O(r^{-\alpha}))$。

此处可用直接的两主项估计锚定小 $j$。对 $j\le c_0\sqrt r$ 取足够小的 $c_0$，相邻尺度比 $w_j/w_{j+1}$ 一致很小，两级数在 $x=-w_jz$ 仅有 $n=j,j+1$ 两项不受抑制。在各几何分界圆上，中心项严格支配尾项，圆内恰有 $j$ 个根。因而后续环域里的根确实依次为两多项式各自的第 $j$ 根。

在 $G$ 的根 $g_j=-w_j^b z_j$，从 $c$ 级数减去 $f(j)$ 倍的零值，令
$f(n)=1/n+4\gamma_n/(n(r+1))$。在 $j\ge c_0\sqrt r$、$|\ell|\le K\log r$，由 (1) 及 $\gamma_n/n$ 的差分式，

$$
j^2\left(\frac{c_{j+\ell}}{b_{j+\ell}}-f(j)\right)
=-\ell+O(r^{-1/2}(1+\log r)^2).
$$

同样的带权高斯尾估计给出

$$
\frac{j^2\sum_n c_n g_j^{n-1}}{b_jg_j^{j-1}}
=-z_j\Theta'(z_j)+O(r^{-1/2}(1+\log r)^6)
=-\Theta'(1)(1+o(1))>0.
$$

因此 $F(g_j)$ 的符号是 $(-1)^{j-1}$。对小 $j$ 可直接减去 $1/j$ 倍的零值。主项 $n=j+1$ 有 $j^2(1/(j+1)-1/j)=-j/(j+1)$，而其余项按尺度衰减。具体地，
$j^2|1/(j+\ell)-1/j|\le |\ell|(1+|\ell|)$。设 $J_0=\lfloor c_0\sqrt r\rfloor$。在 $n\le 2J_0+6$，(1) 的附加项乘 $j^2$ 为 $O(c_0^2)$。当 $n>2J_0+6$，离两个主项至少隔 $J_0$ 步的几何衰减支配 $c_n\le n^3u_n$ 的多项式损失。收小 $c_0$ 后得到相同的严格符号。

标记根的位置及相邻尺度的分离使 $g_j$ 介于 $f_{j-1}$ 与 $f_{j+1}$（$f_0=0$）之间，并使 $f_j>g_{j+1}$。由 $F(g_j)$ 的符号，$g_j$ 右侧恰有 $j-1$ 个 $F$ 根，故 $g_j>f_j$。∎
