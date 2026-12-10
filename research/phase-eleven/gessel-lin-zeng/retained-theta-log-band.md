# 右端交错的对数增益

固定保留数 $m\ge1$。当 $k$ 充分大时，取

$$
J=\left\lfloor\sqrt{\frac{k\log k}{200}}\right\rfloor .
$$

$P_k=A_{k,k-m}$ 从原点起的前 $J+1$ 个根均为简单负根，且 $E_{k+m-1}$ 的前 $J$ 根逐隙严格夹在其中。这加强了[任意固定倍数的平方根带](retained-theta-transition.md)。以下对 Jacobi 三重积的非零量与近似误差分别作定量估计。

## 一致估计

仍写 $t=k+m-1$、$u_n=C_n n^t$，两个级数的系数为 $b_n=h_t(n)$ 和 $c_n=p_{k,m}(n)/\binom{k}{m}$。令 $J_*=\lceil\sqrt{k\log k/180}\rceil$。几何重数的一阶展开适用于 $n\le 2J_*+2$，因为此处的截断概率为 $\exp(-\Omega(\sqrt{k/\log k}))$。因此

$$
\frac{c_n}{b_n}
=f(n)+O_m(k^{-1/2}(1+\log k)^{3/2}),
\qquad
f(n)=n-\frac{mn(n-1)}{2k}.
\tag{1}
$$

同时在上述范围，$b_n/u_n$ 和 $c_n/(nu_n)$ 都等于 $1+O_m(k^{-1/2}(1+\log k)^{1/2})$。这些式子由[同一矩估计](retained-theta-transition.md)推出，余项分别来自 $O_m(n^3/k^2)$ 与 $O_m(n/k)$。

对两级数分别取 $L=t,t+1$，令 $v_n=C_n n^L$、$w_j=v_j/v_{j+1}$，并以 $x=-w_jz$ 归一化第 $j$ 项。记所得 Laurent 级数为 $\mathcal B_{j,k}(z)$。取 $j$ 从已证的小常数平方根带内的 $j_0$ 到 $J+1$，令 $\eta=j/\sqrt{k}$、$a=1/\eta^2$、$q=e^{-a}$。可以固定 $\eta_0>0$ 使 $\eta\ge\eta_0$，且充分大 $k$ 时 $\eta^2\le\log k/180$。

若 $|\ell|\le K\log k$，其中 $K$ 为固定常数，则

$$
\log\left(\frac{v_{j+\ell}}{v_j}w_j^\ell\right)
=-\frac{a\ell(\ell-1)}2
+O_{\eta_0,K}\bigl(k^{-1/2}(1+|\ell|)^3\bigr).
\tag{2}
$$

这是将 $\phi(s)=\log w_s$ 的导数
$\phi'(s)=(L-1)/(s(s+1))+1/s-\log(1+1/s)$
与 $k/j^2$ 作差，再对各相邻比求和。在该范围，其导数差为 $O_{\eta_0,K}((1+|s-j|)/\sqrt{k})$。

在 $n\le 2J_*+2$，$\phi'$ 一致下界为 $c/\log k$，$c>0$。在环域 $q^{3/4}\le|z|\le q^{-3/4}$，故 $|\ell|>K\log k$ 的项由 $e^{-c'\ell^2/\log k+C_0|\ell|}$ 控制。取足够大的固定 $K$，尾和及乘上 $\ell$ 的有限次幂的尾和均为 $O(k^{-3})$。在 $n>2J_*+2$，初项指数小于 $e^{-c''k}$，之后由 $w_n$ 单调给出不超过 $O(e^{-c'''\sqrt{k/\log k}})$ 的项比，其尾部也可忽略。

用 (2) 及系数比的一致估计，在整个环域得到

$$
\mathcal B_{j,k}(z)=\Theta_\eta(z)+O_m\bigl(k^{-1/2}(1+\log k)^6\bigr),
\qquad
\Theta_\eta(z)=\sum_{\ell\in\mathbb Z}(-1)^\ell q^{\ell(\ell-1)/2}z^\ell .
\tag{3}
$$

这里用到 $\sum_\ell(1+|\ell|)^d q^{\ell(\ell-1)/2}|z|^\ell=O_{\eta_0,d}((1+\eta)^{d+1})$，由完成平方及高斯积分估计。乘 $\ell$ 的加权版本也有 (3) 的同阶误差。

## 三重积的下界和定号

由 Jacobi 三重积，在同一环域上，

$$
|\Theta_\eta(z)|
\ge |1-z|(q;q)_\infty(q^{1/4};q)_\infty^2
\ge |1-z|(1-e^{-a/4})^2\exp\left(-\frac{\pi^2}{2a}\right).
\tag{4}
$$

后一不等式使用 $- \log(q;q)_\infty=\sum_{\ell\ge1}[\ell(e^{a\ell}-1)]^{-1}\le\pi^2/(6a)$。类似地，
$-\log(q^{1/4};q)_\infty\le -\log(1-e^{-a/4})+\pi^2/(6a)$，
因为 $(1-e^{-u})^{-1}\le1+1/u$。[NIST DLMF，Jacobi 三重积](https://dlmf.nist.gov/17.8)

在 $|z-1|\ge k^{-1/4}$，(4) 的下界严格支配 (3) 的误差。确切地说，
$(1-e^{-a/4})^2\gg (1+\log k)^{-2}$ 且 $e^{-\pi^2/(2a)}\ge k^{-1/30}$。
相邻尺度的对数间距为 $a+O(k^{-1/2})$，因此两几何分界圆之间的归一化环域包含 $|z-1|\le k^{-1/4}$，且仍落在 $q^{3/4}\le|z|\le q^{-3/4}$。由 Rouché 定理，$\mathcal B_{j,k}$ 在这个小圆内有唯一根，环域内其余地方无根。以小常数带的[已知圆计数](retained-boundary-interlacing.md)为起点，便依次标记了两个多项式到 $J+1$ 为止的根序号。

取 $x=e_j=-w_j^{(L=t)}z_j$，故 $z_j=1+O(k^{-1/4})$。在 $c$ 级数中减去 $f(j)$ 倍的 $b$ 级数，此项在 $e_j$ 上为零。由 (1) 及 (2)，

$$
\frac{\sum_n(c_n-f(j)b_n)e_j^{n-1}}{b_j e_j^{j-1}}
=z_j\Theta_\eta'(z_j)+O_m\bigl(k^{-1/2}(1+\log k)^6\bigr).
$$

这里在 $|\ell|=O(\log k)$，$f(j+\ell)-f(j)=\ell+O_m(k^{-1/2}(1+\log k)^{3/2})$；其余项使用上述尾界。$\Theta_\eta'(1)=-(q;q)_\infty^3\le-k^{-1/30}$，而从 $1$ 到 $z_j$ 的变化为 $O(k^{-1/4}(1+\log k)^{3/2})$，由高斯和估计 $\Theta_\eta''$。故归一化级数严格为负，即 $P_k(e_j)$ 符号为 $(-1)^j$。

相邻尺度的相对间距为 $\Omega(1/\log k)$，超过两多项式第 $j$ 个尺度的相对差 $1/(j+1)$ 和局部定位误差 $O(k^{-1/4})$。因此 $e_j$ 介于 $a_{j-1}$、$a_{j+1}$ 之间。由所求符号及已定的简单根序号，$a_j>e_j>a_{j+1}$。∎
