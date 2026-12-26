# 双长列在前半秩的全参数定理

**定理。** 对任意秩 $n$ 和任意 $1\le H\le K\le n/2$，Schubert 棋盘

```math
1^p,2^q,H,K
```

的 $Z$ 多项式有 $n$ 个简单负根。$p,q$ 为任意非负整数，各列可独立取任意有限非负权，列高须合法。更强地，每个可行非空选列集都可独立给有限非负权，空集权一。

此前[统一比例定理](https://github.com/F1Justin/MathLab/blob/ca827f257368c80c404b1eeae616ad51a79a193f/research/phase-eleven/jacobi-higher-positive-nodes/schubert/short-proportion-118.md)要求 $n\ge118K$。这里沿用[棋盘和权的定义](https://github.com/F1Justin/MathLab/blob/ca827f257368c80c404b1eeae616ad51a79a193f/papers/editions/schubert-jacobi/schubert.tex)，固定选列集后按列高从小到大选择严格递增的行号。下面证明在尚需处理的节点上，第二列每增加一行，四个选列组的外向商都严格增加。证明中近零角的网格是**连续积分的上下界**，不对秩或列高作截断。

## 节点与增量

取 $0<h<\pi/2$，令 $r=\cos h>0$ 为 $A_n=P_n^{(1,1)}/(n+1)$ 的零点，$u=\sin h$。由[秩 544 以内](https://github.com/F1Justin/MathLab/blob/ca827f257368c80c404b1eeae616ad51a79a193f/research/phase-eleven/jacobi-higher-positive-nodes/schubert/finite-all-angular.md)、中央节点的[中秩段](https://github.com/F1Justin/MathLab/blob/ca827f257368c80c404b1eeae616ad51a79a193f/research/phase-eleven/jacobi-higher-positive-nodes/schubert/central-mid-ranks.md)和[从 1501 起的无穷段](https://github.com/F1Justin/MathLab/blob/ca827f257368c80c404b1eeae616ad51a79a193f/research/phase-eleven/jacobi-higher-positive-nodes/schubert/central-prefix-legendre.md)、[最外十三个节点](https://github.com/F1Justin/MathLab/blob/ca827f257368c80c404b1eeae616ad51a79a193f/research/phase-eleven/jacobi-higher-positive-nodes/schubert/further-positive-nodes.md)及[高度 86 以内](https://github.com/F1Justin/MathLab/blob/ca827f257368c80c404b1eeae616ad51a79a193f/research/phase-eleven/short-height-interlacing/schubert/double-through-86.md)的逐组符号，只需考虑

```math
n\ge545,\quad 0<h<\pi/3,\quad T=nh\ge43.8,\quad 3\le H<K,\quad K\ge87.
```

确实[同序 Sturm 比较](https://github.com/F1Justin/MathLab/blob/ca827f257368c80c404b1eeae616ad51a79a193f/research/phase-ten/schubert/all-order-jacobi-phase.md)给出 $(n+1.5)h>14\pi$。$H\le2$ 及只选一根长列的组用[全高度单长列定理](https://github.com/F1Justin/MathLab/blob/ca827f257368c80c404b1eeae616ad51a79a193f/research/phase-nine/schubert/all-heights.md)。两列高度相等时，选两列的贡献等于将第一根降低一格后的贡献。

写 $a_j=A_j(r)$，$Q_j=u a_{n-j}/a_{n-1}$。沿用[两切点公式](https://github.com/F1Justin/MathLab/blob/ca827f257368c80c404b1eeae616ad51a79a193f/research/phase-nine/schubert/two-flag-theorem.md#the-mixed-prefix-for-any-two-heights)。固定新加入的第二切点 $k$，令 $X=Hh,\ Y=kh,\ H<k\le n/2$。不选短列时，外向商的增量乘 $ru$ 为

```math
I(H,k)=\sum_{j=1}^H \left[a_jQ_j+(a_k-a_ja_{k-j})Q_k\right].           \tag{1}
```

外向商指路径贡献除以 $-r a_{n-1}$。选短列时令

```math
b=1-5u^2/4,\quad v=-u^2/4,\quad\alpha=2+3/(n-1),\quad
 W_j=a_j-r a_{j-1}.
```

各组增量乘 $r$ 并按下表除以正数后，是

```math
\sum_{j=j_0}^H [d+f_j Q_j+(f_k-f_j a_{k-j})Q_k].         \tag{2}
```

| 短列 | $j_0$ | 除数 | $d$ | $u f_j$ |
|---|---:|---:|---|---|
| 一根高一 | 2 | 1 | $r$ | $W_j$ |
| 两根短列 | 3 | 1 | $r(1+\alpha v)$ | $W_j-v a_{j-2}$ |
| 一根高二 | 2 | 3 | $r(1+\alpha b)/3$ | $(W_j+a_j-b a_{j-2})/3$ |

最后一组的 $j=2$ 项只用第一组的**整个加数**除以三。两根短列只计可行选择。证明 (1)、(2) 在 $k\ge87$ 严格正，即可从高度 86 起逐步归纳，利用等高恒等式处理每一步的对角线。所有所引节点检验都在乘列权以前按组进行。最高次数的正系数、端点值、奇偶性及[节点计数](https://github.com/F1Justin/MathLab/blob/ca827f257368c80c404b1eeae616ad51a79a193f/research/phase-nine/schubert/two-flag-theorem.md)遂给出定理。

## 与秩无关的界

写 $s=jh$，以下反向估计对 $j\le n/2$ 使用。由[正交归一的反向递推](https://github.com/F1Justin/MathLab/blob/ca827f257368c80c404b1eeae616ad51a79a193f/research/phase-nine/schubert/central-all-ranks.md#the-orthonormal-reverse-recurrence)，

```math
Q_j=\gamma_j(\sin s+\epsilon_j),\qquad
 1\le\gamma_j\le(1-s/T)^{-3/2},\qquad
 |\epsilon_j|\le\frac{1.01s}{T(T-s)}.                              \tag{3}
```

具体地，在指标 $l=n-j+1,\ldots,n-1$ 的扰动范数至多
$b_l+e_l r/u\le0.8/(l^2u)$。这由该处 $q_l=3/((2l+1)(2l+3)),\ e_l\le1.01q_l,\ b_l\le(q_l-q_{l+1})/[2(1-q_l)]$ 及 $l\ge272$ 直接给出。总和不超过 $0.8(h/u)s/[T(T-s)]$，用 $h/u<1.21$ 与指数乘积界即得 (3)。特别地 $|Q_j|<2.90$。

对 $s$ 在 $[0,t]$ 且 $T\ge T_0$ 的参数盒，用

```math
G(t,T_0)=
 \min(2^{3/2},(1-t/T_0)^{-3/2})
 \left(1+\frac{1.01t}{T_0\max(T_0-t,t)}\right)                        \tag{4}
```

作绝对值上界，$t\ge T_0/2$ 时第一因子一律取 $2^{3/2}$。保留符号时用第二因子的增量扩大正弦区间，再乘从一到第一因子的区间。

### 正向包络

令 $M=j+3/2,\ D_j=u A_j'(r)/j$。[Jacobi 能量式](https://github.com/F1Justin/MathLab/blob/ca827f257368c80c404b1eeae616ad51a79a193f/research/priority-frontier/schubert/single_cut.md#the-larger-angle-range)给出

```math
\left|\frac{j}{j+3}D_j\right|
 \le \frac{1.6}{(Mu)^{3/2}}
        \left(1+\frac{1.5}{\sqrt{(Mu)^2-0.75}}\right),
 \qquad
 |a_j|\le\frac{1.6}{(Mu)^{3/2}\sqrt{1-0.75/(Mu)^2}}.                  \tag{5}
```

只在根式为正时使用。第一式来自对 $u^{3/2}a_j$ 求角导数。由半圆表示又有 $|a_j|\le1$。所需的幂界汇列如下，表中数字为 $s^{3/2}$ 乘绝对值的上界。

| 条件 | $\lvert a_j\rvert$ | $\lvert f_j\rvert$ |
|---|---:|---:|
| 全部 | 2.35 | |
| $s\ge10.5$ | 2.16 | 3.30 |
| $h\le0.4$ | 1.95 | $2.62$ 若 $s\ge4$ |

这里 $Mu\ge s$ 对 $s\le3$ 成立，因为 $1-h^{-1}\sin h\le h^2/6$。超出此段用 $u/h>1/1.21$，在小角段用 $u/h>0.973$。为核查最后一列，$W_j/u=-(j-1)D_{j-1}/(j+2)$，另外两组只需加上 $u a_{j-2}/4$，或用

```math
3 f_j=2 W_j/u+r W_{j-1}/u+u a_{j-2}/4 .
```

在 (5) 中分别以 $Mu\ge s(u/h)$ 和 $Mu\ge(s-h/2)(u/h)$ 处理下标 $j-1,j-2$，取 $u<.867$ 或 $u<.4$ 后代入各段下端即可。具体地，第一项的常数分别小于 2.500、2.327，额外的 $u a_{j-2}/4$ 代价小于 .712、.273。第三组中移位的 $W_{j-1}$ 常数小于 2.721、2.552。$s\le3$ 时把半圆上界和 (5) 在 $s=1.55$ 处分开即可。

还有不依赖幂界的联合估计。令 $Z$ 有标准半圆分布于 $[-1,1]$，$L=r+iuZ$。有 $a_j=\mathbb E L^j$ 及

```math
f_j=\mathbb E[B L^{j-2}],\qquad
 B=irZ-u C,\qquad C=Z^2,\quad Z^2-\tfrac14,\quad (2Z^2-\tfrac14)/3
```

依次对应三组。由二、四阶矩 $1/4,1/8$，$\mathbb E|B|^2\le1/4$。对 $B L^{j-2}$ 与 $L^{k-j}$ 用协方差不等式即有

```math
|f_j|^2+|f_k-f_j a_{k-j}|^2\le1/4 .                            \tag{6}
```

## 不选短列

先设 $X\le .8$，故 $h\le .8/3$。对 $s=jh\le X$，利用 Jacobi 导数的归一化正定展开（或对半圆表示求二阶角导），

```math
1-a_j\le j(j+3)(1-r)/4\le s(s+3h)/8\le .2s.
```

第一步也可由 $1-\cos(lh)\le l^2(1-r)$ 对非负 Fourier 系数逐个求和，二阶矩即 $A_j'(1)=j(j+3)/4$。
由 (3) 得 $Q_j>.89s$，故 $a_jQ_j>.73s$。当 $Y\le7$ 时，

```math
|a_k-a_ja_{k-j}|\le ju/2,\qquad |Q_k|\le G(7,43.8)<1.32.
```

前一式在协方差中将 $L^j$ 减去 $r^j$，用 $|L^j-r^j|\le ju|Z|$。当 $Y\ge7$ 时置 $B=Y-X\ge6.2$，由 $a_l-a_{l-1}=W_l-(1-r)a_{l-1}$ 和 $(1-r)/u<.14$ 逐步相减，

```math
|a_k-a_j a_{k-j}|\le [2.62+(.14+.2)1.95]s B^{-3/2}<3.30sB^{-3/2}.
```

乘以 $2.90$ 仍小于 $.63s$。这证明 (1) 中每项为正。

其余情形用下列有限区间引理。令 $P_H=h\sum_{j=1}^H a_j Q_j$。

**区间引理。** 若 $X\ge.8,\ Y\le32,\ k\ge87$，则 (1) 严格正。对 $1\le H\le n/2$，有下列严格下界，端点兼属两段。

| $X$ | [.8,1.5] | [1.5,3] | [3,6] | [6,12] | [12,14] |
|---|---:|---:|---:|---:|---:|
| $P_H$ | .21 | .50 | .50 | .65 | .78 |
| $P_H$ 在 $h\le .4$ | .21 | .50 | .50 | 1.25 | 1.41 |

该引理和后面的两处有理区间比较共用篇末的覆盖证明。表外的尾部不能直接按绝对值相加，故先处理负项。

对 $s\ge12$ 有相位近似

```math
a_j=c_j u^{-3/2}\{\cos(Mh-3\pi/4)+e\},\qquad
 0<c_ju^{-3/2}\le2.16s^{-3/2},\quad |e|<.08 .
```

事实上 $g=(\sin h)^{3/2}A_j(\cos h)$ 满足
$g''+(M^2-3/(4\sin^2 h))g=0$。在 $\pi/2$ 初值中，偶数 $j=2l$ 取 $c_j=|A_{2l}(0)|$，奇数 $j=2l+1$ 取 $c_j=j|A_{2l}(0)|/M$。由 $A_{2l}(0)=(-1)^l\binom{2l}l/(4^l(l+1))$，自由解恰为所列相位。以中心能量
$g'^2+(M^2-3/4)g^2\le8/(\pi M)$ 得振幅界。将势项移到右侧，以正弦核从 $\pi/2$ 积到 $h$，逐次积分得相对振幅误差至多
$\exp(3r/(4Mu))-1<.08$。
而

```math
\sin(s)\cos(Mh-3\pi/4)
 \ge \{\sin(3\pi/4-3h/2)-1\}/2>-.147.
```

由 (3) 中 $|\epsilon_j|<.024$ 得

```math
a_jQ_j\ge -.26\cdot2.16 [s(1-s/T)]^{-3/2}.                         \tag{7}
```

对 $Hh\ge12$ 取 $D=\lceil12/h\rceil$，有 $12\le Dh<14$。括号的负幂在 $s\le T/2$ 递减，故从 $D+1$ 至 $H$ 的损失至多

```math
.26\cdot2.16\int_{Dh}^{T/2}\frac{ds}{[s(1-s/T)]^{3/2}}
 \le .26\cdot2.16\frac{2}{\sqrt{12}}<.325 .
```

这里积分等于 $2(1-2Dh/T)/\sqrt{Dh(1-Dh/T)}$。
结合区间引理，$X\ge6$ 时 $P_H>.455$，若又有 $h\le.4$ 则 $P_H>1.085$。

只余 $Y\ge32$。当 $.8\le X\le6$，$hI-P_H$ 的绝对值不超过

```math
2.90\cdot2.16X\big(1+(1-6/32)^{-3/2}\big)/32^{3/2}<.083X.
```

表中的逐段下界足用。若 $X\ge6$，用

```math
h\sum_{1\le j<k}|a_ja_{k-j}|\le 33Y^{-3/2}.                          \tag{8}
```

将较短一段的角长记为 $s\le Y/2$。较长因子由凸函数割线估为 $2.16Y^{-3/2}(1+3.657s/Y)$。较短因子以 $\min(1,2.35s^{-3/2})$ 估计，其右端矩形和乘 $h$ 至多 $3(2.35)^{2/3}$，乘 $s$ 后改用 $2.35s^{-1/2}$ 得上界 $2(2.35)\sqrt{Y/2}$。两倍相加给 (8)。于是 (7) 和 (8) 导致

```math
P_H-h I\le .26\cdot2.16\,\gamma_k/\sqrt Y+33|Q_k|/Y^{3/2}.
```

用 $\gamma_k\le2.83,\ |Q_k|<2.90$ 得 $<.82$，解决 $h\le.4$。对 $h>.4$，$Y\ge87h>34.8$。考察 $(1-Y/T)^{-3/2}Y^{-a}$ 在 $[87h,T/2]$ 的两个端点即可，因为其对数凸。由 $T\ge545h$，$a=1/2,3/2$ 分别给出

```math
\frac{\gamma_k}{\sqrt Y}\le\frac{1.65}{\sqrt{87h}},\qquad
 \frac{|Q_k|}{Y^{3/2}}\le\frac{1.34}{(87h)^{3/2}}.                    \tag{9}
```

损失于是小于 $.38$，完成 (1)。

## 带短列的三组

先逐项对比 (2) 中的漂移 $d$ 和其余两项的损失。最后一组在 $j=2$ 直接对第一组使用逐项比较，再除以三。若 $h\le.15$，三个漂移均大于 $.96$。当 $Y\le7.7$，由 (6) 与二维 Cauchy 不等式，损失至多 $G(7.7,43.8)/\sqrt2<.95$。若 $.15<h\le.4$，则 $d>.80,\ T>81.75,\ Y>13$。

置 $F(s)=1/2$ 于 $s<4$，否则取 $2.62s^{-3/2}$，又令 $A(s)=\min(1,1.95s^{-3/2})$，$A(0)=1$。对 $h\le.4,\ 0\le s\le Y$，逐项损失至多

```math
G(s,T_0) F(s)+G(Y,T_0)\{F(Y)+F(s)A(Y-s)\}.
```

本式在 $T_0=43.8,\ 7.7\le Y\le32$ 上小于 .9281，在 $T_0=81.75,\ 13\le Y\le32$ 上小于 .660。区间比较取步长 $1/20$，$G$ 用右端点，$F,A$ 用左端点，差 $Y-s$ 用两格之差的下端与零之较大者。$F$ 在 4 处向下跳，4 恰为格点。$h>.4$ 时 $Y>34.8$，故已穷尽 $Y\le32$。

现设 $Y\ge32$。在 $s\le 2Y/3$ 以 $|f_j|\le1/2$ 估算，在 $s>2Y/3$ 以 $|a_{k-j}|\le1$ 估算，则

```math
|f_k-f_j a_{k-j}|
 \le [3.30+\max(2.16\cdot3^{3/2}/2,3.30(3/2)^{3/2})]Y^{-3/2}
 <9.4Y^{-3/2}.
```

乘以 $|Q_k|$ 所得小于 $.151$，在 $h>.4$ 时由 (9) 更小于 $.062$。当 $h\le.4$，早项 $|f_jQ_j|<.60$。在 $s\le4$ 用 $G(4,43.8)/2$，否则用
$2.62(1+.024)[s(1-s/T)]^{-3/2}$，故 $d>.80$ 足够。

最后对 $h>.4$，有早项的平均下界

```math
\sum_{j=j_0}^H(d+f_jQ_j)>.08(H+1-j_0),                      \tag{10}
```

其中最后一组在 $j=2$ 仍按第一组的三分之一处理。对 $X\le24$ 用下节的区间证明。对 $s>24$ 每个新增项本身至少为 $.1875-3.30\cdot2.90/24^{3/2}>.08$。所以 (10) 的余量超过晚项损失，(2) 得证。

## 区间覆盖与旧计算的审计

[第十一期原检查器](check_forward_triangle.py)与[当时输出的数学部分](forward-receipt.txt)对应，输出摘自 2026-12-12 UTC 的历史运行记录，第一行给出脚本 SHA-256。本次只核对脚本、旧输出和数值余量，没有重跑整批计算。[独立复算程序](verify_forward.py)用不同的中点值生成法，并修正下述端点取整。证明采用原输出。

旧程序区间端点的单位是 $1/W=10^{-9}$。二元乘法取四个端点积的最小、最大值再向外取整。反向量先按 (3) 扩张正弦区间，再乘以 $[1,\min(2^{3/2},(1-t/T_0)^{-3/2})]$，$t\ge T_0/2$ 时用 $2^{3/2}$。均用整数平方根加一取上界，有理误差向上取整。只须包住满足 $jh\le T/2$ 的点，过界处即使仍参与取极值也不会漏掉真点。

**小角。** 对 $0<h\le.04$，把 $h\sum_{j=1}^H$ 严格写成 $[0,X]$ 上的积分，令 $j=\lceil t/h\rceil$，零点的取值无关紧要。取 $\delta=.02$，将 $t,Y$ 分别放入左端为 $i\delta,b\delta$ 的格子。总有 $i\le b$。被积函数内的三项 $a_j,a_k,a_{k-j}$ 以 $g(v)=2J_1(v)/v$ 逼近，三个自变量分别在

```math
i\delta+[0,.12],\qquad b\delta+[0,.08],\qquad
 (b-i)\delta+[-.02,.08].
```

下端截到零。最后一个范围用到 $0\le jh-t\le h$，即 $(k-j+1.5)h=Y-t+1.5h-(jh-t)$。
由 [Mehler 密度界](https://github.com/F1Justin/MathLab/blob/ca827f257368c80c404b1eeae616ad51a79a193f/research/phase-ten/schubert/finite-fourier-triangle.md#removing-the-finite-jacobi-measure)，与 $g((l+1.5)h)$ 的误差至多 $7h^2/24+.055h^4<.0006$。半圆二阶矩给 $\sup|g''|\le1/4$，所以在格中点用一次 Taylor 外加半径平方的 $1/8$ 充分。正弦则用 $jh\in i\delta+[0,.06]$ 及 $kh\in b\delta+[0,.02]$。
最后一个 $t$ 格只按实际长度积分。对该格内**先把两项下界相加**，再取整格与零长度两个端点中的较小者，覆盖每个可能终点。程序中 step 是除去正因子 $\delta$ 后的值，prefix 已经乘回 $\delta$。

中点 $v=m/100\le33$ 用级数
$\sum_{l\ge0}(-v^2/4)^l/[l!(l+1)!]$，导数逐项乘 $2l/v$，在零处直接给值。保留到 $l=100$，下一项与后一项的比值按衰减方向小于 .027，连同导数尾项小于 $10^{-50}$。定点递推每步舍入误差小于 $10^{-58}$，从任一步传播到后续各项的绝对和放大率至多 $e^{33}$，因为后移的分母比初始分母大。导数放大至多再乘 $20000$。故转换到 $1/W$ 单位时预留十单位绰绰有余。

**其余角。** 在 $.04,.12,.25,.40,.60,.80,1.048$ 间连续划格，格宽至多左端点的 $1/220$。对 $[a,b]$ 取 $T_0=\max(43.8,545a)$。当 $h\ge.4$ 不需要对 (1) 取极小，因为 $k\ge87$ 强制 $Y>32$。其余格枚举每个可能的 $k$ 和 $j<k$，对符合 $jb\ge.8$ 的每个终点积累 (1)。前缀下界在无长度因子的和已为正时乘最小格角 $a$。以 $X$ 的可能区间与表中闭区间相交为测试条件。对 (10) 则取到 $\lfloor24/a\rfloor$。

取格中点的 $1/W$ 下取整，角半径用至右端点的距离。转动向量

```math
(a_j,D_j)=\operatorname{Rot}(h)(a_{j-1},(j-1)D_{j-1}/(j+2))
```

从 $(1,0)$ 开始，纯转动同时给正弦。旧程序用 $10^{32}$ 定点数和正余弦至 42、43 次的多项式。在 $[0,1.048]$ 每次转动的舍入及级数误差小于 $10^{-28}$，精确转动与压缩的范数不超过一，至多 1607 次的累计误差小于 $10^{-24}$。由 Gegenbauer 生成函数的两个共轭因子，$a_j$ 的 Fourier 权重非负、总和一、频率不超过 $j$。所以角二阶导绝对值至多 $j^2$，一阶导为 $-jD_j$。令 $z$ 为 $j$ 倍角半径，$a_j$ 外扩 $z|D_j|+z^2/2+2/W$，正弦外扩 $z+2/W$，包含转为整数时的误差。

**旧代码的一处修正。** 仅在 (10) 的 marked 函数中，旧式 `-y[0]//4` 把 $v=-u^2/4$ 的上端向下取整。将这个端点在原整数尺度上加一即为合法包围。相应 $b$ 的上端最多增加五单位。两个漂移下界只用下端（此处 $r,b>0$），不受影响。乘 $a_{j-2}\in[-1,1]$ 后两端最多各移动五单位，第三组还要除以三向外取整，故各组 $uf_j$ 的端点最多移动两单位。计算 (10) 时 $s\le24(1+1/220)$，$T_0\ge218$，程序所用 $|Q_j|<2.90$，$u$ 的下端大于 .38。经过乘法、除法取整后，逐项下界损失至多 $\lceil6/.38\rceil+1<20$ 单位，平均值亦然。旧输出所有 marked 的最小整数为 $101921564$，减去 20 仍大于 $80000000$。其余计算不调用此函数的输出。

七个角段的五列前缀下界最小整数依次为 $221880584,506919079,504512899,658976894,788666960$，小角范围最后两列为 $1259718616,1421809149$。四段 step 的最小整数为 $1307134477>0$。两次中频损失的上界整数为 $927984530,659132407$。这些数值与上述取整余量一起完成所需有限比较。
