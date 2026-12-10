# 保留三字母在固定负实区间的交错

固定保留数 $1\le m\le3$，令 $P_k=A_{k,k-m}$，比较多项式为 $E_{k+m-1}=A_{k+m-1,k+m-1}$。对任意固定的紧区间 $I\subset(-\infty,0)$，当 $k$ 充分大时，$E_{k+m-1}$ 落在 $I$ 的每一对相邻根之间，恰有 $P_k$ 的一个简单负根。特别地，保留三字母已覆盖任意固定负实区间，并与[左端固定间隙](retained-left-root-gap.md)和[右端平方根尺度条带](retained-boundary-interlacing.md)共用 $E_{k+2}$。随 $k$ 向 $-\infty$ 或 $0$ 移动的中间尺度仍需统一控制。

## 指数生成函数

令 $B_{k,m}=A_{k,k-m}$，$F_m(z,x)=\sum_{k\ge0} B_{k,m}(x)z^k/k!$，越界项为零。定义

$$
\mathcal D_m=1+mx+x(1-x)\partial_x+2xz\partial_z .
$$

由[插入递推](README.md)，有

$$
\partial_z F_m=\mathcal D_mF_m+\mathcal D_m\mathcal D_{m-1}F_{m-1}.
\tag{1}
$$

取在 $z=0$ 为 $u=x$ 的分支

$$
u e^{-u}=x e^{-x+z(1-x)^2},\qquad
F_m(z,x)=\frac{(1-x)^{m+1}}{x}K_m(x,u).
$$

在 $(x,u)$ 坐标中，若 $\tau=u/(1-u)$，则
$\mathcal D_m=1+mx+x(1-x)\partial_x+(1-x)^2\tau\partial_u$。
记 $M_\xi=\xi\partial_\xi+(1-\xi)\tau\partial_u$。两次插入中的算子精确抵消，得到

$$
K_0(x,u)=\tau,\qquad
K_m(x,u)=
\int_x^u\frac{1}{\xi}M_\xi^2 K_{m-1}(\xi,u)\,d\xi .
\tag{2}
$$

具体地，令 $\varphi_m=(1-x)^{m+1}/x$、$\mathcal L=(1-x)M_x$，则
$\mathcal D_m(\varphi_m H)=\varphi_m\mathcal L H$，
而 $\mathcal D_m(\varphi_{m-1}H)=\varphi_{m-1}(\mathcal L+x)H$。
等式 $(\mathcal L+x)\mathcal L=(1-x)^2M_x^2$ 来自 $M_x(1-x)=-x$。
(1) 随即化为 $-\partial_xK_m=x^{-1}M_x^2K_{m-1}$，在 $x=u$ 的初值给出 (2)。

由 (2) 归纳，$K_m$ 可写为关于 $x,u,\log x,\log u,(1-u)^{-1}$ 的多项式。积分只涉及 $\xi^{p-1}(\log\xi)^q$，其中 $p,q\ge0$。$u$ 靠近 $1$ 时，最高极点的系数来自每次 $M_\xi$ 中的 $(1-\xi)\tau\partial_u$。令

$$
\mathcal I(x)=\int_x^1\frac{(1-\xi)^2}{\xi}\,d\xi.
$$

若上一项最高极点为 $c_{m-1}(\xi)(1-u)^{-(4m-3)}$，则本项在积分前的最高系数乘上 $(4m-3)(4m-1)(1-\xi)^2/\xi$。积分上端取 $1$ 得到最高极点，故

$$
K_m(x,u)=
\frac{4^m(1/2)_{2m}}{m!}\,
\mathcal I(x)^m(1-u)^{-4m-1}
+O((1-u)^{-4m}).
\tag{3}
$$

其中 $(1/2)_{2m}$ 是升阶乘。$m=0$ 时取 $\mathcal I^0=1$。

## 双奇点与根的相位

对 $x<0$，令 $c=(1-x)^2$，并记

$$
\zeta=\frac{x-\log(-x)-1+i\pi}{c},\qquad
\rho=|\zeta|,\quad \theta=\arg\zeta,\quad
\psi=\arg(\zeta-1/2).
$$

最靠近原点的两个奇点是 $\zeta,\bar\zeta$。为说明延拓，注意 $u\mapsto u e^{-u}$ 唯一的有限非零临界值是 $1/e$，也没有其他有限非零渐近值。后一点可由路径直接验证。若 $|u|\to\infty$ 而 $u e^{-u}$ 趋于非零有限值，则 $\Re u=\log|u|+O(1)$。在路径尾部，$\arg u$ 可有界选取，$\arg(u e^{-u})$ 也可有界选取。连续的辐角等式迫使 $\Im u$ 有界，与 $\Re u=\log|u|+O(1)$ 矛盾。

