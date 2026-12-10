# 固定删除数的波动方程归约

四删比较的右端已具备[对数尺度交错证书](four-deletion-theta-band.md)。这里给出固定删除数的精确生成式，将四删的复奇性问题归约到无标记的一个波动方程和四组明确的初始数据。推导中的标记 $w$ 始终计删除数。

## 生成函数与算子

写 $p_{k,i}(n)=[z^i]\mathrm{JS}(n+k,n;z)$，记 $\Theta=x\partial_x$。定义

$$
\mathcal Q(t,x,w)=
\sum_{k\ge0}\sum_{i=0}^k
\frac{w^i t^{2k-i}}{(2k-i)!}\sum_{n\ge0}p_{k,i}(n)x^n .
$$

由 Jacobi–Stirling 对角递推，精确成立

$$
(1-x)\mathcal Q_{tt}-w\Theta\mathcal Q_t-\Theta^2\mathcal Q=0,
\qquad
\mathcal Q(0,x,w)=\frac1{1-x},\quad
\mathcal Q_t(0,x,w)=\frac{wx}{(1-x)^3}.
\tag{1}
$$

其中 $p_{k,i}(n)-p_{k,i}(n-1)=n^2p_{k-1,i}(n)+np_{k-1,i-1}(n)$，第二项使 $t$ 的次数比第一项多减一。对 $k\ge1$，$\mathcal Q$ 的对应系数是
$xA_{k,i}(x)/(1-x)^{3k-i+1}$，与本期其他稿采用的内部下降归一化一致。[Gessel–Lin–Zeng，式 (2.4)、(2.6)](https://arxiv.org/pdf/1201.0622#page=5)

令 $s=\sqrt{1+w^2/4}$，并取

$$
x=s^2X,\qquad t=s\tau+\frac w2\log(s^2X),\qquad
H(\tau,X,w)=\mathcal Q(t,x,w).
$$

在固定 $t$ 的 $x$ 导数中，$\Theta=\Theta_X-\frac{w}{2s}\partial_\tau$。代入 (1) 后，混合导数精确消失：

$$
(1-X)H_{\tau\tau}-\Theta_X^2H=0.
\tag{2}
$$

因此全部删除阶共用同一个齐次方程。标记只通过在 $\tau=0$ 的初值进入。

## 无删除基准的闭式

固定 $n$，定义

$$
Q_n(t,w)=\sum_{k\ge0}\sum_{i=0}^k p_{k,i}(n)
\frac{w^it^{2(n+k)-i}}{(2(n+k)-i)!}.
$$

有 $Q_0=1$，对 $n\ge1$，$Q_n''-nwQ_n'-n^2Q_n=Q_{n-1}$ 及零初值。令
$\lambda_\pm=(w\pm\sqrt{w^2+4})/2$、$U_\pm(t)=(e^{\lambda_\pm t}-1)/\lambda_\pm$。Laplace 变换给出
$\widehat Q_n(s)=1/[s\prod_{j=1}^n(s-j\lambda_+)(s-j\lambda_-)]$。因此

$$
Q_n=\partial_t\left(\frac{U_+^n}{n!}*\frac{U_-^n}{n!}\right),
\qquad
\partial_t^{2n}Q_n=
\partial_t\left(\partial_t^n\frac{U_+^n}{n!}*
\partial_t^n\frac{U_-^n}{n!}\right).
$$

星号在这里为关于 $t$ 的卷积。后一公式没有边界项，因为两个幂都在 $t=0$ 至少消失 $n$ 阶。若 $Y_\pm=t+uU_\pm(Y_\pm)$，Lagrange 反演给出
$\partial_t^n(U_\pm^n/n!)=[u^n]\partial_tY_\pm$。所以 $\mathcal Q=\sum_n x^n\partial_t^{2n}Q_n$ 也可写为两个逆函数导数的逐系数匹配卷积。

在 $w=0$，$Q_n(t,0)=(2\sinh(t/2))^{2n}/(2n)!$，可直接代入常微分方程。令 $Y(t,u)$ 是满足 $Y=t+2u\sinh(Y/2)$ 的局部逆函数，则取其导数的偶次 $u$ 系数给出

$$
\mathcal Q(t,x,0)=\frac{\partial_tY(t,\sqrt x)+\partial_tY(t,-\sqrt x)}2 .
\tag{3}
$$

对 $x=-a<0$，令 $b=\sqrt{1+a}$，以及
$\ell=2b-\log((b+1)/(b-1))$。在 $u=i\sqrt a$ 的逆函数，临界值为 $\ell+i\pi$ 和 $-\ell-i\pi$（及沿虚轴 $4\pi i$ 的平移）。这是从 $1-u\cosh(Y/2)=0$ 直接算出的。共轭逆函数给出另外两个最近临界候选。这组基准点和 (2) 的特征一致。

## 四阶初值的有限归约

写 $H=\sum_{i\ge0}w^i H_i$。令 $L=\frac12\log X$、$B=1/(1-X)$，并设

$$
\begin{aligned}
S_1&=\frac{X L^2 A_{1,0}}{2(1-X)^4}+\frac{X L A_{1,1}}{(1-X)^3},&
T_1&=\frac{X L A_{1,0}}{(1-X)^4}+\frac{X A_{1,1}}{(1-X)^3},\\
S_2&=\frac{X L^4 A_{2,0}}{24(1-X)^7}
+\frac{X L^3 A_{2,1}}{6(1-X)^6}
+\frac{X L^2 A_{2,2}}{2(1-X)^5},&
T_2&=\frac{X L^3 A_{2,0}}{6(1-X)^7}
+\frac{X L^2 A_{2,1}}{2(1-X)^6}
+\frac{X L A_{2,2}}{(1-X)^5}.
\end{aligned}
$$

各 $A$ 的变量为 $X$。由于在 $\tau=0$ 代入 $t=w\log(x)/2$，项 $w^i t^{2k-i}$ 都有总幂次 $2k$，初位移只取偶阶。同理初速度只取奇阶。到阶四的非零数据为

$$
\begin{aligned}
\partial_\tau H_1(0)&=T_1,\\
H_2(0)&=XB'/4+S_1,\\
\partial_\tau H_3(0)&=T_2+XT_1'/4+T_1/8,\\
H_4(0)&=X^2B''/32+XS_1'/4+S_2 .
\end{aligned}
$$

使用 $A_{1,0}=1+X,A_{1,1}=1$ 及
$A_{2,0}=1+14X+21X^2+4X^3$、
$A_{2,1}=2+12X+6X^2$、
$A_{2,2}=1+2X$，
直接在 $X=1$ 展开，得到以下极部：

$$
\begin{aligned}
\partial_\tau H_1(0)&=-B/12+\text{解析函数},\\
H_2(0)&=-B/8+\text{解析函数},\\
\partial_\tau H_3(0)&=\frac{X(1+X)}{12(1-X)^4}+\text{解析函数},\\
H_4(0)&=19B/1152+\text{解析函数}.
\end{aligned}
\tag{4}
$$

第三行的极部正是 $(1-X)^{-1}\Theta_X^2B/12$。故四组初值的极部均由 (3) 的时间导数或积分精确传播。其余只涉及两组解析初位移、两组解析初速度。

反向代换给出

$$
\mathcal Q(t,x,w)=H\!\left(\frac{t-(w/2)\log x}{s},\,\frac{x}{s^2},\,w\right).
$$

在四阶系数中，从 $H_0$ 的纯位移产生
$(\log x)^4\partial_t^4 H_0/384$。其他项至多含三个显式时间导数，以及 (4) 的初值余量所生成的基准波动解。下一步所需估计是沿两个特征的解析初值传播及其转折点 $X=1$ 的一致控制。仅初值在 $X=1$ 解析，不足以推出传播后仍解析，因为 $(1-X)^{-1}\Theta_X^2$ 可将解析函数变为含极点的函数。这是利用本归约完成四删双奇点转移的具体缺口。

## 转折点的势函数

在 $X$ 的局部分支上取 $h=\sqrt{1-X}$，定义

$$
r=2h+\log\frac{1-h}{1+h},\qquad
Y(\tau,r)=h^{1/2}H(\tau,X).
$$

对 $u=\log X$ 有 $dr/du=h$。将 (2) 换到 $r$ 坐标得到 $H_{\tau\tau}-H_{rr}-A H_r=0$，其中 $A=d(\log h)/dr=-X/(2h^3)$。乘子 $h^{1/2}$ 消去一阶导项，从而

$$
Y_{\tau\tau}-Y_{rr}+V(r)Y=0,\qquad
V(r)=\tfrac12 A'(r)+\tfrac14 A(r)^2
=-\frac{X(4+X)}{16(1-X)^3}.
$$

使 $r\to0$ 的分支上，$r=-2h^3/3+O(h^5)$，故

$$
V(r)=-\frac{5}{36r^2}+O(r^{-4/3}).
$$

在这个局部模型，空间二阶算子的指标为 $1/6$ 和 $5/6$。在 $X=1$ 解析的初值经乘子后从 $r^{1/6}$ 开始，后续幂次以 $2/3$ 递增。这给出需要传播的初值与转折点系数的精确局部形式。
