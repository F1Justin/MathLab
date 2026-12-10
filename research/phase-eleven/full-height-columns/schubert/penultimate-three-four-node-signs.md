# 倒数第二行的三列与四列全秩交错

**定理。** 在秩 \(n\) 的 Schubert 棋盘中，指定 \(m=3\) 或 \(m=4\) 列且列高均为 \(n-2\)。只要 \(m\le n-2\)，该选列集的 gamma 贡献除以 \(y\) 后严格交错空板 gamma。

因而在任意秩，至多四个 \(n-2\) 高列与任意多个满高列可以混排。给每个选列集任意有限非负权，空集权一，所得 \(Z\)-多项式有 \(n\) 个简单负根。在列数不限时，也可混用前四种纯 \(n-2\) 高选列规模及已经闭合的近满规模。 [一列与两列](penultimate-two-column-node-signs.md) · [近满选列](penultimate-near-maximal-selection.md)

## 精确的节点多项式

置 \(N=n-2,\ J=N-1,\ r=m-1\)，沿用[倒数第二行符号归约](penultimate-selected-column-gamma-roots.md)。经过反号的 Chebyshev 对角转移记为 \(\mathcal T_N\)，剥离贡献是正系数倍的 \(\mathcal T_N(U_r+c_r V_r)\)，其中 \(c_r=2m/(N+2-m)\)。

对 Laguerre 基函数，\(\mathcal L_1\partial_\xi^j L_J^{(3)}=(J-j)\partial_\xi^j L_J^{(3)}+(j+2)\partial_\xi^{j+1}L_J^{(3)}\)。换成 \(L_{J-1}^{(3)}\) 与 \(\mathcal L_1+1\) 时有同一公式。于是展开 \(U_r,V_r\) 时，第 \(j\) 个导数的系数都是 \(\binom rj(j+1)!(J-j)^{\underline{r-j}}\)。反映 Laguerre 导数的符号，记
\[
 a_j=(-1)^j\binom rj(j+1)!(J-j)^{\underline{r-j}},\qquad
 D_j=(N+7)_{2j}.
\]

令 \(y=(x^2-1)/(4x^2),\ X=x^2,\ U=1-X\)。写 \(A_N^{(\alpha)}=P_N^{(\alpha,\alpha)}/P_N^{(\alpha,\alpha)}(1)\)，设 \(f=A_N^{(3)}\)。用 \(F_0=f\)、\(F_{j+1}=(N+7+2j+x\partial_x)F_j\) 定义有限次参数提升。记
\[
 S_i^*=N-2-2i+NX+xU\partial_x,\qquad
 T_j=S^*_{j-1}\cdots S^*_0F_j .
\]
这里 \(T_0=f\)。在同一个 \(x\) 变量中，直接约掉 Laguerre 系数、Chebyshev 系数和 Jacobi 系数：
\[
 \frac{x^N(\mathcal T_N U_r+c_r\mathcal T_N V_r)}
                  {(N+1)(N+2)/6}
    =\sum_{j=0}^{r}\frac{a_j}{D_j}
             \left(T_j+\frac{m}{(N+2-m)(N+2)}S_j^*T_j\right).
 \tag{1}
\]
具体地，从 \(L_J^{(3)}\) 到 \(L_{J-j}^{(3+j)}\)，系数倍率为 \((N-1-q)^{\underline j}/(q+4)_j\)。从 \(L_{J-j}^{(3+j)}\) 到 \(L_{J-1-j}^{(3+j)}\) 还要乘 \((N-1-j-q)/(N+2)\)。\(S_i^*\) 是两倍的 \(N-1-i-y\partial_y\) 经 \(x^N\) 共轭所得。每次对称 Jacobi 参数提升对应 \(N+7+2j+x\partial_x\)，以及归一因子 \((8+2j)/[(N+7+2j)(N+8+2j)]\)。这些因子给出 (1)。

