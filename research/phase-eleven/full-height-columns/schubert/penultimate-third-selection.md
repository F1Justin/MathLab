# 倒数第二行选列达到三分之一时的全秩交错

**定理。** 设 \(N=n-2\)。固定 \(m\) 个高度为 \(n-2\) 的列，其中 \(1\le m\le N\) 且 \(m\ge\lceil N/3\rceil\)。该指定列集的 gamma 贡献除以 \(y\) 后在所有秩上严格交错空板 gamma。

在任意多个 \(n-2\) 高列与满高列的混合棋盘中，可给各选列集任意有限非负权，空集权一。若纯 \(n-2\) 高选列集的非零权仅出现在 \(m\le10\) 或 \(m\ge\lceil N/3\rceil\)，则整个 \(Z\) 多项式的根全是简单负根。特别是 \(n\le35\) 时，两种高度的列数均不限。[至多十列](penultimate-nine-ten-node-signs.md) · [半数选列](penultimate-half-selection.md) · [满高列](full-height-gamma-interlacing.md)

## 带符号层的归一

在空板正 Jacobi 节点 \(x\) 处，取 \(X=x^2,\ p=N-m,\ \tau=p/N\)。沿用[精确正时刻层](penultimate-near-maximal-selection.md#按正时刻数展开)。记
\[
 B_q=\frac{x^q A_{N-q}(x)}{xA_{N+1}(x)},\qquad
 R_q=\frac{(N+2)(N+3)}{(N-q+1)(N-q+2)},\qquad
 \omega_j^M=\frac{p^{\underline j}}{M^{\underline j}} .
\]
令 \(\mathbf v_{j,M}=(v_{j,M}(q))_q\) 从 \(\mathbf v_{0,M}=(1)\) 出发，每步在位置 \(q\) 分出 \((M-q)/[2(M-i)]\) 到 \(q+1\)，其余质量留在 \(q\)。取 \(M=N,N-1\)。此处保留带符号的线性转移，因而 \(j>N/2\) 时也可继续使用。精确层为
\[
 J_j=(j+1)\left[
       \omega_j^N\sum_q v_{j,N}(q) B_q
       +(1-\tau)\omega_j^{N-1}\sum_q v_{j,N-1}(q) B_{q+1}
             \right],\qquad 0\le j\le p .
\tag{1}
\]
它们的总和是 \(x^N S_{n,m}/[\binom Nm\,xA_{N+1}(x)]\)，其中 \(S_{n,m}\) 是剥离贡献。选择比例在两秩间的因子 \(1-\tau\) 由相邻二项式之比得到。

反向 Gegenbauer 能量给 \(|B_q|\le(q+2)R_q\)。确实，把未归一的反向坐标写成 \(w_j=C_{N+1-j}(x)/C_{N+1}(x)\)，则每一步有 \(|w_{j+1}-xw_j|\le1\) 且 \(|w_0|=1\)，故 \(|w_{q+1}|\le q+2\)。对 \(q\ge1\)，\(B_q=x^{q-1}R_q w_{q+1}\)。\(q=0\) 的直接公式也满足界。[反向能量推导](penultimate-near-maximal-selection.md#jacobi-节点上的系数和负部)

## 前二十二层的统一符号

对 \(N\ge23\)，前缀满足
\[
                               \sum_{j=0}^{21} J_j>3/4 .
\tag{2}
\]
如同[半数选列的证书](penultimate-half-selection.md#九层前缀)，使用 \(B_q\) 的反向递推及 \(2^jM^{\underline j}\mathbf v_{j,M}\) 的整数递推。将 \(p\) 换成 \(2Nt/3\)，其中 \(0\le t\le1\)。乘去共同分母
\[
                         2^{21}3^{22}
                            \left(\prod_{i=-1}^{21}(N-i)\right)
                            \left(\prod_{i=0}^{21}(N-i)\right)^2
\]
后，\(\sum_{j=0}^{21}J_j-3/4\) 是 \(N-23,X,t\) 中次数分别为 \(67,22,22\) 的多项式。由于整数 \(j>p\) 的下降阶乘因子为零，前缀也适用于 \(p<21\)。

对 \(X,t\) 用 Bernstein 基，在 \(N-23\) 保留幂基。把 \((X,t)\) 的单位方形划为三个矩形
\[
  [0,1/2]\times[0,1/2],\qquad
  [1/2,1]\times[0,1/2],\qquad
  [0,1]\times[1/2,1].
\]
利用 Bernstein 中点递推作精确有理细分。三个矩形内的 \(107916\) 个系数全部严格正，给出 (2)。这个证书是固定的一张多项式系数表。[精确系数证书](check_penultimate_third_selection.py)

## 符号变化以后仍有几何控制

单步转移的列绝对和至多
\[
                      a_i=\max\left(1,\frac{i}{N-i-1}\right).
\]
确实，前进权重为 \(s=(M-q)/[2(M-i)]\ge0\)。若 \(s\le1\)，两项绝对和为一。否则为 \(2s-1=(i-q)/(M-i)\le i/(N-i-1)\)。因此 \(\|\mathbf v_{j,M}\|_1\le\prod_{i<j}a_i\)。记
\[
                    f_i=\frac{(p-i)(N-i+1)}{(N-i-1)^2},
                                  \qquad d_i=N-i-1 .
\]
有 \(R_{j+1}\omega_j^{N-1}=R_1\prod_{i<j}f_i\)。当 \(p\le2N/3\)，
\[
              f_i/\tau\le \frac{(d_i+1-i/2)(d_i+2)}{d_i^2}.
\tag{3}
\]
若 \(i\ge6\) 且 \(a_i=1\)，该右侧至多一。若 \(a_i>1\)，取 \(v=i/d_i\)。将 (3) 乘以 \(a_i\) 得 \((1+2/d_i)v(1+1/d_i-v/2)\)，至多
\[
                  \frac12(1+2/d_i)(1+1/d_i)^2\le49/54<1 .
\]
末步用 \(d_i\ge N/3\ge6\)，来自 \(i\le p-1\)。这给全部 \(i\ge6\) 的 \(a_i f_i\le\tau\)，也适用于转移开始带负系数后的层。

在 \(i=0,\ldots,5\)，\(a_i=1\)。第零项为 \(R_1 f_0=\tau(N+2)(N+3)/(N-1)^2\)。对 \(1\le i\le5\)，(3) 的右侧是 \(1+(3-i/2)/d_i+(2-i)/d_i^2\)，随 \(N\ge23\) 递减。于是对 \(j\ge22\) 有
\[
 R_{j+1}\omega_j^{N-1}\prod_{i<j}a_i\le C_{23}\tau^j,\qquad
 C_N=\frac{(N+2)(N+3)}{(N-1)^2}
           \prod_{i=1}^5\frac{(2N-3i)(N-i+1)}{2(N-i-1)^2}.
\tag{4}
\]
由 \(R_q\) 随 \(q\) 增大、\(\omega_j^N\le\omega_j^{N-1}\)，结合 (1) 和 (4) 得
\[
 \sum_{j\ge22}|J_j|
    \le C_{23}\sum_{j\ge22}(j+1)\tau^j
                         \left[(j+2)+(1-\tau)(j+3)\right]
    <27/40 .
\tag{5}
\]
级数每项在 \(0\le\tau\le2/3\) 上单调。取 \(\tau=2/3\) 后，用几何级数及两次导数计算得到最后的严格有理界。式 (2) 因此吸收整尾，在所有真实节点上给严格向外符号。[尾界复算](check_penultimate_third_selection.py)

## 低秩与整板

对 \(N\le22\)，任意 \(m\) 或不超过十，或满足 \(m\ge N/2\)，已有定理覆盖。指定列剥离贡献的次数恰少一。空板连续节点处的严格交替符号在每个开隙给一根，完成交错。非负混合保留这些节点符号。加回 \(y\) 和空板后，最右空板根至零之间再有一根，换回 \(Z\) 变量即得所述简单负根。∎

~~~sh
python3 -B check_penultimate_third_selection.py
~~~
