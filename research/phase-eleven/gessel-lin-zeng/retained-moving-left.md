# 固定保留数的最终实根性

对每个固定的整数 $m\ge1$，当 $k$ 充分大时，等权 Jacobi–Stirling 下降多项式 $P_k=A_{k,k-m}$ 的根全部简单且为负。保留数满足 $1\le m\le6$ 时还有

$$
E_{k+m-1}\prec P_k,\qquad E_n=A_{n,n}.
$$

充分大的起始阶允许依赖 $m$。下文取 $m\ge2$，保留一字母的严格比较已由 Ma–Wang 对所有阶证明。左侧割线估计与固定左端序号接合后，用两端的相位计数控制中段。[Ma–Wang，推论 2](https://arxiv.org/html/2610.03111v1#S4) · [固定左端序号](retained-left-root-gap.md)

## 左半平面的两条割线

令 $x<0$、$v=-x+1+\log(-x)$、$c=(1-x)^2$，记 $Z=cz$、$s=Z+v$。由[指数生成函数递推](retained-bulk-interlacing.md)，$u e^{-u}=-e^{s-1}$。引入 $\xi=\log(-u)$，取在 $Z=0$ 为实数的分支，满足

$$
s=1+\xi+e^\xi.
\tag{1}
$$

此分支在去掉两条水平射线 $(-\infty,0]\pm i\pi$ 的 $s$ 平面全纯，且 $|\Im\xi|<\pi$。事实上，条带内导数 $1+e^\xi$ 不为零，条带的边界映到这两条射线，且在闭条带内 $|\xi|\to\infty$ 时 $|1+\xi+e^\xi|\to\infty$。沿避开割线的路径，隐函数不能逃出条带或趋于无穷。去缝平面可沿水平方向缩到右半平面，因而单值延拓存在。

割线 $s=-y+i\pi$（$y>0$）的两侧边界值为 $\xi=A_\pm+i\pi$，其中 $A_\pm$ 是 $1+A-e^A=-y$ 的两个实根。一点需要排除的是割线的条带内原像。若 $\Im(1+\xi+e^\xi)=\pi$ 且 $0<\Im\xi<\pi$，取 $h=\pi-\Im\xi$，则 $e^{\Re\xi}=h/\sin h$，实部为 $1+\log(h/\sin h)-h\cot h>0$。$\Im\xi\le0$ 不能给出虚部 $\pi$。因此割线边界值确为上述两个实参数，且由隐函数定理在两侧分别取得。于是 $u=e^{A_\pm}>0$，并且上割线附近选取的 $\log u$ 在边界为实数。下割线取共轭。

记 $\lambda=-v+i\pi$、$r=|\lambda|$、$\theta=\arg\lambda$。令

$$
G^P(Z,v)=K_m(x(v),u(Z+v)),\qquad
G^E(Z,v)=\partial_Z^{m-1}\frac{u(Z+v)}{1-u(Z+v)} .
$$

原多项式 $P_k/k!$ 和 $E_{k+m-1}/k!$ 仅比这两个 $Z^k$ 系数多出负实因子 $\varphi_m(x)c^k$ 和 $\varphi_0(x)c^{k+m-1}$。上方奇点的主系数分别为

$$
A_0^P(v)=\frac{(1/2)_{2m}}{\sqrt{2}\,m!}(\lambda-c/2)^m,
\qquad
A_0^E(v)=\frac{(1/2)_{m-1}}{\sqrt 2}.
\tag{2}
$$

主奇幂的指数分别是 $\alpha_P=2m+1/2$ 和 $\alpha_E=m-1/2$。这里 $\lambda-c/2=x-1-\log(-x)+i\pi-c/2$，正是上分支的 $\mathcal I(x)$。为确定平方根的符号，从 $s=i\pi+d_0$（$d_0>0$）接近，写 $\xi=i\pi+\eta$。式 (1) 给出 $d_0=-\eta^2/2+O(\eta^3)$，由 $\Im\eta<0$ 得 $1-u=i\sqrt{2d_0}+O(d_0)$。故在上奇点的 $d=\lambda-Z$ 坐标中，取 $\arg d\in(0,2\pi)$ 有 $1-u=\sqrt{2d}+O(d)$。径向接近时 $\arg d=\arg\lambda$，上下割线用共轭分支。

## 整数极点少两次 $x$ 权重

积分递推使 $K_m$ 成为 $x,\log x$ 的多项式，其系数由 $u,\log u,(1-u)^{-1}$ 的多项式给出。给 $x$ 与 $\log x$ 各计一个次数，则次数至多 $2m$。对单项式 $\xi^p(\log\xi)^q$，$M_\xi^2$ 至多使 $p$ 增加二，且不会增加 $q$。对 $p>0$ 的项，积分 $\xi^{p-1}(\log\xi)^q$ 至多保持总次数。对 $p=0$ 的项，$q$ 至多为上一阶的总次数，积分再增加一次对数。

更强的是，在 $d=\lambda-Z$ 的 Puiseux 展开里，**整数负幂的系数的 $x,\log x$ 次数至多 $2m-2$**。将积分递推拆为 $\int_x^1+\int_1^{u(d)}$，并用
$M_\xi=\xi\partial_\xi-(1-\xi)\partial_d$。
固定端积分保持整数幂与半整数幂各自的类型，且对整数非负幂求导仍得到解析项。$K_0$ 只有一个半整数极点，不含整数极点。故固定端产生的整数极点来自前一阶，次数最多增加二。变动端的积分与 $x$ 无关，其整数极点系数次数为零。归纳得到所述次数界。对 $G^E$，负幂全为半整数，因为它由 $K_0$ 求整数次导数得到。

因此，写主奇点处的所有负幂为
$\sum_{h=0}^{2\alpha-1} A_h(v)d^{-\alpha+h/2}$。对于 $G^P$ 取 $b=2m$，对于 $G^E$ 取 $b=0$，都有 $|A_0|\asymp v^b$ 和 $|A_h|=O(v^b)$，并且

$$
\Im(A_h/A_0)=O(1/v),\qquad
A_h/A_0=O(v^{-2})\quad(h\text{ 为奇数}).
\tag{3}
$$

第一个估计使用上分支 $\log x=\log(-x)-i\pi$，以及对数系数在 $\log u=0$ 的展开均为实数。第二个估计正是整数极点的次数损失。

## 完整割线积分

从 $G^P$ 或 $G^E$ 中减去两主奇点的所有负幂，所余函数在两处奇点有界。设 $J(y)$ 为上方割线 $Z=\lambda-y$ 的余函数跳量。对某个只依赖 $m$ 的整数 $M$，

$$
|J(y)|\le C v^b(1+y)^M,\qquad
|\Im J(y)|\le C v^{b-1}(1+y)^M\qquad(y\ge0).
\tag{4}
$$

在 $y$ 小时，这来自减项后的收敛 Puiseux 展开。在 $y$ 远离零时，割线上的 $u=e^{A_\pm}$、$\log u=A_\pm$ 均为实数，且 $|u|+|\log u|=O(1+y)$，$(1-u)^{-1}$ 一致有界。$G^P$ 的虚部只来自 $\log x=\log(-x)-i\pi$，在每个含对数的实系数单项式中至多少一个对数幂。$G^E$ 的边界值为实数。减去的半整数幂在割线两侧只相差一个实符号，其系数也满足同阶界。因此 (4) 在全割线上成立。

余函数在无穷远只有多项式增长。由 (1) 与 $|\Im\xi|<\pi$，当 $\Re\xi\le0$ 有 $|\Re\xi|=O(1+|s|)$，当 $\Re\xi>0$ 有 $e^{\Re\xi}=O(1+|s|)$；而 $u\to1$ 只能发生在 $s\to\pm i\pi$。故可将 Cauchy 圆推出无穷，用两条完整割线的跳量积分给出余函数系数。上方贡献为符号不影响估计的积分

$$
\frac{1}{2\pi i}\int_0^\infty J(y)(\lambda-y)^{-k-1}\,dy.
$$

写 $W(y)=(1-y/\lambda)^{-k-1}$。对 $v$ 足够大，

$$
|W(y)|\le (1+c_0y/v)^{-k-1},\qquad
|\Im W(y)|\le C\frac{(k+1)y}{v(v+y)}\,|W(y)|.
$$

后一式来自 $1-y/\lambda$ 的辐角。若 $v/k\le1$，展开 $(1+y)^M$ 并对每项用 Beta 积分，得到

$$
\int_0^\infty(1+y)^M|W(y)|\,dy=O(v/k),\qquad
\int_0^\infty y(1+y)^M|W(y)|\,dy=O((v/k)^2).
$$

结合 (4)，上方积分在除去 $\lambda^{-k-1}$ 后，绝对值为 $O(v^b v/k)$，虚部为 $O(v^{b-1}v/k)$，这里先保留轮廓因子 $1/(2\pi i)$ 在积分外。再除以 $A_0\binom{k+\alpha-1}{k}\lambda^{-k-\alpha}$，相应前因子含 $\lambda^{\alpha-1}/(iA_0)$。由于 $\alpha$ 为半整数、$\arg\lambda=\pi+O(1/v)$，且 $A_0$ 距某个非零实数的相对误差为 $O(1/v)$，该因子的辐角距 $0$ 或 $\pi$ 也只有 $O(1/v)$。因此相对余量满足

$$
|\mathcal R_+|=O((v/k)^\alpha),\qquad
|\Im\mathcal R_+|=O((v/k)^\alpha/v).
\tag{5}
$$

保留的次主项相对于主项的精确系数比为
$(A_h/A_0)\binom{k+\alpha-h/2-1}{k}\lambda^{h/2}/\binom{k+\alpha-1}{k}$。
当 $h$ 偶数，$\lambda^{h/2}$ 的辐角距 $0$ 或 $\pi$ 只有 $O(1/v)$；当 $h$ 奇数，(3) 提供 $v^{-2}$。
故取 $0<v/k\le\varepsilon\le1$，将上方全部贡献写成主项乘 $(1+\gamma_k)$，则

$$
|\gamma_k|\le C_m\sqrt\varepsilon,\qquad
|\Im\gamma_k|\le C_m\sqrt\varepsilon/v .
\tag{6}
$$

两个割线的贡献共轭。设 $\mathcal A_k=|A_0|\binom{k+\alpha-1}{k}r^{-k-\alpha}$，以及 $\Phi_k=(k+\alpha)\theta-\arg A_0$。相应的实际系数因此是 $2\mathcal A_k\Re(e^{-i\Phi_k}(1+\gamma_k))$。

## 到固定左根的接续

对两多项式，相位差为
$\Delta=\theta-m(\arg(\lambda-c/2)-\theta)$。当 $v$ 足够大，

$$
\theta=\pi-\pi/v+O(v^{-3}),\qquad
\Delta=\pi-(m+1)\pi/v+O_m(v^{-2}).
$$

取 $V_m$ 足够大并固定，再取 $\varepsilon_m>0$ 足够小，使 (6) 的相位扰动严格小于上述两个距 $\pi$ 的余量。在任一比较根处，$\cos\Phi_k^E=O_m(\sqrt{\varepsilon_m}/v)$，而 $P$ 的归一化值符号为 $-\operatorname{sgn}\sin\Phi_k^E$。

根处导数同样可以严格定号。写 $g_k=[Z^k]G$。因为 $s=Z+v$，有

$$
g_k'(v)=(k+1)g_{k+1}(v)+[Z^k](x'(v)\partial_x K_m)
$$

