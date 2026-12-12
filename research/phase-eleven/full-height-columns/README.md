# 满高板与相邻行

## Schubert 拟阵

**[全秩相邻行定理](schubert/all-ranks-arbitrary-row.md)** 给出任意宽矩形旧板接任意一行的严格交错，行差也严格交错旧行。[删横步的有限秩证明](schubert/direct-horizontal-descent.md)允许列权高于一，给出降阶判据所能保证的精确统一上界。[最高三种列高的共同交错](schubert/three-height-empty-interlacing.md)覆盖任意列数、任意非负选列集权，所有这样的板均由低一秩空板严格交错。[最高两种列高接任意一行](schubert/two-row-all-ranks.md)已在单位权下证明所有秩、宽度和延长列数的严格交错，因而最高三种列高任意混排均有简单负根。更一般列高的相邻行问题仍开放。

两列旧列均高 \(n-1\) 时，任意秩、任意非负单选与双选权重，追加含零、一或两个单元的末行后，相邻两行和行差均严格交错。双选权重可以独立指定。证明在主角区展开整数行列式，在端点角区用有理尾和与 Arb 外舍入证书。

双列都接近满高时得到解析推广。存在绝对常数 \(\eta>0,N\)，使 \(n\ge N\) 且 \((1-\eta)n\le H\le K<n\) 时，任意合法追加行仍严格交错。被截去的路径项在相邻秩之间相消，端点极限由二阶 Bessel 行列式控制。常数仍是存在性的，其余列高及一般多列板仍待处理。[双满高全秩证明](schubert/two-full-columns-row-extension.md) · [近满高解析证明](schubert/near-full-two-column-interlacing.md)

## 移位孤独跑者

在两份阈值构型中，58 人固定删除速度 \(2,116\)，81 人固定删除 \(86,160\)。再任删第三条轨迹并保持其余轨迹固定，所有 56 和 79 个构型均无法用三个任意互异的合法正整数速度及任意相位得到严格反例。速度上界由各构型的缺口推出，81 人有 135 组三相位区间通过端点筛选后逐一被连续覆盖条件排除。已知 80 人构型的正对照通过独立有理区间合并。新规模的严格反例仍待取得。[精确判定与回放](runner/three-slot-strict-tests.md)

## 有限域 Cayley 染色

四维线性范数在任意次数下的一般方向可由极化导数重建。任意四个共轭形式独立时，补集光滑就足以判定。证明通过从全一向量投影，控制发生额外奇点的子空间，并排除任意分裂为线性因子的竞争首项。

五次范数的四维情形对所有基域方向都能重建。额外奇点的方向由迹零二次曲面的平方像给出，恰有 \(q^2+(1+\chi(5))q+1\) 个。五个范数平面之外，每个平面至多含四个几何奇点。没有额外奇点时恰有十个平面达到上界，有额外奇点时恰有二十个。[极化恢复、例外计数与尖锐关联界](cayley/rank-four-norm-polars.md)

## Eulerian 矩阵平方

精确构造和根模证书已覆盖第 1 至 1800 行。每行有一个简单零根和简单负实非零根，去掉零根后相邻行严格交错。本轮从第 1500 行接续此前证书。已有渐近定理从 \(\log n\ge1200\) 起效，中间仍有空档。[连续认证与计算记录](eulerian/finite-1800.md)

本轮为本地证明稿与计算证书，尚无外部评阅。[成果题录](verification/results.jsonl) · [冻结范围](verification/scope.json) · [文件摘要](verification/SHA256SUMS)

固定任意秩和任意非空满高选列数，其 Motzkin–rook Gamma 贡献除以必有的 \(y\) 因子后只有简单负根。Laguerre 乘子表述同时覆盖一类选列数混合，包括指定一列必选、其余列权在 \(\{0\}\cup[1,\infty)\) 的情形。固定正高度内点数的去因子 Gamma 行在任意相邻秩严格交替。 [证明](schubert/selected-column-gamma-roots.md)

满高 Ferrers 板的整个加权 \(Z\) 多项式已闭合。任意秩、任意列数、任意非负选列集权和空集权一，均有与秩相等的简单负根。每个非空组除去 \(y\) 后严格交错空板 Gamma 多项式。 [全参数满高定理](schubert/full-height-gamma-interlacing.md)

满高板的每个 Gamma 根对每个独立列权的导数严格为正，零权处取右导数。整个 \(Z\) 的两支非中心根随增权远离 \(-1\)。固定满高选列数的贡献除去 \(y\) 后，根在每个空板间隙内随选列数严格右移。 [全秩根迁移定理](schubert/full-height-root-monotonicity.md)

