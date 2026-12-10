# 保留数固定时向原点迁移的交错

固定保留数 $m\ge2$，令 $P_k=A_{k,k-m}$、$E=E_{k+m-1}$，以及

$$
v(x)=x-\log(-x)-1,\qquad D=\frac{11\pi^2}{10}.
$$

存在 $V_m>0$。当 $k$ 充分大时，若 $E$ 的一对相邻负根均满足

$$
V_m\le v(x)\le \sqrt{\frac{Dk}{\log k}},
\tag{1}
$$

则两根之间恰有 $P_k$ 的一个简单负根。该区间与[任意常数大于 $\pi^2$ 的右端对数带](retained-theta-log-constant.md)重叠。再接上[固定负实区间的交错](retained-six-phase.md)，可得对 $1\le m\le6$、任意固定 $B>0$，当 $k$ 充分大时，$E$ 在 $[-B,0)$ 中的每一对相邻根之间恰有 $P_k$ 的一个简单负根。$m=1$ 的全阶比较本身已知。向负无穷迁移的区间不在此结论内。

## 同一坐标中的两个奇点

沿用[Lambert W 积分递推](retained-bulk-interlacing.md)。固定 $x=x(v)<0$，写 $c=(1-x)^2$，以 $Z=cz$ 代替指数生成变元，并设 $s=Z-v$。此时

$$
u e^{-u}=-e^{s-1},\qquad u(s)=-W_0(e^{s-1}).
$$

在 $Z=0$，$u=x$。主支的割缝在 $s$ 平面是从 $(2h+1)i\pi$ 向右的水平射线。选取 $\log x=\log(-x)-i\pi$，则沿这张割缝平面有 $\log u=s+u-1-i\pi$。上方奇点 $s=i\pi$ 对应 $\log u=0$，下方取共轭表示。两个指数生成函数的系数，分别除去实负因子 $\varphi_m(x)c^k$ 和 $\varphi_0(x)c^{k+m-1}$ 后，为

$$
[Z^k]\,G^P(Z,v),\quad [Z^k]\,G^E(Z,v),
\qquad
G^P=K_m(x(v),u(Z-v)),\quad G^E=\partial_Z^{m-1}\frac{u}{1-u}.
$$

这里的两个系数分别对应 $P_k/k!$、$E/k!$。主奇点写作 $\lambda=v+i\pi$、$\bar\lambda$，令 $r=|\lambda|$、$\theta=\arg\lambda$。[NIST DLMF，Lambert W 主支](https://dlmf.nist.gov/4.13)

积分递推还有一个次数性质。$K_m$ 关于 $\log x,\log u$ 的总次数至多为 $m$，关于 $(1-u)^{-1}$ 的次数至多为 $4m+1$，其余因子均为 $x,u$ 的多项式。这由递推归纳得到：$\xi\partial_\xi$ 保持对数次数，$u(1-u)^{-1}\partial_u$ 每次至多增加二阶极点，含 $d\xi/\xi$ 的积分至多提高一次对数次数。于是以 $d=\lambda-Z$，上方的局部展开为

$$
G(Z,v)=\sum_{h=0}^2 A_h(v)d^{-\alpha+h/2}
+O(v^b|d|^{-\alpha+3/2}).
\tag{2}
$$

对于 $G^P$，$(\alpha,b)=(2m+1/2,m)$；对于 $G^E$，$(\alpha,b)=(m-1/2,0)$。在两种情况下，余项均在固定小圆盘的割缝扇区内一致。主系数分别为

$$
A_0^P(v)=\frac{(1/2)_{2m}}{\sqrt2\,m!}(\lambda-c/2)^m,
\qquad A_0^E(v)=\frac{(1/2)_{m-1}}{\sqrt2}.
\tag{3}
$$

对 $G^P$，$A_h$ 是 $x$ 及 $\log(-x)-i\pi$ 的实系数多项式，对数次数至多为 $m$。这来自 $1-u=\sqrt{2d}+O(d)$ 的实系数展开和 $\log u=0$ 的极限。因此 $A_h=O(v^b)$、$\Im A_h=O(v^{b-1})$，而 $|A_0|\asymp v^b$。对 $G^E$，$A_h$ 为实常数。综上，对 $h=1,2$，有

$$
\left|\frac{A_h}{A_0}\right|=O(1),\qquad
\Im\!\left(\frac{A_h}{A_0}\right)=O(1/v).
\tag{4}
$$

## 一致转移及相位误差

取外圆 $|Z|=R=\sqrt{v^2+(5\pi/2)^2}$。其内只有两个奇点及向右的短割缝。外圆上 $\Re s\le R-v=O(1/v)$，主支 $u$ 一致有界，且 $|\log u|=O(v)$。外圆到任一临界原像的距离至少为常数乘 $v^{-1}$，故 $|1-u|\gg v^{-1/2}$。因此在外圆两侧的边界值上，$G=O(v^{b+\alpha})$。当 $V_m$ 取大时，两个割缝在圆内的长度为 $O(1/v)$，全部位于 (2) 的固定局部展开邻域。

从 $G$ 减去两处的前三个奇项。在每个奇点作半径 $r/k$ 的小圆，并沿割缝两侧接到外圆，将 Cauchy 轮廓移到这些曲线。此时小圆半径小于割缝长度，因为 $v^2/k=O(1/\log k)$。设 $p=\alpha-3/2\ge0$。减项后的余函数在每条割缝旁为 $O(v^b|d|^{-p})$；另一处奇点的减项在这里全纯有界，也包含于此估计。在割缝 $Z=\lambda+y$ 上，$0\le y=O(1/v)$，有 $|Z|^{-k-1}\le O(r^{-k-1})e^{-c_0ky/v}$。因此内圈及割缝积分合计为 $O(v^{b-p}k^{p-1}r^{-k})$。外圈给出 $O(v^{b+\alpha}R^{-k})$。这直接给出相对于主振幅的绝对误差

$$
O\!\left((v/k)^{3/2}+
\frac{v^{2\alpha}}{k^{\alpha-1}}\left(\frac rR\right)^k\right)=o(1/v).
\tag{5}
$$

最后一个等式在 (1) 一致成立。因为
$k\log(R/r)\ge 21\pi^2k/[8(v^2+25\pi^2/4)]\ge(9/4)\log k$
对充分大的 $k$ 成立，而 $v^{2\alpha}/k^{\alpha-1}=O(k)$。

记 $\mathcal A_k=|A_0|\binom{k+\alpha-1}{k}r^{-k-\alpha}>0$，及
$\Phi_k=(k+\alpha)\theta-\arg A_0$。由精确二项转移，两个保留的次主项相对于上方主项的比值为

$$
\frac{A_h}{A_0}
\frac{\binom{k+\alpha-h/2-1}{k}}{\binom{k+\alpha-1}{k}}
\,\lambda^{h/2},\qquad h=1,2.
$$

这些比值的和记为 $\epsilon_k$。由 (4)，有
$\Re\epsilon_k=O(\sqrt{v/k})$、$\Im\epsilon_k=O(\sqrt{v/k}/v)$。
故 (5) 给出

$$
\frac{[Z^k]G}{2\mathcal A_k}
=\Re\bigl(e^{-i\Phi_k}(1+\epsilon_k)\bigr)+o(1/v).
\tag{6}
$$

特别地，在一处实根，$\cos\Phi_k=o(1/v)$。这里次主项的实部可以大于 $1/v$；它只是改变振幅。由对数的次数界，次主项引起的相位误差比 $1/v$ 小。

## 相邻间隙的根数

两个相位之差为
$\Delta=\Phi_k^P-\Phi_k^E=\theta-m(\arg(\lambda-c/2)-\theta)$。
当 $v\ge V_m$，$\theta\asymp1/v$ 而括号内为 $O(1/v^2)$，所以 $\Delta\asymp1/v>0$。两个相位都严格递减，导数为 $-\Theta(k/v^2)$。在 $E$ 的一处零点，(6) 给出 $P$ 的归一化值符号为 $-\operatorname{sgn}\sin\Phi_k^E$。

还需确保根在相位带中只穿越一次。写 $g_k(v)=[Z^k]G(Z,v)$。在缩放坐标中有精确导数式

$$
g_k'(v)=-(k+1)g_{k+1}(v)+[Z^k]\bigl(x'(v)\partial_xK_m\bigr)
$$

