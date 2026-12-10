# 倒数第二行节点多项式的边缘闭式

固定选列规模 \(m\ge1\)，写 \(r=m-1,\ N=n-2,\ L=n(n+3)\)。令 \(Q_m(N,X)\) 为[精确节点归约](penultimate-three-four-node-signs.md#精确的节点多项式)中除掉公共因子 \(1-X\) 的多项式。用
\[
   g(v)=\sum_{k\ge0}\frac{(-v)^k}{k!(k+1)!},\qquad
   S_r(v)=\sum_{k=0}^{r}\frac{(-v)^k}{k!(k+1)!},
   \qquad R_r=(r+1)(r+2)
\]
定义次数为 \(r\) 的多项式
\[
             T_r(v)=(R_r+v)S_r(v)-\frac{v(-v)^r}{r!(r+1)!}.
\tag{1}
\]
最后一项正好消去 \(v^{r+1}\) 项。

**边缘闭式。** 对每个固定 \(m\)，在 \(z\) 的紧区间上，
\[
 \frac{L^m}{N^{3m+1}}Q_m(N,1-z/L)
   =4^{r+1}(r+1)\frac{(-1)^r(r!)^2}{2}\,T_r(z/4)+O_m(N^{-1}).
\tag{2}
\]
误差对每个固定阶的 \(z\) 导数也在紧区间上一致。隐含常数可依赖 \(m\)、紧区间和导数阶。

**根差。** 令 \(\lambda_i=c_i^2/4\)，\(c_i\) 为 \(J_1\) 的第 \(i\) 个正根。对固定 \(i\)，当 \(r\) 充分大时，\(T_r\) 在 \(\lambda_i\) 的某个固定邻域中恰有一个根 \(\lambda_{r,i}\)，该根简单且为正。它满足
\[
 \lambda_{r,i}-\lambda_i
    =-\frac{(-1)^r\,2(r+2)\lambda_i^{r+2}}
         {(R_r+\lambda_i)(r+2)!(r+3)!\,g'(\lambda_i)}
                       \bigl(1+O_i(r^{-2})\bigr).
\tag{3}
\]
特别地，差的符号为 \((-1)^{r+i+1}\)。式 (2) 先固定 \(m\) 取秩极限，式 (3) 则比较这些极限多项式随 \(m\) 增大时的根。

## 固定规模的边缘闭式

令 \(x_{n,i}\) 是从 \(1\) 往内数第 \(i\) 个正 Jacobi 节点，并令 \(z_{n,i}=L(1-x_{n,i}^2)\)。[Jacobi–Bessel 同序比较](../../../phase-nine/schubert/sturm-transfer.md#same-index-spectral-comparison)给 \(z_{n,i}\to c_i^2\)。固定 \(i\) 时，
\[
 A_N^{(\beta)}(x_{n,i})\longrightarrow
            \Gamma(\beta+1)\lambda_i^{-\beta/2}J_\beta(c_i).
\tag{4}
\]
这里 \(A_N^{(\beta)}(1)=1\)。使用 Jacobi 超几何多项式在 \(v=L(1-x)/2\) 的级数，可同时得到任意固定阶 \(v\) 导数的局部一致收敛。对固定 \(\beta\)，第 \(k\) 项分子的各因子除以 \(L\) 在 \(0\le k\le N\) 一致有界，分母为 \(k!(\beta+1)_k\)。逐项取极限、求导均由绝对收敛级数控制。[Jacobi 超几何式](https://dlmf.nist.gov/18.5.E7) · [Bessel 级数](https://dlmf.nist.gov/10.2.E2)

先核对公共因子 \(1-X\) 对所有 \(m\) 存在。在已有节点归约中，第一次参数提升产生的一对分子都含 \(1-X\)。后续参数提升和 Euler 步保持这个因子，因为可能消掉因子的导数都带回 \(1-X\)。第零提升的对为 \((1,0)\)，对它直接取节点值，或先作一次 Euler 步后取值，也都得到 \(1-X\)。故 \(Q_m\) 对任意固定 \(m\) 确为多项式。

沿用节点归约中的 \(f=A_N^{(3)}\)、\(F_j\)、\(D_j\) 和 \(S_j^*\)，把 \(S_{j-1}^*\cdots S_0^* F_j\) 记为 \(\mathscr F_j\)。归一参数提升给
\[
  F_j/D_j=A_N^{(3+j)}/[2^j(4)_j].
\]
在 \(z\) 有界的节点尺度，\(N^{-1}S_i^*\) 的乘法部分趋向 \(2\)，导数部分在 \(v\) 坐标中是 \(O(N^{-1})\)。式 (4) 及其导数形式保证，固定 \(j\) 时
\[
    N^{-j}\mathscr F_j/D_j \longrightarrow
        \frac{\Gamma(4+j)}{(4)_j}\lambda_i^{-(3+j)/2}J_{3+j}(c_i).
\]
而 \(N^{j-r}a_j\to(-1)^j\binom rj(j+1)!\)。由 \(V_r\) 产生的额外一项含 \(m S_j^*/[(N+2-m)(N+2)]\)，相对阶为 \(N^{-1}\)。

设 \(\alpha=\lambda_i\)。由 \(J_1(c_i)=0\) 与 Bessel 递推，\(J_3(c_i)=4J_2(c_i)/c_i\ne0\)，所以 (4) 的 \(f\) 极限非零。将这些极限代入 \(Q_m\) 的定义，得到在 \(z_{n,i}\) 处的极限为
\[
 4(c_i^2)^r F_r(\alpha),\qquad
 F_r(\alpha)=
   \sum_{j=0}^{r}(-1)^j\binom rj(j+1)!\,
                    \alpha^{-j/2}\frac{J_{j+3}(c_i)}{J_3(c_i)}.
\tag{5}
\]

现在把有限和联系到相邻 Bessel 矩。由 Bessel 级数，
\[
 g^{(l)}(\alpha)=(-1)^l\alpha^{-(l+1)/2}J_{l+1}(2\sqrt\alpha).
\]
定义 \(M_j=\int_0^1 s^j g(\alpha s)\,ds\)。在 (5) 中把 Bessel 比值写为 \(g^{(j+2)}(\alpha)/g''(\alpha)\) 的相应项，并对系数用
\[
    \frac{(j+1)!}{(k+j+3)!}
          =\frac1{(k+1)!}\int_0^1 t^{j+1}(1-t)^{k+1}\,dt .
\]
有限的二项和提供因子 \((1-t)^r\)。再取 \(s=1-t\)，得到
\[
                 F_r(\alpha)g''(\alpha)=M_{r+1}-M_{r+2}.
\tag{6}
\]
在 \(g(\alpha)=0\)，令 \(\mu_j=-M_j/(\alpha g'(\alpha))\)。由 \(v g''+2g'+g=0\) 以及对 \(s^j g(\alpha s)\) 分部积分，
\[
 F_r(\alpha)=\frac{\alpha^2}{2}(\mu_{r+1}-\mu_{r+2}),\qquad
             \alpha\mu_{r+2}+R_r\mu_{r+1}=1 .
\tag{7}
\]
这是已知严格 Bessel 矩不等式所用的同一个矩斜率。[Bessel 节点矩定理](../../../phase-ten/schubert/many-flags.md#strict-moment-inequalities-at-every-bessel-node)

对截断 \(S_r\)，同一个微分算子有精确余项
\[
              v S_r''+2 S_r'+S_r=\frac{(-v)^r}{r!(r+1)!}.
\]
与 \(g\) 作 Wronskian 并用 \(g(\alpha)=0\)，得到
\[
 -\alpha^2 S_r(\alpha)g'(\alpha)
    =\frac{(-1)^r}{r!(r+1)!}\int_0^\alpha v^{r+1}g(v)\,dv,
       \qquad
 S_r(\alpha)=\frac{(-1)^r\alpha^{r+1}\mu_{r+1}}{r!(r+1)!}.
\]
将其代入 (1) 和 (7) 得
\[
        \alpha^r F_r(\alpha)=
                 \frac{(r+1)(-1)^r(r!)^2}{2}\,T_r(\alpha)
\tag{8}
\]
在每个真实 Bessel 根上成立。

对固定 \(m\)，(2) 左侧是一个次数有界的 \(z\) 多项式，系数为 \(N\) 的有理函数。选取多于这个次数的不同 \(i\)，(5) 给在 \(z_{n,i}\) 的有界值。这些点趋向不同的 \(c_i^2\)，所以插值矩阵的逆保持有界，因而所有系数有界。每个有理函数在无穷远于是有有限极限，且距其极限为 \(O_m(N^{-1})\)。极限多项式在无限多个 \(c_i^2\) 处满足 (5) 和 (8)，故等于 (2) 的右侧主项。由逐系数估计，紧区间上的导数误差同时成立。

## 极限多项式的根差

令 \(H_r(v)=T_r(v)/(R_r+v)\)。由 (1) 及 \(g\) 的绝对收敛级数，\(H_r\to g\) 在每个固定紧复盘上一致，包括导数。误差比 \(r\) 的任何负幂都小。取 \(\lambda_i\) 的小固定圆盘，使 \(g\) 在其中仅有这一个简单根。Rouché 定理给 \(H_r\) 恰一个根，按重数计。因系数为实数，这个单根为实数，并可令所取圆盘位于右半平面。

在 \(\lambda=\lambda_i\)，恒等式
\[
 \sum_{k\ge0}\left[R_r-k(k+1)\right]
               \frac{(-\lambda)^k}{k!(k+1)!}
                    =(R_r+\lambda)g(\lambda)=0
\]
把 \(T_r(\lambda)\) 化为从 \(k=r+2\) 开始的交错尾。首项为
\[
       (-1)^r\,\frac{2(r+2)\lambda^{r+2}}{(r+2)!(r+3)!}.
\]
对 \(k\ge r+2\)，后项绝对值除以前项至多
\[
       \frac{\lambda}{(k+1)(k+2)}
       \left[1+\frac{2(k+1)}{(k-r-1)(k+r+2)}\right]
        \le \frac{3\lambda}{(r+3)(r+4)} .
\]
所以 \(T_r(\lambda)\) 为首项乘 \(1+O_i(r^{-2})\)。在两个根之间应用中值定理，并用 \(H_r'\to g'\) 的局部估计，得到 (3)。\(g(0)=1\) 及正零点简单给 \(\operatorname{sgn} g'(\lambda_i)=(-1)^i\)，从而确定根差方向。∎
