# 稀疏前缀扩大双步递推的小参数区间

取[显式正参数区间](diagonal-explicit-parameter-windows.md)的 \(F_j,G_j\) 与
\(\lambda=2(\sqrt{1+\varphi^{-2}}-1)\)，其中 \(\varphi=(1+\sqrt5)/2\)。记
\[
                 \theta_N=\frac1{36(N+2)(1/2+\log N)} .
\]

**定理。** 对任意 \(d\ge1\)，只要
\[
                   0<z\le\frac{\lambda}{16+\lambda}\,\theta_{2d},
\tag{1}
\]
则 \(1\le j\le2d+1\) 的全部 \(F_j(q,z)\) 对 \(q\) 全实根，非零根简单。全部奇数步还满足[双步归约的正留数条件](diagonal-two-step-reduction.md#奇数步的有理函数)。

式 (1) 将先前 \(\Theta(d^{-2})\) 的统一小参数区间扩大到 \(\Theta(1/(d\log d))\)。关键是同时利用 \(z\) 与待考察的正根位置 \(q\)。允许 \(z\) 任意大时，\(G_{2d-1}'\) 的正根确实能达到[最优的 \(d^{-2}\) 尺度](diagonal-sharp-pole-scales.md#正侧的精确极小值)。

## 带参数的正根下界

令 \(N=2d\)，\(g=G_{N-1}'\)。我们先不假设任何交错，证明
\[
             q>0,\quad z>0,\quad q+z\le\theta_N
                          \quad\Longrightarrow\quad g(q,z)\ne0 .
\tag{2}
\]
取 \(y=z/q>0\)。由[二元路径展开](diagonal-explicit-parameter-windows.md#两侧极点距原点的下界)，\(g(q,z)=0\) 等价于
\[
           \sum_{b=0}^{N-1}(-q)^b C_b(y)=0,\qquad
 C_b(y)=\sum_{\substack{B\subseteq[N-1]\\ |B|=b}} Z_B(y),
 \qquad Z_B(y)=\sum_S y^{|S|}W(B,S),
\tag{3}
\]
其中 \(S\subseteq[N-1]\) 无相邻元素，
\[
     W(B,S)=\prod_{j=1}^N a_j,\qquad
     a_j=j+|B\cap[j-1]|-|S\cap[j-1]|.
\]
我们将证明对全部 \(0\le b\le N-2\) 有
\[
                    \frac{C_{b+1}(y)}{C_b(y)}
                             < \frac{1+y}{\theta_N}.
\tag{4}
\]
于是 (3) 的交错和各项绝对值严格递减，且首项为正，直接得到 (2)。

## 固定一个位置集后估计另一个位置集

固定 \(B\) 且 \(|B|=b\)，以 \(y^{|S|}W(B,S)/Z_B(y)\) 为 \(S\) 的概率，记 \(\xi_i=\mathbf1_{\{i\in S\}}\)。对任意 \(i\) 及其余位置的任意可行取值，都有
\[
     \mathbb P_B(\xi_i=1\mid \xi_j,\ j\ne i)
                   \le \frac{y(i+b+1)}{N+b+1}.
\tag{5}
\]
若允许加入 \(i\)，则从含 \(i\) 的 \(S\) 中删去它，位置 \(j>i\) 的每个因子都增加一。由于 \(a_j\le j+b\)，删去后的权重与原权重之比至少为
\[
       \frac1y\prod_{j=i+1}^{N}\left(1+\frac1{j+b}\right)
                      =\frac{N+b+1}{y(i+b+1)} .
\]
这给出 (5)，若 \(i\) 不可加入，则条件概率为零。

对每个 \(1\le p<N\) 定义
\[
                       K_p=\prod_{j=p+1}^N(1+1/a_j).
\]
若 \(p\notin B\)，则 \(Z_{B\cup\{p\}}/Z_B=\mathbb E_B K_p\)。令
\[
             r=b+1,\qquad L=\left\lfloor\frac N{12(1+y)}\right\rfloor,
             \qquad U=\frac{(N+1)(N+2)}{L+2}.
\]
对所有 \(r\le p<N\)，我们有
\[
                              \mathbb E_B K_p\le\frac{3U}{p+1}.
\tag{6}
\]
若 \(p\ge L\)，则只用 \(a_j\ge j/2\)，得到
\[
                    K_p\le\frac{(N+1)(N+2)}{(p+1)(p+2)}
                          \le\frac U{p+1}.
\]
这也覆盖 \(L=0\)。

若 \(r\le p<L\)，记 \(s_j=\sum_{i<j}\xi_i\le j/2\)。在 \(p<j\le L\) 上，
\[
 \log(1+1/a_j)-\log(1+1/j)
        \le\frac1{j-s_j}-\frac1j\le\frac{2s_j}{j^2}.
\]
又 \(\sum_{j>h} j^{-2}\le1/h\)。所以这段乘积至多为
\[
           \frac{L+1}{p+1}
              \exp\left(2\sum_{i<L}\frac{\xi_i}{\max(p,i)}\right).
\]
式 (5) 对任意其余位置成立，故可依次取条件期望。用
\(e^{2/h}-1\le(e^2-1)/h\) 对 \(h\ge1\) 成立，得
\[
\begin{aligned}
 \mathbb E_B\exp\left(2\sum_{i<L}\frac{\xi_i}{\max(p,i)}\right)
 &\le\prod_{i<L}\left(1+
       \frac{(e^2-1)y(i+b+1)}{(N+b+1)\max(p,i)}\right)\\
 &\le\exp\left(\frac{2(e^2-1)yL}{N}\right)<3 .
\end{aligned}
\]
最后用了 \(p\ge b+1\) 和 \(2(e^2-1)/12<\log3\)。余下的 \(j>L\) 仍用 \(a_j\ge j/2\)，乘积至多为 \((N+1)(N+2)/((L+1)(L+2))\)，从而得到 (6)。

对 \(1\le p<r\)，从 \(K_r\) 向前补乘，(6) 给出
\[
       \mathbb E_B K_p\le\frac{3U(r+2)}{(p+1)(p+2)} .
\]
这些上界之和至多为 \(3Ur/2\)，因为
\((r+2)(1/2-1/(r+1))\le r/2\)。在 \(p\ge r\) 的部分用 (6)，于是
\[
       \sum_{p\notin B}\frac{Z_{B\cup\{p\}}}{Z_B}
                      \le 3U(r/2+\log N).
\]
以 \(Z_B\) 为权在所有大小为 \(b\) 的 \(B\) 上求平均。每个新集合恰被计 \(r=b+1\) 次，故 \(C_{b+1}/C_b\le3U(1/2+\log N)\)。又
\(L+2>(N+1)/(12(1+y))\)，这证明了 (4)。

## 从带参数的根界到双步归纳

设 \(z\) 满足 (1)，写 \(h=\theta_N-z>0\)。由 (2)，\(g\) 的每个正根都大于 \(h\)，且 \(z\le\lambda h/16\)。

假设当前奇数步 \(n=N-1\) 满足正留数条件。取
\(D=q(q-1),\ E=qDg,\ H=D E'\)。按[正节点距原点的证明](diagonal-explicit-parameter-windows.md#归约所需的节点)，将其中的正根下界 \(1/T_d\) 换为 \(h\)，则 \(H'\) 的每个正根都大于 \(h/16\)。于是 \(z/q\le\lambda\)，[统一节点判据](diagonal-common-node-domain.md)给出所需严格正性。

若 \(H'\) 的负根满足 \(|q|\le h/4\)，在[异号极点估计 (7)](diagonal-explicit-parameter-windows.md#归约所需的节点)中每个异号极点 \(r\) 都有 \(r/|q|\ge4\)，故节点判据严格为正。其余负根满足 \(z/|q|\le4z/h\le\lambda/4<2+\sqrt6\)，仍可用统一节点判据。

因此所有非零节点都满足双步归约，给出下一奇数步的正留数条件和中间偶数步的实根性。起步 \(n=1\) 对每个 \(z>0\) 成立，且 \(\theta_N\) 随 \(N\) 递减，故同一 \(z\) 可以从时间一逐步推到 \(2d+1\)。∎
