# 满高列与任意高一列的全秩实根性

**定理。** 对所有秩 \(n\ge2\)，棋盘 \(1^p,(n-1)^h\) 的 Schubert \(Z\) 多项式具有 \(n\) 个简单负根。这里 \(p,h\) 是任意非负整数，每个指定列集可取任意有限非负权，空集权一。每个选中高一列的可行非空组选列贡献除以 \(y\) 后，严格交错空板的 gamma 多项式。

证明把第一行标记按所选满高列的数量分成两个相接的范围。较稀的选择用实际 Jacobi 节点的全秩径向矩序，较密的选择用九层前缀与几何尾。[无短列的满高定理](full-height-gamma-interlacing.md) · [任意大秩的径向方法](../../../phase-ten/schubert/full-column-first-short-moment.md)

## 有限秩径向矩

写 \(n=2L+\epsilon,\ \epsilon\in\{0,1\},\ J=L+\epsilon\)。设 \(r>0\) 是归一对称 Jacobi 多项式 \(A_n=P_n^{(1,1)}/P_n^{(1,1)}(1)\) 的节点。以 \(U=1-r^2\) 记径向参数，并沿用[径向矩](../../../phase-ten/schubert/full-column-radial-moments.md#the-true-node-supplies-a-boundary-condition-for-the-moments)
\[
  \phi(s)={}_2F_1(-L,L+\epsilon+3/2;2;Us),\qquad
  \mu_j=-\frac{\int_0^1s^j\phi(s)\,ds}{(1-U)\phi'(1)},\qquad
  D_j=(L+j+1)(J+1/2-j).
\]
令 \(b_j=UD_j\mu_j,\ \nu_j=j(j+1)\mu_j\)。由 \(\phi(1)=0\) 和 Jacobi 方程分部积分，有
\[
             b_1=1,\qquad b_j=1-t_j b_{j-1}\ (2\le j\le J+1),
      \quad t_j=\frac{j(j-1)}{UD_{j-1}},\qquad \nu_j=1-b_{j+1}.
\tag{1}
\]

**矩序。** 在每个秩的每个正节点，\(b_1>b_2>\cdots>b_J>0>b_{J+1}\)，且 \(\nu_j\) 从 \(j=1\) 起严格递增为正，极限为 \(1/(1-U)\)。

对 \(j\ge J\)，式 (1) 的分部积分恒等式改写成
\[
   \nu_j=1+U a_j\nu_{j+1},\qquad
   a_j=\frac{(L+j+2)(j-J+1/2)}{(j+1)(j+2)} .
\tag{2}
\]
有 \(0<a_j<1\)，且 \(a_j\) 严格递增至一。事实上 \(1-a_j\) 的分子为 \((\epsilon+1/2)j+2+(L+2)(J-1/2)\)，分母为 \((j+1)(j+2)\)，随实 \(j\ge J\) 严格下降。对固定节点，\(\nu_j=O_r(j)\) 由积分直接得到，故 (2) 可反向迭代为正项级数
\[
                 \nu_j=\sum_{\ell\ge0} U^\ell\prod_{i=0}^{\ell-1}a_{j+i}.
\tag{3}
\]
逐项比较给出 \(j\ge J\) 的严格递增，几何级数控制极限。特别是 \(b_J>0>b_{J+1}\)。

以下取 \(n\ge3\)。记 \(p_j=(1+t_{j+1})^{-1}\) 及 \(p_0=1\)。现在在每个实际节点证明严格边界 \(p_J<b_J<p_{J-1}\)。左不等式由 \(\nu_J>1\) 立即得到。右不等式等价于
\[
     \nu_J < \frac{3n}{n+1}
                  \frac{J(J+1)}{J(J-1)+3Un/2}.
\tag{4}
\]
在中心与最接近中心的正节点之间，\((\sin\theta)^{3/2}A_n(\cos\theta)\) 的角方程可与频率 \(n+3/2\) 的常系数方程作 Sturm 比较。中央边界依奇偶性取零值或零导数，所以
\[
  r\ge\sin\!\left(\frac{\pi}{2(n+3/2)}\right)
     \ge\frac{\sqrt 2}{n+3/2}.
\]
最后一步由 \(\sin v\ge v(1-v^2/6)\)、\(3<\pi<\sqrt{10}\) 及 \(n+3/2\ge7/2\) 得到。因此 \(U\le1-8/(2n+3)^2\)。[Jacobi 角方程](../../../phase-nine/schubert/sturm-transfer.md#same-index-spectral-comparison)

对 \(J\ge7\)，式 (4) 右端至少为 \(3(1-1/(2J))(J+1)/(J+2)\ge52/21\)。在 (3) 中对 \(a_{J+i}\) 用 \((2i+1)/(J+i+1)\) 估计前六步，此后用一。于是
\[
  \nu_J \le \sum_{\ell=0}^5\prod_{i=0}^{\ell-1}\frac{2i+1}{J+i+1}
      +\frac{(4J+3)^2}{8}\prod_{i=0}^{5}\frac{2i+1}{J+i+1}
      \le \frac{487919}{219648}<9/4 .
\]
两项随 \(J\ge7\) 递减。对第二项，对数导数至多 \(2/(J+3/4)-6/(J+6)<0\)。对 \(J<7,\ n\ge3\)，将 \(U\) 换成上界 \(1-8/(2n+3)^2\)，在 (3) 保留前十二个乘积层之前的项，第十二层及以后用几何尾。以相同的 \(U\) 上界代入 (4) 右端，十个秩的严格差皆大于 \(11/100\)。[有理边界复算](check_full_height_first_short.py)

得到边界后，使用[径向矩的双端递推](../../../phase-ten/schubert/full-column-radial-moments.md#strict-monotonicity-of-the-finite-jacobi-node-moments)。具体地，\(q_j=p_{j-1}-p_j>0\)，以 \(T_1=1,\ T_j=t_2\cdots t_j\) 归一后，\(Q_j=q_j/T_j\) 先增后减，至多有两个相等的最高点。原比例检验在 \(L(L+\epsilon+3/2)>3\) 已成立，覆盖这里的 \(n\ge3\)。令 \(E_j=(b_j-p_j)/T_j\)，则 \(E_1=Q_1,\ E_j=Q_j-E_{j-1}\)。在严格增长部分从左迭代，在非增部分用 \(0<E_J<Q_J\) 从右迭代，故 \(E_j>0\)。式 (1) 给 \(b_j-b_{j+1}=(1+t_{j+1})(b_j-p_j)>0\) 对 \(j<J\) 成立。\(n=2\) 时 \(J=1\)，上面的正项尾与 \(b_1=1\) 直接给出结论。加上 (2) 的尾，矩序得证。

## 选择不超过半数时

选中高一列使第一个内部时刻必为正。写 \(m\) 为另外选中的满高列数，令 \(S_{n,m}^{[1]}\) 为这份固定选列贡献除以 \(y\) 的多项式。若 \(m\le L-1\) 且 \(n\ge3\)，[第一行标记的精确留数](../../../phase-ten/schubert/full-column-first-short-moment.md)表明其归一节点值为一个正因子乘以
\[
        \sum_{j=0}^{m}\frac{c_j^1}{(j+1)(j+2)}\,\nu_{j+1}.
\tag{5}
\]
该留数公式中的下降阶乘因子全为正，因而 \(c_j^1\) 只由一次式控制符号，随 \(j\) 至多从负向正转换一次。原公式 (4) 给出比较质量 \(\sum c_j^1/[(j+1)(j+2)]>0\)，其中 \(B=L+\epsilon+3/2>3\) 且两个终止 beta 积分均正。把递增的 \(\nu_{j+1}\) 在转换处替成公共值只会降低 (5)，所以 (5) 严格正。至此将此方法的秩门槛去掉。

## 选择至少半数时

写 \(N=n-2,\ p=N-m,\ \tau=p/N\)，取 \(p\le N/2\)。令 \(C(z)=1-1/M(z)=z+yz^2M(z)\)，其中 \(M\) 是普通 Motzkin 生成式。恰有 \(j\) 个内部零高度时刻、且时刻一为正的路径由 \((C-z)C^j=C^{j+1}-zC^j\) 给出。第一个回返块不能是单独的水平步。长标记可选位置为 \(N-j\) 个，故第 \(j\) 层乘 \(\binom{N-j}{m}\)。

沿用[半数选列的真节点记号](penultimate-half-selection.md#真节点上的精确层和)，在正节点 \(x\) 取 \(X=x^2\)，记 \(B_q,R_q,\omega_j^N,Q_{j,M}\) 如该处。由 \(C^{j+1}\) 和 \(zC^j\) 的两个秩展开，在归一 \(x^N/[\binom{N}{m}xA_{N+1}(x)]\) 下，剥离贡献的第 \(j\) 层精确为
\[
        K_j=\omega_j^N\left[(j+1)\mathbb E B_{Q_{j,N}}
                   - j\,\mathbb E B_{1+Q_{j-1,N-1}}\right].
\tag{6}
\]
\(j=0\) 时第二项置零。也可从系数核对，\([y^q]S_{n,m}^{[1]}\) 是对 \(0\le j\le p\) 求和
\[
 \frac{\binom{N-j}{m}\binom{N-j}{q}}{q+1}
       \left[(j+1)\binom{N-q}{q}-j\binom{N-1-q}{q}\right].
\tag{7}
\]
这里沿用[固定正时刻数的系数](selected-column-gamma-roots.md#factorization-of-the-coefficients)，秩 \(n-1\) 的内部零时刻恰少一个。

对 \(N\ge14\)，取 \(t=2p/N\)。把 \(\sum_{j=0}^{8}K_j-3/2\) 乘以
\[
                2^{16}\prod_{i=-1}^8(N-i)\prod_{i=0}^8(N-i)^2 .
\]
用半数稿的 \(B_q\) 递推和整数概率分子递推生成分子。第二个概率分母比同阶 \(2^jN^{\underline j}\) 少一个 \(2N\)，在公共分子中相应多乘 \(2N\)。以 \(N-14\) 展开秩，以 \(X,t\in[0,1]\) 的 Bernstein 基展开另外两维，全部 2349 个系数严格正，最小为 32768。因此前九层之和大于 \(3/2\)。整数 \(j>p\) 的层由下降阶乘正好置零。[系数证书](check_full_height_first_short.py)

对 \(9\le j\le p\)，有 \((B_q)_-\le qR_q\)、\(|B_q|\le(q+2)R_q\)。反向能量给第二个界，因为初始坐标归一为一，每步绝对值至多增加一。用半数稿的 \(R_{j+1}\omega_j^{N-1}\) 及其吸收均值因子的同一上界 \(C_N\tau^j\)，对 (6) 的负部求和得
\[
       \sum_{j\ge9}(K_j)_-
            \le C_N\sum_{j\ge9}j(j+3)\tau^j
            \le C_{14}\frac{33}{64}
            =\frac{357}{338}<\frac32.
\]
其中两套反向计数的期望分别至多 \(j(N-1)/[2(N-j)]\) 及 \((j-1)(N-1)/[2(N-j)]\)。前缀因此吸收整尾。对 \(N<14,\ n\ge3\)，从 (7) 生成多项式并按带符号余数链在真实空板全部负根上检验符号。秩三到十五的 104 个选择均通过。[真节点余数链](penultimate-three-four-node-signs.md#小秩与交错) · [精确复算](check_full_height_first_short.py)

两范围覆盖所有 \(0\le m\le n-2\)。\(n=2\) 的强制第一时刻贡献是 \(y\)，可直接核对。一个选列集至多使用一列高一列，故所需的全部贡献已覆盖。非负加权保留每个实际节点的严格向外符号。空板开隙和最右空板根至零的间隙给出全部简单负 gamma 根。换回 \(Z\) 变量，每枚 gamma 根给两枚负根，奇秩还给出简单根 \(-1\)。∎

~~~sh
python3 -B check_full_height_first_short.py
~~~
