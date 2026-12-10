# 全部内部删除比例的原点侧整段交错

**定理。** 固定任意紧区间 \([\alpha_-,\alpha_+]\subset(0,1)\)。存在 \(V_0>0\)，使充分大的 \(k\) 时，以下结论对 \(\alpha_-\le i/k\le\alpha_+\) 一致成立。

- 每列 \(A_{k,i}\) 在 \([-e^{-V_0},0)\) 内有 \(\Theta(k)\) 个负根，且该区间内的根全部简单。
- 将每列负根从原点起编号为 \(g_{i,1}>g_{i,2}>\cdots\)。对范围内相邻列 \(i,i+1\)，若 \(g_{i,j},g_{i,j+1}\in[-e^{-V_0},0)\)，则 \(g_{i,j}>g_{i+1,j}>g_{i,j+1}\)。
- 式 (5) 把[双鞍相位](interior-deletion-all-ratios.md#相位简单根及相邻列)与负根的实际序号对齐。该区间的根数为 \(-N\Im\Psi_+(\eta_+,V_0)/\pi+O(1)\)，其中 \(N=2k-i\)。

证明将[矩形双鞍](interior-deletion-all-ratios.md)推进到 \(V\) 随秩增长的区域，并与[全列 theta 带](all-columns-theta-interlacing.md)精确接合。

## 两主时间极点的一致分离

沿用 \(\lambda=i/N,\ x=-e^{-V},\ r=e^{2\eta}\)、\(B=V-\kappa(r,x)\)、\(B_\pm=B\pm\mathrm i\pi\)。令
\[
 D_1=\frac{11\pi^2}{10},\qquad
              V_0\le V\le V_{\max}=\sqrt{\frac{D_1N}{\log k}}.
\tag{1}
\]
所用 \(\eta\) 的正实驻点仍在一个固定紧区间。原 [Laplace 密度](interior-deletion-saddle.md#精确的-laplace-密度)在其窄复邻域对充分小的 \(\sqrt{-x}\) 一致，包括 \(\sqrt{-x}=0\)。因此 \(M(u)=m_0 u^{-1/2}+O(u^{1/2})\) 及 \(u\ge1\) 的次指数增长界，常数与 \(V\) 无关。这里与以下估计也在每个实 \(V\) 的 \(cV/N\) 复圆盘内成立。在正实 \(\eta\) 的窄邻域内可令 \(|\Im B|\le\pi/4\)，且 \(\Re B=V+O(1)\)，\(|B_\pm|\asymp V\)。

取[时间系数积分](interior-deletion-saddle.md#时间系数的两主波)，仍在 \(u=1\) 处分开。在 \(0\le u\le1\) 中，把 \(M(u)\) 换为 \(m_0u^{-1/2}\) 后，\(B_\pm\) 项的绝对误差至多
\[
 C |B_\pm|^{-N-1}\int_0^1 u^{1/2}(1+c_1u/V)^{-N-1}du
                   \le C |B_\pm|^{-N-1}(V/N)^{3/2}.
\]
因为 Beta 主项大小是 \(\asymp N^{-1/2}|B_\pm|^{-N-1/2}\)，所得相对误差为 \(O(V/N)\)。将 \(u^{-1/2}\) 主积分延至无穷的尾是指数小的相对误差。确实 \(|B_\pm+u|\ge |B_\pm|(1+c_1u/V)\) 对全体 \(u\ge0\) 成立，\(u\ge1\) 的一半分母幂给出 \(e^{-c_2N/V}\)，余下一半可用 Beta 积分。原积分的 \(u\ge1\) 部分直接在时间变量 \(U=e^\eta t\) 的半径 \(\Re B+1/2\) 上作 Cauchy 估计。它比 \(|B_\pm|\) 大固定正常数，故相对误差至多 \(C\sqrt{NV} e^{-c_3N/V}\)。

对 \(u\in[0,1]\) 的其他时间极点，令 \(R_3=\min(|B+3\mathrm i\pi|,|B-3\mathrm i\pi|)\)，\(R_1=\max(|B_+|,|B_-|)\)。则
\[
 R_3^2-R_1^2\ge6\pi^2,\qquad
              \log(R_3/R_1)\ge\frac{5\pi^2}{2V^2}
\]
对充分大 \(V_0\) 成立。第二式来自 \(R_1=V+O(1)\)。三次幂和
\(\sum_h |B+(2h+1)\mathrm i\pi|^{-3}=O(V^{-2})\) 由积分比较直接得到。每个其他极点的分母模随 \(u\ge0\) 增加，所以抽出 \(R_3^{-(N-2)}\) 后，整个余和至多 \(C R_3^{-N}\)。相对较小的主项，代价至多
\[
 C\sqrt{NV}\exp\!\left(-\frac{5\pi^2 N}{2V^2}\right)
        \le C k^{-3/2}.
\]
这里 (1) 使指数至少为 \((25/11)\log k\)，而 \(\sqrt{NV}=O(k^{3/4})\)。在 \(cV/N\) 复圆盘内，可用 \(\Re V\) 作同一估计，指数只改变 \(O(1)\)。

综上，原来的[时间系数双波式](interior-deletion-saddle.md#时间系数的两主波)有如下统一形式。
\[
 [t^N]\mathcal Q^+
 =\beta_N e^{N\eta}\sum_\pm B_\pm^{-N}A_\pm(1+O(V/N))
     +\mathcal E_N,\qquad
 |\mathcal E_N|\le C\beta_N |e^\eta|^N V^{-1/2}R_1^{-N} k^{-3/2}.
\tag{2}
\]
两支 \(O(V/N)\) 是分别来自短积分的解析函数。\(A_\pm=C_rm_0B_\pm^{-1/2}\asymp V^{-1/2}\) 的模估计和相对 \(\eta\) 导数界也一致。

## 移动标记鞍和导数

沿[矩形轮廓](interior-deletion-all-ratios.md#右边驻点与另外三边的余量)，远边的指数差由删除比例紧区间决定，与 \(V\) 无关。其粗界只损失 \(O(N/V)\) 的指数，仍可用固定 \(V_0\) 吸收。右边窄邻域对
\(\Psi_\pm(\eta)=\eta-\log B_\pm-\lambda\log(2\sinh\eta)\)
的鞍分析亦统一，因为二阶导数复实部有固定正下界，且所需高阶导数有界。振幅 \(A_\pm\) 比固定区间多出 \(V^{-1/2}\)，相对导数仍有界。式 (2) 中各支余项乘自己的高斯核积分，仍为 \(O(V/N)\) 的相对误差。其他时间极点的余项也可同样用两支之一的指数界积分，损失至多 \(O(k^{-3/2})\)。

令 \(\eta_\pm\) 为两驻点，\(Q_\pm=\Psi_\pm''(\eta_\pm)\)，
\(U_\pm=A_\pm(\eta_\pm,V)\coth\eta_\pm/\sqrt{Q_\pm}\)。
乘回正负两波系数相等的因子后得到
\[
 [t^Nw^i]\mathcal Q
 =\frac{4\beta_N}{\sqrt{2\pi N}}|U_+|e^{N\Re\Psi_+(\eta_+)}
       \bigl(\cos\Phi_{k,i}(V)+\epsilon_{k,i}(V)\bigr),
 \qquad
 \Phi_{k,i}=N\Im\Psi_+(\eta_+)+\arg U_+ ,
\tag{3}
\]
其中 \(|\epsilon_{k,i}|\le C(V/N+k^{-3/2})=o(1/V)\)。

还可取 \(|\epsilon_{k,i}'|\le C\) 一致成立。事实上在 \(cV/N\) 的复圆盘中，\(\partial_V\eta_\pm=O(V^{-2})\)，由驻点方程直接求导得出。故两支局部竖线各只需移动 \(O(1/(NV))\)。连接线仍指数小，余项及远边保留原轮廓。两主指数的 \(V\) 导数为 \(O(1/V)\)，所以主振幅的解析延拓在此圆盘内只变化有界倍数。将 \(O(V/N+k^{-3/2})\) 的解析误差在该圆盘上用 Cauchy 公式即得所述导数界。此处解析归一化用两波指数的平均和 \(\sqrt{U_+U_-}\)，在实轴取正。

驻点条件和 \(\kappa_V=O(e^{-V})\) 给出
\[
                 \Phi_{k,i}'=N(\pi/V^2+O(V^{-3}))+O(V^{-1}).
\]
其中振幅相位导数的界由 \(\partial_V\log B_+=O(V^{-1})\)、\(\partial_V\eta_+=O(V^{-2})\) 及其余振幅因子在 \(\sqrt{-x}=0\) 邻域全纯得到。相邻列相位差是 \(\pi/V+O(V^{-2})+O(1/k)\)。该计算沿 \(N=2k-i\) 变化，驻点指数的 \(i\) 导数为 \(\log B_+-\eta_+-\log(2\sinh\eta_+)\)，而振幅对 \(\lambda\) 的对数导数一致有界。由于 \(N/V^2\) 至少为 \(\log k/D_1\)，归一化余弦在各个半整数相位节点附近只穿越一次，所有这些根简单。相邻相位差严格介于 \(0,\pi\) 内，且离零的余量 \(\asymp1/V\) 支配 (3) 的相位误差，逐间隙给出严格交错。

## 与原点带的编号一致

取 \(\pi^2<D_0<D_1\)，令 \(J_i=\lfloor\sqrt{N\log k/D_0}\rfloor\)。由[全列 theta 带的尺度估计](all-columns-theta-interlacing.md#实际尺度与-theta-局部式)，其末端两个根 \(j=J_i,J_i+1\) 满足
\[
 V(g_{i,j})=N\log(1+1/j)+b_\alpha
                    +O(1/j+j/k+k^{-\nu}),\qquad
 b_\alpha=1-\int_0^1\log(1+(1-\alpha)t)\,dt,
 \quad \alpha=i/k.
\tag{4}
\]
特别地 \(V(g_{i,j})=(1+o(1))\sqrt{D_0N/\log k}\)，严格落在 (1) 内，也落在 \(i+1\) 列的移动范围内。两段至少共用一个实际相邻根间隙，所以从零起一直到 \(x=-e^{-V_0}\) 没有漏掉负根或相邻间隙。

还可求出重叠处的绝对相位。令 \(\eta_0=\operatorname{arctanh}\lambda\)，则 \(r_0=e^{2\eta_0}=1/(1-\alpha)\)。由 \(\kappa_0(r)=2+(r+1)\log(r/(r+1))\) 直接算得 \(\kappa_0(r_0)=b_\alpha\)。把 \(B_+\) 内的 \(\mathrm i\pi\) 去掉，得到一个实驻点 \(\eta_{\rm r}=\eta_0+O(V^{-1})\)，而 \(\eta_+-\eta_{\rm r}=O(V^{-2})\)。在 \(\eta_{\rm r}\) 处，\(\Psi_+\) 的虚部是
\(-\arctan(\pi/(V-\kappa(\eta_{\rm r},x)))\)。换到 \(\eta_+\) 对驻点值只产生 \(O(V^{-4})\) 的误差，因为原导数为 \(O(V^{-2})\)，位移也为 \(O(V^{-2})\)。又有 \(\kappa(\eta_{\rm r},x)=b_\alpha+O(V^{-1})\)，故
\[
 \Im\Psi_+(\eta_+,V)=-\frac{\pi}{V-b_\alpha}+O(V^{-3}),\qquad
                                  \arg U_+=O(V^{-1}).
\]
将 (4) 代入。对 \(j=J_i,J_i+1\)，\(V-b_\alpha=N/j-N/(2j^2)+o(1/\log k)\)，于是 \(N/(V-b_\alpha)=j+1/2+o(1)\)，且 \(N/V^3=o(1)\)。这给出
\[
              \Phi_{k,i}(V(g_{i,j}))=-\pi(j+1/2)+o(1).
\tag{5}
\]

通向 \(V_0\) 的过程中，(3) 保证每个完整相位节点恰有一根，因此移动区域内的相位节点 \(-\pi(j+1/2)\) 对应同序号的实际负根 \(g_{i,j}\)，误差如 (3)。相邻列在同一间隙跨过的正是下一列的同序节点。整数端点的取舍至多产生有界误差，所以区间根数为 \(-N\Im\Psi_+(\eta_+,V_0)/\pi+O(1)\)。∎
