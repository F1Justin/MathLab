# 倒数第二行选列达到半数时的全秩交错

**定理。** 设 \(N=n-2\)。指定 \(m\) 个高度为 \(n-2\) 的列，其中 \(\lceil N/2\rceil\le m\le N\) 且 \(m\ge1\)。每个秩 \(n\) 上，该指定列集的 gamma 贡献除以 \(y\) 后严格交错空板 gamma。

因此对于高 \(n-2\) 与 \(n-1\) 的混合宽棋盘，可给各选列集任意有限非负权，空集权一。若纯 \(n-2\) 高非空选列集的非零权只在 \(m\le10\) 或 \(m\ge\lceil(n-2)/2\rceil\) 出现，则 \(Z\) 多项式有 \(n\) 个简单负根。特别地，\(n\le24\) 时，两种高度的列在这一加权结论中均无数量限制。[至多十列](penultimate-nine-ten-node-signs.md) · [满高定理](full-height-gamma-interlacing.md)

## 真节点上的精确层和

写 \(p=N-m,\ \tau=p/N\)，在 \(A_{N+2}\) 的正节点 \(x\) 处取 \(X=x^2\)。沿用[正时刻展开](penultimate-near-maximal-selection.md#按正时刻数展开)，把剥离多项式 \(S_{n,m}\) 乘以 \(x^N/[\binom Nm\,xA_{N+1}(x)]\)。记其第 \(j\) 项为 \(J_j\)，设
\[
 B_q=\frac{x^q A_{N-q}(x)}{xA_{N+1}(x)},\qquad
 R_q=\frac{(N+2)(N+3)}{(N-q+1)(N-q+2)},\qquad
 \omega_j^M=\frac{p^{\underline j}}{M^{\underline j}} .
\]
从 \(Q_{0,M}=0\) 出发，第 \(i\) 步在 \(q\) 处向 \(q+1\) 移动的概率为 \((M-q)/[2(M-i)]\)，其余概率留在 \(q\)。这里 \(M=N,N-1\)，且 \(j\le p\le N/2\)，因此全部转移系数非负。精确层和为
\[
 J_j=(j+1)\left[
        \omega_j^N\,\mathbb E B_{Q_{j,N}}+
        (1-\tau)\omega_j^{N-1}\,\mathbb E B_{Q_{j,N-1}+1}
             \right].
\tag{1}
\]
[Jacobi 节点的反向能量界](penultimate-near-maximal-selection.md#jacobi-节点上的系数和负部)给出 \(B_0>0\) 及 \((B_q)_-\le qR_q\) 对 \(q\ge1\) 成立。直接对转移求期望，两套 \(Q_{j,M}\) 的均值都至多 \(j(N-1)/[2(N-j)]\)。

## 九层前缀

对 \(N\ge14\)，前九项满足
\[
                                  \sum_{j=0}^8 J_j>3/4.
\tag{2}
\]
前缀用 (1) 的代数延伸，整数 \(j>p\) 的项由下降阶乘权置零。为验证 (2)，以下只用两个实参数 \(X\in[0,1]\)、\(t=2p/N\in[0,1]\)。

由 Jacobi 递推，
\[
 B_0=\frac{2N+5}{N+1},\qquad
 B_1=\frac{(2N+3)X B_0-(N+3)}{N},\qquad
 B_{q+1}=\frac{X[(2N-2q+3)B_q-(N-q+3)B_{q-1}]}{N-q}.
\]
两套概率的分子 \(\Pi_{i,q}^{M}=2^i M^{\underline i}\Pr(Q_{i,M}=q)\) 满足
\[
         \Pi_{i+1,q}^{M}
          =(M+q-2i)\Pi_{i,q}^{M}
             +(M-q+1)\Pi_{i,q-1}^{M},\qquad \Pi_{0,0}^{M}=1.
\]
越界项为零。把 (1) 中的 \(p\) 换成 \(Nt/2\)，再把 \(\sum_{j=0}^8 J_j-3/4\) 乘以正分母
\[
                          2^{17}\left(\prod_{i=-1}^{8}(N-i)\right)
                                    \left(\prod_{i=0}^{8}(N-i)\right)^2 .
\]
由上述两条递推即可生成得到的多项式，三变量 \(N-14,X,t\) 的次数分别为 \(28,9,9\)。在 \(X,t\) 两维都转入 Bernstein 基，在 \(N-14\) 保留幂基。所得 2900 个展开系数全严格正，最小值为 \(32768\)。因而在整个 \(N\ge14,\ (X,t)\in[0,1]^2\) 区域上 (2) 成立。此处只需一张与秩、选列规模无关的有限系数表。[整数证书](check_penultimate_half_selection.py)

## 下降阶乘压住其余层

只考虑 \(j\ge9\) 且 \(j\le p\)。对
\[
                 f_i=\frac{(p-i)(N-i+1)}{(N-i-1)^2},
                 \qquad 0\le i<j ,
\]
有 \(R_{j+1}\omega_j^{N-1}=R_1\prod_{i<j}f_i\)。第零因子给 \(R_1 f_0=\tau(N+2)(N+3)/(N-1)^2\)。因为 \(p\le N/2\)，第一、二因子相对于 \(\tau\) 分别至多 \(N/(N-2)\)、\((N-2)/(N-3)\)。对 \(i\ge3\)，记 \(d=N-i-1\)，则
\[
                      \frac{f_i}{\tau}
                         \le \frac{(d+1-i)(d+2)}{d^2}
                         \le 1-\frac{i-3}{d}.
\tag{3}
\]
第一个不等式在 \(p=N/2\) 取得，第二个由展开分子得到。于是
\[
       R_{j+1}\omega_j^{N-1}\le C_N\tau^j,\qquad
                  C_N=\frac{(N+2)(N+3)N}{(N-1)^2(N-3)}.
\tag{4}
\]
同一个界也能吸收均值估计的额外因子 \((N-1)/(N-j)\)。取末下标 \(i=j-1\) 与 \(d=N-j\)。在最后两个因子中，(3) 给折减量 \(a=(i-3)/d\)、\(b=(i-4)/(d+1)\)。因为 \(i\ge8,\ d\ge3\)，有
\[
                    a+b\ge i/d,\qquad
              (1-a)(1-b)\le\frac{1}{1+a+b}\le\frac{d}{d+i}.
\]
所以把 (4) 左侧乘以 \((N-1)/(N-j)=(d+i)/d\) 仍有同一上界。

由 \((B_q)_-\le qR_q\)、\(R_q\) 随 \(q\) 增大和 \(\omega_j^N\le\omega_j^{N-1}\)，(1) 的尾负部因此满足
\[
 \sum_{j\ge9}(J_j)_-
   \le C_N\sum_{j\ge9}(j+1)\tau^j
                     \left[(1-\tau)+(2-\tau)j/2\right]
   \le C_N\,\frac{179}{512}
   \le \frac{21301}{29744}<\frac34 .
\tag{5}
\]
第二步把 \(\tau\) 放大到 \(1/2\)，因为每项在给定区间内单调。最后一步用 \(C_N\) 随 \(N\) 递减及 \(N\ge14\)。式 (2) 吸收 (5)，得到所有实际空板节点上的严格向外符号。

## 全秩与整板结论

对 \(N<14\)，若 \(m>10\)，则 \(m\ge3N/4\)，已由[全秩近满定理](penultimate-near-maximal-selection.md)覆盖。其余选列规模由已有至多十列的结果覆盖。剥离项的次数恰少一阶，连续空板节点的严格交替符号给每个开隙恰一根。非负选列混合保留向外符号。加回 \(y\) 及空板后，最右空板根至零之间多一根，转回 \(Z\) 变量即得定理。∎

~~~sh
python3 -B check_penultimate_half_selection.py
~~~
