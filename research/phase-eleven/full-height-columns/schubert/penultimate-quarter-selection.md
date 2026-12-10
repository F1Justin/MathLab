# 倒数第二行选列达到四分之一时的全秩交错

**定理。** 设 \(N=n-2\)。固定 \(m\) 个高度为 \(n-2\) 的列，其中 \(m\ge1\) 且 \(\lceil N/4\rceil\le m\le N\)。该指定列集的 gamma 贡献除以 \(y\) 后，在所有秩上严格交错空板 gamma。

对高度 \(n-2,n-1\) 的混合棋盘，各选列集可有任意有限非负权，空集权一。只要纯 \(n-2\) 高非空选列集的非零权出现在 \(m\le10\) 或 \(m\ge\lceil N/4\rceil\)，整个 \(Z\) 多项式就有 \(n\) 个简单负根。因此 \(n\le46\) 时，两种高度的列可任意混排且列数无上界。[至多十列](penultimate-nine-ten-node-signs.md) · [三分之一选列](penultimate-third-selection.md) · [满高列](full-height-gamma-interlacing.md)

## 三十三层的前缀

沿用[带符号层展开](penultimate-third-selection.md#带符号层的归一)，记 \(p=N-m,\ \tau=p/N\)，在真实 Jacobi 节点 \(x\) 写 \(X=x^2\)。层 \(J_j\) 的和给指定选列在节点处归一后的符号。反向能量界为 \(|B_q|\le(q+2)R_q\)，单步带符号转移的列绝对和至多 \(a_i=\max(1,i/(N-i-1))\)。

对 \(N\ge34\)，将精确层中的 \(p\) 换成 \(3Nt/4\)，其中 \(0\le t\le1\)。取前 \(33\) 层，生成
\[
 \left(\sum_{j=0}^{32}J_j-\frac34\right)
 2^{32}4^{33}
 \left(\prod_{i=-1}^{32}(N-i)\right)
 \left(\prod_{i=0}^{32}(N-i)\right)^2 .
\tag{1}
\]
所有分母已经约掉，变量 \(N-34,X,t\) 的次数分别为 \(100,33,33\)。整数 \(j>p\) 的项本身为零。

对 \(X,t\) 用 Bernstein 基，在 \(N-34\) 保留幂基。证书将方形划成四个矩形
\[
\begin{gathered}
 [0,1]\times[1/2,1],\qquad [0,1/2]\times[0,1/2],\\
 [1/2,1]\times[0,1/4],\qquad [1/2,1]\times[1/4,1/2].
\end{gathered}
\]
用 Bernstein 中点递推作精确细分，\(467024\) 个系数全部严格正。因此前缀严格大于 \(3/4\)。[统一系数证书](check_penultimate_quarter_selection.py)

## 高层的两次额外折减

设 \(33\le j\le p\)。此时 \(N\ge44\)，因为 \(p\le3N/4\)。写 \(d_i=N-i-1\) 和
\[
 f_i=\frac{(p-i)(N-i+1)}{(N-i-1)^2},\qquad
 g_i(N)=\frac{(3N-4i)(N-i+1)}{3(N-i-1)^2}
                    \max\!\left(1,\frac{i}{N-i-1}\right).
\]
将 \(p\) 增至 \(3N/4\) 给 \(a_i f_i/\tau\le g_i(N)\)。当 \(i\ge9\) 且 \(a_i=1\)，此界至多一，因为分母减去分子为
\[
                       (i/3-3)d_i+2i/3-2\ge0
\]
这里已经将分母写成 \(d_i^2\)。若 \(a_i>1\)，取 \(v=i/d_i\)。此时
\[
              g_i(N)=(1+2/d_i)v(1+1/d_i-v/3).
\]
当 \(d_i\ge14\)，该式至多 \(\tfrac34(1+2/d_i)(1+1/d_i)^2<1\)。当 \(11\le d_i\le13\)，有 \(v\ge30/13\)。二次式在此范围递减，所以
\[
 g_i(N)\le \frac{13}{11}\frac{30}{13}
                  \left(\frac{12}{11}-\frac{10}{13}\right)<1.
\]
这里 \(d_i\ge11\) 源自 \(i\le p-1,\ N\ge44\)。

把前九个因子的界相乘，设
\[
  C_N=\frac{(N+2)(N+3)}{(N-1)^2}
                  \prod_{i=1}^{8}\frac{(3N-4i)(N-i+1)}{3(N-i-1)^2}.
\]
对 \(N\ge44\)，它随 \(N\) 递减。对 \(1\le i\le8\) 的因子，用
\(1+(3-i/3)/d_i+(2-2i/3)/d_i^2\) 便可逐项验出。保留 \(i=31,32\) 的额外折减可得
\[
 R_{j+1}\omega_j^{N-1}\prod_{i<j}a_i
            \le C_N\,g_{31}(N)g_{32}(N)\,\tau^j
            <\frac54\,\tau^j .
\tag{2}
\]
最后一个比较只需检验 \(44\le N\le64\) 的有理常数。对 \(65\le N\le87\)，\(g_{31},g_{32}\) 均随 \(N\) 增大，使用 \(C_{65}g_{31}(87)g_{32}(87)<5/4\)。对 \(N\ge88\)，直接有 \(C_N\le C_{88}<5/4\)。[有理比较复算](check_penultimate_quarter_selection.py)

由 (2)、转移的总变差界、\(|B_q|\le(q+2)R_q\) 和 \(R_q\) 的单调性，
\[
 \sum_{j\ge33}|J_j|\le
      \frac54\sum_{j\ge33}(j+1)\tau^j[(j+2)+(1-\tau)(j+3)]
       \le\frac{198097123289206062105}{295147905179352825856}
       <\frac{27}{40}.
\]
第二步在 \(\tau=3/4\) 求几何级数和。式 (1) 的正前缀吸收整尾，对所有真实节点得到严格向外符号。

## 全秩交错

对 \(N\le33\)，任意 \(m\) 或至多十，或满足 \(m\ge\lceil N/3\rceil\)，已有结果覆盖。因剥离项次数恰少一，空板连续节点的交替符号在每个开隙给一根。非负混合继承符号。加回空板和因子 \(y\) 后，最右空板根至零之间也有一根。由 \(y=t/(1+t)^2\) 换回 \(Z\)，得到全部 \(n\) 个简单负根。∎

~~~sh
python3 -B check_penultimate_quarter_selection.py
~~~