用于 $G^P$，而 $G^E$ 只有第一项。最后一项的 $x$ 权重降低一阶，所以同一割线估计给出 $O(\mathcal A_k/v)$。在 $g_k=0$ 处，下一阶相位增加 $\theta$，而 $\sin\theta\asymp1/v$。由 (6)，$(k+1)g_{k+1}$ 的符号为 $-\operatorname{sgn}\sin\Phi_k$，幅度至少为常数乘 $(k/v^2)\mathcal A_k$。取 $\varepsilon_m$ 足够小后，这严格支配 $O(\mathcal A_k/v)$。因此根简单，同一相位节点附近的根至多一个。

两个相位在 $V_m\le v\le\varepsilon_m k$ 内都严格递增，导数为 $\Theta(k/v^2)$。比较多项式的相邻根对应相邻半整数相位节点，若跳过节点则符号振荡必加出一根。两相邻比较根的 $v_1,v_2$ 满足 $v_2/v_1=1+O(\varepsilon_m)$，因为 $k(1/v_1-1/v_2)=O(1)$。在其间，相位移动 $\Delta$ 在 $\pi$ 下方留有 $\Theta(1/v)$ 的余量，而 (6) 的定位误差为 $O_m(\sqrt{\varepsilon_m}/v)$。所以恰有一个可能的 $P$ 相位节点，端点异号保证该节点附近有一根。得到整个 $V_m\le v\le\varepsilon_m k$ 内的严格逐隙交错。

