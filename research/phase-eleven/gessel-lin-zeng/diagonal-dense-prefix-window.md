# 双步递推的大参数二次界

沿用[显式正参数区间](diagonal-explicit-parameter-windows.md)的 \(F_j,G_j\)。记 \(\varphi=(1+\sqrt5)/2\)。

**定理。** 给定 \(d\ge1\)，若
\[
                       \boxed{\quad z\ge2\varphi^2(d+1)^2,\quad}
\tag{1}
\]
则每个 \(1\le j\le2d+1\) 的 \(F_j(q,z)\) 对 \(q\) 全实根，非零根简单。每个奇数步都满足[双步归约的正留数条件](diagonal-two-step-reduction.md#奇数步的有理函数)。

此前使用对所有 \(z>0\) 统一的负根下界，得到的大参数门槛为 \(\Theta(d^2\log^2d)\)。负根的[最小相对模](diagonal-sharp-pole-scales.md)确实能达到 \(1/(d^2\log^2d)\) 的量级。这里利用大参数下的路径权重直接排除固定区间内的负根，得到 (1)。与[小参数端](diagonal-sparse-prefix-window.md)合用时，两条新界之间的正参数区间仍待证明。

## 末尾一对单格砖

置 \(N=2d,\ g=G_{N-1}'\)。先不假设交错，证明
\[
             z\ge2\varphi^2(d+1)^2,\quad 0<u\le\varphi^2
                          \quad\Longrightarrow\quad g(-u,z)\ne0 .
\tag{2}
\]
对 \(B\subseteq[N-1]\) 与无相邻元素的 \(S\subseteq[N-1]\) 记
\[
  W(B,S)=\prod_{j=1}^N\bigl(j+|B\cap[j-1]|-|S\cap[j-1]|\bigr),
 \qquad Z_S=\sum_B u^{|B|}W(B,S).
\]
用 \(S\) 表示长度 \(2d\) 的铺砖，\(S\) 中每个位置是一块双格砖的起点，余下各格用单格砖填满。令
\(C_i=\sum_{|S|=d-i}Z_S\)。由[二元路径公式](diagonal-explicit-parameter-windows.md#两侧极点距原点的下界)，\(g(-u,z)=0\) 等价于
\[
                          \sum_{i=0}^d(-u/z)^i C_i=0 .
\tag{3}
\]

给定 \(C_{i+1}\) 的一个铺法 \(S\)，将最后两块单格砖及其间、其后的双格砖所覆盖的尾段全部用双格砖重铺，得 \(C_i\) 的一个铺法 \(S'\)。末两块单格砖的位置分别为 \(2p-1,2r-2\)，其中 \(1\le p<r\le d+1\)，因为之前已有偶数块单格砖。固定 \(S'\) 后，\(p,r\) 唯一决定原铺法，部分数对可能不可用。

令 \(D_j=\lceil j/2\rceil+|B\cap[j-1]|\)。在 \(S'\) 的第 \(j\) 个因子中，\(j-|S'\cap[j-1]|\) 是覆盖该格的砖的序号，故此因子至少是 \(D_j\)。由 \(S'\) 改回 \(S\)，序号增加一的位置恰为 \(2s\) 且 \(s\ge p\)，以及 \(2s-1\) 且 \(s\ge r\)。事实上，若格子 \(j\) 之前有 \(a\) 块单格砖，序号就是 \(\lceil(j+a)/2\rceil\)。因此
\[
  \log\frac{W(B,S)}{W(B,S')}
         \le\sum_{s=p}^{d}\log(1+1/D_{2s})
               +\sum_{s=r}^{d}\log(1+1/D_{2s-1}).
\tag{4}
\]
按 \(u^{|B|}W(B,S)/Z_S\) 随机取 \(B\)，记期望为 \(\mathbb E_S\)。对数的凹性给出
\[
        \log\frac{Z_S}{Z_{S'}}
         =-\log\mathbb E_S\frac{W(B,S')}{W(B,S)}
         \le\mathbb E_S\log\frac{W(B,S)}{W(B,S')}.
\tag{5}
\]

## 前缀中选中位置的数目

给定位置 \(k\) 以外各位置的选择，选中 \(k\) 与不选中 \(k\) 的条件概率之比至少为
\[
             u\prod_{j=k+1}^N\left(1+\frac1{2j-1}\right)
                    \ge u\sqrt{\frac{N+1}{k+1}} .
\tag{6}
\]
第一步用到未选 \(k\) 时第 \(j\) 个因子至多为 \(2j-1\)。第二步逐项用 \((2j/(2j-1))^2\ge(j+1)/j\)。

取 \(J=\lfloor d\min(1,u^2)\rfloor\)。当 \(s\le J\) 时，对于 \(j=2s-1,2s\) 中任一个，每个 \(k<j\) 由 (6) 得到的条件概率至少为 \(1/2\)。若 \(u\ge2\)，该下界可改为 \(2/3\)。因此 \(D_j\) 在随机序下不小于 \(s+X\)，其中
\[
 X\sim{\rm Bin}(2s-2,\tau),\qquad
 \tau=\begin{cases}1/2,&0<u<2,\\2/3,&u\ge2.\end{cases}
\]
确实，逐位置生成 \(B\)，只给定之前各位置时，条件概率仍有同一下界。共用独立均匀随机数即可耦合每一步。

对这两种 \(\tau\)，分别取
\[
       \alpha=\begin{cases}11/20,&\tau=1/2,\\1/2,&\tau=2/3.\end{cases}
\]
我们有
\[
       \mathbb E\frac1{s+X}\le\frac{\alpha}{s-\alpha}.
\tag{7}
\]
令 \(m=s+\mathbb E X\)。将 \(1/(s+X)\) 作一次展开，余项为 \((X-\mathbb E X)^2/(m^2(s+X))\)，故期望至多为 \(1/m+\operatorname{Var}(X)/(s m^2)\)。当 \(\tau=1/2\) 时 \(m=2s-1,\ \operatorname{Var}(X)=(s-1)/2\)，代入 (7) 清分母只需
\(8(s-1)^3+7s-3\ge0\)。当 \(\tau=2/3\) 时 \(m=(7s-4)/3,\ \operatorname{Var}(X)=4(s-1)/9\)，在 \(s=1\) 时取等，\(s\ge2\) 时只需 \(7s^2-12s+4\ge0\)。

因此对 \(j=2s-1,2s\)，由对数的凹性，
\[
 \mathbb E_S\log(1+1/D_j)\le L_s,\qquad
 L_s=\begin{cases}
          \log(s/(s-\alpha)),&s\le J,\\
          \log((s+1)/s),&s>J.
       \end{cases}
\tag{8}
\]
后一种情况只用 \(D_j\ge s\)。

## 相邻权重比

令 \(V_p=\exp(\sum_{s=p}^d L_s)\)，\(V_{d+1}=1\)。由 (4)、(5)、(8)，\(Z_S/Z_{S'}\le V_p V_r\)。对给定的 \(S'\) 逐一加回可能的末两块单格砖，得到
\[
           \frac{C_{i+1}}{C_i}
                  \le\sum_{1\le p<r\le d+1}V_p V_r
                  <\frac12\left(\sum_{p=1}^{d+1}V_p\right)^2 .
\tag{9}
\]

记 \(K=1/(1-\alpha)\)。在 \(s\le J\) 时 \(s(V_s-V_{s+1})=\alpha V_s\)，求和即有 \(\sum_{s=1}^J V_s=KJ V_{J+1}\)。而 \(s>J\) 时 \(V_s=(d+1)/s\)，故
\[
 \frac{\sum_p V_p}{d+1}
      =\frac{KJ}{J+1}+\sum_{s=J+1}^{d+1}\frac1s
      \le K+2\log^+(1/u),
\tag{10}
\]
其中 \(\log^+ t=\max(0,\log t)\)。若 \(J=d\)，原式直接成立。若 \(J<d\)，将尾和上估为 \(1/(J+1)+\log((d+1)/(J+1))\)，再用 \(J+1>d\min(1,u^2)\) 和 \(\log(1+1/d)\le1/d\le(K-1)/(J+1)\) 即得。

当 \(0<u\le1\) 时 \(K=20/9\)，\(\sqrt u(K+2\log(1/u))\) 的最大值为 \(4e^{K/4-1}<2\varphi\)。当 \(1\le u<2\) 时，\(\sqrt uK\le20\sqrt2/9<2\varphi\)。当 \(2\le u\le\varphi^2\) 时，\(K=2\)，仍有 \(\sqrt uK\le2\varphi\)。所以由 (9)、(10)，
\[
                         u C_{i+1}/C_i < 2\varphi^2(d+1)^2 .
\]
在 (1) 下，(3) 为各项绝对值严格递减的交错和，严格正。这证明了 (2)。

## 双步归纳

设当前奇数步 \(n=2d-1\) 满足正留数条件。在[异号极点判据 (7)](diagonal-explicit-parameter-windows.md#归约所需的节点)中，每个正节点 \(q\) 都小于一。由 (2)，任一负极点 \(r\) 满足 \(|r|>\varphi^2\)，所以 \(|r|/q>\varphi^2\)，逐项满足所需正号。

对负节点沿用[前文 (10)、(12)](diagonal-explicit-parameter-windows.md#从节点到全部较早时间)。由于 \(h_d=\sum_{j=1}^d 1/j\le(d+1)/2\)，有
\[
         2(2+\sqrt6)(d+1)h_d
           \le(2+\sqrt6)(d+1)^2<2\varphi^2(d+1)^2.
\]
故 (1) 也覆盖负节点所需的整个大参数端。起点 \(n=1\) 对每个 \(z>0\) 成立，式 (1) 的门槛随 \(d\) 增大而增加，故同一 \(z\) 下可依次推到 \(2d+1\)。∎
