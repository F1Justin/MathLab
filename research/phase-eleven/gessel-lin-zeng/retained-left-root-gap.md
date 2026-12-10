# 固定保留数的最左根与锐利间隙

固定保留数 $m\ge0$ 和根序号 $j\ge1$。记 $a_{k,m,j}$ 为 $A_{k,k-m}$ 从负无穷一端计的第 $j$ 个根。在充分大的 $k$，前 $j$ 个这样的根存在，且均为简单负根。令 $\gamma$ 为 Euler 常数，$H_{j-1}=\sum_{\ell=1}^{j-1}1/\ell$，则

$$
a_{k,m,j}=-\frac{k}{j}+\log k+1+\gamma-H_{j-1}-\frac{1+2m}{j}+o(1).
\tag{1}
$$

对 $m\ge1$，第二阶 Eulerian 比较多项式 $E_{k+m-1}=A_{k+m-1,k+m-1}$ 的对应根为 $a_{k+m-1,0,j}$。因此

$$
a_{k,m,j}-a_{k+m-1,0,j}\ \longrightarrow\ -\frac{m+1}{j}.
\tag{2}
$$

不同固定序号的根相距 $k$ 量级，故这给出所有固定的左端间隙的严格交错。保留三字母时，第 $j$ 个间隙左侧的分离常数为 $4/j$。这与[右端的平方根尺度交错](retained-boundary-interlacing.md)使用同一个比较多项式。Schubr 公开摘要中的最左根定理固定的是删除数，对应另一套尺度。[Schubr，Extreme zeros and boundary interlacing](https://research.luminaryoddities.org/all-research?edition=1&paper=extreme-zeros-boundary-interlacing-jacobi-stirling-descent-polynomials)

## 倒数生成式

令 $q_{k,m}(n)=[u^m]\,e_k(\ell(1+u\ell):1\le\ell<n)$，其中 $e_k$ 是初等对称函数。Gessel–Lin–Zeng 的两类 Jacobi–Stirling 对角互反关系，取 $i=k-m$ 并去除共同的末尾下降因子后，给出

$$
\sum_{s\ge0}q_{k,m}(k+s+1)x^s
=\frac{x^{k+m-1}A_{k,k-m}(1/x)}{(1-x)^{2k+m+1}}.
\tag{3}
$$

左侧中的 $q$ 是第一类系数的绝对值。式 (3) 也可从 $p_{k,i}(-n)=(-1)^m q_{k,m}(n)$ 及有理生成函数互反直接得到。[Gessel–Lin–Zeng，命题 8](https://arxiv.org/pdf/1201.0622#page=7)

设

$$
Q_{k,m}(z)=\frac1{k!k^{2m}}\sum_{s\ge0}q_{k,m}(k+s+1)(z/k)^s.
$$

取 $K=k+s$，先取出 $\prod_{\ell=1}^{K}\ell=K!$，再在剩下的乘积中标记 $s$ 个未选字母和 $m$ 个额外加权字母，得到

$$
q_{k,m}(k+s+1)=K!\,[Z^s u^m]\prod_{\ell=1}^{K}(1+Z/\ell+u\ell).
$$

记 $P_k(Z,V)=\prod_{\ell=1}^k(1+Z/\ell+V\ell/k^2)$，以及 $P_{k,m}(z)=[V^m]P_k(z,V)$，负下标取零。把 $(k+s)!/(k!k^s)$ 与新增的 $s$ 个因子合并，$Q_{k,m}$ 可精确写成

$$
Q_{k,m}(z)
=\sum_{s\ge0} z^s[Z^sV^m]\left(P_k(Z,V)
\prod_{h=1}^s
\left(1+\frac{h+Z+V}{k}+\frac{2Vh}{k^2}+\frac{Vh^2}{k^3}\right)\right).
\tag{4}
$$

这里 $u=V/k^2$，每个新增因子乘上 $1+h/k$，因而 (4) 的有限乘积是 $1/k$ 的多项式。

## 局部一致展开

令 $\Theta=z\partial_z$。在任一固定复圆盘上，存在有限常数 $C$，使

$$
k^{-z}Q_{k,m}(z)=k^{-z}\left[
P_{k,m}(z)
+\frac1k\left\{
\tfrac12(\Theta^2+\Theta)P_{k,m}(z)
+\Theta\bigl(zP_{k,m}(z)+P_{k,m-1}(z)\bigr)
\right\}\right]
+O\bigl(k^{-2}(1+\log k)^C\bigr).
\tag{5}
$$

说明一致余项时，固定目标圆盘 $|z|\le R$，并在系数提取中取 $|Z|=\rho>R$、$|V|=1$。先将 (4) 截在 $s\le B\log k$，$B$ 可取为任意足够大的常数。对 $s\le k$，

$$
\frac{q_{k,m}(k+s+1)}{k!k^{2m+s}}
\le \frac{2^m}{m!} e^s\frac{H_{k+s}^s}{s!}.
$$

这是用 $\binom{k}{m}(k+s)^m e_k(1,\ldots,k+s)$ 作上界，再用
$e_k(1,\ldots,k+s)=(k+s)!\,e_s(1,1/2,\ldots,1/(k+s))$。因 $H_{k+s}\le 3\log k$，从 $B\log k$ 到 $k$ 的尾和在固定圆盘上可以做到 $O(k^{-M})$，$M$ 任意。对 $s>k$，使用

$$
\frac{q_{k,m}(k+s+1)R^s}{k!k^{2m+s}}
\le
\frac{(k+s)^{2k+m}}{m!(k!)^2k^m}\left(\frac{R}{k}\right)^s .
$$

右侧在 $s=k$ 已为 $O((4e^2R/k)^k)$，其相邻比至多 $e^2R/k$。两段尾部在乘以 $k^{-z}$ 后仍可忽略。

把 (4) 中有限乘积的 $1/k$ 换成 $\varepsilon$。在 $|\varepsilon|=(s+1)^{-2}$、$|Z|=\rho$、$|V|=1$ 上，因子与 $1$ 的差的绝对值之和一致有界，故整个乘积一致有界。Cauchy 估计把展开到固定 $D$ 阶的余项控制为 $O(((s+1)^2/k)^{D+1})$。又 $|P_k(Z,V)|=O(k^\rho)$，取 $D>\rho+R+3$ 后，求和并乘以 $k^{-z}$ 的误差为 $O(k^{-2})$。

展开中每阶的各个 $Z^bV^c$ 系数是 $s$ 的多项式。这是因为系数是关于 $1\le h_1<\cdots<h_r\le s$ 的多项式求和。对任意这样的多项式 $\pi$，

$$
\sum_{s\ge0}z^s\pi(s)[Z^sV^m]Z^bV^c P_k(Z,V)
=\pi(\Theta)\bigl(z^bP_{k,m-c}(z)\bigr).
$$

将截后的各阶求和补回全范围，误差由 $k^\rho (R/\rho)^s$ 乘固定次的 $s$ 多项式控制，可通过增大 $B$ 做到 $O(k^{-M})$。各阶应用的算子都只有固定阶。下一段给出 $k^{-z}P_{k,r}$ 在固定圆盘上的有界解析展开，故 $\Theta$ 经 $k^{-z}$ 共轭成为 $\Theta+z\log k$，每阶算子处理后的增长至多为 $\log k$ 的固定次幂。于是所有二阶及以上项合并到 (5) 的余项内。一阶乘积系数为 $s(s+1)/2+s(Z+V)$，给出 (5) 中三个导数项。

写 $G(z)=1/\Gamma(1+z)$、$\kappa_m=1/(2^m m!)$。在固定复圆盘上，

$$
k^{-z}P_{k,m}(z)
=\kappa_m G(z)
\left(1+\frac{\lambda_m(z)}{k}\right)
+O\bigl(k^{-2}(1+\log k)\bigr),
$$

其中 $\lambda_m(z)=z(z+1)/2+m(1-2z)-2m(m-1)/3$。为看出这一点，先在半径为非整数的圆周上写

$$
P_k(z,V)=\prod_{\ell=1}^k(1+z/\ell)
\prod_{\ell=1}^k\left(1+\frac{V\ell^2}{k^2(\ell+z)}\right).
$$

第一积用 Gamma 比值展开。第二积取对数，并用
$\sum_{\ell=1}^k\ell^2/(k^2(\ell+z))=1/2+(1/2-z)/k+O(\log k/k^2)$，
以及
$\sum_{\ell=1}^k(\ell^2/(k^2(\ell+z)))^2=1/(3k)+O(1/k^2)$。
其余对数项合计为 $O(1/k^2)$。提取 $V^m$ 后，通过最大模原理把一致余项延伸到圆盘内，再用 Cauchy 估计处理固定阶导数。[NIST DLMF，Gamma 比值展开](https://dlmf.nist.gov/5.11.iii)

## 根的展开

以 $T=\Theta+z\log k$ 记共轭后的导数。由 (5)，归一化的 $Q_{k,m}$ 为

$$
\frac{k^{-z}Q_{k,m}(z)}{\kappa_m}
=
G+\frac1k\left[
\lambda_m G+\tfrac12(T^2+T)G+T(zG)+2m TG\right]
+O\bigl(k^{-2}(1+\log k)^C\bigr).
\tag{6}
$$

在 $|z|=j+1/2$ 上使用 Rouché 定理，得到圆内恰有 $j$ 个零点。再在 $-1,\ldots,-j$ 的互不相交小圆盘中分别应用 Rouché 定理，每个圆盘恰有一个简单负根。因此它们对应 (3) 中原多项式从最左端起的前 $j$ 个根。

令 $\zeta=-j$。式 (6) 的一阶括号在 $\zeta$ 处除以 $G'(\zeta)$ 等于

$$
\zeta^2\log k+\zeta(1+2m)+\zeta^2
+\frac{\zeta^2G''(\zeta)}{2G'(\zeta)}.
$$

在固定圆盘上，一阶括号及其一次导数是 $O((1+\log k)^2)$。因此相应零点先满足 $z-\zeta=O((1+\log k)^2/k)$，再由一次 Taylor 展开得到 $z-\zeta$ 等于上式乘 $-1/k$，误差为 $o(1/k)$。Gamma 的递推式给出 $G(-j+w)/w=\prod_{r=1}^{j-1}(w-r)/\Gamma(1+w)$，在 $w=0$ 取对数导数即得 $G''(-j)/(2G'(-j))=\gamma-H_{j-1}$。代回原根 $k/z$，得到 (1) 和 (2)。∎