因此在以原点为中心、半径介于第一与第二对临界原像之间的圆盘中，从 $\zeta,\bar\zeta$ 分别沿径向向外开缝，$u$ 的分支可全纯延拓。这里使用隐函数延拓与单值性。沿 $z=s\zeta$（$0\le s<1$），$x e^{-x+zc}$ 从负实轴经下半平面趋于 $1/e$，故该分支为 $-W_0(-x e^{-x+zc})$ 并趋于 $u=1$；另一条路径共轭。$W_0$ 为 Lambert $W$ 的主支。[NIST DLMF，Lambert W](https://dlmf.nist.gov/4.13)

在 $\zeta$ 的分支，$\mathcal I(x)=c(\zeta-1/2)$，且
$1-u=\sqrt{2c(\zeta-z)}+O(\zeta-z)$。结合 (3)，主奇项为

$$
F_m(z,x)=
\frac{\varphi_m(x)(1/2)_{2m}\mathcal I(x)^m}
{\sqrt 2\,m!\,c^{2m+1/2}}
(\zeta-z)^{-(2m+1/2)}
+O((\zeta-z)^{-2m}).
$$

所有局部展开均为收敛的 Puiseux 展开。对 $x$ 限于固定的负实紧区间，两主奇点角度分离、次一对奇点模长比例大于一，均有统一余量；割缝圆盘和转移轮廓可以统一选取。对 $x$ 的一次导数也可通过这些展开进行转移。它的主项由 $\zeta(x)$ 的移动给出，其余项比该主项低半个幂次。[Flajolet–Sedgewick，多奇点转移定理 VI.5](https://algo.inria.fr/flajolet/Publications/book.pdf#page=414)

记 $q=k+m-1/2$，$\Delta=\theta-m(\psi-\theta)$。由于 $E_{k+m-1}/k!$ 是 $\partial_z^{m-1}F_0$ 的 $z^k$ 系数，双奇点转移给出

$$
\begin{aligned}
E_{k+m-1}(x)/k!&=V_k(x)\,[\cos(q\theta)+O(k^{-1/2})],\\
P_k(x)/k!&=U_k(x)\,[\cos(q\theta+\Delta)+O(k^{-1/2})].
\end{aligned}
\tag{4}
$$

这里 $U_k,V_k$ 都取负实符号，分别为

$$
\begin{aligned}
U_k&=\frac{2\varphi_m |\mathcal I|^m}
{\sqrt{2\pi}\,m!\,c^{2m+1/2}}\,
k^{2m-1/2}\rho^{-k-2m-1/2},\\
V_k&=\frac{2\varphi_0}{\sqrt{2\pi c}}\,
k^{m-3/2}\rho^{-k-m+1/2}.
\end{aligned}
$$

在各自的零点处，(4) 的余弦为 $O(k^{-1/2})$。将导数分别除以 $qU_k$ 或 $qV_k$ 后，由同样的奇点转移，其主项是 $-\theta'$ 乘该相位的正弦，余项为 $O(k^{-1/2})$。径向尺度 $\rho$ 的导数项含相位的余弦，所以在零点处也被计入余项。

## 相位差的符号

令 $a=-x>0$、$v=-a-1-\log a$、$r=(1+a)^2/2$。则
$\theta=\arg(v+i\pi)$、$\psi=\arg(v-r+i\pi)$。写 $\delta=\psi-\theta>0$。下面验证 $3\delta<\theta$。 当 $v<0$ 时，$	an\delta=\pi r/(\pi^2+d(d+r))$ 随 $r$ 增大、随 $d=-v$ 减小而增大。

- 若 $v\ge0$，则 $a<3/10$，故 $r<169/200$。令 $\vartheta(s)=\arg(s+i\pi)$，由 $\sin^2\vartheta\le\vartheta$ 得 $|(\log\vartheta)'|\le1/\pi$。于是 $\log(\psi/\theta)\le r/\pi<2/7\le\log(4/3)$。
- 若 $v<0$ 且 $a\le7/10$，则 $\theta\ge\pi/2$ 与 $r<\pi^2/6$ 给出 $\delta\le r/\pi<\theta/3$。
- 若 $7/10\le a\le1$，则 $d=-v>1$、$r\le2$。使用 $\tan\delta=\pi r/(\pi^2+d(d+r))$，得到 $3\delta<6\pi/(\pi^2+3)<\pi/2$。
- 若 $1\le a\le2$，则 $d\ge2$、$r\le9/2$、$\theta\ge2\pi/3$，因此 $3\delta<(27/2)\pi/(\pi^2+13)<2\pi/3$。
- 若 $a\ge2$，则 $d>\pi$，故 $\theta>3\pi/4$，而 $\delta<\pi-\theta<\theta/3$。

因此 $m\le3$ 时，$\Delta$ 在任意固定的 $I$ 上都有一致余量地落在 $(0,\pi)$。

## 从符号到严格交错

$\theta$ 随 $x$ 严格递减，且 $\theta'$ 在 $I$ 上远离零。因而两个相位 $q\theta$ 和 $q\theta+\Delta$ 均严格递减。由 (4)，各自的实根只能出现在相位 $(n+1/2)\pi$ 的 $O(k^{-1/2})$ 邻域。导数估计保证这些根简单，并使同一相位邻域中的所有根具有同一穿越方向，所以每个这样的邻域至多有一个根。对于完整落在 $I$ 内的邻域，相位中心两侧的异号保证至少一个根。

若 $E_{k+m-1}$ 的两个相邻根都落在 $I$，它们的相位邻域必须对应相邻整数。两端的 $P_k$ 相位相对 $E_{k+m-1}$ 的当前相位分别向前移动 $\Delta$，且移动量一致介于 $0$ 与 $\pi$。因此两根之间恰有一个 $P_k$ 的相位邻域，且该邻域完整落在间隙内。所需的简单负根由上一段给出。∎