取固定整数 $J_0>2/\varepsilon_m$。由[最左根的锐利间隙](retained-left-root-gap.md)，第 $J_0$ 个及第 $J_0+1$ 个左比较根都满足 $v=k/J+O(\log k)$（$J$ 为各自的序号），故固定左间隙与移动区间重叠。于是对于足够大的固定 $V_m$，两端均落在 $v\ge V_m$ 的每个相邻比较间隙已得到一个简单负根。最左侧另有一个简单负根。右侧在 $x-\log(-x)-1\ge V_m'$ 时有相同结论，且最靠近零的比较根外另有一根。[右侧移动区间及对数带接续](retained-moving-right.md)

## 固定中段的根数

现在用 $x$ 作变量，令 $\lambda(x)=x-\log(-x)-1+i\pi$、$\theta=\arg\lambda(x)$、$\psi=\arg(\lambda(x)-c/2)$。在任意固定负实紧区间中，[固定区间的双奇点转移](retained-bulk-interlacing.md)给出两个相位

$$
\Phi_E=(k+m-1/2)\theta,
\qquad
\Phi_P=\Phi_E+\Delta,
\qquad
\Delta=\theta-m(\psi-\theta).
$$

转移和导数估计对每个固定 $m$ 都成立。两相位的导数均为 $-\Theta(k)$。实根只能在半整数相位节点的 $O_m(k^{-1/2})$ 邻域，完整落在该区间的每个邻域恰有一根。导数估计给出根处穿越方向，因而每根简单。

