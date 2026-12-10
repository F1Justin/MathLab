# 倒数第二行的指定列集剥离 gamma 根

**定理。** 在秩 \(n\) 的 Schubert 棋盘中固定 \(m\) 列，所有列高均为 \(n-2\)，其中 \(1\le m\le n-2\)。取这个指定列集的全部合法放置，并将其 gamma 贡献除以必有因子 \(y\)。所得多项式的次数为 \(\lfloor n/2\rfloor-1\)，所有根均为简单负根。

把空板 gamma 根按递增顺序记为 \(\xi_1<\cdots<\xi_{\lfloor n/2\rfloor}<0\)。若剥离贡献的第 \(j\) 根为 \(\delta_j\)，则还有一侧的严格界 \(\delta_j<\xi_{j+1}\)。这个结论来自 Laguerre 符号的严格交错，并适用于下文的整个非负系数族。对空板间隙的另一端仍需给出独立的符号。[满高指定列](selected-column-gamma-roots.md) · [满高符号及空板间隙](full-height-gamma-interlacing.md)

## 精确符号

置 \(N=n-2,\ J=N-1,\ r=m-1\)，写
\[
 \mathcal L=-x\partial_x^2+(x-2)\partial_x,\qquad E=x\partial_x,\qquad
 U_r=\mathcal L^{\underline r}L_J^{(3)},\qquad
 V_r=(\mathcal L+1)^{\underline r}L_{J-1}^{(3)} .
\]
当 \(N=1\) 时 \(m=1\)，剥离贡献直接为正的常数 \(2\)。以下取 \(N\ge2\)。令 \(T_D\) 为按 \(y^q\) 乘 \(q!\binom{N-q}{q}/(N-q)\) 的对角算子，只保留 \(0\le q\le\lfloor N/2\rfloor\)。则指定列剥离贡献精确等于
\[
             \frac{N+2-m}{m!}\,T_D\bigl((U_r+c_rV_r)(-y)\bigr),
               \qquad c_r=\frac{2m}{N+2-m}.
\tag{1}
\]

