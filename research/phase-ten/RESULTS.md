# 第十期研究

基线为本地研究提交 `d26de8113f17fb9dec1f26eafa6ba3633f131fcb`。[第九期结果及证明](../phase-nine/RESULTS.md)

## Schubert 棋盘

存在绝对整数 \(K_0\)，对所有 \(n>K\ge K_0\)、\(1\le H\le K\)，棋盘 \(1^p,2^q,H,K\) 在任意短列数量与独立非负列权下有恰好 \(n\) 个互异负根。两个 Bessel 积分已在每个真实节点、每个连续切点 \(0<X\le Y\le c\) 证明严格正。一个显式原函数给出 \(c\ge160\) 的统一估计，前五十个节点通过一套定向区间证书。仅第一个节点需要每单位 32 个小区间，其余用 8 个。此有限步骤在 Kanako 的 cgroup 峰值为 29,114,368 字节。[整板定理与量词](schubert/double-large-height.md) · [卷积原函数](schubert/incomplete-convolution.md) · [高频证明](schubert/fifty-interior-nodes.md) · [全部节点的证书](verification/all-bessel-triangles.json) · [解析复核](verification/schubert-endpoint-review.md) · [区间复核](verification/triangle-review.md)

对有界的较高列，\(K=3\) 有直接证明，已有 \(4\le K\le25\) 的全秩证书。\(K_0\) 目前是存在性截止，两个范围之间的衔接仍开放。有限 Jacobi 秩还得到精确的部分卷积公式，只需固定个数的 Gegenbauer 端值即可求一个切段。三段的一般形式可按最短间距求和。第 21 至 25 个高度增加了 823,888 项低秩节点符号。区间端值不够紧时，围绕同一根包围区间的中点作泰勒展开，全部通过，无须进一步二分。[有界高度证书](verification/bounded-double-heights.json) · [离散端值公式](schubert/finite-prefix-primitive.md) · [三段公式和适用边界](schubert/three-piece-endpoints.md)

对任意固定列数，所有长列都足够近满时，整板有 \(n\) 个互异负根。三条长列还允许首列低比例、末列至少固定正比例、中间列任意慢地增长。任意固定的自由商严格正的前缀都可反复添列。每一步选足够高的新列，结论就同时覆盖其上的全部秩。具体可从任意一个固定高度开始，也可从已核验的任意一对高度开始。不同步变化的连续添列阈值依赖已有前缀。[近满多列证明](schubert/many-flags.md) · [独立审查](verification/many-flags-review.md) · [三列的尺度衔接](schubert/three-separated-heights.md) · [反复添列定理](schubert/iterated-separated-flags.md) · [独立审查](verification/iterated-flags-review.md) · [有明确常数的有限秩角带](schubert/angular-two-cut.md) · [中心的 Catalan 分块](schubert/free-central-blocks.md)

自由极限中的双截断量现在有固定长度的端点公式。它在全部高度、所有角度 $0<\theta\le1/1000$ 下给出四种所需符号。有限秩还可把反转递推写成各项非负权重的相邻配对展开。当角度随秩接近谱端时，前缀各项可有不同符号。存在一个在整个谱区间非负的显式多项式，它在真实最大节点的反转泛函上取负值，排除了用正测度把有限秩直接平均为自由情形的路线。[自由端点](schubert/free-double-endpoints.md) · [小角证明](schubert/free-small-angle.md) · [独立复核](verification/free-double-review.md) · [反转泛函反例](schubert/reverse-chebyshev-measure.md)

## WT

给定充分小的自相关误差 \(\varepsilon=\|V*V-A\|_1+\|V*V-A\|_\infty\) 及任意有限 \(\tau>0\)，存在满足全部约束的窗口和确定性对称表，误差恰为 \(\varepsilon\)，支撑外一阶矩恰为 \(\tau\)。声明半径的最优量级为
\[
 \log(1/\varepsilon)+\log^+(1/\tau)+\tau/\varepsilon .
\]
固定这两个数，在全部归一化单偶窗口和全部可行表上取下确界，成本偏差的最优量级为 \(\Theta(\varepsilon^2+\tau)\)。下界控制误差的正尖峰和负凹陷。构造同时精确达到给定的误差和一阶矩。[精确处方与半径律](wt/prescribed-tail-radius.md) · [全体表成本下界](wt/uniform-cost-stability.md) · [独立复核](verification/uniform-cost-review.md)

第八期硬截窗的负凹陷可以用**同阶大小**的改动修好。将硬核半径记作 \(a\)，则有半径至多 \(2a+1\) 的完整可行窗，与硬截窗的 \(L^1+L^2\) 距离为 \(O(a^{-3/2}e^{-\rho a})\)，精确满足质量和能量条件。仅由原凹陷已知，任何半径上的正平方修复都需要该阶的 \(L^2\) 改动。最省支撑的放大倍数仍在 \([\rho/(\rho-d_+),2]\) 之间。对给定最终窗口半径 \(r\)，该族自相关误差为 \(\Theta(r^{-3/2}e^{-\rho r/2})\)，外区一阶矩和指定窗口的最优表成本均为 \(\Theta(r^{-1/2}e^{-\rho r/2})\)。紧支撑双峰的边缘按剩余长度衰减，外端符号用真实尾部的振荡控制。[锐利修复及完整证明](wt/optimal-cutoff-repair.md) · [独立复核](verification/tapered-peaks-review.md)

