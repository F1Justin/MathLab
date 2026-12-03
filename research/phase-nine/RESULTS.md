# 第八期之后的 MathLab 研究结果

本轮以第八期归档标注的研究提交 48457ced4426d5b3e2db0fe31da29bab92d1e0c2 为起点。主仓检出的公共基线为 529dca03680f98aca20f9e06b7ee059aa4e2dc5b。第八期材料从工作区的 package3 读取，归档核验清单中的 26 个源文件指纹已逐项比对。以下是工作区内的研究证明和交叉审查记录。

## Schubert 单长列与双长列

**单长列定理已覆盖全部允许的秩和高度。** 对棋盘 $1^p,2^q,H$，任意 $p,q$ 和独立非负列权下，$Z$ 多项式有 $n$ 个互异负根。最后一列还可采用任意非负、按行单调不增的权分布。第八期 $H=18,n=21$ 的辅助全区间反号点由实际节点上的严格正性解释。 [全高度定理与完整证明链](schubert/all-heights.md)

正交归一化将反向递推的扰动降到二阶，同序 Sturm 比较把端部节点与 $J_1$ 的零点配对，最大的节点另由对数凹性处理。余下第 2 至 16 个外侧节点，每个节点仅用一个连续倒数秩区间和 256 个前缀面板即覆盖全部允许高度。15 个节点中的最小归一化下界在第 7 个，大于 $0.07967$。 [连续证书](schubert/outer-continuum-certificate.md) · [节点 2 至 15 的实际记录](verification/outer-all.log) · [节点 16 的实际记录](verification/outer-pilot.log) · [前缀审查](verification/outer-continuum-review.md) · [积分与余项审查](verification/mehler-review.md)

双长列 $1^p,2^q,H,K$ 的混合项有明确的双切点容斥式。对于 $H,K\in\{n-3,n-2,n-1\}$ 的六种允许组合，所有秩和独立非负权均成立。另存在绝对常数 $c>0$，使充分大 $n$ 下所有 $1\le n-K\le n-H\le c\sqrt n$ 同时成立。后者包含随秩无界增长的两个端差。固定比例的双端差仍开放。 [全秩双列证明](schubert/two-flag-theorem.md) · [平方根端差证明与审查](verification/growing-deficits-review.md) · [独立路径核验](verification/check_mixed_excursions.py)

进一步，存在绝对常数 $L,\eta>0$，使所有 $L\le H\le\eta n$、$H\le K<n$ 的整板均有 $n$ 个互异负根。较高的一列可以达到 $n-1$，两列的高度比没有限制。等高处的 Bessel 积分为正，放长第二列时其偏导仍为正，固定三角域的严格下界大于 $0.22075$。第二列接近满高时，反射三段乘积将高阶项移回受控区间。常数 $L,\eta$ 的具体数值仍待确定。 [较短列受限、第二列任意的证明](schubert/one-small-double.md) · [双列连续极限](schubert/double-proportional.md) · [实际区间证书](verification/two-cut.log) · [积分审查](verification/two-cut-review.md) · [整板定理独立审查](verification/one-small-double-review.md)

