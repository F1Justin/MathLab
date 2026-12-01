# 第十期研究

基线为本地研究提交 `d26de8113f17fb9dec1f26eafa6ba3633f131fcb`。[第九期结果及证明](../phase-nine/RESULTS.md)

## Schubert 棋盘

存在绝对整数 \(K_0\)，对所有 \(n>K\ge K_0\)、\(1\le H\le K\)，棋盘 \(1^p,2^q,H,K\) 在任意短列数量与独立非负列权下有恰好 \(n\) 个互异负根。两个 Bessel 积分已在每个真实节点、每个连续切点 \(0<X\le Y\le c\) 证明严格正。一个显式原函数给出 \(c\ge160\) 的统一估计，前五十个节点通过一套定向区间证书。仅第一个节点需要每单位 32 个小区间，其余用 8 个。此有限步骤在 Kanako 的 cgroup 峰值为 29,114,368 字节。[整板定理与量词](schubert/double-large-height.md) · [卷积原函数](schubert/incomplete-convolution.md) · [高频证明](schubert/fifty-interior-nodes.md) · [全部节点的证书](verification/all-bessel-triangles.json) · [解析复核](verification/schubert-endpoint-review.md) · [区间复核](verification/triangle-review.md)

对有界的较高列，\(K=3\) 有直接证明，已有 \(4\le K\le20\) 的全秩证书。\(K_0\) 目前是存在性截止，两个范围之间的衔接仍开放。有限 Jacobi 秩还得到精确的部分卷积公式，只需固定个数的 Gegenbauer 端值即可求一个切段。三段的一般形式可按最短间距求和。[有界高度证书](verification/bounded-double-heights.json) · [离散端值公式](schubert/finite-prefix-primitive.md) · [三段公式和适用边界](schubert/three-piece-endpoints.md)

对任意固定列数，所有长列都足够近满时，整板有 \(n\) 个互异负根。三条长列还允许首列低比例、末列至少固定正比例、中间列任意慢地增长。其余高度比例的全参数结论仍开放。[近满多列证明](schubert/many-flags.md) · [独立审查](verification/many-flags-review.md) · [三列的尺度衔接](schubert/three-separated-heights.md)

## WT

给定充分小的自相关误差 \(\varepsilon=\|V*V-A\|_1+\|V*V-A\|_\infty\) 及任意有限 \(\tau>0\)，存在满足全部约束的窗口和确定性对称表，误差恰为 \(\varepsilon\)，支撑外一阶矩恰为 \(\tau\)。声明半径的最优量级为
\[
 \log(1/\varepsilon)+\log^+(1/\tau)+\tau/\varepsilon .
\]
对构造的窗口，给定窗口的最优表成本为 \(\Theta(\varepsilon^2+\tau)\)。半径下界中的第二项来自目标 Fourier 变换的单零点，紧支撑窗口的卷积平方在复平面只有偶重零点。对于窗口半径 \(r\) 单独决定的最快逼近，目前可行速率为 \(O(r e^{-\rho r/2})\)，严格损失定理给出的指数上界为 \(\rho-d\)，精确指数仍开放。[双参数构造](wt/prescribed-tail-cost.md) · [精确处方与半径律](wt/prescribed-tail-radius.md) · [复零点下界](wt/complex-zero-moment.md) · [成本复核](verification/prescribed-tail-cost-review.md) · [半指数端点](wt/half-height-endpoint.md)

## Gamma 集合划分

第 14712、15105、15733、16769 行在阈值九的整行实根形状集合均不连通。第 14712 行在 \(\kappa=2333\pm10^{-8}\) 的整个闭区间有非实根。在第 15733 行，四个不相交参数盒各有一个横截二重根，另一个实标记把每个盒均置于整行非实区域的内部。加上该区域的全局边界，至少有六个不同的正临界形状。[四行证明与证书](ordered/smaller-disconnected.md) · [四次折叠及独立标记](ordered/small-row-folds.md)

记 \(d=\lfloor n/j\rfloor\ge2\)。若 \(j\ge(d+2)^{40d^2}\)，全部 \(0<\kappa\le1\) 都有 \(d\) 个简单负根。沿 \(d^3\log(d+2)=o(\log j)\) 的序列，结论最终同时覆盖所有正形状及普通极限。固定阈值的全阶结论和 \(\kappa=1\) 一般有序猜想仍开放。固定行反演公式还经第 48 行六个系数与独立递推直接核对。[统一证明](ordered/reciprocal-rod-gaps.md) · [独立审查](verification/gamma-proportional-review.md) · [反演公式](ordered/fixed-row-reversion.md) · [第 48 行回放](verification/row-reversion-48.json)

## 阈值四的采样不等式

\(p=7\) 的 \(10B(z)^2-A(z)C(z)>0\) 已覆盖全部允许行和全部根位，双标记的 \(p=8,9\) 也得到全阶交错。对 \(n\ge2006\)，证明控制外端、中间和内折区的实际根。之前的有限行用二进有理分离点衔接，其中第 10 至 2005 行按强度 10 重放了 501,994 个分离点。第 9 行的特例表明更强的 \(AC<0\) 条件可以失效。全阶证明仍使用鞍点积分。另有纯代数的双系数交错区域和唯一临界强度公式；一般阈值八、九之间的纯代数分界尚未建立。[全阶定理](elementary/all-rows.md) · [渐近起点审查](verification/effective-turan-review.md) · [代数参数域](elementary/two-coefficient-interlacing.md) · [分离点](verification/turan-separators.gz) · [回放范围与哈希](verification/turan-evidence.json)

## 第 18420 行 Lean

整数证书处理真实残差、半径余量及两次标记卷积，独立整数回放覆盖到第 18420 行。三个末端数值区间、整数输入精度和逐块回放使用纯内核计算；真实求导对应与末端布尔比较蕴含实数 Laguerre 反号已在 Kanako 实际构建。布尔证书用到 `propext`，实数推广使用 `propext, Classical.choice, Quot.sound`。分段证书和原始组合多项式之间的完整连接仍在进行。本目录的分块代数源码须按实际构建记录判断覆盖范围。[整数传播及独立回放](lean/true-jets.md) · [实数误差传播](lean/ScalarAssembly.lean) · [真实导数公理输出](verification/lean-original-jets.log) · [末端整数输出](verification/lean-terminals.log) · [实数末端输出](verification/lean-terminal-sound.log)