在 \(A_{N+2}^{(1)}\) 的正零点，\(f\) 与其导数同号，此处由 \(f\) 正比于 \((A_{N+2}^{(1)})''\) 和 Jacobi 微分方程得到。把 (1) 的右边除以 \(f\)，再乘正数 \(4U^{r+1}(N+2-m)(N+2)D_r\)，所得为多项式 \(P_m(N,X)\)。计算只需维护 \(U^{-d}(a f+b x f')\)。\(S_i^*\) 的两系数递推是[二列稿公式 (3)](penultimate-two-column-node-signs.md#two-shortened-columns)，并在两对角项加 \(2dX\) 后保持分母 \(U^d\)。提升 \(N+7+2d+x\partial_x\) 则把分母再加一阶。由 \(f\) 的微分方程，其两个分子依次为
\[
 \begin{aligned}
 U[(N+7+2d)a+2Xa']+2dXa-XN(N+7)b,\\
 U[a+(N+8+2d)b+2Xb']+(2d+8)Xb.
 \end{aligned}
\]
所有系数函数的导数按 \(X\) 取。节点条件将 \(xf'/f\) 化为 \(6X/U-(N+1)(N+6)/4\)，消去最后的分母后得到 \(P_m\)。[精确复算程序](check_penultimate_three_four.py)验证 \(P_m\) 含因子 \(U\)，以下用 \(Q_m=P_m/U\)。

## 首节点与其余节点

记 \(L=n(n+3)=(N+2)(N+5)\)。对 \(N\ge40\)，首正节点由 \(x=1\) 往内计数，满足 \(73/5\le L(1-X)\le147/10\)。其余正节点均满足 \(L(1-X)\ge30\)。

为见这些区间，置 \(M=n+3/2\)。[Jacobi–Bessel 比较](../../../phase-nine/schubert/sturm-transfer.md#same-index-spectral-comparison)给出 \(c_i\le M\theta_i\le c_i(1-M^{-2})^{-1/2}\)，其中 \(x_i=\cos\theta_i\)，\(c_i\) 是 \(J_1\) 第 \(i\) 个正零点。用 \(2J_1(2\sqrt z)/(2\sqrt z)\) 的交错级数，在 \(z=1467/400\) 保留到第七项的下界严格正，在 \(z=147/40\) 保留到第六项的上界严格负，常数项编号为零。该函数在它们之前严格下降，因为归一的 \(J_2\) 级数有下界 \(1-z/3+z^2/24-z^3/360>0\) 直到 \(z=147/40\)。这个三次式递减且右端正值。因此 \(1467/100<c_1^2<147/10\)。利用 \(\sin t\ge t(1-t^2/6)\) 及 \(L=M^2-9/4\)，得到
\[
 \frac{1467}{100}\left(1-\frac{143}{20M^2}\right)
 \le L\sin^2\theta_1 < \frac{147}{10}.
\]
左端在 \(N\ge40\) 时大于 \(73/5\)。又 \(c_i\ge c_2>2\pi>6\) 对 \(i\ge2\) 成立，故 \(L\sin^2\theta_i\ge 36(1-57/(4M^2))>30\)。

在首节点带对 \(Q_m\) 作代换 \(X=(L-73/5-t/10)/L\)。在其余节点带用 \(X=(L-30)t/L\)。两者的 \(t\) 均在 \([0,1]\)。乘去 \(L\) 的幂后，对 \(t\) 转入 Bernstein 基，再将各系数写为 \(N-40\) 的多项式。所有展开系数皆严格正。对 \(m=3\)，上述两带的最小展开系数分别为 \(3627/25,4\)。对 \(m=4\) 则为 \(19792/125,4\)。因此全部这些真实节点上均取向外符号。用两个节点带是必要的中间区分，例如三列的边缘极限在 \(16<L(1-X)<24\) 上为负。程序直接验证两个覆盖真实节点的区间。

## 小秩与交错

小秩用[正时刻公式](penultimate-selected-column-gamma-roots.md#精确符号)精确生成空板 \(E_n\) 和剥离选列项 \(S_{n,m}\)。从两者生成取负余数的欧几里得链，允许每次正数重标。在一个 \(E_n\) 的简单根 \(\xi\) 处，若 \(S_{n,m}(\xi)\ne0\)，符号变号数的下降量是 \(\operatorname{sgn}(S_{n,m}(\xi)/E_n'(\xi))\)。链的其余零点由两侧链项的异号抵消。共同因子从全链约去，共同根对变号数贡献零。于 \(-\infty,0\) 取变号数差，得到全部空板负根的符号和。73 个小秩与选择规模组合的差值均等于 \(\lfloor n/2\rfloor\)，故逐根符号都严格向外。 [Kanako 复算](../verification/penultimate-three-four-kanako.log)

由[所有指定列集的次数](penultimate-selected-column-gamma-roots.md)，各剥离项的次数恰少一。连续空板节点的异号给出严格交错。非负混合继承节点符号，加回空板与因子 \(y\) 后，最右空板根与零之间再有一根，完成全部 gamma 根及 \(Z\) 根的计数。∎

~~~sh
python3 -B check_penultimate_three_four.py
~~~