共同高度 \(n-2\) 的任意指定非空列集也有全秩定理。其剥离 \(y\) 的 gamma 贡献始终仅有简单负根，每个根严格落在同序空板间隙的右端左侧。Chebyshev 第一类乘子把两条互相交错的 Laguerre 符号转成整族严格交错的 gamma 贡献。 [倒数第二行指定列定理](schubert/penultimate-selected-column-gamma-roots.md)

任意多满高列加至多两列 \(n-2\) 高列时，所有秩、任意非负选列集权下 \(Z\) 全为简单负根。任意宽度也允许纯 \(n-2\) 高选列的规模取 \(1,2,n-2\)。双列情形由实际 Jacobi 节点上的凹二次符号闭合。 [倒数第二行双列定理](schubert/penultimate-two-column-node-signs.md)

高度 \(n-2\) 的指定列集若选择至少 \(3(n-2)/4\) 列，或恰选 \(n-3\) 列，剥离贡献在每一秩都严格交错空板。连同一列、两列和任意满高选列，给出相应混排板在任意非负选列集权下 \(Z\) 的全秩实根定理。 [近满占用的全秩带](schubert/penultimate-near-maximal-selection.md)

纯 \(n-2\) 高选列规模为三列或四列时，也已在所有秩证明剥离 gamma 严格交错空板。任意多满高列加至多四列 \(n-2\) 高列，在任意非负选列集权下因此全部实根。 [三列与四列节点证明](schubert/penultimate-three-four-node-signs.md)

写 \(N=n-2\)。只要纯 \(n-2\) 高选列规模 \(m^5\ge16000N^4\)，剥离贡献即严格交错空板。固定密度下这是一个显式有限秩条件，可与已证明的全秩近满区并用。 [有效秩界](schubert/penultimate-effective-density.md)

纯 \(n-2\) 高选列规模为五列或六列时，也已证明任意秩下剥离 gamma 严格交错空板。任意多满高列与至多六列 \(n-2\) 高列因此可按任意非负选列集权混排。 [五列与六列全秩结果](schubert/penultimate-five-six-node-signs.md)

任意秩的纯 \(n-2\) 高选列规模七、八已闭合，任意多满高列加至多八列 \(n-2\) 高列皆有全实根。首节点证明另给出真实 Jacobi 节点的二阶有理窄带。 [七八列全秩定理](schubert/penultimate-seven-eight-node-signs.md)

纯 \(n-2\) 高选列规模九、十在全部秩的严格交错已证明。任意非负选列集权、至多十列倒数第二行高度与任意多满高列可以混用。首、次节点的全秩三阶有理窄带给出大秩证明。 [九十列定理](schubert/penultimate-nine-ten-node-signs.md)

两列高度各取 \(n-2,n-1\) 中的正值时，可再混用任意数量的高一与高二短列。任意非负指定选列集权下，整个 Schubert \(Z\) 有满秩个简单负根。闭合所需的六个物理短列节点符号已用精确 Bernstein 系数复算。 [近满双列与任意短列](schubert/double-near-full-with-short-columns.md)

固定倒数第二行选列规模时，真实 Jacobi 节点多项式的边缘极限给出一个显式 Bessel 截断多项式。其任一固定 Bessel 根邻域内有唯一简单根，根差具有精确首项常数、交替符号和二阶相对误差。 [边缘闭式与根差](schubert/penultimate-edge-polynomial.md)

写 \(N=n-2\)。新的显式全节点条件是 \(m^3\ge8\,000\,000N^2\)。借助角向衰减，固定选列比例下有效秩阈值对比例倒数的依赖由五次降为三次。 [立方有效秩界](schubert/penultimate-effective-density-angle.md)

倒数第二行高度的指定选列只要达到一半，就在所有秩严格交错空板。配合至多十列的闭合，\(n\le24\) 时满高与倒数第二行高度可不限列数混用，并允许任意非负选列集权。 [半数全秩定理](schubert/penultimate-half-selection.md)

指定倒数第二行高度的列达到三分之一时，剥离 gamma 在所有秩严格交错空板。配合已证的小规模，\(n\le35\) 时满高与倒数第二行高度可不限列数混用，允许任意非负选列集权。 [三分之一全秩定理](schubert/penultimate-third-selection.md)

棋盘 \(1^p,(n-1)^h\) 在全秩和任意非负选列集权下的 \(Z\) 已有满秩个简单负根。证明同时将实际 Jacobi 节点径向矩的严格序推广到全秩和全部矩阶。 [全秩高一列与满高列](schubert/full-height-first-short-at-all-ranks.md)