为验证 (1)，记 \(\Gamma_{n,h}^{\mathrm{time}}\) 为恰有 \(h\) 个正内部时刻的路径 gamma 贡献。若最后内部时刻正，只有前 \(h-1\) 个正时刻可以选择。若最后内部时刻为零，则可选 \(h\) 个正时刻，且删去最后一步的零高度横步得到秩 \(n-1\) 的同一 \(h\) 类。所以所需贡献是
\[
 \sum_{h\ge1} \left[\binom{h-1}{m}\Gamma_{n,h}^{\mathrm{time}}
           +\binom{h-1}{m-1}\Gamma_{n-1,h}^{\mathrm{time}}\right].
\]
除以 \(y\) 后，[正时刻公式](selected-column-gamma-roots.md#factorization-of-the-coefficients)使两部分分别是 \(T_{C_N}(A(-y))\)、\(T_{C_{N-1}}(B(-y))\)，其中 \(T_{C_s}\) 乘 \(q!\binom{s-q}{q}\)，且
\[
 A=\sum_{j=0}^{N}(N+1-j)\frac{\binom jm}{j+1}L_j^{(1)},\qquad
 B=\sum_{j=0}^{J}(N-j)\frac{\binom j{m-1}}{j+1}L_j^{(1)}.
\]
由 \(T_{C_N}=T_D(N-E)\)、\(T_{C_{N-1}}=T_D(N-2E)\)，合并后的符号为 \((N-E)A+(N-2E)B\)。利用 \(EL_j^{(1)}=jL_j^{(1)}-(j+1)L_{j-1}^{(1)}\)，其 \(L_j^{(1)}\) 系数为
\[
 \frac{(N+2-m)(N-j)}{m}\binom jr+2(N-1-j)\binom{j+1}r
                         \qquad(0\le j\le J).
\]
这里可逐项用 \(\binom jm=(j-r)\binom jr/m\) 化简。最高的 \(L_N^{(1)}\) 项系数为零。由 \(L_J^{(3)}=\sum_{j=0}^{J}(J+1-j)L_j^{(1)}\) 及 Laguerre 特征值，便得到 (1)。

## 正根符号的严格交错

同样在 Laguerre 基中比较系数，有
\[
 (N+2)V_r=(J-r-E)U_r+r(J-r+1)U_{r-1},
\tag{2}
\]
其中 \(r=0\) 时略去最后一项。具体地，\(U_r\) 与 \(V_r\) 的 \(L_j^{(1)}\) 系数分别是
\((J+1-j)j^{\underline r}\) 和 \((J-j)(j+1)^{\underline r}\)。将 \(E\) 的作用代入，再用 \((j+1)^{\underline r}-j^{\underline r}=rj^{\underline{r-1}}\) 可得 (2)。

由[满高 Laguerre 符号夹逼](full-height-gamma-interlacing.md#the-two-laguerre-bounds)，\(U_r\) 的 \(J\) 个正根分别在由 \(L_J^{(1)}\) 与 \(L_J^{(3)}\) 的同序根形成的互不相交闭区间内。由[满高严格单调性](full-height-root-monotonicity.md)，在 \(r\ge1\) 时，\(U_{r-1}\) 的每个同序正根严格在 \(U_r\) 的右侧。两多项式的首项系数均为 \((-1)^J\) 乘正数。因此在 \(U_r\) 的任一正根 \(u_j\) 处，
\[
                       \frac{U_{r-1}(u_j)}{U_r'(u_j)}<0.
\]
在同一根上，由 (2) 得
\[
 \frac{V_r(u_j)}{U_r'(u_j)}
         =\frac{-u_j+r(J-r+1)U_{r-1}(u_j)/U_r'(u_j)}{N+2}<0 .
\tag{3}
\]
当 \(r=0\) 时右边只有 \(-u_j/(N+2)\)。由 Laguerre 基中的最高项，\(\deg V_r=J-1\)。故 (3) 是 \(V_r/U_r\) 的所有留数，且均严格为负。

所以 \(V_r/U_r\) 在极点间严格递增。对任意 \(c>0\)，\(U_r+cV_r\) 在 \(U_r\) 的每个相邻根间隙内和最右根右侧各有一个根。这些根简单、为正，并耗尽次数。它们随着 \(c\) 严格右移，因为所满足的方程为 \(V_r/U_r=-1/c\)。这也给出任意 \(0\le c<c'\) 两个同次数符号的严格交错。

## Chebyshev 转移与一侧空板界

\(T_D\) 的指数生成符号为
\[
 \sum_q\frac{\binom{N-q}{q}}{N-q}z^q
            =\frac2N(-z)^{N/2}T_N\!\left(\frac1{2\sqrt{-z}}\right),
\]
其中右边的 \(T_N\) 是第一类 Chebyshev 多项式。它有 \(\lfloor N/2\rfloor\) 个简单负根，由 Chebyshev 的正零点及对称性可见。Pólya–Schur 定理保证 \(T_D\) 保实根。它在所有输出次数上的乘子严格正。把单根符号 \(U_r+cV_r\) 反号后应用 \(T_D\)，得到全简单负根的输出。简单性由对角投影到输出系数空间的开放性得到，负号由正系数和非零常数项得到。这完成 (1) 的实根结论。[Pólya–Schur 判据](https://arxiv.org/pdf/1210.7151#page=4)

对 \(c<c'\)，输入是一对严格交错的实根多项式。任意非零实线性组合都是简单实根，允许首项消去。经 \(T_D\) 后仍保实根及单根性，只要线性组合有正次数。两个输出的有序负根严格区分，因而两输出均非零且不成比例。严格区分来自输入的逐根严格移动及[对角算子的弱坐标单调性](full-height-gamma-interlacing.md#monotonicity-of-the-coefficient-multiplier)。具体地，将较左的负根阵列共同乘一个足够接近一的数 \(s<1\)，它仍逐个在较右阵列之前。而 \(T_D\) 与缩放交换，故较左输出与较右输出之间至少隔着严格右移后的较左输出。这也排除了退化到零的线性组合。任何共同根都会给出一个导数也为零的非零组合，矛盾。因此两个输出严格交错，且 \(c\) 较大的根逐个更靠左。输出为常数时无根需要比较。

最后令 \(H_r=T_D(U_r(-y))\)。Laguerre 夹逼和上述弱单调性将 \(H_r\) 的根夹在 \(T_D L_J^{(1)}(-y)\) 与 \(T_D L_J^{(3)}(-y)\) 的同序根之间。两端分别正比于秩 \(n-2\) 的空板 gamma，和对称 Jacobi \(A_{n-2}^{(3)}(x)\) 对应的 gamma。这由 \(D_N(q)\) 与 Laguerre 二项系数直接相消得到。前者在 \(x^2\) 坐标中和秩 \(n\) 的空板是同奇偶相邻的正交行，因而在开隙内。后者正比于 \(A_n''(x)\)。在 \(A_n\) 的任意正零点 \(x\) 处，Jacobi 方程给出 \(A_n''(x)=4xA_n'(x)/(1-x^2)\)，所以它在连续正节点上严格异号。次数和奇偶性给出每个正节点间隙恰一根。映射 \(y=(x^2-1)/(4x^2)\) 在正节点上严格递增，故两端 gamma 根都在相同的开隙内。

因此 \(H_r\) 的第 \(j\) 根严格小于 \(\xi_{j+1}\)。而 (1) 中 \(c_r>0\) 的根逐个在 \(H_r\) 左侧，得到声明的一侧界。∎