反向的新定理证明，对内区误差充分小的任意非负偶卷积平方，外区一阶矩至少为 \(e^{-(\rho-d)r}\)，其中 \(d>0\)。归一化完整 WT 表因而都满足 \(\Delta\ge c e^{-(\rho-d)r}\)，包括随机表。正性把损失直接传入一阶矩与成本。有符号平方在内区误差为 \(O(r^{-2})\) 时，其锐利绝对外矩为 \(r^{-1/2}e^{-\rho r}\)。正平方按单独半径优化的精确指数仍在 \(\rho/2\) 至 \(\rho-d\) 之间。[严格外区损失](wt/strict-exterior-loss.md) · [独立复核](verification/strict-exterior-review.md) · [有符号卷积平方下界](wt/adaptive-band-moment.md) · [频带审查](verification/band-limited-moment-review.md)

在有符号窗的总绝对外矩达到 $\exp(-\rho r+o(r))$ 时，每个比例区间 $[r,(1+\alpha)r]$ 内的负质量本身也有指数 $\rho$。另对非负对称单窗与任意允许的表，七项整数谱因子和三个有理切点给出成本至少 $8/9+7/20{,}000{,}000$。全部上下舍入都用有理数完成。[负质量的定位](wt/adaptive-band-moment.md) · [有理分离证明](wt/tilted-fourier-separator.md) · [精确回放](verification/fourier-tangents.log)

## Gamma 集合划分

第 14712、15105、15733、16769 行在阈值九的整行实根形状集合均不连通。第 14712 行在 \(\kappa=2333\pm10^{-8}\) 的整个闭区间有非实根。在第 15733 行，四个不相交参数盒各有一个横截二重根，另一个实标记把每个盒均置于整行非实区域的内部。加上该区域的全局边界，至少有六个不同的正临界形状。[四行证明与证书](ordered/smaller-disconnected.md) · [四次折叠及独立标记](ordered/small-row-folds.md)

记 \(d=\lfloor n/j\rfloor\ge2\)。若 \(j\ge(d+2)^{40d^2}\)，全部 \(0<\kappa\le1\) 都有 \(d\) 个简单负根。沿 \(d^3\log(d+2)=o(\log j)\) 的序列，结论最终同时覆盖所有正形状及普通极限。固定阈值的全阶结论和 \(\kappa=1\) 一般有序猜想仍开放。固定行反演公式还经第 48 行六个系数与独立递推直接核对。[统一证明](ordered/reciprocal-rod-gaps.md) · [独立审查](verification/gamma-proportional-review.md) · [反演公式](ordered/fixed-row-reversion.md) · [第 48 行回放](verification/row-reversion-48.json)

对所有 $j\ge2$，次数 $d=\lfloor n/j\rfloor\le3$ 的每一行在 $0<\kappa\le1$ 都有恰好 $d$ 个互异负根。由高阈值的全形状定理以及剩余有限行判别式的连续性，存在一个共同的 $\kappa_*>1$，使同一结论对全部 $0<\kappa<\kappa_*$ 成立。三次情形用两个无量纲系数比控制其判别式，两变量分别凹。小阈值的 779 个三次判别式在逆形状参数上所有系数均严格为正，所以这些行还覆盖全部形状和普通极限。[二次行](ordered/quadratic-all-cutoffs.md) · [三次行及参数范围](ordered/cubic-all-cutoffs.md) · [779 行证书](verification/gamma-cubic-small-all.json) · [独立复核](verification/gamma-cubic-all-review.md)

## 阈值四的采样不等式

\(p=7\) 的 \(10B(z)^2-A(z)C(z)>0\) 已覆盖全部允许行和全部根位，双标记的 \(p=8,9\) 也得到全阶交错。对 \(n\ge2006\)，证明控制外端、中间和内折区的实际根。之前的有限行用二进有理分离点衔接，其中第 10 至 2005 行按强度 10 重放了 501,994 个分离点。第 9 行的特例表明更强的 \(AC<0\) 条件可以失效。全阶证明仍使用鞍点积分。另有纯代数的双系数交错区域和唯一临界强度公式；一般阈值八、九之间的纯代数分界尚未建立。[全阶定理](elementary/all-rows.md) · [渐近起点审查](verification/effective-turan-review.md) · [代数参数域](elementary/two-coefficient-interlacing.md) · [分离点](verification/turan-separators.gz) · [回放范围与哈希](verification/turan-evidence.json)

## 第 18420 行 Lean

阈值九的原始无序集合划分多项式 $P_{18420}$ 已获端到端纯内核证明。在精确有理点 $t=-60293/125000$ 有 $P'(t)^2<P(t)P''(t)$，所以 $P_{18420}$ 在实数域上不能分裂。系数从带标签集合的非空块划分计数出发。Lean 将 288 个行区块、23 个乘子区块、46 个平方区块接到实际递推，传播全部 18420 个系数误差，再验证三个有理区间的最坏端点。两个最终定理在 Kanako 的 Lean 4.35.0 给出同一公理列表 `[propext, Classical.choice, Quot.sound]`。最终模块在已核验依赖上用时 1.07 秒，该次作业峰值 456,454,144 字节。[纯内核定理](lean/Row18420PureKernel.lean) · [完整证书推导](lean/true-jets.md) · [最终内核输出与分模块哈希](verification/lean-original-row.json) · [整数区块及哈希](verification/lean-all-blocks.json)