指定倒数第二行高度的选列达到四分之一时，剥离贡献在所有秩严格交错空板。配合已证的至多十列，\(n\le46\) 时两种最高列可不限列数混排，允许任意非负选列集权。 [四分之一全秩定理](schubert/penultimate-quarter-selection.md)

任意多满高列与高一、高二短列混用时，只要指定选列中的满高列数达到 \(\lceil(n-2)/2\rceil\)，所有物理短列组的剥离 gamma 在任意秩严格交错空板。另在 \(n\le15\) 对所有选列规模闭合。 [稠密满高与两种短列](schubert/full-height-dense-short-masks.md)

任意 \(m\ge32\) 个倒数第二行高列，在实际空板节点 \(\sqrt{1-x^2}\le m/(18N)\) 上有严格向外符号。\(m\ge72\) 即覆盖首节点，允许选列比例趋零。 [外端节点矩定理](schubert/penultimate-outer-node-moments.md)

任意秩，选中的倒数第二行高列达到 \(\lceil(n-2)/5\rceil\) 即严格交错空板。配合至多十列的结果，\(n\le57\) 的两种最高列可不限数量地加权混排。 [五分之一选列](schubert/penultimate-fifth-selection.md)

借助反向 Gegenbauer 权的精确方差，倒数第二行高度的外端真节点带扩大为 \(\sqrt{1-x^2}\le m/(8N)\)。它适用于所有合法 \(m\)，从 \(m=31\) 起保证首节点。 [八分之一外端带](schubert/penultimate-outer-node-refinement.md)

[倒数第二行六分之一选列](schubert/penultimate-sixth-selection.md)在所有秩证明，固定至少 \(\lceil(n-2)/6\rceil\) 个高度 \(n-2\) 的列时，剥离后的 gamma 严格交错空板。与至多十列的定理合并，两种最高列高在 \(n\le68\) 时可任意混排，且可赋任意非负的选列集权。

固定倒数第二行选列数 \(m\) 时，节点归一值在离端点的区域有显式主项 \(m(3+x^2)/4\)，误差控制到端点距离为秩平方倒数的尺度。结合 Bessel 矩，任意固定上限内的倒数第二行列与不限量满高列在充分大秩下可按选列集加权混排。[统一节点估计](schubert/penultimate-fixed-selection-eventual.md)

**最高两种列高的全秩定理。** 对任意 \(n\ge3\)，高 \(n-2\) 和 \(n-1\) 的列数均不限，指定选列集可赋任意非负权，空集权一。每个可行非空项剥离后严格交错空板，整个 \(Z\) 有 \(n\) 个简单负根。稀疏范围 \(n\ge69,\ 1\le m\le n/6\) 的反转损失严格小于满高向外商的四分之三。[全秩证明与定量 Abel 尾和](schubert/penultimate-all-ranks.md)

任意多满高列的任意合法末行扩张，行差 \([Z_{n+1}-(1+t)Z_n]/t\) 总有 \(n-1\) 个简单负根。行差 gamma 逐根严格位于低一秩空板根的左侧。另求出最高两种列高沿任意反向非负权射线保持满秩简单负根的精确阈值。[行差定理与锐利阈值](schubert/full-height-row-difference.md)

[全秩行间交错的一段充分条件](schubert/half-row-extension.md)允许满高板在新行任意延长，空集权一，获正权的非空选列集至少含 ⌊n/2⌋ 列。列数、选列集权彼此独立，允许任意多个规模混合。行差逐项比较还保留 1/32 与 1/8 的归一化余量。

**[宽满高板的全秩相邻行定理](schubert/wide-row-extension.md)。** 普通单位权棋盘的列数至少为 ⌊n/2⌋ 时，追加任意合法新行都有严格交错，行差也严格交错旧行。所有选列规模均计入。独立列权只需满足 ∑ min(1,wⱼ) ≥ (n−1)/2，更一般的选列集权有相同形式的充分条件。

[任意增长宽度的行间定理](schubert/unbounded-selection-interlacing.md)将满高旧板的宽度门槛降为一个与秩无关的绝对常数。更一般地，每个有正权的非空集合只要选列数超过绝对常数，或者独立列权的截断总和超过绝对常数，追加任意一行都得到严格交错。使用新行的权因子可对每个集合独立指定。常数尚未显式化。

[充分大秩的全宽度行间严格交错](schubert/eventual-uniform-row-interlacing.md)给出与列数和全部权重无关的统一起始秩。旧板满高，追加行任意，所有选列集及其使用新行的权因子均可独立指定。任意选列集权下的统一门槛尚未显式化。普通单位权已通过同时降阶覆盖全部秩。