用于 $G^P$，$G^E$ 只保留第一项。$\partial_x$ 在此固定 $s$ 及 $u$。因为 $x'(v)=x/(x-1)$，最后一项仍在上述一致轮廓界内，绝对值为 $O(\mathcal A_k)$。在 $g_k(v)=0$ 处，(6) 使 $g_{k+1}$ 的归一化符号为 $-\operatorname{sgn}\sin\Phi_k$，因为下一阶相位仅增加 $\theta\asymp1/v$，而当前余弦为 $o(1/v)$。$(k+1)\mathcal A_{k+1}\sin\theta\asymp (k/v^2)\mathcal A_k$ 严格支配 $O(\mathcal A_k)$。因此根简单，且同一相位节点附近的每个根具有同一穿越方向，于是每个节点至多一个根。

$E$ 的相邻根必对应相邻的半整数相位节点。若跳过一个节点，则由 (6) 在该节点两侧有异号，必添一根。对 $(v_1,v_2)$ 中的一对相邻比较根，由 $\Phi_E'\asymp-k/v^2$ 还知 $v_2-v_1=O(1/\log k)$。因此从两端相位各向前移动 $\Delta\asymp1/v$，而根的定位误差为 $o(1/v)$，严格使间隙包含恰好一个可能的 $P$ 相位节点。端点处的 $P$ 符号相反，故这一节点处恰有一个简单负根。

## 和对数带接续

在既有对数带取 $D_0=21\pi^2/20<D$，末端比较根序号 $j_0=\lfloor\sqrt{k\log k/D_0}\rfloor$。由其相应尺度
$w_{j_0}=(j_0/(j_0+1))^{k+m-1+j_0}$ 和相对定位误差 $o(1)$，

$$
v(e_{j_0})=k/j_0+o(1)=(1+o(1))\sqrt{\frac{D_0k}{\log k}},
$$

故严格落在 (1) 内。对数带已有根的全部序号，移动区间从内侧接续。对任意固定 $m\ge2$，这覆盖两端均满足 $v\ge V_m$ 的每个相邻比较间隙，最靠近原点的比较根外还有一个简单负根。当 $m\le6$，另一端的 $v\in[V_m,V_m+1]$ 与固定负实区间证明有重叠，且比较相位在此区间经过多个节点，故没有相邻间隙跨过整个接合段。∎