在左侧已证交错带中取一个固定小区间，在右侧已证交错带中也取一个。由两端的相位余量，$0<\Delta<\pi$ 在这两个固定小区间内均有严格的一致余量。取固定紧区间 $I\subset(-\infty,0)$，使两小区间包含在其内部。对充分大的 $k$，两小区间各存在比较根，任选一对，按 $x_L<x_R$ 排列。其相位分别为 $(r+1/2)\pi+o(1)$、$(s+1/2)\pi+o(1)$，其中 $r>s$。由于每个中间相位节点都有唯一比较根，两根之间有 $r-s$ 个相邻比较间隙。

在 $x_L$ 和 $x_R$，$\Phi_P$ 分别严格落在各自比较相位节点之后、下一节点之前，且与节点保持统一正距离。严格单调性故使 $P_k$ 相位在 $(x_L,x_R)$ 也恰穿过 $r-s$ 个半整数节点。每个节点有一个简单负根。将它们与左右两尾的根合计，得到 $\deg E_{k+m-1}+1=k+m-1=\deg P_k$ 个简单负根。

当 $1\le m\le6$ 时，$0<\Delta<\pi$ 在整个固定中段成立，因此每个比较间隙分别含一个 $P_k$ 根。两尾也已逐隙证明，故得严格全阶交错。对于更大的固定 $m$，中段的根数计数只使用两端的相位余量。[一至六字母的相位判据](retained-six-phase.md) ∎