[全秩矩形行间定理](schubert/all-ranks-rectangle-interlacing.md)消去了所有列一起延长时的起始秩。任意秩、任意宽度、任意独立列权 0≤wᵢ≤1，矩形旧行、新行、行差均有严格交错。更一般的权由移位二项式向量的非负组合给出。

[行差分量的根序定理](schubert/row-difference-root-order.md)证明强制首时刻为正的各分量在同一空板根隙内逐个右移，直到最后两个分量与空板重合。固定点处的分量比值只能由负转正。

**[满高旧板追加任意一行的全秩定理](schubert/all-ranks-arbitrary-row.md)** 覆盖所有秩 n≥2、所有宽度 W、所有延长列数 0≤e≤W。单位权及 [0,1] 内任意独立列权均有严格相邻行与行差交错。使用新行的权还可按集合包含关系不减。

[逐步计数复核](schubert/check_all_rank_rows.py)覆盖秩二至十二、宽零至八的每种追加行，并检验一族非等权非布尔行因子。

[两次追加行的修正项](schubert/two-terminal-root-order.md)引入连续参数 c，证明 c>N−1 的全部分量根序。c=N 时得到两个相邻强制时刻的贡献及第二行差分解。

[删一个横步的全秩证明](schubert/direct-horizontal-descent.md)只需一次降阶和两边的根序比较。若 r 为正权列数与 n−1 中较小者，r≥2 时允许每列权至 r/(r−1)，r≤1 时不设上界。常数对所用的权重比较判据锐利。

[两种最高列高与低一秩空板](schubert/two-height-empty-interlacing.md)证明所有选列集的剥离贡献根位均不超过低两秩空板，因而低一秩空板严格交错任意这样的旧行。

[连续追加两行](schubert/two-row-comparison.md)将第二行的全部延长方式归约到一对与第二次延长列数无关的多项式。起始秩 2 至 12、宽 1 至 8 的比较以整数余式链核对。

[两行延长中的二项式系数比](schubert/two-row-binomial-order.md)证明中间行剥离项的 Laguerre 展开权相对双强制系数严格递减，允许末段取负值。

[连续两次延长的全参数证明](schubert/two-row-all-ranks.md)通过同一个 Laguerre 多项式比较剥离项和双强制项，得到单位权下最高两种列高旧板接任意合法一行的严格交错。最高三种列高任意混排的简单负根性随之成立。[两种符号的独立复核](schubert/check_two_row_symbols.py)同时对照原始路径计数。

[三种列高的全秩加权定理](schubert/three-height-empty-interlacing.md)把三种最高列高的实根性推到每个选列集可任意独立赋非负权，并给出统一的低一秩空板交错。对最矮的一种列高，两个末时刻的递推在不同节点区间分别判号。仅有一根满高列时，可将剥离项写成三个 Laguerre 符号的非负组合。

[Jacobi 部分卷积的锐界](schubert/forced-prefix-convolution.md)证明每个真前缀在低一秩空板节点上的归一化比值均严格介于零和一之间，两端均最优。任意秩、任意长度的连续初段强制正时刻可按非负权混合，亦可与最高三种列高的选列集混合。

[删横步后的最佳放大倍数](schubert/sharp-common-descent.md)对由低一秩空板严格交错的行给出锐界 $1/(n-2)$。旧行沿用同一权重规则时，连续初段与满高板指定一列两族的精确倍数上限分别为 $(n-1+s)/(n-2)$ 和 $(n+W)/(n-2)$。

[任意高度的单列项](schubert/one-column-common-interlacing.md)与强制前缀、最高三种列高的可行项共享低一秩空板的严格交错。行权允许非负不增。连续参数 $-1\le s\le1$ 的一族行权有相邻行放大倍数锐界 $(n+s)/(n-2)$。

[任意选择头两个时刻，再选一列任意高度](schubert/initial-marks-free-height.md)的每一项都与低一秩空板严格交错。高二列的两种行选择现在能独立赋权。首时刻加一列的连续权族有相邻行放大锐界 $(n+h)/(n-2)$。

[任意多根高一至高三列，再加一根任意高度列](schubert/three-short-heights-and-one-free.md)在所有秩都由低一秩空板严格交错。选列集可以独立给非负权，末列允许非负不增行权。

[高度至多九的相邻秩定理](schubert/adjacent-nine.md)证明任意列数、独立非负选列集权在追加空行时的全秩严格交错。秩至多十的任意旧板都在范围内。