对任意两高度，沿 $H\sin\theta\to\infty$ 的节点序列，四个混合节点商最终全为正。两高度均占秩的正比例时，大秩证明尚差有限频率边缘的两个显式 Bessel 三角积分的正性。若某积分取负，直接得到的是混合系数反号；要据此构造非实根棋盘还需另证。 [高频证明与两个待证积分](schubert/one-small-double.md#two-scalar-tests-for-macroscopic-cuts-at-finite-frequency)

## WT 的严格指数损失与完整可行构造

存在 $d>0$，对充分大的真实支撑半径 $r$，每个质量一、实偶、支撑于 $[-r,r]$ 且所有滞后上 $V*V\ge0$ 的窗口均满足 $\|V*V-A\|_1\ge e^{-(\rho-d)r}$。这排除了以 $O(e^{-\rho r}r^{-3/2})$ 修补直接截断并保留松弛指数的方案。约束通过端部交替 Laplace 矩限制了允许的谱相位。固定支撑下的截断修复还有直接的 $L^2$ 下界 $\Omega(e^{-\rho r}r^{-1/2})$。 [证明](wt/strict-loss.md) · [逐步独立审查](verification/gamma-review-wt.md)

对于每个 $0<\gamma<\rho/2$，构造了质量一、实际能量 $4/3$、实偶紧支撑且全滞后自相关非负的窗口。令 $\varepsilon=\|V*V-A\|_1+\|V*V-A\|_\infty$，并令 $T=\int_1^\infty s(V*V)(s)\,ds$。对每个满足构造定理假设的指定窗口，其最优表成本介于 $4T/3$ 与 $C(\varepsilon+T)$ 之间。把修正质量留在有界滞后处可同时实现 $\varepsilon\asymp T\asymp e^{-\gamma r}$ 和 $\Delta_{\rm opt}=\Theta(\varepsilon)$。同一指数下，把质量铺到距离与 $r$ 成正比的滞后，则 $\Delta_{\rm opt}=\Theta(\varepsilon\log(1/\varepsilon))$。 [一阶矩成本定理](wt/moment-cost.md) · [线性成本族](wt/localized-repair.md) · [独立审查](verification/localized-repair-review.md)

更新密度最近一对极点的留数各为一；规范窗口在这对极点的 Laplace 矩恰好消失。利用这项消去，线性成本族的两侧表函数满足全部覆盖条件，声明半径可取 $H=(2+\gamma/\rho)r-(\log r)/(2\rho)+O_\gamma(1)$。按声明半径衡量，每个严格小于 $\rho/5$ 的成本指数都可达到。最优窗口指数、联合最优表成本指数及下界中的最佳 $d$ 仍开放。 [有限宽构造](wt/renewal-radius.md) · [极点消去与对数项](wt/renewal-boundary-moment.md) · [覆盖审查](verification/renewal-radius-review.md)

对单个非负偶窗口，有限 Fourier 分离证书给出 $\alpha\beta>8/9+1/3{,}000{,}000$，是第八期加性间隙的 $20/9$ 倍。证书使用非负三角多项式的整数谱因子，并利用质量误差为零来联合约束各频率。 [有理证书](fourier/separation.md) · [独立审查](verification/circle-fourier-review.md)

## Gamma 相图

固定 $n=18420,j=9$，从无序端延续的原反例根对，在唯一的局部折叠
\[
  2349711.96337950700<\kappa_*<2349711.96337956222
\]
恢复为两个简单负根。临界标记在 $(-0.48265844242343247615,-0.48265844242343227614)$。跟踪圆盘内始终恰有两根，临界根重数恰为二。在这个参数的整个邻域，另一标记的 Laguerre 反号证书仍排除整行全实。还认证了 $\kappa$ 约为 625395.092836823 和 491206.373727098 的两处反向折叠。 [证明与区间](ordered/gamma-collisions.md) · [旋转网格独立核验](verification/schubert-review-gamma.md)

| 形状 $\kappa$ | 简单负根 | 非实共轭对 |
|---:|---:|---:|
| 1 | 2046 | 0 |
| 250,000 | 2002 | 22 |
| 1,000,000 | 2032 | 7 |
| 2,000,000 | 2040 | 3 |
| 2,349,700 | 2042 | 2 |
| 2,500,000 | 2040 | 3 |

这些根数来自无缓存重建的原始行、严格的实轴符号交替和不相交的复圆盘，次数相加恰为 2046。最后三行给出整行非实根对数的不单调性。相邻的第 18421 行还给出更强结论：全实形状集合不连通。它包含 $(0,2^{-4032}]$ 和 $[2^{3252},\infty)$，却排除了包含 2,000,000 的一个闭区间。第 18420 行全实形状集合本身有几个连通分支仍待确定。 [整行重建递推](ordered/finite-width-recurrence.md) · [第 18421 行的证明](ordered/disconnected-shapes.md)

对每个固定 $j$ 和有限行窗 $n\le M$，强混合极限为圆上长度 $j$ 的铺砌多项式。其严格 $j$ 步交错给出显式的整窗全实区间。对于 $j=9,M=18429$，改进界为 $0<\kappa\le2^{-75542535}$；对于单行 18420 和 18421，实轴探针把界改善到 $2^{-4032}$。全阈值、全阶的 $0<\kappa\le1$ 分类仍然开放。Schubr 的有序模型对应 $\kappa=1$，其全阶定理涵盖 $j=2,3,4$，其余两个主定理分别涵盖固定阈值的充分大阶，以及阈值与阶成正比的充分大阶。 [圆周极限与证明](ordered/strong-mixing.md) · [扰动界](ordered/disconnected-shapes.md) · [原论文逐节审读](ordered/schubr-audit.md)

比例阈值已有整行定理。给定 $\delta>0$ 和 $K<\infty$，阶数充分大时，所有 $j\ge\max(2,\delta n)$、所有 $0<\kappa\le K$ 的整行同时只有简单负根。形状可随阶数趋向零。连续极限是带位置权的硬杆配分函数；网格交错和正系数延迟微分方程排除极限重根。在 $0<\kappa\le1$ 上另有按次数上界定量的 $O(1/j)$ 系数估计。固定阈值和 $j\to\infty,\ j/n\to0$ 的一般形状分类仍开放。 [比例窗定理](ordered/proportional-cutoffs.md) · [定量转移](ordered/proportional-onset.md) · [独立审查](verification/proportional-cutoffs-review.md)

## 第 18420 行的内核证书

Lean 已把有限标签集上的实际分拆、标记块数与整数滚动递推连接起来，结论适用于每个 $n$。向外取整、分段归纳、二阶 Horner 以及从严格 Laguerre 反号推出不全实，均有可复用的核验定理。Gamma 的 256 个参数子区间，其整数 Horner 判定无需公理；把它应用于原 Gamma 行仍要提供解析系数和尾界。 [组合桥接与实际回放](lean/partition-replay.md) · [区间定理](lean/RowBoxes.lean) · [Gamma 判定](lean/GammaHorner.lean)

原反例另有两个完整的外部整数计算。在 $t=-60293/125000$，二者都给出 $(P')^2/(PP'')<38162/10^6$，且 $P,P''<0$。新的一维 EGF 残差证书只用 18,421 个系数和 79 段有理斜率，替代逐格写出 18,861,057 个区间。在 Kanako 生成并验证完整一维证书共 11.72 秒。实际分拆、多项式及任意阶标记导数的对应均已通过 Lean。具体第 18420 行的 79 个斜率段及 $2^{6839}$ 放大界的两项整数比较已由内核无公理核验。离原反例的无条件内核定理尚差具体残差卷积和三个末端包围与通用误差定理的拼接。 [标量证明与形式化范围](lean/scalar-certificate.md) · [原行整数运行](verification/scalar18420.log) · [导数桥接构建](verification/original-jet.log) · [无公理放大界](verification/amplification.log) · [独立二阶核验](verification/egf-residual-audit.json)

## 真实可达状态的 Turán 不等式

固定 $j\ge4$，令 $r=j-1$，$A=P_{n,j}$、$B=P_{n-r,j}$、$C=P_{n-2r,j}$。当 $n\to\infty$，
$$\sup_{\{t\le1:\ B(t)\ne0\}}\frac{A(t)C(t)}{B(t)^2}\longrightarrow 1.$$
因此每个固定 $\mu>1$ 在充分大的整行上均有 $\mu B^2-AC>0$，也包括 $B$ 的零点。阈值四 $p=7$ 的全部目标锚点取 $\mu=10,d=1$ 即得；结论同时涵盖每个 $d>0$ 的全部锚点。$\mu=1$ 在实际大强度锚点上会失败。证明还推出普通双标记模型在 $2r\le p<3r$ 条带上的最终严格交错。这个证明使用原论文的鞍点分析，尚缺可与已有 $n\le120$ 精确核验衔接的有效起点，以及全阶的初等证明。 [全半轴证明及双标记推论](elementary/uniform-turan.md) · [独立审查](verification/sampled-turan-review.md)

更强的 $AC<0$ 在最左侧正比例的根位对所有 $d>0$ 成立。对全部根位，该符号第一次失效的强度满足 $d_*(n,j)\sim n^{j-2}/[2(j-2)!]$；阈值四的首碰尺度为 $n^2/4$。 [正比例根位](elementary/positive-density-anchors.md) · [首碰证明](elementary/all-rank-anchors.md) · [独立的常数推导](elementary/first-contact.md)

本轮的独立审查指同次研究中采用不同推导或不同实现的内部复核。[审查记录](verification/primary-review.md) · [逐项复算入口](verification/replay.py) · [Kanako 运行约定](AGENTS.md)

Kanako 已在单核、2 GiB 内存、零交换上限下完成区间模块和 48 行组合递推回放。数值参数格判定的 kernel_tiles 与 terminal_boxes 的公理输出均为空。另已从真实集合划分证明任意实标记处的单变量递推和阶乘缩放；这两条定理的实际公理清单均为 propext、Classical.choice、Quot.sound。 [Kanako 区间构建](verification/kanako-lean48.log) · [标量定理与实际输出](verification/kanako-marked-scalar.log) · [第八期源文件核对](verification/phase-eight-source-check.json)
