# 小参数的线性分母与联合无根区间的锐阶

沿用[固定时间的双步归约](diagonal-two-step-reduction.md)，记
\[
     N=2d,\qquad g=G_{N-1}',\qquad
     \lambda=2(\sqrt{1+\varphi^{-2}}-1),\quad \varphi=(1+\sqrt5)/2 .
\]

**定理。** 对每个 \(d\ge1\)，有
\[
 \boxed{\quad \frac{1}{500(N+2)}
        \le\inf_{\substack{z>0,\ q>0\\g(q,z)=0}}(q+z)
        \le\frac2{N+1}.\quad}
\tag{1}
\]
左端给出的闭三角形内无根。特别地，若
\[
                      0<z\le\frac{\lambda}{500(16+\lambda)(2d+2)},
\tag{2}
\]
则全部 \(1\le j\le2d+1\) 的 \(F_j(q,z)\) 对 \(q\) 全实根，非零根简单，奇数步满足双步归约的正留数条件。式 (2) 去掉了[稀疏前缀判据](diagonal-sparse-prefix-window.md)中分母的对数因子。式 (1) 的锐阶针对联合无根区间，未确定 (2) 的最优范围。

## 联合取样与符号

以下固定 \(q,z>0,\ y=z/q\)。对 \(B\subseteq[N-1]\) 及无相邻位置的 \(S\subseteq[N-1]\)，写
\[
 W(B,S)=\prod_{j=1}^N(j+|B\cap[j-1]|-|S\cap[j-1]|),
 \quad U_S(x)=\sum_B(-x)^{|B|}W(B,S),\quad
 Z_B=\sum_S y^{|S|}W(B,S).
\]
按 \(q^{|B|}y^{|S|}W(B,S)\) 归一，得到 \(B,S\) 的联合分布。由[二元路径公式](diagonal-explicit-parameter-windows.md#两侧极点距原点的下界)，
\[
 g(q,z)=0\quad\Longleftrightarrow\quad
       \mathbb E\,(-1)^{|B|}
          =\mathbb E\frac{U_S(q)}{U_S(-q)}=0 .
\tag{3}
\]
第二个期望先给定 \(S\)，比值总在 \([-1,1]\) 内。下文证明在
\(q+z\le1/[500(N+2)]\) 时这个期望严格正。

令
\[
         L=\left\lfloor\frac N{12(1+y)}\right\rfloor,\qquad
         U=\frac{(N+1)(N+2)}{L+2},\qquad
         qU<12(N+2)(q+z)\le\frac{3}{125}.
\tag{4}
\]
其中严格不等式因为 \(L+2>(N+1)/(12(1+y))\)。

## 控制位置总数

固定 \(B\) 且 \(b=|B|\)，下面的 \(\mathbb E_B,\mathbb P_B\) 表示给定 \(B\) 后对 \(S\) 的条件期望及概率。对 \(p\notin B\) 写
\[
 K_p(B,S)=\frac{W(B\cup\{p\},S)}{W(B,S)},
             \qquad \frac{Z_{B\cup\{p\}}}{Z_B}=\mathbb E_B K_p(B,S).
\]
[稀疏前缀估计 (6)](diagonal-sparse-prefix-window.md#固定一个位置集后估计另一个位置集)给出三项上界。写 \(r=b+1\)，则
\[
 \begin{aligned}
   \sum_{p<r,\,p\notin B}\mathbb E_B K_p&\le 3Ur/2,\\
   \mathbb E_B K_p&\le3U/(p+1) &&(r\le p<L),\\
   K_p&\le U(L+2)/((p+1)(p+2)) &&(p\ge L).
 \end{aligned}
\]
最后一项由 \(W\) 的第 \(j\) 个因子至少为 \(j/2\) 直接得到。对 \(\max(1,L)\le p<N\) 求和至多 \(2U\)，所以
\[
       \sum_{p\notin B}\frac{Z_{B\cup\{p\}}}{Z_B}
                 \le U\bigl(3(b+1)/2+3\log(L+1)+2\bigr).
\tag{5}
\]
在大小为 \(b\) 的各集合上乘 \(Z_B\) 求和，记 \(C_b=\sum_{|B|=b}Z_B\)。左侧给出 \((b+1)C_{b+1}\)。若 \(L\le1024\)，则对每个 \(0\le b\le N-2\)，
\[
             q C_{b+1}/C_b\le qU(7/2+3\log1025)<1.
\]
因此 (3) 的符号由首项为正且绝对值严格递减的交错和给出，已满足要求。

以下设 \(L>1024\)。记 \(h=1+\log L\)。对 (5) 乘 \(q^{b+1}Z_B\) 后遍历所有 \(B\) 并归一，得到
\[
 \mathbb E b\le qU\bigl(3\mathbb E b/2+7/2+3\log(L+1)\bigr)
\]
从而由 (4) 解得
\[
       \mathbb E b\le (1+\log(L+1))/10,\qquad
                            \mathbb E(b+1)\le h/4 .
\tag{6}
\]

## 坏前缀的概率

记 \(\xi_i=\mathbf1_{\{i\in S\}}\)，令 \(X=2\sum_{i<L}\xi_i/i\)。由[单位置条件界 (5)](diagonal-sparse-prefix-window.md#固定一个位置集后估计另一个位置集)，给定 \(B\) 和其余任意可行位置时，\(\xi_i=1\) 的概率至多为
\[
                  \frac{y(i+b+1)}{N+b+1}
                             \le\frac{i+b+1}{12L}.
\]
逐个生成这些位置并共用独立均匀随机数，故 \(X\) 在条件分布下不大于用独立 Bernoulli 变量替代 \(\xi_i\) 后的相应加权和，成功概率取 \(\min(1,(i+b+1)/(12L))\)。该独立和的均值和方差满足
\[
 \mu_B\le\frac16+\frac{(b+1)h}{6L},\qquad
              v_B\le\frac{h+2(b+1)}{3L}.
\]
这里用 \(\sum_{i<L}1/i\le h,\ \sum_{i<L}1/i^2<2\)。若 \(\mu_B>1/2\)，则 \(1<(b+1)h/(2L)\)。否则 Chebyshev 不等式给出 \(\mathbb P_B(X>1)\le4v_B\)。合并两种界再用 (6)，得到
\[
          \mathbb P(X>1)
           \le\frac{h^2/8+2h}{L}<\frac{h^2}{2L}.
\tag{7}
\]

## 好前缀上的两个逆根矩

设 \(X\le1\)。记 \(a_j=j-|S\cap[j-1]|\)，并令
\(K_p=K_p(\varnothing,S)=\prod_{j>p}(1+1/a_j)\)。若 \(p<L\)，对 \(p<j\le L\) 使用
\[
      \log(1+1/a_j)-\log(1+1/j)\le 2(j-a_j)/j^2 .
\]
对 \(j\) 求和后右侧至多为 \(X\)，因为 \(\sum_{j>i}j^{-2}\le1/i\)。对 \(j>L\) 使用 \(a_j\ge j/2\)，即得
\[
 K_p\le e\,U/(p+1)\quad (p<L),\qquad
 K_p\le U(L+2)/((p+1)(p+2))\quad(p\ge L).
\tag{8}
\]
因此全部 \(K_p\le3U/(p+1)\)，且 \(\sum_p K_p\le3U\log L+2U\le3Uh\)。

由[固定 \(S\) 的递推 (9)](diagonal-sharp-pole-scales.md#正侧的精确极小值)，\(U_S\) 全部根简单且正。写
\[
             U_S(x)/U_S(0)=\prod_j(1-\beta_j x),\qquad \beta_j>0 .
\]
则 \(\sum_j\beta_j=\sum_p K_p\le3Uh\)。为了控制最大的 \(\beta_j\)，对 \(p<r\) 置 \(K_{pr}=W(\{p,r\},S)/W(\varnothing,S)\)。直接比较各因子给出
\[
         \frac{K_{pr}}{K_pK_r}
          =\prod_{j>r}\left(1-\frac1{(a_j+1)^2}\right)
                  \ge1-\frac4r .
\]
于是由一次与二次系数，
\[
 \begin{aligned}
    \sum_j\beta_j^2
       &=\sum_pK_p^2+2\sum_{p<r}(K_pK_r-K_{pr})\\
       &\le(3U)^2\left(1+
            8\sum_{r\ge2}\frac1{r(r+1)}\sum_{p=1}^{r-1}\frac1{p+1}\right)
        <9(3U)^2 .
 \end{aligned}
\tag{9}
\]
双和交换次序后等于 \(\sum_{p\ge1}(p+1)^{-2}<1\)。由 (4)，每个 \(q\beta_j<9qU<1/4\)。所以用 \(0\le x\le1/4\) 时 \(\log((1-x)/(1+x))\ge-3x\)，得到
\[
       \frac{U_S(q)}{U_S(-q)}
               \ge\exp\left(-3q\sum_j\beta_j\right)
               \ge \exp(-9qUh)> e^{-h/4}.
\tag{10}
\]

由于 \(h>7\)，有 \(h^2 e^{1-3h/4}<1\)，只须在七处检查并注意此后递减。因此 (7) 给出 \(\mathbb P(X>1)<e^{-h/4}/2\)。好前缀用 (10)，其余前缀用下界 \(-1\)，(3) 的期望严格正。证明了 (1) 的左端。

## 锐阶与双步传递

在 \(z\to0\) 时，(3) 对应的未归一化和
\(\sum_S (z/q)^{|S|}U_S(q)\) 在任意正紧区间上一致趋于 \(U_{\varnothing}(q)\)。后者有简单正根，首根至多为 \(2/(N+1)\)。事实上，按[逐位置递推](diagonal-sharp-pole-scales.md#正侧的精确极小值)，从 \(P_1=1\) 开始使用
\[
                    P_j=(j+q\partial_q)((1-q)P_{j-1}) .
\]
第 \(j\) 步时，设 \(P_{j-1}\) 的最小正根为 \(r\)，则新首根至多为 \(jr/(j+1)\)。这是因为相应的方程为 \(j+\sum_i q/(q-r_i)=0\)，其中 \(r_i\) 包括旧根与新增的一，保留最小根的一项便给出上界。第二步首根为 \(2/3\)，连乘即得 \(2/(N+1)\)。在简单首根两侧取异号点，再令 \(z\downarrow0\)，便得到 (1) 的右端。

最后把[稀疏前缀文末的传递](diagonal-sparse-prefix-window.md#从带参数的根界到双步归纳)中的 \(\theta_N\) 取为 \(1/[500(N+2)]\)。式 (1) 左端的闭区间无根性正是该传递的全部新输入，因而得到 (2)。∎
