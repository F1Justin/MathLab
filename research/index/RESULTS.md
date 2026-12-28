# 成果总表

此版逐项登记 1109 条定理、有限证书或严格障碍。每条记录以稳定标识关联原始材料、证明状态、发行和优先权。[机器可读台账](results.jsonl) · [原文定位](source-statements.jsonl) · [发行状态](../phase-eleven/closeout/2026-12-12.md)

## 加权 Motzkin 游径严格向右交错的五个必要秩

[论文](../../papers/editions/motzkin-threshold/motzkin-threshold.pdf) · [GitHub v1.0.0](https://github.com/F1Justin/MathLab/releases/tag/motzkin-threshold-v1.0.0) · [Lean 定理对照](../../papers/editions/motzkin-threshold/lean/VERIFICATION.md) · [核验记录](../../papers/editions/motzkin-threshold/lean/logs/build.log)

### ML12-SC06

[定理 1](../../papers/editions/motzkin-threshold/motzkin-threshold.tex#L101) 给 Motzkin 游径在第一、二步后为正的高度分别加权 $p,q\ge0$。无联合奖励时，所有 $n\ge3$ 的正根都与同秩自由多项式的正根严格向右交错，当且仅当 $p>cq$。这里 $c=25(1-5r^2)/44$，$r$ 是 $P_{12}^{(1,1)}$ 的最小正根，且 $0.5296<c<0.53$。只检查第 12 秩就足够。

### ML12-SC07

[定理 2](../../papers/editions/motzkin-threshold/motzkin-threshold.tex#L136) 若前两步后高度都为正时另加 $h\ge0$，只须检查 $4,6,8,10,12$ 五个秩的线性不等式。每个秩都能成为所有 $n\ge3$ 中唯一失效的一项。对 $q>0$，随着 $h/q$ 增大，决定边界的秩依次为 $12,10,8,6,4$。

[前作定理 1](https://hexagonmath.org/pdf/2612.00305v1#page=2) 已覆盖行权不递增且非零的情形，固定秩的节点公式由该文的[表 (5)](https://hexagonmath.org/pdf/2612.00305v1#page=3) 直接推出。这里比较的是同一秩的正根。稿件、推导与形式化均由 AI 完成，发行时未经独立人工核验。

## 独立集多项式的稳定代换与诱导路判据

[论文](../../papers/editions/induced-paths/induced-paths.pdf) · [GitHub v1.0.0](https://github.com/F1Justin/MathLab/releases/tag/induced-paths-v1.0.0) · [Zenodo](https://doi.org/10.5281/zenodo.25676468) · [发行记录](induced-paths/README.md) · [Lean 定理对照](../../papers/editions/induced-paths/lean/VERIFICATION.md) · [核验记录](../../papers/editions/induced-paths/lean/logs/build.log)

### ML12-HU42

[定理 1](../../papers/editions/induced-paths/induced-paths.tex#L98) 在每个顶点代入非零、系数非负的一次齐次式。任意正权重下都稳定，当且仅当图无诱导爪且满足以下判据。把各行归一到和为一，在任一诱导路上，取两条序号奇偶性不同的边。除非至少一条退化为点，它们的行向量线段必须共线且相对内部不交。

### ML12-HU43

[定理 2](../../papers/editions/induced-paths/induced-paths.tex#L120) 在无爪图上固定顶点符号。任意正的权重大小都只给出实根，当且仅当每条诱导路上的所有变号边有相同的序号奇偶性。

### ML12-HU44

[推论 3](../../papers/editions/induced-paths/induced-paths.tex#L443) 归一化后的行向量两两不同时，每个非完全连通分支上的行向量必须共线，且沿直线的排序满足如下条件。若 $i<j<k$ 且 $ik$ 为边，则 $ij,jk$ 也都是边。恰好具有这种顶点序的图允许两两不成比例的稳定代换，两个变量已经足够。

[Leake 和 Ryder](https://arxiv.org/pdf/1610.00805#page=10) 给出了各行相互成比例及各顶点使用独立变量的两端情形。固定权重时，齐次化前后的稳定性等价也来自 [Borcea、Brändén 和 Liggett 的定理 4.5](https://arxiv.org/pdf/0707.2340#page=23)。稿件、推导与形式化均由 AI 完成，发行时未经独立人工核验。

## 正单形余维二投影的最大体积

[论文](../../papers/editions/simplex-projections/simplex-projections.pdf) · [GitHub v1.0.1](https://github.com/F1Justin/MathLab/releases/tag/simplex-projections-v1.0.1) · [Zenodo](https://doi.org/10.5281/zenodo.25713505) · [Hexagon 2612.09050v2](https://hexagonmath.org/2612.09050v2) · [发行记录](simplex-projections/README.md) · [Lean 定理对照](../../papers/editions/simplex-projections/lean/VERIFICATION.md) · [构建记录](../../papers/editions/simplex-projections/lean/logs/build.log) · [六内核重放](../../papers/editions/simplex-projections/lean/logs/recheck.log)

[Zi-Ning Ye 第 1 节](https://doi.org/10.5281/zenodo.25595337) 和 [Lluis Eriksson 定理 1.5](https://doi.org/10.5281/zenodo.25650988) 已给出相同的最大值及全部取等子空间。两篇预印本均早于本稿首版。修订版补引两文，并在[第 7 节](../../papers/editions/simplex-projections/simplex-projections.pdf#page=6)逐式对照谱参数。各项定理、证明和 Lean 源码保持不变。

### ML12-GE30

[定理 1](../../papers/editions/simplex-projections/simplex-projections.tex#L101) 设正单形有 $N\ge4$ 个顶点，边长为 $\sqrt2$，$d=N-3$。将 $N$ 尽可能平分为三个正整数 $a,b,c$，则投影到 $d$ 维子空间的最大体积为 $\sqrt{abc}/d!$。所有取等子空间都可由这样的三分给出，每一组的坐标和分别为零。

### ML12-GE31

[定理 2](../../papers/editions/simplex-projections/simplex-projections.tex#L121) 设奇数 $m\ge3$，环上 $m$ 个正整数权重 $\beta_j$ 之和为 $N$，$W_N=abc$。若 $z_{j+2}-z_j=-\mathrm i\tau\beta_j z_{j+1}$ 有非零周期解且 $\tau>0$，则 $\tau\ge\sqrt{N/W_N}$。等号成立当且仅当 $m=3$ 且三个权重平衡。

Ye 第 3–5 节的最小正参数 $t_0$ 控制所有正参数，包含总权重为 3 的情形。调整顶点顺序后，Eriksson 定理 1.3(d)、1.4(d) 的矩阵范数为 $1/(N t_0)$。两文的降阶保留总权重。本稿引理 2 在迹为零的条件下将五个转移矩阵缩为三个，式 (7)–(9) 给出总量下降的定量估计。

### ML12-GE38

[推论 1](../../papers/editions/simplex-projections/simplex-projections.tex#L482) 按奇数间距选取顶点构成的多项式，其每个复根 $r$ 都是纯虚数，且 $|r|\le\sqrt{W_N/N}$。等号恰在 $m=3$ 且三个权重平衡时成立。Ye 第 3 节的带符号迹为 $F(t)=(-1)^k t^m g(\mathrm i/t)$，其中 $m=2k+1$。结合第 4–5 节可得同一结论。Eriksson 以矩阵范数陈述谱界。

[Filliman 的定理 6(d)](https://www.ams.org/journals/tran/1990-317-02/S0002-9947-1990-0989573-6/S0002-9947-1990-0989573-6.pdf#page=9) 已包含单形维数不超过 8 的情形。最小体积问题另见 [Zhou](https://arxiv.org/abs/2612.37348v1)。稿件、推导与形式化均由 AI 完成，发行时未经独立人工核验。

## 极大反链的最小 Lubell 权

[论文](../../papers/editions/lubell-weight/lubell-weight.pdf) · [GitHub v1.0.0](https://github.com/F1Justin/MathLab/releases/tag/lubell-weight-v1.0.0) · [Zenodo](https://doi.org/10.5281/zenodo.25675303) · [发行记录](lubell-weight/README.md) · [Lean 定理对照](../../papers/editions/lubell-weight/lean/VERIFICATION.md) · [六个内核的重放记录](../../papers/editions/lubell-weight/lean/logs/build.log)

### ML12-AC01

[定理 1](../../papers/editions/lubell-weight/lubell-weight.tex#L69) 对完整布尔格给出每个 $1\le r\le n$ 的有限上界及显式取整下界。极大反链最小权为 $2^{-n/2+O(\log n)}$，其 $n$ 次方根趋于 $1/\sqrt2$。这回答了 [Horn、Paprzycki 和 Walsh 第 6 节的问题 1、2](https://arxiv.org/pdf/2612.22488v1#page=21)。下界沿用原作者的中间层计数。

### ML12-AC02

[定理 3](../../papers/editions/lubell-weight/lubell-weight.tex#L131) 要求反链对取补封闭，极限值保持不变。构造中的下层集合两两交于奇数个点，每个集合至多含 $d+1$ 个点，$2d+1$ 为严格小于 $n$ 的最大奇数。子空间的关联概率见 [Rains 和 Sloane 的定理 37 证明](https://arxiv.org/pdf/math/0208001#page=77)。

[2026 年 12 月 26 日的公开笔记](https://github.com/F1Justin/MathLab/blob/235d3d93a17ec1c4b5d8c86de36e565acc70411d/research/phase-twelve/antichains/proof.md)已给出两种构造。稿件、推导与形式化均由 AI 完成，发行时未经独立人工核验。

## Erdős #66 的全序列对数极限

[论文](../../papers/editions/erdos-66-limit/erdos-66-limit.pdf) · [GitHub v1.0.0](https://github.com/F1Justin/MathLab/releases/tag/erdos-66-limit-v1.0.0) · [Zenodo](https://doi.org/10.5281/zenodo.25121854) · [Hexagon v1](https://hexagonmath.org/2612.01527v1) · [Lean 核验](../../papers/editions/erdos-66-limit/lean/VERIFICATION.md) · [构建与公理输出](../../papers/editions/erdos-66-limit/lean/logs/build.log)

[MathLab 前稿](../../papers/editions/erdos-66/erdos-66.tex#L333)对所有充分大的整数给出对数阶界，在一列长区间上给出预设渐近式。Astronage 的[次对数构造](https://hexagonmath.org/pdf/2612.00888v1)给出零极限。[Conjectures.io](https://conjectures.io/results/dd63ba31-a22e-425a-a036-5f8318fd39ee) 于 2026 年 12 月 11 日（UTC）记录了 JenW1N 较早的 Lean 验证，公开目标是存在非零极限。本稿不主张优先权。

### ML-ERDOS66-PRESCRIBED-LOG-LIMIT

[定理 1](../../papers/editions/erdos-66-limit/erdos-66-limit.tex#L57) 对每个预先给定的实数 $c>0$，存在一个无限正整数集 $A$，使 $r_A(n)/\log n\to c$ 沿全部整数成立。$r_A(n)$ 计有序对，对角项计一次。

[Lean 主定理](../../papers/editions/erdos-66-limit/lean/Erdos66.lean#L20)用有限概率空间和紧致性选出同一个集合。取 $c=1$ 得到 [Formal Conjectures 原题](../../papers/editions/erdos-66-limit/lean/FormalConjectures/ErdosProblems/66.lean#L52)。取有序极限 $2c$，则[两种无序计数](../../papers/editions/erdos-66-limit/erdos-66-limit.tex#L1340) $a\le b$ 和 $a<b$ 除以 $\log n$ 后的极限均为 $c$。

[Formal Conjectures #12152](https://github.com/google-deepmind/formal-conjectures/pull/12152) 截至 2026 年 12 月 28 日仍未合并。[12 月 27 日的批准记录](https://github.com/google-deepmind/formal-conjectures/pull/12152#pullrequestreview-6521339542)核对了两个命题与 Palomar 回执、对角项只计一次的有序计数，以及取 $c=1$ 的推论。

### ML-ERDOS66-SYMMETRIC-RATIO-COLORING

[引理 2](../../papers/editions/erdos-66-limit/erdos-66-limit.tex#L135-L152) 固定整数 $k\ge2$ 和有限组非零实代数比值，每组首项为 $1$，组内各比值的平方是互异正有理数。对这些平方均可约化为非零平方的充分大素数 $p$，存在一种使用 $O(p^{1/k^2})$ 种颜色的染色。对每组比值的任意模平方根选择、任意 $t\in\mathbb F_p$ 和 $z\in\mathbb F_p^\times$，同色的对称点对 $t\pm r_i z$ 少于 $k$ 对。[Lean 证明](../../papers/editions/erdos-66-limit/lean/Erdos66/AlgebraSymmetry.lean#L105)

### ML-ERDOS66-WEIGHTED-PREFIX-PROJECTION

[引理 3](../../papers/editions/erdos-66-limit/erdos-66-limit.tex#L265-L286) 固定 $C\ge1$，取充分大素数 $p$。在 $V=(\mathbb F_p^2)^{16}$ 的各坐标平面中各取一个集合，每个集合至多有 $Cp$ 个点，每条仿射直线与相应集合至多交于 $C$ 点。在 $V$ 上给定至多 $(\log p)^6$ 个非负权重，单点值至多 $C$，总质量各至多 $Cp^{16}$。可选同一个可逆线性映射和一组依赖前缀的平移，使全部权重、全部目标的筛后质量均为 $O_C((\log p)^3)$。[Lean 证明](../../papers/editions/erdos-66-limit/lean/Erdos66/RemoteProjectionBound.lean#L131)

### ML-ERDOS66-FINITE-DIGIT-FEW-LISTS

[命题 4](../../papers/editions/erdos-66-limit/erdos-66-limit.tex#L371-L413) 固定 $0<\delta<1/2$。对每个充分大的 $Q$ 和至多 $(\log Q)^5$ 个给定测试集，可选带标签的数字集 $D$。其循环表示数在均值 $\lambda=|D|^2/Q\in[1,C_\delta]$ 的相对误差 $\delta$ 内。标签与进位组成的多重集至多有 $Q^\delta$ 种。固定和的剩余类后，标签对决定进位，每项重数至多 $2^{16}$，重复项总质量至多 $\delta\lambda$。同一构造还满足每个测试集及各标签类的[混合计数界](../../papers/editions/erdos-66-limit/lean/Erdos66/Factory.lean#L16)。[Lean 证明](../../papers/editions/erdos-66-limit/lean/Erdos66/Construction.lean#L17)

## 2026 年 12 月 12 日发行定位

[九份定版、每稿复核范围与平台状态](../phase-eleven/closeout/2026-12-12.md) · [七份初版](../phase-eleven/closeout/publications.md)。沿用既有定理编号。Erdős #30、#64 增补 13 项，初版定理的行号已移至 v2，原始行号仍可在机器台账中查询。下表列出主要结论。技术底稿的更强变形以论文所列假设为限。

| 论文 | 主要结论及原文定位 |
|---|---|
| [大块集合划分零点 v1](https://doi.org/10.5281/zenodo.25117011) | [GAMMA-ORDERED-ALL-ROWS](#ml-gamma-ordered-all-rows) · [GAMMA-UNIT-ALL-ROWS](#ml-gamma-unit-all-rows) · [PART-FIRST-ARC-CUTOFF](#ml-part-first-arc-cutoff) · [PART-CRITICAL-JOINT-LAW](#ml-part-critical-joint-law) · [PART-CRITICAL-REAL-FRACTION](#ml-part-critical-real-fraction) · [PART-GAMMA-PHYSICAL](#ml-part-gamma-physical) · [PART-LEAN-ROUNDED-RANGE](#ml-part-lean-rounded-range) |
| [Jacobi–Stirling 下降多项式 v2](https://doi.org/10.5281/zenodo.25117280) | [GLZ-EVENTUAL-ALL-COLUMN-INTERLACING](#ml-glz-eventual-all-column-interlacing) · [GLZ-THIRD-RETAINED-ALL-K](#ml-glz-third-retained-all-k) · [GLZ-FOURTH-RETAINED-ALL-K](#ml-glz-fourth-retained-all-k) · [GLZ-FOURTH-ADJACENT-NEWTON-SHARP](#ml-glz-fourth-adjacent-newton-sharp) · [GLZ-DIAGONAL-GAMMA-SHARP](#ml-glz-diagonal-gamma-sharp) · [GLZ-BINARY-MARKERS-UNSTABLE-14](#ml-glz-binary-markers-unstable-14) · [GLZ-DIAGONAL-BEZOUT-15](#ml-glz-diagonal-bezout-15) |
| [Schubert 拟阵相邻秩交错 v1](https://doi.org/10.5281/zenodo.25117695) | [SCHUBERT-ALL-RANK-RECTANGLE-INTERLACING](#ml-schubert-all-rank-rectangle-interlacing) · [SCHUBERT-ALL-RANK-ARBITRARY-ROW](#ml-schubert-all-rank-arbitrary-row) · [SCHUBERT-TWO-ROW-ALL-RANKS](#ml-schubert-two-row-all-ranks) · [SCHUBERT-THREE-HEIGHTS-EMPTY-INTERLACER](#ml-schubert-three-heights-empty-interlacer) · [SCHUBERT-ADJACENT-NINE](#ml-schubert-adjacent-nine) |
| [有限域仿射范数差分 v1](https://doi.org/10.5281/zenodo.25118054) | [CAYLEY-FILTERED-SIMULTANEOUS-TRANSLATION](#ml-cayley-filtered-simultaneous-translation) · [CAYLEY-ALL-RANK-AFFINE-QUARTIC-NORM](#ml-cayley-all-rank-affine-quartic-norm) · [CAYLEY-MAXIMAL-RANK-NORM-DIFFERENCE](#ml-cayley-maximal-rank-norm-difference) |
| [有限几何关联图的带权 Vizing 界 v1](https://doi.org/10.5281/zenodo.25118129) | [VIZING-FINITE-PLANE-INCIDENCE](#ml-vizing-finite-plane-incidence) · [VIZING-PROJECTIVE-SPACE-POINT-HYPERPLANE](#ml-vizing-projective-space-point-hyperplane) · [VIZING-GENERALIZED-QUADRANGLES](#ml-vizing-generalized-quadrangles) · [GQ-DOMINATION-ALL-ORDERS](#ml-gq-domination-all-orders) · [GQ-MINIMUM-DOMINATING-SETS-ALL-THICK](#ml-gq-minimum-dominating-sets-all-thick) · [VIZING-UNEQUAL-THICK-GENERALIZED-QUADRANGLES](#ml-vizing-unequal-thick-generalized-quadrangles) |
| [单位圆极值与六点扩张 v1](https://doi.org/10.5281/zenodo.25118427) | [UNIT-PLANAR-FIVE-POINT-CLOSURE](#ml-unit-planar-five-point-closure) · [UNIT-PLANAR-SIX-POINT-CLOSURE](#ml-unit-planar-six-point-closure) · [UNIT-STRICT-MAJORITY-CIRCLES-EXACT](#ml-unit-strict-majority-circles-exact) · [UNIT-HALF-CIRCLES-EXACT](#ml-unit-half-circles-exact) · [UNIT-STRICT-MAJORITY-EQUALITY](#ml-unit-strict-majority-equality) · [UNIT-HALF-CIRCLE-ALL-EQUALITY](#ml-unit-half-circle-all-equality) · [UNIT-EIGHT-FOUR-CENTRES-EQUALITY](#ml-unit-eight-four-centres-equality) |
| [奇数互异覆盖的结构限制 v1](https://doi.org/10.5281/zenodo.25118702) | [ODD-COVER-BOUNDED-MODULUS-WINDOWS](#ml-odd-cover-bounded-modulus-windows) · [ES-THREE-MULTIPLES-SIXTY-FIVE](#ml-es-three-multiples-sixty-five) · [ES-FIVE-SEVENTEEN](#ml-es-five-seventeen) · [ES-NO45-FOUR-TRIPLE-LABEL-GROUPS](#ml-es-no45-four-triple-label-groups) · [ES-NO45-NO7-FIFTEEN](#ml-es-no45-no7-fifteen) |
| [有限 Sidon 集的差值与网格偏差 v2](https://doi.org/10.5281/zenodo.25118057) | [ERDOS30-SHORT-UNIQUE](../../papers/editions/erdos-30/erdos-30.tex#L2356) · [ERDOS30-NEAR-PERFECT-LAW](../../papers/editions/erdos-30/erdos-30.tex#L2450) · [ERDOS30-GRID-DISCREPANCY](../../papers/editions/erdos-30/erdos-30.tex#L2652) · [ERDOS30-GRID-SAMPLED](../../papers/editions/erdos-30/erdos-30.tex#L2704) · [ERDOS30-GRID-MOMENTS](../../papers/editions/erdos-30/erdos-30.tex#L2828) · [ERDOS30-GRID-RELAXATION](../../papers/editions/erdos-30/erdos-30.tex#L2887) |
| [稀疏图的二幂长圈 v2](https://doi.org/10.5281/zenodo.25118064) | [ERDOS64-CUT-BALLS](../../papers/editions/erdos-64/erdos-64.tex#L1989) · [ERDOS64-ONE-DELETION](../../papers/editions/erdos-64/erdos-64.tex#L2049) · [ERDOS64-AVOIDANCE](../../papers/editions/erdos-64/erdos-64.tex#L2149) · [ERDOS64-BIADJACENCY](../../papers/editions/erdos-64/erdos-64.tex#L2196) · [ERDOS64-CUBIC-BIPARTITE-164](../../papers/editions/erdos-64/erdos-64.tex#L2244) · [ERDOS64-BIPARTITE-EXCESS](../../papers/editions/erdos-64/erdos-64.tex#L2414) · [ERDOS64-INDEPENDENCE-136](../../papers/editions/erdos-64/erdos-64.tex#L2436) |

## 一般 Schubert 拟阵零点

### ML-SCHUBERT-REAL-BULK

任意秩 \(n\ge2\) 及任意正高时间集合的概率混合的 Motzkin 多项式，在 \(a<2\arctan\sqrt{-t}<b\) 的简单负根数为 \(n(b-a)/\pi+O(n/\log n)\)，对混合与 \(0\le a<b\le\pi\) 一致。

解析证明经另一个模型上下文核对，见一般 Schubert 稿 定理 1。精确小算例仅核对组合恒等式。

[原文](https://github.com/F1Justin/MathLab/blob/b7fc6e22f53e2502e48c6b1b319b65ceaf4225c4/research/priority-frontier/schubert/unrestricted_bulk_density.md) · 2026-11-29T01:50:57+08:00 · [Zenodo](https://doi.org/10.5281/zenodo.24990564)

### ML-SCHUBERT-ANNULUS

存在绝对 \(a_0>1\)，每阶 \(n\ge1\)、每个正高时间概率混合，闭环域 \(a_0^{-1}\le|t|\le a_0\) 中全为简单负根。

解析证明经另一个模型上下文核对，见一般 Schubert 稿 定理 2。精确小算例仅核对组合恒等式。

[原文](https://github.com/F1Justin/MathLab/blob/ae8ff7d7951ffd3a1ffd5cb705a56122818bf46f/research/priority-frontier/schubert/universal_unit_annulus.md) · 2026-11-29T01:57:35+08:00 · [Zenodo](https://doi.org/10.5281/zenodo.24990564)

### ML-SCHUBERT-CENTRAL-SPACING

在角坐标 \(\phi=2\arctan\sqrt{-t}\) 的某个固定中心区间，连续根间距一致为 \((\pi+o(1))/n\)，更小区间到最近根的距离至多 \((\pi/2+o(1))/n\)。有界 \(n(t+1)\) 的极限格点为 \(-(2\ell+\mathbf1_{n\text{ 偶}})\pi\)。奇阶根 \(t=-1\) 精确成立。

解析证明经另一个模型上下文核对，见一般 Schubert 稿 定理 2。精确小算例仅核对组合恒等式。

[原文](https://github.com/F1Justin/MathLab/blob/ae8ff7d7951ffd3a1ffd5cb705a56122818bf46f/research/priority-frontier/schubert/universal_unit_annulus.md) · 2026-11-29T01:57:35+08:00 · [Zenodo](https://doi.org/10.5281/zenodo.24990564)

### ML-SCHUBERT-EXPLICIT-DISTANCE

空掩码正权且 \(n\ge2\) 时，和 \(\sum_j|\log|z_j||\le L_n=\log(4n\,4^{n-1}/\binom{2n-2}{n-1})\)，任一上半圆角区间的差异至多 \((8/\pi)\sqrt{2nL_n}\)。\( (z_j+z_j^{-1})/2=(1+t_j)/(1-t_j)\)。

解析证明经另一个模型上下文核对，见一般 Schubert 稿 定理 3。精确小算例仅核对组合恒等式。

[原文](https://github.com/F1Justin/MathLab/blob/6ada04bfd91ae3dbf970d57ef293c69b8bed2793/research/priority-frontier/schubert/finite_zero_concentration.md) · 2026-11-29T01:50:51+08:00 · [Zenodo](https://doi.org/10.5281/zenodo.24990564)

### ML-SCHUBERT-UNIFORM-DISTANCE

同一范围存在全形状、全秩绝对 \(H\)，上行两式以 \(H\) 替代 \(L_n\) 成立。对全部复根的 \(x=(1+t)/(1-t)\) 实证测度弱收敛到 \([-1,1]\) 反正弦律。

解析证明经另一个模型上下文核对，见一般 Schubert 稿 定理 3。精确小算例仅核对组合恒等式。

[原文](https://github.com/F1Justin/MathLab/blob/5a66e1330c8a9c98b4934912db235eaea8281532/research/priority-frontier/schubert/bounded_complex_departure.md) · 2026-11-29T01:57:25+08:00 · [Zenodo](https://doi.org/10.5281/zenodo.24990564)

### ML-SCHUBERT-EXCLUSION

每个 \(0<t<\infty\) 的紧区间和每个避开 \(-1\) 的单位圆闭弧，均有独立于秩与掩码混合的无根开邻域。

解析证明经另一个模型上下文核对，见一般 Schubert 稿 定理 3。精确小算例仅核对组合恒等式。

[原文](https://github.com/F1Justin/MathLab/blob/5a66e1330c8a9c98b4934912db235eaea8281532/research/priority-frontier/schubert/bounded_complex_departure.md) · 2026-11-29T01:57:25+08:00 · [Zenodo](https://doi.org/10.5281/zenodo.24990564)

### ML-SCHUBERT-EXTREME-PAIR

对全部普通 Ferrers 棋盘，存在绝对 \(N\)，在 \(n\ge N\) 时最小和最大复杂模各由唯一简单负根达到，且互为倒数。

解析证明经另一个模型上下文核对，见一般 Schubert 稿 定理 4。精确小算例仅核对组合恒等式。

[原文](https://github.com/F1Justin/MathLab/blob/dd754a7561738c240e54ecf5662adced1c2626d8/research/priority-frontier/schubert/uniform_extreme_zeros.md) · 2026-11-29T01:19:45+08:00 · [Zenodo](https://doi.org/10.5281/zenodo.24990564)

### ML-SCHUBERT-EXTREME-HIGH-GAMMA

空摆放权 1 且 \(\gamma_1/n^2\to\infty\) 时，最小模根为 \(-(1+o(1))/\gamma_1\)，其余根在绝对 \(c/n^2\) 圆盘外。

解析证明经另一个模型上下文核对，见一般 Schubert 稿 定理 4。精确小算例仅核对组合恒等式。

[原文](https://github.com/F1Justin/MathLab/blob/dd754a7561738c240e54ecf5662adced1c2626d8/research/priority-frontier/schubert/uniform_extreme_zeros.md) · 2026-11-29T01:19:45+08:00 · [Zenodo](https://doi.org/10.5281/zenodo.24990564)

### ML-SCHUBERT-SHALLOW-BESSEL

任意正权总和且空权 1 的浅棋盘 \(h=o(n)\)，两端任意固定根数都是模严格有序的简单负根。沿 \(W/n\to\lambda\)，\(Z(v/n^2)/(1+W/n)\) 局部一致趋向 \((A+2\lambda vA')/(1+\lambda)\)，无穷端为 \(2vA'\)，\(A=\sum_{k\ge0}v^k/(k!(k+1)!)\)。

解析证明经另一个模型上下文核对，见一般 Schubert 稿 定理 4。精确小算例仅核对组合恒等式。

[原文](https://github.com/F1Justin/MathLab/blob/dd754a7561738c240e54ecf5662adced1c2626d8/research/priority-frontier/schubert/uniform_extreme_zeros.md) · 2026-11-29T01:19:45+08:00 · [Zenodo](https://doi.org/10.5281/zenodo.24990564)

## 最小重叠的均值保持细分

### ML-OVERLAP-FREE-PAIRS

若任何保持原格均值的可测细分严格改善重叠峰值，所有活动整数滞后必在自由格指标差集 I−I。

解析恒等式、有限维分离与等分构造经独立模型审查；三个公开小算例已用分数逐滞后复算。

[原文](../harvest/2026-12-09/proof-sources/overlap-plateau.md) · 2026-11-29T16:11:32+08:00 · [Zenodo](https://doi.org/10.5281/zenodo.24990625)

### ML-OVERLAP-ISOLATED

若无相邻最大滞后，S⊆I−I 当且仅当任意整数 m≥2 的等分可任意小地严格改善。

解析恒等式、有限维分离与等分构造经独立模型审查；三个公开小算例已用分数逐滞后复算。

[原文](../harvest/2026-12-09/proof-sources/overlap-plateau.md) · 2026-11-29T16:11:32+08:00 · [Zenodo](https://doi.org/10.5281/zenodo.24990625)

### ML-OVERLAP-ONE-EDGE-NONZERO

若仅一条活动边且 S⊆I−I，D 非零时所有 m≥2 的等分可任意小严格改善。

解析恒等式、有限维分离与等分构造经独立模型审查；三个公开小算例已用分数逐滞后复算。

[原文](https://github.com/F1Justin/MathLab/blob/5aac568bf0b199fe1bb2efc4ab0efd70de85091f/research/phase-six/notes/minimum-overlap.md) · 2026-11-30T23:28:14+08:00 · [Zenodo](https://doi.org/10.5281/zenodo.24990625)

### ML-OVERLAP-ONE-EDGE-ZERO

若仅一条活动边且 S⊆I−I，D=0 时任意幅度二分均不能严格改善；所有 m≥3 可任意小改善，最小二进等分为四。

解析恒等式、有限维分离与等分构造经独立模型审查；三个公开小算例已用分数逐滞后复算。

[原文](https://github.com/F1Justin/MathLab/blob/5aac568bf0b199fe1bb2efc4ab0efd70de85091f/research/phase-six/notes/minimum-overlap.md) · 2026-11-30T23:28:14+08:00 · [Zenodo](https://doi.org/10.5281/zenodo.24990625)

### ML-OVERLAP-POSITIVE-FREE-PAIR-LIFT

若 S⊆I−I 且存在 b 同时满足每条活动边 D_k b<0，则有严格改善的有限二进等分；后一不等式等价于存在同一方向使每个开平台处的线性项严格下降。

解析恒等式、有限维分离与等分构造经独立模型审查；三个公开小算例已用分数逐滞后复算。

[原文](../harvest/2026-12-09/proof-sources/overlap-plateau.md) · 2026-11-29T16:11:32+08:00 · [Zenodo](https://doi.org/10.5281/zenodo.24990625)

### ML-OVERLAP-STRESS-NECESSARY

对每个非零 λ≥0 且 λD=0，严格改善 h 必对每个 s∈[0,1] 满足 ∑λ_k(R_h(k+s)+R_h(k+1−s))>0。

解析恒等式、有限维分离与等分构造经独立模型审查；三个公开小算例已用分数逐滞后复算。

[原文](https://github.com/F1Justin/MathLab/blob/5aac568bf0b199fe1bb2efc4ab0efd70de85091f/research/phase-six/notes/minimum-overlap.md) · 2026-11-30T23:28:14+08:00 · [Zenodo](https://doi.org/10.5281/zenodo.24990625)

### ML-OVERLAP-STEERING-SUFFICIENCY

固定 m 等分上，若一阶方向 h 在活动细结点一阶变化为零、S 上 R_h>0，且 W 满行秩，所有反射偏移满足压力不等式即足以给二阶方向 w，使 f+δh+δ²w 严格下降。

解析恒等式、有限维分离与等分构造经独立模型审查；三个公开小算例已用分数逐滞后复算。

[原文](https://github.com/F1Justin/MathLab/blob/5aac568bf0b199fe1bb2efc4ab0efd70de85091f/research/phase-six/notes/minimum-overlap.md) · 2026-11-30T23:28:14+08:00 · [Zenodo](https://doi.org/10.5281/zenodo.24990625)

### ML-OVERLAP-BLOCK-OBSTRUCTION

若存在压力 λ，任何同一偶数格的、各自由格相互独立但逐块交替正负的波形都不能严格改善。共同整数频率的相位可各异。

解析恒等式、有限维分离与等分构造经独立模型审查；三个公开小算例已用分数逐滞后复算。

[原文](https://github.com/F1Justin/MathLab/blob/5aac568bf0b199fe1bb2efc4ab0efd70de85091f/research/phase-six/notes/minimum-overlap.md) · 2026-11-30T23:28:14+08:00 · [Zenodo](https://doi.org/10.5281/zenodo.24990625)

### ML-OVERLAP-REFLECTED

E={k,−k−1}、k≥1，两个 D 行为零且 S⊆I−I 时任意 m≥3 可严格改善。二阶校正先在一条边解，再由反射转移。

解析恒等式、有限维分离与等分构造经独立模型审查；三个公开小算例已用分数逐滞后复算。

[原文](https://github.com/F1Justin/MathLab/blob/5aac568bf0b199fe1bb2efc4ab0efd70de85091f/research/phase-six/notes/minimum-overlap.md) · 2026-11-30T23:28:14+08:00 · [Zenodo](https://doi.org/10.5281/zenodo.24990625)

### ML-OVERLAP-RATIONAL-EXAMPLES

六格、十二格三分与校正例的规范化峰值分别为 1616/3969、671/1152、18899999/32400000。最后一个校正例唯一细最大滞后 10；对应一阶方向自身峰值为 945043/1620000。

解析恒等式、有限维分离与等分构造经独立模型审查；三个公开小算例已用分数逐滞后复算。

[原文](https://github.com/F1Justin/MathLab/blob/5aac568bf0b199fe1bb2efc4ab0efd70de85091f/research/phase-six/notes/minimum-overlap.md) · 2026-11-30T23:28:14+08:00 · [Zenodo](https://doi.org/10.5281/zenodo.24990625)

## 固定宽度开放网格

### ML-GRID-THREE-DEMAND-THREE

对每个整数 \(n\ge1\)，\(\gamma_{\{3\}}(P_3\square P_n)=\lfloor(11n+8)/5\rfloor\)。

完整整数递推与数学归纳。全向量 \(V_{24}=V_{19}+11\)，共 4096 坐标。开放条带稿定理 1。

[审计原文](../harvest/2026-12-09/graph-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990613)

### ML-GRID-FIVE-DEMAND-TWO

对每个整数 \(n\ge1\)，\(\gamma_{\{2\}}(P_5\square P_n)=\lfloor(23n+26)/10\rfloor-\mathbf1_{\{n\in\{2,3,5,6,8,9,12,15,18\}\}}\)。

完整整数递推与数学归纳。全向量 \(V_{40}=V_{30}+23\)，共 59049 坐标。开放条带稿定理 1。

[审计原文](../harvest/2026-12-09/graph-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990613)

### ML-GRID-FULL-STATE-INDUCTION

任意固定 \(m,k\ge1\)，对完整边界代价向量，若 \(N,p\ge1\) 且 \(V_{N+p}=V_N+d\) 逐坐标成立，则全部 \(n\ge N\) 有 \(\gamma_{\{k\}}(P_m\square P_{n+p})=\gamma_{\{k\}}(P_m\square P_n)+d\)。

开放条带稿引理 2。MathDB 先行采用相同论证结构。

[审计原文](../harvest/2026-12-09/graph-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990613)

### ML-GRID-THREE-PERIODIC-WITNESS

\(P_3\square C_5\) 存在行向量为 \(11101,00111,11101\) 的整数 \(\{3\}\)-支配函数，权重 11。可重复得到长度为 5 的正整数倍的圆柱构造。

逐点闭邻域整数验证。给出上界见证。开放端的最优值由上面的完整递推承担。

[审计原文](../harvest/2026-12-09/graph-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990613)

### ML-GRID-FIVE-PERIODIC-WITNESS

\(P_5\square C_{20}\) 存在权重 46 的整数 \(\{2\}\)-支配标签，循环重复给出所有正整数倍 20 的构造。

见证为十列块与其垂直反射的交替。圆柱全宽度最优和刚性已另行公开。 [已发行论文](https://hexagonmath.org/2611.01344v1)

[审计原文](../harvest/2026-12-09/graph-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990613)

## Vizing 极值参数

### ML-VIZING-TRIPLE-SEED

全体五点三子集的分裂关联图满足 \((\gamma,\rho,\rho^{\{2\}})=(3,1,3)\)。

Vizing 稿引理 2。Bonamy–Csikós–Gujgiczer–Yuditsky 定理 1.13 的 \(S_3\) 已给出同一图及 \(\gamma=3,\rho=1\)。本证明同时算出整数二包装数。

[审计原文](../harvest/2026-12-09/graph-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990623)

### ML-VIZING-PLANE-SEED

任意奇素数幂 \(q\)，\(\mathrm{PG}(2,q)\) 点线分裂关联图的 \((\gamma,\rho,\rho^{\{2\}})=(q+1,1,q+1)\)。\(q=3\) 时图有 26 个顶点并且直径为 2。

Vizing 稿引理 2。经典奇阶弧界经有限几何和整数计数重证。\(q=3\) 直接枚举复核。

[审计原文](../harvest/2026-12-09/graph-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990623)

### ML-VIZING-RATIONAL-PROFILE

每个有理 \(p\in(0,1/3]\) 都由三元组和射影平面组成的连通分裂图实现 \(\rho/\gamma=p,\ \rho^{\{2\}}/(2\gamma)=1/2\)。

Vizing 稿定理 3。拷贝数 \(da-b,b-3a\) 同时非负且总数正，覆盖端点 \(p=1/3\)。

[审计原文](../harvest/2026-12-09/graph-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990623)

### ML-VIZING-PRODUCT-BLOCK-COUNT

对任意由上述系统组成的两图 \(G,H\)，\(\gamma(G\square H)\ge\sum_{i,j}v_i v_j/\max(\Delta_i,\Delta_j)\ge(65/36)\gamma(G)\gamma(H)\)。

Vizing 稿定理 3。单个产品顶点只负责一个系统对。

[审计原文](../harvest/2026-12-09/graph-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990623)

### ML-VIZING-PLANE-SQUARE

对奇素数幂 \(q\) 的单一射影平面分裂图，\(v=q^2+q+1\) 时 \(v^2/(q+1)\le\gamma(G\square G)\le v(q+3)\)，故随 \(q\to\infty\) 渐近于 \(q^3\)。

Vizing 稿定理 3。显式三个支配集合与块对下界。

[审计原文](../harvest/2026-12-09/graph-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990623)

### ML-VIZING-FRACTIONAL-MINIMUM

对整数 \(m\ge r\ge1\)，连通分裂图可同时取 \((\gamma,\rho,\rho^{\{2\}},\gamma_f)=(3m,r,3m,3m/2)\)。取 \(p=a/b\) 时令 \(m=b,r=3a\)。

Vizing 稿定理 1。原点容量证上界，补对构造证达成，旧点赋权 \(1/4\) 达到弱对偶下界。

[审计原文](../harvest/2026-12-09/graph-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990623)

### ML-VIZING-FIXED-QUADRUPLE

对每一组整数 \(m\ge r\ge1\) 以及每个克隆数 \(L\ge1\)，存在同一四参数组的连通分裂图，且 \(\gamma(G\square G)/\gamma(G)^2\ge5L\)。

Vizing 稿定理 1。此次明确原点最大块度 \(20L\) 和块顶点数 \(30mL\)，将原有计数直接写成 \(5L\) 的显式下界。

[审计原文](../harvest/2026-12-09/graph-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990623)

## Ryser 仿射平面构造

### ML-RYSER-INCIDENCE-MOMENTS

每个平行类各选 \(d\) 条线，仿射点重数 \(t\) 满足 \(\sum t=dq(q+1)\)，\(\sum t(t-1)=d^2q(q+1)\)。若 \(\max t=d+1\)，则 \(d+1\mid q\)。同时 \((d+1)(d+2)n_0+d(d+1)n_1\le(d+2)q(q-d)\)。

2026-11-29 11:22 台北前已写入原始笔记。仿射计数古典，有限阶组合使用归属于下列新结果。[源证明](https://github.com/F1Justin/MathLab/blob/0bb42c87cec09f355def3d17648d9e587baf16a5/research/phase-three/ryser.md#L7-L29)

[审计原文](../harvest/2026-12-09/ryser-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990669)

### ML-RYSER-BALANCED-ORDER

原构造确定性命题 2.1 的输入要求 \(q\ge64\)。奇素数幂要求 \(q\ge73\)。若某有限仿射点的被删线重数至少 6，素数阶 \(q\ge89\)。

2026-11-29 11:17 台北的原始 API 答复已给 73、89 界，11:22 的提交也记录偶阶界。证明重推和精确有限端点检查通过。[源提交](https://github.com/F1Justin/MathLab/commit/0bb42c87cec09f355def3d17648d9e587baf16a5)

[审计原文](../harvest/2026-12-09/ryser-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990669)

### ML-RYSER-MIXED-LOW-PENCIL

若最大被删重数 \(r\in\{5,6\}\)，记 \(h=\lceil\rho q\rceil,\ Q=q+1,\ P_{ij}=\#\{a=i,c=j\},\ n_i=\#\{a=i\}\)，则 \(4P_{10}+2P_{11}+P_{20}\ge3hQ+(12-r)n_1/2+(6-r)n_2/2-qQ\)。

2026-11-29 11:17 台北，原始答复 35–54 行。已见 [Git 原件](https://github.com/F1Justin/MathLab/blob/0bb42c87cec09f355def3d17648d9e587baf16a5/research/phase-three/ryser.md#L49-L64)。解析证明与逐点有限不等式独立复核。

[审计原文](../harvest/2026-12-09/ryser-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990669)

### ML-RYSER-SECOND-MIXED-MOMENT

在 \(r=5\) 时，设 \(U=(q^2-14q-12)/3,\ Z=|R_0|,\ T=|R\setminus R_0|\)，\(\delta=U-Z-T\)，则 \(6\delta=3(n_1-8Q)+n_2+n_5\)，且 \(60Z+40\delta\le52U-16hQ-8q+3qQ\)。

2026-11-29 11:17 台北，存于 package1/api_runs/phase3_ryser_pencils_001/answer.md:61–78。公开笔记省略了该不等式。本轮已从逐点不等式和混合矩重新推导。新技术稿引理 3。

[审计原文](../harvest/2026-12-09/ryser-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990669)

### ML-RYSER-PRIME-73-STRUCTURE

在 \(q=73\) 时，\(r=5,\ u=h=16,\ 1152\le Z\le1185,\ P_{05}\ge68\)。若有重数一的被删铅笔，则 \(P_{05}\ge132\)，该铅笔至少 56 条未删线各含 16 个核心点。否则至少 111 个分裂线上的点有重数二，其每支铅笔至少有 39 条此类未删线。若两族合并母线的最大重数是 \(B\) 且 \(u>2(1+B)\)，则 \(B\in\{5,6\}\)。

2026-11-29 11:17 台北，原始答复 82–90 行，先前 Git 稿仅列 \(u=16\) 与 68 点。新技术稿定理 1、4 及随后推论。

[审计原文](../harvest/2026-12-09/ryser-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990669)

### ML-RYSER-PRIME-79-OCCUPANCY

在 \(q=79\) 时，\(16\le\rho q\le17\)。

2026-11-29 11:17 台北，原始答复 91 行。新技术稿定理 4，利用 \(Z\ge1404\) 和 \(Z<1402\) 的矛盾排除 \(h\ge18\)。

[审计原文](../harvest/2026-12-09/ryser-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990669)

### ML-RYSER-PRIME-83-STRUCTURE

在 \(q=83\) 时，\(16\le\rho q\le19\)。若 \(h=19\)，则 \(1558\le Z\le1562,\ \delta\le37/5,\ P_{05}\ge208\)，至少 84 个分裂线点各有 78 条未删线恰含 19 核心点，且 \(3(n_1-8Q)+n_2+n_5\le44\)。

2026-11-29 11:17 台北，原始答复 92–96 行。新技术稿定理 4。精确分数复核。

[审计原文](../harvest/2026-12-09/ryser-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990669)

### ML-RYSER-73-INTEGER-MOMENT-TABLE

\(q=73\) 存在 5329 个整数点型记录，按 \(q(q+1)\) 归一的 \((a,c,b)\) 一阶矩为 \((2,1,1)\)，二阶阶乘矩为 \((4,1,1)\)，两两乘积矩为 \((2,2,1)\)。此外满足记载的重数、指定点数与标量占用界。

2026-11-29 11:17 台北，原始答复 100–123 行。新技术稿第 5 节和 check_moments.py 复核。证书对象是整数点型的聚合统计。实现为实际仿射直线仍需共同线形、合法元组和完整覆盖集中证据。

[审计原文](../harvest/2026-12-09/ryser-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990669)

## 增长阈值集合划分

### ML-PART-GROW-POWER

对每个固定 \(\alpha>0\)，存在 \(N_\alpha\)，对所有 \(n\ge N_\alpha\) 同时覆盖 \(n^\alpha\le j\le n\)，每行恰有 \(\lfloor n/j\rfloor\) 个简单负根。

审查通过，增长阈值主稿定理 1。阈值统一，起点存在性结论。

[审计原文](../harvest/2026-12-09/threshold-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990609)

### ML-PART-GROW-LOG-HIGH

\(j/r\to c>1,\ 2c\notin\mathbb Z\)，每个充分大行至少有常数倍 \(Q=n/r^2\) 个相异简单非实根。在 \(t=1+Qu/B_j(r)\)、\(\lambda=e^{2\pi i c}\) 下，局部线为 \(\Re((\lambda-1)u)=2\pi^2\)，相邻位移 \(2\pi i/[Q(\lambda-1)]+o(Q^{-1})\)。

审查通过，主稿定理 2 第一项。原始模长反例与 [一般非共振模长法](https://github.com/F1Justin/MathLab/commit/aecd92e) 保留为替代证明。

[审计原文](../harvest/2026-12-09/threshold-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990609)

### ML-PART-GROW-LOG-LOW

\(j/r\to c\in(0,1),\ 2\exp(1/c-1)\notin\mathbb Z\)，每个充分大行有 \(\Omega_c(n/j^3)\) 个相异简单非实根。若 \(\rho A_j'(\rho)=n\)，未标记块大小在 \(\rho\) 下的均值与方差为 \(m,V\)，则 \(Q=A_j(\rho)V/m^2\)，\(t=Qu/B_j(\rho)\)，把上行中的 \(\lambda\) 换成 \(\exp(2\pi i\exp(1/c-1))\) 后同一位移公式成立。

审查通过，主稿定理 2 第二项。对每个 \(L>0\) 和充分大整数 \(j\) 有失败行 \(n>e^{Lj}\)。

[审计原文](../harvest/2026-12-09/threshold-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990609)

### ML-PART-GROW-HALF

固定半整数 \(c>1,\ j/r\to c,\ \liminf\lvert j-cr-c+(c-1)^{-1}\rvert>0\)，则存在 \(\Omega_c(n/r^2)\) 个相异简单非实根。高侧缩放中局部直线 \(\Re u=-\pi^2\)，间距 \(\pi/Q+o(Q^{-1})\)。

审查通过，主稿定理 3。保留对余量的严格条件。

[审计原文](../harvest/2026-12-09/threshold-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990609)

### ML-PART-GROW-CRITICAL-LOW

对每个 \(0<b<1/2\)，存在 \(\alpha_b\in(1/2,1)\)，任意 \(j/r^{3/2}\to b\)、\(j/r\bmod1\to\alpha_b\) 的序列有 \(\Omega_b(n/r^2)\) 个相异简单非实根。可对每个充分大 \(n\) 取 \(j=\lfloor r(\lfloor b\sqrt r\rfloor+\alpha_b)\rfloor\)。在等高弧局部全纯坐标中间距 \(2\pi i/Q+o(Q^{-1})\)。

审查通过，主稿定理 5。固定 \(b=10^{-4}\) 的显式计数仅保留为较早技术材料。

[审计原文](../harvest/2026-12-09/threshold-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990609)

### ML-PART-GROW-LOG-ALL

存在绝对 \(A,N_0>0\)，对每个 \(n\ge N_0\) 与 \(A(\log n)^{3/2}\le j\le n\)，每个零点为简单负根。

审查通过，电子证明附录，已被精确上边界覆盖。

[审计原文](../harvest/2026-12-09/threshold-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990609)

### ML-PART-GROW-LAMBERT

\(j/(\log n)^{3/2}\to\infty,\ j=o(\sqrt n)\) 时，任意固定 \(C>0\)，按模计数前 \(\lfloor Cn(1+r)/j^2\rfloor\) 根全为简单负根，原坐标及 \(t-1\) 坐标分别成立。保留相同 \(j\)，对 \(1\le l\le j\) 与后行严格交错。

审查通过，电子证明附录。数到绝对秩，限定 \(C\) 固定。

[审计原文](../harvest/2026-12-09/threshold-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990609)

### ML-PART-GROW-AIRY

同上增长条件，初始固定秩及 \(i\le I_n=o(d^{2/11})\) 的每个秩，\(d=D^2A_j(r_0)/j^2,\ DA_j(r_0)=n\)，行差 \(x_{n,i}-x_{n+l,i}=(1+o(1))l/DB_j(r_c)\) 对 \(1\le l\le j\) 一致，\(r_c\) 为精确折叠鞍点半径。

审查通过，电子证明附录。原笔记单独讨论实根排序。

[审计原文](../harvest/2026-12-09/threshold-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990609)

### ML-PART-GROW-CRITICAL-INNER

\(j/r^{3/2}\to b\in[1/2,\infty)\) 且 \(b\) 有限，任意固定 \(C>0\)，绝对秩不超过 \(Cn(1+r)/j^2\) 的根为简单负根并在每个 \(1\le l\le j\) 方向严格交错。

审查通过，电子证明附录。端点 \(b=1/2\) 依赖固定标记幅度区间的严格高度差。

[审计原文](../harvest/2026-12-09/threshold-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990609)

### ML-PART-GROW-CRITICAL-OUTER

固定 \(b>1/2\)，\(j\ge b r^{3/2}\) 且 \(kj^2/(n\log n)\to\infty,\ 1\le k<\lfloor n/j\rfloor\)，则在 \(t-1\) 坐标有恰含 \(k\) 根的无根边界圆。\(j\ge r^{3/2}/2\) 的端点也成立。

审查通过，电子证明附录。实系数截弧与复系数插值分开估计。

[审计原文](../harvest/2026-12-09/threshold-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990609)

### ML-PART-GROW-ENVELOPE

令 \(J(n)=\max(\{j\in[2,n]\cap\mathbb Z:P_{n,j}\text{ 有非实根}\}\cup\{0\})\)。则 \(J(n)\sim r^{3/2}/2\)。对每个 \(\gamma<3/8\) 和充分大 \(n\)，所有 \(j\ge r^{3/2}/2-\gamma\sqrt r\log r\) 的零点为简单负根，故 \(\liminf (r^{3/2}/2-J(n))/(\sqrt r\log r)\ge3/8\)。

审查通过，主稿定理 6 与电子证明附录。下侧有选定阈值，未得到二阶下侧匹配。

[审计原文](../harvest/2026-12-09/threshold-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990609)

### ML-PART-GROW-FIRST

每个充分大整数 \(j\) 有失败行，最早的 \(n_{\rm first}(j)\) 满足 \(\log n_{\rm first}(j)\sim(2j)^{2/3}\)。

审查通过，主稿推论 7。相位层可为每个整数 \(j\) 反选样本规模。

[审计原文](../harvest/2026-12-09/threshold-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990609)

### ML-PART-GROW-LATE

对充分大整数 \(j\)，由固定阈值最终定理可定义最后失败 \(n_{\rm last}(j)\)。则 \(\liminf_{j\to\infty}(\log n_{\rm last}(j)/j-\log j-\log\log j)\ge1-\log(4\pi^2)\)。

审查通过，电子证明附录。保留单边范围，不把有限 \(c<1\) 推广到未分析的全部序列。

[审计原文](../harvest/2026-12-09/threshold-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990609)

### ML-PART-GROW-INTERLACE-HIGH

\(N\) 充分大且 \(3\sqrt N\log N\le j\le N\)，每对 \(N-j\le v<w\le N\) 的正次数行按 \(x_{w,i}<x_{v,i}<x_{w,i+1}\) 严格交错，右端在有对应秩时成立。

审查通过，主稿定理 8。

[审计原文](../harvest/2026-12-09/threshold-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990609)

### ML-PART-GROW-INTERLACE-LOW

\(j/(\log n)^{3/2}\to\infty,\ j=o(\sqrt n)\)，从 \(n\) 至 \(n+j\) 的正次数行全窗严格交错，方向同上。

审查通过，主稿定理 9 与电子证明附录。内区、外区和最外端均有绝对秩计数。

[审计原文](../harvest/2026-12-09/threshold-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990609)

### ML-PART-GROW-BULK

\(j/(\log n)^{3/2}\to\infty,\ j=o(\sqrt n)\)，在一个实区间内给出 \((1-o(1))\lfloor n/j\rfloor\) 个简单负根，其间任意滞后 \(1,\ldots,j\) 的行恰有一个简单根。

复推了相角差与导数符号。独立密度一技术证明，结论由低区全窗定理覆盖。

[审计原文](../harvest/2026-12-09/threshold-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990609)

### ML-PART-GROW-OUTER-UNIFORM

\(j\) 充分大，对每个 \(n\ge j\)，至少 \(\min(\lfloor n/j\rfloor,\lfloor j/(20\log j)\rfloor-1)\) 个最大模根为简单负根。

主稿外区引理证明。旧稿在转回 \(t\) 时用半径相差 1 的夹逼，仍持有绝对秩。

[审计原文](../harvest/2026-12-09/threshold-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990609)

### ML-PART-GROW-SQUARE

\(j/\sqrt n\to C\in(0,\infty)\) 时简单负根比例下极限至少 \(\min(1,C^2/\pi^2)\)。原稿另得 \(j\ge(\pi+\epsilon)\sqrt n\) 的全行结论，以及 \(j^2/(n\log n)\to\lambda>0\) 时前固定秩由变形指数的零点控制。

全行结论由正幂定理覆盖。变形指数位置及证明留原有技术笔记，笔记未声称平方根附近全窗交错。

[审计原文](../harvest/2026-12-09/threshold-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990609)

### ML-PART-GROW-COUNT-LEMMA

正且对数凹的系数，局部对数在半径 \(100/d\) 解析并以相对 \(o(1)\) 曲率近似 \(-d\)，\(d\to0,\ dk,d(D-k)\to\infty\) 时有绝对计数 \(k\) 的无根边界圆。

审查通过，主稿证明。关键是用两频而非单一高斯近似在负轴附近消除竞争。

[审计原文](../harvest/2026-12-09/threshold-audit.md) · [Zenodo](https://doi.org/10.5281/zenodo.24990609)

## 反射七边形模和单位距离图

### ML-UNIT-DISTANCE-DIRECTIONS

\(|S|=126\)。每个非零 \(z\in M\) 的 House \(H(z)=\max_\sigma|\sigma z|\) 至少为 1，取 1 的非零元恰为 \(S\)。任何绕行的步数至少 \(m\)，等号仅为沿单一步走 \(m\) 次。2026-11-29 16:21 台北，提交 ac560c8。

本轮独立逐步审查，证明、复现和适用范围见原表。

[审计原文](../harvest/2026-12-09/unit-distance-technical-report.md)

### ML-UNIT-DISTANCE-LIFT

\(m\ge3\) 时边标签唯一。连通子图可按既定编码提升当且仅当每条闭步的标签和为零。以生成树积分，检查每条树外边即可。诱导字球在 \(2r+1<m\) 时保持，\(m=2r\) 与 \(m=2r+1\) 的 \(\pm rs\) 分别给顶点冲突与伪边。2026-11-29 16:21，ac560c8。

本轮独立逐步审查，证明、复现和适用范围见原表。

[审计原文](../harvest/2026-12-09/unit-distance-technical-report.md)

### ML-UNIT-DISTANCE-FIRST-BOUND

\(m\ge7\)，连通且最小度至少 5 的 \(N\) 顶点子图在 \(N<4m/\sqrt3\) 时可提升。2026-11-29 16:21，ac560c8。

本轮独立逐步审查，证明、复现和适用范围见原表。

[审计原文](../harvest/2026-12-09/unit-distance-technical-report.md)

### ML-UNIT-DISTANCE-SECOND-BOUND

\(m\ge10\)，上述子图若有绕行必满足 \(N\ge19m/7-1/2\)。最短绕行位移 \(mz\) 若 \(z\notin S,T(z)\ge12\)，必有 \(N\ge3m\)。若 \(T(z)=8\)，必有 \(N\ge5m/(4\sin(\pi/7))-1/2\)。直线最短绕行也要求 \(N\ge3m\)。2026-11-30 18:11 台北，phase5_graph_0001 原始模型输出，随后进入 5aac568。

本轮独立逐步审查，证明、复现和适用范围见原表。

[审计原文](../harvest/2026-12-09/unit-distance-technical-report.md)

### ML-UNIT-DISTANCE-FIBRES

\(m\ge5\)，对任意 \(z\in S\)，模 \(mM\) 的 \(z\mathbb Z[e^{\pi i/3}]\) 陪集各含 \(m^2\) 个顶点，诱导六步三角格环面。两不同纤维间每一非空相互作用恰是一支全平移匹配。2026-11-30 18:11，phase5_graph_0001。

本轮独立逐步审查，证明、复现和适用范围见原表。

[审计原文](../harvest/2026-12-09/unit-distance-technical-report.md)

### ML-UNIT-DISTANCE-COLORING

已用的纤维交互为 cactus 时，在 \(m\ge5\) 有 \(Q_m\) 子图到 \(C_m^2\) 的同态，故可五染，\(m\ge6\) 可四染。对 \(G\) 中有限子图，任一三角方向的交互图 4-退化即足以五染。因此六色候选必须在全部 21 个方向的交互图上各有非空 5-core。2026-11-30 18:11，phase5_graph_0001。

本轮独立逐步审查，证明、复现和适用范围见原表。

[审计原文](../harvest/2026-12-09/unit-distance-technical-report.md)

### ML-UNIT-DISTANCE-SPINDLE

\(K\) 内无 Moser spindle 的单射单位距离实现。在标量商 \(Q_m\)，\(m\ge2\)，仅 \(m=4\) 包含七个不同顶点的 Moser spindle 子图，允许额外边。根固定于零、对调两个菱形视为同一配置时，\(m=2,3,4,5\) 的配置数依次 \(0,0,126,0\)。2026-11-29 16:21，ac560c8。

本轮独立逐步审查，证明、复现和适用范围见原表。

[审计原文](../harvest/2026-12-09/unit-distance-technical-report.md)

## Goldbach 切分与素数幂比较

### ML-GOLDBACH-EARLIEST-BASE

对每个自然数 \(4\cdot10^{18}<n\le10^{19}\)，有 \(J_n(S)\ge J_n(P)-n/500000\)。同一文件中另有条件推论。在原第一段 \(30\mid n,\ n<e^{e^{19/5}}\) 下，如有 \(J_n(P)\ge-899999n/500000\)，则 \(J_n(S)\ge-9n/5\)。

本地原证与后来正式的无条件版本共享证明主体。该工作提交未出现为主分支中的 Taskfc46… 源文件。公开讨论 6345 陈述比较和余下前提。

[审计原文](../harvest/2026-12-09/goldbach-derivatives-audit.md)

### ML-GOLDBACH-CONDITIONAL-CUT

Cut1e86e3ade979b3862728d0b2 接受两个假设，即完整范围的单侧损失界，以及原第一段带整除和指数封顶条件的纯素数下界。叠加给 \(J_n(S)\ge-9n/5\)。纯素数前提在此文件是参数。

18:09:35 收到上游 clean-room Lean ACCEPTED。当前公开 GitHub main 有同一 Git blob aff03adfbc09bc07bd906ab1101489e809edfaa3。公开任务把此 cut 列为 live。

[审计原文](../harvest/2026-12-09/goldbach-derivatives-audit.md)

### ML-GOLDBACH-UNCONDITIONAL-LOSS

Taskbeccd1cdb048569c46f2ba9f 正式登记无条件比较。包括所有自然数 \(4\cdot10^{18}<n\le10^{19}\)，无需 \(30\mid n\) 或额外的 \(e^{e^{19/5}}\) 假设。

18:14:35 收到上游 clean-room Lean ACCEPTED。当前公开 GitHub main 有同一 Git blob 64507af80482187cdab1997db17033329bff53c7。公开任务显示 proved=true、resolved=true。

[审计原文](../harvest/2026-12-09/goldbach-derivatives-audit.md)

## 50 人近同步核心

### ML-RUNNER-50-PLUS-8

保留速度集 \([1,58]\setminus\{31,37,41,43,47,49,53,55\}\) 的 50 名跑者，存在公共时刻使其相位距离整数均不超过 \(4/9735\)。另外八个速度任取互异正整数且与核心不重，初相位任意。这一类孤独度最小值恰为 \(1/59\)。

两条独立原始解析证明，精确分数复验；一般 58 人保持开放。

[审计原文](../harvest/2026-12-09/runner-core-F1.md)

### ML-RUNNER-FINITE-EXTENSION

给定非空已定速度前缀、紧有理相位约束、\(d\in(0,1/2)\cap\mathbb Q\) 和 \(h\ge1\) 且 \(2dh<1\)，存在达到孤独度 \(<d\) 的无界正整数速度扩展是可决定的。弱覆盖用有理端点加新速度，严格间隙时可有效截断最慢新速度并递归。

周期测度界与有理线性消元构成理论算法；证明状态和参数范围已核查。

[审计原文](../harvest/2026-12-09/runner-core-F1.md)

## 固定阈值集合划分

### ML-LARGE-BLOCKS-PAPER-FINITE-FIRST

At threshold nine the least \(n\) with a nonreal root is \(18420\). In this row there are \(2044\) simple negative roots and one simple conjugate pair. At \(x=-41/85\), writing \(P=P_{18420,9}\), one has \[ P(x)P''(x)>0,\qquad 10^6P'(x)^2<437561P(x)P''(x). \]

独立 Lean 内核通过另一有理点 -60293/125000 证明 row 18420 不全分裂。首败极小性、非实根数和 -41/85 的强定量不等式各有独立的数值证书及书面证明。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/editions/large-blocks/large-blocks.tex#L91) · [Zenodo](https://doi.org/10.5281/zenodo.24780977) · [Lean 声明及适用范围](../harvest/2026-12-09/formal-scope.md) · [同文首见](https://github.com/F1Justin/MathLab/blob/6ad39c404d3ea58a2d5ce6e4038bc7d5cddb9784/papers/editions/large-blocks/large-blocks.tex#L88) · 2026-11-30T23:15:58+08:00

### ML-LARGE-BLOCKS-PAPER-NEGATIVE-ALL

For every \(j\ge9\) there exists \(n\) such that \(P_{n,j}\) has a nonreal zero. For \(j\ge23\) one may take \[ r=100j/151,\qquad n=\lfloor r e^r+1/2\rfloor . \]

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/editions/large-blocks/large-blocks.tex#L211) · [Zenodo](https://doi.org/10.5281/zenodo.24780977) · [同文首见](https://github.com/F1Justin/MathLab/blob/6ad39c404d3ea58a2d5ce6e4038bc7d5cddb9784/papers/editions/large-blocks/large-blocks.tex#L206) · 2026-11-30T23:15:58+08:00

### ML-LARGE-BLOCKS-PAPER-POS-MAIN

For \(j=4\) and every \(n\ge0\), all \(m\) zeros of \(P_{n,4}\) are simple and negative, and \(P_{n,4}\prec P_{n+l,4}\) for \(1\le l\le4\). For every fixed integer \(j\ge4\) there is an integer \(N(j)\) such that, for all \(n\ge N(j)\), all \(m\) zeros of \(P_{n,j}\) are simple and negative and \(P_{n,j}\prec P_{n+l,j}\) for \(1\le l\le j\).

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/editions/large-blocks/large-blocks.tex#L390) · [Zenodo](https://doi.org/10.5281/zenodo.24780977) · [同文首见](https://github.com/F1Justin/MathLab/blob/6ad39c404d3ea58a2d5ce6e4038bc7d5cddb9784/papers/editions/large-blocks/large-blocks.tex#L385) · 2026-11-30T23:15:58+08:00

### ML-LARGE-BLOCKS-PAPER-ALL-CLASSIFICATION

Every row \(P_{n,j}\) has only real zeros if and only if \(1\le j\le8\). For \(j=5,6,7,8\), every row has exactly \(\lfloor n/j\rfloor\) distinct negative zeros.

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/editions/large-blocks/large-blocks.tex#L661) · [Zenodo](https://doi.org/10.5281/zenodo.24780977) · [同文首见](https://github.com/F1Justin/MathLab/blob/6ad39c404d3ea58a2d5ce6e4038bc7d5cddb9784/papers/editions/large-blocks/large-blocks.tex#L656) · 2026-11-30T23:15:58+08:00

### ML-LARGE-BLOCKS-PAPER-ALL-ALLGAPS

For \(j=5,6,7,8\), \(n\ge0\), and \(1\le l\le j\), the rows satisfy \(P_{n,j}\prec P_{n+l,j}\).

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/editions/large-blocks/large-blocks.tex#L796) · [Zenodo](https://doi.org/10.5281/zenodo.24780977) · [同文首见](https://github.com/F1Justin/MathLab/blob/6ad39c404d3ea58a2d5ce6e4038bc7d5cddb9784/papers/editions/large-blocks/large-blocks.tex#L791) · 2026-11-30T23:15:58+08:00

## WT 规范偶根

### ML-CANONICAL-RAMP-PAPER-TH-PROFILE

The real even function \(W\) is in \(L^1\cap L^2\), has mass one and squared energy \(4/3\). As \(x\to+\infty\), \[ W(x)=e^{-\rho x}x^{-3/2}\bigl(2\Re(c e^{iyx})+O(x^{-1})\bigr),\quad c\ne0. \] For every real even integrable \(V\) of mass one and \(\|V\|_2^2=4/3\) with small \(e_1\), \(\|V-W\|_2\ll e_1^{1/4}\). For bounded even mass-one windows of radius \(R\), with the square allowed to change sign, the least \(\varepsilon\) is \(\asymp\delta_R\), where \(\delta_R=R^{-3/2}e^{-\rho R}\). The same order is valid if energy \(4/3\) is imposed.

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/wt-derandomization/canonical-ramp.tex#L53) · [Zenodo](https://doi.org/10.5281/zenodo.24780685) · [同文首见](https://github.com/F1Justin/MathLab/blob/2eb35f3859e24f8f89d0f150066dd8766409fc65/papers/wt-derandomization/canonical-ramp.tex#L53) · 2026-12-03T19:27:52+08:00

### ML-CANONICAL-RAMP-PAPER-TH-STRICT

For every sufficiently large real \(a\), the normalized cutoff \(b_a=W\one_{[-a,a]}/\int_{-a}^aW\) has an autocorrelation dip at a lag \(a+O(1)\) of depth at least \(c\delta_a\), persisting on an interval of fixed positive length. There are \(d_1,d_2,e_0>0\) such that for sufficiently large actual radius \(R\) every real even mass-one window with \(B\ge0\) has \(e_1\ge e^{-(\rho-d_1)R}\). Already \(\int_{-1}^1|B-A|\le e_0\) forces \(T\ge e^{-(\rho-d_2)R}\). Every normalized complete witness then satisfies \(\Delta\gg e^{-(\rho-d_2)R}\).

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/wt-derandomization/canonical-ramp.tex#L66) · [Zenodo](https://doi.org/10.5281/zenodo.24780685) · [同文首见](https://github.com/F1Justin/MathLab/blob/2eb35f3859e24f8f89d0f150066dd8766409fc65/papers/wt-derandomization/canonical-ramp.tex#L66) · 2026-12-03T19:27:52+08:00

### ML-CANONICAL-RAMP-PAPER-TH-REPAIR

For every sufficiently large \(a\), a complete deterministic symmetric witness has a window \(V_a\) with \[ \begin{gathered} \|V_a-b_a\|_1+\|V_a-b_a\|_2=O(\delta_a),\qquad R\le(983/500)a+o(1),\qquad H=O(a),\\ \varepsilon\asymp\delta_a,\qquad T\asymp\inf_{\rm tables}\Delta\asymp\Delta_{\rm constructed}\asymp a\delta_a . \end{gathered} \] For each sufficiently large prescribed \(R\) this gives \(\varepsilon\asymp R^{-3/2}e^{-500\rho R/983}\) and complete cost \(\asymp R^{-1/2}e^{-500\rho R/983}\).

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/wt-derandomization/canonical-ramp.tex#L75) · [Zenodo](https://doi.org/10.5281/zenodo.24780685) · [同文首见](https://github.com/F1Justin/MathLab/blob/2eb35f3859e24f8f89d0f150066dd8766409fc65/papers/wt-derandomization/canonical-ramp.tex#L75) · 2026-12-03T19:27:52+08:00

### ML-CANONICAL-RAMP-PAPER-TH-TILT

Let \(m_V(s)=\int e^{st}V(t)\,dt\). In the subclass \(\log(1+m_V(\rho))=o(R)\), the optimal exponential rate in actual radius is \(\rho/2\) for \(e_1\) with \(B\ge0\), for \(T\) with \(B\ge0\) and vanishing interior error, and for complete normalized table cost. An explicit sequence attains these exponents with \(R=2a+O(1)\) and \(O(\delta_a)\) repair. An \(O(\delta_a)\) repair in \(L^2\) at \(R\le B_0a\), \(1<B_0<2\) fixed, with nonnegative square, must have exponentially large tilted exterior variation.

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/wt-derandomization/canonical-ramp.tex#L91) · [Zenodo](https://doi.org/10.5281/zenodo.24780685) · [同文首见](https://github.com/F1Justin/MathLab/blob/2eb35f3859e24f8f89d0f150066dd8766409fc65/papers/wt-derandomization/canonical-ramp.tex#L91) · 2026-12-03T19:27:52+08:00

### ML-CANONICAL-RAMP-PAPER-TH-COST

Uniformly for small \(\eta>0\) and every finite \(\tau>0\), the least complete normalized excess over all windows with \(\varepsilon=\eta\), \(T=\tau\) is \[ \Theta(\eta^2+\tau). \] The smallest support radius and the smallest possible declaration, up to absolute factors, have order \(\log(1/\eta)+\log^+(1/\tau)+\tau/\eta\). The two targets can be attained exactly and simultaneously. For any specified normalized even window of radius \(R\ge1\), \(\|V\|_1\le M\), \(B\ge0\), \(\varepsilon\le1/2\), a deterministic symmetric table costs at most \(C_M(\varepsilon+T+2^{-q})\) with declaration \(H=3R+q+1\), \(q\ge1\).

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/wt-derandomization/canonical-ramp.tex#L111) · [Zenodo](https://doi.org/10.5281/zenodo.24780685) · [同文首见](https://github.com/F1Justin/MathLab/blob/2eb35f3859e24f8f89d0f150066dd8766409fc65/papers/wt-derandomization/canonical-ramp.tex#L111) · 2026-12-03T19:27:52+08:00

### ML-CANONICAL-RAMP-PAPER-TH-PROJECTION

With a unique minimizing measure, \[ \mathcal C(B)=\mathcal S(B)-\frac23 \min_{\substack{\nu\ge0,\ \operatorname{supp}\nu\subset[0,\infty)\\\nu-\mu\in H^{-1}(\R)}} \|\nu-\mu\|_B^2 . \] For each fixed real even \(E\in C_c^\infty(-1,1)\) with \(\int E=E(0)=0\), this correction vanishes for \(B=A+\eta E\) and all sufficiently small \(|\eta|\). The exact second-order cost is \[ Q(E)=\frac{2}{3\pi}\int_\R\frac{|\widehat E(\xi)|^2}{\xi^2\widehat A(\xi)^2}\,d\xi . \] In fact every complete normalized family with \((V_\eta*V_\eta-A)/\eta\to E\) in \(L^1\) has \(\liminf\Delta_\eta/\eta^2\ge Q(E)\), and complete deterministic symmetric tables with \(R,H=O_E(\log(1/|\eta|))\) attain this coefficient.

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/wt-derandomization/canonical-ramp.tex#L131) · [Zenodo](https://doi.org/10.5281/zenodo.24780685) · [同文首见](https://github.com/F1Justin/MathLab/blob/2eb35f3859e24f8f89d0f150066dd8766409fc65/papers/wt-derandomization/canonical-ramp.tex#L131) · 2026-12-03T19:27:52+08:00

### ML-CANONICAL-RAMP-PAPER-TH-NEGATIVE

For real even integrable mass-one windows, small \(e_1\) implies \[ \Nneg(V)\ge\Nneg(W)-Ce_1^{2/3}. \] The exponent is sharp among complete compact witnesses: for every sufficiently small \(e>0\) one can attain \(e_1\asymp e\) with \(e_1\le e\), \(\Nneg(W)-\Nneg(V)\asymp e^{2/3}\), \(e_\infty\asymp e^{2/3}\) and optimal complete cost \(\asymp e\). The construction allows radius to depend on \(e\).

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/wt-derandomization/canonical-ramp.tex#L163) · [Zenodo](https://doi.org/10.5281/zenodo.24780685) · [同文首见](https://github.com/F1Justin/MathLab/blob/2eb35f3859e24f8f89d0f150066dd8766409fc65/papers/wt-derandomization/canonical-ramp.tex#L163) · 2026-12-03T19:27:52+08:00

### ML-CANONICAL-RAMP-PAPER-TH-FINITE

Every single nonnegative symmetric WT window with any admissible complete table has \(\alpha\beta>8/9+3/12500\). A normalized signed symmetric single window with \(\Delta\le3/12500\) has \[ \Nneg(V)\ge523336697/(5\cdot10^{11})>1/1000. \]

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/wt-derandomization/canonical-ramp.tex#L180) · [Zenodo](https://doi.org/10.5281/zenodo.24780685) · [同文首见](https://github.com/F1Justin/MathLab/blob/2eb35f3859e24f8f89d0f150066dd8766409fc65/papers/wt-derandomization/canonical-ramp.tex#L180) · 2026-12-03T19:27:52+08:00

## Gamma 加权集合划分

### ML-GAMMA-LARGE-BLOCKS-PAPER-G-SMALL

For every fixed \(j\ge2\) there is \(\kappa_j>0\) such that for every \(0<\kappa\le\kappa_j\), every \(n\ge1\), and every \(1\le h\le j\), \(R_{n,j}^{(\kappa)}\prec R_{n+h,j}^{(\kappa)}\), with all zeros simple and negative. For every \(\delta>0\) there is also \(N_\delta\) such that \(n\ge N_\delta,\ \delta n\le j\le n\) gives simple negative roots simultaneously for every \(0<\kappa\le\infty\).

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/partitions/gamma-large-blocks.tex#L94) · [Zenodo](https://doi.org/10.5281/zenodo.24780945) · [同文首见](https://github.com/F1Justin/MathLab/blob/2eb35f3859e24f8f89d0f150066dd8766409fc65/papers/partitions/gamma-large-blocks.tex#L94) · 2026-12-03T19:27:52+08:00

### ML-GAMMA-LARGE-BLOCKS-PAPER-G-FINITE

At \(n=18420,j=9\), the pair obtained by continuity from the nonreal ordinary pair becomes real as \(\kappa\) decreases through a unique local collision, with \[ \begin{aligned} 2349711.96337950700&<\kappa_*<2349711.96337956222,\\ -0.48265844242343247615&<t_*<-0.48265844242343227614 . \end{aligned} \] A disk following this pair has total multiplicity two throughout \(0\le 20000000/\kappa\le9\). Another conjugate pair persists near the collision. The entire row is nonreal-rooted for every \(\kappa>\kappa_*\). The six complete counts in Table~\ref{g:census} are exact.

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/partitions/gamma-large-blocks.tex#L161) · [Zenodo](https://doi.org/10.5281/zenodo.24780945) · [同文首见](https://github.com/F1Justin/MathLab/blob/2eb35f3859e24f8f89d0f150066dd8766409fc65/papers/partitions/gamma-large-blocks.tex#L161) · 2026-12-03T19:27:52+08:00

### ML-GAMMA-LARGE-BLOCKS-PAPER-3

The set \(\HH_{18421,9}\) contains \((0,2^{-4032}]\) and \([2^{3252},\infty)\) and avoids the closed interval \(\bigl[2000000000000/1000001,2000000000000/999999\bigr]\). The sets for rows \(14712,15105,15733,16769\) at the same cutoff are also disconnected.

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/partitions/gamma-large-blocks.tex#L227) · [Zenodo](https://doi.org/10.5281/zenodo.24780945) · [同文首见](https://github.com/F1Justin/MathLab/blob/2eb35f3859e24f8f89d0f150066dd8766409fc65/papers/partitions/gamma-large-blocks.tex#L227) · 2026-12-03T19:27:52+08:00

### ML-GAMMA-LARGE-BLOCKS-PAPER-G-RARE

Fix \(j\ge6\) and put \(m=j-1,\ X(\eta)=\kappa\), \(\varphi=2\pi/m,\ b=1-\cos\varphi\). There is a unique \(v\in(0,\pi/2)\) with \(v\cot v=b\). At each sufficiently large fixed finite shape the ordinary row limit \(p_j(\kappa)\) of the nonreal fraction exists. With \(H=(m-1)/2,\ D=(m-\tfrac12)\sin^2\varphi\), \[ p_j(\kappa)=\frac{j}{\pi}\left\{\frac{v}{\eta} +\frac{(H-b)v+ v(D-v^2/2-Hb)/(b(1-b)-v^2)}{\eta^2}\right\} +O_j(\eta^{-3}). \] Up to an \(O_j(e^{-c_j\eta})\) error this is real analytic in \(1/\eta\) near zero. At \(j=2,3,4,5\) every sufficiently large fixed finite shape instead has eventual full-window interlacing; for \(j=2\) this holds at every fixed positive finite shape.

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/partitions/gamma-large-blocks.tex#L277) · [Zenodo](https://doi.org/10.5281/zenodo.24780945) · [同文首见](https://github.com/F1Justin/MathLab/blob/2eb35f3859e24f8f89d0f150066dd8766409fc65/papers/partitions/gamma-large-blocks.tex#L277) · 2026-12-03T19:27:52+08:00

### ML-GAMMA-LARGE-BLOCKS-PAPER-5

For every \(j\ge6\), every sufficiently large \(n\) has disconnected \(\HH_{n,j}\). A fixed compact positive shape interval contains at least \(c_j n\) distinct transverse folds for every sufficiently large \(n\).

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/partitions/gamma-large-blocks.tex#L320) · [Zenodo](https://doi.org/10.5281/zenodo.24780945) · [同文首见](https://github.com/F1Justin/MathLab/blob/2eb35f3859e24f8f89d0f150066dd8766409fc65/papers/partitions/gamma-large-blocks.tex#L320) · 2026-12-03T19:27:52+08:00

## 采样 Turán 不等式

### ML-SAMPLED-TURAN-PAPER-T-MAIN

For \(p=7,8,9\) and every integer \(n\ge p\), \(F_d\) has only simple negative roots. At every one of them, \[ \frac{c}{2d}B(t)^2-A(t)C(t)>0 . \] The updated rows \(M_{n-3,p-4}\prec M_{n,p-1}\) strictly interlace. The three strengths \(d\) are \(1,4,10\), and their Tur\'an coefficients \(c/(2d)\) are respectively \(10,35/8,14/5\).

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/partitions/eligible-triple-turan.tex#L90) · [Zenodo](https://doi.org/10.5281/zenodo.24780977) · [同文首见](https://github.com/F1Justin/MathLab/blob/2eb35f3859e24f8f89d0f150066dd8766409fc65/papers/partitions/eligible-triple-turan.tex#L90) · 2026-12-03T19:27:52+08:00

### ML-SAMPLED-TURAN-PAPER-T-DENSITY

Fix \(j\ge4\). There exist \(c_j>0,\ N_j\) such that \(n\ge N_j,\ r\le e\le c_j n,\ 0<\eta\le1\) imply \(U_{n-r,e-r,\eta}\prec U_{n,e,\eta}\). Both rows have simple negative roots and each upper root moves strictly right as \(\eta\) increases.

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/partitions/eligible-triple-turan.tex#L230) · [Zenodo](https://doi.org/10.5281/zenodo.24780977) · [同文首见](https://github.com/F1Justin/MathLab/blob/2eb35f3859e24f8f89d0f150066dd8766409fc65/papers/partitions/eligible-triple-turan.tex#L230) · 2026-12-03T19:27:52+08:00

## 五行圆柱

### ML-FIVE-ROW-CYLINDERS-PAPER-THM

For \(n\ge3\), \[ \gamma(n)=\lceil23n/10\rceil+ \ind_{\{n\bmod20\in\mathcal R\}}-\ind_{\{n\in\{6,9\}\}} . \] Every feasible cyclic labeling satisfies \(D(x)\le5(10W-23n)\). Equality with \(D(x)>0\) occurs. The labelings of weight \(23n/10\) exist precisely for \(20\mid n\) and are exactly the twenty translates of \(B\) repeated around the cylinder.

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/editions/five-row-cylinders/five-row-cylinders.tex#L30) · [Zenodo](https://doi.org/10.5281/zenodo.24645978) · [同文首见](https://github.com/F1Justin/MathLab/blob/f58632b417af91d723fcc2a96dfc30d713a9e7b8/papers/editions/five-row-cylinders/five-row-cylinders.tex#L30) · 2026-11-29T13:43:32+08:00

### ML-FIVE-ROW-CYLINDERS-PAPER-2

\(M(n)\le46\), with equality exactly at \(n=48\). For \(n\ge49\), in residue order \(n\bmod 10=0,1,\ldots,9\), the values are \[ (13,4,33,17,7,36,20,10,42,23). \]

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/editions/five-row-cylinders/five-row-cylinders.tex#L60) · [Zenodo](https://doi.org/10.5281/zenodo.24645978) · [同文首见](https://github.com/F1Justin/MathLab/blob/f58632b417af91d723fcc2a96dfc30d713a9e7b8/papers/editions/five-row-cylinders/five-row-cylinders.tex#L60) · 2026-11-29T13:43:32+08:00

## 双权 Delannoy 三角阵

### ML-DELANNOY-PRODUCTS-PAPER-MAIN

For $d\ge 1/3$ and $c>0$, each $G_n$ has $n$ distinct negative zeros. For every fixed $0<d<1/3$ and all sufficiently large odd $n$, there is an $\varepsilon(d,n)>0$ such that $G_n$ has a nonreal conjugate pair for $0\le c<\varepsilon(d,n)$.

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/editions/delannoy-products/delannoy-products.tex#L27) · [Zenodo](https://doi.org/10.5281/zenodo.24645976) · [同文首见](https://github.com/F1Justin/MathLab/blob/fed2c2c593ac36a5b452716b88b91d94ac3c5429/papers/editions/delannoy-products/delannoy-products.tex#L27) · 2026-11-29T13:43:32+08:00

### ML-DELANNOY-PRODUCTS-PAPER-2

The rows of $D_1^2$ in the Delannoy clause of Mao and Wang's Conjecture 4.1 \cite{mw} have simple roots in $(-4-3\sqrt2,-3+2\sqrt2)$. Their least and greatest roots converge to the respective endpoints as $n\to\infty$.

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/editions/delannoy-products/delannoy-products.tex#L30) · [Zenodo](https://doi.org/10.5281/zenodo.24645976) · [同文首见](https://github.com/F1Justin/MathLab/blob/fed2c2c593ac36a5b452716b88b91d94ac3c5429/papers/editions/delannoy-products/delannoy-products.tex#L30) · 2026-11-29T13:43:32+08:00

## 紧支撑卷积平方

### ML-CONVOLUTION-RADIUS-PAPER-TH-RATE

For \(v>0\) and \(\beta>1/v\), there are \(c_v,C_{v,\beta}>0\) such that for all sufficiently large \(R\) \[ c_v R^{-2}\le \sup_{A\in\cP_{v,\beta}} e_R(A)\le C_{v,\beta}R^{-2}. \] The two bounds also hold for each norm separately. For every fixed \(A\) one has \(R^2e_R(A)\to0\). If \(\beta=1/v\), then \(e_R(A)=0\) for \(R>v/2\).

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/editions/convolution-radius/convolution-radius.tex#L30) · [Zenodo](https://doi.org/10.5281/zenodo.24645980) · [同文首见](https://github.com/F1Justin/MathLab/blob/de9c453797cd71bedf7a9bc1ff598efe75aeb613/papers/editions/convolution-radius/convolution-radius.tex#L30) · 2026-11-29T13:43:32+08:00

### ML-CONVOLUTION-RADIUS-PAPER-TH-JOINT

For each fixed input and all sufficiently large \(R\), there is a smooth deterministic WT pair \(V_R,T_R\), even in the respective centred coordinates, with \(L=50R\), declared width \(12R\), and actual window support inside \([-R,R]\). It satisfies \begin{align*} \|V_R*V_R-A\|_\infty+\|V_R*V_R-A\|_1 &=o_A(R^{-2}),\\ \|V_R*T_R-C_L^+\|_\infty &\longrightarrow0,\\ \|V_R\|_2^2-B &=o_A(R^{-2}),\qquad \|T_R\|_2^2-2L\longrightarrow H . \end{align*} The covering inequality and the nonnegativity of the autocorrelation hold pointwise.

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/editions/convolution-radius/convolution-radius.tex#L138) · [Zenodo](https://doi.org/10.5281/zenodo.24645980) · [同文首见](https://github.com/F1Justin/MathLab/blob/de9c453797cd71bedf7a9bc1ff598efe75aeb613/papers/editions/convolution-radius/convolution-radius.tex#L138) · 2026-11-29T13:43:32+08:00

## 七边形单位方向分类

### ML-HEPTAGON-DIRECTIONS-PAPER-1

The unit vectors of \(M_h\) are precisely \(\coprod_{k=-h}^h\delta^k U\). The additive group generated by the reflected directions is \(M_1\).

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/editions/heptagon-directions/heptagon-directions.tex#L27) · [Zenodo](https://doi.org/10.5281/zenodo.24645984) · [同文首见](https://github.com/F1Justin/MathLab/blob/373c9bd6e6d8fbd24e6ce5d48d0124f643ebe951/papers/editions/heptagon-directions/heptagon-directions.tex#L27) · 2026-11-29T14:59:32+08:00

### ML-HEPTAGON-DIRECTIONS-PAPER-COL

The unit-distance graph on \(M_1\) has least additive colour-group order six, and admits a circular \((28,5)\)-colouring. Its ordinary chromatic number lies in \(\{5,6\}\). Starting with \(U\cup\delta U\), add the pairs \(\{\pm\delta^{-1}\xi^k\}\) indexed by \(I\subseteq\Z/21\). An additive five-colouring exists whenever \(|I|\le14\). At \(|I|=15\) exactly 21 choices obstruct all such colourings: their complements are the unions of two residue classes modulo seven. For the 98 oriented directions used by \(G_{449}\), the chromatic number of the infinite graph is five.

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/editions/heptagon-directions/heptagon-directions.tex#L44) · [Zenodo](https://doi.org/10.5281/zenodo.24645984) · [同文首见](https://github.com/F1Justin/MathLab/blob/373c9bd6e6d8fbd24e6ce5d48d0124f643ebe951/papers/editions/heptagon-directions/heptagon-directions.tex#L44) · 2026-11-29T14:59:32+08:00

## 四次幂 Sidon 区间

### ML-QUARTIC-INTERVALS-PAPER-MAIN

There exists an absolute \(c_1>0\) such that every collision with sufficiently large \(N\) satisfies \[ H\ \ge\ c_0 N^{3/5}+c_1 N^{3/10}(\log N)^{1/3936600}. \] Consequently, for every fixed \(C\ge0\) and all sufficiently large integers \(B\), the fourth powers with arguments in the closed interval \([B,B+c_0 B^{3/5}+C B^{3/10}]\) are Sidon.

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/editions/quartic-intervals/quartic-intervals.tex#L19) · [Zenodo](https://doi.org/10.5281/zenodo.24645982) · [同文首见](https://github.com/F1Justin/MathLab/blob/0cc2c6af0ec5b9824ace7e1cfa0446716e3f0dde/papers/editions/quartic-intervals/quartic-intervals.tex#L19) · 2026-11-29T13:43:32+08:00

### ML-QUARTIC-INTERVALS-PAPER-INT

\(k>a^2,\ D>0\), and \(J=F/D\) is an integer at least twelve.

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/editions/quartic-intervals/quartic-intervals.tex#L44) · [Zenodo](https://doi.org/10.5281/zenodo.24645982) · [同文首见](https://github.com/F1Justin/MathLab/blob/0cc2c6af0ec5b9824ace7e1cfa0446716e3f0dde/papers/editions/quartic-intervals/quartic-intervals.tex#L44) · 2026-11-29T13:43:32+08:00

## 单长列和双长列 Schubert

### ML-SCHUBERT-JACOBI-PAPER-TH-BOARDS

Let \(n\ge2\), \(p,q\ge0\), and \(1\le H<n\); assume all columns are admissible in rank \(n\). Give the board \(1^p,2^q,H\) arbitrary nonnegative column weights. The last column may instead have nonnegative row weights \(w_1\ge\cdots\ge w_H\). Then \(Z\) has \(n\) simple negative zeros. Whenever at least one admissible cell has positive weight, \(F\) satisfies \[ \sgn F(r)=-\sgn A_n'(r)\qquad (0<r<1,\ A_n(r)=0). \tag{1} \] In particular, if \(0<r_1<\cdots<r_k<r_{k+1}=1\) are the positive nodes followed by the endpoint, \(F\) has exactly one zero in each \((r_i,r_{i+1})\), \(1\le i\le k\).

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/editions/schubert-jacobi/schubert.tex#L82) · [Zenodo](https://doi.org/10.5281/zenodo.24780805) · [同文首见](https://github.com/F1Justin/MathLab/blob/2eb35f3859e24f8f89d0f150066dd8766409fc65/papers/editions/schubert-jacobi/schubert.tex#L82) · 2026-12-03T19:27:52+08:00

### ML-SCHUBERT-JACOBI-PAPER-TH-DOUBLE

Let \(1\le H\le K<n\). Give every column of an admissible board \(1^p,2^q,H,K\) an independent finite nonnegative weight. Then \(Z\) has \(n\) simple negative zeros whenever any one of the following conditions holds: \[ \begin{array}{ll} \text{\rm(i)}\ K\le33,&\text{\rm(ii)}\ n\ge256K,\\ \text{\rm(iii)}\ K\ge2904,\ n\ge64K, &\text{\rm(iv)}\ K\ge2\cdot10^{19}. \end{array} \] The same conclusion holds if both heights lie in \(\{n-3,n-2,n-1\}\). In each case the nonzero boards satisfy \eqref{eq:sign}. In particular all two-long-column boards are covered when \(n\ge128\cdot10^{19}\).

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/editions/schubert-jacobi/schubert.tex#L98) · [Zenodo](https://doi.org/10.5281/zenodo.24780805) · [同文首见](https://github.com/F1Justin/MathLab/blob/2eb35f3859e24f8f89d0f150066dd8766409fc65/papers/editions/schubert-jacobi/schubert.tex#L98) · 2026-12-03T19:27:52+08:00

### ML-SCHUBERT-JACOBI-PAPER-LE-EDGE

At every positive node as above, \(z>\eta=27/[2(n(n+3)+10)]\).

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/editions/schubert-jacobi/schubert.tex#L218) · [Zenodo](https://doi.org/10.5281/zenodo.24780805) · [同文首见](https://github.com/F1Justin/MathLab/blob/5aac568bf0b199fe1bb2efc4ab0efd70de85091f/papers/editions/schubert-jacobi/schubert.tex#L199) · 2026-11-30T23:28:14+08:00

### ML-SCHUBERT-JACOBI-PAPER-TH-PREFIX

Let \(r>0\) be a zero of \(A_n\), \(n\ge2\), and define \[ S_h(r)=\sum_{j=1}^h\frac{A_j(r)A_{n-j}(r)}{rA_{n-1}(r)}. \] Then \(S_{n-1}(r)=4n(n+1)/[(n+3)(n+4)(1-r^2)]>0\), and \[ 0<S_h(r)<S_{n-1}(r)\qquad(1\le h<n-1). \]

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/editions/schubert-jacobi/schubert.tex#L404) · [Zenodo](https://doi.org/10.5281/zenodo.24780805) · [同文首见](https://github.com/F1Justin/MathLab/blob/5aac568bf0b199fe1bb2efc4ab0efd70de85091f/papers/editions/schubert-jacobi/schubert.tex#L385) · 2026-11-30T23:28:14+08:00

### ML-SCHUBERT-JACOBI-PAPER-COR-ROWWEIGHTS

If \(w_1\ge\cdots\ge w_{n-1}\ge0\) and \(w_1>0\), then \(A_n+\sum_{j=1}^{n-1}w_jF_{n,\{j\}}\) satisfies \eqref{eq:sign}. It has \(n\) simple roots in \((-1,1)\).

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/editions/schubert-jacobi/schubert.tex#L585) · [Zenodo](https://doi.org/10.5281/zenodo.24780805) · [同文首见](https://github.com/F1Justin/MathLab/blob/5aac568bf0b199fe1bb2efc4ab0efd70de85091f/papers/editions/schubert-jacobi/schubert.tex#L566) · 2026-11-30T23:28:14+08:00

### ML-SCHUBERT-JACOBI-PAPER-LEM-FINITE

[Finite ranks and short prefixes] Each present quotient in \eqref{eq:truncated} is positive if \(n\le256\), if \(H\le128\), or if \(n\ge8H\).

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/editions/schubert-jacobi/schubert.tex#L610) · [Zenodo](https://doi.org/10.5281/zenodo.24780805) · [同文首见](https://github.com/F1Justin/MathLab/blob/2eb35f3859e24f8f89d0f150066dd8766409fc65/papers/editions/schubert-jacobi/schubert.tex#L610) · 2026-12-03T19:27:52+08:00

### ML-SCHUBERT-JACOBI-PAPER-LEM-BANDS

[Finite spectral bands] Suppose \(n\ge257\), \(H\ge129\), \(H>n/8\). Every present quotient is positive if \(r\le19/20\), if \(nu\ge50\), or if \(i=1\).

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/editions/schubert-jacobi/schubert.tex#L657) · [Zenodo](https://doi.org/10.5281/zenodo.24780805) · [同文首见](https://github.com/F1Justin/MathLab/blob/2eb35f3859e24f8f89d0f150066dd8766409fc65/papers/editions/schubert-jacobi/schubert.tex#L657) · 2026-12-03T19:27:52+08:00

### ML-SCHUBERT-JACOBI-PAPER-LEM-EDGE

[Continuous outer certificate] Under the hypotheses of Lemma~\ref{lem:bands}, the three decorated signs hold for \(2\le i\le16\) in the remaining band.

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/editions/schubert-jacobi/schubert.tex#L702) · [Zenodo](https://doi.org/10.5281/zenodo.24780805) · [同文首见](https://github.com/F1Justin/MathLab/blob/2eb35f3859e24f8f89d0f150066dd8766409fc65/papers/editions/schubert-jacobi/schubert.tex#L702) · 2026-12-03T19:27:52+08:00

## WT 指定轮廓宽度

### ML-WT-WIDTH-PAPER-TH-POLES

Suppose \(S=G^2\) in the Laurent ring, with \(G(1)=1\), and reduce \(R=Q/G\). Let \(\mathcal P\) be its poles in \(\C\setminus\{0\}\). If \(\mathcal P\) is empty, then \(w_*(\varepsilon)=O(1)\). Otherwise, write \[ \lambda=\min_{\zeta\in\mathcal P}2|\log|\zeta||,\qquad b=\max_{\substack{\zeta\in\mathcal P\\2|\log|\zeta||=\lambda}}\ord_{\zeta}(R), \] where \(\ord_{\zeta}(R)\) denotes pole order. Then \(\lambda>0\) and, with \(L=\log(1/\varepsilon)\), \begin{equation} w_*(\varepsilon)=\frac{2}{\lambda}\big[L+(b-1)\log L\big]+O(1). \end{equation} The upper construction preserves \(A\) and both costs exactly. If \(H>0\), the pole case gives \[ K_*(\varepsilon)= \frac{16B}{H\lambda^2}L^2+ \frac{32B(b-1)}{H\lambda^2}L\log L+O(L). \] In the no-pole case \(K_*(\varepsilon)=O(1)\) when \(H>0\).

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/editions/wt-width/wt-width.tex#L66) · [Zenodo](https://doi.org/10.5281/zenodo.24990677) · [同文首见](https://github.com/F1Justin/MathLab/blob/3ae9cd9bfd47ce8938f9a89a5a5d5937e72619c5/papers/editions/wt-width/wt-width.tex#L66) · 2026-11-30T23:01:35+08:00

### ML-WT-WIDTH-PAPER-TH-TWOCELL

There are absolute constants \(c,C,\delta>0\), with \(\delta<\log2\), such that for all sufficiently large \(N\) \begin{align*} e_N^{\rm rel}\asymp b_N^{\rm rel}&\asymp 2^{-N}(1+N)^{-3/2},\\ e^{-(\log 2-\delta)N}\le e_N\le b_N&\le C2^{-N/2},\\ b_{2N}&\le C(1+N)^{3/2}e_N,\\ b_N&\le C(1+N)^{3/4}\sqrt{e_N}. \end{align*} For the nonflat table \(\tau\) above, there are full outputs of width \(2N+O(1)\) with the two costs exact and joint error at most \(C(1+N)^2 2^{-N/2}\), uniformly in the allowed \(D\). The exponential loss in the second line holds for every full output with this autocorrelation target.

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/editions/wt-width/wt-width.tex#L188) · [Zenodo](https://doi.org/10.5281/zenodo.24990677) · [同文首见](https://github.com/F1Justin/MathLab/blob/3ae9cd9bfd47ce8938f9a89a5a5d5937e72619c5/papers/editions/wt-width/wt-width.tex#L188) · 2026-11-30T23:01:35+08:00

### ML-WT-WIDTH-PAPER-TH-PELL

Every bounded real even window of mass one and support in \([-w/2,w/2]\) satisfies \[ \|V*V-A\|_1\ge \frac{e^{-3\pi/4}}{1024\cdot6^4\max(w,\sqrt2)^4}. \] Conversely, the infimum of \(\|V*V-A\|_1+\|V*V-A\|_\infty\) in this signed window class is \(O(w^{-4})\) for all sufficiently large \(w\), when the pointwise sign constraint is dropped. In the full problem \eqref{eq:error} we obtain \(w_*(\varepsilon)\gtrsim\varepsilon^{-1/4}\), and \(K_*(\varepsilon)\gtrsim\varepsilon^{-1/2}\) for the indicated box table.

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/editions/wt-width/wt-width.tex#L351) · [Zenodo](https://doi.org/10.5281/zenodo.24990677) · [同文首见](https://github.com/F1Justin/MathLab/blob/3ae9cd9bfd47ce8938f9a89a5a5d5937e72619c5/papers/editions/wt-width/wt-width.tex#L351) · 2026-11-30T23:01:35+08:00

### ML-WT-WIDTH-PAPER-TH-NEAROPTIMAL

Let \(z_0=-\rho+iy\), with \(\rho>0\) and \(y\in(37307/5000,9327/1250)\), be the root of \(e^{-z_0}=1-z_0\) certified in \cite[\S5.1]{aw}. With \(L=\log(1/\Delta)\), uniformly over the single-even subclass as \(\Delta\downarrow0\), \[ \rho W\ge\tfrac12 L-\log L-O(1). \] In particular every such sequence of witnesses has \(\liminf_{\Delta\downarrow0}W/L\ge 1/(2\rho)\).

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/editions/wt-width/wt-width.tex#L432) · [Zenodo](https://doi.org/10.5281/zenodo.24990677) · [同文首见](https://github.com/F1Justin/MathLab/blob/3ae9cd9bfd47ce8938f9a89a5a5d5937e72619c5/papers/editions/wt-width/wt-width.tex#L432) · 2026-11-30T23:01:35+08:00

## 奇数覆盖系统

### ML-ODD-COVERINGS-PAPER-THM

Let \(a\ge1\), let \(q,r\ge5\) be distinct primes, and put \(n=3^a,\ M=(n-1)/2,\ L=(n+1)/2\). Then \[ u(nqr)=Lqr-n(q+r)+M+D_a,\qquad D_a=\begin{cases}0&a=1,\\3&a=2,\\4\cdot 3^{a-2}&a\ge3.\end{cases} \]

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/editions/odd-coverings/ternary-tower.tex#L39) · [Zenodo](https://doi.org/10.5281/zenodo.24990628) · [同文首见](https://github.com/F1Justin/MathLab/blob/04c081563de5b7b9334acf5b7ea7d0f503672a02/papers/editions/odd-coverings/ternary-tower.tex#L34) · 2026-11-29T13:18:59+08:00

### ML-ODD-COVERINGS-PAPER-2

If \(p\ge1\), then \(\delta=(p-1)(AB-1)+Bu+Av+s\). If \(p=0\), then \(\delta\ge mk\) for every \(0\le m\le\min(u,A)\), \(0\le k\le\min(v,B)\).

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/editions/odd-coverings/ternary-tower.tex#L63) · [Zenodo](https://doi.org/10.5281/zenodo.24990628) · [同文首见](https://github.com/F1Justin/MathLab/blob/04c081563de5b7b9334acf5b7ea7d0f503672a02/papers/editions/odd-coverings/ternary-tower.tex#L58) · 2026-11-29T13:18:59+08:00

### ML-ODD-COVERINGS-PAPER-EX

An exclusive assignment exists exactly when \(p\ge b_p\) at every vertex and \(h_p=1\) wherever \(p=b_p\). For the full divisor family of \(N=\prod_{i=1}^k p_i^{a_i}\), this says \(p_i\ge k\) for every \(i\), with \(a_i=1\) at equality.

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/editions/odd-coverings/ternary-tower.tex#L105) · [Zenodo](https://doi.org/10.5281/zenodo.24990628) · [原答复溯源](../harvest/2026-12-09/model-response-audit.md) · [同文首见](https://github.com/F1Justin/MathLab/blob/04c081563de5b7b9334acf5b7ea7d0f503672a02/papers/editions/odd-coverings/ternary-tower.tex#L100) · 2026-11-29T13:18:59+08:00

## 确定性对称单窗

### ML-EVEN-WINDOWS-PAPER-WTGRID-THM

For each input law there are \(D_j\to\infty\) and deterministic even WT pairs \((V_j,T_j)\) of covering length \(2D_j\), with rational breakpoints and heights on finite uniform rational grids (constant on open cells, rational at the boundaries), such that \begin{gather*} \|V_j*V_j-A\|_1+\|V_j*V_j-A\|_\infty\longrightarrow0,\qquad \|V_j*T_j-C_{D_j}^+\|_1+\|V_j*T_j-C_{D_j}^+\|_\infty\longrightarrow0,\\ \|V_j\|_2^2\longrightarrow B,\qquad \|T_j\|_2^2-2D_j\longrightarrow H . \end{gather*} At every stage \(V_j*V_j\ge0\) on \(\R\) and \(V_j*T_j\ge1\) on \([-D_j,D_j]\).

主稿的有理网格与表卷积 L¹ 收敛取书面证明。Lean 的光滑后继定理给表卷积一致收敛、自相关双范数及实际成本。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/editions/even-windows/single-even-window.tex#L49) · [Zenodo](https://doi.org/10.5281/zenodo.24644408) · [Lean 声明及适用范围](../harvest/2026-12-09/formal-scope.md) · [同文首见](https://github.com/F1Justin/MathLab/blob/93f0031bd3355f93ce36b28e807262a549fffa07/papers/editions/even-windows/single-even-window.tex#L49) · 2026-11-29T13:18:51+08:00

### ML-EVEN-WINDOWS-PAPER-SMOOTH

In Theorem~\ref{wtgrid:thm} one may replace the rational-grid condition by \(V_j,T_j\in C_c^\infty(\R)\). The same four limits and pointwise feasibility conditions hold for these even functions.

MathLab.WT.Witness.matched_profile_sequence 覆盖光滑对、自相关 L¹ 及一致收敛、表卷积一致收敛、两类实际成本和点态可行性。表卷积 L¹ 收敛取书面证明。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/editions/even-windows/single-even-window.tex#L64) · [Zenodo](https://doi.org/10.5281/zenodo.24644408) · [Lean 声明及适用范围](../harvest/2026-12-09/formal-scope.md) · [同文首见](https://github.com/F1Justin/MathLab/blob/93f0031bd3355f93ce36b28e807262a549fffa07/papers/editions/even-windows/single-even-window.tex#L64) · 2026-11-29T13:18:51+08:00

### ML-EVEN-WINDOWS-PAPER-INFIMA

Let \(\mathcal E\) be the set of actual cost pairs \((H,B)\) of all feasible laws, allowing all admissible geometries. Let \(\mathcal E_g\) and \(\mathcal E_s\) be the corresponding sets for single even rational-grid and single even smooth compactly supported pairs. Then in \(\mathbb R^2\), \[ \overline{\mathcal E_g}=\overline{\mathcal E_s}=\overline{\mathcal E}. \] The unrestricted, deterministic, symmetric and deterministic symmetric infima of \(2\sqrt{\alpha\beta}\) all equal \(4\sqrt2/3\). The single-pair rational-grid and smooth subclasses each have the same infimum.

Lean 核验光滑对的成本闭包、光滑下确界与四类下确界的相等。网格闭包依书面证明，尖锐值依 Akwei–Williams。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/editions/even-windows/single-even-window.tex#L71) · [Zenodo](https://doi.org/10.5281/zenodo.24644408) · [Lean 声明及适用范围](../harvest/2026-12-09/formal-scope.md) · [同文首见](https://github.com/F1Justin/MathLab/blob/93f0031bd3355f93ce36b28e807262a549fffa07/papers/editions/even-windows/single-even-window.tex#L71) · 2026-11-29T13:18:51+08:00

### ML-EVEN-WINDOWS-PAPER-COSTWIDTH

Take the window with heights \(2/3,1/3\) on the two successive unit cells of \([0,2]\), and the table \(\ind_{[-2,4]}\). For a single even WT window of declared width \(v'\), let \(\varepsilon=\|V*V-A\|_\infty\) in centred coordinates and \(S=\max(2,v')\). For \(S\ge4\), \[ \varepsilon\ge \frac{5}{648eS}\,2^{-S}. \] For any sequence with \(\varepsilon_j\to0\) and \(\limsup_j\alpha_j\beta_j\le10/9\), its sufficient cardinality thresholds in \cite[Theorem~2.3, (1)]{cot} satisfy \[ \liminf_{j\to\infty} \frac{4(1+v'_j\sqrt{\beta_j/\alpha_j})^2}{\log^2(1/\varepsilon_j)} \ \ge\ \frac{10}{9(\log 2)^2}. \]

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/editions/even-windows/single-even-window.tex#L89) · [Zenodo](https://doi.org/10.5281/zenodo.24644408) · [同文首见](https://github.com/F1Justin/MathLab/blob/93f0031bd3355f93ce36b28e807262a549fffa07/papers/editions/even-windows/single-even-window.tex#L89) · 2026-11-29T13:18:51+08:00

## 连续速度跑者相位邻域

### ML-PHASES-PAPER-MAIN

Let $p\ge7$ be prime. Take $Q=(p-1)/2$ if $p\equiv3\pmod4$ and $Q=(p-3)/2$ otherwise. Set $r_0=1/(2Q(p+1))$. On $\max_j|u_j|\le r_0$ one has $F(u)=1/p+M(u)$. Every larger centred cube contains a point where $F(u)>1/p+M(u)$.

MathLab.PhaseNeighbourhood.sharp_phase_neighbourhood 验收精确公式、闭立方体和半宽锐性，Lean 与 NanoDa 两个内核均接受。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/phases/phases.tex#L49) · [Zenodo](https://doi.org/10.5281/zenodo.24990681) · [原答复溯源](../harvest/2026-12-09/model-response-audit.md) · [Lean 声明及适用范围](../harvest/2026-12-09/formal-scope.md) · [同文首见](https://github.com/F1Justin/MathLab/blob/8c3c5cf75840fe262464baa5437f9921dd17255e/papers/phases/phases.tex#L49) · 2026-11-27T19:10:14+08:00

### ML-PHASES-PAPER-TUBE

Let $p\ge7$ be prime. If the order of $2$ in $G$ is odd, then \[ R(u)\le \frac{2(p+1)}{3p-1}\,\frac1p \quad\Longrightarrow\quad F(u)\ge1/p . \]

MathLab.PhaseNeighbourhood.odd_order_phase_neighbourhood 验收闭相位管及加倍奇阶条件，Lean 与 NanoDa 两个内核均接受。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/phases/phases.tex#L115) · [Zenodo](https://doi.org/10.5281/zenodo.24990681) · [原答复溯源](../harvest/2026-12-09/model-response-audit.md) · [Lean 声明及适用范围](../harvest/2026-12-09/formal-scope.md) · [同文首见](https://github.com/F1Justin/MathLab/blob/c9e755fa5f8152eaa89e2195d6c2b0b66b35034a/papers/phases/phases.tex#L104) · 2026-11-26T21:36:11+08:00

## 固定 57 人的最优扩展

### ML-FROZEN-EXTENSION-PAPER-THM-FROZEN

Among configurations obtained from \(B\) by adding one runner with a distinct positive integer speed and arbitrary real phase, the least covering radius is \[ d_*=\frac{1359451}{79000000}. \] The speed is uniquely \(528344\). At that speed the full set of optimal phases modulo one is the closed interval with left endpoint \(4737613/31600000\) and length \(178783/158000000\).

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/runners/frozen-extension.tex#L80) · [Zenodo](https://doi.org/10.5281/zenodo.24990692) · [同文首见](https://github.com/F1Justin/MathLab/blob/ef98c0707e3a9e1b6b66f905aadd24ea6e38cadc/papers/runners/frozen-extension.tex#L80) · 2026-11-26T21:39:44+08:00

### ML-FROZEN-EXTENSION-PAPER-COR-STABILITY

Keep the 57 speeds of \(B\) and move each of its phases by at most \(\epsilon\) in circular distance. With any additional runner the covering radius is at least \(d_*-\epsilon\). At \(\epsilon=1207609/4661000000\) this is \(1/59\).

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/runners/frozen-extension.tex#L170) · [Zenodo](https://doi.org/10.5281/zenodo.24990692) · [同文首见](https://github.com/F1Justin/MathLab/blob/ef98c0707e3a9e1b6b66f905aadd24ea6e38cadc/papers/runners/frozen-extension.tex#L170) · 2026-11-26T21:39:44+08:00

### ML-FROZEN-EXTENSION-PAPER-THM-WEIGHTS

If all runners of \(B\) are retained, appending any seven runners of positive integer speed and arbitrary real phase cannot achieve radius at most \(1/59\). Repeated speeds among the extra runners or between the extra and retained runners are allowed. Consequently a 58-runner configuration of radius at most \(1/59\) can contain at most 50 of the original 57 speed--phase pairs.

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/runners/frozen-extension.tex#L190) · [Zenodo](https://doi.org/10.5281/zenodo.24990692) · [同文首见](https://github.com/F1Justin/MathLab/blob/ef98c0707e3a9e1b6b66f905aadd24ea6e38cadc/papers/runners/frozen-extension.tex#L190) · 2026-11-26T21:39:44+08:00

## 孤独跑者兼容替换

### ML-COMPATIBLE-REPLACEMENTS-PAPER-LEM-PRIMITIVE

[Primitive-residue test] For the rule to cover every time for which a speed it affects was responsible in the even seed, for every \(N\) and admissible odd scale, it is necessary and sufficient that the intervals \[ \left[\frac qv(-1-h_v),\,\frac qv(1-h_v)\right], \qquad v\in P,\quad vk/q+a_v\in\Z , \tag{1} \] cover \([-1,1]\) for every \(q\in Q\) and \(0\le k<q\) with \(\gcd(k,q/2)=1\).

Lean 对指定表给出从原始行覆盖到实际圈覆盖的转移。论文的一般充要判据使用书面证明，速度 46 的极小轨数是单独终点。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/runners/compatible-replacements.tex#L86) · [Zenodo](https://doi.org/10.5281/zenodo.24990686) · [Lean 声明及适用范围](../harvest/2026-12-09/formal-scope.md) · [同文首见](https://github.com/F1Justin/MathLab/blob/ef98c0707e3a9e1b6b66f905aadd24ea6e38cadc/papers/runners/compatible-replacements.tex#L82) · 2026-11-26T21:39:44+08:00

### ML-COMPATIBLE-REPLACEMENTS-PAPER-THM-MAIN

For every \(n\ge1\), \[ E_n\ge \max\left\{\fl{n/125},\ \fl{\frac{36071n-11671970}{4337929}}\right\}. \tag{3} \] Moreover, \[ \liminf_{n\to\infty}\frac{E_n}{n} \ \ge\ \frac{577511}{69406489}. \tag{4} \]

两项内核终点核验 476 人精确覆盖和指定计数环节。一般配方的全范围与 liminf 使用原论文证明和精确复现程序。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/runners/compatible-replacements.tex#L264) · [Zenodo](https://doi.org/10.5281/zenodo.24990686) · [Lean 声明及适用范围](../harvest/2026-12-09/formal-scope.md) · [同文首见](https://github.com/F1Justin/MathLab/blob/8c3c5cf75840fe262464baa5437f9921dd17255e/papers/runners/compatible-replacements.tex#L264) · 2026-11-27T19:10:14+08:00

### ML-COMPATIBLE-REPLACEMENTS-PAPER-PROP-NP

The existence of such a rule of gain at least \(r\) is decidable. With \(L\) in unary and \(r\) given as an integer, the decision problem belongs to NP.

已刊英文学术稿逐条原陈述。有限证书、正式 Lean 声明和重跑范围按对应审计及复现包，保留发表版的量词。

[原文](https://github.com/F1Justin/MathLab/blob/599b7fe1d4a46cbcd5e3983ec37dd3c1b9c602a7/papers/runners/compatible-replacements.tex#L365) · [Zenodo](https://doi.org/10.5281/zenodo.24990686) · [同文首见](https://github.com/F1Justin/MathLab/blob/ef98c0707e3a9e1b6b66f905aadd24ea6e38cadc/papers/runners/compatible-replacements.tex#L358) · 2026-11-26T21:39:44+08:00

## 新增素数后精确覆盖补全

### ML-SINGLETON-STAIRCASE

在 CRT 三轴 p<q<r 的线自由、非空均衡单点集，存在 2≤k≤p 的阶梯正规形。将三轴各分 k 个非空块 X_s,Y_i,Z_j，(s,i,j) 属于阶梯当且仅当循环顺序 s,s+1,…,k−1,0,…,s−1 中 j 先于 i；反向也成立。

定理 1 的正规形。

[原文](https://github.com/F1Justin/MathLab/blob/5aac568bf0b199fe1bb2efc4ab0efd70de85091f/papers/editions/exact-cover-completion/exact-cover-completion.tex) · 2026-11-30T23:28:14+08:00 · [Zenodo](https://doi.org/10.5281/zenodo.24990671) · [原答复溯源](../harvest/2026-12-09/model-response-audit.md)

### ML-SINGLETON-KOREC-COMPLETION

该均衡线自由单点集在基底周期 m=pqr 内能补全当且仅当 k=2，等价于两互补相对盒的并。

定理 1 中的 Korec 1985 定理 1(iii) 重述。

[原文](https://github.com/F1Justin/MathLab/blob/5aac568bf0b199fe1bb2efc4ab0efd70de85091f/papers/editions/exact-cover-completion/exact-cover-completion.tex) · 2026-11-30T23:28:14+08:00 · [Zenodo](https://doi.org/10.5281/zenodo.24990671)

### ML-SINGLETON-CARDINALITY

给定 2≤k≤p，最小基底单点集大小 M_k=(k−1)pq−(k(k−1)/2)(p+q−r)。当 p≥3，最小不可补全集 M_3=2pq−3p−3q+3r；p=2 无障碍。

定理 2；M_2 已见 Korec 1985 定理 2(2.5)。

[原文](https://github.com/F1Justin/MathLab/blob/5aac568bf0b199fe1bb2efc4ab0efd70de85091f/papers/editions/exact-cover-completion/exact-cover-completion.tex) · 2026-11-30T23:28:14+08:00 · [Zenodo](https://doi.org/10.5281/zenodo.24990671)

### ML-SINGLETON-ONE-PRIME

对任何新素数 ℓ∤pqr，将阶梯单点集 R 放在模 ℓ 的第零层并保持其余层无单点，恰能在周期 ℓpqr 补全当且仅当 k≤4。p≥5 时最小障碍 M_5=4pq−10p−10q+10r。

定理 3；五块有限障碍有原整数与 Lean 证书。

[原文](https://github.com/F1Justin/MathLab/blob/5aac568bf0b199fe1bb2efc4ab0efd70de85091f/papers/editions/exact-cover-completion/exact-cover-completion.tex) · 2026-11-30T23:28:14+08:00 · [Zenodo](https://doi.org/10.5281/zenodo.24990671)

## Eulerian 矩阵平方

### ML-EULERIAN-EVENTUAL-FULL-ROW-REAL-ROOTEDNESS

There exists \(N\) such that for every \(n\ge N\), all \(n\) zeros are simple real and the \(n-1\) nonzero ones are negative.

Recovered both the asymptotic join and a stronger explicit join below.

[审计原文](../harvest/2026-12-09/eulerian/eulerian-audit.md)

### ML-EULERIAN-EXPLICIT-FULL-ROW-REAL-ROOTEDNESS

Prior bound \(\log n\ge2{,}000{,}000\). This audit joins the existing endpoint lemmas to the annular refinement at \(\log n\ge1200\).

The disk starts at \(n\ge10^8\), the exterior applies to every row, and \(\sqrt n/50-1\ge\sqrt n/51\) once \(\sqrt n\ge2550\). Both requirements hold at the smaller cutoff.

[审计原文](../harvest/2026-12-09/eulerian/eulerian-audit.md)

### ML-EULERIAN-FINITE-FULL-ROW-CERTIFICATE

Every row \(1\le n\le1040\) has simple strictly negative nonzero roots. The polynomials after division by \(x\) strictly interlace for every adjacent pair within the range.

Read outward-rounded Arb checker and factor \(2^{24}\) sign-clustering argument. Reran an independent standard-library Worpitzky and exact integer Sturm checker for \(1\le n\le33\), including strict adjacent comparisons by signed Cauchy indices. The Phase Six record identifies the \(1040\)-row replay and dependency version.

[审计原文](../harvest/2026-12-09/eulerian/eulerian-audit.md)

### ML-EULERIAN-FIXED-ANNULI-AND-DISK

For every fixed \(0<a<b<\infty\), every zero in \(a\le|x|\le b\) is simple and negative for all sufficiently large \(n\). The later disk result includes \(|x|\le b\) and the simple zero at zero.

Analytic sign argument and complex root counts.

[审计原文](../harvest/2026-12-09/eulerian/eulerian-audit.md)

### ML-EULERIAN-ALL-DEGREE-DISKS

For every \(n\ge1\), every zero in \(|x|\le1\), in \(|x|\le10\), and in \(|x|\le\max(1,e^{-1}n^{1/10000})\) is simple real. For \(n\ge2\) the last result gives at least \(\max(0,\lfloor n(1-21000/\log n)\rfloor)\) simple strictly negative zeros.

Bounds compare conjugate and adjacent poles on full circles. The small-degree portion uses exact root isolation.

[审计原文](../harvest/2026-12-09/eulerian/eulerian-audit.md)

### ML-EULERIAN-ALL-DEGREE-QUARTER-BULK

The real roots in \([-1,-e^{-10}]\) are simple at every degree. The open interval has at least \(\max(0,\lfloor(n+1)/4\rfloor-1)\) distinct roots. At \(n\ge128\), normalized cosine error is below \(0.0036\) and its derivative error below \(0.0053(n+1)\).

Current Git tightened the finite-check wording. The workspace-only copy adds no theorem.

[审计原文](../harvest/2026-12-09/eulerian/eulerian-audit.md)

### ML-EULERIAN-SQUARE-ROOT-DISK-AND-COUNT

For \(n\ge10^8\), all zeros in \(|x|\le\exp(\sqrt n/50-1)\) are simple real. At least \(n-500\sqrt n\) simple strictly negative zeros lie below \(\exp(\sqrt n/50)\). For every \(n\ge1\) at least \(\max(0,n-10000\sqrt n)\) zeros are simple and strictly negative.

The last main section strengthens the introductory simplicity count \(n-1000\sqrt n\). It finds a larger circle at a computed phase and matches its argument-principle count to negative-axis crossings.

[审计原文](../harvest/2026-12-09/eulerian/eulerian-audit.md)

### ML-EULERIAN-POSITIVE-MIDDLE

For each \(\epsilon>0\), along every sequence \(n\to\infty\), \(T=\log|x|\to+\infty\), \(T\le n^{1/2-\epsilon}\), the zeros are eventually simple negative. For \(T\to\infty,\ T=o(\sqrt n)\), tilt by \(r=|(e^{T+i\alpha}-1)/(T+i\alpha)|\). The deficit \(h=n-j\) has mean \(n/\log(nr)(1+o(1))\) and variance \(n/\log^2(nr)(1+o(1))\), uniformly in \(\alpha\).

Analytic mode, pole suppression and two-pole count.

[审计原文](../harvest/2026-12-09/eulerian/eulerian-audit.md)

### ML-EULERIAN-CUBE-ROOT-REGION

For every fixed \(c>0\), all sufficiently large \(n\) have only simple negative zeros in \(T\ge c n^{1/3}\). At \(T\sim\tau n^{1/3}\) the local interference equation is \(\cos(a+b+2\pi\xi)=-e^{-2\pi^2/\tau^3}\cos(a-b)\).

This is an asymptotic local equation and an eventual region theorem. Its multiplier has absolute value \(<1\) for each fixed \(\tau>0\).

[审计原文](../harvest/2026-12-09/eulerian/eulerian-audit.md)

### ML-EULERIAN-SQUARE-ROOT-ANNULUS

For \(\log n\ge1200\), all zeros with \(\sqrt n/51\le T\le100\sqrt n\) are simple negative.

Audited real-coefficient two-root collision via the negative mixed derivative term. The independent mixed estimate has constant \(e^{70}+1\), with the first proof using \(e^{90}\).

[审计原文](../harvest/2026-12-09/eulerian/eulerian-audit.md)

### ML-EULERIAN-EXTERIOR

For every fixed \(c>0\), the region \(T\ge c\sqrt n\) is eventually simple negative. At all degrees the region \(T\ge100\sqrt n\) is simple negative and contains at least \(\max(0,\lfloor\sqrt n/100\rfloor-5)\) roots.

Exact reciprocal double sum, fixed ties and growing two-index modes.

[审计原文](../harvest/2026-12-09/eulerian/eulerian-audit.md)

### ML-EULERIAN-INTEGER-POSITIVE-LOG-PHASE-GRID

For large enough \(n\), at every \(T\ge0\) with \(\Phi_n(T)=k\pi\), the sign of \(H_n(-e^T)\) is \((-1)^k\). Consecutive tests above the counted inner circle isolate one root each. The final achieved integer phase is \(n\pi\). For fixed \(0<a<b\), the real quotient \(H_n(-e^T)/G_n(-(1+e^T)/(T+i\pi))\) is bounded above and away from zero at every such test with \(a\sqrt n\le T\le b\sqrt n\) for large enough \(n\).

Verified the two-case positive Wronskian and the successive regimes \(T^2/n\to\infty\). The existence of an effective bound for real-rootedness does not make the grid’s starting threshold explicit.

[审计原文](../harvest/2026-12-09/eulerian/eulerian-audit.md)

## 恢复的 Schubert 定理

### ML-SCHUBERT-BOUNDED-ROOK-TALL

固定 \(D\)，任意秩 \(n\) 且车数至多 \(D\)、所有列高至少 \(h_0\ge1\) 的棋盘，至多有 \(C_D(1+n/h_0)\) 个非简单负根的例外（含重数）。允许按选定列集赋非负权且同一列集的各行选择同权。特别地，列高至少 \(\delta n\) 时例外数为 \(O_{D,\delta}(1)\)。

原证比较有界车数的传递项及高列惩罚。

[原文](https://github.com/F1Justin/MathLab/blob/41156372c9a6b36cf5b1f85c70bd603544e45ebe/research/priority-frontier/schubert/bounded_rook_density.md) · [审计与证明定位](../harvest/2026-12-09/schubert-gap-audit.md) · 2026-11-29T01:34:36+08:00

### ML-SCHUBERT-CENTRAL-UNRELATED-ROWS

存在绝对 \(a>1\)，任意两个连续秩的正 Schubert 形状在 \(a^{-1}\le |t|\le a\) 内的简单负根严格交替。两形状可无共同前缀。随着阶数增大，各列根数为其秩的正比例。

共同相位窗口统一分离连续秩，有限小秩用闭单纯形紧性和秩奇偶性。

[审计与证明定位](../harvest/2026-12-09/schubert-gap-audit.md) · 最早找到的工作区版本，见来源交叉表

### ML-SCHUBERT-CENTRAL-EXTENSION-QUOTIENT

任意合法追加正部件时，\(Q_{n+1}=(Z_{n+1}-(1+t)Z_n)/t\) 与旧 \(Z_n\) 的环域根严格交替。\(Q_{n+1}\) 的简单负根在角区间 \((a_0,b_0)\) 内为 \(n(b_0-a_0)/\pi+O(n/\log n)\)，一致于追加和区间。

用必须在最后旧时刻正高的 Motzkin 掩码表示 \(tQ\)，转移统一相位和根数估计。

[审计与证明定位](../harvest/2026-12-09/schubert-gap-audit.md) · 最早找到的工作区版本，见来源交叉表

### ML-SCHUBERT-LARGE-GAMMA-ROOTS

存在绝对 \(C\)，每阶任意正 Schubert 形状的 \(\Gamma\) 根在 \(|u|\ge C\) 时全为简单负根。固定 \(j\ge1\)，第 \(j\) 大模根在偶秩渐近于 \(-n^2/[\pi^2(2j-1)^2]\)，奇秩渐近于 \(-n^2/(4\pi^2 j^2)\)，形状上一致。

中心根的奇偶相位格经 Gamma 变量变换。近 \(-1\) 的根在新变量中变成大模。

[审计与证明定位](../harvest/2026-12-09/schubert-gap-audit.md) · 最早找到的工作区版本，见来源交叉表

### ML-SCHUBERT-EXTREME-ROW-MOTION

对充分大 \(n\)，任意合法追加正部件使最近简单负根严格向零移动，并且它是新行唯一模不大于旧最小模的根。\(Q_{n+1}\) 在旧最近根处为正。由互反性，最大模根严格向外移动。

高首 Gamma 系数区域用系数控制，矮棋盘区域比较 Bessel 极限的扰动符号。

[原文](https://github.com/F1Justin/MathLab/blob/edc988fa1396bf400a5e8da12692665ff33508ae/research/priority-frontier/schubert/extreme_row_extension.md) · [审计与证明定位](../harvest/2026-12-09/schubert-gap-audit.md) · 2026-11-29T01:21:32+08:00

### ML-SCHUBERT-SHALLOW-EXTREME-INTERLACING

对 \(h=o(n)\) 个占据行的棋盘，每个固定数目的两端根名次在连续旧新行中最终严格交错。相应 \(Q_{n+1}\) 两端根为简单负根并和旧 \(Z_n\) 交错。

同一 \(n^2u\) 标度下的一阶位移及负根 Bessel 乘积比较。

[原文](https://github.com/F1Justin/MathLab/blob/edc988fa1396bf400a5e8da12692665ff33508ae/research/priority-frontier/schubert/extreme_row_extension.md) · [审计与证明定位](../harvest/2026-12-09/schubert-gap-audit.md) · 2026-11-29T01:21:32+08:00

### ML-SCHUBERT-SINGLE-COLUMN-ROW-TRANSFER

令 \(F_m=A_m+\sum_{j=1}^{n-2} w_j(A_m-A_jA_{m-j})\)，其中 \(m=n-1,n\)。任意 \(n\ge3,w_j\ge0\) 有严格交错。新末切加入任意非负权后仍成立（也含 \(n=2\)）。单位权下覆盖 \(\lambda_2\le2\) 的合法追加，且 \(Q_n\) 严格交错 \(Z_{n-1}\)。

原离散切割比较以 Jacobi 共同符号传递严格行间间隔。

[原文](https://github.com/F1Justin/MathLab/blob/d26b6b49da026c2fb203f2cf4199834ef8e7d382/research/priority-frontier/schubert/discrete_cut_interlacing.md) · [审计与证明定位](../harvest/2026-12-09/schubert-gap-audit.md) · 2026-11-29T00:16:19+08:00

### ML-SCHUBERT-TWO-ROW-EXTENSION

在任意合法阶数，对仅前两行有单元的棋盘追加一个单位部件。空项系数为 1，三个非空行掩码可取任意独立非负系数。新旧行与相应行差具有严格行间交错。单位权下包括 \(\lambda_4\le1\)。

Jacobi 的两行掩码传递。

[原文](https://github.com/F1Justin/MathLab/blob/87b42ae07ebbf6b93bec8e3e01c53f81d64553ef/research/priority-frontier/schubert/two_row_extension.md) · [审计与证明定位](../harvest/2026-12-09/schubert-gap-audit.md) · 2026-11-28T23:17:57+08:00

### ML-SCHUBERT-FIXED-BOARD-WINDING

固定带权顶部棋盘，若其边界多项式无单位圆根且有 \(q\) 个开圆盘根（含重数），充分长的单位尾给出 \(n-2q\) 个简单负根和 \(2q\) 个非实根，连续秩的实根严格交错。

有限边界多项式的辐角计算和尾部近似。

[原文](https://github.com/F1Justin/MathLab/blob/6040df4f950797344950becaba09d930d424fac8/research/priority-frontier/schubert/rook_jacobi.md) · [审计与证明定位](../harvest/2026-12-09/schubert-gap-audit.md) · 2026-11-28T23:17:30+08:00

### ML-SCHUBERT-THREE-ROW-PLACEMENT-WEIGHTS

当至多三行被占据，且空车放置的权为 1 时，允许给每个非空放置任意独立非负整组权。变换行共享严格的 \(A_{n-1}\) 交错多项式，故有 \(n\) 个简单负根。

逐行掩码的精确 Jacobi 节点符号。

[原文](https://github.com/F1Justin/MathLab/blob/6040df4f950797344950becaba09d930d424fac8/research/priority-frontier/schubert/rook_jacobi.md) · [审计与证明定位](../harvest/2026-12-09/schubert-gap-audit.md) · 2026-11-28T23:17:30+08:00

### ML-SCHUBERT-HORIZONTAL-FULL-EXTENSION

每个秩 \(n\ge2\)、任意正形状 \(\lambda\)，加入 \(q\ge(n-1)+384(n-1)^2\) 个单位全高列，即取 \(\lambda+(q^n)\)。旧列可带任意有限非负独立权，变换行由 \(A_{n-1}\) 严格交错，因此有 \(n\) 个简单负根。

全高掩码支配遗漏掩码的几何和。

[原文](https://github.com/F1Justin/MathLab/blob/4ed64eee02c4b5731055c5d30b4256ebb3a05585/research/priority-frontier/schubert/horizontal_extension.md) · [审计与证明定位](../harvest/2026-12-09/schubert-gap-audit.md) · 2026-11-28T23:17:36+08:00

### ML-SCHUBERT-WIDTH-LINEAR-IN-HEIGHT

有绝对 \(C,N_0\)，每个 \(n\ge N_0\)、\(1\le h<n\)，含至少 \(Ch\) 个单位全高列的带权 Schubert 棋盘有 \(n\) 个简单负根，变换行由 \(A_{n-1}\) 严格交错。\(h\ge2\) 时也可仅要求倒数第二非空行宽 \(w\ge Ch\)，末行可取 \(1\le b\le w\)，前 \(w\) 列单位权，其余列独立非负权。

Jacobi 截断卷积的节点正性，Bessel 有限部分另有严格区间证书。

[原文](https://github.com/F1Justin/MathLab/blob/4416c8288de4d544175798a08ccadfedb9b5cce5/research/priority-frontier/schubert/wide_ferrers_prefix.md) · [审计与证明定位](../harvest/2026-12-09/schubert-gap-audit.md) · 2026-11-29T01:27:18+08:00

### ML-SCHUBERT-RECTANGULAR-UNIT-WEIGHTS

对每个 \(\varepsilon>0\) 有 \(N_\varepsilon\)，所有 \(n\ge N_\varepsilon\) 与单位权矩形 \(1\le h<n,\ w\ge\varepsilon h\) 有全部 \(n\) 个简单负根。沿 \(h\to\infty\) 的此类序列，最终 \(A_{n-1}\) 是严格交错多项式。

按固定顶板和增长高板两个区段使用边界及卷积。

[原文](https://github.com/F1Justin/MathLab/blob/d398e4a99edb5d82c8a289d82fe40a300b73b4e5/research/priority-frontier/schubert/proportional_rectangles.md) · [审计与证明定位](../harvest/2026-12-09/schubert-gap-audit.md) · 2026-11-29T01:57:31+08:00

### ML-SCHUBERT-ONE-THIRD-CELL-ACTIVITY

每个秩、任意有限带单元权 \(w_e\ge0\) 的棋盘，若 \(\sum_e w_e/(1+w_e)\le1/3\)，普通 Jacobi 临界点严格交错变换行。所有 \(n\) 个根简单负实。

占据行阶乘矩、精确节点能量与严格余量。

[原文](https://github.com/F1Justin/MathLab/blob/147900d87aa95879d253a3e1337dff97a76e4d26/research/phase-ten/schubert/one-third-cell-activity.md) · [审计与证明定位](../harvest/2026-12-09/schubert-gap-audit.md) · 2026-12-02T20:42:25+08:00

### ML-SCHUBERT-ONE-TENTH-ADJACENT-ACTIVITY

对保留原单元及其权的相邻秩扩展，若新板总单元活动度不超过 \(1/10\)，两条实际变换行严格交错。

逐实际根位置的扰动与交错计数。

[原文](https://github.com/F1Justin/MathLab/blob/147900d87aa95879d253a3e1337dff97a76e4d26/research/phase-ten/schubert/one-tenth-adjacent-activity.md) · [审计与证明定位](../harvest/2026-12-09/schubert-gap-audit.md) · 2026-12-02T20:42:25+08:00

### ML-SCHUBERT-UNRESTRICTED-LAST-CELL-ROW

若旧板单元活动度不超过 \(1/12\)，追加合法末行的活动度可任取，旧新两条实际变换行严格交错。

新末行单独处理，旧行小扰动保持严格序。

[原文](https://github.com/F1Justin/MathLab/blob/147900d87aa95879d253a3e1337dff97a76e4d26/research/phase-ten/schubert/unrestricted-last-cell-activity.md) · [审计与证明定位](../harvest/2026-12-09/schubert-gap-audit.md) · 2026-12-02T20:42:25+08:00

### ML-SCHUBERT-DISTANCE-WEIGHTED-STRONG-FAMILY

每秩允许一族两两不兼容的任意强权单元。若族外活动度 \(T\le\bar d/(12000n)\)，其中 \(\bar d\) 是权加权的端点距离，Jacobi 临界点严格交错。单强格可用 \(d/(6000n)\)，均匀强列可用 \(H/(48000n)\)。

按强族一阶项与族外误差的真实节点比较。

[原文](https://github.com/F1Justin/MathLab/blob/a986fcfc9cc1a35eb948e07150fb340167322c34/research/phase-ten/schubert/distance-weighted-strong-column.md) · [审计与证明定位](../harvest/2026-12-09/schubert-gap-audit.md) · 2026-12-02T22:20:48+08:00

### ML-SCHUBERT-MACROSCOPIC-FLAGS

任给固定 \(m\ge1\)，存在 \(N_m,\eta_m>0\)。任意 \(n\ge N_m\)，若 \(m\) 个高列的高度都落在 \([(1-\eta_m)n,n-1]\)，任意短列数量及独立非负权下 \(Z\) 恰有 \(n\) 个简单负根。

所有高列标记组的正 Bessel 系数与真实节点界。

[原文](https://github.com/F1Justin/MathLab/blob/eb9060d1789b3971308350b7feae35c765a4c946/research/phase-ten/schubert/many-flags.md) · [审计与证明定位](../harvest/2026-12-09/schubert-gap-audit.md) · 2026-12-01T22:39:43+08:00

### ML-SCHUBERT-ONE-SHORT-MANY-NEAR-FULL

任给固定 \(m\ge2\)，存在 \(\epsilon_m,\eta_m>0,N_m\)。当 \(n\ge N_m\)、第一指定列高 \(1\le H_1\le\epsilon_m n\)、其余 \(m-1\) 高度都在 \([(1-\eta_m)n,n-1]\)，任意短列数量和权的棋盘有 \(n\) 个简单负根。

分离小列与近满列的复合符号。

[原文](https://github.com/F1Justin/MathLab/blob/eb9060d1789b3971308350b7feae35c765a4c946/research/phase-ten/schubert/one-short-many-full.md) · [审计与证明定位](../harvest/2026-12-09/schubert-gap-audit.md) · 2026-12-01T22:39:43+08:00

### ML-SCHUBERT-THREE-SEPARATED-HEIGHTS

每个固定 \(a\in(0,1)\) 有 \(\epsilon(a),B(a),N(a)>0\)。\(n\ge N(a)\) 且 \(H\le\epsilon(a)n,\ K\ge B(a),\ L\ge an,\ 1\le H\le K\le L<n\) 时，任意短列数量及非负独立权的三指定列棋盘有 \(n\) 个简单负根。

有限临界和高频区段分别比较，覆盖三高但高度可相等。

[原文](https://github.com/F1Justin/MathLab/blob/3215ad45f85b4c04329c3175be6bc2d8a7e7599f/research/phase-ten/schubert/three-separated-heights.md) · [审计与证明定位](../harvest/2026-12-09/schubert-gap-audit.md) · 2026-12-01T22:39:43+08:00

### ML-SCHUBERT-TOP-NINE-TERMINAL-HEIGHTS

充分大 \(n\) 时，任意数量、任意混合取自 \(n-9,\ldots,n-1\) 的列及任意短列，带任意独立非负列权，有 \(n\) 个简单负根。

可行嵌套终端容量的有限枚举，与大秩转移相接。

[原文](https://github.com/F1Justin/MathLab/blob/6170e78496ed14933f163bcbd93762c28312ea2c/research/phase-ten/schubert/terminal-cardinality-certificate.md) · [审计与证明定位](../harvest/2026-12-09/schubert-gap-audit.md) · 2026-12-02T15:12:21+08:00

### ML-SCHUBERT-TWO-FIXED-TERMINAL-HEIGHTS

对每个充分大的固定整数 \(d\)，充分大 \(n\) 允许高度 \(n-1-d,n-1\) 的任意混合与数量、任意短列和独立非负权，仍有 \(n\) 个简单负根。

全基数复圆盘符号与固定亏损端点转移。

[原文](https://github.com/F1Justin/MathLab/blob/7a9b6b4559d0f29f47f9e89436bc91dbb67aadd0/research/phase-ten/schubert/all-cardinality-disk.md) · [审计与证明定位](../harvest/2026-12-09/schubert-gap-audit.md) · 2026-12-02T18:59:40+08:00

### ML-SCHUBERT-ONE-TERMINAL-EXCEPTION

对每个充分大的固定整数 \(d\)，存在统一 \(N_d\)。任意 \(n\ge N_d\)，允许任意数量的 \(n-1-d\) 列、一个 \(n-1-f,\ 0\le f\le d\) 的异常列，以及任意短列及权，得到 \(n\) 个简单负根。

终端异常高度三角的严格转移。

[原文](https://github.com/F1Justin/MathLab/blob/e6c1f0c8ab67dd7e6c004779508e94c3e748690e/research/phase-ten/schubert/arbitrary-exceptional-height.md) · [审计与证明定位](../harvest/2026-12-09/schubert-gap-audit.md) · 2026-12-02T16:54:40+08:00

### ML-SCHUBERT-CLUSTERED-TERMINAL-EXCEPTIONS

给定固定 \(k\ge1\)，存在 \(\epsilon_k>0\)。先固定充分大的 \(d\)，再对充分大 \(n\)，允许高度 \(n-1-d\) 的任意列、至多 \(k\) 个在它上方 \(\epsilon_kd\) 以内的异常列、短列及独立非负权，得到 \(n\) 个简单负根。

在固定异常数下的端点聚簇正性。

[原文](https://github.com/F1Justin/MathLab/blob/7d11076993ba2834aaa851d858cf9e41473abd24/research/phase-ten/schubert/clustered-exceptional-heights.md) · [审计与证明定位](../harvest/2026-12-09/schubert-gap-audit.md) · 2026-12-02T17:59:25+08:00

### ML-SCHUBERT-FOURTH-NODE-ALL-RANKS

每个 \(n\ge8\)、\(1\le H\le K<n\)，任意短列数与非负独立权，第四正 Jacobi 节点的每个实际双列混合组有严格外向符号。

低秩整数区间、三半波、短原点与有限 Fourier 四掩码有向插值合并，核对 \(n\ge134\) 的全部物理格片。

[原文](https://github.com/F1Justin/MathLab/blob/147900d87aa95879d253a3e1337dff97a76e4d26/research/phase-ten/schubert/finite-fourier-triangle.md) · [审计与证明定位](../harvest/2026-12-09/schubert-fourth-node.md) · 2026-12-02T19:51:14+08:00

### ML-SCHUBERT-MOTZKIN-SECOND-LARGEST

给定 \(n\ge2,\ 1\le p\le\lfloor n/2\rfloor\)，从含 \(p\) 个上步的长 \(n\) Motzkin 游程中均匀抽样。其正内点数 \(H\) 与均匀 \((p+1)\)-子集 \([n]\) 的第二大元同分布。

Lagrange 反演提取 Motzkin 递推的正内点系数。

[原文](https://github.com/F1Justin/MathLab/blob/755db431ed8faec41423c9e3eb5a50ea873308d8/research/phase-ten/schubert/full-columns-total-positivity.md) · [审计与证明定位](../harvest/2026-12-09/schubert-gap-audit.md) · 2026-12-02T01:19:00+08:00

### ML-SCHUBERT-FULL-COLUMN-TOTAL-POSITIVITY

固定 \(n\ge2\)，令 \(G_{n,p,m}\) 数有 \(p\) 个上步的 Motzkin 游程及 \(m\) 个指定全高列的配对。\(1\le p\le\lfloor n/2\rfloor,\ 0\le m\le n-1\) 的矩阵所有方子式严格正。把 \(p=0\) 行加入后全非负，使用第零行的子式恰在包含第零列时严格正。

第二大元分布和严格正的组合矩阵乘积。

[原文](https://github.com/F1Justin/MathLab/blob/755db431ed8faec41423c9e3eb5a50ea873308d8/research/phase-ten/schubert/full-columns-total-positivity.md) · [审计与证明定位](../harvest/2026-12-09/schubert-gap-audit.md) · 2026-12-02T01:19:00+08:00

### ML-SCHUBERT-MOTZKIN-POSITIVE-RUNS

固定 Motzkin 游程长度 \(n\)、上步数 \(p\ge1\) 和正内点数 \(H=h\)。正片段数 \(C\) 满足 \(C-1\sim\mathrm{Hypergeom}(n-p-1,n-h-1,p-1)\)。

正游程与零隙组合数，Vandermonde 归一化。

[原文](https://github.com/F1Justin/MathLab/blob/0704a564a2e25128ae70dee3d2b2a36e9a2e57d1/research/phase-ten/schubert/two-prefix-occupation.md) · [审计与证明定位](../harvest/2026-12-09/schubert-gap-audit.md) · 2026-12-02T14:09:37+08:00

### ML-SCHUBERT-GEGENBAUER-PRODUCT-MINORS

对每阶 \(s\ge2\)，对每个总度数，Gegenbauer 全乘积线性化概率矩阵（含三角支撑外的零）的所有至 \(s\) 阶子式非负，当且仅当 \(\lambda\) 为正整数或 \(\lambda>s-1\)。

因式分解的行列式和符号判别。

[原文](https://github.com/F1Justin/MathLab/blob/c64df122de2545c8c511a83a8949eb53a0fa20d8/research/phase-ten/schubert/gegenbauer-consecutive-minors.md) · [审计与证明定位](../harvest/2026-12-09/schubert-gap-audit.md) · 2026-12-02T17:59:25+08:00

## 恢复的集合划分定理

### ML-PART-ORDERED-QUINTIC-ALL

每个整数 \(j\ge2,\ 5j\le n<6j\)，有序划分按大小至少 \(j\) 的块数生成的多项式有五个不同的负根。

Schubr 处理 \(j\le4\)，原解析符号处理 \(j\ge32\)，准确整数 Sturm 处理其余。

[原文](https://github.com/F1Justin/MathLab/blob/5b9fb09a3f2d9bbf608beb2d251d5e54df17f7d8/research/phase-ten/ordered/ordered-quintics.md) · [审计与证明定位](../harvest/2026-12-09/ordered-quintics.md) · 2026-12-03T19:23:40+08:00

### ML-PART-DEGREE-FIVE-SHAPE-INTERVAL

存在跨秩与截止统一的 \(\epsilon>0\)，所有 \(j\ge2,\ \lfloor n/j\rfloor\le5\) 的 Gamma 行，在 \(1-\epsilon<\kappa<1+\epsilon\) 有且仅有 \(\lfloor n/j\rfloor\) 个简单负根。

大秩由 \(j\ge n/6\) 的全形状定理处理。剩余有限行在形状一处简单，连续性保留各负根隔离区间。

[原文](https://github.com/F1Justin/MathLab/blob/eb9060d1789b3971308350b7feae35c765a4c946/research/phase-ten/ordered/all-shapes-proportional.md) · [审计与证明定位](../harvest/2026-12-09/ordered-quintics.md) · 2026-12-01T22:39:43+08:00

### ML-PART-THRESHOLD-FOUR-INNER-BOUND

取 \(A=z+z^2/2+z^3/6,\ P_n(t)=n![z^n]e^{A+t(e^z-1-A)}\)，令 \(r+r^2+r^3/2=n,\ q=r^{-1/3},a=r+1-q\)。每个 \(n\ge1928\) 有 \(P_n(-U_n)<0\)，其中 \(U_n=e^{-a}(A'(a)-(n+1)/a+13/(4q))/(1-e^{-a}A'(a))\)。

改折等高围线的实积分由分片区间控制，接原包络与尾积分界。

[审计与证明定位](../harvest/2026-12-09/threshold-audit.md) · 2026-11-28 22:22 +08:00（原工作区时间）

### ML-PART-GAMMA-GROWING-EXTERIOR-SHIFTS

固定 \(j\)，独立参数 \((a,\kappa)\) 在正紧矩形中时，存在 \(B,N,\epsilon>0\)，每个 \(n\ge N\) 的根 \(x\le-B\) 及每个 \(0<|h|(\kappa j!/|x|)^{1/j}\le\epsilon\) 的有符号整数步长，\(P_{n+h}(x)/P_n'(x)\) 的符号为 \(-\operatorname{sgn}(h)(-1)^{\lfloor(|h|-1)/j\rfloor}\)。固定外部根名次的可用位移窗口为线性阶。

有界相位段的指数截面与增长段的统一两项转移。

[原文](https://github.com/F1Justin/MathLab/blob/6170e78496ed14933f163bcbd93762c28312ea2c/research/phase-ten/ordered/root-dependent-exterior-interlacing.md) · [审计与证明定位](../harvest/2026-12-09/late-partition-archive-audit.md) · 2026-12-02T15:12:21+08:00

### ML-PART-ROD-INDEPENDENT-EXPONENT

每个固定 \(j\ge2,A>0\)，存在 \(\xi_j(A)>0\)。对所有 \(0<a\le A,\ 0\le\xi\le\xi_j(A)\)，分母 \(1-X_\xi(z)-xz^jU_j(\xi z)\) 的行在所有阶具严格 \(j\) 窗。杆端点 \(\xi=0\) 可用任意 \(a>0\)。

杆模型扰动、有限秩和一致最终行界。

[原文](https://github.com/F1Justin/MathLab/blob/e6c1f0c8ab67dd7e6c004779508e94c3e748690e/research/phase-ten/ordered/rod-exponent-strip.md) · [审计与证明定位](../harvest/2026-12-09/late-partition-archive-audit.md) · 2026-12-02T17:13:20+08:00

### ML-PART-GAMMA-QUADRATIC-ALGEBRAIC-BOUNDARY

在阈值二，每个有界形状区间 \((0,K]\) 内，全阶实根形状集和全阶严格两步交错形状集各自只有有限多个边界点，且均为代数数。后一形状集包含 1 的一个开邻域。

一致最终行界把边界限制在有限判别式及结式；形状一单独检查。

[原文](https://github.com/F1Justin/MathLab/blob/7d11076993ba2834aaa851d858cf9e41473abd24/research/phase-ten/ordered/quadratic-shape-boundaries.md) · [审计与证明定位](../harvest/2026-12-09/late-partition-archive-audit.md) · 2026-12-02T17:59:25+08:00

### ML-PART-GAMMA-QUADRATIC-BULK

阈值二的 Gamma 二次归一化中，任取正参数紧矩形，行经验分布与极限 \(2\theta(t)/\pi\) 的 CDF 一致距离为 \(O(1/n)\)。

固定参数矩形上的叠加相位和严格计数。

[原文](https://github.com/F1Justin/MathLab/blob/618c1436286434b1f692823e6122261afa6525b6/research/phase-ten/ordered/quadratic-bulk-law.md) · [审计与证明定位](../harvest/2026-12-09/late-partition-archive-audit.md) · 2026-12-02T14:47:04+08:00

### ML-PART-INVERSE-TRUNCATED-EXPONENTIAL

每个 \(j\ge2\) 的 \(Y_j(w)=\sum_{k\ge j}w^k/k!\) 的主逆 \(W_j\)，有 \(W_j(t)=\int_0^\infty\log(1+t/b)\,d\tau_j(b)\)，\(\tau_j\) 是有光滑正密度、几何均值为一的概率律。

主逆的复几何与钥孔路径给对数表示。

[原文](https://github.com/F1Justin/MathLab/blob/de2d33227cfddfde652c76516f4763d3d902df03/research/phase-ten/ordered/inverse-truncated-exponential.md) · [审计与证明定位](../harvest/2026-12-09/late-partition-archive-audit.md) · 2026-12-02T21:33:18+08:00

### ML-PART-INVERSE-MELLIN-TAILS

若 \(A_j\sim\tau_j\)，则 \(A_j^{1/j}\) 弱收敛到 \([0,e]\) 均匀律，所有 \(s>-1\) 的矩收敛。原 Mellin 积分给 \(-1/j<p<1\) 的范围，并给固定 \(v>1\) 的尾部速率 \(v-1-\log v\) 及高斯过渡因子 \(\phi/\Phi\)。

截断指数的 Poisson 尾及积分奇点分析。

[原文](https://github.com/F1Justin/MathLab/blob/de2d33227cfddfde652c76516f4763d3d902df03/research/phase-ten/ordered/inverse-mellin-and-tails.md) · [审计与证明定位](../harvest/2026-12-09/late-partition-archive-audit.md) · 2026-12-02T21:33:18+08:00

### ML-PART-GAMMA-COMPLEX-LOG-VARIANCE

以 \(T=-\eta^j Z/(j!\kappa),\ X(\eta)=\kappa\) 归一化极限零点后，所有 \(j,\kappa\) 有 \(\mathbb E\log|T|=0\)，\(\operatorname{Var}\log|T|=V_j(\eta)+\mathbb E(\arg T)^2\)。对 \(j\ge3\) 实际方差至少有一个内部全局极小值。

在扇区上延拓收敛的 Mellin 差，取对数二阶导数。

[原文](https://github.com/F1Justin/MathLab/blob/4885fca0b3030e308652657ebe9e31b2977c051c/research/phase-ten/ordered/complex-logarithmic-spread.md) · [审计与证明定位](../harvest/2026-12-09/late-partition-archive-audit.md) · 2026-12-02T17:28:08+08:00

### ML-PART-GAMMA-LOG-DEPTH

固定 \(j\)，先取行极限，再令 \(\eta\to\infty\)。\(\eta\,\Pr(|Z_\kappa|\le e^{-\beta\eta})\to j/\beta\) 对 \(0<\beta<1\)，对 \(\beta>1\) 则为零。深度测度为 \(j\beta^{-2}\mathbf 1_{(0,1)}\,d\beta+j\delta_1\)。任意 \(L\to\infty,\ L=o(\eta)\) 下 \(L\Pr(|Z_\kappa|\le\kappa e^{-tL})\to j/t\) 对 \(t>0\)。

Jensen 及割线读出尺度变化。

[原文](https://github.com/F1Justin/MathLab/blob/d33d88a4fe92bbd5f9c659cbb0c17dcb4f11da1c/research/phase-ten/ordered/all-cutoff-large-shape-scales.md) · [审计与证明定位](../harvest/2026-12-09/late-partition-archive-audit.md) · 2026-12-02T18:28:49+08:00

### ML-PART-GAMMA-SMALL-ACTIVITY-HIGH-DEGREE

每个满足 \(j/\sqrt{n\log(2n)}\to\infty\) 且 \(n/(j\sqrt\kappa)\to0\) 的正有限形状序列，最终所有根简单负实。

系数集中与强分离根准则。

[原文](https://github.com/F1Justin/MathLab/blob/eb9060d1789b3971308350b7feae35c765a4c946/research/phase-ten/ordered/growing-degrees.md) · [审计与证明定位](../harvest/2026-12-09/late-partition-archive-audit.md) · 2026-12-01T22:39:43+08:00

### ML-PART-HETEROGENEOUS-SINGLETON-DELETION

阈值二，将单元块 \(i\) 权取为 \(1-b_i+b_i t\)，每个 \(0\le b_i\le1\)，其余块权为 \(t\)。全阶实根，负根都简单，零根恰在某个 \(b_i=1\) 时以一次出现。除零后，通常插入严格交错且新最右根在右；首次插入 \(b_i=1\) 时同阶且相应根严格左移。

精确标签插入与各单删除的共同归纳。

[原文](https://github.com/F1Justin/MathLab/blob/a0d370934f8e4dcbe7cf8bf36b767ae2c0d73d9c/research/phase-ten/elementary/weighted-singleton-interlacing.md) · [审计与证明定位](../harvest/2026-12-09/late-partition-archive-audit.md) · 2026-12-02T00:32:11+08:00

### ML-PART-DENSE-FIXED-DEFICIT-SMALL-ACTIVITY

固定 \(j\ge4,r=j-1,h\ge0,K<\infty\)，充分大 \(n\) 时所有 \(0<\lambda\le\min(1,K/n)\) 有 \(U_{n-r,n-r-h,\lambda}\prec U_{n,n-h,\lambda}\)，根简单负实，后者相应根速度为正。对 \(0<\lambda\le1\)，两行在 \(n\to\infty, |t|/n\to\infty\) 的范围不能有共同负根。

两幂鞍与固定亏损的精确截面导数。

[原文](https://github.com/F1Justin/MathLab/blob/7d11076993ba2834aaa851d858cf9e41473abd24/research/phase-ten/elementary/fixed-ineligible-two-powers.md) · [审计与证明定位](../harvest/2026-12-09/late-partition-archive-audit.md) · 2026-12-02T17:59:25+08:00

### ML-PART-TAGGED-AIRY-MOTION

固定 \(j\ge4,r=j-1\)。若 \(r\le e\le n,\ 0<\lambda\le1,\ \lambda(e+1)^r\le K n^{r-1+(r+1)/(3r)}\)，充分大 \(n\) 的每个指定平移 Airy 邻域恰有一个简单实根 \(t_\ell\)。原折叠半径 \(a\) 下，\(dt_\ell/d\lambda\sim r\binom er a^{r-1}/[n^rT_j'(a)]\)。

带标记鞍点在活度趋零时仍一致。

[原文](https://github.com/F1Justin/MathLab/blob/d33d88a4fe92bbd5f9c659cbb0c17dcb4f11da1c/research/phase-ten/elementary/airy-root-velocity.md) · [审计与证明定位](../harvest/2026-12-09/late-partition-archive-audit.md) · 2026-12-02T18:28:49+08:00

### ML-PART-TAGGED-ZERO-CROSSINGS

固定 \(j\ge4,r=j-1,e\)，在充分大 \(n\) 时零标记有 \(\lfloor e/r\rfloor\) 个简单正活动度交点。若 \(-\rho_i\) 是对应匹配多项式根，则 \(\lambda_i/n^{r-1}\to \rho_i/(r-1)!\)。当 \(r\le e<2r\) 且普通行满足有向比较时，整行在任意正活动度都为简单实根。

零标记的匹配多项式极限和两个行多项式的线性组合。

[原文](https://github.com/F1Justin/MathLab/blob/755db431ed8faec41423c9e3eb5a50ea873308d8/research/phase-ten/elementary/positive-mark-crossings.md) · [审计与证明定位](../harvest/2026-12-09/late-partition-archive-audit.md) · 2026-12-02T01:19:00+08:00

### ML-PART-SAMPLED-MOVING-POSITIVE-FRACTION

固定 \(j\ge4\)，充分大 \(n\) 时对每个 \(d>0\)，最左 \(\lfloor c_j n\rfloor\) 个采样锚点简单负实、随 \(d\) 严格右移，且满足 \(AC<0\)。固定名次在 \(d/M^{j-3}\to\lambda>0\) 有由循环指数截面导出的交叉极限。

尖锐外端比较和全强度位置控制。

[原文](https://github.com/F1Justin/MathLab/blob/d26de8113f17fb9dec1f26eafa6ba3633f131fcb/research/phase-nine/elementary/positive-density-anchors.md) · [审计与证明定位](../harvest/2026-12-09/late-partition-archive-audit.md) · 2026-12-01T20:46:40+08:00

### ML-PART-FINITE-COMPLEX-MASS

对普通划分多项式，\(n=10^{100},j=340\) 时超过 \(10^{88}\) 个根非实（含重数）。同一比较还证实角模量单调性在 \(\pi/2,3\pi/4\) 失败。

角窗与余项的有限 Arb 验收，参数固定。

[原文](https://github.com/F1Justin/MathLab/blob/f6c5297508f1a84b2c9c8647d4eaffce9cac6ed7/research/priority-frontier/partitions/finite_alias_certificate.md) · [审计与证明定位](../harvest/2026-12-09/threshold-audit.md) · 2026-11-29T01:02:32+08:00

### ML-PART-OUTER-TWELVE-ALL-AGES

对 \(j=5,6,7,8,\ n\ge0\)，普通划分行的 \(\min(12,\lfloor n/j\rfloor)\) 个最外根负且简单。如果余下根存在，其模都严格更小。

倒数系数紧化、组合界及有限区间覆盖。

[原文](https://github.com/F1Justin/MathLab/blob/58dbff7ba3472659f5f2219bfdba138a192a0ac1/research/phase-three/outer_roots.md) · [审计与证明定位](../harvest/2026-12-09/threshold-audit.md) · 2026-11-29T11:28:11+08:00

## 恢复的 Wiener–Turán 定理

### ML-WT-JOINT-RELAXED-TWO-CELL

对 2:1 双单元目标及其固定左边表，保留实偶和单位质量、支撑和平台、全线两范数及实际成本 \(B=5/9,H=8\)，松开两个逐点卷积约束。\(L=\log(1/\varepsilon)\) 时最小声明宽度为 \((2/\log2)(L-\tfrac12\log L)+O(1)\)。

去卷积边缘在 \(-2\) 处有逆平方根分支。外部系数测试下界允许非网格窗表，截断和均值零扰动给同阶上界。

[审计与证明定位](../harvest/2026-12-09/wt-archive-audit.md) · 2026-11-30 18:16 +08:00（归档回执）

### ML-WT-QUADRATIC-SAMPLED-DEFECT

对 2:1 目标，窗在 \([-N,N]\) 上且 \(\delta=\|V*V-A\|_1\le c_0(1+N)^{-8}\)，导出对称 Laurent \(D\) 使 \(D(1)=1\)。对 \(q=1+\theta(z+z^{-1}-2)\)、\(0<\theta\le2/(100N)\)，有 \(\|D-qG\|_1\le C(1+N)^{11}\delta\)，而 \([2GD-qP]_k,[D^2]_k\ge-C(1+N)^{22}\delta^2\)。

正的平滑连续平方减去平滑误差的平方，逐系数控制。

[审计与证明定位](../harvest/2026-12-09/wt-archive-audit.md) · 2026-11-30 20:01 +08:00（归档回执）

### ML-WT-FIXED-IRRATIONAL-BOX-TABLE

令 \(s=\sqrt2\)，\(A\) 为两中心质量一箱窗宽 \(1,s\) 的自相关均值，固定 \(T=\mathbf1_{[-3s/2,3s/2]}\)。不存在实偶质量一窗序列同时有 \(V*V\to A\) 于 \(L^1,L^\infty\)，且 \(T*V\to1\) 在 \([-s,s]\) 一致。

正 Fourier 分支强 \(L^2\) 极限，常覆盖要求的局部反射与非零环面平均冲突。

[审计与证明定位](../harvest/2026-12-09/wt-archive-audit.md) · 2026-11-30 19:40 +08:00（归档回执）

### ML-WT-GRID-ARBITRARY-BOUNDED-TABLE

输入窗在固定均匀网格上、输入表可为任意有界表。有限宽度当且仅当网格自相关符号有归一化 Laurent 平方根 \(G\)，且边缘整函数除以 \(G(e^{-iz/2})\) 的全部奇点可去。否则，当 \(H>0\)，\(w_*=\Theta(\log(1/\varepsilon))\)，\(K_*=\Theta(\log^2(1/\varepsilon))\)。允许连续非网格输出。

奇重零或不可去边缘零给 Rouché 界，解析滤波和紧修补给反向界。

[原文](../harvest/2026-12-09/proof-sources/wt-joint-grid-dichotomy.md) · [审计与证明定位](../harvest/2026-12-09/wt-archive-audit.md) · 2026-11-29 15:44:17 +08:00（7275694 原网格定理）

### ML-WT-GENERAL-JOINT-PROBABILITY-LAWS

允许任意概率空间上的联合可测实窗表，具有公共紧支撑、质量一和平台条件，且平方 \(L^2\) 范数期望有限并满足原平均约束。每个充分大实际半径 \(R\) 有声明宽 \(12R\)、覆盖半长 \(50R\) 的光滑全可行对，自相关两误差与窗成本误差为 \(o_A(R^{-2})\)，覆盖和表剩余成本收敛。

在 Hilbert 空间延拓有限律论证，经向量解析零的可除性和双线性期望。

[原文](https://github.com/F1Justin/MathLab/blob/a7aedd01cbca6d766f775da11a2a7201f2e81dbc/research/priority-frontier/wt/general_joint_laws.md) · [审计与证明定位](../harvest/2026-12-09/wt-archive-audit.md) · 2026-11-29T00:26:01+08:00

### ML-WT-UNIT-CELL-MINIMAX

固定 \(d\ge1\)，对网格目标 \(A=\sum_{|j|\le d}s_j(1-|x-j|)_+\)，\(s_j\) 非负对称且和为一，符号非负。存在实际半径至多 \(R\) 的质量一实偶单位单元窗，使两个自相关误差分别为 \(O_d(R^{-2})\)。两单元给匹配的极小极大下界。

逐系数正性修补在网格内完成，常数对靠近单位圆的符号零点一致。

[原文](https://github.com/F1Justin/MathLab/blob/7ae73d565820b608ea4c826f029eda30227ae05a/research/priority-frontier/wt/finite_grid_minimax.md) · [审计与证明定位](../harvest/2026-12-09/wt-archive-audit.md) · 2026-11-29T00:07:34+08:00

### ML-WT-ANCHORED-MONOTONE-SEPARATION

窗须在整个声明区间单调。单个确定性窗允许任一方向和任意表，有 \(\alpha\beta\ge1\) 并可取等号。随机半单元窗高 \(1+Z,1-Z\)，给定 \(u=\mathbb EZ^2\in[0,1]\) 时所有表中的最小乘积为 \((1+u)(1+4u-u^2)/(1+6u+u^2)\)，由 \(Z=\pm\sqrt{u}\) 实现。

距端点的正自相关迫出符号，Gram 对偶给表的任意性。原有理结点与导数重新核对。

[审计与证明定位](../harvest/2026-12-09/wt-archive-audit.md) · 2026-11-28 22:00 +08:00（原工作区时间）

## 恢复的 Eulerian 定理

### ML-EULERIAN-ALL-POWERS-LOG-CAUCHY

固定 \(p\ge2\)。Eulerian 矩阵 \(A^p\) 第 \(n\) 行在任意有界对数模区间 \(I=(a,b)\) 的不同负根数除以 \(n\)，收敛到 \(\int_I(\pi^2+t^2)^{-1}dt\)，有重数时同极限。全行按不同负根计的缺额为 \(O_p(n(\log\log n/\log n)^{1/3})\)。

行多重和与共轭主极点，技术稿重写任意固定矩阵幂的证明。

[源](../harvest/2026-12-09/eulerian/sources/density_one.md) · [审计与证明定位](../harvest/2026-12-09/eulerian/eulerian-audit.md) · 版本与日期见本行审计原始来源

### ML-EULERIAN-FACTORIAL-WEIGHTED-ROWS

每个 \(a>0\)，左上 Eulerian 行权为 \((a)_j\) 或单独为 \((j-1)!\) 时，有一个简单零根与 \(n-1\) 个简单负根。

稳定符号的两端导数和有限差分证明。

[源](../harvest/2026-12-09/eulerian/sources/factorial_symbol.md) · [审计与证明定位](../harvest/2026-12-09/eulerian/eulerian-audit.md) · 版本与日期见本行审计原始来源

### ML-EULERIAN-TWO-SIDED-FACTORIAL-ROWS

每个 \(p,q\ge1\)，\(\sum_{k=0}^{n-1}(p)_k(q)_{n-1-k}E(n,k)z^k\) 有简单负根，\(p=q=1\) 时偶数 \(n\) 在 \(-1\) 有简单根、奇数 \(n\ge3\) 在此有二重根。

双侧升阶乘的稳定符号和归一化 Eulerian 端点。

[源](../harvest/2026-12-09/eulerian/sources/factorial_symbol.md) · [审计与证明定位](../harvest/2026-12-09/eulerian/eulerian-audit.md) · 版本与日期见本行审计原始来源

### ML-EULERIAN-COMPACT-PHASE-SPACING

每个固定紧对数区间 \(I\)，充分大 \(n\) 后，半整数相位根在 \(O_I(e^{-c_In}/n)\) 内有唯一简单实际根。连续对数模间距为 \((\pi^2+t^2)(1+O_I(\log\log n/\log n))/n\)。

复主极点归一化后在相位根附近解析扰动。

[源](../harvest/2026-12-09/eulerian/sources/factorial_symbol.md) · [审计与证明定位](../harvest/2026-12-09/eulerian/eulerian-audit.md) · 版本与日期见本行审计原始来源

### ML-EULERIAN-INNER-SQUARE-ROOT-RANKS

每个固定 \(C>0\)，充分大 \(n\) 时前 \(\lfloor C\sqrt n\rfloor\) 个非零小模根简单负实，且 \(x_{n,k}=-(g(k)/g(k+1))^{n+1}(1+o_C(1))\)，\(g(u)=(u-1)/\log u,\ g(1)=1\)。\(n\ge100(K+2)^2\log(8(K+2))\) 时前 \(K\) 名相邻行严格交错。

内侧两指数项边缘比较以及可计算误差界。

[源](../harvest/2026-12-09/eulerian/sources/paired_edge.md) · [审计与证明定位](../harvest/2026-12-09/eulerian/eulerian-audit.md) · 版本与日期见本行审计原始来源

### ML-EULERIAN-FIXED-OUTER-CLUSTERS

固定 \(p,L\ge1\)。\(A^p\) 的倒数行第 \(p(L-1)+1,\ldots,pL\) 根为简单负实，渐近为 \(-\rho^n(z_i+o(1))\)，其中 \(\rho=L/(L+1)\)，\(z_i\) 是 \(\sum_{b=0}^p(-z)^b\rho^{\binom b2}e_b(\alpha)\) 的有序正根，\(\alpha_i=L^{-(p-i)}\rho^{(i-1)(L-1)}\)。

固定外端极限与严格 \(
ho\) 分离。

[源](../harvest/2026-12-09/eulerian/sources/paired_edge.md) · [审计与证明定位](../harvest/2026-12-09/eulerian/eulerian-audit.md) · 版本与日期见本行审计原始来源

### ML-EULERIAN-GROWING-OUTER-RANKS

Eulerian 平方对充分大 \(n\) 有至少 \(c\sqrt{n/\log n}\) 个所述外端负根。首 \(2L\) 个倒数根在 \(n\ge24(L+1)^2\log(8(L+1))\) 时简单负实且相邻行严格交错。另一有效界与有限证书接合，覆盖每阶的前 \(\min(12,n-1)\) 个最外非零根。

显式外端双指标比较，旧整数有限证书跨接。

[源](../harvest/2026-12-09/eulerian/sources/effective_outer_ranks.md) · [审计与证明定位](../harvest/2026-12-09/eulerian/eulerian-audit.md) · 版本与日期见本行审计原始来源

### ML-EULERIAN-FIXED-LAGS-BULK

取固定滞后 \(p\ge1\)，\(\ u(t)=1/2+\arctan(t/\pi)/\pi\)。每个紧区间若 \(pu(t)\) 与整数有正距离，旧行每个所述间隙恰有一个较新行根，名次 \(k+1+\lfloor pu(t)\rfloor\)，相对位置 \(1-\{pu(t)\}+o(1)\) 一致。

相位推进的有限滞后公式，剔除整数共振。

[源](../harvest/2026-12-09/eulerian/sources/bulk_row_interlacing.md) · [审计与证明定位](../harvest/2026-12-09/eulerian/eulerian-audit.md) · 版本与日期见本行审计原始来源

### ML-EULERIAN-EVENTUAL-FULL-ADJACENT-INTERLACING

存在 \(N\)，每个 \(n\ge N\)，旧行非零根的对数模 \(t_{n,k}\) 与新行满足 \(t_{n+1,k}<t_{n,k}<t_{n+1,k+1}\)，\(1\le k\le n-1\)。

连接固定外端、内外过渡与中域相位；保存旧存在性证明。

[源](../harvest/2026-12-09/eulerian/sources/eventual_row_interlacing.md) · [审计与证明定位](../harvest/2026-12-09/eulerian/eulerian-audit.md) · 版本与日期见本行审计原始来源

### ML-EULERIAN-RECIPROCAL-TRANSFORM-OBSTRUCTION

\((1+z)\prod_{j=0}^{13}(1+(2^{23}+j)z+z^2)\) 有 29 个简单负根，且归一化重数匹配。其二项加权变换有一对非实根及 28 个实根（含零）。

精确反例与符号搜索分开存放，原回执给整数参数和完整根数。

[源](../harvest/2026-12-09/eulerian/sources/reciprocal_obstruction.md) · [审计与证明定位](../harvest/2026-12-09/eulerian/eulerian-audit.md) · 版本与日期见本行审计原始来源

### ML-EULERIAN-LONG-INSERTION-OBSTRUCTION

每个固定 \(0<\epsilon<1,\ K\ge0\)，当 \(n\) 充分大，有正有理初始行使匹配端点至深度 \(K\) 的互反反例经过 \(\lfloor\epsilon n\rfloor\) 到 \(n\) 的每次普通 Eulerian 插入仍保持所述输入性质，最终输出违反对数凹。

可沿插入传递的保形构造和有限例子。

[源](../harvest/2026-12-09/eulerian/sources/long_insertion_obstruction.md) · [审计与证明定位](../harvest/2026-12-09/eulerian/eulerian-audit.md) · 版本与日期见本行审计原始来源

## 早期资料中的定理与障碍

### ML-OVERLAP-HISTORICAL-9408-CELLS

存在 9408 等宽格的平衡有理阶梯函数使 \(C_{1b}\le179154668321010935597642661074399/470400000000000000000000000000000\)，唯一最大离散位移为所选取向下的 \(-3304\)。

大整数卷积和独立 FLINT 比较，格点间由线性插值控制。

[原文](https://github.com/F1Justin/MathLab/blob/bca79d83a7adcc2219ec02b63188f632b6a92cc0/research/phase-three/overlap.md) · [审计与证明定位](../harvest/2026-12-09/historical-supplements.md) · 2026-11-29T11:37:26+08:00

### ML-PART-HALFPLANE-FAILURE-18682

\(j=9,n=18682\) 在 \(t=-1/2+i/100000\) 处有 \(\Im(P'(t)\overline{P(t)})>0\)，故有非实根。原严格有限信号与混叠误差上界之比大于 \(10^{8074}\)。

上半平面实根对数导数符号，加上 262144 点 160-bit Arb Fourier 证书。

[原文](https://github.com/F1Justin/MathLab/blob/58dbff7ba3472659f5f2219bfdba138a192a0ac1/research/phase-three/counterexamples.md) · [审计与证明定位](../harvest/2026-12-09/historical-supplements.md) · 2026-11-29T11:36:29+08:00

### ML-UNIT-DISTANCE-RANK-TWO-QUOTIENT

对模的任意加法满射到 \(\mathbb F_5^2\)，若商图无环，则独立数至多四、色数至少七。即使每个颜色独立类选用自身两特征，六类也覆盖不了原图。

差集与映射 \((x,y)\mapsto x+2y\) 的单射。等号时唯一铺砌与 Fourier 共轭给矛盾。

[原文](https://github.com/F1Justin/MathLab/blob/90309dd786545f5b0d934173ea2f2debfc5db8e1/research/phase-three/heptagon_quotients.md) · [审计与证明定位](../harvest/2026-12-09/historical-supplements.md) · 2026-11-29T12:04:20+08:00

### ML-UNIT-DISTANCE-THREE-DIMENSIONAL-CHARACTER

对 \(q=3\) 的线性商及 \(q=4\) 的相应 \(\mathbb F_4\) 线性商，二维无环像为完全图。三维无环像的独立数分别至多 5 和 10，色数至少 6 和 7。

极小阻塞集、Bruen–Thas 和 Hoffman 界。

[原文](https://github.com/F1Justin/MathLab/blob/90309dd786545f5b0d934173ea2f2debfc5db8e1/research/phase-three/heptagon_quotients.md) · [审计与证明定位](../harvest/2026-12-09/historical-supplements.md) · 2026-11-29T12:04:20+08:00

### ML-UNIT-DISTANCE-49-TRANSLATE-OBSTRUCTION

反射七边形模上，无五染色可在整数环的 49 个平移各自通过某一加法 \(\mathbb F_5\) 特征和重标号得到，即使各平移允许分别挑选。

相邻层迫使比例类一致，以两轴离散势归结为有限掩码。

[原文](https://github.com/F1Justin/MathLab/blob/90309dd786545f5b0d934173ea2f2debfc5db8e1/research/phase-three/heptagon_quotients.md) · [审计与证明定位](../harvest/2026-12-09/historical-supplements.md) · 2026-11-29T12:04:20+08:00

### ML-UNIT-DISTANCE-SIX-FIBRE-OBSTRUCTION

反射七边形模上，不存在每个适当加法六染色纤维内为仿射五标号的五染色。

纤维连通强迫共同斜率，枚举六特征的对称轨道与查表。

[原文](https://github.com/F1Justin/MathLab/blob/90309dd786545f5b0d934173ea2f2debfc5db8e1/research/phase-three/heptagon_quotients.md) · [审计与证明定位](../harvest/2026-12-09/historical-supplements.md) · 2026-11-29T12:04:20+08:00

### ML-WT-SIDON-FINITE-13689

在 \(k=117^2=13689\) 时，Carter–O’Bryant–Tao 的完整式应用于 A.3、两窗与 MathLab 单窗的整数直径下界分别为 184380155、184380863、184380864。

三份精确系数有理包络代入原完整有限公式。

[源](../../papers/editions/even-windows/single-even-window.tex) · [审计与证明定位](../harvest/2026-12-09/historical-supplements.md) · 冷归档 8bdd3a320 · 2026-11-29T12:18:46+08:00

### ML-WT-GRID-CARDINALITY-LOWER

双单元固定轮廓的网格逼近考虑 \(\varepsilon\to0\)，且保留 \(\limsup\alpha\beta\le10/9\)。原位宽下界 \(\varepsilon\ge5\,2^{-S}/(648eS)\) 迫使充分 Sidon 基数阈值至少为 \(\log^2(1/\varepsilon)\) 阶。

原去卷积尾的有向下界和明确有限能量到基数常数。

[源](../../papers/editions/even-windows/single-even-window.tex) · [审计与证明定位](../harvest/2026-12-09/historical-supplements.md) · 冷归档 6c8c93175 · 2026-11-29T12:47:54+08:00

### ML-DELANNOY-FORMAL-SHARP-ENDPOINT

对任意实 \(d>0\)，\(1\le d+\sqrt{d(d+1)}\) 当且仅当 \(d\ge1/3\)。

冷 bundle 的原 Lean 源码已按提交恢复并登记 SHA-256。

[审计与证明定位](../harvest/2026-12-09/historical-supplements.md) · 冷归档 6ad3da1f0 · 2026-11-29T11:53:12+08:00

### ML-DELANNOY-FORMAL-BRANCH-DOMINANCE

置 \(\chi_c(z)=(z-1)/(2\sqrt{cz})\)。若 \(c>0,\ 0<t<s,\ st>1\)，则 \(|\chi_c(t)|<\chi_c(s)\)。

冷 bundle 的原 Lean 源码已按提交恢复并登记 SHA-256。

[审计与证明定位](../harvest/2026-12-09/historical-supplements.md) · 冷归档 6ad3da1f0 · 2026-11-29T11:53:12+08:00

### ML-CYLINDER-FORMAL-COMMUTING-SHIFT

若步进与平移交换且 \(u_{n+1}=\operatorname{step}(u_n)\)，则等式 \(u_{N+p}=\operatorname{shift}(u_N)\) 蕴含每个 \(t\ge0\) 上 \(u_{N+t+p}=\operatorname{shift}(u_{N+t})\)。

冷 bundle 的原 Lean 源码已按提交恢复并登记 SHA-256。

[审计与证明定位](../harvest/2026-12-09/historical-supplements.md) · 冷归档 6ad3da1f0 · 2026-11-29T11:53:12+08:00

### ML-CYLINDER-FORMAL-SUMMED-DEFECT

若有限置换 \(f\) 上 \(P(f(i))-P(i)\le5(10w(i)-23)-e(i)\)，则 \(\sum e(i)\le5(10\sum w(i)-23|\iota|)\)。

冷 bundle 的原 Lean 源码已按提交恢复并登记 SHA-256。

[审计与证明定位](../harvest/2026-12-09/historical-supplements.md) · 冷归档 6ad3da1f0 · 2026-11-29T11:53:12+08:00

### ML-PART-FORMAL-NEAR-ARC-LOSS

若 \(p,d\ge0,\ 0\le b\le2,\ c\ge-1,\ s=dK-pc,\ 1+c\le bs,\ e\le1-32p/5,\ bK+u/10\le F\)，则 \(22p/5+du/10\le dF-(c+e)\)。

冷 bundle 的原 Lean 源码已按提交恢复并登记 SHA-256。

[审计与证明定位](../harvest/2026-12-09/historical-supplements.md) · 冷归档 457a94233 · 2026-11-29T12:45:29+08:00

### ML-PART-FORMAL-CLOSING-ARC-LOSS

若 \(p,\beta>0,\ \beta\le tp^2,\ 2p/5+t/10\le F\)，则 \(1/(10p^2)+2p/(5\beta)\le F/\beta\)。

冷 bundle 的原 Lean 源码已按提交恢复并登记 SHA-256。

[审计与证明定位](../harvest/2026-12-09/historical-supplements.md) · 冷归档 457a94233 · 2026-11-29T12:45:29+08:00

### ML-PART-FORMAL-ALL-SIMPLE-NEGATIVE

非零实多项式 \(p\) 次数为 \(d\)。若有 \(d\) 个有序且内部互斥的区间 \((a_i,b_i)\) 满足 \(b_i\le0\) 和 \(p(a_i)p(b_i)<0\)，则该多项式在实数上完全分解，所有根不重复且严格负。

冷 bundle 的原 Lean 源码已按提交恢复并登记 SHA-256。

[审计与证明定位](../harvest/2026-12-09/historical-supplements.md) · 冷归档 457a94233 · 2026-11-29T12:45:29+08:00

## 早期通讯推导的补录

### ML-PART-SHIFTED-HANKEL

阈值四，令 \(P=P_{n,4},Q=P_{n+1,4}\)，\(\big(Q(x)/P(x)-Q(0)/P(0)\big)/x-a=\sum_{k\ge0}(-1)^k M_kx^{-k-1}\)，\(a\) 为左式常数。每个 \(n\ge8\) 有 \(M_1>0,M_2>0,M_1M_3-M_2^2>0\)。\(n<8\) 时行列式为零。

最高五项写为秩的多项式。四种余类各三列 Newton 差分初始化向上归纳。

[原始材料定位](../harvest/2026-12-09/historical-supplements.md) · 2026-11-26T22:39:53+08:00

### ML-PART-TWO-POSITIVE-RESIDUES

在阈值四且 \(n\ge8\)，若 \(P_{n,4}\) 有简单负根，则至少两个不同根 \(r\) 的 \(P_{n+1,4}(r)/(rP'_{n,4}(r))>0\)。

若正残数至多一个，取非零一次多项式使其平方在唯一候选根处为零，违反移位二阶 Hankel 正定性。

[原始材料定位](../harvest/2026-12-09/historical-supplements.md) · 2026-11-26T22:39:53+08:00

### ML-PART-TP2-HANKEL-COUNTEREXAMPLE

\(P=(1+2x)(1+3x),Q=(1+4x)(1+5x)\) 满足 \(Q'\preceq_{\rm lr}P\preceq_{\rm lr}Q\)，且商的每个矩 \(M_k=3(1/2)^k-(2/3)(1/3)^k>0\)，仍有 \(M_1M_3-M_2^2=-1/108\)。

直接比较系数比和两项部分分式。

[原始材料定位](../harvest/2026-12-09/historical-supplements.md) · 2026-11-26T22:39:53+08:00

### ML-PART-FIXED-OFFSET-INDEPENDENCE

对每个固定 \(j\ge2\)、两两不同的整数 \(u_i\) 及固定 \(H\ge0\)，充分大 \(n\) 时所有 \(t^hP_{n+u_i,j}(t)\)（\(0\le h\le H\)）在 \(\mathbb R\) 上线性独立。

最高项的行参数多项式将无限多次数的依赖化为符号关系。令 \(t=1\)，以固定偏移的 Bell 数渐近阶排除关系。

[原始材料定位](../harvest/2026-12-09/historical-supplements.md) · 2026-11-30T18:16:08+08:00

### ML-PART-MINIMUM-DIFFERENTIAL-MEMORY

对固定 \(j\ge2\)，在微分阶有界、各有理乘子的分子分母次数有界且允许随 \(n\) 任意选择的线性更新中，用 \(P_n,P_{n-1},\ldots\) 生成 \(P_{n+1}\) 最少需要连续 \(j\) 条旧行。

标准插入给上界。展开每个 Euler 微分算子的唯一最低位移项并用固定偏移线性独立。

[原始材料定位](../harvest/2026-12-09/historical-supplements.md) · 2026-11-30T18:16:08+08:00

### ML-PART-NEGATIVE-VERTICAL-SLICE

每个 \(j\ge3,\ r=j-1,\ n=jr\)，令 \(H(u,v)\) 分别标记大小至少 \(j\) 的块及大小恰为 \(r\) 的块。取 \(R=1+n^n(2j^2)^j\)，\(H(-R^j,v)\) 有非实根。

归一后首面仅两种铺满方式，极限二项式有简单非实根。显式 Rouché 界保留圆盘中的根。

[原始材料定位](../harvest/2026-12-09/historical-supplements.md) · 2026-11-30T18:16:08+08:00

### ML-PART-GENERAL-SAMPLED-NEWTON

当 \(r=j-1,\ n\ge p\ge2r\)，设 \(U=M_{n,p},L=M_{n-r,p-r},D=M_{n-2r,p-2r}\)，\(a=\binom{p-1}{r-1},b=\binom{p-r-1}{r-1}\)。若 \(D,L\) 有简单负根并严格交错，撤销一标签后的两行 \(U+a(1-t)L,\ L+b(1-t)D\) 严格交错，当且仅当后一行每个根 \(z\) 处 \(U(z)D(z)/L(z)^2<a/b\)。

资源式部分分数给低一行的所有简单负根，于实锚点代入后化作精确符号。

[原始材料定位](../harvest/2026-12-09/historical-supplements.md) · 2026-11-30T18:16:08+08:00

### ML-RUNNER-LEFTMOST-PIVOT

给定有限速度目录及跑者预算，在局部对齐的有理中心区间覆盖模型中，精确判定可逐次选最小未覆盖左端 \(f\)。选取服务行 \(r\) 的速度 \(v\) 后，可固定 \(a=-vr\bmod1,h=-1-vf\)。搜索有成功叶等价于存在预算内覆盖。

有限覆盖中找到覆盖 \(f\) 右邻域的跑者，平移到左端 \(f\) 只损失此前已覆盖点。

[原始材料定位](../harvest/2026-12-09/historical-supplements.md) · 2026-11-26T19:27:14+08:00

### ML-RUNNER-GCD-CATALOGUE-COMPRESSION

在上述局部对齐模型，设 \(M\) 为中心分母的最小公倍数，预算为 \(B\) 且速度互异。每个 \(\gcd(v,M)\) 等值类只保留最小的 \(B\) 个可用速度仍保持判定等价。

各类已选速度由较小互异者配对换掉，保留服务关联且区间不会缩短。

[原始材料定位](../harvest/2026-12-09/historical-supplements.md) · 2026-11-26T19:27:14+08:00

### ML-QUARTIC-ENDPOINT-LOCAL-GLOBAL-SLICE

四次幂整数商的端点切片 \(a=1,J=12\)，任意有限组素数的局部平方条件及正实条件可以同时满足，却没有正整数碰撞。

全局由 \(s\ge395\) 的连续两平方夹逼及小奇数的精确枚举。局部用奇素数的非奇异根、\(s=39\) 附近的二进平方与中国剩余定理。

[原始材料定位](../harvest/2026-12-09/historical-supplements.md) · 第二期衍生工作区证明

## 从历史修订恢复的结果

### ML-PART-WITNESS-800000-17

令 \(P_{n,j}\) 按大小至少 \(j\) 的块数枚举集合划分。次数 47058 的 \(P_{800000,17}\) 至少有一对非实共轭根。

上半平面的归一化对数导数虚部小于 \(-0.00503\)，与全负根的逐根和相反。

[来源与证明](../harvest/2026-12-09/git-history-audit.md) · e7de53a62 · 2026-11-29T00:58:46+08:00

### ML-PART-WITNESS-20000-9

次数 2222 的 \(P_{20000,9}\) 在 \(\left|t+0.51445632717-0.00113548603i\right|<10^{-10}\) 内恰有一个计重数的零点，两共轭盘中的零点均简单。

131072 项有限 Fourier 求和结合 Cauchy 尾界，得到圆周上的 Rouché 不等式。

[来源与证明](../harvest/2026-12-09/git-history-audit.md) · 004aef7bf · 2026-11-29T01:19:40+08:00

### ML-GAMMA-CUTOFF-SIX-STRIP

对 \(1/2\le b\le1\)，固定的 24 次多项式 \(P(b)=\sum_{k=0}^7\frac{(-1)^k(11b/2)^{2k}}{(2k)!}\sum_{\ell=0}^5\binom5\ell\frac{(-1)^\ell b^{2\ell}(2-b)^{10-2\ell}}{2k+2\ell+1}\) 至少为 \(2245115009460408559/21760956850913280000>1/512\)。

原始全半径归约由三段半径估计组成。此条把唯一固定多项式的正性单独登记。

[来源与证明](../harvest/2026-12-09/git-history-audit.md) · 147900d87 · [Zenodo](https://doi.org/10.5281/zenodo.24780945) · 2026-12-02T20:42:25+08:00

### ML-WT-PRESCRIBED-TAIL-COST

固定 \(N>2\)，充分小 \(\eta>0\) 和 \(\eta^N\le\tau\le\eta\log(1/\eta)\)。规范 ramp 目标存在质量一、能量 \(4/3\) 且自相关非负的有限偶窗，使 \(L^1\) 误差及两范数总误差皆为 \(\Theta(\eta)\)，外矩 \(\Theta(\tau)\)，最小合法表成本 \(\Theta(\eta^2+\tau)\)，上界可由声明半径 \(O_N(\log(1/\eta))\) 的对称表实现。

室内扰动承载二次成本，对称平移脉冲提供指定外矩。归一化后二者由 slack identity 接合。

[来源与证明](../harvest/2026-12-09/git-history-audit.md) · eb9060d17 · 2026-12-01T22:39:43+08:00

### ML-CAYLEY-CUBIC-LINEARIZATION

对有限域 \(K=\mathbb F_q\)，所有有限 \(K\)-向量空间及对称非零步集的 Cayley 图，三次以内正确染色恒能推出正确 \(K\)-线性染色，当且仅当 \(q\in\{2,3,5\}\) 或 \(\operatorname{char}K>3,\ q\equiv1\pmod3\)。每个其余域有二维反例且色数恰 \(q\)，最低阻碍次数在特征二为二、奇特征为三。

秩一切片分离和公共增量斜率给出充分性。Frobenius 及二次范数纤维给出必要性，奇特征二次差分可线性化。

[来源与证明](../harvest/2026-12-09/git-history-audit.md) · b1bcacae3 · [Zenodo](https://doi.org/10.5281/zenodo.24993144) · 2026-11-29T16:04:55+08:00

### ML-CAYLEY-FIVE-SEPARABLE

在 \(\mathbb F_5\) 上，若 \(L(x)+\sum_i h_i(\ell_i(x))\) 是正确 Cayley 染色，且 \(\ell_i\) 线性独立、各 \(h_i\) 任意，则存在正确线性染色。

每个非仿射五元函数在两类非零增量的斜率集合各至少有三个成员。共同斜率可在独立坐标同时实现。

[来源与证明](../harvest/2026-12-09/git-history-audit.md) · ae9600d4c · [Zenodo](https://doi.org/10.5281/zenodo.24993144) · 2026-11-29T15:52:18+08:00

### ML-CAYLEY-CUBIC-SEPARABLE-FORM

\(\operatorname{char}K>3\) 且步集张成 \(V\) 时，任意三次以内正确 Cayley 染色可写为 \(L+c+\sum_i h_i\circ\ell_i\)，其中各 \(\ell_i\) 独立、各 \(h_i\) 至多三次。

五元证明的秩论证使用奇特征非退化二元二次型满值。一般域范围与分类同见 b1bcaca。

[来源与证明](../harvest/2026-12-09/git-history-audit.md) · b1bcacae3 · [Zenodo](https://doi.org/10.5281/zenodo.24993144) · 2026-11-29T16:04:55+08:00

### ML-QUADRATIC-FIVE-LEE-SPARSE-ZERO

\(\mathbb F_5^d\) 中任意有零点的二次式，在任意固定坐标下存在至多三个非零坐标且 Lee 重量不超过四的零点。重量四在二维已可达到。

结合非退化二元限制、秩一情形和三坐标 Schur 补。只在 (2,2) 为零的各向异性式给锐性。

[来源与证明](../harvest/2026-12-09/git-history-audit.md) · ae9600d4c · 2026-11-29T15:52:18+08:00

### ML-HEPTAGON-BINARY-SPECTRAL-OBSTRUCTION

反射七边形模 \(M\) 的商图 \(M/2M\) 为 4096 点 63 正则图，最小邻接特征值 \(-13\)。独立数至多 700，故模二商不能以五色正确着色。

4096 个二元字符的精确和给谱，Hoffman 界给整数独立数。

[来源与证明](../harvest/2026-12-09/git-history-audit.md) · ae9600d4c · 2026-11-29T15:52:18+08:00

### ML-HEPTAGON-CONNECTED-FINITE-CUBIC-OBSTRUCTION

原构造的 1059288 点、2087419 边诱导单位距离图连通，色数恰五，且经 \(M/5M\) 坐标的每个总次数至多三的多项式都无法正确染色。

用六倍中心与六步桥保持模五测试边并连通。模六上五染由 604 个类的商图证书给出，含 G449 得下界。

[来源与证明](../harvest/2026-12-09/git-history-audit.md) · f3ff0360a · 2026-11-29T16:01:16+08:00

### ML-HEPTAGON-CONNECTED-INFINITE-CUBIC-OBSTRUCTION

原构造对所有整数环中心 \(6x\) 附加幺步邻居、坐标桥及平移 \(6x+G_{449}\)，所得连通诱导图色数恰五，且排除全部模五坐标三次染色。

整个集合对模六只取同一 604 类，有限坏子图已排除三次染色，G449 保证至少五色。

[来源与证明](../harvest/2026-12-09/git-history-audit.md) · f3ff0360a · 2026-11-29T16:01:16+08:00

### ML-CAYLEY-FIVE-QUARTIC-CONSTANT-DIRECTION

在 \(\mathbb F_5^3\) 上，若 \(z+h(x,y)\) 正确染色且 \(\deg h\le4\)，则存在正确染色 \(z+\ell(x,y)\)。任意沿某非零方向有非零常数差分的四次式可归入该情形。

按四次齐次部分的 18 个轨道，遍历低阶系数后小域公共斜率交集始终非空。

[来源与证明](../harvest/2026-12-09/git-history-audit.md) · 12465dd46 · 2026-11-29T16:06:07+08:00

### ML-HEPTAGON-ROTATION-20-FIVE

从 \(G_{449}\) 的旋转闭包开始按最大邻居并列生长 20 轮，所得 5755 点、52122 边图色数恰五。本颜色证书的 42 种旋转中仅恒等旋转保持颜色类（允许全局重命名）。

含 G449 给出下界，直接检查每条精确单位边的端点标签。

[来源与证明](../harvest/2026-12-09/git-history-audit.md) · d819a16ae · 2026-11-29T16:48:05+08:00

### ML-HEPTAGON-GALOIS-25-INDUCED-FIVE

从 \(G_{449}\) 的 Galois 和旋转闭包生长 25 轮后，原证书指定的 25445 点诱导子图有 304129 条单位边，色数恰五。

颜色证书删去 638 个点，保留第五次旋转的 G449，通过余下所有精确单位边。

[来源与证明](../harvest/2026-12-09/git-history-audit.md) · d819a16ae · 2026-11-29T16:48:05+08:00

### ML-HEPTAGON-GALOIS-25-BAD-EDGE-COVER

上述生长的全闭包含 26083 点、323316 边。每个色数超过五的子图必须包含指定 179802 条单位边中至少 84 条。

504 个对称输运颜色的坏边集每个大小 560，每条在至多六个集合中。子图必须击中每个集合。

[来源与证明](../harvest/2026-12-09/git-history-audit.md) · d819a16ae · 2026-11-29T16:48:05+08:00

### ML-REF-HJSW-TWO-PERIOD-UPPER

任意奇素数 \(p\) 及 \(t\in\mathbb F_p\)，在 \(2p\times2p\) 窗内从 \((x+t,x^{-1})\) 的四个模提升中取点，\(x\ne0\)。没有三点共线的选取至多 \(3(p-1)\) 点。

互反纤维配对的上界由上游 Lean 终点给出，归档说明另有显式整数共线证明。

[原始公开记录](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/3271) · 2026-11-27T06:12:00Z

### ML-REF-HJSW-TWO-PERIOD-EQUALITY

在同一两周期双曲线族，对每个奇素数 \(p\)，\(t=(p-1)/2\) 的原删角规则达到 \(3(p-1)\)，故该族的最大值等于此数。

经典构造。上游 Lean 的存在定理使用指定平移达到。

[原始公开记录](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/3592) · 2026-11-27T07:35:54Z

### ML-REF-PACKING17-POINT-PIERCING-4661

边长 \(4661/1000\) 的容器内，有限有理点集用自然数赋权，若每个合法开单位正方形内的点权至少 \(q>0\)，则总权严格超过 \(17q\)。

560 个开放方块的总权 136270632，精确最大深度的上界 8015919。双重计数比 17 倍多九。

[原始公开记录](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/3763) · 2026-11-27T15:56:26Z

## 跑者替换的历史方法

### ML-RUNNER-TWO-SPEED-TAIL

设 \(0<d<1/4\)，\(H\subsetneq\mathbb R/\mathbb Z\) 是有限个有理端点闭弧及孤立点。固定慢速 \(v\in\mathbb Z_{>0}\)。存在任意大的整数快速度使两轨以严格半径 \(d\) 覆盖 \(H\)，当且仅当 \(C_v=\bigcap_{L_i>0}\{s:\|s+vc_i\|\le d-vL_i/2\}\ne\varnothing\)，其中 \(L_i,c_i\) 是分量长及中点。若交集空，倍增 \(W\) 直至长度筛为空所得的 \(W\) 排除全部 \(w\ge W\)。

Kanako 精确端点回放覆盖速度 4、16、64 的一组闭窗示例。

[原文](https://github.com/F1Justin/MathLab/blob/c9e755fa5f8152eaa89e2195d6c2b0b66b35034a/snapshot/package1/api_runs/two_free_001/answer.md#L39) · 2026-11-26T20:10:16+08:00 · [复核和计算范围](../harvest/2026-12-09/runner-methods.md)

### ML-RUNNER-TWO-SPEED-REFLECTION

对上述 \(H\)，若 \(H=h-H\)，\(0<d\le1/8\) 且 \(w>v\)，两侧慢轨未覆盖分量均短于 \(2d/w\) 的相位长度筛非空，当且仅当相位 \(-vh/2\) 或 \(-vh/2+1/2\) 通过。闭窗 \(C_v\) 的同一固定相位判定适用于 \(0<d<1/4\)。

书面判据。实际补位仍需同一个兼容的快相位。

[原文](https://github.com/F1Justin/MathLab/blob/c9e755fa5f8152eaa89e2195d6c2b0b66b35034a/snapshot/package1/api_runs/two_free_001/answer.md#L53) · 2026-11-26T20:10:16+08:00 · [复核和计算范围](../harvest/2026-12-09/runner-methods.md)

### ML-RUNNER-TWO-SPEED-ENDPOINT-SWEEP

对上述 \(H\) 与指定整数 \(0<v<w\)、\(0<d<1/4\)，在固定提升的慢相位区间 \(I\) 上，若剩余分量均短于 \(2d/w\)，令 \(T,U\) 分别为原时间端点及慢轨带边对快相位 \(t\) 和 \(t-(w/v)s\bmod 1\) 的约束交集。存在严格覆盖当且仅当 \(((w/v)I\bmod1)\cap(T-U)\ne\varnothing\)。有效慢速界后，区间及事件点可用 \(O(m\log m)\) 算术步骤扫过，\(m\) 是残差分量数。

Kanako 重跑既刊闭漏盖带求解器的自检。复杂度来自扫线推导。

[原文](https://github.com/F1Justin/MathLab/blob/c9e755fa5f8152eaa89e2195d6c2b0b66b35034a/snapshot/package1/api_runs/two_free_001/answer.md#L73) · 2026-11-26T20:10:16+08:00 · [复核和计算范围](../harvest/2026-12-09/runner-methods.md)

### ML-RUNNER-TWO-SPEED-INTEGER-FEASIBILITY

对有理 \(d,H\) 及固定正整数慢速 \(v\)，将慢相位按慢轨带边穿越原分量端点的事件划分。若某格残差为 \([\alpha_j+\beta_js,\gamma_j+\eta_js]\)，令实变量 \(y=ws,t\)，整数 \(w>v\) 和各整数 \(k_j\)。在该格存在严格覆盖，当且仅当加上 \(y/w\) 属该格、\(0\le t<1\) 后，全部 \(k_j-d<\alpha_jw+\beta_jy+t\) 与 \(\gamma_jw+\eta_jy+t<k_j+d\) 可行。可一次判定一个给定整数速度范围。

准确性来自书面约化。回放使用已实现的定速求解器。

[原答复溯源及复现](../harvest/2026-12-09/runner-methods.md) · 2026-11-26T20:10:16+08:00

### ML-RUNNER-PRIME-SIGNED-WITNESSES

对素数 \(p\ge5\)，从 \(1,\ldots,p-1\) 删除 \(m\) 个速度，余 \(C\)。在公共时刻的相位误差为 \(e_i\)，若每个完整互补对至少有一人满足 \(|e_i|/i\le D\)，则至少 \(L=(p-1)/2+e+a\) 个带符号非零网格点各有一次不超过 \(D\) 的移动，移动后所有保留跑者的净空至少 \(r_0=\max(0,\min(1/p,2/p-E))\)，且每个相反点对至少保留一处。\(E=\max_{i\in C}(|e_i|+iD)\)（空集取零），\(e\) 是全删对数，\(a\) 是唯一幸存者满足该误差条件的对数。

通用论证为书面证明。

[原答复溯源及复现](../harvest/2026-12-09/runner-methods.md) · 2026-11-26T21:55:05+08:00

### ML-RUNNER-PRIME-MODULAR-REPAIR

沿用 \(p,D,L,r_0\)。若 \(0<r\le r_0\) 而增添 \(m\ge1\) 轨后总半径小于 \(r\)，则集合 \(\{x\ne0:\|b+vx/p\|<r+vD\}\) 的并至少含 \(L\) 点且遇到每个相反点对。若新增速度都与 \(p\) 互素、最大为 \(V\)，半径至少 \(\max(0,\min(r_0,\lfloor(L-1)/m\rfloor/(2p)-VD))\)。在 \(r=1/p\)，设 \(\lambda=\|pb\|\)，当 \(pvD\le\lambda\) 时单轨至多命中两点，当 \(pvD\le1-\lambda\) 时至多三点。

网格计数及误差下界由书面证明给出。

[原答复溯源及复现](../harvest/2026-12-09/runner-methods.md) · 2026-11-26T21:55:05+08:00

### ML-RUNNER-PRIME-11-LOCAL-REPAIR

从速度 \(1,\ldots,10\) 中删除 \(1,10\)，添加 \(15,14\) 并分别在 \(\pm1/11\) 过零，存在显式有理相位严格覆盖每个非零十一分网格点的闭邻域 \([x/11-3/10000,x/11+3/10000]\)，覆盖半径取 \(1/11\)。

Kanako 以有理端点和各相邻开区间测试点重放全部十个闭邻域。

[原答复溯源及复现](../harvest/2026-12-09/runner-methods.md) · 2026-11-26T21:55:05+08:00

### ML-RUNNER-PRIMITIVE-118-HEAVY-TYPES

对行 \(q=2,4,\ldots,118\) 的原始分子 \(0\le k<q,\gcd(k,q/2)=1\) 及两端点 \(z=\pm1\) 平分每行单位质量。速度 \(v\) 的轨命中当 \(vk/q+a\in\mathbb Z,|x+(v/q)z|\le1\)。若偶速 \(v\le118\)，奇速任意，\(|x|\le1\)，质量超过一的 14 种型（忽略相位互素分子与倾角符号）是偶速 \(v=2s,c=2,s=3,6,\ldots,27,|x|=1/2\)，偶速 \(c=3,s=4,8,12,16,|x|=1/3\)，以及奇速 \(v=15,c=2,|x|=1/4\)。此处偶速 \(c=\operatorname{den}(a)\)，奇速 \(c=\operatorname{den}(2a)\)。

Kanako 枚举 59 行、每个倾角断点及开段，复现全体 14 种型及超额。

[原答复溯源及复现](../harvest/2026-12-09/runner-methods.md) · 2026-11-26T21:40:09+08:00

### ML-RUNNER-PRIMITIVE-ROW-CAPACITY

在 \(N\) 个单位质量的原始端点行上，若 \(N-g\) 条轨组成覆盖，逐行容量为 \(W_q(T)\)，总容量为 \(W(T)=\sum_q W_q(T)\)，记 \(H=\{T:W(T)>1\}\) 为该覆盖中的高负载轨，则 \(\sum_q\min(1,\sum_{T\in H}W_q(T))-|H|\ge g+\sum_{T\notin H}(1-W(T))\)，后一个和仅取该覆盖中的其余轨。

一般必要条件由双重计数推出。118 截止整体可行性仍开放。

[原答复溯源及复现](../harvest/2026-12-09/runner-methods.md) · 2026-11-26T21:40:09+08:00

### ML-RUNNER-PRIMITIVE-LADDER

在原始行局部模型中，任意奇正整数 \(t\)、整数 \(r\ge1\)，以 \(u_j=8t\,2^j\)（\(0\le j<2r\)）表示分层速度，针对 \(u_j,3u_j,12t\) 的 \(4r+1\) 行，存在 \(3r+2\) 条速度互异的明确替换轨覆盖所有原始端点。节省 \(r-1\)，最大受影响速度 \(24t\,2^{2r-1}\)。

Kanako 重放首个正节省例 \(r=2,t=1\)，八条轨覆盖九行。

[原答复溯源及复现](../harvest/2026-12-09/runner-methods.md) · 2026-11-26T21:40:09+08:00

## 既刊形式化定理与证书

### ML-WT-UNIVERSAL-RATIONAL-LOWER

每个有限联合 window–table 证人满足 \(\alpha\beta\ge495709/562500\)，因而 \(2\sqrt{\alpha\beta}\ge\sqrt{495709}/375\)。

Lean 4.35.0 核验两项通用不等式。公理为 propext、Classical.choice、Quot.sound。

[固定原文](https://github.com/F1Justin/MathLab/blob/31e82e90a05051a992420ec436251c9ec92b54c9/formal-wt/MathLab/WT/LowerBound.lean#L127) · 2026-11-28T23:33:26+08:00 · [Lean 声明及适用范围](../harvest/2026-12-09/formal-scope.md)

### ML-WT-A3-SIGNED-EVEN-WITNESS

有一个确定性有符号偶窗与偶表的 WT 对，声明窗宽 \(6269/20\)，覆盖长 \(1056\)，其 \(\alpha,\beta\) 分别严格小于 Carter–O’Bryant–Tao v1 附录 A.3 的 \(\alpha_0,\beta_0\)，且 \(2\sqrt{\alpha\beta}<188606746/10^8\)。

Lean 4.35.0 核验真实线上覆盖、预算的分别严格比较和目标值界。

[固定原文](https://github.com/F1Justin/MathLab/blob/31e82e90a05051a992420ec436251c9ec92b54c9/formal-wt/MathLab/WT/Certificate.lean#L39) · 2026-11-28T23:33:26+08:00 · [Lean 声明及适用范围](../harvest/2026-12-09/formal-scope.md)

### ML-RUNNER-PRIMITIVE-46-MINIMUM

对每个偶 \(2\le q\le46\)、\(0\le k<q\) 且 \(\gcd(k,q/2)=1\)，及每个实 \(x\) 满足 \(|qx|\le1\)，要求某轨使 \(vk/q+a\in\mathbb Z,\ |vx+h|\le1\)。收费轨速度为互异的正整数，偶速至多 46，奇速任意，\(a,h\) 任意实数。更大偶速仅以 \(a=h=0\) 免费辅助。所有这些行的最少收费轨数是 23。

MathLab.Mass46.sharp_minimum 的 50 个代表容量核验及无穷速度尾在原内核回执中。

[固定原文](https://github.com/F1Justin/MathLab/blob/8c3c5cf75840fe262464baa5437f9921dd17255e/snapshot/research/runner/local_mass_46.md#L3) · 2026-11-27T19:10:14+08:00 · [Lean 声明及适用范围](../harvest/2026-12-09/formal-scope.md)

### ML-RUNNER-PACKING-476

有 476 个互异正整数速度及分母为 1924 的有理相位，使每个实时间至少有一轨距整数不超过 \(1/481\)。因此 \(E_{476}\ge4\)。

原 Lean 内核回执核验 476 条具体合成轨道。现代源码另显式写出 1924 的公共分母。

[固定原文](https://github.com/F1Justin/MathLab/blob/8c3c5cf75840fe262464baa5437f9921dd17255e/papers/runners/compatible-replacements.tex#L210) · 2026-11-27T19:10:14+08:00 · [Lean 声明及适用范围](../harvest/2026-12-09/formal-scope.md)

### ML-PART-NINE-ROW18420-EXACT-LAGUERRE

令 \(P(t)=\sum_{\pi}t^{\#\{B\in\pi:|B|\ge9\}}\)，\(\pi\) 遍历 \([18420]\) 的无序块集合划分。在 \(x=-60293/125000\)，有 \(P'(x)^2<P(x)P''(x)\)，故 \(P\) 在实数上不全分裂。

两条原定理分别给出严格不等式及不全分裂。原末端独立运行核对分数和组合系数形式。

[固定原文](https://github.com/F1Justin/MathLab/blob/a0d370934f8e4dcbe7cf8bf36b767ae2c0d73d9c/research/phase-ten/verification/row18420-review.md#L3) · 2026-12-02T00:32:11+08:00 · [Lean 声明及适用范围](../harvest/2026-12-09/formal-scope.md)

## 第八期证明与有限见证

### ML-PART-ORDERED-TOTAL-ACTIVITY-NONSTABILITY

对有序的标号集合划分用 \(u\) 标记总块数、\(t\) 标记至少 \(j\) 元的块。\(H_{3,2}(u,t)=6u^3+6u^2t+ut\)，在 \((u,t)=(-1/6+i/12,1/3+i/4)\) 精确为零，两变量虚部均正。\(H_{3,2}(1,t)=6+7t\)。

本轮独立枚举标号有序块，并用有理高斯数检验两变量的零点。

[第八期原文](https://github.com/F1Justin/MathLab/blob/5b9fb09a3f2d9bbf608beb2d251d5e54df17f7d8/research/phase-eight/ordered/refinement-obstruction.md#L10) · 2026-12-01 · [后续版本与复现](../harvest/2026-12-09/late-partition-archive-audit.md)

### ML-GAMMA-18420-LAGUERRE-HALFLINE

设 \(B_j(z,t)=\sum_{r=1}^{j-1}z^r/r!+t\sum_{r\ge j}z^r/r!\)，\(R_{n,j}^{(\alpha)}(t)=n![z^n](1-B_j(z,t)/\alpha)^{-\alpha}\)。对每个实 \(\alpha\ge20{,}000{,}000\)，\(R=R_{18420,9}^{(\alpha)}\) 在 \(t=-60293/125000\) 有 \(R,R''<0\) 及 \(R'^2/(RR'')<707170/10^6<1\)，故有非实根。

Kanako 复算 131072 结点及覆盖全参数的 256 个闭区间，复得比值上界 707170/10^6。

[第八期原文](https://github.com/F1Justin/MathLab/blob/5b9fb09a3f2d9bbf608beb2d251d5e54df17f7d8/research/phase-eight/ordered/gamma-bridge.md#L7) · 2026-12-01 · [后续版本与复现](../harvest/2026-12-09/late-partition-archive-audit.md)

### ML-WT-RAMP-EXPLICIT-CANONICAL-NEGATIVE-MASS

设 \(w(x)=2(1-x)\mathbf1_{[0,1]}(x)\)，\(A=w*\widetilde w\)，\(W=(\sqrt{\widehat A})^\vee\) 取实轴正谱支。则 \(-0.014974531<\int_{\mathbb R}\sin^{36}(5x/3)W(x)\,dx<-0.014974529\)，从而 \(\int W_->14974529/10^9\)。

Kanako 复算测试积分上下界与负质量严格下界。

[第八期原文](https://github.com/F1Justin/MathLab/blob/5b9fb09a3f2d9bbf608beb2d251d5e54df17f7d8/research/phase-eight/wt/ramp-root.md#L238) · 2026-12-01 · [后续版本与复现](../harvest/2026-12-09/wt-archive-audit.md)

### ML-WT-RAMP-EXPLICIT-PROFILE-NEGATIVE-MASS

沿用线性 ramp 自相关 \(A\)，任意实偶可积、质量一的 \(V\) 满足两个显式界。若 \(\|V*V-A\|_1\le3/500\)，则 \(\int V_->2834/10^6\)；若 \(\|V*V-A\|_1\le93/10000\)，则 \(\int V_->116/10^6\)。

Kanako 重算两个误差域的严格负质量界及原有稳定性换算。

[第八期原文](https://github.com/F1Justin/MathLab/blob/5b9fb09a3f2d9bbf608beb2d251d5e54df17f7d8/research/phase-eight/wt/ramp-root.md#L266) · 2026-12-01 · [后续版本与复现](../harvest/2026-12-09/wt-archive-audit.md)

## [MathLab 第十一期](../phase-eleven/README.md)

### ML-CAYLEY-PLANE-FIVE-COLOURS

任意 F5 平面 Cayley 图的 5 色真染色都蕴含 F5 线性真染色。

五点对和共边平行四边形计数；额外精确枚举所有含原点五点集。

[原文](../phase-eleven/cayley/plane-degree.md)

### ML-CAYLEY-PLANE-DEGREE

平面最小障碍次数对全部有限域为无穷、2、3 或 5，具体见分类表。最后一类的四次下界及五次上界均成立。

零点自由三次的射影根型、二元四次偏导铅笔、五次斜率判别式和特征和。小域精确斜率及图连接集另验。

[原文](../phase-eleven/cayley/plane-degree.md)

### ML-CAYLEY-QUARTIC-NORM

q≥729 且特征大于三时，任意维数中零点自由的三次差分当且仅当为非满秩仿射线性映射的三次域扩张范数，仿射偏移在像外。秩二时二次部分唯一确定相对固定因子的偏移。

Cafure–Matera 仿射点界、Frobenius 分解及三组二次乘积独立性。

[原文](../phase-eleven/cayley/higher-degrees.md)

### ML-CAYLEY-ODD-MONOMIALS

奇数域阶与奇数次数满足互素和显式 Weil 界时，y+x^d 给出色数恰为 q 而没有线性染色的平面图。

斜率余类、偶对称原像计数、方根特征和界。

[原文](../phase-eleven/cayley/higher-degrees.md)

### ML-SCHUBERT-DOUBLE-64

1^p,2^q,H,K 在 H≤K≤64 及 n>K 的每秩和任意独立非负列权下具有 n 个简单负根。

有限真节点卷积与无限秩 Newton–Bernstein 系数证书，Kanako 复算 34–64。

[原文](../phase-eleven/schubert/double-through-64.md)

### ML-SCHUBERT-WIDE-ADJACENCY

任意相邻 Ferrers 行统一加 q 根单位权全高列，q 超过只依赖秩的可计算阈值时，两行及旧行与差分多项式分别严格交错。固定底板的最近根首项为 -(m-1)!q^{-(m-1)}。

满标记主项、组合尾界、Jacobi 内根与满摆放比共同决定外端次序。

[原文](../phase-eleven/schubert/wide-row-interlacing.md)

### ML-GAMMA-ORDERED-SEXTICS

κ=1, j≥2, 6j≤n<7j 的有序划分行有六个简单负根。次数不超过六的各行共同覆盖 κ=1 的某开邻域。

四探针 Bernstein 与高次系数界，486 行的整数 Sturm 及全形状比例阈值定理。

[原文](../phase-eleven/ordered/ordered-sextics.md)

### ML-WT-PROFILE-PROJECTION

固定支撑半径、质量和能量下，到规范 WT 偶根的最优 L2 距离有精确公式及半径振荡的锐利首项。

零均值 Hilbert 投影、分支系数平方及两条物理尾的积分。

[原文](../phase-eleven/wt/profile-projection.md)

### ML-PART-GROW-LOG-CENTER

j/W(n)→1 且 r p_{j-1}/p→∞ 时，按 r p_{j-1}(t−1) 缩放有 Ω(n/r²) 个简单非实根，局部间距 r²/n。

重定心吸收主标记项，泊松矩界与双鞍点 Rouché。

[原文](../phase-eleven/threshold/poisson-center.md)

### ML-PART-GROW-LOG-SLOPE-ONE

任意 j/W(n)→1 的序列最终都有简单非实根；下肩 r−j≫√r 的根计数阶为 n/[r(r−j)²]。

下肩条件泊松的几何亏量、统一特征函数损失及双鞍点，与中心区合并。

[原文](../phase-eleven/threshold/poisson-lower-shoulder.md)

### ML-RUNNER-RESIDUAL-SPEED-DICHOTOMY

对任意有理残余，2dk<1 时最大速度无界当且仅当至多 k−1 人闭覆盖正长度残余。否则可有效界定所有速度并判定。

单轨区间量、紧性、有理超平面分片和递归速度截断。

[原文](../phase-eleven/runner/finite-extension.md)

### ML-RUNNER-THRESHOLD-LOCAL

给出的 62、81、94 人有理配置的精确半径依次为 1/63、1/82、1/95，均是固定本组速度的小相位邻域的局部最小。

有理闭区间覆盖、达到时刻以及两处排他交接点形成强制相位环。

[原文](../phase-eleven/runner/search.md)

### ML-OVERLAP-MULTI-PLATEAU-DUAL

任意多个活动平台上的严格二分由对齐自相关和首阶严格方向刻画；指定首阶方向后，一阶或二阶严格下降的路径由完整非负双对偶刻画。

精确半格自相关恒等式与有限维严格分离，覆盖所有 W 行依赖。

[原文](../phase-eleven/overlap/plateau-dual.md)

### ML-EULERIAN-SQUARE-1200

Eulerian 矩阵平方前 1200 行除共同零外全为简单负根，余式的连续行严格交错。

既有 1–1040 证书接上 Kanako 的 1040–1200 Graeffe 有向球核验。

[原文](../phase-eleven/eulerian/finite-extension.md)


## [四次 Cayley 染色与全秩高度证书](../phase-eleven/quartic-colouring/README.md)

### ML-CAYLEY-QUARTIC-ALL-DIMENSIONS

特征大于三、q≡1 mod 3 的有限域上，任意维数的四次 Cayley 真染色都可线性化。每个至少二维的空间中，最小障碍次数恰为五次，且达例色数恰为 q。

仿射平面截面、Chevalley–Warning、范数与混合偏导；七元域单独证明及精确复算见 cayley/seven.md。

[原文](../phase-eleven/quartic-colouring/cayley/quartic-linearization.md)

### ML-CAYLEY-ZERO-FREE-CUBIC-ESSENTIAL-RANK

特征大于三、q≥11 或 q=7 时，无零三次多项式的必需变量数至多二。秩二时 q≥11 仅有仿射线性范数，q=7 还有三条无穷远分支的显式分裂型。

平面截面；七元域的切超平面因子与非平凡奇点矛盾。

[原文](../phase-eleven/quartic-colouring/cayley/seven.md)

### ML-CAYLEY-QUARTIC-DIFFERENCES

q≥4096 的奇特征域上，无零四次差分为两个无零二次式的积、仿射线性四次范数，或无公共零的二次对的二次范数。最后一种或者铅笔有无零成员，或者二次对共同只依赖至多十四个线性形式。

绝对不可约点界、Frobenius 因子轨道、Gauss 和与限制秩界。

[原文](../phase-eleven/quartic-colouring/cayley/higher-differences.md)

### ML-SCHUBERT-TWO-LONG-HEIGHT-80

对 1≤H≤K≤80 与任意 n>K、任意短列数和独立非负列权，双长列 Schubert Z 行有 n 个简单负根。

沿用有理 Newton–Bernstein 与 Jacobi 真节点卷积，65–80 的每个 K 以 2K 切分秩范围。

[原文](../phase-eleven/quartic-colouring/schubert/double-through-80.md)

### ML-SCHUBERT-WIDE-ADJACENT-QUADRATIC

任意底板和相邻行扩张，同加 q≥Cn² 个单位权全高列即严格交错，允许独立非负旧列权。行差亦严格交错。

按实际回零分解 Motzkin 路径；单长段用 Jacobi 递推吸收误差，双长段保留一个角度因子。

[原文](../phase-eleven/quartic-colouring/schubert/quadratic-row-extension.md)

### ML-RUNNER-TWO-OUT-ONE-IN

从固定 95 人和 63 人构型删任意两轨后补一轨，均无法产生 94 人和 62 人严格反例。补轨速度任意正整数，相位任意实数。

开放带的精确支持扫掠、有限速度界与严格有理相位区间交。

[原文](../phase-eleven/quartic-colouring/runner/search.md)

### ML-RUNNER-FINITE-PROBE-PHASE-MASKS

任意有理残余和有限速度范围，有限有理点的全部连续相位覆盖掩码可由圆上开区间和事件点枚举，给出精确的多轨不可能性判定。

相位圆的事件剖分、异速集合覆盖与逐次补入未覆盖点。

[原文](../phase-eleven/quartic-colouring/runner/search.md)

### ML-WT-PROFILE-QUARTER-SHARP

完整单偶窗的轮廓稳定性最优指数为 1/4，同时适用于自相关 L¹ 和 L¹+L∞ 误差。达例距离为 4/√(πL)·(1+o(1))，误差与最佳表成本为 L⁻² 阶。

高频偶实变号因子、条带 Fourier 控制、正自相关修复和矩成本双覆盖。

[原文](../phase-eleven/quartic-colouring/wt/sharp-profile-stability.md)

### ML-GAMMA-ORDERED-SEPTICS

有序集合划分次数不超过七的全部行均有简单负根，并共享一个 κ=1 的连续形状开邻域。

精确极点系数包络、五个固定探针、一个高次系数探针、4,550 行整数 Sturm 补集。

[原文](../phase-eleven/quartic-colouring/ordered/septics.md)

### ML-GROWING-BLOCK-CRITICAL-FRACTIONAL-PHASE

j/W(n)^{3/2}→b 且极限相位距整数 β 时，b²<β(1−β) 充分保证最终每行有非实根。β<1/2 得 n/W(n)² 阶简单零，β=1/2 得 n/W(n)³ 阶非实零（重数）。

Lambert 高度比较、固定大振幅打破首交点并列、半整数相位的导数分离。

[原文](../phase-eleven/quartic-colouring/threshold/critical-phase.md)


## [宽板严格交错与二次铅笔](../phase-eleven/wide-board-interlacing/README.md)

### ML-SCHUBERT-WIDE-ADJACENT-LINEAR

任意底板和相邻行扩张，同加 q≥Cn 个单位权全高列即有简单负根和严格交错。旧列可有任意有限非负权。行差亦严格交错。

对空置行插入单位权全高列得到指定回零集的几何界。按最长本原段和其余长度的可和乘积控制 Jacobi 根的扰动与外根次序。

[原文](../phase-eleven/wide-board-interlacing/schubert/linear-row-extension.md)

### ML-SCHUBERT-TEN-TERMINAL-HEIGHTS

当 H,K 均属于最高十档 n−10 至 n−1 且 1≤H≤K<n 时，任意短列数及有限非负列权的双长列 Schubert Z 行有 n 个简单负根。

小秩用先前 K≤80。大秩用精确混合前缀、Jacobi 两带、四分相对谱段与有理多项式系数符号。

[原文](../phase-eleven/wide-board-interlacing/schubert/ten-terminal-heights.md)

### ML-CAYLEY-QUADRATIC-PENCIL-FIVE-SHARP

奇阶有限域的两个仿射二次式无公共零而每个非零铅笔成员有零时，共同只依赖至多五个线性坐标，且界锐利。q≥7 时五坐标型在仿射换元及铅笔换基下有正规形。

Gauss 和迫出低秩成员，以纤维的仿射张成控制共同变量。五坐标正规形另用 Hasse 界与四次多项式的逐射线平方判别。

[原文](../phase-eleven/wide-board-interlacing/cayley/five-coordinate-pencil.md)

### ML-CAYLEY-MAXIMAL-NORM-STEP-COMPATIBILITY

在特征大于五时，锐利五坐标无零四次二次范数可被五次染色的实际中心差分实现。该极大范数步的四次最高差分支持与另一方向的支持若交维至多二，则另一方向湮灭其五维支持。

中心差分的三角求逆、二次几何因子满秩、混合偏导等式与两个几何超平面上的不可约二次限制。

[原文](../phase-eleven/wide-board-interlacing/cayley/five-coordinate-pencil.md)

### ML-RUNNER-INTEGER-JOINT-PHASE-BOXES

固定速度和有理相位盒时，跨越公共覆盖核缺口的有序弧链给出整数差分约束析取。结论可排除连续相位盒中任何联动相位。

公共核分解、覆盖弧链、整数缩放与负环检测。已覆盖四组精确输入盒，另外记录了更宽的浮点探索。

[原文](../phase-eleven/wide-board-interlacing/runner/phase-boxes.md)

### ML-GAMMA-ORDERED-OCTICS

对 j≥2 的任意有序行，次数不超过八时有简单负根。这些行共享一个 κ=1 的开邻域。

六个固定有理 Bernstein 探针、一个边系数探针、分式形式级数、整数 Sturm 及连续形状的统一比例阈值定理。

[原文](../phase-eleven/wide-board-interlacing/ordered/octics.md)

### ML-WT-RADIUS-4913-2500

完整单偶窗与两覆盖修复可达到物理支撑半径 (4913/2500)a+o(1)，自相关误差与最优表成本达到指数 2500ρ/4913，并分别保留 R^(−3/2) 和 R^(−1/2) 因子阶。

仿射 Green 源密度，直接对凹势取切线并用有理数包络验证全部物理与 Gaussian 不等式。

[原文](../phase-eleven/wide-board-interlacing/wt/affine-repair-radius.md)

### ML-EULERIAN-XIE-V1-SEAM-AUDIT

Zenodo 24630779 v1 的 Eulerian 矩阵平方证明中，Lem. 6.2 的低端接缝渐近比为 20/11，违反其上界 1.35。Lem. 6.3 的正项误差估计级数发散。

Eulerian 极点与 Bonferroni 给出接缝渐近，n=2500 用精确整数比复查。中段误差正项与调和级数同阶。

[原文](../phase-eleven/wide-board-interlacing/eulerian/xie-audit.md)

### ML-GROWING-BLOCK-HALF-INTEGER-COUNT

临界尺度 j/W(n)^(3/2)→b∈(0,1/2)、j/W(n) 的相位趋向半整数时，最终每行至少有 c_b n/W(n)^2 个非实根，按重数计。

将导数鞍点移动到固定距离，利用可独立于位移常数控制的归一化误差分离次鞍点。

[原文](../phase-eleven/wide-board-interlacing/threshold/half-integer-count.md)

### ML-OVERLAP-ALL-ACTIVE-PLATEAU-AVERAGES

任意多个活动平台下，存在任意小均值保持等分，使活动整数点与所有活动平台均值严格下降，当且仅当 S⊂I−I。2 floor(|I|/2)+3 等分足够。

平台积分的反对称原函数形式，等分波形上的非退化反对称配对和共有核方向，实现全部相容平台降幅。

[原文](../phase-eleven/wide-board-interlacing/overlap/all-plateau-averages.md)


## [Schubert 行锥与跑者临界构型](../phase-eleven/row-cones-and-runner-thresholds/README.md)

### ML-SCHUBERT-FIVE-INDEPENDENT-MASK-ROW-EXTENSION

相邻两秩共用任意非负掩码权，空掩码权为一，且掩码限于前五个共同内部时间时，两行有简单根并严格交错。

Jacobi 回推行列式和首个共根时的端点对数导数约束。有限补集用整数 Bernstein 分离。

[原文](../phase-eleven/row-cones-and-runner-thresholds/schubert/five-row-interlacing.md)

### ML-SCHUBERT-SIX-MASK-SHARED-ROOT

在秩七和八，六行独立掩码模型只给空集、{1}、{1,6} 三项正权即可得到共同负根 −1/17。

有理二乘二消元，两个非空掩码权严格为正。

[原文](../phase-eleven/row-cones-and-runner-thresholds/schubert/five-row-interlacing.md)

### ML-SCHUBERT-SIX-FERRERS-ROW-EXTENSION

任意六行以内的 Ferrers 板及其空行扩张在每一秩严格交错。允许列集有任意非负权，列集的各可行放置同权，空选择权为一。行差也严格交错。

按可行行集的分量序主理想分组。有限秩整数 Bernstein 分离，大秩用原掩码行列式。

[原文](../phase-eleven/row-cones-and-runner-thresholds/schubert/six-ferrers-rows.md)

### ML-CAYLEY-MAXIMAL-NORM-DERIVATIVE-RANK-FIVE

五次染色的五坐标极值二次范数步中，最高差分的每个非零方向导数均保留全部五个坐标；当方向不湮灭各向异性二元式时该三次式绝对不可约。

考察两个双曲变量的二次项，再用满秩二次因子的互素性和 Gauss 引理。

[原文](../phase-eleven/row-cones-and-runner-thresholds/cayley/maximal-step-interactions.md)

### ML-CAYLEY-MAXIMAL-NORM-SIX-COORDINATE-INTERACTION

在特征大于五、q≥4096 的域上，五坐标极值范数步和不同最高差分支持的真步若混合三次差分非零，后者的最高差分必为共用满秩二次式的平方加一个外部线性式的四次幂，支持维数恰为六。存在同一五次多项式同时实现这两步。

混合偏导对称。区分当另一步有无零一元铅笔成员时的三次支撑，显式中心反差分构造六坐标例。

[原文](../phase-eleven/row-cones-and-runner-thresholds/cayley/maximal-step-interactions.md)

### ML-RUNNER-MULTISLOT-INTEGER-DIFFERENCE-BOX

有理速度相位菜单的联合覆盖可归约为整数差分逻辑。在指定 58 和 84 人种子盒内，临界半径下给定 75、100 个槽选项及一至四处替换均不可能覆盖。

重叠覆盖链的整数潜势，按缺口加入必要的固定时刻与续接子句。

[原文](../phase-eleven/row-cones-and-runner-thresholds/runner/joint-replacements.md)

### ML-RUNNER-ALL-SPEED-SINGLE-SLOT-SURGERY

在 58 人种子附近，半宽 r/10、r=1/59 时，其余各轨可联动而任一槽的任意整数换速及实相位仍无覆盖。69 人种子在 r=1/70−10^−12、半宽 r/50 时对应结论同样成立。

其余轨的扩大覆盖留下必要缺口，最长缺口给有限速度上界，相位区间交集和整数差分逻辑闭合全部剩余选项。

[原文](../phase-eleven/row-cones-and-runner-thresholds/runner/joint-replacements.md)

### ML-RUNNER-69-EXACT-THRESHOLD-PHASE-LOCAL-MINIMUM

给定公有 MV2 69 人速度组，记录中的有理相位覆盖半径恰为 1/70；一条由速度 2 和 138 组成的暴露接点循环迫使它在固定速度下成为局部最小。

有理弧覆盖复算并在两个接点逐轨核对距离。

[原文](../phase-eleven/row-cones-and-runner-thresholds/runner/joint-replacements.md)

### ML-GROWING-BLOCK-STRICT-REAL-PHASE

令 r=W(n)，若 j/r^(3/2)→b>0、j/r 的相位趋 α，且 b²>||α||(1−||α||)，最终整行所有根均为简单负根。

内层 Lambert 与 Airy 计数沿用统一鞍点差。外层分解系数的有限角周期，保留次周期线性相位，并在复系数指标上用留数轮廓比较 Fourier 峰。

[原文](../phase-eleven/row-cones-and-runner-thresholds/threshold/strict-real-region.md)

### ML-GROWING-BLOCK-LOG-BOUNDARY-SHIFT

在临界曲线 b²=α(1−α)、0<α<1/2 上，(j²/r³−{j/r}(1−{j/r}))/(log r/√r) 的严格次阶分界常数为 3b(1−2α)/2；下侧最终至少有 c n log r/r^4 个简单非实根，上侧最终整行简单负根。

外层相位漂移和 H 因子抑制在 s=r−(3/2)log r 平衡。上侧保留正角损与有效曲率，下侧用两层复鞍点交叉和 Rouché。

[原文](../phase-eleven/row-cones-and-runner-thresholds/threshold/first-half-boundary.md)

### ML-GROWING-BLOCK-SECOND-HALF-LOG-BOUNDARY

在临界曲线 b²=α(1−α)、1/2<α<1 上，相同归一化的严格次阶分界常数为零；下侧最终至少有 c n log r/r^(5/2) 个简单非实根，上侧最终整行简单负根。

相位向半圆外漂移使次周期弱化。非实侧取 s=r−1，在相反方向的次周期做两项复鞍点计数。

[原文](../phase-eleven/row-cones-and-runner-thresholds/threshold/first-half-boundary.md)

### ML-WT-RADIUS-98241-50000

完整单偶窗两覆盖修复的物理支撑半径可达 (98241/50000)a+o(1)，达到指数 50000ρ/98241，并保持自相关和表成本的原有多项式因子阶。

用更紧分支高度包络延长第一道割口，重新选择仿射 Green 源密度，逐项验证两条切线和 Gaussian 严格余量。

[原文](../phase-eleven/row-cones-and-runner-thresholds/wt/longer-slit-repair.md)

### ML-EULERIAN-FINITE-FULL-ROWS-1500

普通 Eulerian 矩阵平方第 1 至 1500 行有简单零根和简单负实的非零根。去掉零根后，对该范围内每对相邻行严格交错。

从 1200 至 1500 重复 Graeffe 平方和向外舍入对数根模比较，与前一有限证书首尾相接。

[原文](../phase-eleven/row-cones-and-runner-thresholds/eulerian/finite-1500.md)

### ML-OVERLAP-TRISECTION-LINEAR-STRESS-SUFFICIENT

任意数量活动平台下，若对给定自由格支撑和基波方向的线性压力多胞体测试通过，则三等分能在任意小振幅严格下降全平移峰值。

以相反反射奇偶的两种三等分波形分离主交叉项，活动差排除单支平方，应用两个反射节点的二阶对偶判据。

[原文](../phase-eleven/row-cones-and-runner-thresholds/overlap/linear-trisection.md)

### ML-GAMMA-ORDERED-THIRD-POLE-COEFFICIENT

有序 Gamma 形状的极点多项式顶端第三系数相对幂近似的差为 binom(k+1,3)(1+6(log2)+(log2)^2)/4，可用于九次及十次带的更紧有理探针。

对极点和式中最后三个长度展开，Taylor 余项与几何移位给出上下系数包络。

[原文](../phase-eleven/row-cones-and-runner-thresholds/ordered/higher-strips.md)

### ML-GAMMA-ORDERED-NINE-TEN-LARGE-CUTOFF

有序 Gamma 形状 κ=1 的九次带在阈值 j≥160 全部有简单负根，十次带在 j≥256 全部有简单负根。

极点前三项的确定性系数包络，六张小区间有理 Bernstein 符号图与极端根符号。

[原文](../phase-eleven/row-cones-and-runner-thresholds/ordered/higher-strips.md)

### ML-GAMMA-ORDERED-NINE-TEN-FULL-STRIPS

所有 j≥2 且 ⌊n/j⌋=9 或 10 的有序集合划分行均只有简单负根。十次及以下的有序行共享一个包含 κ=1 的开 Gamma 形状区间。

精确居中极点多项式、两矩平移界、67 张有理 Bernstein 符号图与极端探针处理 j≥65。首块整数递推和 Sturm 覆盖 j=5..64，阈值 2..4 继承 Schubr。

[原文](../phase-eleven/row-cones-and-runner-thresholds/ordered/full-nine-ten.md)

### ML-SCHUBERT-DOUBLE-FLAG-TERMINAL-THROUGH-ELEVEN

对任意非负独立列权，两列长列高度 H≤K 都小于秩 n 且 n−H≤11 的 1^p,2^q,H,K 板有 n 个简单负 Z 根，适用所有秩的 66 种正亏量组合。

原切分公式的四个混合商在 Jacobi 谱区间上用清分母后的有理符号图。低秩和亏量至多十继承此前定理。

[原文](../phase-eleven/row-cones-and-runner-thresholds/schubert/eleven-terminal-heights.md)

### ML-GROWING-BLOCK-HALF-INTEGER-LOG-BOUNDARY

当 α→1/2、b→1/2 时，以 (log r)/√r 归一化后的临界曲线差的严格分界常数也是零。下侧最终至少有 c n/r^(5/2) 个简单非实根，上侧最终整行简单负根。

在两个对数尺度以下的外层鞍点选择离半整数较远者。次周期共轭在实际 Fourier 鞍点上消去相同误差，分离两峰。

[原文](../phase-eleven/row-cones-and-runner-thresholds/threshold/first-half-boundary.md)

### ML-GROWING-BLOCK-FIRST-HALF-BOUNDARY-CONSTANT

对 0<α<1/2，令 a_n=b_n(1−2α_n)、a=lim a_n>0，在主阶临界曲线上 √r δ_n−(3/2)a_n log r 的下一严格分界常数为 a log a−2a。下侧最终至少有 c n/r^4 个简单非实根，上侧最终整行简单负根。

保留次周期在复系数指标下的线性相位修正，结合 H 因子的精确实损，优化 e^c−ac+a。

[原文](../phase-eleven/row-cones-and-runner-thresholds/threshold/first-half-boundary-constant.md)

### ML-CAYLEY-TWO-GUARDED-SIX-COORDINATE-STEPS

两个六坐标有守卫范数步的支持空间不同时，若混合三次差分非零，则要么是共用守卫上的纯立方，要么是共用满秩二次式因子的五坐标三次式。两种情形都可由实际五次染色实现。

六坐标四次型的非零方向三次导数只有一、五、六种支撑维数，按混合偏导等式与二次因子唯一性分类。

[原文](../phase-eleven/row-cones-and-runner-thresholds/cayley/maximal-step-interactions.md)

### ML-SCHUBERT-SEVEN-MASK-ROW-LARGE-RANK

相邻两秩的较大秩 n≥224 时，前七行任意共同非负独立掩码权的单位部扩张严格交错；空掩码权为一。

清除 Jacobi 回推分母后，在 1−x²=1/147 两侧逐系数验证行列式和首个共根的端点裕量。

[原文](../phase-eleven/row-cones-and-runner-thresholds/schubert/seven-rank-chart.md)

### ML-GROWING-BLOCK-SECOND-HALF-BOUNDARY-CONSTANT

对 1/2<α<1，令 a=b(2α−1)>0、u_0>0 满足 a u_0²=b(u_0+1)，则主阶临界曲线上 √r δ_n 的下一严格分界常数为 a−a log(1+u_0)−b/u_0。上侧最终只有简单负根，下侧至少有 c n/r^(5/2) 个简单非实根。

保留阶乘曲率与复次周期的线性修正，在有界正 v 上优化 av+b/(e^v−1)−a。

[原文](../phase-eleven/row-cones-and-runner-thresholds/threshold/first-half-boundary-constant.md)

### ML-GROWING-BLOCK-UPPER-ENVELOPE-SHARP-THREE-EIGHTHS

令 J(n) 为存在非实根的最大块大小阈值。以 √W(n) log W(n) 归一化后，(1/2)W(n)^(3/2)−J(n) 的下极限等于 3/8。对每个 γ>3/8 有无穷多个阈值具有相应亏损 γ√W(n) log W(n)+O(1) 和至少 c_γ n log W(n)/W(n)^(7/2) 个简单非实根。

在外层鞍点调节半整数相位到 A/√W(n)，利用次周期共轭消去相同误差，在实方向旁分离两个最强 Fourier 项并作 Rouché 计数。

[原文](../phase-eleven/row-cones-and-runner-thresholds/threshold/sharp-upper-envelope.md)

### ML-CAYLEY-SEXTIC-RANK-FOUR-PROJECTION-OBSTRUCTION

特征大于六且 q≥16384 时，六次多项式的单个真步五次差分最多使用四个坐标且可取等。当存在四坐标情形时，所有真步在相应四维商上的投影张成至多一维。因而张成空间的真步集只有至多三坐标的五次差分。

五个共轭线性因子的一阶极化保留原空间。通过十个非有理奇点恢复其超平面，再以混合偏导等式迫使投影共线。

[原文](../phase-eleven/row-cones-and-runner-thresholds/cayley/sextic-norm-blocks.md)

### ML-CAYLEY-SEXTIC-ESSENTIAL-SPACE-SPLITTING

真步集张成空间的六次大域 Cayley 染色中，每个非零五次差分的必需形式空间决定独立直和块，块维数至多三。剩余多项式至多五次。两类三坐标范数与乘积分支也不能有非零最高混合导数。

在最高混合导数丢掉坐标的分支，改用完整的中心混合差分恢复支持；然后逐次对齐中心差分的齐次项。

[原文](../phase-eleven/row-cones-and-runner-thresholds/cayley/sextic-norm-blocks.md)

### ML-CAYLEY-FULL-LINEAR-NORM-POLAR-RIGIDITY

扩张次数 d≥6、特征大于 d+1 时，用满 d−1 个坐标的次数 d 线性范数的任意非零基域方向偏导绝对不可约，保留全空间并决定原范数到常数倍。同类真步若混合导数非零，投影必共线。

从极化奇点的正维分支恢复所有共轭超平面。用维数排除因式分解。

[原文](../phase-eleven/row-cones-and-runner-thresholds/cayley/higher-norm-polars.md)

### ML-GROWING-BLOCK-UPPER-ENVELOPE-NEXT-CONSTANT

令 r=W(n)。[J(n)−r^(3/2)/2+(3/8)√r log r]/√r 的上极限精确等于 π²/6−1/4+(3/4)log(3/2)。任意固定常数的严格下侧有无穷多个各含至少 c n/r^(7/2) 简单非实根的达例，严格上侧最终全有简单负根。

带阶乘校正的双鞍点联合驻相保留 1/r 项。对半整数相位和偏移鞍点优化，并对两侧分别应用圈计数和 Rouché。

[原文](../phase-eleven/row-cones-and-runner-thresholds/threshold/upper-envelope-next-constant.md)

### ML-RUNNER-FIXED-PUBLIC-DELETION-58-THRESHOLD

在 1/59 处，保持公开 63、79、80、82、83、83 人种子的速度相位不变，覆盖所需最少轨迹数分别为 60、63、65、64、65、65。

精确有理区间扫描找到成对不相交的覆盖者集合，并找出同基数子覆盖。

[原文](../phase-eleven/row-cones-and-runner-thresholds/runner/joint-replacements.md)

### ML-GROWING-BLOCK-HALF-INTEGER-ENVELOPE-PHASE

按锐利上包络中心化后，令 τ_n=√r({j/r}−1/2)+(log r)/4→τ，H_n→H。严格相界为 1/2+π²/6−min_c[3c/4+e^(−c)/2+(τ+c/2−1/2)²]；上侧最终简单负根，下侧最终至少 c n/r^(7/2) 个简单非实根。若 |τ_n|→∞ 且 H_n 有界，最终简单负根。

在联合驻相公式中保留半整数相位的中心化参数，对外层位移作严格凸优化，再以窄角度 Rouché 计数闭合下侧。

[原文](../phase-eleven/row-cones-and-runner-thresholds/threshold/upper-envelope-next-constant.md)

### ML-RUNNER-AFFINE-TIGHT-CONFIGURATIONS-58-62

一套共同的速度删加与仿射相位规则给出 58 至 62 人五个有理种子，每个覆盖半径恰为 1/(n+1)，各有暴露的双轨循环。

截断 Poliakova 规则，用额外的速度 128 接续速度 64 的负半窗，再逐轨核对临界见证。

[原文](../phase-eleven/row-cones-and-runner-thresholds/runner/truncated-affine-threshold.md)

### ML-RUNNER-TIGHT-AFFINE-DISJOINT-CYCLES-SURGERY

58 与 60 人的仿射临界配置分别有 20 与 21 个互不交叠的暴露循环。在半宽 1/3835 和 1/15860 的相位盒内，其余轨同时移动后仍无法以任意正整数速度和实相位的单槽替换得到严格反例。

从每个循环选取一个可移动的网格见证，按替换速度奇偶给覆盖容量，再以扩大后残缺区间限制所有剩余速度与相位。

[原文](../phase-eleven/row-cones-and-runner-thresholds/runner/truncated-affine-threshold.md)

### ML-SCHUBERT-SEVEN-FERRERS-EMPTY-ROW-EXTENSION

每个至多七行的 Ferrers 板及其空行扩张在所有秩严格交错，同选列集各可行放置可共享任意非负权。相应行差也严格交错。

有限秩用分量序主理想向量的精确整数 Bernstein 分离，大秩用独立掩码行列式。

[原文](../phase-eleven/row-cones-and-runner-thresholds/schubert/seven-rank-chart.md)

### ML-RUNNER-PUBLIC-SEED-SIX-REPHASE-MENUS

公开 63、82、83 人构造的六个指定删减种子，在目标规模 58、60、81 的 1/(n+1)−10^−12 处，排除了各自 4r/5 盒内和两槽菜单内的联合换相及换速。

有限菜单整数差分逻辑，逐个覆盖缺口和选定续接约束。

[原文](../phase-eleven/row-cones-and-runner-thresholds/runner/joint-replacements.md)

### ML-RUNNER-TWO-SLOT-FOLDED-MULTIPLES-58-60

对两个新临界配置，在同一连续相位盒内，两槽同时替换成任意 59 或 61 的倍速均无法实现严格覆盖。仅一个倍速时，模逆距离和区间约束把 58、60 人的候选删减对减到 94 与 73 对。

将扩张后残缺区间折叠到 p 等分商圈。倍速共用覆盖纤维，非倍速每纤维最多命中两个且受模逆间距限制。

[原文](../phase-eleven/row-cones-and-runner-thresholds/runner/truncated-affine-threshold.md)

### ML-RUNNER-COMPLETE-TWO-SLOT-SURGERY-58-60

58 与 60 人仿射临界配置中，任意两个槽均可换为任意正整数速度和实相位。其余轨迹分别在半宽 1/3835 和 1/15860 的相位盒内同时改变后，依然无法以严格小于 1/(n+1) 的半径覆盖。

连续缺口的长带分解限制快轨速度，逐个相反接点的相位容量排除两条非倍速，折叠残余与有理端点和中点排除混合倍速。

[原文](../phase-eleven/row-cones-and-runner-thresholds/runner/truncated-affine-threshold.md)


## [双长列的短高度交错](../phase-eleven/short-height-interlacing/README.md)

### ML-SCHUBERT-ADJACENT-DOUBLE-POLYNOMIAL-RANK

存在绝对常数 C。双长列板 1^p,2^q,H,K 只要满足 1≤H≤K<n 且 n≥CK^2，就与其空行扩张严格交错，均有简单负根，行差也严格交错。覆盖任意有限非负列权。

相邻 Jacobi 秩精确相位、首个共根的端点对数导数界，以及首个掩码位置控制的传递误差和按角尺度的自由组振幅。

[原文](../phase-eleven/short-height-interlacing/schubert/short-height-interlacing.md)

### ML-SCHUBERT-POSITIVE-FREE-GROUPS-ADJACENT

对固定有限前缀中自由 Jacobi 商在 0<x<1 严格为正的固定掩码组，任意共享非负组权在足够大的秩均给出严格相邻交错。

固定有限组的紧致下界与与权重无关的端点估计。

[原文](../phase-eleven/short-height-interlacing/schubert/short-height-interlacing.md)

### ML-SCHUBERT-DOUBLE-COLUMN-ALL-RANK-THROUGH-86

对 1≤H≤K≤86、任何 n>K 及任意有限非负列权，1^p,2^q,H,K 的 Schubert Z 多项式有 n 个简单负根。

K≤80 使用已有证书。其余六个 K 使用真 Jacobi 节点有理分离和大秩 Newton–Bernstein 证书。

[原文](../phase-eleven/short-height-interlacing/schubert/double-through-86.md)

### ML-RUNNER-AFFINE-ONE-AFTER-TWO-58-61

目标人数 n=58,59,60,61 时，从对应 n+1 人仿射构型删任意两人，固定其余速度和相位，任意补一条合法整数速度与实相位的轨迹，仍不能严格覆盖到 1/(n+1) 以下。

穷尽删除对，精确提取固定开带的残余区间和孤立点，利用最长区间限制速度并求相位交集。

[原文](../phase-eleven/short-height-interlacing/runner/affine-shrinking.md)

### ML-RUNNER-84-FROZEN-ADD-83-PHASE-BOX

从两份固定版本的公开 83 人构型补一条任意合法整数速度和实相位的轨迹，即使每条旧轨迹相位独立变动至多 21/250000 圈，也无法在半径 1/85 闭覆盖。

用放大的旧轨迹带给出有理残余间隙，精确排除每个可用新增速度的所有相位。

[原文](../phase-eleven/short-height-interlacing/runner/frozen-addition-84.md)

### ML-RUNNER-84-85-86-EXPOSED-CHAIN-RADII

新的 84、85、86 人有理相位构型分别达到固定速度下的局部最优覆盖半径 3/254、3/254、1/86。

闭覆盖达到该半径。两处相反方向且由两条弧独占的接触给出局部下界。

[原文](../phase-eleven/short-height-interlacing/runner/contact-cycles.md)

### ML-CAYLEY-QUINTIC-MIXED-CUBIC-POLAR-RECOVERY

特征大于五时，aℓ^3+BJ 中 a 非零、B 秩至少四、J 属于 B 的线性形式空间且与 ℓ 独立，则三次式绝对不可约。其形式空间维数至少五时，正维奇异分支上的二阶 Taylor 项恢复 J 的线及 ℓ 模 J 的线。

超平面上的秩下降、奇异点计算与 Taylor 二次式的最大公因式。

[原文](../phase-eleven/short-height-interlacing/cayley/quintic-five-forms.md)

### ML-CAYLEY-SPANNING-QUINTIC-FIVE-FORMS

q≥4096 且特征大于五时，合法步长张成空间的五次有限域 Cayley 染色，其每个合法中心差分至多用五个线性坐标。含无零铅笔成员的二次范数分支中，补成员的二次型秩至多四。

混合三次式的奇异结构、同参数步骤之间的对称性及下一齐次层的混合导数。

[原文](../phase-eleven/short-height-interlacing/cayley/quintic-five-forms.md)

### ML-CAYLEY-QUINTIC-MAXIMAL-PENCIL-BLOCK

q≥4096、特征大于五且合法步长张成空间时，若一个五坐标铅笔的每个非零成员都有零点，相应非线性五次染色沿其五维分量与其补空间分裂。

五坐标模型混合三次式排除其他形式，随后利用完整差分逐阶排除混合单项式。

[原文](../phase-eleven/short-height-interlacing/cayley/quintic-five-forms.md)


## [线性秩界与 Gamma 实根性](../phase-eleven/linear-rank-interlacing/README.md)

### ML-SCHUBERT-DOUBLE-ADJACENT-LINEAR-RANK

存在绝对常数 C。双长列板 1^p,2^q,H,K 满足 1≤H≤K<n 且 n≥CK 时，空行扩张的相邻两秩及相应行差严格交错，根为简单负根。允许每个选中列集有自己的非负权，由其可行放置共享。

按切点长度估计端点转移，并对各列组的自由振幅给出相对传递误差。

[原文](../phase-eleven/linear-rank-interlacing/schubert/linear-rank-interlacing.md)

### ML-GAMMA-EARLIER-ROOTS-LOW-SHAPE-ONSET

整数 d=⌊n/j⌋≥2、B=d+2，且 j≥B^{64d} 时，任意 0<κ≤1 的 Gamma 行均有 d 个简单负根，包含完整有序点。

早半单位的硬杆倒数根作分隔点，同号延迟积分给出分隔值下界，再用有限系数转移。

[原文](../phase-eleven/linear-rank-interlacing/ordered/earlier-root-separators.md)

### ML-GAMMA-EARLIER-ROOTS-MODERATE-SHAPE-ONSET

整数 d=⌊n/j⌋≥2、B=d+2。存在绝对 C，对 1≤κ≤d²，若 j≥B^{C(d+κ)}，则 Gamma 行有 d 个简单负根。

积分下界和系数转移均保留对形状与次数的线性指数。

[原文](../phase-eleven/linear-rank-interlacing/ordered/earlier-root-separators.md)

### ML-GAMMA-EARLIER-ROOTS-ALL-SHAPES-GROWING

若 n→∞、d=⌊n/j⌋ 且 d² log(d+2)=o(log j)，则最终所有正 Gamma 形状及普通划分端点同时有完整次数的简单负根。

早根分隔值绝对下界的指数对形状线性，中等形状用有限系数转移，大形状用集中估计。

[原文](../phase-eleven/linear-rank-interlacing/ordered/earlier-root-separators.md)

### ML-RUNNER-57-TO-58-ONE-OUT-TWO-IN-CONTINUOUS

公开 tomdif 57 人构型删任一条轨迹后，保留其余速度并允许各相位独立挪动至多 1/4000 圈，再增任意合法的两条轨迹，仍无法在 1/59 闭覆盖。

放大旧带提取剩余间隙，用测度和间隙内部的相位限制求双速度上限，再对有理端点穷尽单轨容量。

[原文](../phase-eleven/linear-rank-interlacing/runner/one-to-two-public.md)

### ML-RUNNER-80-TO-81-ONE-OUT-TWO-IN-FIXED

公开 80 人种子删任一条轨迹后，固定其余速度与相位，增任意合法的两条轨迹，仍无法在 1/82 闭覆盖。

精确双速度上限和有理端点最大覆盖容量。

[原文](../phase-eleven/linear-rank-interlacing/runner/one-to-two-public.md)

### ML-RUNNER-63-TRANSFER-58-60-LOCAL-THRESHOLDS

从 63 人种子得到的两个新速度构型在 58、60 人分别有 1/59、1/61 的精确局部最优覆盖半径。

周期重叠链的有理差分约束，加独立闭区间合并和相反接触核验。

[原文](../phase-eleven/linear-rank-interlacing/runner/one-to-two-public.md)

### ML-CAYLEY-SPANNING-QUINTIC-NONGUARDED-FOUR-FORMS

有限域 q≥4096、特征大于五，合法步长张成空间的五次 Cayley 染色中，若二次扩张范数铅笔的每个非零成员都有零点，其中心差分至多依赖四个线性坐标。

用混合三次式唯一秩二切锥恢复两个线性因子，以混合导数相等排除五坐标铅笔。

[原文](../phase-eleven/linear-rank-interlacing/cayley/no-five-coordinate-pencil-block.md)

### ML-CAYLEY-SPANNING-QUINTIC-CONSTANT-GUARD-FOUR-FORMS

在上述有限域和张成条件下，含常量无零成员的二次扩张范数差分至多依赖四个坐标。

比较满秩四的可约混合三次式与下一齐次层，排除补二次式在根基上的线性项。

[原文](../phase-eleven/linear-rank-interlacing/cayley/no-five-coordinate-pencil-block.md)


## [相邻秩端点比较](../phase-eleven/endpoint-comparison/README.md)

### ML-SCHUBERT-UNIFORM-ENDPOINT-REGION-MASKS

对任意同权旧掩码和追加行所产生的新掩码，全部权非负且空掩码权一时，标准化相邻秩 F_{n+1}(x)<xF_n(x) 在 n/√(n²+4)≤x<1 成立，允许非空的追加行。

终步向下的 Motzkin 路径可删除非最外配对或两原始段交界处的一降一升，给出连续系数比。

[原文](../phase-eleven/endpoint-comparison/schubert/endpoint-and-proportional-interlacing.md)

### ML-SCHUBERT-SHARP-ENDPOINT-ANGLE

对 n≥21，统一行比较 F_{n+1}(x)-xF_n(x)<0 的锐利端点区间为 0<n tan θ≤2√w_n，其中 x=cos θ，w_n 是 Catalan 加权多项式 P_n 在 [0,2] 的唯一零。极限 2√w_n 为 J₂(c)=cJ₃(c) 在 (2,2√2) 的唯一解。单根高度一列实现外侧变号。

固定第一步上升位置后比较缺失路径数。三配对与二配对由端点间距的条件分布控制，其余由路径删除控制。Kanako 整数核对和有理交替级数给出极限括号。

[原文](../phase-eleven/endpoint-comparison/schubert/sharp-endpoint-comparison.md)

### ML-SCHUBERT-DOUBLE-PROPORTIONAL-COLLISION-WINDOW

固定 0<η<1。双长列板 1^p,2^q,H,K 满足 H≤K≤(1−η)n 时，任意空行扩张的共同根只能在 2<n tan(min(θ,π−θ)) 且 n sin θ<M_η 的有界端点窗口内。允许任意非负列集共享权。

在共同 Jacobi 基中直接估计 V−e^{iθ}C 的额外 sin θ 因子。按列组聚合 Jacobi 包络，在中间角区保持严格正行列式。

[原文](../phase-eleven/endpoint-comparison/schubert/endpoint-and-proportional-interlacing.md)

### ML-SCHUBERT-FIXED-BOARD-EFFECTIVE-LINEAR

若固定板的边界多项式 H 在闭单位圆盘无零点，M=min_{|s|=1}|H(s)|，D=Σ_J 2^{|J|}w_J，则 m−h−1≥40(h+1)D/M 足以保证相邻秩 m−1,m 及对小秩的行差严格交错。

从转移向量的第二坐标直接得到相邻反向振幅的 sin θ 因子，再用绕数与行列式定号。

[原文](../phase-eleven/endpoint-comparison/schubert/endpoint-and-proportional-interlacing.md)

### ML-RUNNER-TWO-FREE-HELPERS-OPEN-PHASE-CELLS

对固定幸存轨迹和 r<1/4，用端点相位单元及一个相对时移的开区间相交可完整判定每对替换速度的严格覆盖。若两速度有有限完备上界，整项双替换可精确判定。

慢轨之间的距离超过快带宽，每个连通分支至多用一条慢带。覆盖每个剩余间隔等价于单带、双带或一慢带桥接两条快带给出的相对时移条件。

[原文](../phase-eleven/endpoint-comparison/runner/strict-two-slot.md)

### ML-RUNNER-EXPOSED-PAIR-DOUBLE-REPLACEMENTS-EXACT

固定其他轨迹时，指定阈值构型的暴露速度对 (2,116)、(42,80)、(86,40)、(86,160)、(136,54) 分别在 58、60、62、81、94 人规模中不能以任意合法不同正整数速度及任意实相位的双替换实现严格覆盖。

开放残余含孤立端点，使用完备速度上界和连续相位单元。81 人唯一端点可行单元对未通过剩余连续区间。

[原文](../phase-eleven/endpoint-comparison/runner/strict-two-slot.md)

### ML-WT-RADIUS-39271-20000

完整 WT 两覆盖修复的物理半径可达 (39271/20000)a+o(1)，指数为 20000ρ/39271，保持自相关误差和表成本原有的多项式因子阶。

24 段常密度 Green 源，连续源区间的逐段对数原函数上界，144 位 Arb 严格核验及既有 Gaussian 和两覆盖转移。

[原文](../phase-eleven/endpoint-comparison/wt/step-density-repair-radius.md)

### ML-CAYLEY-GENERAL-POSITION-LINEAR-NORM-POLAR

特征大于 d+1 且秩 r≥5 的次数 d 线性范数，若任意五个共轭形式独立，则任意非零基域极化导数保留全部 r 坐标，绝对不可约，并唯一重建范数超平面配置。

两两交点在各超平面上的分支分配与三重交点的秩三切锥推出绝对不可约。利用极化奇点线性子空间和关联次数还原超平面。

[原文](../phase-eleven/endpoint-comparison/cayley/generic-linear-norm-polars.md)

### ML-CAYLEY-SPANNING-NORM-ALTERNATIVE-DIRECTIONS

当真步张成且一个次数 d 最高差分属于一般位置秩 r≥5 的线性范数支，至少 r−1 个独立的投影方向来自其它差分类型。这些方向的最高差分本质秩至少 r，且几何无重因子。

用共同混合导数进行范数恢复和投影共线比较。重复几何因子必整除极化导数，与绝对不可约矛盾。

[原文](../phase-eleven/endpoint-comparison/cayley/generic-linear-norm-polars.md)


## [满高双列与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-FULL-PAIR-ALL-ROW-EXTENSIONS

秩 n 的 Schubert 板恰有两列且两列同高 n−1 时，任意非负选中列集共享权及允许的追加末行均给出简单负根、严格相邻行交错和严格行差交错。双选权可独立于两个单选权指定。

全列掩码的 Motzkin 幂卷积化为 Jacobi 组合。主角区的同基行列式作六组非负整数系数检查。端点区用二元 Arb 区间及严格尾和，覆盖有限小秩与全部较大秩。

[原文](../phase-eleven/full-height-columns/schubert/two-full-columns-row-extension.md)

### ML-SCHUBERT-NEAR-FULL-PAIR-PROPORTIONAL-INTERLACING

存在绝对 η>0 与 N。恰有两列的 Schubert 板在 n≥N 且 (1−η)n≤H≤K<n 时，对每个允许的追加末行与任意非负选中列集共享权，相邻行有简单负根并严格交错，行差严格交错。

在相邻行的共同 Jacobi 基中配对截去的单切与双切贡献，得到含额外 sinθ 因子的相对误差。近端有限角尺度用 Bessel 乘积与正行列式。

[原文](../phase-eleven/full-height-columns/schubert/near-full-two-column-interlacing.md)

### ML-RUNNER-THREE-HELPERS-OPEN-CELLS

固定筛余轨迹，三条整数速度轨迹在给定速度范围内严格覆盖整个剩余时间集，可用端点开放相位单元、区间内带重叠路径和严格差分约束完全判定。三条速度上界可由正长度缺口、慢带相位交集和加宽半径的两带点检验依次证明。

用区间占有率和两次侵蚀推出速度必要条件。有限个开放相位盒中穷尽所有简单带路径。差分图无非正周期等价于可行。

[原文](../phase-eleven/full-height-columns/runner/three-slot-strict-tests.md)

### ML-RUNNER-58-81-ALL-SPEED-THREE-REPLACEMENTS

对冻结的 58 人轨迹，固定删除速度 2、116 和任意第三速度。对冻结的 81 人轨迹，固定删除速度 86、160 和任意第三速度。所有 56 个与 79 个替换问题中，保持其余轨迹不动时都无法用三条合法互异正整数速度和任意实相位得到严格反例。

逐实例推导三个速度上界。58 人全部已由开放相位单元的端点掩码排除。81 人穷尽 135 个满足端点的相位单元三元组并用差分约束逐一排除。

[原文](../phase-eleven/full-height-columns/runner/three-slot-strict-tests.md)

### ML-CAYLEY-RANK4-GENERIC-POLAR-RECOVERY

特征大于 d+1 时，任意四个共轭形式独立的秩 r≥4 线性范数，其极化若在范数超平面补集光滑，则可在所有几何线性因子乘积中唯一恢复范数至标量。该条件在任意 4≤r≤d 的像与方向对的稠密开集成立，且在 4≤r<d 和充分大有限域上可实现为处处非零的仿射范数差分。

三重交点重建结合对偶投影计数。对归一极化由全一向量作投影，将失败条件降到倒数坐标的两个方程，用切空间维数排除一般子空间。

[原文](../phase-eleven/full-height-columns/cayley/rank-four-norm-polars.md)

### ML-CAYLEY-QUINTIC-NORM-EXCEPTIONAL-COUNT

对五次范数的任意秩四基域非零投影方向，极化可在所有几何线性因子乘积中唯一恢复原范数至标量。范数超平面之外出现额外奇点的基域射影方向恰有 q²+(1+χ(5))q+1 个，额外奇点为唯一基域普通二重点。五个范数平面之外的平面至多含四个几何奇点，达到者在没有和有额外奇点时分别恰有十和二十个。

由迹零超平面的平方映射将例外方向与非退化四维迹二次型的射影零点一一对应。二次特征和计数，再按平面系数的等值类分类奇点关联。

[原文](../phase-eleven/full-height-columns/cayley/rank-four-norm-polars.md)

### ML-EULERIAN-FINITE-FULL-ROWS-1800

普通 Eulerian 矩阵平方第 1 至 1800 行有简单零根和简单负实非零根。去掉零根后，该范围内每对相邻行严格交错。

逐块流式构造精确整数矩阵平方行，向外舍入 Graeffe 根模证书从第 1500 行接续旧证书并保留块边界的相邻比较。

[原文](../phase-eleven/full-height-columns/eulerian/finite-1800.md)


## [双列公共根的角度局部化](../phase-eleven/angular-localization/README.md)

### ML-SCHUBERT-DOUBLE-ALL-HEIGHTS-EDGE-LOCALIZATION

存在绝对 M,N。恰有两列的 Schubert 板任意高度 1≤H≤K<n、非负列集共享权及合法末行扩张，在 n≥N 时的相邻公共实根必满足 2<n tanθ 且 n sinθ<M，其中 θ=arccos|x|。

在每个切段乘积中转移最长的 Jacobi 因子。短列角尺度有界时以一切点主项和两切点协方差分开估计，控制相邻振幅的相对旋转。

[原文](../phase-eleven/angular-localization/schubert/mixed-extreme-interlacing.md)

### ML-SCHUBERT-MIXED-SHORT-NEAR-FULL-PAIR

存在绝对 η>0,N。在 n≥N 且 1≤H≤ηn、(1−η)n≤K<n 时，恰有两列的 Schubert 板在任意非负列集共享权及任意合法末行下，取得简单负根、严格相邻行交错及严格行差交错。

端点短列按首阶切点权归一，长列的全区间 Bessel 卷积给出四个显式向量。先用 Bessel 乘积与交替级数处理 T<4，再对 T≥4 的行列式配平方。

[原文](../phase-eleven/angular-localization/schubert/mixed-extreme-interlacing.md)

### ML-SCHUBERT-FIXED-MACROSCOPIC-COLUMNS-EDGE-LOCALIZATION

固定列数上界 D 和最低列高比例 δ>0。列高均至少 δn 的 Schubert 板，在共享非负列集权及合法末行下，相邻公共实根只可能出现在 n sinθ 有界的端点角区，界只依赖 D,δ。

每个切分选取最长段在共同 Jacobi 基中传递。固定任一非最长段长度后仍可自由选至多 q−1 个切点，与第 q 组的 Θ(n^q) 可放置数比较。

[原文](../phase-eleven/angular-localization/schubert/mixed-extreme-interlacing.md)

### ML-SCHUBERT-PROPORTIONAL-EDGE-CONVEX-HULL

双列高度比例趋于 0<α≤β≤1 时，相邻行在 θ=T/n 的两个数值归一后是四个 Bessel 积分向量的凸组合。若极限凸包避开原点，则该比例与角尺度下不发生公共根；若原点严格位于凸包内，则每个充分大近似秩可选非负列集权令其出现公共根。

对各组切点的包含排除核取有限维黎曼和，方向导数只增加最后一段长度。四个连续向量的严格内部条件对摄动稳定。

[原文](../phase-eleven/angular-localization/schubert/mixed-extreme-interlacing.md)

### ML-RUNNER-EVEN-CORE-TWO-ODD-COMPLETION

固定有理相位的偶整数速度核心且半径 0<r<1/8 时，两条互异奇整数速度轨迹能否严格补全，可由半圈折叠后各自的连续相位区间及匹配的奇偶向量精确判定。正长度缺口给出每条速度的有限上界；纯有理孤点用模数约减。

每条奇轨迹只能覆盖一个半圈副本。给定新速度时，道次恒定区间的相位交集只有唯一一组兼容提升。奇偶向量相等当且仅当其中一条整体半圈平移后能覆盖互补副本。

[原文](../phase-eleven/angular-localization/runner/folded-odd-pair.md)

### ML-RUNNER-58-60-TWO-ODD-REPHASING-SHARP-RADIUS

在截断仿射偶数速度母配置中任删三条偶速轨迹，允许各保留偶速相位独立调节，加入任意两条不同正奇数速度及任意实相位。在58、59、60人时，相位半宽分别为1/118、1/240、1/244，最小覆盖半径恰为1/59、1/60、1/61。

扩大偶带得到必要缺口，折叠筛选所有合法奇数速度及相位区间。两个原始接触点都按较快轨迹的时间延迟平移，得到联合排除。原截断仿射轨迹达到阈值且有理区间合并验证。

[原文](../phase-eleven/angular-localization/runner/folded-odd-pair.md)

### ML-RUNNER-94-TWO-ODD-ALL-FOUR-EVEN-DELETIONS

对2,4,…,192的固定偶相位母配置，采用 Poliakova 偶速相位方案的两种尺度1/95与1/97。任删四条偶速并加任意两条不同正奇数速度及实相位，在所得94人配置中无法严格覆盖半径1/95。

按可删除支撑单调剪枝，独立测试每条潜在奇轨迹对折叠剩余区间的相位交集，再匹配奇偶向量。

[原文](../phase-eleven/angular-localization/runner/folded-odd-pair.md)


## [双列首段分离与有序实根性](../phase-eleven/first-edge-separation/README.md)

### ML-SCHUBERT-DOUBLE-ALL-HEIGHTS-TWELVE-EDGE

存在绝对 N。恰有两列的 Schubert 板任意高度 1≤H≤K<n、共享非负列集权及合法追加行，在 n≥N 时无 nθ≤12 的相邻公共实根，其中 θ=arccos|x|、x=(1+t)/(1−t)。

按最短标记的一阶尺度归一，使用 Bessel 核的有理 Bernstein 半平面证书和统一 Jacobi 差分转移。

[原文](../phase-eleven/first-edge-separation/schubert/first-edge-separation.md)

### ML-GAMMA-ORDERED-ALL-ROWS-DEGREE-THIRTEEN

任意整数阈值 j≥2 的有序集合划分行，次数 d=⌊n/j⌋≤13 时只有简单负根。一个包含 κ=1 的正形状开区间同时适用于这些 Gamma 行。

11 至 13 次各用两个有理参数盒给出交替符号，最外两根由中心化系数界分离。有限补集用整数递推和 Sturm 序列；Gamma 区间用全形状比例定理和有限行连续性。

[原文](../phase-eleven/first-edge-separation/ordered/full-next-strips.md)

### ML-CAYLEY-CODIMENSION-TWO-NORM-POLAR-EXCEPTIONS

特征大于 d+1、d≥6 的次数 d 线性范数若秩 r=d−2 且任意 r 个共轭形式独立，则极化新增奇点方向位于基域上次数至多 r·2^(r−1) 的超曲面。每个射影方向的新增几何奇点数也至多 r·2^(r−1)，基域方向落于该曲面当且仅当存在新增几何奇点。

两条共轭坐标关系给出双次数 (2,1) 的两个方程。方向映射有限，通过射影交数同时控制像次数和纤维长度。

[原文](../phase-eleven/first-edge-separation/cayley/codimension-two-norms.md)

### ML-CAYLEY-RANK-FOUR-SEXTIC-DIFFERENCE-IRREDUCIBILITY

q≥16384 且特征大于 7 时，次数至多七的染色若有满足所述独立性的四维六次线性范数真步，则所有非零投影真步的六次差分在基域上不可约。离开例外曲面和原步投影直线的真步差分只可能是几何二次或三次因子的扩张范数，最高项几何无重、秩至少四且不完全线性分裂。

四维极化的奇点有限且均为二重点，约束任何竞争的线性排列。混合偏导排除可约差分，曲面之外使用范数超平面恢复。

[原文](../phase-eleven/first-edge-separation/cayley/codimension-two-norms.md)


## [双列相邻行交错](../phase-eleven/two-column-interlacing/README.md)

### ML-SCHUBERT-TWO-COLUMN-ALL-HEIGHTS-EVENTUAL-ADJACENT

存在绝对 N。秩 n≥N 的双列 Schubert 板任意两列高度、任意合法末行扩张及任意共享非负非空列集权，两相邻 Z 多项式具有简单负根且严格交错，行差除以 t 严格交错于小行。

将任意高度的极限行值与差分分到共同严格半平面。近角用有理 Bernstein，20 到 192 用 Arb 验证反射分段点态界，外部用逆 Bessel 传递。最后作统一有限秩转移和权重连续变形。

[原文](../phase-eleven/two-column-interlacing/schubert/two-column-interlacing.md)

### ML-SCHUBERT-TWO-COLUMN-EXPLICIT-OUTER-ANGLE-192

任意双列高度、共享非负列集权及合法追加行，秩充分大时在 nθ≥192 不会出现相邻公共实根。

利用旋转逆转移和 Bessel 能量包络控制短切点，在反射半区用单卷积与三卷积加权积分界。自由振子输入只有固定小三角形。

[原文](../phase-eleven/two-column-interlacing/schubert/outer-angle-separation.md)

### ML-CAYLEY-RANK-FOUR-REGULAR-QUADRATIC-NORM-RIGIDITY

特征大于七。满足任意四个共轭形式独立的四维六次线性范数，其非零基域极化若在范数平面补集光滑，则具有同一极化的三次扩张二次范数的三个最高二次因子必为三对对置范数平面乘积，最高 sextic 与原范数成比例。大域七次染色中，例外曲面外非共线的相应真步只可能来自二次扩张的绝对不可约三次范数。

混合极化把三二次式的共同零点限制成八个横截三重结点。Cayley–Bacharach 和 Frobenius 轨道强制对置配对，再在一条对置线上用二次有理映射与偏导等式排除非配对因子。

[原文](../phase-eleven/two-column-interlacing/cayley/three-quadratic-factors.md)

### ML-RUNNER-RATIONAL-PHASE-BOX-RADIUS-SPACING

固定整数速度和有理相位盒。设 P 为相位中心和半宽的公分母，V 为速度最小公倍数，Bmax=2∑V/v_i。最小覆盖半径可写成分母 P B 的分数，其中 1≤B≤Bmax。严格小于既约 h/q 当且仅当可闭覆盖至 h/q−1/(q P Bmax)。

固定覆盖链后对平移变量取差分约束。每个简单回路在任一速度上累计至多两次倒速度，取回路斜率给出每条链的临界半径。

[原文](../phase-eleven/two-column-interlacing/runner/critical-radius-spacing.md)

### ML-RUNNER-58-60-RETAIN-EXTRA-MULTIPLE-FIXED-EXCLUSION

58 或 60 人的截断仿射偶速母构型中保留额外速度 2(n+1)，其相位取 0 或 ±1/[2(n+1)]，任删四条普通偶速并补任意两条互异奇速和实相位，都不能得到严格覆盖。

半圈折叠的缺口要求两条奇速都覆盖残余并有匹配的奇偶向量。完整母集已排除，两尺寸各三个额外相位的删速后代都继承排除。

[原文](../phase-eleven/two-column-interlacing/runner/critical-radius-spacing.md)


## [近满高三列与保矩细分](../phase-eleven/three-columns-and-moment-mesh/README.md)

### ML-SCHUBERT-THREE-NEAR-FULL-EVENTUAL-ADJACENT

存在绝对常数 η>0 和 N。若 n≥N 且最多三列均高于 (1−η)n，则任意合法追加末行在两行共享任意有限非负列集权下给出严格相邻行交错与简单负根，行差除以 t 严格交错于原行。

近满高组极限化为 Bessel 有限差分。前角用 Bessel 方程及正积分，中间六段用有理 Bernstein，外角用二元确定式的正系数。共享权重连续变形与有限秩定位给出严格交错。

[原文](../phase-eleven/three-columns-and-moment-mesh/schubert/three-near-full-rows.md)

### ML-CAYLEY-SEXTIC-CUBIC-PAIR-CONTACT-OBSTRUCTION

特征大于七的秩四六次范数，对任一非零投影 s 构造次数 1440 的齐次方向式 R。若极化 G=∂t C 满足 G(s)≠0 且 G=∂s D，D 为两几何三次式的积，则 R(t)=0。在除有限多个以外的特征中，对范数的非空 Zariski 开集 R 非零。

沿 s 积分并消去五次项。三次因子对迫使四次式存在平方限制线，并在五次式的零点出现切触。三元结式给出必要条件，612×406 的精确乘法矩阵给非零特化。

[原文](../phase-eleven/three-columns-and-moment-mesh/cayley/cubic-pair-obstruction.md)

### ML-CAYLEY-DEGREE-SEVEN-GENERIC-RANK-FOUR-EXCEPTIONAL-DIRECTIONS

q≥16384、特征大于七且有满足独立性与 R 非零条件的秩四仿射线性六次范数真步时，次数至多七的 Cayley 染色的所有非零商真步方向均落在次数至多 1472 的超曲面上，至多有 1472q²+q+1 个射影方向。

合并度 32 极化例外集及度 1440 三次因子排除式。剩余分支按已有范数重构处理。射影零点界通过仿射限制和点面关联计数得到。

[原文](../phase-eleven/three-columns-and-moment-mesh/cayley/cubic-pair-obstruction.md)

### ML-RUNNER-58-60-THREE-ODD-FREE-EXTRA-MULTIPLE

58 或 60 人截断仿射构型中，固定原有偶速相位，任删两条原有偶速，补任意相位的速度 2(n+1) 与任意三条互异奇速，不能得到小于 1/(n+1) 的覆盖半径。

折叠余集需要双覆盖，给前两条奇速速度界。有理内缩点给第三条解析上界，再枚举严格相位胞端点掩码。额外偶速以覆盖整圈的连续有理相位盒松弛。

[原文](../phase-eleven/three-columns-and-moment-mesh/runner/three-odd-all-extra-phases.md)

### ML-OVERLAP-SHARP-MOMENT-MESH-ALL-PLATEAU-AVERAGES

逐格保留 0 至 d 阶矩，d≥1。活跃整数点及各活跃平台平均能同时严格下降当且仅当每一活跃整数差有自由格对。最小等分数无平台时为 d+2，有平台时为 d+3。

较小网格的可用波形空间至多一维，反对称配对消失。两条错位有限差分波形给非零配对，指数空间系数统一所有相邻活动差的正降幅。

[原文](../phase-eleven/three-columns-and-moment-mesh/overlap/sharp-moment-mesh.md)

### ML-WT-GREEN-SLIT-SHARP-GAIN-LOSS-RATIO

固定半平面、源区间与目标点时，单切口 Green 构造的增益 g 与源区最大势 M 的最优比是对应不完全与完全第一类椭圆积分之比。

显式反平方根电荷给区间上的常数势，最大值原理给比值上界，截断电荷使有界密度的比值趋于上界。

[原文](../phase-eleven/three-columns-and-moment-mesh/wt/sharp-green-envelope.md)

### ML-WT-ONE-SLIT-GREEN-RADIUS-1957

一切满足单切口 Green 与统一 Gaussian 充分判据的参数，半径比均严格大于 1957/1000。

用锐利 Green 势上界并放宽源端物理预算、实际分支高度、Gaussian 比较。对两个剩余参数用向外取整的椭圆积分级数证书排除。

[原文](../phase-eleven/three-columns-and-moment-mesh/wt/sharp-green-envelope.md)


## [固定列数交错与八次范数](../phase-eleven/fixed-columns-and-octic-colouring/README.md)

### ML-SCHUBERT-FIXED-D-NEAR-FULL-EVENTUAL-ADJACENT

对每一固定列数上界 D 存在 η_D>0 和 N_D。秩 n≥N_D、每列高度介于 (1−η_D)n 与 n−1 的至多 D 列 Schubert 板，在任意共享有限非负选列权重及合法末行扩张下，两相邻行各有简单负根并严格交错，行差除以 t 严格交错于原行。

近满高角域的所有选列数共享 Bessel 分离方向。引用已证定位与近满高极限，再沿权重射线排除首次公共根。

[原文](../phase-eleven/fixed-columns-and-octic-colouring/schubert/arbitrary-fixed-near-full.md)

### ML-SCHUBERT-BESSEL-ALL-COUNT-ADJACENT-SEPARATOR

对所有 k≥1 和 T>0，令 g=2J_1(T)/T、F_k=−(T²/4)∫_0^1 s^k(1−s)g(T√s) ds、Y_k=kF_k+T F'_k，则 T g' F_k−gY_k>0。

径向 Dirichlet 展开给 F_k/g 正谱系数和极点间严格递减。乘 T^k 后的二阶非齐次方程，其比较系数严格递增，阻止局部极小接局部极大并排除驻点。

[原文](../phase-eleven/fixed-columns-and-octic-colouring/schubert/arbitrary-fixed-near-full.md)

### ML-SCHUBERT-BESSEL-TILTED-MIXTURE-EXACT-POSITIVE-ZEROS

有限非负组合 c_0 g(T)+∑_{k≥1} c_k T^k F_k(T) 在有至少一项正的非空组选列权时，在 g 的任意相邻正零之间恰有一个简单正零，不在这些极点上取零。首极点之前有且仅有一个简单正零当且仅当 c_0>0。

统一严格导数符号、各极点两侧发散以及原点极限。

[原文](../phase-eleven/fixed-columns-and-octic-colouring/schubert/arbitrary-fixed-near-full.md)

### ML-CAYLEY-SHARP-QUADRIC-TRIPLE-SECTION-INCIDENCE

当 d≥8 时，在 d 个坐标的和零超平面上，无坐标线性因子的二次式所含三重坐标截面至多 4d−12 个。不可约秩四二次式 z_0z_1+z_2z_3 达到等号。

去除对角项将包含关系等价为底图的三顶点覆盖。不为星图必须含两条不交边或三角形。分别计数并给不交边等号见证。

[原文](../phase-eleven/fixed-columns-and-octic-colouring/cayley/even-quadratic-rigidity.md)

### ML-CAYLEY-MAXIMAL-RANK-EVEN-NORM-QUADRATIC-PRODUCT-RIGIDITY

偶次数 d=2m≥8、秩 d−1 的线性范数极化，若也为 m 个齐次二次式乘积的方向导数，且原范数各线性因子在极化方向非零，则该乘积正比于原范数，两投影方向共线。

任三竞争二次式的共同零集必须是八个不重复的三重坐标截面。故每个二次式包含至少 8C(m−1,2) 个截面，高于无坐标因子上界，迫使分裂。再由三重截面恢复全部线性因子。

[原文](../phase-eleven/fixed-columns-and-octic-colouring/cayley/even-quadratic-rigidity.md)

### ML-CAYLEY-GENERIC-RANK-SEVEN-OCTIC-EXCEPTIONAL-DIRECTIONS

在特征大于十一、q≥65536 的有限域上，次数至多九的染色若含秩七八次仿射线性范数真步，则其他真步的非零商方向全落在显式次数 3840 的齐次式的零集中。该式在范数映射的非空开集上非零，且各所述有限域中可实现。

二次因子由一般偶次数刚性定理处理。四次因子对迫使一个五次曲面带可约超平面切片。判别式去除中心化带来的幂因子，给出次数 3840。解析特化与模 101 满秩证书核实非零。

[原文](../phase-eleven/fixed-columns-and-octic-colouring/cayley/octic-norm-directions.md)

### ML-RUNNER-58-60-INDEPENDENT-EVEN-REPHASE-THREE-ODD

58 或 60 人截断仿射构型中，任删两条原有偶速并将其余原有偶相位独立变动至多阈值的 1/32，再加任意相位的速度 2(n+1) 与任意三条互异奇速，无法实现严格覆盖。

扩大偶速相位盒并穷尽整圈，折叠后对所有可能的奇速及相位区域用完备速度界筛选；恢复同轨共享约束后四组速度在严格临界半径处均被两种求解器排除。

[原文](../phase-eleven/fixed-columns-and-octic-colouring/runner/independent-even-retiming.md)


## [中央交错与锐利三重关联界](../phase-eleven/central-interlacing-and-incidence/README.md)

### ML-SCHUBERT-ARBITRARY-MASK-CENTRAL-ADJACENT

任意列数、列高及共享有限非负放置权重的相邻 Schubert 行，在秩充分大时，于 t<0 且 |(1+t)/(1−t)|≤1/1200 的固定区间严格交错，行差除以 t 也严格交错于较小行。

首次回返总幅度的统一扇区、两端点振荡式和局部 Rouché 零点计数。

[原文](../phase-eleven/central-interlacing-and-incidence/schubert/arbitrary-mask-central-interlacing.md)

### ML-CAYLEY-SHARP-TRIPLE-INCIDENCE-DEGREE

e≥2、d≥2e+1 时，和零超平面上无坐标因子的 e 次方程最多包含 e²(d−e−1) 个三重坐标截面。不可约方程可取到等号。

消元后计数三元横截集。分别处理有多仿射代表与每个代表均出现低支撑单项式的情形，最后由两组不交的坐标乘积之和取等。

[原文](../phase-eleven/central-interlacing-and-incidence/cayley/three-or-more-factors.md)

### ML-CAYLEY-MAXRANK-AT-LEAST-THREE-POLAR-RIGIDITY

特征大于 d+1 且 d≥6 时，秩 d−1 的线性范数与任何具有至少四个几何因子或三个等次几何因子的 d 次同次式若有相同的非零极化，则两者成比例。

三重因子交构成横截完全交，四个以上因子的情况用锐利截面计数。三个等次因子的情况提升到坐标单项式理想，再比较分块极化。

[原文](../phase-eleven/central-interlacing-and-incidence/cayley/three-or-more-factors.md)

### ML-CAYLEY-MAXRANK-REDUCTION-TO-TWO-FACTORS

在点数界成立的大有限域，秩 d−1 的线性范数步存在时，非共线竞争真步只可能给出二次扩张共轭的两个 d/2 次因子且最高次部分绝对不可约。奇数 d 的真步投影全在同一直线上。

用有限域点数界排除绝对不可约的无零点仿射因子，再按 Frobenius 轨道和极化因子刚性归约。

[原文](../phase-eleven/central-interlacing-and-incidence/cayley/three-or-more-factors.md)

### ML-CAYLEY-CODIM-TWO-THREE-EQUAL-FACTOR-RIGIDITY

若 d=3e≥12，秩 d−2 线性范数的任意 d−2 个共轭线性式独立，则三个 e 次几何因子的竞争同次式与其共有非零极化时，两式必须成比例。

三重截面正维奇异分支、两条线性关系的坐标理想提升、分块双次数比较。

[原文](../phase-eleven/central-interlacing-and-incidence/cayley/codimension-two-triples.md)

### ML-CAYLEY-EVEN-PAIR-FORMAL-ROOT-OBSTRUCTION

偶数 d=2e≥8 的极大秩线性范数有统一的二因子方向方程。令 r=2⌊(e+1)/2⌋+1，其次数为 (e+1)(r+1)e^(r−1)/2+1_{e奇}。

形式平方根在 e+1 次处的系数组成齐次判据，竞争两因子强迫出现奇异点。由判别式剔除居中带来的公共因子。

[原文](../phase-eleven/central-interlacing-and-incidence/cayley/decic-directions.md)

### ML-CAYLEY-DECIC-375001-DIRECTION-HYPERSURFACE

特征大于十一时，秩九的十次范数在非空开集上给出次数 375001 的非零真步方向约束。相应有限域点数条件下的真步非零投影全部落在该超曲面。

无重因子的两因子归约、形式平方根判别式和九坐标迹零对称六次式。18 种重数分配的有理非零证书排除特征大于十一的全部例外。

[原文](../phase-eleven/central-interlacing-and-incidence/cayley/decic-directions.md)

### ML-RUNNER-MA-64-66-INDEPENDENT-RATIONAL-REPLAY

独立有理核验得到 Ma 的 64 人覆盖半径 10213/670000，66 人覆盖半径 10131/680000，两者在记录的时刻取到且均严格低于移位孤独跑者阈值。

来自 Zenodo 的原始 JSON，独立的闭区间覆盖与有理时刻逐轨距离核对。

[原文](../phase-eleven/central-interlacing-and-incidence/runner/ma-seed-extensions.md)

### ML-RUNNER-MA-FROZEN-CORE-ADDITIONS

Ma 的 64 或 66 人构型保持所有旧轨迹时，任加一条正整数互异速度的轨迹都不能严格覆盖下一规模。从 66 人删任两轨再加一轨也不能严格覆盖 65 人。

残余闭弧给出有限速度上界，再有理相位圆弧求交，含孤立接点。

[原文](../phase-eleven/central-interlacing-and-incidence/runner/ma-seed-extensions.md)

### ML-RUNNER-MA-INDEPENDENT-PHASE-BOXES

Ma 相位的 58、65、67 人指定速度组在幸存轨迹独立调相 1/200 圈、尾轨任意实相位下，均不能达到严格阈值。

临界半径间距、整数偏移、点覆盖和弧延伸的必要条件，14 个精确公式由 Z3 和 cvc5 双复算。

[原文](../phase-eleven/central-interlacing-and-incidence/runner/ma-seed-extensions.md)


## [Gamma 连续形状相图](../phase-eleven/gamma-phase-diagram/README.md)

### ML-GAMMA-BOUNDED-SADDLE-VARIANCE-REAL-ROOTS

若 Gamma 行的初始鞍点标准差 S₀ 与截断 j 之比沿 n→∞ 有界，则最终全行有 d 个简单负根。特别包括 j≥c₁√(n log(2n))、κ≥c₂(n/j)² 的临界量级。

共用鞍点的负二项与 Poisson 混合局部极限、内部 theta 交错符号、小指标变形指数边缘的统一拼接。

[原文](../phase-eleven/gamma-phase-diagram/ordered/bounded-variance-gamma.md)

### ML-GAMMA-BOUNDED-VARIANCE-THETA-DEFORMED-EDGE

在局部正方差极限 s 下，内部归一化行收敛到双边 theta 级数，邻分隔点比趋于 e^(1/s²)，其间根的模除以前一分隔点趋于 e^(1/(2s²))。起始指标给出变形指数极限。

同一共用鞍点的固定指数概率比、相邻系数比的全局下界、Jacobi 乘积与局部 Rouché。

[原文](../phase-eleven/gamma-phase-diagram/ordered/bounded-variance-gamma.md)

### ML-GAMMA-LOG-SQRT-CUTOFF-LAMBERT-POTENTIAL

先取行数极限，再让 j→∞、ρ=log(1+κ)∼c√j 且 j/ρ 具有极限相位。适当缩放的零点测度弱收敛到按所有整数分支取最小径向 Lambert 偏移的势。

分母根局部 Lambert 展开、候选根的有界条带定位、局部一致势收敛及总质量计算。

[原文](../phase-eleven/gamma-phase-diagram/ordered/log-shape-phase-diagram.md)

### ML-GAMMA-LOG-SQRT-CUTOFF-REAL-PHASE-THRESHOLD

临界缩放极限测度全实当且仅当 2π²/c²≥1−cos ν，其中 ν−sin ν 等于极限相位到整圈的最短弧距。

Lambert 逆在每个径向上的精确比较，最大值出现在单位半径；严格抢占用调和唯一延拓推出非实质量为正。

[原文](../phase-eleven/gamma-phase-diagram/ordered/log-shape-phase-diagram.md)

### ML-GAMMA-LOG-SQRT-CUTOFF-ANTIPHASE-MASS

极限相位为 π 且 c>π 时，极限测度非实质量为 v/π，v∈(0,π) 由 v cot(v/2)=2π²/c² 唯一确定。

仅比较主分支和相位反向分支，实轴尾部的 Lambert 参数密度直接给质量。

[原文](../phase-eleven/gamma-phase-diagram/ordered/log-shape-phase-diagram.md)

### ML-GAMMA-CUTOFF-SIX-EXPLICIT-FOLD-PREEMPTION

截断 j=6、κ=e⁶−1 及其某开邻域具有正的极限非实质量，因而在该点充分大行有正比例非实根。

Arb 有理折点夹逼及竞争根的定向 Rouché 证书；有限形状折点抢占与势的调和延拓。

[原文](../phase-eleven/gamma-phase-diagram/ordered/log-shape-phase-diagram.md)

### ML-RUNNER-FREE-ROSTER-CATALOGUE-CELL-EXCLUSIONS

在半径 1/(n+1)−10⁻⁹，65 和 94 人的指定有限目录不能选出严格覆盖的速度和相位组合。58 人目录超时。

有理开单元完全覆盖等价、相邻支撑子集剪枝、自由速度选择的有限集合覆盖和 Z3 不可行回执。

[原文](../phase-eleven/gamma-phase-diagram/runner/free-roster-catalogues.md)

### ML-RUNNER-FREE-ROSTER-SCOUT-THRESHOLD-PHASE-BOXES

58、65、94 人目录产生的 12 组近覆盖候选速度与相位，在每条轨迹独立调相最多 1/175 圈后仍不能严格越过阈值。

对每个固定速度集使用临界半径间距与整数差分几何约束，Z3 回执。

[原文](../phase-eleven/gamma-phase-diagram/runner/free-roster-catalogues.md)


## [WT 正概率平滑与连续跑者目录](../phase-eleven/wt-positive-smoothing/README.md)

### ML-WT-GREEN-LAG-DEPENDENT-CUT-ERROR

Green 定宽脉冲修复可在所有 x≥H>u₁ 取得卷积上界 O(exp[-a(ρx+Q(x)−ε)])。Q(x) 是 g₀−b(s−x)₊、ρe、ρ(1+u₀)、bx−J_b 的最小值，J_b 计入每个源位置的外倾成本。

有界解析插值的增长包络、遗留尾部的直接界和逐节点的高位 Laplace 成本。

[原文](../phase-eleven/wt-positive-smoothing/wt/positive-smoothing-and-lag-bounds.md)

### ML-WT-POSITIVE-DISCRETE-GAUSSIAN-SLIT-SADDLE

对高斯与有限组正三点分布的卷积核，若两条切口和矩形侧边的指数严格小于截点正鞍点，W*K_a 在整个内区有统一正下界，其外区至多有截点鞍点阶的负部。

正概率核的实倾累积量和 Fourier 模界，固定切口的指数差随物理位置单调，余项用统一高斯鞍点或固定矩形控制。

[原文](../phase-eleven/wt-positive-smoothing/wt/positive-smoothing-and-lag-bounds.md)

### ML-WT-RADIUS-1P9545-SHARP-CUTOFF-ORDER

对每个充分大的 R，单个实偶窗可在支撑半径 R、单位质量、能量 4/3、平方非负的约束下，使 L¹ 自相关误差达到 R⁻³ᐟ² exp(−ρR/B) 阶，外部一阶矩和该窗的最优完整表格代价达到 R⁻¹ᐟ² exp(−ρR/B) 阶，其中 B=3909/2000。

逐滞后 Green 切口上界、正离散概率肩部、支撑边端的凸性比较、精确归一化及两覆盖的代价定理。48 段有理密度的所有不等式经 Arb 有向舍入验证。

[原文](../phase-eleven/wt-positive-smoothing/wt/positive-smoothing-and-lag-bounds.md)

### ML-RUNNER-65-FREE-ROSTER-CONTINUOUS-BOX-CATALOGUE

在已归档的 75 种整数速度和 124 个有理相位盒目录内，每种速度最多选一相位且至多选 65 种速度，无法在半径严格小于 1/66 时覆盖整圆。

最优半径的有理间隔和整数差分逻辑，有限的必要点与后继约束经 Z3、cvc5 独立求得不可行。

[原文](../phase-eleven/wt-positive-smoothing/runner/free-roster-continuous-boxes.md)

## [Jacobi 混合和的首列归一化](../phase-eleven/jacobi-first-cut-normalization/README.md)

### ML-SCHUBERT-TWO-CUT-DIVIDED-DIFFERENCE-TRANSFER

正 Jacobi 节点角 h≤1/10、同编号 Bessel 根 c 在 [13,26] 时，空掩码真混合和除以 X(X+h) 与两阶 Bessel 差商之差小于 20h⁴，非空原掩码除以 X−ah 后与一阶差商之差小于 20h⁴。

离散 Fourier 和在首列原点与反向一步的精确消失，拉格朗日差商公式，首列方向的一阶和二阶导数误差。

[原文](../phase-eleven/jacobi-first-cut-normalization/schubert/normalized-node-transfer.md)

### ML-SCHUBERT-FIFTH-SIXTH-JACOBI-NODES-ALL-RANKS

对每个第五或第六正 Jacobi 节点存在的秩 n 以及所有 3≤H≤K<n，带任意数量短列及有限非负列权的 Schubert 双长列板在该节点的每个有效混合组都有严格外向符号。

首列差商归一化、三变量有向 Bernstein 证书、低秩整数 Jacobi 区间和既有小角及有界高度定理。

[原文](../phase-eleven/jacobi-first-cut-normalization/schubert/normalized-node-transfer.md) · [v1 发行](https://doi.org/10.5281/zenodo.25059051)

## [Jacobi 混合和的首列均值误差界](../phase-eleven/jacobi-first-cut-mean/README.md)

### ML-SCHUBERT-TWO-CUT-MEAN-POSITION-DEBIT

在 c≥13、h≤1/10 的实际 Jacobi 节点，归一化双切和的真值与 Bessel 差商之差，空掩码小于 h⁴[.72(Y−X/3+h/3)+.60]，原始短列掩码小于 h⁴[.72(Y−X/2−ah/2)+.25]。

对一阶与二阶首列差商的导数误差分别使用线段均值和单纯形积分，将坐标均值保留在误差额度。

[原文](../phase-eleven/jacobi-first-cut-mean/schubert/first-cut-mean.md)

### ML-SCHUBERT-SEVENTH-EIGHTH-JACOBI-NODES-ALL-RANKS

对每个第七或第八正 Jacobi 节点存在的秩 n、所有 3≤H≤K<n 及任意有限非负列权，1^p,2^q,H,K 的各有效混合组在该节点均有严格外向符号。

保留首列均值的归一化迁移，八个定向 Bernstein 核验，低秩真节点及有界高度证书。

[原文](../phase-eleven/jacobi-first-cut-mean/schubert/first-cut-mean.md) · [v1 发行](https://doi.org/10.5281/zenodo.25059051)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ODD-COVER-HEIGHT-DISTORTION

两两不同的奇模数族具有显式未覆盖密度下界 (1−L)/∏cᵢ，其中 L 为按各素数的真实有限指数截断后独立比较变量的凸损失之和。

在 CRT 各坐标递归限制条件密度，对有限指数阶梯使用凸函数的共单调比较。

[原文](../phase-eleven/erdos-selfridge/README.md)

### ML-ODD-COVER-LCM-168131152814625

任意有限的两两不同奇模数大于 1 的同余类族，在其最小公倍数小于 168131152814625 时至少留出 1/23300 的未覆盖密度。

将 CRT 体积单调压到最小奇素数的极大指数向量，逐一用整数概率状态验证 7066 个向量。

[原文](../phase-eleven/erdos-selfridge/README.md)


## [六色单位距离图的七边形模提升](../phase-eleven/unit-distance/README.md)

### ML-UNIT-DISTANCE-HEPTAGON-20M-OVER-7-TRANSFER

对任意整数 m≥10，反射七边形模商 Q_m 中顶点数 N<20m/7−1、最小度至少五的任意连通子图均可保留原单位边标签单射提升至平面。

在最短非零绕行上用 126 个单位方向的精确迹差与受保护边及孤立偏步的外点计数排除该规模内的绕行。

[原文](../phase-eleven/unit-distance/winding-transfer.md)


## [Vizing 与独立点复制](../phase-eleven/vizing/README.md)

### ML-VIZING-INDEPENDENT-CLONES-EXACT-RECTANGLE

笛卡尔积两侧任意非空、由非孤立顶点组成的独立点集作异质假孪生复制时，支配复制点直积的最少点数等于原因子上的定向加权覆盖值 Λ(ℓ,m)，全直积的支配数介于 Λ 与 Λ+|P||Q| 之间。

随机选择各复制类代表并在较低代价的一侧修补漏格，精确将异常点的成本按最大类大小折扣。

[原文](../phase-eleven/vizing/clone-product.md)

### ML-VIZING-COMMON-TWIN-CLONES-AFFINE-DOMINATION

两个因子各指定由非孤立顶点组成的非空独立点集作 L 重假孪生复制时，L≥(2|P||Q|+max(|P|,|Q|))(λ+1)+|P||Q|+1 后，全直积支配数恰为 Lλ+d，其中 λ 是单位复制权覆盖值，d 为不随 L 变化的整数且 0≤d≤|P||Q|。

最优支配中的复制点对数目有界。选可删除且不含独占见证的行列代表，通过增减代表的两个构造证明相邻整数复制数的精确差分。

[原文](../phase-eleven/vizing/clone-product.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-ADJACENT-CROSS-TWO-REDUCTION

等权 Jacobi–Stirling 下降多项式的跨两列比较 D₍₃ᵣ₋ⱼ₋₂₎Aᵣ,ⱼ₊₂ ≺ Aᵣ,ⱼ 若在第 R 行前始终成立，则到第 R 行都有简单负根及严格相邻列交错。

插入算子递推与分式展开的保持交错性质，逐项比较后一行的两组括号。

[原文](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-EQUAL-WEIGHT-ROWS-THROUGH-25

在 1≤k≤25、0≤i≤k 上，等权 Jacobi–Stirling 下降多项式 Aₖ,ᵢ 所有根均简单为负，同一行相邻 i 的两多项式严格交错。

整数负余式独立证出 325 个相邻列比较和 300 个跨两列比较。

[原文](../phase-eleven/gessel-lin-zeng/README.md) · [v2 发行](https://doi.org/10.5281/zenodo.25117280)

### ML-GLZ-FIVE-DELETION-EXACT-WEIGHT-PHASES

五删族的任意非负加权实根性首次在 k=16 失效。在首尾两删法的 f+wg 中，四个临界权重依次落于 (241,242)、(272,273)、(463,464)、(632,633)，相邻成对的两个开区间恰有一对非实共轭根，各端点恰有一个实二重根。

精确验证极端删法的共同交错，用导数组合的 Sturm–Tarski 证书隔离四个权重及对应根数。

[原文](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-FOUR-DELETION-TERM-BLOCKS-MA-WANG-ROUTE

Ma–Wang 的四删等权充分比较在 k=10 成立，把左端等权和替换为最早四删法的单项后，严格交错在 k=10 失效。

对等权和及单项分别构造精确整数负余式序列，单项在次数 11 处首项符号反转。

[原文](../phase-eleven/gessel-lin-zeng/README.md)


## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-DISTANCE-HEPTAGON-26M-OVER-9-TRANSFER

对 m≥10，反射七边形模商中顶点数 N<(26m−10)/9、最小度至少五的任意连通子图均可保留原单位边标签单射提升至平面。

追加较长偏步的外点邻域计数，把其与迹代价及第一层计数作正线性组合。迹八位移用精确线性泛函。

[原文](../phase-eleven/unit-distance/second-layer-transfer.md)

### ML-UNIT-DISTANCE-HEPTAGON-STRICT-VECTOR-19-OVER-5

反射七边形模单位距离图有显式严格向量 19/5 染色，6∣m 时同一构造下降到 Q_m，任一相应有限子图 F 都有 ϑ(补图 F)≤19/5。

对一个显式的模六角色在二面体群下平均，两个步方向轨道的平均余弦同为 −5/14。

[原文](../phase-eleven/unit-distance/strict-vector-colouring.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-FOUR-DELETION-EQUAL-WEIGHT-THROUGH-47

对每个 5≤k≤47，Ma–Wang 四删充分比较 D₍₃ₖ₋₇₎Aₖ₋₁,₄≺Aₖ₋₂,₀ 成立，故等权四删多项式有 2k−5 个简单负根。

在 Kanako 对每一行验证整数负余式序列，再用已知三删交错和插入算子。

[原文](../phase-eleven/gessel-lin-zeng/four-deletions.md)

### ML-GLZ-FOUR-DELETION-FIRST-WEIGHTED-FAILURE-31

四删族任意非零非负加权的实根性第一次在 k=31 失效。该行的首尾删法在有理切点 −1473/64 左侧分别有 4、6 个根，因而某个正权重组合出现非实根。

精确验证此前各行的极端交错，结合根序单调性和两个端点的 Sturm 根计数，用任意实根变形的根数连续性推出矛盾。

[原文](../phase-eleven/gessel-lin-zeng/four-deletions.md)

### ML-GLZ-FOUR-DELETION-WEIGHTS-900-1400

在 k=31 的首尾四删多项式 f,g 中，f+900g 与 f+1400g 各有 55 个简单负根和一对简单共轭非实根。

每个组合的次数为 57，整数 Sturm 变号数为 (56,1)，且余式序列终于非零常数。

[原文](../phase-eleven/gessel-lin-zeng/four-deletion-explicit-weights.md)


## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-DISTANCE-HEPTAGON-FIBRE-DENSITY-21-OVER-4

反射七边形模中任一有限非五染单位距离图在每个三角纤维方向的交互图均含平均度至少 21/4、最小度至少五的子图。m≥10 且 5∣m 的标量商亦然。

逐向整数验证平衡三角的几何，再由对应染色的块刻画及 1/8 放电计算。每个度恰为五的连通分量对总度下界多贡献 3/8。

[原文](../phase-eleven/unit-distance/fibre-density.md)


## [Vizing 与独立点复制](../phase-eleven/vizing/README.md)

### ML-VIZING-CLONE-MULTIPLICITY-FINITE-AFFINE-FORMULA

从任意两个固定因子复制由非孤立点组成的独立点集，把各复制数截在 M+1，M=|P||Q|+max(|P|,|Q|)，保留图上的有限模板就能精确给出全直积支配数。固定小复制数后，其余参数上的公式是有限个非降仿射函数的最小值。

用加权矩形下界将大复制类中参与已选复制点对的点数压在 |P||Q|，再保留混合支配见证并重复最便宜的普通复制点。

[原文](../phase-eleven/vizing/clone-multiplicity-regions.md)

### ML-VIZING-CLONE-RECTANGLE-SHARP-CORE-GAP

对每对正核心大小 p,q，加权复制矩形值与全笛卡尔积支配数的上界差 pq 可取等，且同一对基础因子的全部异质正整数复制数都取等。

两个星图的乘积支配数等于 1 加较小的叶子数。取两组不交星图并使用支配数与矩形值的可加性。

[原文](../phase-eleven/vizing/clone-multiplicity-regions.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-TWO-OUTER-ADJACENT-STRIPS-ALL-ORDERS

对所有 k≥2，等权 Jacobi–Stirling 下降多项式满足 Aₖ,₂≺Aₖ,₁ 和 Aₖ,ₖ₋₁≺Aₖ,ₖ₋₂，两处均为严格交错。

用跨两列的等权递推，把两端的比较归到 Ma–Wang 已证的插入中间式和二保留式。

[原文](../phase-eleven/gessel-lin-zeng/adjacent-deletion-strips.md) · [v2 发行](https://doi.org/10.5281/zenodo.25117280)

### ML-GLZ-ALTERNATING-DELETION-POSITION-INTERLACING

固定删除集 T=(t₁,…,tᵢ₊₁) 与 S=(s₁,…,sᵢ) 若满足 tⱼ≤sⱼ≤tⱼ₊₁，则 Aₖ,T≺Aₖ,S。若两组删法族逐交叉对满足同一条件，两组各自的非零非负加权和仍严格交错。

先证明包含式删法严格交错，再用固定删除位置的逐根单调性把 S 放入 T 的两组端点之间。

[原文](../phase-eleven/gessel-lin-zeng/adjacent-deletion-strips.md)

### ML-GLZ-DOUBLE-INSERTION-SHARP-COMPARISON-ENDPOINT

对每个 d≥1、L>d 和一对满足 f≺g、deg g=d 的简单负根多项式，0≤a≤1 时 Dₗ₊ₐDₗ f≺Dₗ₊₁Dₗ g。任意 a>1 都存在同次数的反例。

在右侧多项式根处对 a 作线性插值。为证锐利性，把原两组交错根移向负无穷并比较二次极限的右根。

[原文](../phase-eleven/gessel-lin-zeng/four-deletion-induction-obstruction.md)


## [Vizing 与独立点复制](../phase-eleven/vizing/README.md)

### ML-VIZING-COMMON-CLONE-ONSET-INDEPENDENT-OF-SLOPE

共同复制数 L≥2|P||Q|+max(|P|,|Q|)+1 时，全笛卡尔积支配数即等于 Lλ+d，d 为固定且介于 0 与 |P||Q| 的整数。

对有限模板逐一比较各仿射代价，斜率较大的模板从该阈值开始被最佳斜率 λ 的模板压住。

[原文](../phase-eleven/vizing/affine-onset.md)

### ML-VIZING-CLONING-REDUCTION-TO-TWO-COPIES

对固定因子及独立非孤立复制类型，全部复制数的 Vizing 不等式等价于每类型只取一份或两份时的有限核验。最小潜在反例的任一因子中，同一个非空开邻域至多出现两次。

用同类克隆收缩得到积图退缩。最优单因子支配通过把一份选中副本换成共有邻点来覆盖剩余副本，保证截断不改支配数。

[原文](../phase-eleven/vizing/affine-onset.md)

## [Schubert 第九个正 Jacobi 节点](../phase-eleven/jacobi-higher-positive-nodes/README.md)

### ML-SCHUBERT-TWO-CUT-MEAN-EXTENDED-C39-INTERPOLATION

双长列的归一化首切差商证书可在 13≤c<39 保持使用 1.1×10⁻⁶ 统一插值附加误差，仍用首列均值的四次角度额度。

提高 Bessel 多项式到 224 次并在扩大插值域上逐项界定终点、角度、首列和采样误差。

[原文](../phase-eleven/jacobi-higher-positive-nodes/schubert/enlarged-domain.md)

### ML-SCHUBERT-NINTH-JACOBI-NODE-ALL-RANKS

对每个第九正 Jacobi 节点存在的秩 n、所有 3≤H≤K<n 及任意有限非负列权，1^p,2^q,H,K 的各有效混合组在该节点均有严格外向符号。

四个定向 Bernstein 证书、整数 Jacobi 有限区间及有界高度定理。

[原文](../phase-eleven/jacobi-higher-positive-nodes/schubert/enlarged-domain.md) · [v1 发行](https://doi.org/10.5281/zenodo.25059051)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ODD-COVER-TERNARY-BRANCH-CONVEX-LOWER-BOUND

先把纯 3 幂的同余类取成不交，按真实三进首枝分别进行凸比较，可排除最小公倍数小于 226107412405875 的所有奇数互异覆盖；结合九素因子定理时，该下界提高至 473824157932125。

对每一深度的权重分枝做有限凸极值，逐树形和逐极大指数向量进行整数核验。

[原文](../phase-eleven/erdos-selfridge/three-adic-branches.md)

### ML-ODD-COVER-LCM-504393458443875

任何模数互异、全奇且大于 1 的有限覆盖系统的最小公倍数至少为 504393458443875。

把部分同余类的真实三进分枝固定在状态期望之外，复核 9094 个极大指数向量及四组例外树形。

[原文](../phase-eleven/erdos-selfridge/anchored-frontier.md)

### ML-ODD-COVER-BOUNDED-LCM-DIVISIBLE-99225

任意奇数互异覆盖的最小公倍数 Q 若满足 Q≤10¹⁵，则 99225∣Q。

按 3、5、7 的缺失和低指数情形分别压缩素数，在六组范围内核对受限极大向量的精确比较损失。

[原文](../phase-eleven/erdos-selfridge/bounded-divisibility.md) · [v1 发行](https://doi.org/10.5281/zenodo.25057272)

### ML-ODD-COVER-BOUNDED-LCM-DIVISIBLE-1488375

任意奇数互异覆盖的最小公倍数 Q 若满足 Q≤10¹⁵，则 1488375∣Q。

在已证的三素数指数约束之上继续排除 v₃=4 与 v₅=2，使用普通判据和四个例外轮廓的分枝比较。

[原文](../phase-eleven/erdos-selfridge/stronger-divisibility.md) · [v1 发行](https://doi.org/10.5281/zenodo.25057272)

### ML-ODD-COVER-ONLY-LCM-504393458443875-BELOW-1E15

如存在 Q≤10¹⁵ 的奇数互异覆盖，其最小公倍数必为唯一数值 504393458443875，素因子和指数分别为 (3,5,7,11,13,17,19,23,29) 和 (5,3,2,2,1,1,1,1,1)。

使用两道精确整除，再检查 1094 个极大向量、五组例外树形、唯一向量的严格前驱，以及末素数替换为 31 的最小非规范支持。

[原文](../phase-eleven/erdos-selfridge/single-candidate.md) · [v1 发行](https://doi.org/10.5281/zenodo.25057272)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-RETAINED-LETTERS-STIRLING-PRODUCT-FORMULA

保留 m 个带横线字母的 Jacobi–Stirling 对角系数为 m+1 项普通第二类 Stirling 对角乘积的显式交替和，任意 n≥0、0≤m≤k 成立。

在普通 Stirling 对角生成式的两个根上作对称乘积，按幂和的二项式递推抽取系数。

[原文](../phase-eleven/gessel-lin-zeng/stirling-product-transform.md)

### ML-GLZ-FIXED-RETAINED-LETTERS-SQUARE-ROOT-EDGE

固定 m≥1，k 充分大时，保留 m 字母的 Aₖ,ₖ₋ₘ 最靠近原点的 J+1 个根为简单负根，Eₖ₊ₘ₋₁ 的前 J 个负根逐隙严格夹入，其中 J=⌊√k/(100√(m+1))⌋。

用独立几何重数得到统一系数误差，Rouché 定理定位两组根，在 Eulerian 根处消去第一主项并精确定号。

[原文](../phase-eleven/gessel-lin-zeng/retained-boundary-interlacing.md)


## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-DISTANCE-535-SEED-FLEXIBLE-INTERFACE

由三个公开五色单位距离种子产生的 535 点诱导图恰需五色。每对非邻接点的同色与异色均可由五染实现，中心七辐点的全部四标签划分均可扩张为全图五染。

以 Phi₄₂ 上的整数运算重建 2756 条边，核对覆盖非边的 70 份证书和 715 份接口配色。

[原文](../phase-eleven/unit-distance/finite-seed-amalgams.md)

### ML-UNIT-DISTANCE-1693-POINT-EXACT-FIVE-COLOURING

由三个公开种子及三个平移旋转副本构成的明确坐标集有 1693 点、10182 条单位边，且恰需五色。

对五染 CNF 用已有邻近候选进行软相位初始化，得到五染模型后独立重建并逐边复核。下界由已证五色的 G449 子图给出。

[原文](../phase-eleven/unit-distance/finite-seed-amalgams.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ODD-COVER-LCM-ABOVE-1E15

每个模数两两不同、全奇且大于 1 的有限覆盖系统，其最小公倍数都严格大于 10¹⁵。

先以整数判据压到 Q≤10¹⁵ 的唯一规范值，再逐一核验 27 种三进树形。两棵最坏树在模 15 类所在首枝改变五进分布，并耦合两枝的五进比较变量。

[原文](../phase-eleven/erdos-selfridge/last-candidate.md) · [v1 发行](https://doi.org/10.5281/zenodo.25057272)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-RETAINED-LEFT-ROOT-SHARP-GAP

固定保留数 m≥0 与左根序号 j≥1，该等权 Jacobi–Stirling 多项式的第 j 个最左根为 −k/j+log k+1+γ−Hⱼ₋₁−(1+2m)/j+o(1)。m≥1 时，它与 Eₖ₊ₘ₋₁ 的对应根之差趋于 −(m+1)/j。

在第一类互反生成式展开阶乘和新增因子，用固定阶微分算子控制截断误差并展开 Gamma 比值，由 Rouché 和一阶零点扰动定出常数。

[原文](../phase-eleven/gessel-lin-zeng/retained-left-root-gap.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-HEPTAGON-NO-ADDITIVE-SIX-AT-M2

第二分母层 M₂ 的 210 个单位步不存在有限阿贝尔群阶六的可加真染色。

CRT 分解成模二与模三角色，以 29 个二元角色轨道为代表，精确枚举所有满足基步条件的三元补全。第一分母层的对照精确给出 8568 个阶六角色。

[原文](../phase-eleven/unit-distance/localized-additive-eight.md)

### ML-UNIT-HEPTAGON-LOCALIZATION-EXACT-ADDITIVE-EIGHT

局部化模 O[1/7] 作为平面单位距离图时，可加真染色的最小有限色群阶恰为八，由 F₂³ 实现。

排除阶五六七并用已证普通五色图排除阶至多四。模二下 δ³=ξ⁷，三条显式角色的联合值分离全部 63 个单位步余类。

[原文](../phase-eleven/unit-distance/localized-additive-eight.md) · [v1 发行](https://doi.org/10.5281/zenodo.25059067)

### ML-UNIT-HEPTAGON-1154-VERTEX-STRIP-TRANSFER

对 1336 点五色拼接沿单位方向 ξ⁵ 平移生成的实际平面条带，每层有 1154 点和 5170 条同层边，相邻层有 3398 条单位边，其他层间无边。条带五染等价于有限层状态转移图存在有向环。

用第五码位约化去除平移重复，整数枚举所有 M₂ 单位步。以相邻层相容性形成精确状态图，并给出置换商中的周期抬升。

[原文](../phase-eleven/unit-distance/line-strip.md)

## [Schubert 第九、第十个正 Jacobi 节点](../phase-eleven/jacobi-higher-positive-nodes/README.md)

### ML-SCHUBERT-TENTH-JACOBI-NODE-ALL-RANKS

对第十个正 Jacobi 节点存在的每个秩 n，双长列 1^p,2^q,H,K 的有效混合组在所有 3≤H≤K<n 和任意有限非负权下具有严格外向符号。

四掩码方向 Bernstein 检查与 88 至 402 的整数有限秩补齐，较小高度由已有全秩证书覆盖。

[原文](../phase-eleven/jacobi-higher-positive-nodes/schubert/enlarged-domain.md) · [v1 发行](https://doi.org/10.5281/zenodo.25059051)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ODD-COVER-SMOOTH-FOUR-PRIME-MULTIPLICITY

任意奇数互异覆盖中，至少含四种素因子的模数，在最大素因子阈值 10⁶、10⁷、10⁸、10⁹ 下分别至少有 1、10、12、13 个，按素因子集合去重至少有 1、4、5、5 种。

对 Schroeder 的小素数扭曲证书保留两个不同的早晚参数，精确估计移去多素因子类后剩余的概率，再用严格权重排序逼出数量。

[原文](../phase-eleven/erdos-selfridge/smooth-support.md)

### ML-ODD-COVER-AT-LEAST-THREE-NINE-MULTIPLES

任意奇数互异覆盖至少有三个不同模数被 9 整除。

将低深度同余类扩至保持互异的新模数，留下一个见证纤维。该纤维最深的三进叶子须有完整的三个同胞。

[原文](../phase-eleven/erdos-selfridge/sibling-fibres.md)

### ML-ODD-COVER-AT-LEAST-NINE-FIVE-MULTIPLES

任意奇数互异覆盖至少有九个不同模数被 5 整除。

把至多八个含 5 类分到五进首位。利用原文的概率余量和余因子权重，逐一排除各组并集覆盖剩余点集。

[原文](../phase-eleven/erdos-selfridge/nine-multiples-of-five.md)


## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-FIXED-RETAINED-BULK-THROUGH-SIX

对固定 1≤m≤6 和任意固定负实紧区间，k 充分大时，Eₖ₊ₘ₋₁ 的区间内每对相邻根之间恰有 Aₖ,ₖ₋ₘ 一个简单负根。

Lambert W 共轭双奇点决定交错相位。用两个解析端区和 3068 个有理网格证明 6(ψ−θ)<θ。

[原文](../phase-eleven/gessel-lin-zeng/retained-six-phase.md)

### ML-GLZ-FIXED-EULER-COMPARATOR-FAILS-FROM-SEVEN

对每个固定 m≥7 且充分大的 k，第二阶 Eulerian 多项式 Eₖ₊ₘ₋₁ 与 Aₖ,ₖ₋ₘ 的全局严格交错失败。

在 x=−1/2 处证明相位差为负，靠近零处为正，再在相位为负的固定区间验证比较根上的反向导数符号。

[原文](../phase-eleven/gessel-lin-zeng/retained-comparator-obstruction.md)

### ML-GLZ-FIXED-RETAINED-THETA-LOG-ENDPOINT-BAND

固定 m≥1 和任意 D>π²，当 k 充分大，令 J=⌊√(k log k/D)⌋，Eₖ₊ₘ₋₁ 的前 J 个负根严格夹在 Aₖ,ₖ₋ₘ 最靠近原点的前 J+1 个简单负根中。

从有限尺度的系数重数展开得到一致 Jacobi 三重积剖面。利用三重积分解给零点附近导数的相对误差，再经 Rouché 标记根序号及逐隙定号。

[原文](../phase-eleven/gessel-lin-zeng/retained-theta-log-constant.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ODD-COVER-EXACTLY-THREE-NINES-347-COFACTORS

若奇数互异覆盖恰有三个模数被 9 整除，则 v₃(Q)=2，三模数为 9dᵢ，三余因子的最小公倍数落在 347 个必要候选内且至多 2639，故三模数至多 23751。

利用三进同胞的取等结构缩小唯一未覆盖首枝，再以 Dai 等的两枝平均损失和精确素数密度帽枚举允许的余因子最小公倍数。

[原文](../phase-eleven/erdos-selfridge/three-multiples-of-nine.md)

### ML-ODD-COVER-JOINT-FIVE-NINE-EQUALITY-197-COFACTORS

若假设存在的奇数互异覆盖恰有三个九倍模数和九个五倍模数，则三个九倍模数的余因子最小公倍数 L 与 5 互素且有至多五个因子，有限范围只剩 197 个必要 L 候选，最大为 2219。

用五倍模数取等结构和五进单类补全不等式约束 L 的 5 进指数与因子数，再精确重算候选。

[原文](../phase-eleven/erdos-selfridge/three-multiples-of-nine.md)


## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-HEPTAGON-M2-EXACT-ADDITIVE-EIGHT

第二分母层 M₂ 的单位距离图最小可加色群阶恰为八。

在模七的两个六维局部因子上，把 42 次单位根的条件化为两值的二次剩余符号。精确枚举 19609 个归一化角色，排除阶七，并结合已证阶六排除和三条二元角色。

[原文](../phase-eleven/unit-distance/second-layer-additive-minimum.md) · [v1 发行](https://doi.org/10.5281/zenodo.25059067)

### ML-UNIT-643-FINITE-ORDINARY-FIVE-ADDITIVE-EIGHT

补齐五色种子在原点的 210 个第二层单位邻点，得到一个 643 点、2633 边的有限诱导单位距离图。普通色数恰为五，点差生成群上的可加色数恰为八。

精确重建全部单位边并核对五染，且单位方向在代数整数模中生成完整第二分母层。

[原文](../phase-eleven/unit-distance/second-layer-additive-minimum.md) · [v1 发行](https://doi.org/10.5281/zenodo.25059067)

### ML-UNIT-1693-SEED-ALL-ONE-POINT-EXTENSIONS-FIVE

1693 点已证五色拼接，在整个反射七边形局部化模 O[1/7] 内添加任意一个点后仍恰需五色。

高于第三分母层的点至多有一个旧邻点。其余点由全部 294 个第三层单位步生成候选，十份精确见证覆盖每个可能新增点。

[原文](../phase-eleven/unit-distance/one-point-extension.md)

### ML-UNIT-3462-STRIP-MIDDLE-LIST-DECOMPOSITION

三层七边形模单位条带可五染，当且仅当存在一份中层五染使左右两层对各自诱导列表均可染。任何外层不可染列表核心都诱导中层一条必要约束。

两外层之间不存在单位边。按中层邻点颜色删除左右列表，逐个禁色把不可染子系统作用到中层公式。

[原文](../phase-eleven/unit-distance/line-strip-search.md)


## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-RETAINED-ONE-TO-SIX-ALL-GAPS-FIXED-RIGHT-HALF-LINE

固定保留数 1≤m≤6。对任意固定 B>0，k 充分大时，Eₖ₊ₘ₋₁ 在 [−B,0) 内的每对相邻根之间，恰有 Aₖ,ₖ₋ₘ 的一个简单负根。

由固定负实区间与右端对数带夹住移动尺度。对 Lambert W 双奇点使用统一钥匙孔轮廓，将各次主项的相位误差压为 o(1/v)，再以相邻 k 的导数恒等式定向穿越。

[原文](../phase-eleven/gessel-lin-zeng/retained-moving-right.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-ALL-FIXED-RETAINED-FINAL-STRICT-CHAIN

对任意固定整数 M≥1，充分大的 k 满足 Aₖ,ₖ≺Aₖ,ₖ₋₁≺⋯≺Aₖ,ₖ₋ₘ（末项 m=M）。各固定保留列的等权多项式最终全部为简单负根。

相邻保留列的 Lambert W 奇点相位差恒为 2θ−ψ。左右移动带各以一致转移补齐，并由近零 theta 位移与固定左根展开接续。逐隙根数和两侧外根恰为目标次数。

[原文](../phase-eleven/gessel-lin-zeng/retained-adjacent-interlacing.md)

### ML-GLZ-RETAINED-ONE-TO-SIX-FINAL-EULERIAN-STRICT

对固定的 1≤m≤6 和充分大的 k，二阶 Eulerian 多项式 Eₖ₊ₘ₋₁ 在整个负实轴上与 Aₖ,ₖ₋ₘ 严格交错。

利用只有两条左割线的逆函数以及整数极点的二阶次数损失，将左迁移带与定序号根接合，再用固定中段的锐利相位界和统一右带补齐。

[原文](../phase-eleven/gessel-lin-zeng/retained-moving-left.md)

### ML-GLZ-NEIGHBOUR-RETAINED-SHARP-TAIL-DISPLACEMENT

固定相邻保留数 m−1,m。固定第 j 个最左根之差趋于 −2/j；对固定 D>π² 及 c>0，当 c√k≤j≤⌊√(k log k/D)⌋，两列第 j 个最右根之差一致渐近于 (j/(j+1))^(k+m−1+j)/j（右端公式 m≥2）。

左端作互反 Gamma 生成式的一阶差。右端在下列根处减去同系数比的零值，再将 theta 导数的相对界和实际位移尺度相消。

[原文](../phase-eleven/gessel-lin-zeng/retained-adjacent-interlacing.md)


## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-DISTANCE-CONSECUTIVE-DIRECTION-ADDITIVE-CLASSIFICATION

七边形局部化模中，连续 ℓ 个单位方向层张成的诱导单位距离图的最小可加染色群阶，对 ℓ=1,2,3,4,≥5 依次为 3,4,6,6,8。

由两支共轭素理想的估值确定全部实际单位方向，给出单层、双层和四层的显式角色，并调用三层及五层的已证下界。

[原文](../phase-eleven/unit-distance/direction-intervals.md)

### ML-UNIT-DISTANCE-TWO-DIRECTION-LAYERS-EXACT-FOUR

两个连续单位方向层张成的诱导单位距离图的普通色数恰为四，已有显式 420 点、1217 条单位边的普通四色有限图。

用三角棱柱沿每次单位步传输模三色差，16 条短闭步将三染假设约化成三种模三矛盾。两个二元角色给出四色上界。

[原文](../phase-eleven/unit-distance/direction-intervals.md)

## [Schubert 第九至第十一个正 Jacobi 节点](../phase-eleven/jacobi-higher-positive-nodes/README.md)

### ML-SCHUBERT-ELEVENTH-JACOBI-NODE-ALL-RANKS

在从最右侧计的第十一个正 Jacobi 节点，任意合法秩及 3≤H≤K<n 的双长列 1^p,2^q,H,K 板，每个有效混合组在任意有限非负权下均有严格外向符号。

四种短列掩码由归一化 Bernstein 证书覆盖秩至少 472。秩 88 至 471 时用整数前缀穷尽 15,868,160 个 K>86 的高度对，其余高度由有界高列定理覆盖。

[原文](../phase-eleven/jacobi-higher-positive-nodes/schubert/enlarged-domain.md) · [v1 发行](https://doi.org/10.5281/zenodo.25059051)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-FOUR-DELETION-RIGHT-THETA-LOG-WINDOW

令 r=k−2，G=Aᵣ,₀，F=D₃ᵣ₋₁ Aᵣ₊₁,₄。任意固定 D>π² 时，充分大的 r 满足 gⱼ>fⱼ>gⱼ₊₁ 对 j≤⌊√(2r log r/D)⌋ 成立，两列均从原点按模长计根。

用平方型几何重数展开系数比，利用一阶矩的精确差分抵消零值，再用 Jacobi 三重积的导数下界和 Rouché 定理控制右端。

[原文](../phase-eleven/gessel-lin-zeng/four-deletion-theta-band.md)


## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ODD-COVER-BOUNDED-MODULUS-WINDOWS

任何奇数互异覆盖中，含至少四种素因子的模数，在 m≤10⁴² 且 P⁺≤2×10⁶ 时至少有一个，在 m≤10⁴⁸ 且 P⁺≤2×10⁶ 时至少有五个且涉及两种素因子集合，在 m≤10⁵⁵ 且 P⁺≤10⁷ 时至少有十个且涉及四种素因子集合。

把去掉高素因子数类得到的测度余量与正指数 Euler 暴尾比较，取整数上根和定点向上取整。

[原文](../phase-eleven/erdos-selfridge/bounded-modulus.md) · [v1 发行](https://doi.org/10.5281/zenodo.25118702)

### ML-ODD-COVER-FOLDED-THREE-FIVE-PRIME-PAIRING

奇数互异覆盖若无 15 的倍数，则至少有七个 (d,j) 配对使 3ʲd、5ʲd 同时出现，涉及至少五种 d>1，其中 (d,30)=1 且 P⁺(d)≤10⁷。若无 45 的倍数，则至少有两个 (d,j) 组各含 3ʲd、5ʲd、3·5ʲd 中至少两个模数。

随机将三叉前缀嵌入五叉前缀以消去五进坐标，用条件期望控制配对产生的重复类总质量。

[原文](../phase-eleven/erdos-selfridge/folded-prime-pairs.md)


## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-DISTANCE-LOCALIZED-BALANCED-FIBRE-TRIANGLES

七边形模 M₂ 的每个相位平衡三角形均几何闭合，M₃ 已有带非零闭合差的全平衡纤维 K₄，整个 O[1/7] 中不存在全平衡纤维 K₅。

两个共轭估值将规范化的异常指数界在七以内，精确枚举 330 个单位方向，唯一异常来自指数六并与变号和保相位共轭等价。

[原文](../phase-eleven/unit-distance/localized-fibre-triangles.md)

### ML-UNIT-DISTANCE-LOCALIZED-CRITICAL-FIBRE-DENSITY

M₂ 中非五染的有限单位距离图，在每个单位方向的纤维交互图中都有平均度至少 21/4 的子图。整个 O[1/7] 中有同样形式的 36/7 下界。

度对应染色给出低度块分解，删去完全平衡 K₄ 或 K₅ 的可能性后使用有理放电转移。

[原文](../phase-eleven/unit-distance/localized-fibre-triangles.md)

### ML-UNIT-DISTANCE-STRIP-5CORE-FIXED-MIDDLE-WITNESSES

3462 点条带可五染当且仅当其 3439 点、22223 边的五核可五染。两份固定双层五染经全部 480 种选择与标签置换后，每种固定拼接至少有 74 个中层点的两个候选色都被禁止。

依据真实单位边逐点剥离并验证五核，重建纤维投影和固定拼接的全部相容列表。

[原文](../phase-eleven/unit-distance/strip-structural-reductions.md)

## [Vizing 与独立点复制](../phase-eleven/vizing/README.md)

### ML-VIZING-ASYMMETRIC-CLONE-TEMPLATE-CUTOFFS

记 U=|P||Q|。独立非孤立类型作任意异质假孪生复制时，分别把行复制和列复制截在 U+|Q|+1 与 U+|P|+1 即得到全直积支配数的精确有限模板及分段仿射公式。

每个大类型中参与已选克隆对的点数至多为 U。跨核心方向分别保护至多 |Q| 或 |P| 个混合见证，剩余副本可重复该类型的最低代价代表。

[原文](../phase-eleven/vizing/clone-multiplicity-regions.md)

### ML-VIZING-MINIMAL-COUNTEREXAMPLE-TWIN-NEIGHBORHOODS

取总点数最小的潜在 Vizing 反例。两因子均无真孪生点，非空开邻域的假孪生类大小至多二。若 u,v 为一对假孪生且所在因子为 G，则 γ(G−v)=γ(G)−1，每个 G−v 的最小支配集包含 u 并避开共同开邻域。

真孪生或假孪生收缩后，投影全直积的支配集。沿用两份复制截断，再以反例最小性把剩余假孪生化为单点支配临界。

[原文](../phase-eleven/vizing/affine-onset.md)


## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-FIXED-DELETION-UNMARKED-WAVE-REDUCTION

固定删除数的步数指数生成函数满足 (1−x)Qₜₜ−wΘₓQₜ−Θₓ²Q=0。缩放和平移使所有 w 系数共用 (1−X)Hττ−Θₓ²H=0。四阶初值的极部有精确公式，其转折点换到特征坐标后具有势 −X(4+X)/(16(1−X)³) 及局部指标 1/6、5/6。

从 Jacobi–Stirling 对角递推抽步数。通过有标记常微分递推及拉普拉斯卷积重建 Lagrange 基准，再用精确 Laurent 系数消去已知初值极部。

[原文](../phase-eleven/gessel-lin-zeng/fixed-deletion-wave-reduction.md)

## [Schubert 第九至第十二个正 Jacobi 节点](../phase-eleven/jacobi-higher-positive-nodes/README.md)

### ML-SCHUBERT-TWELFTH-JACOBI-NODE-ALL-RANKS

在从最右侧计的第十二个正 Jacobi 节点，任意合法秩及 3≤H≤K<n 的双长列 1^p,2^q,H,K 板，每个有效混合组在任意有限非负权下均有严格外向符号。

四种短列掩码由正 Bernstein 下界覆盖秩至少 550。秩 88 至 549 时用整数前缀穷尽 25,740,022 个 K>86 的高度对，其余高度由有界高列定理覆盖。

[原文](../phase-eleven/jacobi-higher-positive-nodes/schubert/enlarged-domain.md) · [v1 发行](https://doi.org/10.5281/zenodo.25059051)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ODD-COVER-PRIME-PREFIX-TREE-EXTREMUM

对有限互异覆盖、素数 p 与整数 a>b≥0，若删去所有 pᵃ 倍模数后有空点，则至少 1+(p−1)(a−b) 个原模数被 pᵇ⁺¹ 整除。取等时纤维划分的内部节点恰是一条路径，vₚ(Q)=a，所有删后空点落在同一个模 pᵃ⁻¹L 的同余类。

固定删后空点的非 p 坐标和前 b 个 p 位。相应满 p 叉树的叶数为 1+(p−1)I，到深度 a 的叶强制至少 a−b 个内部节点。

[原文](../phase-eleven/erdos-selfridge/prefix-tree-extremum.md)

### ML-ODD-COVER-UNBOUNDED-HEIGHT-SMALL-PRIME-MULTIPLE-COUNTS

奇数互异覆盖若 ω(Q)≤12，则 n₂₇≥3、n₉≥5。若 ω(Q)≤11，则 n₂₅≥5 且 n₅≥10。若 ω(Q)≤47，则 n₇≥7。另 ω(Q)≤27 时 n₉≥5 或 n₅≥10，ω(Q)≤13 时可把后者加强为 n₉≥5 或 n₅≥13。

以完整一阶矩加小状态正部校正运行九条有理扭曲比较，只对选中的素数约束高度，再由删类前缀树和五倍取等结构计数。

[原文](../phase-eleven/erdos-selfridge/unbounded-small-prime-heights.md)

### ML-ODD-COVER-NINE-EQUALITY-PRIME-GAP-CANDIDATES

若一个奇数互异覆盖恰有三个九倍模数，记其余因子最小公倍数为 L，则 Q 的最小漏奇素数严格大于 P⁺(L)。当 ω(Q) 分别为 13、14 时，必要 L 候选为 143、156 个。若同时恰有九个五倍模数，则 ω(Q)≥28。在等于 28 时，L 只余 145 个必要候选且 L≤1927。

若 Q 在 P⁺(L) 以前漏了奇素数，把基底覆盖的相应坐标逆像到较小素数树，可避开空点且保留模数互异，和无九因子的排除定理矛盾。再用素因子截点筛选旧候选。

[原文](../phase-eleven/erdos-selfridge/three-multiples-of-nine.md)

### ML-ODD-COVER-FIVE-MODULUS-PRIME-SMOOTH-WINDOWS

任何奇数互异覆盖，对于 (X,B) 等于 (3×10⁸,281)、(5×10⁸,251)、(10¹⁰,197) 中的每一对，都含一个满足 5∣m、m≤X、P⁺(m)≤B 的模数。

删去窗口内所有含五的光滑模数，用含完整一阶矩的五进扭曲下界控制余量，再用固定分母对数格卷积控制窗口外同类模数的尾质量。

[原文](../phase-eleven/erdos-selfridge/five-window.md)


## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-DISTANCE-STRIP-25-LIST-CORES-CERTIFIED

3462 点真实三层条带先前记录的 25 个外层名单禁色核均不可满足，有限诱导支撑有 3 至 30 点。24 个只需单位名单传播，唯一剩余的 6 点证书以一个两色三角形终结。

从精确同层单位边重建禁色传播和三角列表并集，逐实例给出独立核验，同时构造无需传播轮数的必要公式。

[原文](../phase-eleven/unit-distance/strip-list-propagation.md)

### ML-UNIT-DISTANCE-STRIP-CERTIFIED-TWO-SIDED-SEARCH

三层条带的中层必要公式允许加入经独立核验的外层禁色子句。静态中层不可满足将排除真实条带的五染，两侧名单均可扩张则产生逐边可查的真实五染。

外层核以单位禁色写成独立 CNF 并验证 DRAT，合并子句后的中层证明重新从静态 CNF 生成。

[原文](../phase-eleven/unit-distance/strip-certified-search.md)

## [有限域乘积水平集的 Cayley 染色](../phase-eleven/cayley/product-level-colouring.md)

### ML-CAYLEY-QUARTIC-AXES-HYPERBOLA-ALL-FIELDS

对每个有限域 F_q 和 a≠0，四次式 xy(xy−a) 的非零零集所定义的 Cayley 图在 q>2 时恰需 q 色，在 q=2 时恰需四色。q>2 时存在 F_q 线性真 q 染当且仅当特征为奇数。

坐标轴给出 q 点团。奇特征用非平方斜率，偶特征用绝对迹构造加法对合 t↦t+b Tr(at)，以迹为一的二次方程控制双曲线差。

[原文](../phase-eleven/cayley/product-level-colouring.md)

### ML-CAYLEY-ADDITIVE-PRODUCT-LEVEL-INDEPENDENT-SUBSPACE

设 F=F_(p^e)，S≤(F,+)。保留两个坐标轴以及 xy∉S 的边差。令 r 为两个坐标投影均单射、各点乘积都在 S 的最大 F_p 子空间维数，则独立数恰为 p^r、色数恰为 p^(2e−r)，且有最优加法染色。

将任意独立集平移到含零，以极化控制其线性张成，再构造同时避开两个坐标轴交核的最大子空间。

[原文](../phase-eleven/cayley/product-level-colouring.md)

### ML-CAYLEY-ADDITIVE-PRODUCT-LEVEL-Q-COLOR-SUBFIELD-PARITY

对真加法子空间 S，记 A 为绝对迹正交补，以非零 λ₀∈A 归一化。若 K 是由 A/λ₀ 生成的子域，则同一乘积水平集 Cayley 图恰需 q 色当且仅当 [F_q:K] 为偶数。此时不存在 F_q 线性真 q 染。

最大满投影独立子空间的配对是非退化交替形，所有归一化迹系数的乘法均自伴。下降到所生成的子域后由非退化交替形的偶维性得到充要条件。

[原文](../phase-eleven/cayley/product-level-colouring.md)

### ML-CAYLEY-RELATIVE-TRACE-PRODUCT-LEVEL-EXACT-CHROMATIC

令 K⊆F_q 且 S=ker(Tr_(F_q/K)(λ·))、λ≠0。保留轴差与 xy∉S 的 Cayley 图在 [F_q:K] 为偶数时恰需 q 色，在奇数时恰需 q|K| 色。

在 K 上求独立子空间的精确最大维数。偶对交替形构造达到 r=2⌊[F_q:K]/2⌋，奇维满秩被交替形奇偶性排除。

[原文](../phase-eleven/cayley/product-level-colouring.md)

### ML-CAYLEY-SCALED-SUBFIELD-PRODUCT-LEVEL-EXACT-CHROMATIC

设 S=cK，其中 K⊆F_q 为子域、c≠0，记 d=[F_q:K]。保留轴差与 xy∉S 的 Cayley 图，独立数恰为 |K|^g、色数恰为 q²/|K|^g，其中 g=gcd(d,2)。

任意独立 K 子空间的首坐标相对于一个固定非零坐标的比例，在 K 上的次数至多二。K 或其二次子域上的范数图达到维数上界。

[原文](../phase-eleven/cayley/product-level-colouring.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-DISTANCE-BINARY-HYPERBOLA-PERIODIC-FIVE-OBSTRUCTION

七边形模二方向按 δ 指数模三分成三类。取其中一类或两类时周期色数恰为四，三类全部出现时得到 F₆₄² 双曲线 Cayley 图，任意五标签至少产生 4506 条同色边。

鉴定两分量有限域同构与每个单位方向，再以精确有限域 Kloosterman 谱的最小特征值 −13 估计每个色类的内部边数。

[原文](../phase-eleven/unit-distance/mod-two-hyperbola.md)

### ML-UNIT-DISTANCE-LENGTH-TWO-DIRECTION-VALUATION-CLASSIFICATION

M_h 中全体长度二方向恰为 (2,η²,η̄²)·δ^k⟨ξ⟩，−h≤k≤h。全部三种模二单位方向与两条非零长度二坐标轴合并后的商图色数恰为 64。

按 2 上方的两种共轭素理想估值分成三支，再应用单位方向分类。商图的坐标线给 64 点团，非立方系数的二次加法映射给 64 染。

[原文](../phase-eleven/unit-distance/length-two-directions.md)

### ML-UNIT-DISTANCE-SLAB-ONE-ONE-AND-TWO-FIVE-COLOURING

1154 点的单层条带同时取单位边与全部 112 条长度二边后，仍存在五染。

以 630 个精确方向重建首层条带中的所有长度二边，并核对给定五标签在 5282 条边上的合法性。

[原文](../phase-eleven/unit-distance/length-two-directions.md)

### ML-UNIT-DISTANCE-DISTANCE-TWO-CHAIN-LOWER-4506

存在一个至多 1622816 点的实际平面单位距离图，对任何一份真五染，至少 4506 条指定链各含一处相距二的异色点。

以一条实际单位边和至多 29 个长度二步实现每条模二边的锚点连接，再把模二至少 4506 条同色边转为各链上的几何异色步。

[原文](../phase-eleven/unit-distance/distance-two-reduction.md)

### ML-UNIT-DISTANCE-TWO-WAY-DISTANCE-TWO-GADGET-REDUCTION

若一个可五染的 n 点单位图有相距二的两端且任何五染都强制同色或任何五染都强制异色，则可构造恰六色平面单位距离图，分别至多 2n−1 点或 426+892(n−2) 点。

同色时重叠端点并旋转两副本，使另一对端点构成单位边。异色时替代 Exoo–Ismailescu 显式两距离图的 892 条长度二边，再取最小非五染顶点核。

[原文](../phase-eleven/unit-distance/distance-two-terminal-dichotomy.md)

### ML-UNIT-DISTANCE-EXOO-TWO-DISTANCE-COORDINATES-AND-COLORS

Exoo–Ismailescu 的 426 点坐标含 2009 条单位边与 892 条长度二边，合图有一份六染，仅单位边的图有一份四染。

从原论文 23 点种子及指定等距操作重建代数坐标，逐边检查两份配色。

[原文](../phase-eleven/unit-distance/distance-two-terminal-dichotomy.md)

### ML-UNIT-DISTANCE-STRIP-FIVE-POINT-LIST-CLASSIFICATION

至多五点的平面单位图在单色名单传播和三角名单并检查后，未排除的不可染形状只有诱导五环、共顶点双三角和三三角相接块。三层条带每侧分别有 8250、3605、4 个对应形状。

用平面单位图排除四点团与三重公共邻点，分类五点图并验证共享边的有序颜色对。按实际几何形状加局部名单约束。

[原文](../phase-eleven/unit-distance/strip-five-point-lists.md)

### ML-UNIT-DISTANCE-STRIP-3402-POINT-INDUCED-FIVE

3462 点三层条带删去 60 点后有一份合法五染，保留 3402 点和 21053 条单位边。对这份配色，任取标签子集并在其各连通分量独立重标，仍无法单独加回任何删点。

核对全部真实边。逐个删点和标签子集查询含其全部相应邻色的单个分量。

[原文](../phase-eleven/unit-distance/strip-partial-five.md)

### ML-UNIT-DISTANCE-LENGTH-TWO-TERMINAL-FLEXIBILITY-IN-TWO-SEEDS

2308 点双层条带的 301 个以及 1693 点拼接的 237 个长度二端点对，每对都能在各自的真五染中分别同色和异色。

精确枚举两距离端点，结合 34 份和 30 份真五染的二色连通分量交换，复验全部端点关系。

[原文](../phase-eleven/unit-distance/length-two-terminal-flexibility.md)

### ML-UNIT-DISTANCE-ONE-POINT-EXTENSIONS-ALL-LENGTH-TWO-PAIR-RELATIONS

1693 点拼接任意添加一个 O[1/7] 点后，其每对相距二的端点都可在真五染中分别同色与异色。

将 ≥2 邻的新旧端点缩到 7528 个有限检查，高邻的旧端点配对共有 1300656 条关系。应用核对过的 181 份旧配色和受固定翻转位限制的二色分量交换。

[原文](../phase-eleven/unit-distance/one-point-terminal-closure.md)

### ML-UNIT-DISTANCE-1693-ANY-TWO-LOCALIZED-ADDITIONS-EXACT-FIVE

1693 点拼接任意添加两个 O[1/7] 点所得诱导单位距离图恰需五色。

高旧邻新增坐标有限，检查 3763396 个可补色模型交集条件以及 18432 条真单位边的异色补入条件，其他配置用低度贪心。

[原文](../phase-eleven/unit-distance/two-point-extension-closure.md)

### ML-UNIT-DISTANCE-1693-ANY-THREE-LOCALIZED-ADDITIONS-EXACT-FIVE

1693 点拼接任意添加三个 O[1/7] 点所得诱导单位距离图恰需五色。

按三点之间的全部四种边形状分解。181 份原模型覆盖全部高邻路径和三角，41 份补充真五染覆盖剩余 398 个独立配置与 20 个单边配置。

[原文](../phase-eleven/unit-distance/three-point-extension-closure.md)

## [Erdős #30、#64、#66 的论文定理](../phase-eleven/成果总表.md)

| 定理编号 | 证明 |
| --- | --- |
| [ML-ERDOS30-AVERAGED-DIFFERENCES](../../papers/editions/erdos-30/erdos-30.tex#L95) | 平衡块抽样与二阶矩。 |
| [ML-ERDOS30-NEGATIVE-DIFFERENCE-CORRELATIONS](../../papers/editions/erdos-30/erdos-30.tex#L174) | 平移二阶矩和负相关比较。 |
| [ML-ERDOS30-AVERAGED-SPHERE-CONSTRUCTION](../../papers/editions/erdos-30/erdos-30.tex#L232) | 无进位球层、仿射列置换、期望差值边界。 |
| [ML-ERDOS30-MISSING-DIFFERENCE-MOMENT](../../papers/editions/erdos-30/erdos-30.tex#L370) | 帐篷核自相关、余数类方差和优化。 |
| [ML-ERDOS30-MISSING-DIFFERENCE-EIGHTH](../../papers/editions/erdos-30/erdos-30.tex#L387) | 有限二阶矩不等式和显式选择窗口。 |
| [ML-ERDOS30-TERNARY-RIGIDITY](../../papers/editions/erdos-30/erdos-30.tex#L573) | 近满局部差值、众数修复与相邻区间恢复。 |
| [ML-ERDOS30-TERNARY-GAP](../../papers/editions/erdos-30/erdos-30.tex#L681) | 短差值修复及逐层延伸。 |
| [ML-ERDOS30-MODEL-SCALE](../../papers/editions/erdos-30/erdos-30.tex#L795) | 余类 Fourier 上界与 Singer 子域嵌入。 |
| [ML-ERDOS30-CRITICAL-WINDOW-SIXTH](../../papers/editions/erdos-30/erdos-30.tex#L902) | 帐篷相关主要化与非平凡 Fourier 系数界。 |
| [ML-ERDOS30-FRACTIONAL-FOURIER-OBSTRUCTION](../../papers/editions/erdos-30/erdos-30.tex#L1006) | 不同尺度的三角核组合。 |
| [ML-ERDOS30-SINGER-PRIME-POWER-DISTANCE](../../papers/editions/erdos-30/erdos-30.tex#L1112) | 完美差集 Fourier 统计与相邻素幂误差。 |
| [ML-ERDOS30-MODULAR-OVERLAP-STABILITY](../../papers/editions/erdos-30/erdos-30.tex#L1337) | 按缺失模差计数，剔除重叠严重的平移余数。 |
| [ML-ERDOS30-MODULARIZATION-LOSS](../../papers/editions/erdos-30/erdos-30.tex#L1428) | 差的碰撞与原始端点计数。 |
| [ML-ERDOS30-PERFECT-DIFFERENCE-GAP](../../papers/editions/erdos-30/erdos-30.tex#L1579) | 定向差计数与累积分布不等式。 |
| [ML-ERDOS30-SINGER-FROBENIUS-PATTERNS](../../papers/editions/erdos-30/erdos-30.tex#L1854) | 公共曲线、函数域单位方程和 Frobenius。 |
| [ML-ERDOS30-LARGE-CHARACTERISTIC-WINDOW](../../papers/editions/erdos-30/erdos-30.tex#L1958) | 复数单位方程和算术强零点定理。 |
| [ML-ERDOS30-RUZSA-UNIFORM-WINDOW](../../papers/editions/erdos-30/erdos-30.tex#L2209) | 等和三元组的三次积和短区间分块。 |
| [ML-ERDOS30-RUZSA-DENSITY-ONE-WINDOW](../../papers/editions/erdos-30/erdos-30.tex#L2295) | 四点模式的非零结式与素数计数。 |
| [ML-ERDOS30-SHORT-UNIQUE](../../papers/editions/erdos-30/erdos-30.tex#L2356) | 短差值逐样本唯一与全差值期望上界的构造。 |
| [ML-ERDOS30-NEAR-PERFECT-LAW](../../papers/editions/erdos-30/erdos-30.tex#L2450) | 接近完美差集的平均模型与唯一最大 Sidon 子集。 |
| [ML-ERDOS30-GRID-DISCREPANCY](../../papers/editions/erdos-30/erdos-30.tex#L2652) | 用格点偏差给出 Sidon 上误差。 |
| [ML-ERDOS30-GRID-SAMPLED](../../papers/editions/erdos-30/erdos-30.tex#L2704) | 采样差分与有限区间平滑估计。 |
| [ML-ERDOS30-GRID-MOMENTS](../../papers/editions/erdos-30/erdos-30.tex#L2828) | 各格相对幂和相同的高阶消去。 |
| [ML-ERDOS30-GRID-RELAXATION](../../papers/editions/erdos-30/erdos-30.tex#L2887) | 每格一个点的平均差值模型达到相应误差量级。 |
| [ML-ERDOS64-PETERSEN-FIVE-COMMUTATIONS](../../papers/editions/erdos-64/erdos-64.tex#L90) | 双行 theta 提升和固定纤维分类。 |
| [ML-ERDOS64-PETERSEN-EXISTENCE-CLASSIFICATION](../../papers/editions/erdos-64/erdos-64.tex#L225) | 交替三对充分性，自由群覆盖及有限商必要性。 |
| [ML-ERDOS64-PETERSEN-POINTWISE-CLASSIFICATION](../../papers/editions/erdos-64/erdos-64.tex#L296) | 根纤维上的闭步及相邻交换的反例。 |
| [ML-ERDOS64-PATHWIDTH-THREE](../../papers/editions/erdos-64/erdos-64.tex#L365) | 光滑路径分解中逐步排除边界。 |
| [ML-ERDOS64-CUBIC-COMPONENT-GIRTH](../../papers/editions/erdos-64/erdos-64.tex#L461) | 删除三度点分量、围长与关联计数。 |
| [ML-ERDOS64-PATHWIDTH-DEGREE-DEFICIT](../../papers/editions/erdos-64/erdos-64.tex#L622) | 退化辅助图的割宽与分割三角扩张。 |
| [ML-ERDOS64-BINARY-TWO-DEFECT-SUPPRESSION](../../papers/editions/erdos-64/erdos-64.tex#L754) | 二元综合、压缩和 Hamming 距离平均。 |
| [ML-ERDOS64-TWO-DEFECT-ORDER24-IMPLICATIONS](../../papers/editions/erdos-64/erdos-64.tex#L955) | nauty 2.9.3 偶数阶枚举至 24，另用整数 Plotkin 界。 |
| [ML-ERDOS64-NONBACKTRACKING-INTEGER-BOUND](../../papers/editions/erdos-64/erdos-64.tex#L1357) | Ihara–Bass 多项式的整数矩约束。 |
| [ML-ERDOS64-PENTAGON-COMPONENTS](../../papers/editions/erdos-64/erdos-64.tex#L1496) | 最短奇圈交叠与局部结构。 |
| [ML-ERDOS64-TWO-TERMINAL-RINGS](../../papers/editions/erdos-64/erdos-64.tex#L1670) | 有限加法半群的两端缺口及模倍增。 |
| [ML-ERDOS64-TWO-EDGE-SUBDIVISION](../../papers/editions/erdos-64/erdos-64.tex#L1766) | 立方图的间距、局部圈和配置模型计数。 |
| [ML-ERDOS64-CUT-BALLS](../../papers/editions/erdos-64/erdos-64.tex#L1989) | 任意割上的二元半径一球和 Plotkin 比较。 |
| [ML-ERDOS64-ONE-DELETION](../../papers/editions/erdos-64/erdos-64.tex#L2049) | 给定二缺陷输入后的单点回避。 |
| [ML-ERDOS64-AVOIDANCE](../../papers/editions/erdos-64/erdos-64.tex#L2149) | 单点和两点回避的精确适用区间。 |
| [ML-ERDOS64-BIADJACENCY](../../papers/editions/erdos-64/erdos-64.tex#L2196) | 临界阶的二元关联矩阵可逆条件。 |
| [ML-ERDOS64-CUBIC-BIPARTITE-164](../../papers/editions/erdos-64/erdos-64.tex#L2244) | 二缺陷有限输入、临界阶与距离奇偶排除。 |
| [ML-ERDOS64-BIPARTITE-EXCESS](../../papers/editions/erdos-64/erdos-64.tex#L2414) | 非三正则二部图的度盈余表。 |
| [ML-ERDOS64-INDEPENDENCE-136](../../papers/editions/erdos-64/erdos-64.tex#L2436) | 阶数至 136 时独立数的上界。 |
| [ML-ERDOS66-EXACT-ROUNDED-LOG](../../papers/editions/erdos-66/erdos-66.tex#L67) | 互补数字、前缀编码及重叠补偿。 |
| [ML-ERDOS66-LOG-EXCEPTION-ENERGY](../../papers/editions/erdos-66/erdos-66.tex#L279) | 圆上 Parseval 与对数生成函数的 L¹ 界。 |
| [ML-ERDOS66-GLOBAL-LOG-AND-LONG-WINDOWS](../../papers/editions/erdos-66/erdos-66.tex#L333) | 平坦有限掩模、区段粘合及混合计数。 |
| [ML-ERDOS66-CONTROLLED-SPARSE-PREFIX](../../papers/editions/erdos-66/erdos-66.tex#L522) | 多层抛物线掩模及三角平移控制干扰。 |
| [ML-ERDOS66-FINITE-CYCLIC-LOG](../../papers/editions/erdos-66/erdos-66.tex#L791) | 有限域抛物线、零目标修补及进位。 |
| [ML-ERDOS66-FINITE-COLOURED-MASKS](../../papers/editions/erdos-66/erdos-66.tex#L857) | 成对字符估计和零目标的分色补全。 |
| [ML-ERDOS66-MIXED-PERIODIC-MASKS](../../papers/editions/erdos-66/erdos-66.tex#L928) | 共同内周期与不同外周期边界切分。 |
| [ML-ERDOS66-INTEGER-WINDOW-LIFT](../../papers/editions/erdos-66/erdos-66.tex#L985) | 有限群进位提升与区间采样。 |
| [ML-ERDOS66-RESIDUE-RETENTION](../../papers/editions/erdos-66/erdos-66.tex#L1297) | 比较 dyadic 表示数与周期剩余量。 |
| [ML-ERDOS66-INDEPENDENT-EXTREMES](../../papers/editions/erdos-66/erdos-66.tex#L1402) | Bernoulli 配对和稀有事件联合估计。 |
| [ML-ERDOS66-INDEPENDENT-EDIT-COST](../../papers/editions/erdos-66/erdos-66.tex#L1598) | 全局基修补下界及独立模型极值。 |

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ODD-COVER-FIFTEEN-WINDOWS-WITHOUT-THREE

若奇数互异覆盖缺模数 3，则至少十个十五倍模数满足 m≤10⁵¹、P⁺(m)≤10⁷。若模数 3 和 5 同时缺失，则至少六十七个十五倍模数满足 m≤10⁵⁶、P⁺(m)≤10⁷。

分别条件化在避开纯三幂、纯五幂的坐标，联合扭曲比较留下正质量；按前九或前六十六个类的相对权重减去极大修补量，再用三阶矩尾与 Rankin 界截断窗口。

[原文](../phase-eleven/erdos-selfridge/mixed-fifteen.md)

### ML-ODD-COVER-NO-FIFTEEN-TERNARY-HEIGHT

奇数互异覆盖若没有十五倍模数，则模数 3、9 都出现且对应类不交，81∣Q。若所有其他纯三幂类均由这两个类覆盖，则 243∣Q。

以三个可能短树的逐深度帽控制最高三进指数；在纯三幂冗余分支精确检查四层尾帽，比较损失至多 993582350/10⁹。

[原文](../phase-eleven/erdos-selfridge/mixed-fifteen.md)

### ML-ODD-COVER-NO-FIFTEEN-FIVE-HEIGHT-TRADEOFF

无十五倍模数时 25∣Q。若其余纯三幂类都由模 3、9 的类覆盖，则 125∣Q 且模 5、25 的类都出现并且不交。若 v₃(Q)=4、v₅(Q)=2，则模 27 类必须出现且与模 9 类在同一模 3 分支内不交。

枚举受约束的三进、五进树并以逐层最大柱质量作为尾帽，复用完整的联合损失递推和三阶尾界。

[原文](../phase-eleven/erdos-selfridge/fifteen-height-tradeoff.md)

### ML-ODD-COVER-FOLDED-PRIME-UNION-PAIR-COUNTS

无十五倍模数的奇数互异覆盖中，符合 d>1、(d,30)=1、P⁺(d)≤10⁷ 且 3ʲd、5ʲd 都出现的数对 (d,j) 至少十九个。另缺模数 5、另缺模数 25、两者都缺时，下界分别为二十七、二十一、三十一。

三叉树嵌入五叉树，按深度选择禁止前缀。对同前缀的素数余因子用补集乘积控制并集，再用有理递推核验所有预算。

[原文](../phase-eleven/erdos-selfridge/folded-prime-unions.md)

### ML-ODD-COVER-FOLDED-PAIR-COFACTOR-PRIME-CUTOFFS

无十五倍模数时，至少一个规定配对的余因子满足 P⁺(d)≤10433，且至少十七对同时满足 P⁺(d)≤265841。另缺模数 5、另缺模数 25、两者都缺时，分别有二十五对、十九对、二十八对满足 389621、550169、300953 的相应素因子上限。

只去掉最大素因子在指定截止内的重标签；更大素数统一容许两份标签，用三阶矩尾与精确分层预算同时控制。

[原文](../phase-eleven/erdos-selfridge/folded-prime-cutoffs.md)

### ML-ODD-COVER-FIVE-COUNT-WITHOUT-THREE

缺模数 3 的奇数互异覆盖若模数 5 确实出现，则还必须有至少二十八个五倍模数；若模数 5 也缺失，则至少六十七个十五倍模数。

用无五因子扭曲比较留出空点，并控制纯模数 5 和随后最大权重的各个五倍模数的合计补充概率。

[原文](../phase-eleven/erdos-selfridge/five-count-without-three.md)

### ML-ODD-COVER-FIVE-UNCONDITIONAL-THIRTEEN

每个有限奇数互异覆盖至少有十三个模数被 5 整除。

至多十二类时五个首位组都能删去深层类。约数压缩后独立核验 101127 个规范约数闭集的四组联合交集，均小于删后空点质量。

[原文](../phase-eleven/erdos-selfridge/five-fibre-next.md)

### ML-ODD-COVER-FIVE-DEPTH-FOURTEEN-REDUCTION

奇数互异覆盖若至多有十四个五倍模数，则可同时删去全部二十五倍模数。由此 ω(Q)≤11 时 n₅≥15，ω(Q)≤27 时 n₉≥5 或 n₅≥15。

按坏首位组直接类与第二位孩子计数，利用互异余因子的最小公倍数约束逐分支排除；删减后复用有界素因子数的精确高度比较。

[原文](../phase-eleven/erdos-selfridge/five-fibre-depth-fourteen.md)

## [二维乘积水平集](../phase-eleven/cayley/two-dimensional-product-levels.md)

### ML-CAYLEY-TWO-DIMENSIONAL-PRODUCT-LEVEL-CLASSIFICATION

设 S 为 F 上的二维 K-线性水平集。边差满足 xy=0 或 xy∉S 的图，精确色数为 q²/|K|²。恰在 S=cE、[E:K]=2 且 [F:E] 为偶数时，精确色数为 q²/|K|⁴。

先将独立集化为具有单射双坐标的线性子空间。用 x+y 的纤维、极化和三次相对迹在全部特征上排除一般水平集的三维空间。构造二维空间与二次范数例外达到上界。

[原文](../phase-eleven/cayley/two-dimensional-product-levels.md)

### ML-CAYLEY-SHARP-PRODUCT-LEVEL-INDEPENDENCE

任意正维 K-线性乘积水平集 S 有 α(G_S)≤|S|²。等号当且仅当 S 是含 K 的一个子域 E 的标量倍且 [F:E] 为偶数。

归一化非零点使 (1,1) 在独立空间内，x+y 和其核的维数各至多 dim S。取等时乘法闭合迫使水平集为子域标量倍，反向由二次范数构造实现。

[原文](../phase-eleven/cayley/two-dimensional-product-levels.md)

## [Schubert 第九至第十二个正 Jacobi 节点](../phase-eleven/jacobi-higher-positive-nodes/README.md)

### ML-SCHUBERT-LEGENDRE-FREE-CENTRAL-DEFICIT

在整个 0≤r≤1/2 区间，任意 D≥1 的自由中央单前缀满足 0<u²Sᴰ*<2，以及 0<2−u²Sᴰ*≤5.4/√(D+1)。D≥7 时可将常数换为 4.52。

Beta 积分转成 Legendre 多项式及导数的精确合成；正交旋转扰动给缺口定号，前六个 Bernstein 最小系数用有理算术核验。

[原文](../phase-eleven/jacobi-higher-positive-nodes/schubert/central-prefix-legendre.md)

### ML-SCHUBERT-LEGENDRE-CENTRAL-ALL-HEIGHTS-4500

对双长列 1ᵖ,2ᑫ,H,K 的每个中央正 Jacobi 节点 0<r≤1/2，若 n≥4500 或 K≥1500，则四个出现的物理混合组都有严格外向符号。覆盖所有合法列高及独立有限非负列权。

用 Legendre 自由前缀界压低三段格点卷积，保留实际反向三项式的 r 因子，再用精确首半边 Abel 变换和三档秩转移消除小高度缺口。

[原文](../phase-eleven/jacobi-higher-positive-nodes/schubert/central-prefix-legendre.md)

### ML-SCHUBERT-LEGENDRE-EMPTY-CENTRAL-ALL-HEIGHTS-1501

对任意 n≥1501 及 1≤H≤K<n，双长列 1ᵖ,2ᑫ,H,K 的空混合组在所有中央正 Jacobi 节点 0<r≤1/2 有严格外向符号。

实际单前缀在首半边用 Abel 变换严格下界为 0.39/u²，在另一半用完整卷积的精确反射。中间高度保留最后切片作反向段，压低空组三段项。

[原文](../phase-eleven/jacobi-higher-positive-nodes/schubert/central-prefix-legendre.md)

## [Schubert 行锥与跑者临界构型](../phase-eleven/row-cones-and-runner-thresholds/README.md)

### ML-RUNNER-FOLDED-MULTIPLE-SURGERY-THROUGH-23

58 与 60 人的仿射临界配置中，在其余各轨分别同时调相至多 1/3835 与 1/15860 圈时，任意至多二十三槽若均改成对应的 59 或 61 的任意正整数倍速度，仍无法将覆盖半径降到 1/(n+1) 以下。新轨可取任意实相位。

以带端点为时间原子，由活动轨掩码生成每组删除的残余。折叠到 p 等分商圆后，每条倍速轨的测度容量恰为 2/p。整数前缀剪枝遍历全部纯倍速删减组。

[原文](../phase-eleven/row-cones-and-runner-thresholds/runner/folded-many-replacements.md)

### ML-RUNNER-FOLDED-TRIPLE-TWO-MULTIPLES-RESIDUAL

58 与 60 人仿射临界配置的三槽替换若恰有两条倍速，折叠纤维的逆元与测度必要条件分别只留下 728/30856 和 413/34220 个删减组。

对每种非倍速模逆，精确标记至少三条残余提升或两条提升距离不合的折叠区间，再与两条倍速替换的 4/p 容量比较。

[原文](../phase-eleven/row-cones-and-runner-thresholds/runner/folded-many-replacements.md)

## [Schubert 第九至第十二个正 Jacobi 节点](../phase-eleven/jacobi-higher-positive-nodes/README.md)

### ML-SCHUBERT-CENTRAL-MIXED-ALL-HEIGHTS-1501

对双长列 1ᵖ,2ᑫ,H,K，在每个 n≥1501、每对合法列高及任意独立有限非负列权下，所有出现的混合组在每个中央正 Jacobi 节点 0<r≤1/2 都有严格外向符号。

用短高度的精确 Bernstein 首段下界，比较真实三项式直接下界和自由模型迁移下界。对 1116270 对高度统一有理取整，最小有向下界为 5425055431731/10¹²。

[原文](../phase-eleven/jacobi-higher-positive-nodes/schubert/central-prefix-legendre.md)

## [Schubert 第九至第十二个正 Jacobi 节点](../phase-eleven/jacobi-higher-positive-nodes/README.md)

### ML-SCHUBERT-TWO-LONG-ALL-ANGULAR-THROUGH-512

双长列 Schubert 板在每个秩 n≤512、全部合法列高与任意独立有限非负权下，Z 多项式有 n 个简单负实根。

已有第二列高 86 定理配合 63,644 个真实正 Jacobi 节点的精确隔离与 4,019,785,984 组高度对的整数下界。最小认证余量 7,280,880/2^38。

[原文](../phase-eleven/jacobi-higher-positive-nodes/schubert/finite-all-angular.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ERDOS-SELF-PENTA-RICH-NO15-104

假定奇数互异覆盖中无 15 的倍数，则至少 104 个模数同时满足 5∣m、ω(m)≥3、P⁺(m)≤10^7、m≤10^66，其中至少 35 个模数的五进指数恰为一。

联合扭曲的条件化比较分开复制权重与固定五进权重，以精确整数上界估计各窗损失，再用单模数质量排序。

[原文](../phase-eleven/erdos-selfridge/five-mixed-support.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UDG-MIXED-DISTANCE-SHARP-LAYER

设单位邻点 w 和距离二终端 z 均属于 M_b。新增点 x 的第 b 层以上分母增量至多 6、3、3，分别对应长度二方向的三个乘子 2、η²、共轭 η 的平方。每个 b≥0 的三个界均能取到。

七上两个素理想的精确估值和任意层取等构造，坐标例用精确整数复跑。

[原文](../phase-eleven/unit-distance/mixed-distance-layer.md)

### ML-UDG-SEED1693-ONE-EXTENSION-DISTINCTNESS

1693 点拼接在局部化模内任意添加一点后，任意两个不同顶点均可由某份真五染分配不同颜色。

有限高邻域适用 222 份基态五染，剩下 34 条异色义务由 17 份精确检查的五染覆盖，低度点由名单补色。

[原文](../phase-eleven/unit-distance/one-extension-all-distinct.md)

### ML-UDG-SEED1693-TWO-EXTENSION-MIXED-TERMINALS

1693 点拼接任意添加两个局部化模点后，相距二的任意端点对，若至少一个是新增点，则分别存在同色和异色的真五染。

两新端点用 30,790 对精确核查及低度补色。单新端点以七进几何排除第四层悬接，再用 48,764 项相邻配置和 147 项非相邻同色请求的精确五染覆盖。

[原文](../phase-eleven/unit-distance/single-new-double-extension.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-FIXED-DELETION-BULK-INTERLACING

对任意固定 M 和负实轴任意紧区间，当 k 充分大时，等权 Jacobi–Stirling 下降多项式 A_{k,i} 与 A_{k,i+1} 在该区间的根间隙严格交错，对 0≤i<M 一致。每个固定 i 至少有 2k−i−1−o(k) 个简单负根。

分离波动方程的两条逆支，在两近转折点对标记余项做有权 Duhamel 估计，再对主项作双奇点转移。

[原文](../phase-eleven/gessel-lin-zeng/fixed-deletion-bulk.md)

### ML-GLZ-FOUR-DELETION-SUFFICIENT-BULK-COMPARISON

对任意固定紧区间 I⊂(−∞,0)，r 充分大时，G=A_{r,0} 在 I 中的每个根间隙恰含一枚 F=D_{3r−1}A_{r+1,4} 的简单负根，且每个 g∈I 的 G 根满足 F(g)/G′(g)>0。

复乘子给出相位差 4arg(log(−x)+iπ)−3arg λ(x)。用有理 Taylor 界逐段严格夹在 0 与 π 之间。

[原文](../phase-eleven/gessel-lin-zeng/fixed-deletion-bulk.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UDG-SEED1693-TWO-EXTENSION-FULL-TERMINAL-CLOSURE

1693 点拼接任意添加至多两个局部化模点，在实际单位距离图或其单位边子图中，每对相距二的端点都可分别由真五染同色和异色。

高邻引理及低度延拓后，两端均为旧点时，699 份真五染逐边检验，并对 18,432 条相邻附着边和 3,763,396 个高邻点对核对全部 474 项旧端点关系。

[原文](../phase-eleven/unit-distance/two-point-terminal-closure.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ERDOS-SELF-NO15-110-PERIOD-PRIMES

奇数互异覆盖若没有十五倍模数，其周期至少有 110 个不同素因子且 Q>10^251。

对固定位置的密度帽逐一按素数次序缩小，比较压到前 109 个奇素数。精确损失上界 999274687/10^9。

[原文](../phase-eleven/erdos-selfridge/no15-rank.md)

### ML-ERDOS-SELF-NO15-45-PRIME-SUPPORTS

奇数互异覆盖若无十五倍模数，则在 5∣m、ω(m)≥3、P⁺(m)≤10^7、m≤10^66 的模数中至少出现 45 个不同素因子集合，其并集包含除 5 外至少 10 个素数。只计 v₅(m)=1 时仍分别至少为 24 和 7。

按素因子集合汇总单模数扭曲质量，独立用集合排序和有限素数并的乘积界对比同一窗口的空点质量。

[原文](../phase-eleven/erdos-selfridge/five-mixed-support-sets.md)

### ML-ERDOS-SELF-NO15-EXACT-FIVE-AVOID-SEVEN

奇数互异覆盖若没有十五倍模数，则至少两个模数同时满足 v₅(m)=1、7∤m、ω(m)≥3、P⁺(m)≤10^6 和 m≤10^55。

在第七素数阶段对固定五进标签施两变量仿射推进，后续按原核比较。空点质量减去最重单模数后仍有严格正余量。

[原文](../phase-eleven/erdos-selfridge/five-rich-seven-free.md)

## [Schubert 第九至第十二个正 Jacobi 节点](../phase-eleven/jacobi-higher-positive-nodes/README.md)

### ML-SCHUBERT-TWO-LONG-UPPER-FREQUENCY-20000

双长列 Schubert 板在任意真实正 Jacobi 节点 r=cos θ 上，只要 K sin θ≥20,000，全体有效混合组都具有严格外向符号，对所有第一列高和任意独立有限非负权成立。

逆 Jacobi 状态、减去空组单截自由常数后的 Abel 转移、镜像与三段首频率估计。

[原文](../phase-eleven/jacobi-higher-positive-nodes/schubert/upper-frequency-20000.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-FIXED-DELETION-MOVING-POWER-BAND

对任意固定 M，存在 ε_M>0，使固定相邻删除数 0≤i<M 的等权 GLZ 列，在 |λ(x)|≤k^{ε_M} 的移动负实区间逐根间隙严格交错。每列有至少 2k−i−1−O_M(k^{1−ε_M}) 个简单负根。Ma–Wang 四删充分比较也覆盖同一移动区间。

特征锥势积分为 O(log |λ|)，时间排序的迭代只放大固定幂，并在相邻临界值间距缩小时统一做双奇点转移。

[原文](../phase-eleven/gessel-lin-zeng/fixed-deletion-moving-band.md)

## [Vizing 与独立点复制](../phase-eleven/vizing/README.md)

### ML-VIZING-PENDANT-CORONA-COMMON-LEAVES-EXACT

对任意非空有限核心图 P,Q 和任意共同挂叶数 L≥1，冠图直积支配数为 L|V(P)||V(Q)|+aγ(Q)+bγ(P)−ab，其中 a,b 为核心孤立点数。

最大割提供同数挂叶的达界构造，星图分支由逐块差额强制原核心的支配集，最后按连通分量求和。

[原文](../phase-eleven/vizing/pendant-corona-product.md)

### ML-VIZING-STAR-VARIABLE-CORONA-SHARP-LOWER

星图每点挂 ℓ 个叶子，与核心各点 q 分别挂 m_q≥1 片叶的冠图的直积，支配数至少为 Σ_q min(ℓ,m_q)+γ(Q)。当全部叶数相等时取等。

将竖向核心缺失与各块超额支配点联系，构造 Q 的支配集。

[原文](../phase-eleven/vizing/pendant-corona-product.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UDG-SEED1693-THREE-EXTENSION-LAYER-REDUCTION

1693 点拼接的任意至多三点局部化模扩张若有长度二强制终端，则或可取新增点全在第三分母层的该类组件，或存在至多两点扩张中的强制同色端对，端点距离属于显式有限代数集合。

剥去低度非终端，比较反射七边形模的精确估值，并在第四层排除三类两邻点搭接。

[原文](../phase-eleven/unit-distance/triple-terminal-layer-cutoff.md)

## [Schubert 第九至第十二个正 Jacobi 节点](../phase-eleven/jacobi-higher-positive-nodes/README.md)

### ML-SCHUBERT-TWO-LONG-CENTRAL-ALL-RANKS

任意秩的双长列 Schubert 板，在每一个中央正 Jacobi 节点 0<r≤1/2 上，全体有效混合组均有严格外向符号，对所有合法列高和独立有限非负权成立。

逆状态修正、真实反射、掩码 Bernstein 下界和三个有理卷积界归约到 1,116,270 组有向高度比较，配合秩 512 以内及 1501 起的证书覆盖全秩。

[原文](../phase-eleven/jacobi-higher-positive-nodes/schubert/central-mid-ranks.md)

## [Vizing 与独立点复制](../phase-eleven/vizing/README.md)

### ML-VIZING-ONE-VARIABLE-CORONA-SATURATION

对任意 G，冠图核心 Q 无孤立点时，γ(G□Q_m)=|V(G)||V(Q)| 当且仅当 m_q≥Δ(G)+1 对每个核心点 q 成立。一般 Q 有逐块下界 Σ_q min_{S⊂V(G)}(m_q|S|+|V(G)|−|N_G[S]|)。

在每个核心块选最小叶层给出准确局部需求，若某块低于阈值则借一条核心边给出严格省点构造。

[原文](../phase-eleven/vizing/one-pendant-corona.md)

### ML-VIZING-CLIQUE-VARIABLE-CORONA-EXACT

完全图 K_d 与任意变叶数冠图的直积支配数由核心列 B_q 的有限极小公式给出。满列成本 d，适当非空列成本 |B_q|+m_q，空列成本 max(m_q,d−|∪_{q′∼q}B_{q′}|)。

核心选点固定后，叶列都是团。空核心列只需要让未受邻核心列覆盖的行至少出现一次。

[原文](../phase-eleven/vizing/one-pendant-corona.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-FOUR-DELETION-RIGHT-HALF-INTERVAL

对任意固定 B>0，r 充分大时，G=A_{r,0} 在 [−B,0) 中的每个根间隙恰含一枚 F=D_{3r−1}A_{r+1,4} 的简单负根，且 G 的最右根严格在 F 的最右根右方。

在最近转折点的斜割缝上控制波动余项，将一致奇点转移推进到略过 π² 门槛的对数带，并与右端根序证书重叠。

[原文](../phase-eleven/gessel-lin-zeng/four-deletion-right-half-line.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UDG-FINITE-ROTATION-WILD-SPECTRUM-EXACT

在全代数平面的加法离散对偶上，任意预先给定的有限旋转表与有限位移表，都有野生概率对所有指定旋转不变，且所有指定 Fourier 值恰为一。

在包含全部给定数据的代数数域选惰性素位，取稠密整值子群零化子的 Haar 律并用线性投影拉回代数平面。

[原文](../phase-eleven/unit-distance/finite-rotation-rigidity.md)

### ML-UDG-HEPTAGON-BINARY-WILD-MINUS-13

在七边形模的模二非平凡角色谱类中，所有单位旋转不变的概率，其单位位移系数最小值为 −13/63。真八染的连续谱分量在每个单位位移处为 1/64，恰由野生分量抵消。

有限域双曲线角色轨道的 Kloosterman 谱，以及八个大小相同的角色颜色类的精确单位边相关。

[原文](../phase-eleven/unit-distance/finite-rotation-rigidity.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UDG-PROPER-STATIONARY-COLOURING-WILD-SHELL

固定数域的有限剩余图真染色可提升为平移及单位旋转不变的真染色律，任一密度 m 的颜色连续投影为常数 m，且单位步非连续相关为 −m²。剩余类逐点异色时归一谱恰是局部 Haar 壳层。

逐个加法陪集独立随机化有限图的仿射标签，使用稠密核与有限群平均识别连续投影，随后逐位移求相关。

[原文](../phase-eleven/unit-distance/residue-colouring-stationary-law.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-UNWEIGHTED-FOUR-DELETION-EVENTUAL-ALL-NEGATIVE

存在整数 k₀，使等权四删 Jacobi–Stirling 下降多项式 A_{k,4} 对每个 k≥k₀ 都有 2k−5 个简单负根。更强地，D_{3k−7}A_{k−1,4} 严格交错 A_{k−2,0}。

反转级数的 Gamma 积分化成 Bessel K 核，统一旋转两条复射线控制左端主相位。左端固定尺度、中段与原点带接合，继而应用 Ma–Wang 插入算子恒等式。

[原文](../phase-eleven/gessel-lin-zeng/four-deletion-left-end.md)

### ML-GLZ-FIXED-DELETION-ALL-LEFT-END-GAPS

对任意固定删除数上限 M，存在 B_M>0，使得充分大的 k 时，等权 A_{k,i} 在 (−∞,−B_M] 的每个根间隙恰有一个 A_{k,i+1} 的简单负根，对 0≤i<M 一致成立。

Gamma–Bessel 倒数核在移动左端有一致相位差 arg(log(1/λ)+iπ/2)。固定最左根共用 sin(πh)/(πh) 而一阶删除修正严格排序。

[原文](../phase-eleven/gessel-lin-zeng/four-deletion-left-end.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UDG-MOSER-THIRTEEN-ANCHORS-EXACT-640

存在 20 点单位距离图，Moser 七点各连两个单位圆终端，共 13 个不同终端。13 个终端的五标签预染恰有 640 种不可延拓，等价于七对终端各使用同一双颜色中的两种颜色。

两三角菱形的名单分析给出七点的唯一三名单障碍，精确根式放置与有理区间固定全部边和端点。

[原文](../phase-eleven/unit-distance/moser-sector-anchors.md)

## [Schubert 第九至第十二个正 Jacobi 节点](../phase-eleven/jacobi-higher-positive-nodes/README.md)

### ML-SCHUBERT-TWO-LONG-FORWARD-UPPER-FREQUENCY-450

双长列 Schubert 板在真实正 Jacobi 节点上，若第二列高 K≤n/2 且 K sin θ≥450，全部有效混合组均有严格外向符号，对任意合法第一列高和有限非负列权成立。

Legendre 缺额的正性、装饰单截的精确无穷和与剩余尾，以及逐行的加权卷积误差。

[原文](../phase-eleven/jacobi-higher-positive-nodes/schubert/upper-forward-450.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-ALL-FIXED-DELETIONS-EVENTUAL-ADJACENT-CHAIN

对任意固定整数 M，存在 k₀(M)，对所有 k≥k₀(M)，等权 Jacobi–Stirling 列 A_{k,i} 在 0≤i≤M 有恰好 2k−i−1 个简单负根，并且 A_{k,i+1} 严格交错 A_{k,i}。

用带符号的特征投影权无损控制任意固定阶的转折余项，再以指数型几何重数、Jacobi 三重积与相邻系数比确定原点根序。与此前的 Gamma–Bessel 左端重叠，最后按次数逐列归纳。

[原文](../phase-eleven/gessel-lin-zeng/fixed-deletion-adjacent-interlacing.md)

## [Schubert 第九至第十二个正 Jacobi 节点](../phase-eleven/jacobi-higher-positive-nodes/README.md)

### ML-SCHUBERT-TWO-LONG-ALL-HEIGHT-UPPER-FREQUENCY-1000

双长列 Schubert 板在任意真实正 Jacobi 节点上，若 K sin θ≥1,000，则所有有效混合组均有严格外向符号，对全部合法列高与独立有限非负权成立。

反射自由尾的精确总和、相邻逆状态的抵消与按最大段反射的加权卷积上界，加上中央与半秩节点定理。

[原文](../phase-eleven/jacobi-higher-positive-nodes/schubert/upper-reflected-1000.md)

## [MathLab 第十一期](../phase-eleven/./README.md)

### ML-CAYLEY-NONFIELD-SHARP-PRODUCT-LEVEL-INDEPENDENCE-GAP

设 S 为任意有限域扩张 F/K 上的 m 维 K 线性乘积水平集，m≥2。若 S 不是子域的标量倍，则 α(G_S)≤|K|^{2m−2}，每个 K 和每个 m 都有取等例。任意 S 均不可能有 α(G_S)=|K|^{2m−1}。

乘积极化给出首坐标和、斜核及其乘法稳定子。极端两个维数的情形强迫子域乘法闭合，二次相对范数对每个 m 构造取等。

[原文](../phase-eleven/cayley/product-level-gap.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-TRIPLE-TERMINAL-M3-ONLY

Every terminal pair at one of the 21 mixed distances in any two-point extension of the 1693-point amalgam admits a proper five-colouring with different colours. Consequently a forced distance-two terminal in any at-most-three-point localized extension would imply one with all three new vertices in M3.

精确证书

[原文](../phase-eleven/unit-distance/reduced-terminal-distances.md)

## [Schubert 第九至第十二个正 Jacobi 节点](../phase-eleven/jacobi-higher-positive-nodes/README.md)

### ML-SCHUBERT-UPPER-500-AND-225

Every present mixed group of the weighted two-long-column family has the strict outward sign at all positive Jacobi nodes r >= 1/2 with K sin(theta) >= 500, or with K sin(theta) >= 225 if K <= n/2.

证明稿

[原文](../phase-eleven/jacobi-higher-positive-nodes/schubert/upper-500-and-225.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-DOUBLE-EXTENSION-NEW-ENDPOINTS-UNEQUAL

Every pair with at least one new end in any at-most-two-point localized extension of the 1693-point amalgam admits different colours in a proper five-colouring, at arbitrary terminal distance.

精确证书

[原文](../phase-eleven/unit-distance/new-endpoint-inequality.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-ADJACENT-DOUBLE-ATTACHMENTS-UNEQUAL

Every pair of vertices at arbitrary distance in the 1693-point amalgam with two adjacent localized attachments can be coloured differently in some proper five-colouring.

精确证书

[原文](../phase-eleven/unit-distance/adjacent-attachment-inequality.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-FOLDED-NINE-DISTINCT

In a distinct odd cover with no modulus divisible by 15, the folded pairs involve at least nine distinct admissible cofactors d. If there are exactly nine, at least seven of them are prime.

精确证书

[原文](../phase-eleven/erdos-selfridge/folded-distinct-cofactors.md)

### ML-ES-NO45-FOUR-TRIPLE-LABEL-GROUPS

In a distinct odd cover with no modulus divisible by 45, at least four admissible folded groups each contain at least two actual moduli among 3^j d, 5^j d and 3*5^j d.

精确证书

[原文](../phase-eleven/erdos-selfridge/folded-prime-pairs.md) · [v1 发行](https://doi.org/10.5281/zenodo.25118702)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-TRIPLE-TERMINAL-MIN-DEGREE-TWO

Any added terminal of a forced distance-two pair in a localized extension by at most three points has degree at least two. The remaining search uses three new points in M3 and degree at least five for every new nonterminal.

精确证书

[原文](../phase-eleven/unit-distance/low-degree-terminal-wedges.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-NO15-TEN-SMALL-PRIMES

If a distinct odd cover contains no multiple of 15, every odd prime at most 31 divides its period Q, with 13537833083775 dividing Q after combining the independent height bounds.

精确证书

[原文](../phase-eleven/erdos-selfridge/no15-small-prime-divisibility.md)

### ML-ES-FIVE-WINDOWS-INSERTED-COORDINATE

A distinct odd cover contains a modulus divisible by 5 in each simultaneous (modulus, greatest prime factor) window (1367219,127), (1382107,113), (2401181,89), and (12123056,73).

精确证书

[原文](../phase-eleven/erdos-selfridge/five-window-refinements.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-TRIPLE-DEGREE-TWO-NEW-NEIGHBOUR

If a degree-two new terminal of a distance-two pair in an at-most-three-point localized extension has two old neighbours, both terminal colour relations are possible. Any forced case of this degree needs a new unit neighbour.

精确证书

[原文](../phase-eleven/unit-distance/two-old-neighbour-wedges.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-NO45-FOUR-GROUPS-SIX-MODULI

In a distinct odd cover with no modulus divisible by 45, four folded groups force at least three complete three-label groups and the six individual moduli 21, 35, 105, 33, 55 and 165. Five groups force two complete groups and six to eight groups force at least one.

精确证书

[原文](../phase-eleven/erdos-selfridge/folded-no45-structure.md)

## [MathLab 第十一期](../phase-eleven/./README.md)

### ML-CAYLEY-NONFIELD-PRODUCT-LEVEL-ALL-EXTREMIZERS

For m >= 4, a non-scaled-subfield K-linear level S attains alpha=k^(2m-2) precisely when it contains a scalar multiple of a degree-(m-1) subfield E with [F:E] even. Every maximum independent set is an affine quadratic conjugation graph over E. An m=3 counterexample to this equality characterization is explicit.

证明稿

[原文](../phase-eleven/cayley/product-level-extremizers.md)

## [Vizing 与独立点复制](../phase-eleven/vizing/README.md)

### ML-VIZING-STAR-CORE-COST-SHARP

For a star with ell >= 2 leaves and a variable corona, product domination differs from the core cost in (1) by at most the sum of floor(s_C/ell) over core components. Here s_C counts single-leaf core vertices. The bound is sharp for every ell, and the formula is exact with fewer than ell such vertices per component.

证明稿

[原文](../phase-eleven/vizing/star-variable-corona.md)

## [Schubert 第九至第十二个正 Jacobi 节点](../phase-eleven/jacobi-higher-positive-nodes/README.md)

### ML-SCHUBERT-DOUBLE-SHORT-PROPORTION-118

For every legal double-long-column board 1^p,2^q,H,K with n >= 118K and independent finite nonnegative column weights, all n roots are simple negative; this includes every angular band.

证明稿

[原文](../phase-eleven/jacobi-higher-positive-nodes/schubert/short-proportion-118.md)

## [Schubert 第九至第十二个正 Jacobi 节点](../phase-eleven/jacobi-higher-positive-nodes/README.md)

### ML-SCHUBERT-DOUBLE-HIGH-NODE-INDEX

For any admissible two-long-column weighted board, all present mixed quotients have the strict outward sign at every positive Jacobi node with n sin(theta) >= 2650. In particular every right-hand positive index >= 1021 is covered without a height restriction.

证明稿

[原文](../phase-eleven/jacobi-higher-positive-nodes/schubert/large-node-index.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-NO15-SHIFTED-FIVE-COFACTOR-RESIDUES

Without a modulus divisible by 15, there are shallow five-adic repetitions on six distinct admissible cofactors through depth three, or at least 449 active prefixes through depth four, with greatest cofactor prime at most 10^6. Each active prefix of depth at most 23 has a descendant three levels down with a shallow repetition with cofactor primes at most 10^7.

证明稿与精确证书

[原文](../phase-eleven/erdos-selfridge/shifted-five-repeats.md)

### ML-ES-NO45-SHIFTED-FIVE-COFACTOR-RESIDUES

Without a modulus divisible by 45, at least 26 active three-digit prefixes and 274 active four-digit prefixes of the five-adic tree have unequal projected residues at a shared modulus d or 3d with greatest prime factor of d at most 10^6. At depth four at least two distinct d occur.

证明稿与精确证书

[原文](../phase-eleven/erdos-selfridge/shifted-five-no45.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-ADJACENT-INTERLACING-GROWING-DELETION

There exist absolute c>0 and k0 such that whenever k>=k0 and M log(M+2)<=c log log k, every equal-weight A_{k,i} for 0<=i<=M has 2k-i-1 simple negative zeros and every adjacent pair strictly interlaces.

证明稿

[原文](../phase-eleven/gessel-lin-zeng/growing-deletion-interlacing.md)

## [Schubert 第九至第十二个正 Jacobi 节点](../phase-eleven/jacobi-higher-positive-nodes/README.md)

### ML-SCHUBERT-DOUBLE-OUTER-NODE-INDEX

At positive Jacobi nodes with r >= 63/64 and n sin(theta) >= 900, all present mixed quotients for every admissible pair of long heights have the strict outward sign, with arbitrary finite nonnegative weights. This covers right-hand positive indices from 289 in the outer angular range. The same frequency threshold covers all reflected heights K > n/2 at r >= 1/2.

证明稿

[原文](../phase-eleven/jacobi-higher-positive-nodes/schubert/outer-node-index.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-NO45-FIVE-FOLDED-GROUPS

Every distinct odd cover without a modulus divisible by 45 contains at least five folded groups with at least two of the moduli 3^j d, 5^j d and 3*5^j d, for d>1 coprime to 30, greatest prime factor of d at most 10^7, and j>=1.

证明稿与精确证书

[原文](../phase-eleven/erdos-selfridge/no45-five-folded-groups.md)

### ML-ES-NO45-PURE-THREE-GROUP-THRESHOLDS

Without a modulus divisible by 45, missing the pure modulus 3 forces at least twenty folded groups, and missing an effective pure modulus 9 forces at least eight.

证明稿与精确证书

[原文](../phase-eleven/erdos-selfridge/folded-pure-three-shape.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-CONNECTED-TRIPLE-OLD-TERMINALS-FLEXIBLE

In any localized three-point extension of the 1693-point amalgam whose new unit graph is connected, every old terminal pair at Euclidean distance two admits both an equal-colour and an unequal-colour proper five-colouring. A solver-free replay checks all 237 pairs on 186587 eligible paths and 8460 eligible triangles using 802 verified base colourings.

证明稿与精确证书

[原文](../phase-eleven/unit-distance/connected-triple-terminals.md)

## [Vizing 与独立点复制](../phase-eleven/vizing/README.md)

### ML-VIZING-CUBIC-FOUR-SLACK-INTEGER-PROJECTION

For any dominating placement in G square H with H connected cubic, order at least 14 and cyclic edge connectivity at least five, closed-neighbourhood total slack at most four guarantees an integral gamma(G)-projection under the column capacities. Thus all nonnegative column costs satisfy the constant-one inequality.

证明稿

[原文](../phase-eleven/vizing/tight-neighborhood-projection.md)

### ML-VIZING-GAMMA4-CUBIC-FOUR-Q-PLUS-TWO

Vizing's inequality holds for all G with gamma(G)=4 against every connected cubic H on 4q+2 vertices with gamma(H)=q+1, order at least 14, and cyclic edge connectivity at least five. In particular it holds for H equal to the Heawood graph.

证明稿

[原文](../phase-eleven/vizing/tight-neighborhood-projection.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-NO45-FIVE-GROUPS-FORCED-ROOT-POSITIONS

A distinct odd cover with no modulus divisible by 45 and exactly five folded groups uses the seven moduli 3, 5, 9, 15, 21, 27, 35. The classes modulo 3, 9, 27 are pairwise disjoint, 9 and 27 lie in the same live ternary branch, and the five-adic first digits of 5 and 15 differ and exclude the digit of 35.

证明稿与精确证书

[原文](../phase-eleven/erdos-selfridge/no45-five-group-positions.md)

## [Vizing 与独立点复制](../phase-eleven/vizing/README.md)

### ML-VIZING-HEAWOOD-GAMMA-FIVE

For every finite simple graph G with gamma(G)=5, the product of G and the Heawood graph has domination number at least twenty, as required by Vizing's inequality. A tight-component projection and inversion of the Fano incidence matrix handle every capacity configuration analytically.

证明稿

[原文](../phase-eleven/vizing/heawood-rank-five.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-NO15-PURE-POWER-MASS-AND-BRANCH

In a distinct odd cover with no modulus divisible by 15, missing modulus 5 forces pure ternary mass at least 29660450323/61841536618 and requires the disjoint effective 9 and 27 classes to share a live ternary branch. Pure five-adic mass below 593738363/92382126776 forces an effective modulus 81.

证明稿与精确证书

[原文](../phase-eleven/erdos-selfridge/no15-pure-mass-frontier.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-ALL-TRIPLE-EXTENSIONS-OLD-TERMINALS-UNEQUAL

Every pair of old vertices at Euclidean distance two in any at-most-three-point localized extension of the 1693-point amalgam takes different colours in some proper five-colouring. The disconnected cases use a solver-free covering search with 802 base colourings, 2744 eligible isolated sites and 18432 eligible attachment edges.

证明稿与精确证书

[原文](../phase-eleven/unit-distance/disconnected-triple-terminals.md)

## [Schubert 第九至第十二个正 Jacobi 节点](../phase-eleven/jacobi-higher-positive-nodes/README.md)

### ML-SCHUBERT-DOUBLE-UNRESTRICTED-LARGE-RANK-22-TRILLION

Every two-long-column board of rank n >= 22500000000000 with arbitrary legal heights and independent finite nonnegative weights has n simple negative Z-roots. Sharpened weighted Jacobi–Bessel transfer and the uniform outer-node bound reduce the previous unrestricted-height rank threshold of 4*10^22.

证明稿与精确证书

[原文](../phase-eleven/jacobi-higher-positive-nodes/schubert/large-rank-22-trillion.md)

## [MathLab 第十一期](../phase-eleven//README.md)

### ML-CAYLEY-TERNARY-RANK-THREE-SHARP-SEVEN-GAP

Every nonempty loopless Cayley graph on F_3^3 either admits a linear three-colouring and has chromatic number three, or has chromatic number at least seven. An explicit six-direction connection set attains seven.

解析下界与逐边取等证书

[原文](../phase-eleven/cayley/ternary-rank-three.md)

### ML-CAYLEY-HEPTAGON-TERNARY-NORM-ONE-SPECTRUM

The mod-three reduction of the heptagon unit directions is the norm-one Cayley graph on F_729, of degree 28 and least eigenvalue -8 with multiplicity 112. It needs at least five colours, and none of its loopless additive quotients of rank at most three admits a five-colouring.

证明稿与精确证书

[原文](../phase-eleven/cayley/ternary-rank-three.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-FINITE-ABELIAN-CAYLEY-PLANE-CLASSIFICATION

For a finite abelian group with a symmetric loopless connection set, the entire Cayley graph is a planar unit-distance graph exactly when its distinct signed generator directions give a direct product of cyclic subgroups. Every such graph has a faithful algebraic-coordinate realization and chromatic number at most three.

解析充要条件与显式构造

[原文](../phase-eleven/unit-distance/finite-abelian-cayley-embeddings.md)

### ML-UNIT-EXACT-36-POINT-AUGMENTATION-TRAJECTORIES

An ordinary and an equal-terminal trajectory each extend the 1693-point amalgam to 1729 points and retain a verified proper five-colouring at every computed prefix. In every re-solved step the new point sees all five colours of the preceding witness; the equal-terminal final graph has 10506 true unit edges.

可重放坐标与逐边证书

[原文](../phase-eleven/unit-distance/augmentation-trajectories.md)

### ML-UNIT-DISCONNECTED-825-BASE-COLOURS

An independently verified 825-colouring bank reduces the old-terminal equality gaps on disconnected triples to 79775 independent triples and 2657 edge-plus-isolate triples counted with terminal pairs. A shared solver batch adds 23 distinct verified base projections.

无求解器复算

[原文](../phase-eleven/unit-distance/shared-terminal-witnesses.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-TERNARY-CAYLEY-PLANE-HOMOMORPHISM-LINEAR-THREE

A loopless Cayley graph on F_3^d admits a plane unit-distance homomorphism, with nonadjacent vertices allowed to coincide, if and only if it admits a linear three-colouring.

解析充要条件

[原文](../phase-eleven/unit-distance/ternary-cayley-plane-homomorphisms.md)

### ML-UNIT-SHORT-ORDER-ABELIAN-CAYLEY-HOMOMORPHISMS

A finite abelian Cayley graph whose generator orders are 2, 3 or 4 admits a plane unit-distance homomorphism exactly when it is three-colourable. For generators of orders 2 or 4 the corresponding condition is bipartiteness. More generally triangle-and-square generation of the rational cycle space forces three colours in such a realization, and square generation forces two.

短环方向积分解析证明

[原文](../phase-eleven/unit-distance/short-cycle-cayley-homomorphisms.md)

## [MathLab 第十一期](../phase-eleven//README.md)

### ML-CAYLEY-NORM729-RANK-FOUR-SHARP-INDEPENDENCE

For the ternary heptagon norm-one Cayley graph, every loopless 81-point additive quotient has independence number at most thirteen, attained in exactly two of 143 rotation-Frobenius orbits. The full kernel census contains 9408 loopless quotients.

完整精确整数证书

[原文](../phase-eleven/cayley/norm-one-rank-four.md)

### ML-CAYLEY-NORM729-RANK-FOUR-SHARP-SEVEN-AND-LINEAR-NINE

The minimum ordinary chromatic number among the loopless additive quotients of the ternary heptagon norm-one graph of order at most 81 is exactly seven. An explicit seven-colouring pulls back to all 10206 edges of the original graph. Its additive chromatic number is exactly nine.

解析下界与全部逐边取等证书

[原文](../phase-eleven/cayley/norm-one-rank-four.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-DISCONNECTED-874-BASE-COLOURS

Extending the 825-colouring bank by forty-nine verified base projections reduces the disconnected triple equality gaps to 5458 independent triples and 263 edge-plus-isolate triples, counted with specified old terminal pairs.

无求解器整数复算

[原文](../phase-eleven/unit-distance/shared-terminal-witnesses.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-TWO-ATTACHMENTS-ALL-DISTINCT-PAIRS-SEPARABLE

In every localized at-most-two-point extension of the 1693-point amalgam, every distinct vertex pair can be assigned different colours in some proper five-colouring, at arbitrary terminal distance. The final nonadjacent double-attachment cases cover all 1432278 old pairs with 874 verified base colourings.

证明稿与独立整数穷查

[原文](../phase-eleven/unit-distance/old-pair-disconnected-double.md)

### ML-UNIT-DISCONNECTED-922-BASE-COLOURS

An independently checked 922-colouring bank leaves 545 independent and 49 edge-plus-isolate disconnected triple equality conditions unresolved by the bank, after all 250 sample conditions in the preceding batch obtained verified witnesses.

无求解器整数复算

[原文](../phase-eleven/unit-distance/shared-terminal-witnesses.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-HEPTAGON-THREE-POWER-DIRECTIONS

For every denominator layer M_h of the heptagon localization and integer m>=0, the displacements of length 3^(m/2) are exactly (sqrt(-3))^m times the unit steps of that layer. The 294 sqrt(3) directions at M3 and both common unit neighbours are explicit.

数域估值证明

[原文](../phase-eleven/unit-distance/sqrt-three-directions.md)

### ML-UNIT-SQRT-THREE-BASE-EQUALITY-AND-PUBLISHED-WITNESS-REPLAY

All 454 sqrt(3)-pairs of the 1693-point amalgam have verified equal-colour five-colourings in the 922-model bank. An independent exact replay confirms the published 33-vertex {1,sqrt(3)} witness with 81 unit edges, 32 longer edges and chromatic number exactly six.

新底图穷查与发表见证复算

[原文](../phase-eleven/unit-distance/sqrt-three-directions.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-ALL-TRIPLE-EXTENSIONS-OLD-DISTANCE-TWO-BOTH-RELATIONS

In every localized at-most-three-point extension of the 1693-point amalgam, every pair of old vertices at Euclidean distance two can be made equal in one proper five-colouring and different in another. The 984-model solver-free final replay leaves no disconnected-triple gaps.

证明稿与完整无求解器证书

[原文](../phase-eleven/unit-distance/three-old-terminals-complete.md)

### ML-UNIT-SQRT-THREE-ALL-ONE-POINT-BOTH-RELATIONS

In every localized at-most-one-point extension of the 1693-point amalgam, every pair at Euclidean distance sqrt(3) permits both colour relations in proper five-colourings. The remaining equal-colour cases cover 1245776 old-pair combinations and 10958 new-terminal combinations without a gap.

分母层归约与完整整数证书

[原文](../phase-eleven/unit-distance/sqrt-three-directions.md)

## [Vizing 与独立点复制](../phase-eleven/vizing/README.md)

### ML-VIZING-HEAWOOD-GAMMA-SIX

For every finite simple graph G of domination number six, gamma(G square Heawood) is at least 24. Equality is attained for six isolated vertices. Fano incidence inversion and the tight-column packing lemma close the remaining eight-slack placement.

证明稿

[原文](../phase-eleven/vizing/heawood-rank-six.md)

### ML-VIZING-TIGHT-COLUMN-ROW-PACKING

In any dominating placement in G square H, the rows supplied from neighboring columns to a tight column form a two-packing in G. All rows of a group of columns with pairwise common tight neighbors and with a tight neighbor of every column form a two-packing of size equal to the total column capacity.

证明稿

[原文](../phase-eleven/vizing/heawood-rank-six.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UD-THREE-POINT-LENGTH-TWO-NEW-MIDPOINT

Every three-point O[1/7] extension of the 1693-vertex seed with two new distance-two terminals and their midpoint allows both endpoint colour relations in ordinary five-colourings. The residual geometry consists of 31503 paths, verified against a bank of 984 checked base colourings.

证明稿

[原文](../phase-eleven/unit-distance/new-terminal-midpoints.md)

## [Vizing 与独立点复制](../phase-eleven/vizing/README.md)

### ML-VIZING-BALANCED-BIPARTITE-FOUR-PROJECTION

If every minimum dominating 4-set of a bipartite graph is split two and two, each independent minimum 4-set anchors an integral four-projection of every dominating placement against every partner. This proves the constant-one column-weight inequality.

证明稿

[原文](../phase-eleven/vizing/heawood-all-partners.md)

### ML-VIZING-HEAWOOD-ALL-PARTNERS

The Heawood graph satisfies Vizing's inequality against every finite simple partner, sharply. Each of its 21 minimum dominating sets can be prescribed as anchors in the weighted integral four-projection of every placement.

证明稿

[原文](../phase-eleven/vizing/heawood-all-partners.md)

### ML-VIZING-HEAWOOD-FALSE-TWIN-FAMILY

Every false-twin blow-up of Heawood outside a fixed minimum dominating set has domination number four, two-packing number two, and a weighted integral four-projection against every partner.

证明稿

[原文](../phase-eleven/vizing/heawood-all-partners.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-NO45-FIVE-GROUP-105-LIVE

If a distinct odd covering with no multiple of 45 has exactly five repeated folded groups over 10^7-smooth cofactors, modulus 105 must occur and its residue class uses live first digits in both the 3-adic and 5-adic coordinates.

证明稿

[原文](../phase-eleven/erdos-selfridge/no45-five-group-forced-mixed-labels.md)

### ML-ES-NO45-FIVE-GROUP-SECOND-ANCHOR

In the same setting, if the (11,1) folded group is absent, moduli 63, 175 and 525 all occur. The 5-adic first digits at 175 and 525 and the 3-adic first digit at 525 lie in the live branches.

证明稿

[原文](../phase-eleven/erdos-selfridge/no45-five-group-forced-mixed-labels.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UD-THREE-POINT-LENGTH-TWO-ALL-TERMINALS

In every O[1/7] extension of the 1693-vertex seed by at most three points, every pair at distance two admits both ordinary five-colour terminal relations. Thus any forced distance-two relation in this seed extension family requires at least four new points.

证明稿

[原文](../phase-eleven/unit-distance/three-point-terminal-closure.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-LOG-DELETIONS-LEFT-ROOT-GAP

For arbitrary fixed A and j, uniformly in 0 <= i <= A log k the j-th negative root from the left is simple and x(k,i,j)/k^2 = -1/[j(j+i/log k)] + O(1/log k). The adjacent root gap is k^2/[j(j+i/log k)^2 log k] + O(k^2/log^2 k), giving strict interlacing at any fixed number of leftmost gaps.

证明稿

[原文](../phase-eleven/gessel-lin-zeng/logarithmic-deletions-left-roots.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-ALL-COLUMNS-RIGHT-THETA-INTERLACING

For every fixed D > pi^2 and sufficiently large k, uniformly in all deletion counts 0 <= i <= k, the rightmost 1 + floor(sqrt((2k-i) log(k)/D)) roots are simple negative, and the corresponding rightmost adjacent-column gaps strictly interlace.

证明稿

[原文](../phase-eleven/gessel-lin-zeng/all-columns-theta-interlacing.md)

### ML-GLZ-ALL-COLUMNS-RIGHT-SHARP-ROOT-SHIFT

In the common rightmost theta range c sqrt(k) <= j <= floor(sqrt((2k-i) log(k)/D)), adjacent columns have rightmost same-index root difference asymptotic to |g(i,j)|/j, uniformly in the deletion count, for a fixed positive c and D > pi^2.

证明稿

[原文](../phase-eleven/gessel-lin-zeng/all-columns-theta-interlacing.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-NO45-FIVE-GROUP-FINITE-WINDOW

In the five-group reduction, all repeated groups lie in d <= 10703, P+(d) <= 5003 and j <= 7. The only depth-seven group is (7,7), which forces ten pairwise disjoint pure ternary classes.

证明稿

[原文](../phase-eleven/erdos-selfridge/no45-five-group-finite-window.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-NO45-SIX-FOLDED-GROUPS

A distinct odd cover with no modulus divisible by 45 must contain at least six distinct folded pairs (d,j), d>1, gcd(d,30)=1, P+(d)<=10^7, j>=1, with at least two of 3^j d, 5^j d and 3*5^j d present. The proof enlarges the root matching family using the row restriction of modulus 15, and certifies all residual position profiles.

证明稿

[原文](../phase-eleven/erdos-selfridge/no45-six-folded-groups.md)

## [Schubert 第九至第十二个正 Jacobi 节点](../phase-eleven/jacobi-higher-positive-nodes/README.md)

### ML-SCHUBERT-TWO-LONG-ALL-ANGLES-THROUGH-544

The weighted two-long-column Schubert family with arbitrarily many columns of heights one and two has n simple negative Z-roots for every rank n <= 544, all admissible heights and all independent finite nonnegative column weights. For ranks 513 through 544 the integer verifier proves all mixed signs at every positive node.

证明稿

[原文](../phase-eleven/jacobi-higher-positive-nodes/schubert/finite-all-angular.md)

## [满高双列与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-FULL-HEIGHT-SELECTION-GAMMA-SIMPLE

For all ranks and every nonempty selected full-height column set, its Motzkin-rook gamma polynomial after division by y has floor(n/2)-1 simple negative zeros. The same applies to size-weight mixtures whose size generating polynomial has all zeros in [-1,0], including a required full-height column and optional weights at least one or zero.

证明稿

[原文](../phase-eleven/full-height-columns/schubert/selected-column-gamma-roots.md)

### ML-SCHUBERT-POSITIVE-TIMES-RANK-INTERLACING

For every fixed number h of positive interior times of a Motzkin excursion, the gamma polynomials for this conditioned path count after division by y strictly alternate across consecutive admissible ranks whenever both are nonconstant.

证明稿

[原文](../phase-eleven/full-height-columns/schubert/selected-column-gamma-roots.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UD-REFLECTION-THREE-TERMINAL-IMPLICATION

If ordinary five-colourings of a finite unit-distance graph satisfy c(u)=c(v) implies c(w)=c(u), and an isometry preserving the unordered pair u,v moves w by unit distance, the two isometric copies force u,v to differ. Exact cyclotomic criteria handle endpoint distances 2 and sqrt(3), which connect to the frozen two-distance witnesses.

证明稿

[原文](../phase-eleven/unit-distance/reflection-three-terminal-lemma.md)

## [满高双列与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-FULL-HEIGHT-ALL-RANKS-ALL-WEIGHTS

At every positive rank n, any number of full-height Schubert columns with arbitrary shared finite nonnegative selected-column-set weights and empty-set weight one gives a Z-polynomial with n simple negative zeros.

证明稿

[原文](../phase-eleven/full-height-columns/schubert/full-height-gamma-interlacing.md)

### ML-SCHUBERT-FULL-HEIGHT-COMMON-EMPTY-BOARD-INTERLACER

At each rank all feasible nonempty selected full-height column gamma contributions, after division by their mandatory factor y, strictly interlace the empty-board gamma polynomial. Every nonzero nonnegative mixture retains this common strict interlacing.

证明稿

[原文](../phase-eleven/full-height-columns/schubert/full-height-gamma-interlacing.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-LINEAR-DELETION-INTERIOR-INTERLACING

For any closed deletion-ratio interval inside (0,sqrt(3)-1), there is a fixed negative interval independent of rank on which the equiweighted columns have Theta(k) simple negative roots and all adjacent-column gaps in the interval strictly interlace. This follows uniformly from the two-wave asymptotic and its first derivative.

证明稿

[原文](../phase-eleven/gessel-lin-zeng/interior-deletion-saddle.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UDG-OUTSIDE-LAYER-CONTACT-SHARP-BOUND

For every integer h>=1, any complex point outside M_(h+1) has at most 2h+1 unit neighbours in M_h, and equality is attained by a fixed exterior norm-43 center at every layer.

证明稿

[原文](../phase-eleven/unit-distance/outside-layer-contact-bound.md)

### ML-UDG-OUTSIDE-M3-TRIPLE-CONTACT-SHAPES

Any center outside M_3 with three or more M_2 contacts has a diametric pair if its denominator has a prime over 2; otherwise its contacts lie on a five-position delta rotation arc or a three-position delta-squared arc.

证明稿

[原文](../phase-eleven/unit-distance/outside-layer-contact-bound.md)

## [Schubert 第九至第十二个正 Jacobi 节点](../phase-eleven/jacobi-higher-positive-nodes/README.md)

### ML-SCHUBERT-DOUBLE-LONG-NODE-13

The thirteenth positive Jacobi node has strict outward signs for every present mixed group of 1^p,2^q,H,K at all admissible ranks, heights and finite nonnegative column weights. Four interval certificates and exact integers provide the bridge to rank 544.

精确复算

[原文](../phase-eleven/jacobi-higher-positive-nodes/schubert/further-positive-nodes.md)

## [四次 Cayley 染色与全秩高度证书](../phase-eleven/quartic-colouring/README.md)

### ML-CAYLEY-QUADRATIC-PENCIL-FIVE-BOUND

The sharp five-coordinate pencil normal form extends from odd fields of size at least seven to every odd field, including F_3 and F_5. The rank-three exclusion follows from an elementary argument on isotropic lines.

证明稿

[原文](../phase-eleven/quartic-colouring/cayley/sharp-five-form-quadratic-pencils.md)

### ML-CAYLEY-QUINTIC-IRREDUCIBLE-FIVE-VARIABLE-DIFFERENCE

For a quartic norm of the sharp five-coordinate pencil, the minimum ambient dimension of a genuine centered difference is six in characteristic three and five in all other odd characteristics. In characteristic three a realizing step necessarily annihilates the five essential forms, even for an arbitrary colouring.

证明稿

[原文](../phase-eleven/quartic-colouring/cayley/sharp-five-form-quadratic-pencils.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-NO45-SIX-GROUP-TERNARY-SHAPE

An odd distinct cover with no modulus divisible by 45 and exactly six repeated folded groups has actual 3, 5, 9 and 27 classes, with the pure ternary classes pairwise disjoint. If 9 and 27 occupy separate live branches, modulus 15 occurs, occupies the 27 branch and uses a fifth digit different from modulus 5.

精确复算

[原文](../phase-eleven/erdos-selfridge/no45-six-group-ternary-shape.md)

### ML-ES-NO45-MISSING-5-OR-15-GROUP-BOUNDS

With no modulus divisible by 45, absence of literal modulus 5 forces at least seven repeated folded groups, or at least nine when 15 is absent as well. For exactly seven and no 5, the 9 and 27 classes are in the same live branch and 15 is in the other.

精确复算

[原文](../phase-eleven/erdos-selfridge/no45-six-group-ternary-shape.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UDG-PLANAR-THREE-POINT-FIVE-COLOURING

The induced unit-distance graph obtained by adjoining at most three arbitrary planar points to the exact 1693-point seed always has chromatic number five.

精确复算

[原文](../phase-eleven/unit-distance/planar-three-point-closure.md)

### ML-UDG-PLANAR-THREE-POINT-OLD-TERMINALS

For at most three arbitrary planar additions to the 1693-point seed, each old pair at distance two has both color relations in separate proper five-colorings. For at most two additions every distinct old pair has a proper five-coloring separating it.

精确复算

[原文](../phase-eleven/unit-distance/planar-three-point-closure.md)

### ML-UDG-SEED-EXTERIOR-THREE-CIRCLE-CONTACTS

Exactly fourteen centers outside M_3 have at least three contacts with the 1693-point seed, each with exactly three. Their induced unit graph has two edges and they have no unit edges to the 11832 three-contact candidate positions in M_3 off the seed.

精确复算

[原文](../phase-eleven/unit-distance/planar-three-point-closure.md)

## [四次 Cayley 染色与全秩高度证书](../phase-eleven/quartic-colouring/README.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UDG-CRITICAL-FIELD-ESCAPE-7-10

For any conjugation-stable K contained in C, a vertex-minimal non-five-colorable planar unit-distance graph whose K-induced subgraph is five-colorable has at least seven non-K vertices. With six colors the corresponding lower bound is ten.

证明稿

[原文](../phase-eleven/unit-distance/field-escape-degree-bound.md)

### ML-UDG-MINIMUM-ORDER-MINIMUM-DEGREE-3-4

The minimum orders of planar unit-distance graphs of minimum degree at least three and at least four are six and nine. The only six-vertex case at minimum degree three is the triangular prism, and every nine-vertex case at minimum degree four is four-regular.

证明稿

[原文](../phase-eleven/unit-distance/field-escape-degree-bound.md)

### ML-UDG-OUTSIDE-PRISM-COMMON-QUADRATIC-EXTENSION

For a conjugation-stable field K containing sqrt(-3), an exterior unit triangular prism whose vertices each meet two K unit contacts lies in a common quadratic extension. Explicit six- and nine-vertex configurations over K(sqrt(6)) attain the corresponding geometric minimum-degree orders for the heptagonal field.

证明稿

[原文](../phase-eleven/unit-distance/field-escape-degree-bound.md)

## [满高双列与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-FULL-HEIGHT-SELECTION-ROOT-ORDER

For every fixed rank, the roots of the stripped full-height selected-set gamma contributions strictly increase coordinatewise with selection size, one per common consecutive empty-board gap.

证明稿

[原文](../phase-eleven/full-height-columns/schubert/full-height-root-monotonicity.md)

### ML-SCHUBERT-FULL-HEIGHT-COLUMN-WEIGHT-ROOT-MOTION

For arbitrary full-height Schubert board widths and ranks at least two, each gamma root has positive derivative in any independent finite nonnegative column weight, with the right derivative at zero. Both reciprocal branches of noncentral Z roots move away from -1. The comparison extends to distinct selection-size weight sequences ordered by all two-by-two minors.

证明稿

[原文](../phase-eleven/full-height-columns/schubert/full-height-root-monotonicity.md)

## [MathLab 第十一期](../phase-eleven//README.md)

## [Vizing 与独立点复制](../phase-eleven/vizing/README.md)

### ML-VIZING-EDGE-COVERING-NEIGHBOURHOODS-INTEGER-PROJECTION

If the closed neighborhoods of a minimum dominating set X cover all edges of F, then every domination placement in F square H supports |X| integral dominating projections with pointwise column capacities. With X independent, each designated anchor is retained. The weighted inequality is sharp for edgeless H.

证明稿

[原文](../phase-eleven/vizing/neighbourhood-edge-cover-projections.md)

### ML-VIZING-MULTI-INCIDENCE-PACKING-FRACTIONAL-GAP

The complete pair-incidence family with two vertices per pair has domination number k and two-packing number ceil(k/2). Adjoining one vertex adjacent to all original points preserves both and yields fractional domination number (k+1)/2 for k>=3, while retaining sharp k integral projections.

证明稿

[原文](../phase-eleven/vizing/neighbourhood-edge-cover-projections.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UDG-SEVEN-EXTERIOR-MOSER-NORMAL-FORM

With exactly seven exterior vertices in a vertex-minimal non-five-colorable planar unit graph whose conjugation-stable field part is five-colorable, the exterior vertices form a Moser spindle and every one has two field neighbours using a common pair of colours. When the field contains sqrt(-3) but not sqrt(33) their common quadratic extension is K(sqrt(33)).

精确复算

[原文](../phase-eleven/unit-distance/seven-outside-moser-reduction.md)

### ML-UDG-SEED-SEVEN-PLANAR-ADDITIONS-FIELD-REDUCTION

Any non-five-colorable extension of the fixed 1693-vertex seed by at most seven arbitrary planar points remains non-five-colorable after deleting additions outside K=Q(zeta_42). An exact reduction modulo 11 excludes every old contact-pair chord required by an exterior Moser spindle.

精确复算

[原文](../phase-eleven/unit-distance/seven-outside-moser-reduction.md)

### ML-UDG-MOSER-PRECOLOURED-SEVEN-EXTERIOR-EXAMPLE

An explicit 14-anchor configuration over Q(sqrt(-3),sqrt(5),sqrt(37)) with a proper two-color precolouring prevents its seven exterior Moser points from being extended to five colours, realizing the seven-point common-list obstruction geometrically.

证明稿

[原文](../phase-eleven/unit-distance/seven-outside-moser-reduction.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UDG-REFLECTED-SEEDS-EXPLICIT-SIX-COLOUR-UPPER

Two explicitly coordinated reflected amalgams of the 1693-point seed have orders 3133 and 3135 and 20405 and 20385 unit edges. Both contain the five-colour seed and admit verified six-colourings. Their exact chromatic numbers are unresolved.

精确复算

[原文](../phase-eleven/unit-distance/reflected-seed-amalgam-candidates.md)

## [Vizing 与独立点复制](../phase-eleven/vizing/README.md)

### ML-VIZING-EDGE-COVER-FAIR-RECEPTION-CONNECTED-SEPARATION

For each t>=0 a connected 11+2t vertex graph supports the anchored integral projection criterion and has gamma=t+3, fair reception and independence domination numbers t+2, and two-packing number t+1. The criterion and the equality fair reception criterion are incomparable.

证明稿

[原文](../phase-eleven/vizing/connected-fair-reception-separation.md)

### ML-VIZING-NO-EQUAL-GAMMA-TYPE-X-SUPERGRAPH

The same connected graph family admits no spanning Type X supergraph of the same domination number, by forbidden edges from near-dominating sets and the diameter-two core.

证明稿

[原文](../phase-eleven/vizing/connected-fair-reception-separation.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UDG-EXTERIOR-DOUBLE-CONTACT-FIELD-CLASSIFICATION

For the exact 1693-point seed, K outside M_3 has precisely 6368 points with two unit contacts and 14 points with three. Sixteen complete-splitting primes and exact trace inversion certify the census and all contact coordinates.

精确复算

[原文](../phase-eleven/unit-distance/double-contact-field-classification.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UDG-PLANAR-FOUR-POINT-M3-REDUCTION

Any non-five-colorable extension of the 1693-point seed by at most four arbitrary planar points remains non-five-colorable when restricted to the added points in M_3. None of the 40484 exterior star choices satisfies the minimum-degree-five conditions.

精确复算

[原文](../phase-eleven/unit-distance/planar-four-point-reduction.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UDG-PLANAR-FOUR-POINT-OLD-DEGREE-TWO-CLOSURE

The exact 1693-point seed admits a five-colouring after adjoining up to four arbitrary planar points whenever one addition has at most two old unit neighbours. All 111306 locally eligible star-centred configurations have explicit five-colouring extensions.

精确复算

[原文](../phase-eleven/unit-distance/local-four-star-centres.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UDG-INDEPENDENT-FOUR-PLANAR-ATTACHMENTS

The 1693-vertex seed remains five-chromatic after adjoining at most four mutually nonadjacent arbitrary planar points. The local reduction and complete reverse set-cover search over 2744 high-contact sites have zero obstructions.

精确复算

[原文](../phase-eleven/unit-distance/independent-four-attachments.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UDG-CONNECTED-FOUR-PLANAR-ATTACHMENTS

The 1693-vertex seed remains five-chromatic after adjoining four arbitrary planar points inducing a connected unit-distance graph. Every one of 2528677 remaining local minimum-degree configurations extends one of the 984 verified base five-colourings.

精确复算

[原文](../phase-eleven/unit-distance/connected-four-plane-attachments.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UDG-PLANAR-FOUR-POINT-FIVE-COLOURING

Adjoining any set of at most four arbitrary planar points to the exact 1693-vertex seed produces a unit-distance graph of chromatic number five. A non-five-colourable extension of this seed requires at least five added vertices.

精确复算

[原文](../phase-eleven/unit-distance/planar-four-point-closure.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UDG-DEGREE-FOUR-TEN-VERTICES-REGULAR

Every induced planar unit-distance graph on ten vertices of minimum degree at least four is four-regular and four-choosable.

证明稿

[原文](../phase-eleven/unit-distance/small-extensions-circle-intersections.md)

### ML-UDG-TEN-POINT-PLANAR-EXTENSIONS-FINITE-BOOTSTRAP

For any fixed plane unit-distance base with a specified family of allowed five-colourings, every inclusion-minimal obstruction involving at most ten new points is generated within seven rounds of unit-circle intersections from the old points. Over a conjugation-stable K containing sqrt(-3), the field degree is at most 2^s for s added points.

证明稿

[原文](../phase-eleven/unit-distance/small-extensions-circle-intersections.md)

### ML-UDG-FIVE-ATTACHMENTS-ONE-OLD-CONTACT-GEOMETRY

For five-point obstructions of the 1693-point seed, at most one added point has one old contact and it is adjacent to all four other additions. Its finite locations are determined by the leaf path types, or by 9186218 fixed old-point/four-contact-leaf pairs when the four leaves are independent.

证明稿

[原文](../phase-eleven/unit-distance/small-extensions-circle-intersections.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UDG-PINNED-TRIPLE-INDEPENDENT-FOURTH-OLD-EQUALITY

For the recorded independent triple on the 1693-vertex seed and length-two old terminals 980 and 1006, every fourth arbitrary planar point independent of the triple permits a proper five-colouring making the old terminals equal. The full 285-site list is covered by 114 distinct verified base colourings.

精确复算

[原文](../phase-eleven/unit-distance/pinned-four-terminal-closure.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-ALL-INTERIOR-RATIOS-FIXED-INTERVAL

For every compact interval of deletion ratios i/k inside (0,1), all equiweighted columns have Theta(k) simple negative roots on a fixed negative interval, uniformly for large k. Every full gap of a base column in the interval contains exactly one simple zero of the next column.

Exact time-wave representation and hyperbolic-coordinate rectangular marking contour, with uniform exponential losses off the conjugate saddle neighborhoods and Cauchy control of the normalized derivative error.

[原文](../phase-eleven/gessel-lin-zeng/interior-deletion-all-ratios.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-INTERIOR-RATIOS-ORIGIN-SIDE-INTERLACING

For every compact interval for i/k in (0,1), there is a fixed interval [-exp(-V0),0) containing Theta(k) simple negative roots and no multiple roots, with every adjacent-column gap wholly inside the interval strictly interlacing. The phase count is -N Im(Psi_plus(V0))/pi+O(1), with the overlap anchored by phase -pi(j+1/2)+o(1) at the j-th root from zero.

Uniform moving-window beta and conjugate saddle transfer, a quantitative gap to secondary time poles, and exact agreement of the saddle shift and theta normalization constants.

[原文](../phase-eleven/gessel-lin-zeng/interior-deletion-right-half-interval.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UD-1693-FIVE-POINT-SINGLE-OLD-STAR

For the exact 1693-vertex heptagonal unit-distance seed, adjoining an arbitrary planar induced four-leaf star whose hub has exactly one seed neighbour always gives a graph of chromatic number five.

Degree reduction and valuation/chord classification of a single-old-contact star centre, followed by complete exact checking of 57,197 independent stars against 984 verified five-colourings of the seed.

[原文](../phase-eleven/unit-distance/five-point-single-old-star.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-NO45-SIX-SAME-TERNARY-BRANCH-AND-ACTUAL15

If an odd distinct covering has no modulus divisible by 45 and exactly six folded repeated groups, its 9 and 27 classes lie in the same live ternary first-digit branch, and an actual modulus 15 class uses a live ternary first digit and a quinary first digit different from the modulus 5 class.

Adaptive second-digit absorption of the heaviest deep label, prime-overlap bounds and exact exhaustion of four labelled root-matching templates with guarded numerical replay.

[原文](../phase-eleven/erdos-selfridge/no45-six-group-root-obstructions.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UD-1693-FIVE-POINT-LOW-OLD-DEGREE-CLOSURE

Every planar extension by at most five points of the exact 1693-vertex unit-distance seed is five-colourable if some added point has at most one seed neighbour. Any five-vertex obstruction to five-colouring must be contained in the exact 38,059 positions with at least two seed neighbours.

Minimum-degree reduction, exact diameter, square-root-three and equilateral reconstruction of the four possible nonindependent leaf graphs, and complete checked positive list-colour support.

[原文](../phase-eleven/unit-distance/five-point-single-old-closure.md)

## [满高双列与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-PENULTIMATE-SELECTED-GAMMA-ROOTS

At every admissible rank, the gamma contribution of a specified m-element column set of common height n-2, divided by y, has floor(n/2)-1 simple negative roots. Its j-th increasing root is strictly less than the (j+1)-st root of the empty-board gamma polynomial, and the continuous nonnegative pencil in its Laguerre transfer has pairwise strict alternation.

Exact last-row Chebyshev factorization, Laguerre residue signs and strict real-rootedness through a positive diagonal multiplier.

[原文](../phase-eleven/full-height-columns/schubert/penultimate-selected-column-gamma-roots.md)

## [满高双列与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-TWO-PENULTIMATE-WEIGHTED-ALL-RANK

At every rank, boards with at most two columns of height n-2 and arbitrarily many of height n-1 have n simple negative Z-roots for arbitrary nonnegative selection-set weights and empty weight one. The same holds when the feasible active selections consisting entirely of penultimate-height columns have size 1, 2 or n-2.

First-kind Chebyshev transfer and a concave quadratic evaluated throughout the true Jacobi node range, plus an elementary excursion identity at maximal occupancy.

[原文](../phase-eleven/full-height-columns/schubert/penultimate-two-column-node-signs.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UD-1693-FIVE-POINT-THIRD-LAYER-REDUCTION

If an arbitrary planar extension by at most five points of the exact 1693-vertex unit-distance seed is not five-colourable, exactly five added points lie in M_3 and each has at least two seed neighbours. The remaining finite pool contains 31,677 positions.

Independent modular and exact cyclotomic reconstruction of exterior edges, monotone degree peeling, complete rooted five-point enumeration, and positive five-colouring witnesses for the seven qualifying exterior configurations.

[原文](../phase-eleven/unit-distance/planar-five-point-reduction.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-NO45-SIX-FIFTEEN-LONG-BRANCH

In the no-45 odd distinct covering case with exactly six folded repetition groups, the actual modulus 15 class must use the live ternary branch not containing the modulus 9 or 27 classes.

Absorption of each shallow repeated prime label at its own distortion stage, a monotone tail-probability discount and joint depth-two avoidance, followed by exact rational comparison of all root matching envelopes.

[原文](../phase-eleven/erdos-selfridge/no45-six-group-fifteen-long-branch.md)

## [Vizing 与独立点复制](../phase-eleven/vizing/README.md)

### ML-VIZING-FIXED-ROW-PROJECTION-SHARP-CLIQUE-BLOWUP

For the rule fixing one label per row and displaying all labels in any column of capacity at least k, universal integral k-projection is equivalent to no colour class being externally dominable by fewer than k vertices. For all base graphs of domination number k>=3 the sharp universal clique-blowup multiplicity for this rule is k, with C_(3k-2) as the lower witness.

Direct support of missing labels, a converse using depth-two stars, and a sharp exact cycle-incidence argument.

[原文](../phase-eleven/vizing/fixed-row-projections-and-clique-blowups.md)

### ML-VIZING-ALL-RANK-TWO-PRESCRIBED-DOMINATING-PAIR

Every graph F of domination number two admits an integral two-projection for every Cartesian partner and dominating placement, with both anchors prescribed as any minimum dominating pair, and with the capacity inequality in each individual column.

Pin two opposite vertices in a cut of the complement so that every vertex has an opposite neighbour and apply the fixed-row criterion.

[原文](../phase-eleven/vizing/fixed-row-projections-and-clique-blowups.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-NO45-SIX-FIVE-PRIME-ONE-DEPTH-SATURATION

The no-45 case with exactly six folded repetition groups forces five first-level prime-cofactor groups and one deeper group. The deeper group has all three actual moduli. Both actual moduli 25 and 75 share a first quinary digit with the two deep quinary labels and forbid distinct second digits, neither used by the deep labels. The marked deep label shares the same live ternary branch as modulus 75.

The absorbed prime-stage and prime-union bounds jointly eliminate eleven exact root matching templates. The one remaining template forces joint saturation of the depth-two child restrictions.

[原文](../phase-eleven/erdos-selfridge/no45-six-group-shallow-deep-frontier.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-NO45-SEVEN-FOLDED-GROUPS

An odd distinct covering with no actual multiple-of-45 modulus must have at least seven folded groups (d,j), d>1, gcd(d,30)=1, P+(d)<=10^7 and j>=1, in which at least two of 3^j d, 5^j d and 3*5^j d occur.

Complete six-group elimination. For its final template, deduct exact prefix losses from the distortion suffix budget and use exact low-product distribution before 187 double-mark root assignments are exhausted.

[原文](../phase-eleven/erdos-selfridge/no45-final-deep-case.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UD-1693-PINNED-FIVE-TERMINAL-INDEPENDENT-CLOSURE

The exact 1693-vertex seed with the three specified hard independent attachments still admits a five-colouring that identifies distance-two terminals 980 and 1006 after any two further mutually independent planar attachments that avoid unit adjacency to all three fixed attachments.

Exact all-plane five-contact reduction, normalized and checked equal-terminal five-colouring witnesses, and independent exhaustive pair-support verification over 3,682,947 eligible pairs.

[原文](../phase-eleven/unit-distance/pinned-five-terminal-closure.md)

## [满高双列与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-PENULTIMATE-NEAR-MAXIMAL-NODE-SIGNS

For every rank n and a feasible selected column set of common height n-2, the stripped gamma contribution strictly interlaces the empty board whenever m >= 3(n-2)/4 or m=n-3. Nonnegative weighted mixtures with unrestricted selected sets containing a full-height column, and with other supported selection sizes 1 or 2, retain n simple negative Z-roots.

Decomposition by positive interior times and exact Jacobi node bounds through normalized falling Euler operators and descending Gegenbauer energy.

[原文](../phase-eleven/full-height-columns/schubert/penultimate-near-maximal-selection.md)

## [满高双列与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-PENULTIMATE-THREE-AND-FOUR-ALL-RANK

For every rank n and either feasible selection size m=3 or m=4, the gamma contribution of a specified column set of common height n-2 divided by y strictly interlaces the empty board. Along with the one- and two-column signs this proves all-rank simple negative Z-roots for arbitrary full-height width and at most four penultimate columns, under arbitrary nonnegative selection-set weights.

Exact Jacobi differential reduction, certified angular separation of the first and remaining nodes, tensor coefficient positivity and a finite Cauchy index check.

[原文](../phase-eleven/full-height-columns/schubert/penultimate-three-four-node-signs.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UD-1693-PINNED-FIVE-NO-FIXED-CONTACT-CLOSURE

Adding up to two further arbitrary planar points with no unit edge to the fixed independent triple always permits a five-colouring of the 1693-vertex seed keeping distance-two terminals 980 and 1006 equal, including when the new two points are adjacent.

Degree reduction and exact all-plane contact pool, with 18,121 eligible edges checked against 115 verified equal-terminal seed colourings.

[原文](../phase-eleven/unit-distance/pinned-adjacent-terminal-closure.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UD-1693-PINNED-FIVE-UNRESTRICTED-EQUAL-TERMINALS

The exact 1693-vertex planar unit-distance seed with the three specified hard independent attachments admits an equal-terminal five-colouring for terminals 980 and 1006 after adding any at most two planar points, regardless of their induced edges.

Degree reduction against the fixed triple, a complete exact circle and contact census and all-site list-colour verification with 115 positive seed witnesses.

[原文](../phase-eleven/unit-distance/pinned-five-unrestricted-terminal-closure.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-NO45-NO5-NINE-AND-NO5NO15-ELEVEN

Without a multiple-of-45 modulus and without actual modulus 5, an odd distinct covering requires at least nine folded groups. With at most ten groups the actual classes 9 and 27 lie in the same live ternary branch and the actual class of modulus 15 lies on the opposite live branch. If modulus 15 is also absent the lower bound is eleven.

Four pure ternary geometries and adaptive five-position matching averaged with exact stage-local discounts.

[原文](../phase-eleven/erdos-selfridge/no45-without-five-nine-groups.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-NO45-NO5-TEN-FOLDED-GROUPS

An odd distinct covering without a modulus divisible by 45 and without actual modulus 5 requires at least ten folded repetition groups.

An extra absorbed-stage discount at divisor count three brings every nine-group template below the required repair mass.

[原文](../phase-eleven/erdos-selfridge/no45-without-five-ten-groups.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-NO45-NO5-ELEVEN-FOLDED-GROUPS

An odd distinct covering with no modulus divisible by 45 and without actual modulus 5 requires at least eleven folded repetition groups.

Exact integration over the eligible small divisor-count states up to twelve and an affine comparison covering every ten-group template.

[原文](../phase-eleven/erdos-selfridge/no45-without-five-eleven-groups.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-NO45-NO5-NO15-FIFTEEN-FOLDED-GROUPS

In an odd distinct covering with no actual multiple-of-45 modulus and neither actual modulus 5 nor actual modulus 15, at least fifteen folded repetition groups must occur.

Exact average of 20 permissible quinary placements and multi-state distortion reductions certifies all four ternary shapes at budget fourteen.

[原文](../phase-eleven/erdos-selfridge/no45-without-five-fifteen-fifteen-groups.md)

## [满高双列与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-PENULTIMATE-EFFECTIVE-DENSITY

For N=n-2 and m selected columns of common height n-2, the stripped gamma polynomial strictly interlaces the empty board whenever m^5 >= 16000 N^4. For any fixed density floor delta>0, the explicit rank floor 2+ceil(16000 delta^(-5)) covers all m>=delta N.

Finite Gegenbauer transfer and binomial coupling, together with a uniform zero-return tail at actual Jacobi nodes.

[原文](../phase-eleven/full-height-columns/schubert/penultimate-effective-density.md)

## [满高双列与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-PENULTIMATE-FIVE-AND-SIX-ALL-RANK

For either selection cardinality m=5 or 6 and every feasible rank, the stripped gamma contribution of m specified penultimate-height columns strictly interlaces the empty board. Consequently arbitrary full-height width with at most six penultimate-height columns gives n simple negative weighted Z-roots.

A narrow explicit first-node Bessel interval, positive exact angular coefficient bands and finite exact Sturm–Cauchy comparison.

[原文](../phase-eleven/full-height-columns/schubert/penultimate-five-six-node-signs.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UD-1693-FIVE-DISCONNECTED-TWO-OLD-CLOSURE

For the exact 1693-vertex seed, a planar extension by at most five vertices has chromatic number five whenever its induced new graph is disconnected and some added point has at most two seed neighbours.

Minimum-degree and module reduction followed by an exact census of 111306 four-point components and verified five-colour support against all 2744 possible isolated blockers.

[原文](../phase-eleven/unit-distance/five-point-disconnected-two-old-closure.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-NO45-SEVEN-EIGHT-ROOT-GEOMETRY

With no modulus divisible by 45 and at most eight folded repetition groups, actual moduli 3,5,9,15,27 exist, the three pure ternary classes are disjoint, moduli 5 and 15 have distinct quinary first digits and 15 lies in a live ternary branch. At seven groups 9 and 27 share a branch and 15 lies on the other. At eight groups a split of 9 and 27 places 15 with 27.

Exact endpoint root geometry for 7 and 8 groups with the multi-count distortion discount and pure ternary caps.

[原文](../phase-eleven/erdos-selfridge/no45-seven-eight-root-shapes.md)

## [满高双列与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-PENULTIMATE-SEVEN-AND-EIGHT-ALL-RANK

For every feasible rank and m=7 or 8, the stripped gamma contribution of any specified m-element set of penultimate-height columns strictly interlaces the empty board. Arbitrarily many full-height columns with up to eight penultimate columns therefore give all simple negative weighted Z-roots.

Certified tight first Jacobi node interval from an exact terminating series, certified second and farther node intervals, and signed Euclidean remainders in small ranks.

[原文](../phase-eleven/full-height-columns/schubert/penultimate-seven-eight-node-signs.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UD-4437-DENSE-SEED-EXPLICIT-SIX-COLOURING

The exact 4437-vertex induced unit-distance graph obtained from the 1693-point seed by adding all 2744 at-least-five-contact sites has 33226 edges and an explicit verified six-colouring. It contains the seed and hence has chromatic number 5 or 6.

Exact norm geometry, a saved six-colour witness and per-edge positive verification.

[原文](../phase-eleven/unit-distance/dense-seed-4437.md)

## [满高双列与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-PENULTIMATE-NINE-AND-TEN-ALL-RANK

For every feasible rank and selected column-set size m=9 or 10, the stripped gamma contribution of specified penultimate-height columns strictly interlaces the empty board. Every finite nonnegative selection-set weighting with arbitrarily many full-height columns and at most ten penultimate columns therefore has n simple negative Z-roots.

Third-order real Jacobi-node enclosures from explicit series with positive Bernstein coefficients, and finite exact Cauchy indices.

[原文](../phase-eleven/full-height-columns/schubert/penultimate-nine-ten-node-signs.md)

## [满高双列与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-DOUBLE-NEAR-FULL-ALL-SHORT-WEIGHTS

所有秩中，两个高度分别属于 n−2、n−1 的正长列与任意多个高一、高二短列混合，在任意有限非负选列集权、空集权一时，整个 Z 有 n 个简单负根。

Motzkin 路径首回返生成式、Jacobi 节点的参数提升以及精确 Bernstein 正性。

[原文](../phase-eleven/full-height-columns/schubert/double-near-full-with-short-columns.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNITDIST-FIVE-ADDITIONS-THREE-OLD-REDUCTION

1693 点种子的任意五个新增平面点，只要其中至少一个对种子至多有二条单位边，扩展图的色数恰为五。因此潜在的五点阻碍全来自 11832 个种子旧度至少三的位置。

精确单位圆交点、各候选的色表 Hall 条件、逐边核验的种子着色和完整局部构型遍历。

[原文](../phase-eleven/unit-distance/five-point-three-old-reduction.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-NO45-SEVEN-SHALLOW-ANCHORS

无四十五倍模数且恰七个三标签折叠组的奇数互异覆盖中，21、35、105 全出现，33、55、165 中至少两个出现。

分段根匹配与首层素数覆盖的多计数扣减，四种反设均产生严格质量亏空。

[原文](../phase-eleven/erdos-selfridge/no45-seven-group-shallow-anchors.md)

## [满高双列与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-PENULTIMATE-EDGE-POLYNOMIAL

固定倒数第二行选列规模的节点多项式边缘极限有显式 Bessel 截断闭式；随选列规模增大，其每个固定 Bessel 根附近的简单根具有可显式给出的交替位移和二阶相对误差。

在真实节点求 Jacobi–Bessel 极限，经局部插值确定整体极限多项式，用 Bessel 矩和 Wronskian 化为截断闭式。

[原文](../phase-eleven/full-height-columns/schubert/penultimate-edge-polynomial.md)

## [满高双列与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-PENULTIMATE-ANGLE-CUBIC-DENSITY

当 m³≥8,000,000(n−2)² 时，任一 m 个倒数第二行高度指定选列的 gamma 贡献除以 y 严格交错空板。固定比例 δ 时，显式秩阈值至多 2+⌈8,000,000δ⁻³⌉。

带角向衰减的二项耦合、自由和正下界、既有回返尾估计。

[原文](../phase-eleven/full-height-columns/schubert/penultimate-effective-density-angle.md)

## [Vizing 与独立点复制](../phase-eleven/vizing/README.md)

### ML-VIZING-NONUNIFORM-CYCLE-POWER-CLIQUE-BLOWUP

设 k≥3、d≥1、n=(2d+1)(k−1)+1。C_n^d 的非均匀团扩张允许全搭档的预置行标签规则，恰当且仅当 k 整除 d，或每一个团的大小至少是 k。若 k 不整除 d，每团必须出现全部 k 个标签。

单点遗漏支配集的平衡计数迫使所有团同时单色或全标签，循环 Fourier 分解刻画单色方案的可能性。

[原文](../phase-eleven/vizing/nonuniform-blowups-of-cycle-powers.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNITDIST-BIPARTITE-TWO-LIST-SHARP-FIVE

任意平面单位距离底图的固定 k 染，k≥3，若至多五个新增点组成二分图且每点至多有 k−2 个旧邻，则必可延拓。六点可以达到不延拓，唯一障碍形状及全部失败名单均已刻画。

二核小图分类、两条三边路的端点排除和精确有理坐标。

[原文](../phase-eleven/unit-distance/bipartite-two-list-attachments.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNITDIST-ODD-INERT-LOCAL-NORM-ROTATION-SPECTRUM

奇剩余域未分歧二次扩张的局部范数一谱在导子一为显式归一负 Kloosterman 和，导子 m≥2 时绝对值至多 2/[(q+1)q^(floor(m/2)−1)]；在显式 CM 数域族的有限地方混合部分，统一下界可趋零。

迹-范数计数、同余层正交性、局部范数方程与弱逼近。

[原文](../phase-eleven/unit-distance/local-norm-rotation-spectrum.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-NO45-SEVEN-FORCES-DISJOINT-81-AND-DEEP-GROUP

没有四十五倍模数、恰七个三标签折叠组的奇数互异覆盖必出现与模 3、9、27 类均不交的模 81 类，且至少一个折叠组的深度大于等于二。

分开核验全浅和缺有效模 81 的有限形状，每一合法根匹配的质量约束用有理整数运算穷尽。

[原文](../phase-eleven/erdos-selfridge/no45-seven-groups-forces-81.md)

## [满高双列与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-PENULTIMATE-HALF-SELECTION

只要 ceil((n−2)/2)≤m≤n−2，每个 m 个倒数第二行高度的指定选列集剥离 gamma 在所有秩严格交错空板。配合已证小规模，n≤24 时满高和倒数第二行高度任意混排均有满秩个简单负 Z 根。

精确正时刻层展开、真节点九层前缀的统一 Bernstein 正性与下降阶乘尾吸收。

[原文](../phase-eleven/full-height-columns/schubert/penultimate-half-selection.md)

## [满高双列与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-PENULTIMATE-THIRD-SELECTION

倒数第二行高度的指定选列集只要有至少 ceil((n−2)/3) 列，剥离贡献即在所有秩严格交错空板。配合 m≤10，秩 35 以内的两种最高列可不限列数加权混排。

精确带符号层、下降阶乘吸收总变差、固定 Bernstein 前缀。

[原文](../phase-eleven/full-height-columns/schubert/penultimate-third-selection.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNITDIST-UP-TO-THREE-OLD-LIST-FLEXIBILITY

固定 1693 点种子，任意至多五个平面点的每点旧度至多三时，扩张仍恰需五色；若新增图二分，则六点也成立。

全平面恰三接触几何、相邻点的共同真五染名单、五点几何图的名单扩张。

[原文](../phase-eleven/unit-distance/three-old-list-flexibility.md)

### ML-UNITDIST-ALL-NONADJACENT-OLD-PAIRS-CAN-AGREE

1693 点种子的全部 1,422,096 个非邻点对分别都有使其同色的真五染，与已有异色自由合并给出两种关系。

在 984 份逐边核验模型上逐个完整非邻旧点对核验。

[原文](../phase-eleven/unit-distance/three-old-list-flexibility.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-NO45-SEVEN-TWO-DEEP-81-SHORT-25-75

无四十五倍模数且恰七个折叠组时，模 81 与模 9、27 同活枝，至少两组深度大于等于二。浅素数、浅合数、深层计数只能是 (4,0,3)、(4,1,2)、(5,0,2)，并强制模 25、75 同父，五进第二位相异。

直接构造素数后缀的正矩上界，重新核验所有根匹配并排除低深度与不同枝。

[原文](../phase-eleven/erdos-selfridge/no45-seven-group-saturated-deep.md)

## [满高双列与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-FULL-HEIGHT-ALL-FIRST-ROW-SHORTS

任意秩 n≥2 的棋盘 1^p,(n−1)^h 在任意有限非负选列集权、空集权一时，Z 有 n 个简单负根，并且每个非零强制第一行的剥离贡献严格交错空板。

全秩径向矩序控制较稀层，真节点统一 Bernstein 与快速衰减尾控制较密层。

[原文](../phase-eleven/full-height-columns/schubert/full-height-first-short-at-all-ranks.md)

### ML-SCHUBERT-ALL-RANKS-RADIAL-MOMENT-ORDER

在任一秩与每个实际正 Jacobi 节点，归一径向矩 ν_j=j(j+1)μ_j 从 j=1 起严格递增为正，且趋于 1/(1−U)。

尾端正项几何展开、中心节点界和有效的双端递推边界。

[原文](../phase-eleven/full-height-columns/schubert/full-height-first-short-at-all-ranks.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNITDIST-DISCONNECTED-FIVE-THREE-OLD-CONTACTS

1693 点底图任意不连通的五点平面扩张，若至少一个新增点对底图至多有三条单位边，则仍恰需五色。潜在断开五点障碍仅在 5426 个四接触起的位置。

带一个三接触点的三／四组件，实际旧五染位集和完全互补的精确反向检查。

[原文](../phase-eleven/unit-distance/five-point-disconnected-three-old-closure.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

## [满高双列与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-PENULTIMATE-QUARTER-SELECTION

倒数第二行高度的指定选列至少为 ceil((n−2)/4) 时，剥离 gamma 贡献在全部秩严格交错空板。配合 m≤10 阶段成果，秩 46 以内任意多两种最高列可加权混排。

真节点统一的三十三层 Bernstein 证书和带符号层的两次下降阶乘折减。

[原文](../phase-eleven/full-height-columns/schubert/penultimate-quarter-selection.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNITDIST-ACTIVE-1747-INDUCED-EXACT-FIVE

由 4437 候选取种子外 54 个活动位置构成、含九条新增内部单位边的 1747 点真实诱导单位图恰需五色。

逐边核对显式五色见证；五色下界来自固定子图。

[原文](../phase-eleven/unit-distance/dense-active-1747.md)

## [满高双列与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-FULL-HEIGHT-DENSE-ALL-SHORT-MASKS

1^p,2^q,(n−1)^h 棋盘上，含短列的指定选列集若选中至少 ceil((n−2)/2) 个满高列，则其可行物理列组剥离 gamma 严格交错空板。n≤15 可取消选列规模限制。

利用相邻三秩的回返层精确归并、统一 Bernstein 前缀与下降阶乘尾控制。

[原文](../phase-eleven/full-height-columns/schubert/full-height-dense-short-masks.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-NO45-AT-LEAST-EIGHT-FOLDED-GROUPS

任意无四十五倍模数的奇数互异覆盖，在 d>1、(d,30)=1、P⁺(d)≤10⁷、j≥1 的候选组 {3ʲd,5ʲd,3·5ʲd} 中，至少八组含有两个或以上实际模数。

先缩至七组的三个根模板，再按生存三进子节点数联合禁深层标签；逐匹配有理整数排尽六支，并在不使用平均剪枝时复核。

[原文](../phase-eleven/erdos-selfridge/no45-eight-folded-groups.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNITDIST-DENSE-INDUCED-1943-EXACT-FIVE

4437 点候选在指定 250 个新增位置的真实诱导图共有 1943 点、12,468 条单位边，恰需五色。

保留新增点真实边的增量选择及完整五染核验。

[原文](../phase-eleven/unit-distance/dense-induced-1943.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNITDIST-DENSE-INDUCED-3942-EXACT-FIVE

固定 1943 诱导图的五染可扩到指定 3942 点、27,689 边的真实诱导单位图，其色数恰五；4437 候选中其余 495 个位置均无法延拓这份固定五染。

固定颜色的逐点真实边延拓、全边回放和剩余位置逐个验证。

[原文](../phase-eleven/unit-distance/dense-induced-3942.md)

## [满高双列与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-PENULTIMATE-SPARSE-OUTER-NODE-MOMENTS

N=n−2，任意选列规模 m≥32，实际正节点只要 sqrt(1−x²)≤m/(18N)，纯倒数第二行的剥离贡献就严格向外。m≥72 时首节点必在其中。

带符号反向转移的正下降阶乘矩夹逼，真节点反向值的 Newton 差和精确二项卷积。

[原文](../phase-eleven/full-height-columns/schubert/penultimate-outer-node-moments.md)

## [满高双列与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-PENULTIMATE-FIFTH-SELECTION

任意秩中，指定倒数第二行高度的选列规模达到 ceil((n−2)/5)，剥离 gamma 即严格交错空板。连同 m≤10，秩 57 以内两种最高列可不限数量加权混排。

精确带符号层的角向权总变差和五块固定 Bernstein 前缀证书。

[原文](../phase-eleven/full-height-columns/schubert/penultimate-fifth-selection.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-NO45-EIGHT-GROUP-ROOT-ANCHORS

无 45 倍模数的奇数互异覆盖若恰八个折叠组，模 9 和 27 同活枝；若模 15 在该枝，则有效且不相交的模 81 类也同枝；模 21、35、105 全出现。

利用校准素数后缀矩对两类根部匹配及五个反设进行有理排除。

[原文](../phase-eleven/erdos-selfridge/no45-eight-group-anchors.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-JS-LINEAR-DELETION-FIXED-LEFT-ROOTS-SHARP-GAP

任一紧内部 i/k 比例下，固定左端序号 j 的 Jacobi–Stirling 下降根满足 x/k=−(1+a)/(ja)+o(1)，a log(1+1/a)=i/k。相邻列同序根差等于 1/[j a²(log(1+1/a)−1/(1+a))]+o(1)，故逐隙严格交错。

大正标记的 Gamma 复倾斜、非中心弧精确组合幂积控制、同圆系数协方差提取一阶位移。

[原文](../phase-eleven/gessel-lin-zeng/interior-deletion-leftmost-roots.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-NO45-EIGHT-FIFTEEN-LONG-BRANCH

无 45 倍模数的奇数互异覆盖若恰有八个折叠组，模 15 必位于不含模 9、27 的活三进枝。

四种必禁第二位几何的平均补量界，用有理数逐型排尽。

[原文](../phase-eleven/erdos-selfridge/no45-eight-group-fifteen-long.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNITDIST-THREE-OLD-DEGREE-TWO-FIVE-ATTACHMENTS

固定 1693 点种子，五点扩张若新增图最大度至多二且至少一个点的旧度至多三，则扩张恰需五色。

归约连通形状为 P5/C5 后，精确五圈与两臂路径的真五染位集完整验证。

[原文](../phase-eleven/unit-distance/five-point-mixed-degree-two-closure.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

## [满高双列与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-PENULTIMATE-OUTER-NODE-ONE-EIGHTH

对所有合法的倒数第二行选列规模 m，实际正节点 sqrt(1−x²)≤m/(8N) 时剥离 gamma 贡献严格向外。m≥31 时首节点必在该带。

精确方差替代反向正幂的最大幅度，结合二项卷积形成相对误差界。

[原文](../phase-eleven/full-height-columns/schubert/penultimate-outer-node-refinement.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-JS-LINEAR-DELETION-GROWING-LEFT-ROOTS

任意固定 η∈(0,1/3) 和内部紧线性删除比例，前 floor(k^η) 个左端根隙逐隙严格交错。同序根差一致为 (1+o(1))/(j a²[log(1+1/a)−1/(1+a)])。

移动 Γ 振幅归一、复倾斜的统一估计和带权同圆差分。

[原文](../phase-eleven/gessel-lin-zeng/interior-deletion-growing-left-roots.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-NO45-EIGHT-SHALLOW-ELEVEN-ANCHOR

无 45 倍模数且恰八个折叠组时，33、55、165 中至少两个实际出现。

第二层联合禁用的全深组估计与三种余型的有理覆盖亏空。

[原文](../phase-eleven/erdos-selfridge/no45-eight-group-second-anchor.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNITDIST-THREE-OLD-CENTRE-FOUR-NEW

固定 1693 点种子的五点扩张若某新增点恰接触三个旧点并接触其它四个新增点，则在所给分支中必可五染，包含所有混合五点四邻星心构型。

精确枚举全部 238144 个混合真构型并用真底模逐边补色；低旧度等其余部分已有定理。

[原文](../phase-eleven/unit-distance/five-point-three-old-four-neighbours.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNITDIST-THREE-OLD-STAR-TWO-SHARED

混合五点扩张最大新增度三，且按旧度三优先选出的代表星心恰三旧邻、第五点接两片星叶时，精确枚举的 391435 个全部可五染。

五点单位距离的双叶唯一交点和 984 份真底染的名单位集。

[原文](../phase-eleven/unit-distance/five-point-three-old-two-shared.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNITDIST-THREE-OLD-MAXIMUM-DEGREE-CENTRE-CLOSURE

固定 1693 点种子，潜在五点极小非五染扩张若有旧度三点，则每个具有最大新增度的新增点都至少有四条旧单位边。

连同四邻与双叶分支，单共享叶的 3798814 个实际构型均有真五染。

[原文](../phase-eleven/unit-distance/five-point-three-old-one-shared.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-JS-LINEAR-DELETION-SQUARE-ROOT-LEFT-ROOTS

在任意内部紧线性删除比例上，若 J_k(log k)²/sqrt(k)→0 且 J_k→∞，则前 J_k 个固定左端序根隙均有邻列严格交错，锐利同序根差统一为 (1+o(1))/(j a²[log(1+1/a)−1/(1+a)])。

独立控制复角的 Γ 振幅和相位，去掉粗弧限制，沿统一高斯同圆提取根差。

[原文](../phase-eleven/gessel-lin-zeng/interior-deletion-square-root-left-roots.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNITDIST-FIVE-MIXED-ALL-FOUR-NEIGHBOUR-CENTRES

给 1693 点种子任加五点，若至少一新点旧度至多三且新增图有一新点与另四点全相邻，则扩张恰需五色。

低／高旧度星心分支精确枚举，新增图的全部真单位边有一致底图五染。

[原文](../phase-eleven/unit-distance/five-point-mixed-four-neighbours-closure.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNITDIST-FIVE-MIXED-ALL-TWO-SHARED-STAR-CENTRES

五点扩张的新增图连通、最大度三并含旧度至多三点时，若按三旧接触优先选定的代表三星心之非邻点接两片星叶，则由 1693 底图扩张仍恰需五色。

第五坐标由两个单位圆交点唯一确定，高旧度分支 576841 构型全部有补色。

[原文](../phase-eleven/unit-distance/five-point-mixed-two-shared-closure.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-NO45-TERNARY-BRANCH-MASS-RESERVE

无四十五倍模数且有模 3 类时，满足三进帽插值条件的留空质量有随活枝质量变化的显式仿射下界；有效 81 与 9、27 分枝时余量至少 0.271060334。

对同一后缀逆推函数混合三种已经核验的头部初值律。

[原文](../phase-eleven/erdos-selfridge/no45-branch-mass-reserve.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNITDIST-FIVE-ADDITIONS-FOUR-OLD-REDUCTION

Any addition of up to five arbitrary plane points to the 1693-vertex base still has chromatic number five if some added point has at most three old unit neighbours. Every possible non-five-colourable five-point extension is contained in the 5,426 positions with at least four old unit contacts.

exact-exhaustion-with-structural-reduction

[原文](../phase-eleven/unit-distance/five-point-four-old-reduction.md)

## [满高双列与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-PENULTIMATE-SIXTH-SELECTION

For every rank, a prescribed selection of m penultimate-height columns has strictly interlacing stripped gamma once m is at least ceil((n-2)/6). For n at most 68 the two highest column heights may be mixed in arbitrary widths with arbitrary nonnegative selection-set weights.

exact-Bernstein-positivity-and-signed-tail-bounds

[原文](../phase-eleven/full-height-columns/schubert/penultimate-sixth-selection.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ERDOS-SELFRIDGE-NO45-EIGHT-EFFECTIVE-81

A hypothetical distinct odd cover avoiding multiples of 45 and having exactly eight folded groups must contain a modulus 81 class disjoint from the modulus 3, 9, and 27 classes.

exact-rational-and-integer-exhaustion

[原文](../phase-eleven/erdos-selfridge/no45-eight-group-ternary-depth.md)

## [四次 Cayley 染色与全秩高度证书](../phase-eleven/quartic-colouring/README.md)

### ML-CAYLEY-FILTERED-SIMULTANEOUS-TRANSLATION

For K-independent directions on a finite field of characteristic p, orbit totals zero and pairwise commuting differences characterize simultaneous polynomial primitives. The least degree is one beyond the maximum degree of the nonzero input differences.

filtered-binomial-Artin-Schreier-basis

[原文](../phase-eleven/quartic-colouring/cayley/translation-primitives-and-maximal-norms.md) · [v1 发行](https://doi.org/10.5281/zenodo.25118054)

### ML-CAYLEY-SHARP-MULTIAFFINE-CODIMENSION-TEST

On a K-affine subspace of codimension r, a polynomial that is multi-affine in some split linear coordinates vanishes identically if it vanishes on every K point and q>r+1. The field-size threshold is sharp in this class.

Frobenius-stable-leading-ideal

[原文](../phase-eleven/quartic-colouring/cayley/translation-primitives-and-maximal-norms.md)

### ML-CAYLEY-MAXIMAL-RANK-NORM-DIFFERENCE

For every extension degree d≥2, a zero-free affine norm of rank d-1 over q>2 with d at least p-1 is a directional difference only in kernel directions, except for quadratic extensions in characteristic two whose projected step is determined by the trace. For d<p-1 or q=2 every nonzero direction is allowed.

orbit-norm-expansion-and-sharp-affine-identity-test

[原文](../phase-eleven/quartic-colouring/cayley/translation-primitives-and-maximal-norms.md) · [v1 发行](https://doi.org/10.5281/zenodo.25118054)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-CRITICAL-LOG-LEFT-GAP

On compact linear deletion-ratio intervals and for any fixed C, the first C sqrt(k)/log k left-root gaps strictly interlace, with uniform same-index displacement (1+o(1))/(j a^2 f'(a)).

Gamma-MGF-Gaussian-tilt-and-complex-covariance

[原文](../phase-eleven/gessel-lin-zeng/interior-deletion-critical-log-left-roots.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ERDOS-SELFRIDGE-NO45-EIGHT-81-WITH-9-27

A hypothetical distinct odd cover avoiding multiples of 45 and having exactly eight folded groups puts the effective modulus 81 class in the live ternary branch with moduli 9 and 27. Its other live branch contains the modulus 15 class.

exact-branch-interval-exhaustion

[原文](../phase-eleven/erdos-selfridge/no45-eight-group-81-short.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNITDIST-HIGH-CONTACT-6199-INDUCED-FIVE

The 7,119-vertex high-contact geometric pool contains a 6,199-vertex induced subgraph containing the 1,693-vertex base and having chromatic number exactly five. All 24 independently verified five-point extensions in the pilot also have chromatic number five.

exact-geometry-and-replayed-colour-certificates

[原文](../phase-eleven/unit-distance/five-induced-cover-pilot.md)

## [Schubert 行锥与跑者临界构型](../phase-eleven/row-cones-and-runner-thresholds/README.md)

### ML-RUNNER-PRIME-GRID-NONMULTIPLE-REPLACEMENTS

For the specified 58- and 60-runner threshold configurations, m replacement speeds not divisible by p and b retained phase perturbations of size up to 1/(4p) can yield strict coverage only if 2m+b is at least 48 and 50, respectively. Exactly 24 and 25 nonmultiple tracks suffice to cover all original threshold contact times, so the witness bound is sharp.

integer-endpoint-sweep-and-sharp-residue-cover

[原文](../phase-eleven/row-cones-and-runner-thresholds/runner/prime-grid-replacement-barrier.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-SQUARE-ROOT-TRANSITION-LEFT-GAP

For linearly many deletions on compact ratio intervals, the first C sqrt(k) left-root gaps strictly interlace for any fixed C, and the same-index displacement retains its sharp asymptotic (1+o(1))/(j a^2 f'(a)). The reciprocal zeros have an explicit uniform phase correction accurate to o(1).

two-Gamma-waves-moving-coefficient-saddle-and-centered-moments

[原文](../phase-eleven/gessel-lin-zeng/interior-deletion-square-root-transition.md)

## [Vizing 与独立点复制](../phase-eleven/vizing/README.md)

### ML-VIZING-TWO-COLUMN-UNIVERSAL-ROW-MAP

A fixed row map preserves every dominating set for every Cartesian partner if and only if it does so for K2, equivalently each target row has a source fibre representative whose closed neighbourhood maps into its closed neighbourhood. The singleton partner is insufficient even for surjective maps.

two-column-witness-and-closed-neighbourhood-transfer

[原文](../phase-eleven/vizing/universal-row-map.md)

### ML-VIZING-ARBITRARILY-ADJACENT-NEIGHBOURHOOD-ATTACHMENTS

Attaching every new vertex to the full closed neighbourhood of some original vertex, and freely joining new vertices, preserves ordinary and fractional domination numbers and transfers any all-partner integer capacity projection while retaining original anchor rows.

universal-row-map-and-support-preserving-lift

[原文](../phase-eleven/vizing/universal-row-map.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNITDIST-INDUCED-FIVE-64-PAIR-FRONTIER

Exactly 14,718,023 of the 14,718,025 unordered pairs of distinct sites in the high-contact pool are jointly covered by the fixed 64 induced five-colour certificates. The two exceptions are (14,250) and (96,402) in the exact site order.

induced-colour-support-intersections-and-direct-pair-enumeration

[原文](../phase-eleven/unit-distance/five-induced-cover-pair-frontier.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ERDOS-SELFRIDGE-NO45-EIGHT-NO243-ROOT-STRUCTURE

Without an effective modulus 243, a hypothetical distinct odd cover avoiding multiples of 45 and having eight folded groups requires genuine modulus 25 and 75 classes with the same ordinary base-five root digit and different second digits, modulus 75 in the long ternary branch, and one of five specified group triples.

exact-root-relaxation-exhaustion-with-conditional-reserve

[原文](../phase-eleven/erdos-selfridge/no45-eight-group-missing-243.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-LEFT-HALF-INTERVAL-LINEAR-INTERLACING

Every compact interior deletion-ratio interval has a common fixed left half-line containing a linear number of simple strictly interlacing root gaps with their actual left-to-right indices. For every J=o(k) the same-index displacement still has the uniform asymptotic 1/(j a^2 f'(a)).

uniform-three-variable-saddle-and-adjacent-phase-count

[原文](../phase-eleven/gessel-lin-zeng/interior-deletion-left-half-interval.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNITDIST-HIGH-CONTACT-66-COVERS-ALL-PAIRS

There exist 66 true five-coloured induced subgraphs of the 7,119-vertex geometric pool such that every one of the 14,718,025 pairs of high-contact positions occurs together in at least one witness that also contains the 1,693-vertex seed.

exact-geometry-induced-colour-witnesses-and-complete-pair-check

[原文](../phase-eleven/unit-distance/five-shortest-cover.md)

## [四次 Cayley 染色与全秩高度证书](../phase-eleven/quartic-colouring/README.md)

### ML-CAYLEY-ALL-RANK-AFFINE-QUARTIC-NORM

Zero-free affine-linear quartic norms admit a complete nonkernel step classification over every finite base field. The maximal possible rank is two in characteristic two with q>2, one in characteristic three, and three over F2 or characteristic at least seven. Characteristic five admits no nonkernel step.

intermediate-field-trace-and-trace-form-square-class

[原文](../phase-eleven/quartic-colouring/cayley/affine-quartic-norm-differences.md) · [v1 发行](https://doi.org/10.5281/zenodo.25118054)

### ML-CAYLEY-TRACE-QUADRATIC-ADJACENT-NORM-RANKS

In degree p for odd characteristic p and in degree p+1 for p at least five, affine-linear norms realizable as a difference along a nonkernel step have sharp maximal ranks p-2 and (p-1)/2, respectively, attained by trace-zero affine subspaces and Witt-maximal isotropic subspaces.

trace-vanishing-and-Witt-index

[原文](../phase-eleven/quartic-colouring/cayley/affine-quartic-norm-differences.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-LEFT-SADDLE-ABSOLUTE-PHASE-INDEX

Throughout the fixed left-half-line saddle band, the phase at the actual j-th leftmost root equals pi j plus O(1/k), giving an O(1)-accurate asymptotic counting formula for the whole half-line.

second-order-phase-matching

[原文](../phase-eleven/gessel-lin-zeng/interior-deletion-left-phase-index.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ERDOS-SELFRIDGE-NO45-NO243-DEEP-SEVEN

If modulus 243 is ineffective in a distinct odd cover with no multiple of 45 and exactly eight folded groups, at least two of the moduli 63, 175, and 525 must occur.

exact-restricted-root-envelope-exhaustion

[原文](../phase-eleven/erdos-selfridge/no45-eight-group-deep-seven.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ERDOS-SELFRIDGE-NO45-NO243-DEEP-SEVEN-POSITION

If modulus 243 is ineffective at the eight-group boundary, 63, 175, and 525 are all genuine moduli. The last two share the quinary root digit of 25 and 75, avoid both second-digit bans, and 525 is in the long ternary branch. The five forced congruence classes each have a private point.

exact-root-position-replay-and-private-point-deletion

[原文](../phase-eleven/erdos-selfridge/no45-eight-group-deep-seven-position.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

## [满高双列与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-PENULTIMATE-FIXED-SELECTION-EVENTUAL

对任意固定 m≥1，N=n−2，正空板节点上 z=N²(1−x²)≥1 时，归一值 B/N^(m−1)=m(3+x²)/4+O_m(1/N+1/√z)。充分大秩下至多 m 个倒数第二行高列可与任意多个满高列按任意非负选列集权混排，且 Z 有 n 个简单负根。

Jacobi 导数的逐阶界、两项精确转移和 Bessel 节点矩严格正性。

[原文](../phase-eleven/full-height-columns/schubert/penultimate-fixed-selection-eventual.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-GLOBAL-TIME-WAVES

Gessel–Lin–Zeng 正波的时间系数在负实 x、实 r≥1 的任意紧集复邻域有两支显式主项，每支的解析相对误差一致为 O(1/N)。

定位逆 Laplace 密度的两族临界值，分别变形上下时间极点的积分弧，再用 Beta 积分求首项。

[原文](../phase-eleven/gessel-lin-zeng/interior-deletion-global-time-waves.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-DISTANCE-FIVE-FIXED-PREFIX

给定 1693 点底图 H 和显式坐标 p₀、p₁、p₂、p₃、p₄₀，对 t=3 或 40 及任意平面点 z，H 加 p₀、p₁、p₂、pₜ、z 后的诱导单位距离图恰需五色。

外心归约与低接触五点定理，逐边核验 143 份真实诱导五染，并验证每个第五点有共同见证。

[原文](../phase-eleven/unit-distance/five-fixed-prefix.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ERDOS-SELFRIDGE-NO45-WITHOUT-MODULUS-SEVEN

无 45 倍模数的互异奇数覆盖若缺模数 7，则至少有十个折叠组。至多九组时模 7 类有私有覆盖点，八组时模 21、35、105 的模 7 余数均异于模 7 类。

七阶余因子一的首幂项删除，三进尾的全帽损失扣减，根匹配分段与后缀矩有理数核验。

[原文](../phase-eleven/erdos-selfridge/no45-without-modulus-seven.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-SMALL-PROPORTION-RIGHT-HALF-LINE

对任意 T>0，存在 ε(T)>0 使等权 A_{k,i} 在足够大 k 和 0≤i≤ε(T)k 时于 [−T,0) 的全部根简单且相邻列严格逐隙交错。i=o(k) 时从原点起只余 o(k) 个位置，固定负实紧区间内同序根差有显式首项。

小标记鞍整圆归一化，双时间波的复邻域导数估计及原点 theta 带的绝对相位匹配。

[原文](../phase-eleven/gessel-lin-zeng/small-proportion-right-half-line.md)

## [满高双列与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-TOP-TWO-HEIGHTS-ALL-RANKS

任意秩 n≥3、任意多高 n−2 和 n−1 的列，每个非空可行指定选列集的 gamma 贡献除以 y 后严格交错空板。任意非负选列集权与单位空集权给 n 个简单负 Z 根。当 n≥69 且 1≤m≤n/6 时，纯 n−2 高的向外商在每个正节点均大于同规模满高商的四分之一。

路径反转将最后一行的损失化为首行组，比较两组精确留数，用定量 Abel 尾和与相邻两步矩差吸收损失，再接合稠密选择与低秩定理。

[原文](../phase-eleven/full-height-columns/schubert/penultimate-all-ranks.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-DISTANCE-FIVE-TRIPLE-PREFIX

对 t∈{1,3,40} 及任意两个平面点 z,w，1693 点底图 H 加显式 p₀、p₂、pₜ、z、w 后的诱导单位距离图恰需五色。

低接触归约、固定三点后的名单交集和同一单元素名单判据，逐对核验 985 份五染。

[原文](../phase-eleven/unit-distance/five-triple-prefix.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-LOGARITHMIC-DELETIONS-FULL-INTERLACING

每个固定 A>0 下，充分大 k 的所有 0≤i≤⌊A log k⌋ 均有 deg A_{k,i}=2k−i−1 个简单负根，范围内每对相邻列严格交错。

反射 Gamma 积分两支的统一解析估计与标记系数精确差分，在两段重叠区按实际根间隙拼接，以次数归纳收尾。

[原文](../phase-eleven/gessel-lin-zeng/logarithmic-deletions-full-interlacing.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-DISTANCE-ALL-INDEPENDENT-FIVE-POINTS

1693 点七边形底图加至多五个任意平面点，只要新增点间没有单位边，所得诱导单位距离图恰需五色。

四点闭合与度数归约，恢复 2744 个高接触位置及其 6888 条单位边，以 984 份真实底色逐分枝排除独立五元组的空交集。

[原文](../phase-eleven/unit-distance/independent-five-attachments.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-SMALL-PROPORTION-FULL-INTERLACING

存在绝对 ε>0 与 k₀，使每个 k≥k₀、0≤i≤⌊εk⌋ 的等权 Jacobi–Stirling 下降多项式均有 2k−i−1 个简单负根，范围内的相邻列在全部根隙严格交错。

双 Gamma 积分的角向与径向尺度分离，有限 kd 的协方差比较、发散 kd 的反射双鞍留数比较及首个失败列归纳。

[原文](../phase-eleven/gessel-lin-zeng/small-proportion-full-interlacing.md)

### ML-GLZ-SMALL-PROPORTION-LEFT-RESIDUE

若 i/log k→∞ 且 i/k→0，对任意基列根 x→−∞，取趋零的 b>0 满足 q(q−b)=−1/x、b log(1/q)=i/k，则 A_{k,i+1}(x)/A′_{k,i}(x)∼1/(kiq)。

同一复鞍上比较多一阶标记的相位与根导数，再用未反射积分匹配有界端点。

[原文](../phase-eleven/gessel-lin-zeng/small-proportion-full-interlacing.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ERDOS-SELFRIDGE-NO45-EIGHT-DISJOINT-TRITS

无 45 倍模数且恰八组时，模 21、33、75 都指定长三进枝，模 25 与 75 共用异于模 5、15 的五进首位且次位不同。模 21、33、25、75 各有私有覆盖点。首层素数、首层合数、深层组计数只可能为 (4,1,3)、(4,2,2)、(5,1,2)、(5,2,1)。

先合并互斥三进首位，再从计数一估计后缀损失。按两组指定枝和纯类位置逐匹配核验。

[原文](../phase-eleven/erdos-selfridge/no45-eight-disjoint-trits.md)

## [满高双列与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-FULL-HEIGHT-ROW-DIFFERENCE

任意秩 n≥2 的满高板，列数不限，任意合法末行扩张和共享非负选列集权下，行差 [Z_{n+1}−(1+t)Z_n]/t 有 n−1 个简单负根。其 gamma 与低一秩空板同次，逐根在空板根左侧严格交替。

强制首时刻为正的剥离项等于低两秩空板的二项倍数减去满高选列项。以棋盘权汇总后逐节点比较。

[原文](../phase-eleven/full-height-columns/schubert/full-height-row-difference.md)

### ML-SCHUBERT-TOP-TWO-HEIGHTS-REVERSE-THRESHOLD

对最高两种列高任意可行非空选列集贡献的非零非负混合 G，沿 E_s−λG 的正参数射线，保持 s 个简单负 Z 根的锐利上界等于空板 gamma 与 G 的首项系数之比。等号时降一次，超过时恰有一枚正 gamma 根。

开隙严格定号、首项消去及常数一联合计数。

[原文](../phase-eleven/full-height-columns/schubert/full-height-row-difference.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-RETAINED-SPHERE-RIGHT-HALF-LINE

任取 T>0，有 ε_T>0 使充分大 k、0≤m≤ε_T k 的等权保留列在 [−T,0) 内根全部简单，相邻列从原点起严格交错。m=o(k) 时覆盖除 o(k) 外的全部位置，且固定负实紧区间上有式 (2) 的同序根差渐近等价式。

球面积分匹配第二类 Stirling 乘积的两个阶乘，统一估计截断、Lambert 双奇点、球面鞍点和小标记鞍点，用 theta 带固定根编号。

[原文](../phase-eleven/gessel-lin-zeng/retained-sphere-right-half-line.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-PLANAR-FIVE-POINT-CLOSURE

将任意至多五个平面点加入 1693 点七边形底图并补齐所有单位边，色数恒为五。若存在恰六点的非五染扩张，六点必均在 Q(exp(iπ/21)) 内。

低接触与独立五点归约后按新增图的连通分量分类，位集穷尽六类含边构型。原库唯一遗漏有已核验的五染证书。

[原文](../phase-eleven/unit-distance/planar-five-point-closure.md)

五点情形已由六点定理包含，保留该底图的六色构造至少需要七个新增点。 [v1 发行](https://doi.org/10.5281/zenodo.25118427)

### ML-UNIT-FIVE-ONE-ADDED-MODEL

在四旧接触起的 5426 个位置取五个，要求每个新增点总度至少五。指定 984 份底色恰遗漏 {0,1,2,19,127}，增补一份底色足够且必要。增补后各组合能用的底色份数最小值恰为一。

分量支持集递归与反向查表，独立 Python 复核唯一遗漏，限制已验五染得到取等证书。

[原文](../phase-eleven/unit-distance/planar-five-point-closure.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-RETAINED-SMALL-PROPORTION-FULL-INTERLACING

存在绝对 ε>0 和 k₀，对于 k≥k₀ 且 0≤m≤εk，等权保留列 P_{k,m}=A_{k,k−m} 恰有 k+m−1 个简单负根，范围内相邻列严格交错。

将 Lambert 两条割缝的正跳量按精确 Laplace 积分归一，保留振幅的实解析性，取得左端相邻相位差与根处符号，再接右半轴定理。

[原文](../phase-eleven/gessel-lin-zeng/retained-small-proportion-full-interlacing.md)

### ML-GLZ-RETAINED-SMALL-PROPORTION-LEFT-RESIDUE

当 m=o(k)，对 P_{k,m} 任意趋向负无穷的根 x，P_{k,m+1}(x)/P′_{k,m}(x)∼−kx²/(m+1)。

正跳量与标记鞍点统一相邻振幅，根处相位差为 2πp(1+o(1))，p=−1/x。

[原文](../phase-eleven/gessel-lin-zeng/retained-small-proportion-full-interlacing.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-SIX-LOW-CENTRES

在 1693 点固定底图上，六点非五染扩张中至少四点来自 38,059 个至少两旧接触的位置，其余点可一次取三点外心恢复。若恰有两个低接触点，则其两个私有新增邻点各至少有三个旧邻点，删低接触点后其公共新增邻点在每一份五染中必异色，二者距离 √3。

相邻低接触点的公共邻点计数，等边三角形的剩余名单与长度二同色定理，两个单位圆至多两个交点。

[原文](../phase-eleven/unit-distance/six-point-low-centres.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-INTERIOR-UNIFIED-SADDLE

每个 s>0 和 0<β<1，F(P)=P I₂(P)−β(1−I₀(P)) 在上半平面恰有一个简单根。两端指数在这里有共同的非退化驻点，主相位沿 V 递增，相邻列主相位增量在 (0,π)。

由时间波与球面鞍点消元，实轴边界值和大半圆的辐角原理计数，两个矩的半平面估计控制相位。

[原文](../phase-eleven/gessel-lin-zeng/interior-unified-saddle.md)

### ML-GLZ-INTERIOR-MOMENT-HALF-PLANE

若 s>0、Im P>0，Iⱼ=∫₀¹tʲ/(1−(1+s)t−t(1−t)P)dt，则 Im(I₂/I₁²)<0。

部分分式确定实轴上的严格符号，再用上半圆调和测度与次线性增长推广到内部。

[原文](../phase-eleven/gessel-lin-zeng/interior-unified-saddle.md)

## [满高双列与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-HALF-ROW-EXTENSION

任意秩 n≥3 的满高板若正权非空选列集均至少含 ⌊n/2⌋ 列，任意追加行后 Z_n 严格交错 Z_{n+1}，行差严格交错旧行。权在两秩间共享，使用新行可另按选列集独立乘 [0,1] 中任意因子。

在旧行正根处以 A_{n−1} 判号，非负回返核与 Jacobi 递推能量界给出 1/32 和 1/8 的余量，3 至 20 秩用有理数核验。

[原文](../phase-eleven/full-height-columns/schubert/half-row-extension.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-SEVEN-ONE-CIRCUMCENTRE

1693 点底图的六点或七点极小非五染扩张中，给定至少两旧邻的新增点集合后，余下坐标可一步恢复。七点时余一、二、三点的无序补集数分别至多为 3、22、10。

低接触点成团，由公共点数和距离二的外尖端对计数。

[原文](../phase-eleven/unit-distance/seven-point-circumcentre-count.md)

### ML-UNIT-SIX-FOUR-CONTACT-CENTRES

任意六个互异平面点中，接触其中至少四点的不同单位圆心最多三个，此界可达。

四邻点集合的二元补集互不相交。取三个无公共交点且两两相交于两点的单位圆。

[原文](../phase-eleven/unit-distance/seven-point-circumcentre-count.md)

## [满高双列与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-WIDE-FULL-ROW-EXTENSION

对每个秩 n≥2，至少有 ⌊n/2⌋ 列的普通满高 Schubert 板追加任意合法新行后，Z_n 严格交错 Z_{n+1}，行差严格交错 Z_n。独立非负列权只需满足 ∑ min(1,wⱼ) ≥ (n−1)/2。

引入辅助元素，双计数给出相邻二项式变换的比值界。以非负回返核和根处能量估计整行，低阶采用整数多项式证书。

[原文](../phase-eleven/full-height-columns/schubert/wide-row-extension.md)

### ML-SCHUBERT-INCLUSION-WIDTH-RESERVE

若非负选列集权 a 满足 a(∅)=1 且 a(S∪{j})≥pⱼa(S) 对所有 j∉S 成立，其中 0≤pⱼ≤1，∑pⱼ≥(n−1)/2，则任意按包含关系不减的新行使用因子均给严格行间交错。n≥3 的旧行正根处归一行差 B/(C_n A_{n−1}) 大于 1/50。

对新行使用因子和旧权构造同一组包含权下界。大秩用九个因子及 q=2/3 的核求和，低秩逐系数界定。

[原文](../phase-eleven/full-height-columns/schubert/wide-row-extension.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-TWO-TRITS-FIVE-PAIRS

奇数互异覆盖中，任选两条活三进枝，若能各选互异五进首位避开模 5 及对应枝上全部十五倍模数，则每次匹配至少有五个有效的 (3^j d,5^j d) 模数对。若至多六对，则 21 与 35 必实际出现且匹配同一枝。

前缀单射删去混合类。深层可额外禁一位，首层合并互斥标签并在计数二处扣减，利用后缀矩上界。

[原文](../phase-eleven/erdos-selfridge/two-trits-five-pairs.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-SIX-TWO-LOW-CENTRES-CLOSED

若给 1693 点底图增添六个任意平面点得到非五染图，则至少五个新增点在 38,059 个域内至少两旧邻的位置中。若只有五个，则第六个是接触至少四个已选点的唯一单位圆心。

用两个共轭坐标的模像保留全部真实构型。核对已知位置间真边计数，穷尽 246 个度数可行四元组的端点同色证书。

[原文](../phase-eleven/unit-distance/six-two-centres.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-NO45-NINE-FOLDED-GROUPS

奇数互异覆盖中若没有模数被 45 整除，至少有九组 (d,j)，其中 d>1、(d,30)=1、P⁺(d)≤10⁷、j≥1，且 3^j d、5^j d、3·5^j d 中至少两个实际出现。若恰有九组则模 7 类实际出现且有私有覆盖点。

互斥首位合并后仅余四型。对每个首位匹配改变低素数条件密度帽，五套共同必要条件以整数交叉相乘检验，四型均无解。

[原文](../phase-eleven/erdos-selfridge/no45-nine-folded-groups.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-IMAGINARY-TIME-PICK

对任意 ξ≥0 和时间 n≥1，递推 a_n(q,−ξ) 全部零点为非负实数，a_n/(𝒟a_{n−1}) 是上半平面自映射。相应时间系数在纯虚标记上有式 (5) 的指数上界，允许参数沿序列趋近。

正留数在求导后保留，倒数多项式的对数系数逐阶收敛，由根测度的矩识别解析极限并取割线边界。

[原文](../phase-eleven/gessel-lin-zeng/interior-imaginary-axis.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-NO15-EIGHTY-EIGHT-PAIRS

奇数互异覆盖若无十五倍模数，至少同时出现 88 对 (3^j d,5^j d)，涉及至少 42 种余因子 d，其中 d>1、(d,30)=1、P⁺(d)≤10⁷。缺模 5、缺模 7、二者都缺的两项下界分别为 (166,78)、(176,82)、(340,155)。

两枝错位匹配首位，合并互斥首层标签，以后缀矩估计单项。逐素数生成与逐整数分解独立核验。

[原文](../phase-eleven/erdos-selfridge/no15-disjoint-pairs.md)

### ML-ES-NO15-PAIRS-COFACTORS-TRADE

无十五倍模数的奇数互异覆盖中，若恰有 88 对有效配对，则至少涉及 70 种余因子。若恰有 42 种有效余因子，则配对数至少为 129。

逐余因子排序每对超过统一截断值的部分，对给定余因子数取联合上界。

[原文](../phase-eleven/erdos-selfridge/no15-disjoint-pairs.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-INTERIOR-QUADRANT-TRANSFER

对正实紧集上的 s 和第一象限内部紧集上的 w，GLZ 时间系数 Q_n(w,−s) 满足式 (2) 的单波转移，误差 O(1/n) 在固定小复邻域内全纯。闭象限内有局部一致的次指数归一上界。

正实轴比较反向波的临界模，虚轴用矩极限估计。保留指数精度的原点积分，以水平带最大值和三圆定理传播。

[原文](../phase-eleven/gessel-lin-zeng/interior-quadrant-transfer.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-INTERIOR-CIRCLE-INTERLACING

当保留比例 β 在 (0,1) 的任意固定紧区间，充分大 k 时任意给定的负实紧区间内，等权 A_{k,i} 的根全部简单，相邻列严格交错。每个根的相邻列值与基列导数之比有式 (1) 给出的正渐近首项。

时间势导数是正测度的 Cauchy 变换，圆周对数模严格凹。唯一内鞍给有导数余项的主波，比较两列的相位得到严格符号。

[原文](../phase-eleven/gessel-lin-zeng/interior-circle-interlacing.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-EVENTUAL-ALL-COLUMN-INTERLACING

存在绝对整数 k₀，使所有 k≥k₀ 和 0≤i≤k 的等权 Jacobi–Stirling 下降多项式 A_{k,i} 恰有 2k−i−1 个简单负根，且整行 A_{k,k}≺A_{k,k−1}≺⋯≺A_{k,0} 严格交错。

两端正比例全轴交错，加上内部比例任意负实紧区间上的正根处比值及左右两段实际编号交错，通过两个重叠区逐列归纳。

[原文](../phase-eleven/gessel-lin-zeng/eventual-all-column-interlacing.md) · [v2 发行](https://doi.org/10.5281/zenodo.25117280)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-SIX-ONE-LOW-CENTRE-CLOSED

任意六点平面非五染扩张中，六个新增点都至少有两个旧邻点，故均属于 38,059 个两旧接触以上的域内位置。

单坐标重数排除负赋值，用正三角形与同圆二次方程恢复圆心像，核对所有五叶或四叶补点的底色支持。

[原文](../phase-eleven/unit-distance/six-one-centre.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-SIX-EXTERIOR-CLOSED

固定 1693 点底图的任意六点平面非五染扩张必须全部取自模内 31,677 个至少有两个旧邻点的位置。

以最小模外点为根，按度数差额补点，核对全部合格六点组的真实单位边和底色延拓。

[原文](../phase-eleven/unit-distance/six-exterior.md)

## [集合划分零点与交错](../phase-eleven/partition-zeros/README.md)

### ML-GAMMA-TWO-UNIT-INTERLACING

阈值 \(j=2\)，任意 \(0<\kappa\le1\) 及每个 \(n\ge0\)，Gamma 行有 \(\lfloor n/2\rfloor\) 个简单负根，与后 1、2 行严格交错，后行最右根更靠右。常数行取空根约定。

对最近共轭根对的余因子作整函数分解。以反指数构造比较矩阵的逆，统一控制两种行距。22 行起乘积界小于 29/30，初始行由整数结式覆盖。

[原文](../phase-eleven/partition-zeros/ordered/two.md) · [核验](../phase-eleven/partition-zeros/verification/two.log)

### ML-GAMMA-TWO-INDEPENDENT-UNIT-TAIL

设 \(U(v)=2(e^v-1-v)/v^2\)。任取独立 \(0<a,\eta\le1\)，\(n\ge22\) 时 \([w^n](1-w-xw^2U(\eta w))^{-a}\) 具有简单负根并与随后两行分别严格交错。

几何估计使用尾部尺度，传递估计使用指数。固定指数后从对角沿尾部尺度延拓。

[原文](../phase-eleven/partition-zeros/ordered/two.md) · [核验](../phase-eleven/partition-zeros/verification/two.log)

### ML-PART-FIRST-ARC-CUTOFF

对普通划分的 \(j\ge2\)，任意 \(R,x>0\) 下 \(\Re(A-xB)\) 的第一弧最大点均独占上半圆最大值，恰当 \(j\le8\)。

等短块实部时比较完整指数，低阈值直接比较，5–8 继承圆周证书。

[原文](../phase-eleven/partition-zeros/ordinary/circle-split.md) · [核验](../phase-eleven/partition-zeros/verification/circle.log) · [v1 发行](https://doi.org/10.5281/zenodo.25117011)

### ML-PART-FIRST-ARC-TWO-TIES

每个 \(j\ge9\) 在 \(R=6j/5\) 上有显式第一鞍点区间，远峰严格更高，鞍点行号区间含至少两个连续整数。另有至少两个不同正倾斜量使第一弧与远峰并列全局最高。

错开 2π/j 比较短块权重的两个矩，有理界覆盖初值，首鞍导数给整数区间，连续性给两次并列。

[原文](../phase-eleven/partition-zeros/ordinary/circle-split.md) · [核验](../phase-eleven/partition-zeros/verification/circle.log) · [v1 发行](https://doi.org/10.5281/zenodo.25117011)

### ML-GAMMA-ENDPOINT-STABILITY

按有序块的累计长度标记每个大块终点。任意 \(\kappa>0,\ j\ge2\)，端点多元式实稳定当且仅当 \(n<2j\)。

相距 j 的端点能共存，中间节点排斥两端，导致 Rayleigh 差变负。

[原文](../phase-eleven/partition-zeros/ordered/endpoint-correlation.md) · [核验](../phase-eleven/partition-zeros/verification/endpoint.log)

### ML-GAMMA-ENDPOINT-ORDERED-POSITIVE

有序点 \(\kappa=1\) 的每个 \(j\le i\le n-j\) 上，大块终点指示量 \(I_i,I_{i+j}\) 的协方差严格为正。

更新分解、概率核和统一有理上下界。

[原文](../phase-eleven/partition-zeros/ordered/endpoint-correlation.md) · [核验](../phase-eleven/partition-zeros/verification/endpoint.log)

### ML-GAMMA-ENDPOINT-INTERIOR-LIMIT

固定正形状与 \(j\ge2\)，大块终点在固定间距的内部极限协方差随间距无穷次取两种严格符号。间距 \(j\) 的符号是 \(\operatorname{sgn}(\beta_j-\log(1+\kappa))\)，其中 \((1-e^{-\beta_j})U_j(\beta_j)=\beta_j\) 的唯一正解严格递增趋向无穷。

总变差倾斜、极点扣除及 Pringsheim 定理。最短可行间距用两个独立变量之差的矩母函数。

[原文](../phase-eleven/partition-zeros/ordered/endpoint-correlation.md) · [核验](../phase-eleven/partition-zeros/verification/endpoint.log)

### ML-GAMMA-ENDPOINT-KERNEL-RANK

对辅助权 \(\kappa^{-b}\prod_r1/m_r!\) 的大块终点核 \(K\)，每个 \(n\ge2j+1\) 有秩 \(n-2j+2>\lfloor n/j\rfloor\)，在零处有非平凡 Jordan 块。

三角矩阵加秩一项，并由对角行次数计非零谱重数。

[原文](../phase-eleven/partition-zeros/ordered/endpoint-correlation.md) · [核验](../phase-eleven/partition-zeros/verification/endpoint.log)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-SIX-LIST-SHARP

对六点平面诱导单位图，五色母集中保证任意名单可染所需预定三色名单点数的最大值为三，其余点各有两色。恰有三种同构类型取等。

手证中央三角形的下界，用二十个图代表枚举名单，排除对径矛盾，给出三种取等坐标。

[原文](../phase-eleven/unit-distance/six-low-list.md)

### ML-UNIT-SIX-AT-MOST-THREE

固定 1693 点底图的任意六个每点至多有三个旧邻点的平面新增点均可五染。984 份底色中，恰三接触位置对和含边三点组同时留下三色的最少份数分别为 24 和 3。

从名单极值分类中选预定点，用全部 6420 个恰三接触位置核验共同底色。

[原文](../phase-eleven/unit-distance/six-low-list.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-NO45-NO7-FOURTEEN

奇数互异覆盖无 45 倍模数且缺模 7 时，三标签折叠组数至少为十四。恰十四组要求字面模数 3、5、9、15、27 都出现。

先抵消七阶额外项，再用三进计数二处的空区间和后缀差排除十三组。

[原文](../phase-eleven/erdos-selfridge/no45-no7-fourteen.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-NO45-NO7-FIFTEEN

无 45 倍模数且缺模 7 的奇数互异覆盖至少有十五个三标签折叠组。无 45 倍模数且至多十四组时，模 7 类必须有单独覆盖的整数。

对后缀函数作上下双向递推，逐根匹配扣除计数一、二的密度帽收益。

[原文](../phase-eleven/erdos-selfridge/no45-no7-fifteen.md) · [v1 发行](https://doi.org/10.5281/zenodo.25118702)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-NO-PAIRS-MIXED-COUNT

无同深度配对时，每两条活三进枝中未被模 5 类遮住的 15 倍模数至少有十四个。缺模 5、7、15 时至少四十二个。配对数至多一时一般至少七个。

循环排列首位匹配，将每个混合标签分配给至多一个匹配，逐层多避一位并排序剩余费用。

[原文](../phase-eleven/erdos-selfridge/mixed-count-without-pairs.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-SIX-AT-LEAST-THREE

固定 1693 点底图的六点平面非五染扩张中，各新增点均来自模内 11,832 个至少有三个旧邻点的位置，至少一处有四个或更多旧邻点。

以最小旧度二点定位四点星，分别核验直接连接、单点连接和无连接的剩余两点。

[原文](../phase-eleven/unit-distance/six-local.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-DIAGONAL-GAMMA-SHARP

GLZ 固定时间对角端点的连续变形 B_n 在所有阶均满次数且只有简单负根，当且仅当 γ≥1/2。此时每阶均与 C_{n−1} 严格交错。

在正半轴剥离实幂，逐阶传递导数比的正留数，在阈值下用首个偶阶非正首项证必要性。

[原文](../phase-eleven/gessel-lin-zeng/diagonal-endpoint-sharp-threshold.md) · [v2 发行](https://doi.org/10.5281/zenodo.25117280)

### ML-GLZ-POSITIVE-TIME-MARK-ENDS

每个固定时间 n 的 a_n(q,z) 在充分小及充分大的正 z 上均只有实根，非零根均简单。

令 q=−zt，用 γ=1、2 的两个端点恢复负根，用已知边界列恢复正根。

[原文](../phase-eleven/gessel-lin-zeng/diagonal-endpoint-sharp-threshold.md)

## [满高双列与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-ABSOLUTE-SELECTION-INTERLACING

存在绝对整数 M。当每个正权非空选列集至少有 M 列时，任意秩满高板在任意追加行下有严格相邻行交错与行差交错。每个选列集使用新行的权因子可独立取遍 [0,1]。

合并回返标记，在两个分支点线性插值并保留旧行根方程的抵消，得任意慢增长选列数下的一致正下界。

[原文](../phase-eleven/full-height-columns/schubert/unbounded-selection-interlacing.md)

### ML-SCHUBERT-ABSOLUTE-WIDTH-INTERLACING

存在与秩无关的绝对整数 M，使单位权满高旧板宽度至少 M 即有任意新行的严格交错。更一般地，独立列权只需截断总和至少 M，并允许满足逐列下界的相关权。

按大小双计数，将低选列项的全部损失吸收到一个固定大小上。有界秩由最大可行集的贡献控制。

[原文](../phase-eleven/full-height-columns/schubert/unbounded-selection-interlacing.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-TWO-STEP-NODE-REDUCTION

各奇数时间的导数节点条件 H(H+zJ)>0 足以推出所有 GLZ 时间齐次式实稳定。仅保留前一步的严格交错不能保证该条件，在 3/4 处有精确反例。

在奇数步传递导数比留数，用双曲锥得到齐次稳定性，并在指定有理点计算失败的符号。

[原文](../phase-eleven/gessel-lin-zeng/diagonal-two-step-reduction.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-SIX-LARGE-COMPONENTS

固定 1693 点底图加六个平面点，若新增图连通或分量大小为 5+1、4+2，则整个扩张恰需五色。4+1+1 的 985 份底色核验有八组缺口。

枚举完整大分量，在每步维护总度不足的顶点，计算真实底色支持及与其余分量的交集。

[原文](../phase-eleven/unit-distance/six-large.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-SEVEN-THREE-LOW-SHARP-TWO

给定其余四点，从七点极小扩张中三个低接触点的新增度限制可恢复至多两种单位三角形，仅用此几何条件时界二可达。

距离二图中三尖端给三角形，两尖端给孤立边。反射排除同一孤立边的重复候选。

[原文](../phase-eleven/unit-distance/seven-point-circumcentre-count.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-DIAGONAL-BINARY-PATHS

固定时间等权 GLZ 多项式有二元序列和独立集的正权展开。固定每个二元序列后，独立集计数多项式有满次数个简单负根。

把对角阈值定理的幂指数独立化，按使用二次幂导数的位置展开。

[原文](../phase-eleven/gessel-lin-zeng/diagonal-binary-paths.md)

独立位置联合稳定性在时间 14 已有反例。合并后的三元式认证至 15，全时间仍开放。 [v2 发行](https://doi.org/10.5281/zenodo.25117280)

## [满高双列与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-EVENTUAL-UNIFORM-ROW-INTERLACING

存在绝对整数 N，使所有秩 n≥N 的满高 Schubert 旧板在任意新行下均有严格相邻行与行差交错。列数和非负选列集权任意，新行因子可逐集任取 [0,1]。

高频用固定选列二阶展开和大选列统一引理。端点用完整标记矩不等式，将任意权极值压到两个大小，由 Bessel 比值的严格负导数定号。

[原文](../phase-eleven/full-height-columns/schubert/eventual-uniform-row-interlacing.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-FIVE-TRIPLE-CENTRES-SHARP

任意五个平面点中，至少接触其中三点的单位圆心数至多为四。位于五点外的这些圆心之间至多有三条单位边。同一七边形数域内构型同时取到两界。

对指定邻点集的补集构图，用公共邻点中点关系排除五圈和带悬边的四圈。圆心间的单位图为森林。

[原文](../phase-eleven/unit-distance/seven-point-circumcentre-count.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-FIVE-TRIPLE-CENTRES-EQUALITY

五点集之外的三接触圆心有三条单位边当且仅当经等距变换可写为证明中的单参数族，四个圆心排成四点路。

排除三叶星与缺边四圈，按缺边五点路逐个检验圆心路的相邻顺序。

[原文](../phase-eleven/unit-distance/five-sites-contact-extremizers.md)

## [集合划分零点与交错](../phase-eleven/partition-zeros/README.md)

### ML-GAMMA-THREE-UNIT-WINDOW

阈值 \(j=3\)，每个 \(0<\kappa\le1\) 的全部 Gamma 行有简单负根，与后 1、2、3 行分别严格交错，后行最右根更靠右。常数行取空根约定。

连续变形到圆棒多项式。保留负实奇点的径向积分，三步时用两行的线性组合抵消其主项。40 行以前用整数结式在参数区间上排除共同零点。

[原文](../phase-eleven/partition-zeros/ordered/three-window.md) · [核验](../phase-eleven/partition-zeros/verification/three-window.log)

### ML-GAMMA-THREE-INDEPENDENT-UNIT-TAIL

令 \(U_3(z)=6(e^z-1-z-z^2/2)/z^3\)，任取独立 \(0<a,s\le1\)。从 \(n=40\) 起，\([w^n](1-w-sw^2/2-xw^3U_3(sw))^{-a}\) 有简单负根，与随后三行分别严格交错。

三点除差将余因子写成正测度的指数积分。利用角度协方差、负实奇点消去和两个端点的系数估计，一致排除共同负根。

[原文](../phase-eleven/partition-zeros/ordered/three-window.md) · [核验](../phase-eleven/partition-zeros/verification/three-bounds.log)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-BINARY-MARKERS-UNSTABLE-14

GLZ 时间对角的独立位置多仿射细化在 n=14 失去联合稳定性，指定两变量的 Rayleigh 差为 −708901486168808112。

四角差为负，用双线性表达式显式给出上半平面零点。

[原文](../phase-eleven/gessel-lin-zeng/diagonal-binary-paths.md) · [v2 发行](https://doi.org/10.5281/zenodo.25117280)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-STRICT-MAJORITY-CIRCLES-EXACT

给出全部 2≤k≤n<2k 的平面 n 点集上经过至少 k 点的单位圆数精确最大值。其中特例 M(7,4)=4，且全表可以同时要求圆心避开已知点。

指定关联数余量将七点五圆压到两型，中点恒等式排除两型，其余参数由圆对和三圆计数与构造闭合。

[原文](../phase-eleven/unit-distance/strict-majority-unit-circles.md) · [v1 发行](https://doi.org/10.5281/zenodo.25118427)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-SIX-COMPONENT-FOUR-CLOSED

固定 1693 点底图的任意六点平面扩张，若新增图有至少四点的连通分量，则整个扩张恰需五色。

对 4+1+1 的余下八组提供完整配色，独立复核全部 1699 个顶点与每条单位边。

[原文](../phase-eleven/unit-distance/six-large.md)

## [集合划分零点与交错](../phase-eleven/partition-zeros/README.md)

### ML-GAMMA-ALL-LARGE-CUTOFF-WINDOWS

存在绝对整数 \(J\)，所有 \(j\ge J,\ 0<a\le1,\ 0\le\lambda\le a\) 的双参数行在全部行号都有简单负根，行距 \(1,\ldots,j\) 全部严格交错。对角涵盖所有单位 Gamma 形状。

大负标记作符号段归纳，小负标记分成两奇点转移与有限长度的差分证明，固定指数从正权直线杆递推延拓。

[原文](../phase-eleven/partition-zeros/ordered/large-cutoffs.md) · [核验](../phase-eleven/partition-zeros/verification/windows.log)

### ML-GAMMA-ORDERED-EFFECTIVE-ALL-SHIFTS

有序指数 \(a=1\) 且 \(0\le\lambda\le1\)，\(j\ge (10^{14}\cdot400003)^{40000000}\) 时全部行全允许行距严格交错。结合 Schubr 固定阈值定理，有序点在所有充分大行对所有阈值及所有允许行距严格交错。

短窗用单位延迟方程的积分下界，长窗用保留行距因子的留数比较，远标记用符号段长度。

[原文](../phase-eleven/partition-zeros/ordered/large-cutoffs.md) · [核验](../phase-eleven/partition-zeros/verification/windows.log)

### ML-GAMMA-LARGE-MARK-RUNS

在文中归一化下，\(j\ge10^{14},\ jb\ge10^{14},\ 0<a\le1,\ 0\le\lambda\le a\)，任一零项之后的 \(j\) 项严格同号。

带权短历史和的增量控制延迟项。新符号段最短 j 项，最长 2j−3 项，零起点时另证第 j 步严格。

[原文](../phase-eleven/partition-zeros/ordered/gamma-large.md) · [核验](../phase-eleven/partition-zeros/verification/windows.log)

### ML-GAMMA-BOUNDED-MARK-TWO-SINGULARITIES

固定 \(B\ge1,A_0>0,S\ge10+\log(2B)\)，存在 \(N_0\)。若 \(j\ge10^6 S^3,\ n\ge N_0j,\ 0<a\le A_0,\ 0\le\lambda\le1,\ 0\le jb\le B\)，则与后 \(1,\ldots,j\) 行无公共零点。

先在对数轮廓上分部积分。双根附近的 Beta 变换与分离时的差商均保留指数和行距趋零时的严格性。

[原文](../phase-eleven/partition-zeros/ordered/gamma-poles.md) · [核验](../phase-eleven/partition-zeros/verification/windows.log)

### ML-GAMMA-BOUNDED-MARK-FINITE-LENGTH

任给有限 \(D,B\ge1\)，所有充分大阈值在 \(n\le Dj,\ 0\le jb\le B,\ 0<a\le1,\ 0\le\lambda\le a\) 下与后 \(1,\ldots,j\) 行无公共零点。

首带的对数导数保证比值方向。相同行长极限用一阶差分，在长度二、形状零的角点给出严格单侧界。

[原文](../phase-eleven/partition-zeros/ordered/gamma-finite-delay.md) · [核验](../phase-eleven/partition-zeros/verification/windows.log)

## [满高双列与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-ALL-RANK-RECTANGLE-INTERLACING

任意秩、任意宽度的矩形 Schubert 板把全部列延长一行时，旧行严格交错新行，行差严格交错旧行。允许任意 [0,1] 独立列权及更一般的移位二项式非负组合。

证明旧行和行差的 Jacobi 降阶具有完全相同的权变换，用正特征向量将目标权提升至任意大秩，再保持严格交错逐级下降。

[原文](../phase-eleven/full-height-columns/schubert/all-ranks-rectangle-interlacing.md) · [v1 发行](https://doi.org/10.5281/zenodo.25117695)

## [集合划分零点与交错](../phase-eleven/partition-zeros/README.md)

### ML-GAMMA-PHASE-PHYSICAL-MASS

先取行极限，再令 \(\rho=\log(1+\kappa)\sim c\sqrt j\)，相位 \(2\pi j/\rho\) 模 \(2\pi\) 收敛。非实根比例上下极限一致，等于极限测度的非实质量，所有相位均有有限分段求和公式。

在各主导区间计算调和函数法向跳跃，再用实际共轭奇点的相角变化数出实根。

[原文](../phase-eleven/partition-zeros/ordered/phase-mass.md) · [核验](../phase-eleven/partition-zeros/verification/phase-mass.log)

### ML-GAMMA-PHASE-REAL-GAPS

在同一对数尺度下，极限测度限制到实轴后的支撑只有一段或两段。两段恰在相位分数的既约分母为偶数且大于二，并满足定理 2 的严格代价界时出现。

固定半径下相位优势除以角度平方严格递减。只有反相分支能产生内部缺口。

[原文](../phase-eleven/partition-zeros/ordered/phase-mass.md) · [核验](../phase-eleven/partition-zeros/verification/phase-mass.log)

### ML-GAMMA-PHASE-SQUARE-ROOT-OPENING

固定非零绝对相位 \(\beta\)，设 \(\nu-\sin\nu=\beta,\ \epsilon=1-\cos\nu-2\pi^2/c^2\downarrow0\)。非实比例为 \(\sqrt{6\epsilon}/\pi-(3/2\pi)\cot(\nu/2)\epsilon+O_\beta(\epsilon^{3/2})\)。

排除成本更高的分支，分别反演折点左右的两个切换半径。

[原文](../phase-eleven/partition-zeros/ordered/phase-mass.md) · [核验](../phase-eleven/partition-zeros/verification/phase-mass.log)

### ML-GAMMA-PHASE-ODD-DENOMINATOR

有限代价相图的实质量随正代价和相位联合连续。令代价趋零，固定相位的极限仅在奇分母有理数 \(p/Q\) 处非零，值为 \(1/Q\)。在角误差与代价平方根同阶时由定理 4 的单变量极值积分给出过渡。

在各半径上沿余数类逼近最优角，以可积的相角偏导控制积分。

[原文](../phase-eleven/partition-zeros/ordered/phase-mass.md) · [核验](../phase-eleven/partition-zeros/verification/phase-mass.log)

### ML-GAMMA-SUPERCRITICAL-ACTUAL-FRACTION

先取行极限，再令 \(\sqrt j=o(\rho),\ \rho=o(j)\)。若 \(2\pi j/\rho\) 的极限角为无理或偶分母相位，实根比例趋零。奇分母 \(Q\) 时由角误差除以 \(\pi\sqrt{2j}/\rho\) 的极限给出 \(\mathcal P_Q(\alpha)\)，含零偏移 \(1/Q\) 与无限偏移零。

按余数类连续插值，排除相邻格点在实区间上持续并列。分段计数真实零点后用弱收敛给上界。

[原文](../phase-eleven/partition-zeros/ordered/fast-shape.md) · [核验](../phase-eleven/partition-zeros/verification/phase-mass.log)

### ML-GAMMA-SUPERCRITICAL-COMPLEX-LAW

同一尺度上，无理极限相位给出旋转不变势 \(W(|a|)\)。有理相位的复零点测度收敛当且仅当缩放后的绝对角误差在扩展非负轴收敛。有限非零偏移的极限由正面密度和等重射线组成，零偏移仅余射线部分。

证明复势的局部一致极限，在光滑区域微分最优值，在角平分线上计算法向跳跃，以不同势的有界调和差区分子列。

[原文](../phase-eleven/partition-zeros/ordered/fast-shape.md) · [核验](../phase-eleven/partition-zeros/verification/phase-mass.log)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-THREE-DIGITS-OUTSIDE-PRIME

任意三个避开字面模 5、15 类的五进首位中，至少五个指定这些首位的五倍模数另含大于 5 的素因子，且其五进深度权和严格大于 190/63。

逐层避开三个指定模数，三组必须各自覆盖同一余集。按外项投影与交集权排除总数至多四。

[原文](../phase-eleven/erdos-selfridge/five-outside-prime.md)

## [满高双列与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-ROW-DIFFERENCE-ROOT-ORDER

满高旧板的行差分量 R_m 的每个 gamma 根随 m 严格右移，直至最后两个分量与低一秩空板的根重合。R_m/E 在非极点负实数处至多从负到正变号一次。

以环递推构造实根保持乘子，比较两族 Laguerre 多项式，在符号增量的零点给出严格交错。

[原文](../phase-eleven/full-height-columns/schubert/row-difference-root-order.md)

## [满高双列与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-ALL-RANK-ARBITRARY-ROW

满高 Schubert 旧板在任意秩 n≥2、任意宽度和任意延长列数下，旧行严格交错新行，行差严格交错旧行。允许所有 [0,1] 独立列权及任意按集包含不减的新行因子。

在旧行根处利用全延长和式严格为正，按行差分量的单次变号转移到部分延长。乘积权以嵌套条件抽样给出所需单调性。

[原文](../phase-eleven/full-height-columns/schubert/all-ranks-arbitrary-row.md) · [v1 发行](https://doi.org/10.5281/zenodo.25117695)

## [集合划分零点与交错](../phase-eleven/partition-zeros/README.md)

### ML-GAMMA-FIXED-SHAPES-ALL-SHIFTS

每个固定 \(j\ge4,A_0>0\) 有 \(n_0\)，所有 \(n\ge n_0,\ 0<a\le A_0,\ 0\le\lambda\le1\) 独立双参数行均简单负实，行距 \(1,\ldots,j\) 严格交错。

圆周上比较标记商，证明最近奇点只发生一次正实折叠。紧参数两奇点的差商和外部展开排除共同根。

[原文](../phase-eleven/partition-zeros/ordered/fixed-shapes.md) · [核验](../phase-eleven/partition-zeros/verification/fixed.log)

### ML-GAMMA-ABSOLUTE-ROW-WINDOW

存在绝对 \(N\)，所有 \(n\ge N,\ j\ge2,\ 0<a\le1,\ 0\le\lambda\le a\)，对应行简单负实且与后 \(1,\ldots,j\) 行严格交错。特别地涵盖全部单位 Gamma 形状。

大阈值全行与其余有限个固定阈值最终定理拼合。

[原文](../phase-eleven/partition-zeros/ordered/finite-reduction.md) · [核验](../phase-eleven/partition-zeros/verification/fixed.log)

### ML-GAMMA-ABSOLUTE-SMALL-SHAPES

存在绝对 \(\epsilon>0\)，所有 \(j\ge2,n\ge0,\ 0<a\le1,\ 0\le\lambda\le\min(a,\epsilon)\) 同时全行、全允许行距严格交错。特别地 \(0<\kappa\le\epsilon\) 不依赖阈值。

固定阈值小尺度区间只需对有限个阈值取最小值。

[原文](../phase-eleven/partition-zeros/ordered/finite-reduction.md) · [核验](../phase-eleven/partition-zeros/verification/fixed.log)

### ML-GAMMA-FINITE-SEMIALGEBRAIC-REDUCTION

在单位参数三角形内，全阈值全行的严格窗口、仅相邻窗口或仅简单负实根的成功集，分别由有限多个行测试确定，均为相对开且在有理数上半代数。单位 Gamma 对角线的各集合只有有限多个区间，端点均为实代数数。

只需测试 \(2\le j\le n<N\)，固定行的根序可作实量词消去。

[原文](../phase-eleven/partition-zeros/ordered/finite-reduction.md) · [核验](../phase-eleven/partition-zeros/verification/fixed.log)

### ML-GAMMA-LINEAR-PHASE-BOUNDARY

在独立单位参数下，\(1+a\ge\lambda/\log(1+\lambda)\) 时，所有充分大阈值的整段一次行零点严格向右。任一固定反向严格不等式使前两条一次行最终反序，右端在零取连续值。

更新系数下界及对数导数给出一次项增长，常数项用一阶比值展开。

[原文](../phase-eleven/partition-zeros/ordered/finite-reduction.md) · [核验](../phase-eleven/partition-zeros/verification/fixed.log)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-SIX-TRIPLE-CENTRES-EQUALITY

经过平面六个互异点中至少三点的单位圆最多八个。全部取等点集与圆心集共心对称，恰有两种关联类型，分别得到完整参数式。

逐点删去后调用五点上界，按点对共圆重数的亏量二正则多重图分类，共弦中点公式恢复两族坐标。

[原文](../phase-eleven/unit-distance/six-sites-contact-extremizers.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-HALF-CIRCLES-EXACT

经过平面 2k 个互异点中至少 k 点的单位圆数的最大值在 k=2,3,4,5,6,≥7 时依次为 12,8,8,4,4,2。圆心须避开该点集时数值相同。

利用点对、圆对关联上界，五圆十点时交换圆心与已知点调用五点引理。各参数给出构造。

[原文](../phase-eleven/unit-distance/half-unit-circles.md) · [v1 发行](https://doi.org/10.5281/zenodo.25118427)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-FIVE-PROJECTED-FIFTEEN

在所有模数大于一且两两不同的有限奇数覆盖中，至少有十五个模数是五的倍数。

对一个首位组选择代价较低的素数投影，另三组逐层取交。穷尽十四项的规范约数闭集和深层分支。

[原文](../phase-eleven/erdos-selfridge/five-projected-fibres.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-DIAGONAL-BEZOUT-15

固定时间三元齐次式 H_n 在 1≤n≤15 时实稳定。时间十四的独立位置反例在位置变量合并后成为实稳定多项式。

用奇数步导数对的 Bézout 矩阵统一推出后两步实根性，整数插值后对正半轴两个区间验证行列式严格为正。

[原文](../phase-eleven/gessel-lin-zeng/diagonal-bezout-certificate.md) · [v2 发行](https://doi.org/10.5281/zenodo.25117280)

## [集合划分零点与交错](../phase-eleven/partition-zeros/README.md)

### ML-GAMMA-ORDERED-REAL-RECURRENCE

对 \(j\ge10^8\)，指数为 1、任意 \(0\le\lambda\le1\) 的规范化行在所有行号均简单负实且与后 \(1,\ldots,j\) 行严格交错，含有序点。

延迟和在同号段上单调下降。按固定比例分块，用未消耗的质量排除首次过快的下降。

[原文](../phase-eleven/partition-zeros/ordered/ordered-direct.md) · [核验](../phase-eleven/partition-zeros/verification/direct.log)

### ML-GAMMA-UNIT-REAL-RECURRENCE

对 \(j\ge10^{100}\)，任意 \(0<a\le1,\ 0\le\lambda\le a\)，双参数行在所有行号均简单负实，行距 \(1,\ldots,j\) 严格交错。包括整个单位 Gamma 区间。

归一化后控制带变系数的延迟和。单独隔离极小形状时初始段的跳跃，用同号段比较取代复积分。

[原文](../phase-eleven/partition-zeros/ordered/gamma-direct.md) · [核验](../phase-eleven/partition-zeros/verification/direct.log)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-SINGLETON-FIVE-SIXTEEN

在所有模数大于一且两两不同的有限奇数覆盖中，至少有十六个模数是五的倍数。

将单元素组约束并入可吸收素数投影，改进行内七、八个深层类的容量，完整排除十五项。

[原文](../phase-eleven/erdos-selfridge/singleton-five.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-EIGHT-FOUR-CENTRES-EQUALITY

八点确定八个各过至少四点的单位圆，当且仅当已知点和圆心来自四个单位向量的偶子集和与奇子集和的同一平移，且两组各自位置互异。点圆关联图必为四维立方体。

二正则亏数图的二圈归到六点分类，单边情形通过对偶缺边与共弦中点恒等式排除。

[原文](../phase-eleven/unit-distance/eight-sites-contact-extremizers.md) · [v1 发行](https://doi.org/10.5281/zenodo.25118427)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-ODD-BEZOUT-ENDPOINTS

奇数 n=2l+1 的 Bézout 判据行列式为 z^{l(l+1)} 乘 n(n−1) 次多项式，常项与首项系数均正。矩阵在整条负半轴及正半轴两端正定。

分开固定 q 与 q=−zt 的根，逐个控制导数比的正留数，代入 Vandermonde 行列式乘积。

[原文](../phase-eleven/gessel-lin-zeng/diagonal-bezout-endpoints.md)

## [集合划分零点与交错](../phase-eleven/partition-zeros/README.md)

### ML-PART-LEAN-GRAEFFE-CHAIN

Lean 证明任意有限带符号 Graeffe 链的终项满足严格 Kurtz 条件即推出首项实分裂。首项系数非负且常数项为正时，所有根简单负实。各行允许不同的链长。

共轭与求导回推单根性，逐个分解复二次因子并下降到实数。终项用有理探针、交错符号和介值定理。

[原文](../phase-eleven/partition-zeros/lean/SplitBack.lean) · [核验](../phase-eleven/partition-zeros/verification/chain.log) · [v1 发行](https://doi.org/10.5281/zenodo.25117011)

### ML-PART-LEAN-NINE-PREFIX

阈值九的原始整数递推在 \(0\le n<36\) 的各行实分裂，根单且严格为负。一般整数区间检查成功时同样成立。

证明整数列表测试的可靠性，在内核内直接归约首段。

[原文](../phase-eleven/partition-zeros/lean/Prefix.lean) · [核验](../phase-eleven/partition-zeros/verification/prefix.log)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-PLANAR-SIX-POINT-CLOSURE

对固定 1693 点七边形底图，任意加入至多六个平面点，并补齐全部单位距离边，色数仍为五。保留该底图的六色构造至少需要七个新增点。

在旧度和大分量归约后，以双底色库和平均阻断数无遗漏分枝，所得 73 个例外组由完整五染逐边补证。

[原文](../phase-eleven/unit-distance/planar-six-point-closure.md) · [v1 发行](https://doi.org/10.5281/zenodo.25118427)

## [满高板与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-TWO-TERMINAL-ORDER

对 N≥2 与实数 c>N−1，分量 C(c,m+1)E_N−F_{N,m+1} 的各根随 m 严格右移至空板根，非末项也随 c 严格右移。参数边界锐利。

连续改变 Laguerre 增量的斜率，在其各根判号。取 c=N 后按最后两个正内部时刻分解行差。

[原文](../phase-eleven/full-height-columns/schubert/two-terminal-root-order.md)

## [集合划分零点与交错](../phase-eleven/partition-zeros/README.md)

### ML-GAMMA-ORDERED-CUTOFF-SIXTY

对全部整数 \(j\ge60,\ n\ge0\)，有序点的行多项式有简单负实根，与后 \(1,\ldots,j\) 行均严格交错。该结论同时适用于指数 1 下 \(0\le\lambda\le1\) 的独立尾部尺度。

把短块尾和与标记卷积的差写成精确一阶差分。后一区段的保留量吸收边界项，再用延迟方程跨过符号变化。

[原文](../phase-eleven/partition-zeros/ordered/ordered-sixty.md) · [核验](../phase-eleven/partition-zeros/verification/sixty.log)

## [满高板与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-DIRECT-HORIZONTAL-DESCENT

任意满高旧板接任意一行，若 r=min(n−1,正权列数)≥2 且每列独立权至多 r/(r−1)，则两秩及行差严格交错。r≤1 时列权不限。该界对一次降阶的权重比判据锐利。

标记并删除横步计算新行降阶权。大小权重比单调与低一秩空板根隙同时给出旧行根的两侧界，再对行差分量按延长方式比较。

[原文](../phase-eleven/full-height-columns/schubert/direct-horizontal-descent.md)

## [满高板与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-TWO-HEIGHT-EMPTY-INTERLACER

每个秩 s≥3、列高取 s−1 或 s−2 的 Schubert 板，在任意非负选列集权下均由低一秩空板严格交错。

把两种剥离项写成同一对角乘子下的相邻 Laguerre 组合，在低两秩空板符号的零点比较。

[原文](../phase-eleven/full-height-columns/schubert/two-height-empty-interlacing.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-SEVEN-AT-MOST-ONE-LOW

1693 点底图的任意七点非五染扩张至少六点在 38,059 个已知高接触位置内。若有一低接触点，它至多有三个候选。

有限域投影保留所有可能单位边，共弦与正三角旋转恢复低接触点，对双中心和三中心剩余组验证度数与五染。

[原文](../phase-eleven/unit-distance/seven-multiple-centres.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-HALF-CIRCLE-ALL-EQUALITY

在平面 2k 点上经过至少 k 点的单位圆数达到最大值的构型已对 k≥2 全部刻画。十点四圆有四种关联型，十二点四圆必须取全部十二个互异交点。

双计数十点的单重、二重、三重关联，判定四种可行类型并分别构造，结合六点和八点分类完成全参数刻画。

[原文](../phase-eleven/unit-distance/half-unit-circle-equality.md) · [v1 发行](https://doi.org/10.5281/zenodo.25118427)

## [集合划分零点与交错](../phase-eleven/partition-zeros/README.md)

### ML-PART-CRITICAL-JOINT-LAW

普通划分 \(r=W(n),j/r^{3/2}\to b>0,j/r\bmod1\to\alpha\) 时，按整行次数归一的对数半径与方向联合零点律为指数分布与有限角测度的积。角权重是 \(\min_h\{b^2h^2+\|y-h\alpha\|^2\}\) 切换时的中心跳幅。

大标记将原积分限制到有限个角格点。在移动的对数半径区段上计算局部次调和极限，取分布拉普拉斯后按行求和。

[原文](../phase-eleven/partition-zeros/ordinary/bulk.md) · [核验](../phase-eleven/partition-zeros/verification/bulk.log) · [v1 发行](https://doi.org/10.5281/zenodo.25117011)

### ML-PART-CRITICAL-REAL-FRACTION

同一临界带内，负轴最小共轭类唯一时实根比例趋于 \(1-2\|h\alpha\|\)。并列时恰有两个类，实根比例的全部可达极限恰为两权重之间的闭区间。重实根占比趋于零。

保留次阶鞍点差，以相位和导数计数真实过零。模二中点排除三类并列，整数取整实现任意差分偏移。

[原文](../phase-eleven/partition-zeros/ordinary/bulk.md) · [核验](../phase-eleven/partition-zeros/verification/bulk.log) · [v1 发行](https://doi.org/10.5281/zenodo.25117011)

### ML-PART-CRITICAL-BOUNDARY-MASS

在 \(b^2=\alpha(1-\alpha)\) 上，若 \(\sqrt r[b_n^2-\alpha_n(1-\alpha_n)]\to c\)，非实比例极限为 \(2\|\alpha\|\int_{c+b(1-2\alpha)(1-v)+b/(e^v-1)<0,\ v>0}e^{-v}dv\)。右半相界的非实比例按平方根开启。

比较主周期和第一次周期的次阶代价。

[原文](../phase-eleven/partition-zeros/ordinary/bulk.md) · [核验](../phase-eleven/partition-zeros/verification/bulk.log) · [v1 发行](https://doi.org/10.5281/zenodo.25117011)

### ML-PART-CRITICAL-HALF-REAL-REMAINDER

临界带内若 \(0<b<1/2,\alpha=1/2\)，非实根比例趋于一，仍有 \(\Omega_b(\lfloor n/j\rfloor(|\alpha_n-1/2|+r^{-1/2}))\) 个简单负根，并有避开退化点的局部精确渐近式。

展开退化相位的第一项漂移与导数，在两个互不相交的紧区间中至少有一个保留净相位变化。

[原文](../phase-eleven/partition-zeros/ordinary/bulk.md) · [核验](../phase-eleven/partition-zeros/verification/bulk.log)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-STRICT-MAJORITY-EQUALITY

对 2≤k≤n<2k，给出 n 个平面互异点中至少 k 点所确定的单位圆数达到最大值的全部条件。五点三接触有三类，七点四接触有两型。

按覆盖并集和点对计数分析。五点用缺边图判别，七点排除第三个三重交点。

[原文](../phase-eleven/unit-distance/strict-majority-equality.md) · [v1 发行](https://doi.org/10.5281/zenodo.25118427)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-SEVEN-LOW-DEGREE-FOUR

若固定 1693 点七边形底图添加七个平面点后不能五染，则每个新增点都有旧邻点，且至多一点旧度为一，此点若存在则新增度恰为四。

以单位边或指定锚点恢复可能的圆心，按圆周度数补齐末点并在底图五染库中求共同支持。

[原文](../phase-eleven/unit-distance/seven-high-degree-centre.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-SEVEN-ALL-TWO-CONTACT

给固定 1693 点七边形底图新增七个平面点，若所得单位距离图不能五染，则七点均属于已有 38,059 个两旧邻位置。

穷尽四个圆周邻点的星形分枝与两余点补全，逐边验证可用底色，排除恰有一个旧邻点的新增点。

[原文](../phase-eleven/unit-distance/seven-four-neighbours.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-SEVEN-ALL-INSIDE-THIRD-LAYER

给固定 1693 点七边形底图加七点后若不能五染，则所有新增点均来自第三分母层的 31,677 个两旧邻位置。

对涉及模外点的真边做精确筛选，按五度必要条件补全，再对与前缀相邻或分离的余点求共同底色。

[原文](../phase-eleven/unit-distance/seven-exterior.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-FIVE-OUTSIDE-PRIME-DEEP

奇数互异覆盖中，任意三个避开模 5 和 15 类的五进首位若恰有五个含大于五的素因子的五倍模数，其中至少一个是二十五的倍数。

分类两种非空组大小，用同余或互斥的模七投影及每组三进纯项权重估计排除五个外项都只含一次五。

[原文](../phase-eleven/erdos-selfridge/five-outside-prime-direct.md)

## [集合划分零点与交错](../phase-eleven/partition-zeros/README.md)

### ML-GAMMA-UNIT-CUTOFF-TEN-THOUSAND

任意 \(0<a\le1,\ 0\le\lambda\le a\)，阈值 \(j\ge10000\) 的双参数行在所有行号均简单负实，行距 \(1,\ldots,j\) 严格交错。特别地覆盖 \(0<\kappa\le1\) 全部 Gamma 形状。

把首次延迟的奇异系数放回完整区段求和，利用前 j 个权重总和至多 2j。保留长段尾部，用阶乘界吸收前端漏项。

[原文](../phase-eleven/partition-zeros/ordered/gamma-ten-thousand.md) · [核验](../phase-eleven/partition-zeros/verification/ten-thousand.log)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-FIVE-SEVENTEEN

若有限组同余类覆盖整数且模数互异、全奇并大于一，则其中至少十七个模数被五整除。

约数压缩和四组投影给出 12763 个候选。素数幂余类划分后仅余两型各八个分组，再分三进首位质量作有理数比较。

[原文](../phase-eleven/erdos-selfridge/five-seventeen.md) · [v1 发行](https://doi.org/10.5281/zenodo.25118702)

## [满高板与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-TWO-TERMINAL-SINGLE-COMPARISON

满高板连续追加两行时，若中间行非空贡献的剥离项严格交错双强制多项式 Y，则所有允许的第二次延长均有严格行差交错与行间交错。初秩 2 至 12、宽 1 至 8 时此条件恒成立。

在中间行的根处对满高选列项与双强制项分别用相反方向的单调重加权。有限范围用精确负余式链复算。

[原文](../phase-eleven/full-height-columns/schubert/two-row-comparison.md)

## [集合划分零点与交错](../phase-eleven/partition-zeros/README.md)

### ML-PART-PASCAL-FARTHEST-SHIFT

阈值 \(j\ge2\)，短块权正且非增。严格相邻交错到第 \(N\) 行即推出此前缀所有行距 \(1,\ldots,j\) 严格交错。若 \(N\ge j-1\)，还能推出 \(P_{N+1-j}\prec P_{N+1}\)。

Pascal 和对长块插入项与标记导数给出正组合，利用两个端点夹住中间行。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-new.md) · [核验](../phase-eleven/partition-zeros/verification/singleton.log)

### ML-PART-SINGLETON-RAY

设短块权正且非增。提高单例权会保持严格交错的前缀，并使各根左移。固定 \(j\ge3\) 和其他短块权，在 \(c\ge w_2\) 上，若有限前缀有失败，成功射线的端点是相邻行结式乘积的最大实根，最早失效边的同序根横截相交。

对单例权求导使行号降低。最远行距提供共同前驱，排除不利方向的首次接触。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-new.md) · [核验](../phase-eleven/partition-zeros/verification/singleton.log)

### ML-PART-LOGCONCAVE-TWO-FREQUENCIES

无内零的对数凹概率序列支撑在至多 \(N\) 个连续整数上。\(0\le u<2\pi/N,\ u\le v\le\pi\) 时，特征函数模比 \(|\phi(v)|/|\phi(u)|\) 的最大值由点质量或整段均匀分布实现。连续单位区间的上确界为 \(\max(1,|\operatorname{sinc}(v/2)|/\operatorname{sinc}(u/2))\)，其中 \(0\le u<2\pi,\ v\ge u\)。

相位约束局部化到等比段，加角不等式把候选长度化到两端。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-fourier.md) · [核验](../phase-eleven/partition-zeros/verification/review.md)

### ML-PART-EXPONENTIAL-TAIL-ANGULAR-MINIMUM

每个 \(j\ge2,\ R>0\) 上，指数尾 \(\Re\sum_{k\ge j}(Re^{i\theta})^k/k!\) 的上半圆唯一全局最小值都在首个正驻点。

双频极值压低远弧。近弧用两个 Beta 积分的相位顺序与严格下穿。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-fourier.md) · [核验](../phase-eleven/partition-zeros/verification/review.md)

### ML-PART-UNBOUNDED-SINGLETON-WINDOW

固定 \(j\ge4\)，其余短块权可在任意正紧集中变化，单例权 \(c\ge c_0>0\) 不设上界。存在统一 \(N\)，使 \(n\ge N\) 的各行均简单负实且与后 \(1,\ldots,j\) 行严格交错。

在负轴排除双零和两行共同零。分离鞍点用共轭振幅，折点用立方积分与导数，外端使用同一尺度的相邻循环截面差。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-contact.md) · [核验](../phase-eleven/partition-zeros/verification/review.md)

### ML-PART-SINGLETON-CRITICAL-VALUE

令除单例外权重全为 1，在 \(c\ge1\) 上要求所有行、行距 \(1,\ldots,j\) 严格交错。\(4\le j\le8\) 时全部成功。每个 \(j\ge9\) 存在代数数 \(c_j>1\)，成功集恰为 \((c_j,\infty)\)。

一致最终定理把问题约化为有限前缀，再应用单例射线与原有全分类。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-contact.md) · [核验](../phase-eleven/partition-zeros/verification/review.md)

## [满高板与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-TWO-ROW-BINOMIAL-ORDER

满高板连续追加两行的中间行剥离项在 P 基中的系数 d_j 除以二项式 C(W+2,j+2) 后在分母正的初段严格递减，余下各 d_j 非正。

把所需相邻差展开到短列数 S 的二项式基，利用两侧余量与相邻二项式的精确比值控制唯一可能的负项。

[原文](../phase-eleven/full-height-columns/schubert/two-row-binomial-order.md)

## [满高板与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-TWO-ROW-ALL-RANKS

单位权 Schubert 旧板秩 s≥3，列高任取 s−2 与 s−1。任意部分满高列延长一格后，旧行严格交错新行，行差严格交错旧行。

把中间行剥离项和双强制项转入相邻阶 Laguerre 符号。用同一个多项式的导数与宽度递推表示以及有符号权的严格比值顺序先后比较两侧，再用对角乘子与第二行重加权传回。

[原文](../phase-eleven/full-height-columns/schubert/two-row-all-ranks.md) · [v1 发行](https://doi.org/10.5281/zenodo.25117695)

### ML-SCHUBERT-THREE-TOP-HEIGHTS-ALL-RANKS

对任意秩 r≥4，单位权 Schubert 板的各列高度任取 r−3、r−2、r−1，列数不限，其 Z 多项式有 r 个简单负根。

把三种列高依次视为矩形上不延长、只延长一次与连续延长两次的列，应用两行全秩严格交错。

[原文](../phase-eleven/full-height-columns/schubert/two-row-all-ranks.md)

## [集合划分零点与交错](../phase-eleven/partition-zeros/README.md)

### ML-GAMMA-ORDERED-ROOT-SIGN-CONES

对每个 \(5\le j\le16\) 和任意 \(n\ge0\)，有序划分行均有简单负实根，并与随后 \(1,\ldots,j\) 行严格交错。

在较早行的根处反向读取递推。利用先前窗口限制历史的符号变化频率，对两级标记权施加线性约束。整数乘子排除每个允许分支，阶乘尾由几何级数控制。

[原文](../phase-eleven/partition-zeros/ordered/ordered-cones.md) · [核验](../phase-eleven/partition-zeros/verification/cones.log)

## [Schubert 行锥与跑者临界构型](../phase-eleven/row-cones-and-runner-thresholds/README.md)

### ML-RUNNER-58-62-FIXED-SPEED-CONTACT-MINIMA

对 58 至 62 人的五个仿射临界配置，固定全部速度，严格覆盖全部原临界时刻的最少改相数依次是 25、2、26、2、3。相位半宽为正且不超过各自非接触余量时，依次为 51、17、53、28、28。

分别计数余类的所有临界提升、奇速窗口和非网格接触，用有理相位表与不同速度的匹配同时达到各界。

[原文](../phase-eleven/row-cones-and-runner-thresholds/runner/fixed-speed-contacts.md)

### ML-RUNNER-58-62-FAST-ANCHOR-PAIR

固定五套仿射构型的速度，全部相位同时变动不超过 22/2183、47/4860、46/4697、49/5270、52/5859 圈时，58 至 62 人相应的全时间半径仍至少为 1/(n+1)。

两个反向接触随同一快轨迹平移，选择慢轨迹外移的一侧，再向快轨迹外侧移动至两项相等或达到第三轨迹余量。

[原文](../phase-eleven/row-cones-and-runner-thresholds/runner/fixed-speed-contacts.md)

## [Schubert 行锥与跑者临界构型](../phase-eleven/row-cones-and-runner-thresholds/README.md)

### ML-RUNNER-LOCAL-PHASE-DIMENSION

在覆盖半径严格介于零和半圈的配置处，每个最高峰从正端点到负端点各选一条边，固定速度下存在任意小的严格改进当且仅当某个选边图无圈。局部极小点附近极小值集维数等于最大强连通分量个数。

最高峰的仿射接触函数交点给出精确局部公式。相位增量除以速度后，每个选边图的可行锥正是强连通缩图的序锥。

[原文](../phase-eleven/row-cones-and-runner-thresholds/runner/local-phase-volume.md)

### ML-RUNNER-LOCAL-PHASE-LEADING-VOLUME

非退化半径的固定速度局部极小点附近，独立均匀小盒的近极小概率在归一化容差零点右侧为有理多项式，首项次数为极小集余维。五个仿射配置从 58 至 62 人依次为 20、8、21、9、7 次，首项常数均显式求出。

把容差不等式写成有限个有界多面体的并，强连通分量给出同阶上下界。对五个配置分离不相交的反向约束，再按最大剩余变量做有理积分。

[原文](../phase-eleven/row-cones-and-runner-thresholds/runner/local-phase-volume.md)

## [集合划分零点与交错](../phase-eleven/partition-zeros/README.md)

### ML-GAMMA-ORDERED-MEDIUM

有序集合划分在 \(15\le j\le59\) 的任意行均具有简单负根，全部行距 \(1,\ldots,j\) 有向严格交错。

对任意负标记归纳各个同号段。用有限多项式乘子排除首次过快下降，零开头的同号段再多走一步。

[原文](../phase-eleven/partition-zeros/ordered/ordered-medium.md) · [核验](../phase-eleven/partition-zeros/verification/medium.log)

### ML-GAMMA-ORDERED-ALL-ROWS

对每个整数 \(j\ge2,n\ge0\)，按大小至少 \(j\) 的块数计数的有序集合划分行具有 \(\lfloor n/j\rfloor\) 个简单负根，相距 \(1,\ldots,j\) 的行严格交错，后行对应根更靠右。连续 \(j+1\) 行的窗口最优。

统一在旧行根处检验前后符号。低阈值用已有结论，5–16 用整数乘子排除反向递推中的所有可达失效历史，15–59 用有限乘子约束同号段，60 起用区段求和。

[原文](../phase-eleven/partition-zeros/ordered/all-orders.md) · [核验](../phase-eleven/partition-zeros/verification/review.md) · [v1 发行](https://doi.org/10.5281/zenodo.25117011)

### ML-PART-THREE-UNBOUNDED-SINGLETON

普通划分阈值 3，单例权 \(c\ge c_0>0\) 无上界，二元块权 \(b\in[b_0,b_1]\subset(0,\infty)\)。所有充分大行均有简单负根，行距 1–3 有向严格交错，起点对该权重区域一致。固定 \(b\) 后全行成功集在 \(c\ge b\) 上是整个半轴或由有限前缀相邻接触决定的开射线。

以两个局部乘子同时检验重根和两行共根。大半径时分别用折叠鞍点、变形指数函数和奇数峰的双边 theta 级数排除共同零点。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-three.md) · [核验](../phase-eleven/partition-zeros/verification/review.md)

### ML-GAMMA-COMMON-POSITIVITY-EDGE

阈值 \(j\ge2\)，尺度 \(0\le\lambda\le1\)，任意独立指数 \(a>0\)。\(D_b=1-X+bY\) 时所有行 \([z^n]D_b^{-a}\) 的公共正值集在 \(b\ge0\) 上恰为 \([0,\max_{x>0}(X(x)-1)/Y(x)]\)。端点处 \(-\log D_b\) 每个正次系数严格正，越过端点后两列系数均有无穷多个正项和负项。

用乘子消去分母正实重根缩放后的正系数，再证明乘子带来的对数项逐项严格正。反向用 Pringsheim 定理。

[原文](../phase-eleven/partition-zeros/ordered/gamma-fold.md) · [核验](../phase-eleven/partition-zeros/verification/gamma-fold.log)

### ML-GAMMA-SAME-RANK-WINDOW

阈值 \(j\ge4\)，尺度 \(0\le\lambda\le1\)，任意独立指数 \(a>0\)。若前缀中的各行有简单负根，且同秩根逐行严格右移，则前缀全允许行距严格交错，下一行有简单负根并满足最远行距的严格比较。

以一次乘子对消首个长尾项，结合正值区间端点证明加权最大值位于最近窗口。尾部无法改变最远比较的根处符号。

[原文](../phase-eleven/partition-zeros/ordered/gamma-window.md) · [核验](../phase-eleven/partition-zeros/verification/gamma-window.log)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-WEIGHTED-TERMINAL-ROTATION

存在一个 67 点单位距离图，96 个计重长 √3 点对中每份真五染至少八个同色。至多 134 点上有 133 个计重长二点对，在任意真染色中至多 66 个同色。若另有有限长 √3 点对表使真五染同色率严格小于 34/399，即可构造恰需六色的有限单位距离图。

在两个旋转的六轮层中把直径两两配对，利用共端点的单位弦互斥。长二折线通过二次旋转传播同色，最后用显式有限平移、转动平均比较各表。

[原文](../phase-eleven/unit-distance/weighted-terminal-criterion.md)

## [Vizing 与独立点复制](../phase-eleven/vizing/README.md)

### ML-VIZING-VERTEX-CUT-MAX-DEGREE-PACKING

记 k 为 F 的支配数，r 为最大度点中闭邻域两两不交的最大点数。当 n≥kΔ、κ≥2r(Δ+1−n/k) 时，任意搭档 H 和任意非负列成本均有常数一的分数支配投影。若第二式严格且 n>2k，普通乘积下界可再加 H 中含边分量数。

特化 Wu–Peng 两色构造，逐列扣除已覆盖区域的内边界，并以点连通度和最大度点的打包数控制费用。等号时由空列的三个非空邻列作交换。

[原文](../phase-eleven/vizing/vertex-cuts-and-plane-incidence.md)

### ML-VIZING-FINITE-PLANE-INCIDENCE

所有阶数 q≥2 的有限射影与仿射平面关联图 F 分别以 k=2q 和 k=2q−1 对每个搭档 H 满足 γ(F□H)≥kγ(H)+b(H)，b(H) 计含边分量。普通 Vizing 下界取等恰为无边搭档。

由共线和对偶关系界定闭邻域打包，构造支配集及内点不交路径，逐项满足严格点割判据。

[原文](../phase-eleven/vizing/vertex-cuts-and-plane-incidence.md) · [v1 发行](https://doi.org/10.5281/zenodo.25118129)

## [集合划分零点与交错](../phase-eleven/partition-zeros/README.md)

### ML-GAMMA-UNIT-TWO-HUNDRED

任意 \(j\ge200,\ 0<a\le1,\ 0\le\lambda\le a\) 下，独立尺度的 Gamma 行全都只有简单负根，行距 1 到 \(j\) 全部有向严格交错。特别地对角 \(a=\lambda=\kappa\) 覆盖整个单位形状区间。

归一化单例模型后对短项和延迟项分别做分部求和。首块质量估计独立处理初始项，显式乘子在缺失延迟处保留正余量，连接无限几何尾。

[原文](../phase-eleven/partition-zeros/ordered/gamma-medium.md) · [核验](../phase-eleven/partition-zeros/verification/gamma-medium.log)

## [满高板与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-THREE-HEIGHTS-EMPTY-INTERLACER

对任意 n≥4，列高任取 n−3、n−2、n−1 的 Schubert 板允许每个选列集独立赋有限非负权，空集权一。秩 n−1 空板的 Z 多项式严格交错所有这些 Z 多项式，后者均有 n 个简单负根。

按最后两时刻分成四类。全短组在低一秩 Jacobi 节点用双强制分量和上一行的外向符号判号。仅一根满高的混合组有三个 Laguerre 符号的非负分解，用二阶导数和对角乘子比较两个端点。

[原文](../phase-eleven/full-height-columns/schubert/three-height-empty-interlacing.md) · [v1 发行](https://doi.org/10.5281/zenodo.25117695)

## [集合划分零点与交错](../phase-eleven/partition-zeros/README.md)

### ML-GAMMA-UNIT-HISTORY-CONES

阈值 \(4\le j\le12\)，任意 \(0<\kappa\le1\) 和每一行，Gamma 划分行有 \(\lfloor n/j\rfloor\) 个简单负根，行距 \(1,\ldots,j\) 有向严格交错。

从零形状的圆铺法启动前缀，以整系数结式覆盖到第 8j 行。随后两条变系数递推相减控制全部旧历史，有理区间上用整数乘子排除相邻行的首次失效，最远比较补足全窗口。

[原文](../phase-eleven/partition-zeros/ordered/gamma-cones.md) · [核验](../phase-eleven/partition-zeros/verification/gamma-cones.log)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-DIAGONAL-MIXED-TURAN-TRANSFER

若 3≤n<N、1≤m≤⌊(n−1)/2⌋ 时 f_{n,m}g_{n,m}−f_{n,m−1}g_{n,m+1} 在实轴非负，则到时间 N 为止，f、g 两族各自的相邻项在去掉 1−q 后严格交错，2k−i≤N 的 A_{k,i} 均有简单负根。条件已精确验证至 N=35。

共轭分解给出有理函数留数的模，用 Cauchy–Schwarz 控制同时求导后的行列式，从四个交错关系归纳。整数 Sturm 序列验证有限范围。

[原文](../phase-eleven/gessel-lin-zeng/diagonal-turan-transfer.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-DIAGONAL-FIRST-NEWTON-SHARP

对每个 n≥3 和实数 q≠1，g_{n,0}g_{n,2}<g_{n,1}²/2 且 H_{n,1}>0。q=1 两式均取等。1/2 是第一式的最小统一常数。

对共轭分解的每个极点估算 q∂q−1，保留非零常数余量，以二次平方控制两步递推。q=0 的比值收敛到 1/2。

[原文](../phase-eleven/gessel-lin-zeng/diagonal-first-newton.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-DISTANCE-ODD-SEGMENT-NORM-CLASSIFICATION

对既约 d²=m/n>1/4，上述两条约束的奇数项等长线段表存在，当且仅当 n∈{1,4m−1} 且 Z[1/m,(2m−1)(1+√(1−4m))/2] 有范数 m 的元，此条件可有限判定。平方分子及 m=21 在这两种分母下可行，素数的奇次幂分子均不可行。

以旋转环中的交替有向路径推出范数限制，用成对旋转实现平移。以同余碰撞构造范数一元素，约束各素数的分母。

[原文](../phase-eleven/unit-distance/odd-segment-table-classification.md)

## [集合划分零点与交错](../phase-eleven/partition-zeros/README.md)

### ML-GAMMA-UNIT-ELEVEN-TO-199

任意 \(11\le j\le199\)、\(0<\kappa\le1\) 和每一行，Gamma 划分的零点都简单且为负，行距 \(1,\ldots,j\) 有向严格交错。

在闭形状区间上构造有限乘子。保留初段第二个延迟项，用同号增长的增量抵偿可变权重损失，对终端以首项控制几何尾。定点整数向外舍入核验整个参数段。

[原文](../phase-eleven/partition-zeros/ordered/gamma-bridge.md) · [核验](../phase-eleven/partition-zeros/verification/gamma-bridge.log)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-DISTANCE-67-SQRT3-SHARP

67 点双层轮图的全部 84 对距离 √3 点在任意归一非负权中的 max_w min_{五染 c} p(w,c)=1/12。

加倍原点轮权取得下界，两组五染的 48 个像将每一对恰同色四次。

[原文](../phase-eleven/unit-distance/two-sharp-terminal-tables.md)

### ML-UNIT-DISTANCE-98-DIAMETER-SHARP

98 点、160 条单位边的图色数三。对指定 133 条长二线段、任意 q≥4，归一非负权中的 min_w max_{至多 q 色 c} p(w,c)=66/133，仅等权最优。等权最大值可由三染达到。

偶下标路径给出上界，133 份循环移位的四染给出平均下界，比较相隔两行的等权和推出唯一性。

[原文](../phase-eleven/unit-distance/two-sharp-terminal-tables.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-THIRD-RETAINED-ALL-K

对每个整数 k≥3，等权 Jacobi–Stirling 下降多项式 A_{k,k−3} 有恰好 k+2 个简单负根。

引入修正的三阶矩与三次多项式，实根的定向穿越两次交换变量。用有理函数留数与平方分解控制记忆项，保证判别式严格为正。时间二十用整数 Sturm 起始，更小参数由原阵列证书覆盖。

[原文](../phase-eleven/gessel-lin-zeng/diagonal-third-retained.md)

保留三字母与四字母均已覆盖合法全阶。见 ML-GLZ-FOURTH-RETAINED-ALL-K。 [v2 发行](https://doi.org/10.5281/zenodo.25117280)

## [集合划分零点与交错](../phase-eleven/partition-zeros/README.md)

### ML-GAMMA-UNIT-ALL-ROWS

对所有整数 \(n\ge0,\ j\ge2\) 和所有 \(0<\kappa\le1\)，Gamma 划分行恰有 \(\lfloor n/j\rfloor\) 个简单负根，相距 1 到 \(j\) 的行有向严格交错。任意起点均能保证的最大窗口长 \(j+1\)。

阈值 2、3 用奇点比较，4–12 用根处的全历史界与整数证书，11–199 用参数区间上的同号段乘子，200 起用显式统一乘子。各段均从独立于有序点全阶结论的起点出发。

[原文](../phase-eleven/partition-zeros/ordered/unit-theorem.md) · [核验](../phase-eleven/partition-zeros/verification/review.md) · [v1 发行](https://doi.org/10.5281/zenodo.25117011)

### ML-GAMMA-UNIT-MONOTONE-EDGE

固定整数 \(j\ge2\) 和根顺位 \(i\ge1\)。在归一化标记 \(-t\kappa^{j-1}/j!\) 下，第 \(i\) 小的根模从第 \(ij\) 行起严格下降到精确正值区间端点。收敛对含圆铺法边界的整个 \([0,1]\) 一致。

在超过端点的每个标记处，低于该标记的根数单调增加且不能有上界，否则最终符号固定。紧区间上的单调收敛给一致性。

[原文](../phase-eleven/partition-zeros/ordered/unit-theorem.md) · [核验](../phase-eleven/partition-zeros/verification/review.md) · [v1 发行](https://doi.org/10.5281/zenodo.25117011)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-DIAGONAL-SECOND-NEWTON-SHARP

对 n≥5 及 q≠1，g_{n,1}g_{n,3}<(2/3)g_{n,2}² 且 H_{n,2}>0，q=1 取等。2/3 最优。任意固定 n=2k−i，保留数 0 至 3 的可用等权项逐项向左严格交错。

从三次判别式得牛顿界，令 X=Y−1 并在混合行列式中保留 S−4，用两次配方得严格正的标量下界。q=0 的比值决定常数。

[原文](../phase-eleven/gessel-lin-zeng/diagonal-second-newton.md)

## [Vizing 与独立点复制](../phase-eleven/vizing/README.md)

### ML-VIZING-PROJECTIVE-SPACE-POINT-HYPERPLANE

所有 d≥3 的有限射影空间点与超平面关联图 F 对任意搭档 H 满足非负列权的 Vizing 不等式，系数 γ(F)=2(q+1)。除 PG(3,2) 外普通下界可加含边分量数。PG(3,2) 与每点挂一叶的 K₃₀ 取等。

用邻列实际覆盖的行降低每列的预估费用，按同侧选点数分类。PG(3,2) 在单点邻列按漏行统一付费，并由删点支配构造等号。

[原文](../phase-eleven/vizing/projective-space-incidence.md) · [v1 发行](https://doi.org/10.5281/zenodo.25118129)

## [Vizing 与独立点复制](../phase-eleven/vizing/README.md)

### ML-VIZING-GENERALIZED-QUADRANGLES

任意阶 (q,q)、q≥2 的有限广义四边形关联图对所有搭档及非负列权有系数 2q²+1 的乘积下界。普通下界另加含边分量数。

对删去已选点和遗漏点后的边，沿唯一三步路径对应至一对非关联顶点，再控制遗漏点的外边界。

[原文](../phase-eleven/vizing/generalized-quadrangle-incidence.md) · [v1 发行](https://doi.org/10.5281/zenodo.25118129)

### ML-DOMINATION-GENERALIZED-QUADRANGLE-DIFFERENCE

若有限广义四边形的参数满足 (s−t)²<4(s+t+1)，则其关联图支配数为 2st+1。

用未支配点线的加权计数界对二次式配方，再由距关联边二步的顶点集给上界。

[原文](../phase-eleven/vizing/generalized-quadrangle-incidence.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-DISTANCE-PAIRED-WHEELS-MINIMUM-43

逐方向配对直径的双层轮构造至少含 8 个不同轮、43 个点，最小构型唯一到全等。其 48 对距离 √3 点等权给出五染的最优保证同色率 1/12。

计两侧公共邻轮数迫出 K₄,₄ 去完美匹配，各圆交点唯一确定三向子集和。将 67 点证书限制在两种最小子图上。

[原文](../phase-eleven/unit-distance/minimum-paired-wheels.md)

## [集合划分零点与交错](../phase-eleven/partition-zeros/README.md)

### ML-PART-ORDINARY-SHIFT-SIGN

普通划分 \(j\ge3\) 且单例权 \(c\ge1\)，在相邻交错前缀末行的任一根，下一行所需符号可分解为一个严格正项、一个移位行列式和 \(j-3\) 个短距 Turán 差的正加权和。

旧根处消去标记，再望远镜分解相邻比值。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-signed.md) · [核验](../phase-eleven/partition-zeros/verification/review.md)

### ML-PART-ORDINARY-FINITE-PAST

每个 \(j\ge3\)，任意固定起始段和回溯长，保留全标记微分恒等式的辅助行可在一点通过任意固定阶的近期微分递推与比较，仍给出错误的前向符号。另一构造同时保留正系数、全局大小界、近期标量递推和 Pascal 整行逐点比较。

稀疏远列插值，或用一处远列及一个可选邻项构造层级。两种构造都允许中段偏离真实递推。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-signed.md) · [核验](../phase-eleven/partition-zeros/verification/review.md)

### ML-PART-THREE-RIGHTMOST-STEP

阈值 3，单例权 \(c\ge b>0\)，对块权 \(b\)。若前缀相邻严格交错，则 \(n\ge49\max(1,b)\) 时第 \(n+1\) 行在旧最右根处严格为负。\(b=1\) 时此结论覆盖 \(n\ge3\)。

从二次离散矩中减去一项严格 Wronskian，利用相邻整数之间没有支撑点。起始段用整数余式链和单例权单调性。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-signed-right.md) · [核验](../phase-eleven/partition-zeros/verification/ordinary-signed-start.log)

## [Vizing 与独立点复制](../phase-eleven/vizing/README.md)

### ML-GQ-DOMINATION-ALL-ORDERS

任何有限广义四边形 GQ(s,t)，s,t≥1，其点线关联图支配数恰为 2st+1。

无选点的线都必须入选。由线外唯一投影得每条这样的线与同类线的最少交数，把每点的一份贡献在同类线之间均分，排除 2st 个顶点。上界沿用 Héger 与 Hernandez Lucas 的旗构造。

[原文](../phase-eleven/vizing/generalized-quadrangle-domination.md)

所有参数的支配数见该稿的广义四边形论证。最小集分类仅适用于厚情形。未主张最早发表。 [v1 发行](https://doi.org/10.5281/zenodo.25118129)

## [Vizing 与独立点复制](../phase-eleven/vizing/README.md)

### ML-GQ-MINIMUM-DOMINATING-SETS-ALL-THICK

s,t≥2 的有限广义四边形关联图中，每个最小支配集恰由一条关联边的距离二层与该边一个端点组成，唯一对应旗与端点，总数为 2(s+1)(t+1)(st+1)。

分析分摊取等。各束中心被迫在同一直线上，另一种可能要求 s 整除 t−1，与点图特征值重数的整除条件矛盾。

[原文](../phase-eleven/vizing/generalized-quadrangle-minimum-sets.md) · [v1 发行](https://doi.org/10.5281/zenodo.25118129)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-FOURTH-RETAINED-ALL-K

任意 k≥4 的等权 Jacobi–Stirling 下降多项式 A_{k,k−4} 有 k+3 个简单负根。

利用根速度下界传递三阶根距，以修正四次式导数的三个根为采样点，严格控制平移误差及有理余项。用整数细分验证时间 160 的起点，并独立检查 4≤k≤157。

[原文](../phase-eleven/gessel-lin-zeng/diagonal-fourth-retained.md) · [v2 发行](https://doi.org/10.5281/zenodo.25117280)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-FOURTH-ADJACENT-NEWTON-SHARP

n≥7 时，实数 q≠1 有 g_{n,2}g_{n,4}<(3/4)g_{n,3}²，q=1 取等，常数最佳。固定 n=2k−i 时，保留数从零到四的可用项逐项严格交错且向左移动。

将四次式临界值余量延至降次点，倒数根的离差平方给牛顿式。由穿越方向确定相邻留数，初段逐项核验。

[原文](../phase-eleven/gessel-lin-zeng/diagonal-fourth-adjacent.md) · [v2 发行](https://doi.org/10.5281/zenodo.25117280)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-DISTANCE-98-ALL-142-UNIQUE-MINIMAX

对 98 点图全部 142 个长度二点对和 q≥4，最小化至多 q 色真染色下的最大加权同色率，极值为 66/133，唯一最优归一非负权在指定 133 对上等权、其余全零。

新表平均给七对严格余量，交换第零行迫使另外两对也取零权。其余权由原表循环证书唯一确定。

[原文](../phase-eleven/unit-distance/diameter-all-pairs-minimax.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-DISTANCE-REAL-ODD-SEGMENT-DUAL-NORM

设 d>1/2，ρ 为转角且 ρ+ρ⁻¹=2−1/d²。奇数段表存在当且仅当 d² 与 d²/(4d²−1) 至少一个是 Z[ρ²,ρ⁻²] 中的复范数。若 ρ 阶为 h，则恰当 4 不整除 h 时可行。

用商环约束轨迹，逆元情形由整个旋转环降至偶幂子环。由奇圈实现两种可行转角并以共轭排除其余。

[原文](../phase-eleven/unit-distance/real-distance-odd-segments.md)

### ML-UNIT-DISTANCE-RATIONAL-ANGLE-SHARP-ODD-CYCLE

h=q 或 2q，q≥3 为奇数，d≠1 时有色数三的构型，其全部 q 对该长度上的最优归一权唯一为等权，任意至少三种可用颜色下最小最大同色率为 (q−1)/(2q)。q 为素数时这也是最短的奇数段表。

奇圈的三染经循环平移得到平均值及等号限制，方向指数跨度与素阶最小多项式排除短表。

[原文](../phase-eleven/unit-distance/real-distance-odd-segments.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-DISTANCE-ODD-SEGMENT-PRIME-POWER-SHORTEST

对转角阶为 q 或 2q、q=p^a 为奇素数幂者，最短奇数段表的长度在 h=6 时为 1，在 h=2·3^a、a≥2 时为 2q/3+1，其余为 q。

自相关系数经分圆多项式归并只能有极小的平方和。分类排除更短表，以三个幂的位移路径达到例外界。

[原文](../phase-eleven/unit-distance/prime-power-shortest-segments.md)

## [集合划分零点与交错](../phase-eleven/partition-zeros/README.md)

### ML-GAMMA-EDGE-ALL-ORDERS

固定 \(j\ge2\)、导数阶 \(d\ge0\)，独立 \(0\le a\le A,\ 0\le\lambda\le1\)。取 \(N=n/j\) 及 \(1\le e\le j\)，在非零比例的前段，近端正根与相隔 \(e\) 行的同秩差可展至任意阶，行差误差保留 \(e/j\)。形状与导数阶同时为零时，角坐标误差指数小。

把共轭根参数化后对截断的 Hankel 展开作一致的隐函数反演，在同一圈上相减控制行差。

[原文](../phase-eleven/partition-zeros/ordered/unit-edge.md) · [核验](../phase-eleven/partition-zeros/verification/edge.log)

### ML-GAMMA-EDGE-UNIFORM-ORDER

近端展开对所有 \(j\ge2\) 一致。当 \(j,N=n/j\) 同趋无穷且 \(k=o(N)\) 时，以折点 \(b_*\) 归一，位置偏差、同排间距、相隔 \(e\) 行位移分别渐近于 \(\xi_k^2/(2N^2),(\xi_{k+1}^2-\xi_k^2)/(2N^2),(e/j)\xi_k^2/N^3\)，其中 \(\xi_k\) 为 \(J_{a+d-1/2}\) 正零点。

对数尺度上构造统一二次零点邻域，在外竖线上积分分部保留微小行距因子。

[原文](../phase-eleven/partition-zeros/ordered/unit-edge-uniform.md) · [核验](../phase-eleven/partition-zeros/verification/edge.log)

## [Vizing 与独立点复制](../phase-eleven/vizing/README.md)

### ML-VIZING-UNEQUAL-THICK-GENERALIZED-QUADRANGLES

所有 2≤s<t 的 GQ(s,t) 及其对偶关联图 F 满足任意非负列成本的常数一乘积投影，γ(F□H)≥(2st+1)γ(H)+b(H)。

对点线取不同投影权，结合未选点线分摊与开邻域并集界。以 Higman 界和谱整除缩小参数范围，剩余小参数用严格整数比较。

[原文](../phase-eleven/vizing/generalized-quadrangle-unequal.md) · [v1 发行](https://doi.org/10.5281/zenodo.25118129)

## [Vizing 与独立点复制](../phase-eleven/vizing/README.md)

### ML-VIZING-COMPLETE-MULTIPARTITE-SUBDIVISION

至少三部或两部均至少有两个点的完全多部图有 n 个原顶点，其一次细分图 F 满足 γ(F)=n−1，对任意 H 有非负列权乘积结论及 γ(F□H)≥(n−1)γ(H)+b(H)。特别包括全部薄广义四边形的关联图。

只对原顶点分配行权，计入每条已选细分边的重复端点，星形的缺额由不等行权补足。

[原文](../phase-eleven/vizing/complete-multipartite-subdivision.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-DIAGONAL-THIRD-MIXED-ALL-TIMES

对 j≥7 及实 q≠1，有 f_{j,3}g_{j,3}−f_{j,2}g_{j,4}>0。j≥241 时约去 1−q 的三次 F 与四次 G 的 Jensen 多项式在所有实参数严格交错。

让热移随时间增长，由临界点控制两种平移式的根序，再在 1 处计算 Wronskian。整数正性细分补足有限初段。

[原文](../phase-eleven/gessel-lin-zeng/diagonal-third-mixed.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-DISTANCE-BRANCHED-89

至多 90 点的平面图可放置 89 个长度二观测位置，任意真染色最多 44 个同色。至多 3827 点可令长度 √3 的加权同色率在真五染中至少为 357/4272。反向表同色率低于 23/267 即足以有限合成六色图。

沿 24 段折线分八块传播，以 44 组二步旋转得到矛盾。以 43 点图的直径对替代冲突，并用有限平移旋转平均计算阈值。

[原文](../phase-eleven/unit-distance/branched-diameter-table.md)

## [集合划分零点与交错](../phase-eleven/partition-zeros/README.md)

### ML-GAMMA-ABOVE-LARGE-MARK

每个固定 \(A\ge1\)，当阈值 \(j\) 与归一化负标记强度 \(jb\) 均充分大，所有 \(1\le a\le A,\ 0\le\lambda\le1.01\) 下任一非负行号上的零值均迫使其后 \(j\) 项严格同号。

短块归一化与未归一化两种求和使误差反向。保留可能趋零的首个延迟权，从而得到不依赖换号次数的估计。

[原文](../phase-eleven/partition-zeros/ordered/above-large.md) · [核验](../phase-eleven/partition-zeros/verification/above.log)

### ML-GAMMA-ABOVE-EVENTUAL

任给固定 \(A\ge1\)，独立参数 \(.99\le a\le A,\ 0\le\lambda\le1.01\) 有共同的最终严格交错行号，覆盖所有 \(j\ge2\) 与 \(1\le k\le j\)。所以充分大的阈值在此矩形上全行成功。

大标记递推、有限长度的一阶差分和两奇点估计衔接，并扩展小阈值的几何比较。

[原文](../phase-eleven/partition-zeros/ordered/above-unit.md) · [核验](../phase-eleven/partition-zeros/verification/above.log)

### ML-GAMMA-ORDERED-INTERIOR

存在绝对 \(\eta>0\)，全部 \(0<\kappa\le1+\eta\)、阈值 \(j\ge2\) 和所有行均有最大严格交错窗口。独立指数和尺度的全行成功集含 \((1,1)\) 的开邻域。对 \(0<\kappa\le1.01\) 全窗口、仅相邻交错和仅简单负实根三种成功集分别是有限个相对开区间的并，端点均为实代数数。

有序点成立以及统一的有限约化，配合开性和实量词消去。未给出有效的全行延展长度。

[原文](../phase-eleven/partition-zeros/ordered/above-unit.md) · [核验](../phase-eleven/partition-zeros/verification/above.log) · [v1 发行](https://doi.org/10.5281/zenodo.25117011)

### ML-PART-ADJACENT-RATIO-SIGN

正系数多项式对若满足正文系数比增长、对数增量和交叉间隔条件 (2)，且后者同次或高一次，则所有根简单负实，严格定向交错。

在旧根处消去对应项。低侧交错尾保留首项的至少 767/800，高侧严格小于低侧首项的 121/150。

[原文](../phase-eleven/partition-zeros/ordinary/ratio-window.md) · [核验](../phase-eleven/partition-zeros/verification/ratio-window.log)

### ML-PART-EXPLICIT-FULL-PREFIX

普通划分若 \(N\ge j\ge2,\ j^2\ge8N(1+\log(2N))\)，则所有 \(c\ge1\) 下前 \(0,\ldots,N\) 行有简单负根，任意相隔 \(1,\ldots,j\) 的两行严格交错。

剩余标号的插入式给相邻尺寸系数比双边界，逐根应用增量判据，再由 Pascal 归纳和单例单调性传递。

[原文](../phase-eleven/partition-zeros/ordinary/ratio-window.md) · [核验](../phase-eleven/partition-zeros/verification/ratio-window.log)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-COMMON-PREFIX-GEOMETRIC-REBATE

有限奇数互异模数覆盖的最小公倍数大于 15·10¹⁵。共同首枝的整段扣减公式只需 335 个有理数指数矩形即可证明此窗口。

五进比较深度为零时，首个改换三进分枝的标签损失足够抵掉整个几何尾和。与正深度中同一标签的损失合并。

[原文](../phase-eleven/erdos-selfridge/prefix-rebate.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-COMMON-PREFIX-UNCOVERED-DENSITY

在正奇数 R 的每个大于一的因子至多选一个剩余类，若按顺序替换为最小奇素数后的周期不超过 10¹⁵ 或 15·10¹⁵，原周期中的未覆盖比例分别严格超过 1/4000 或 1/15000。

保留模九前缀，合并第二层同一标签在所有五进比较深度的质量。逐坐标估计条件密度，再对数位单射平均。

[原文](../phase-eleven/erdos-selfridge/rebate-density.md)

## [集合划分零点与交错](../phase-eleven/partition-zeros/README.md)

### ML-PART-SQRT-FULL-PREFIX

任意固定 \(a>0\)，对充分大 \(N\) 及 \(a\sqrt N\le j\le N\)，所有 \(c\ge1\) 的第 0 至 \(N\) 行均有简单负根，所有允许行距严格交错。

用有限次变形二项式保留左端点，在参考单根内外两圆上比较旧行和相邻行差，除去根因子后用最大模原理。末端改用系数比隔离。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-transition-outer.md) · [核验](../phase-eleven/partition-zeros/verification/transition.log)

### ML-PART-SUPERLOG-FULL-PREFIX

存在绝对常数 \(A,N_0>0\)，每个 \(N\ge N_0,\ A(\log N)^{3/2}\le j\le N\)，普通划分任意单例权 \(c\ge1\) 的整段前缀均有最大严格交错窗口。

反例中取失效的相邻边，按其与平方根的比例接合两种比较引理。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-transition-outer.md) · [核验](../phase-eleven/partition-zeros/verification/transition.log)

### ML-PART-SQRT-ALL-RANK-DRIFT

普通划分 \(c=1,\ a\sqrt n\le j\le n\)，令 \(m=n-ij\)。任意根秩 \(i\) 及 \(1\le e\le j\)，同秩模的对数位移一致渐近于 \(\sum_{h=1}^e\log(W(m+j+h)/W(m+h))\)，含 \(m=0\)。

插入式将末端相邻系数比的对数误差压到剩余规模的倒数阶。内部用双圆比较，正位移累加。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-transition-outer.md) · [核验](../phase-eleven/partition-zeros/verification/transition.log)

### ML-PART-INNER-CONTINUOUS-SHIFT

当 \((\log n)^{3/2}=o(j),\ j=O(\sqrt{n\log n})\)，令 \(D_0=n(1+W(n))/j^2\)。在 \(n\le v<w\le n+j,\ i\le C(1+D_0)\) 上，普通行根模的对数位移一致渐近于 \((w-v)/(jD_0)\)，在原坐标和平移坐标均成立。

固定积分端点引入连续行参数，以中心化乘子比较两个导数，拼接 Airy 计数与相位计数，有限正极限时改用变形指数。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-transition-inner.md) · [核验](../phase-eleven/partition-zeros/verification/transition.log)

## [满高板与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-FORCED-PREFIX-JACOBI-BOUNDS

在 A_{ℓ+1} 的任一根上，Jacobi 卷积 Σ A_j A_{ℓ−j} 的每个非空真前缀与完整卷积之比严格介于零与一之间。两端全秩最优。

将逆向 Jacobi 多项式展开成 Laurent 级数，利用平方根级数的奇数次卷积消去各正频，再用奇数中点的插值恒等式控制常数项。

[原文](../phase-eleven/full-height-columns/schubert/forced-prefix-convolution.md)

### ML-SCHUBERT-FORCED-PREFIX-EMPTY-INTERLACING

强制任意初段的正时刻贡献可任意非负混合并加上权一空板，低一秩空板严格交错所得每个多项式，允许与最高三种列高项共同使用。

首次回零分解给出部分卷积。全秩双边界确定各个低一秩 Jacobi 节点的方向。

[原文](../phase-eleven/full-height-columns/schubert/forced-prefix-convolution.md)

## [集合划分零点与交错](../phase-eleven/partition-zeros/README.md)

### ML-GAMMA-VARIANCE-DRIFT

设次数 \(d\to\infty,\ S_0/j=O(1)\)，按文中完整鞍点方差取 \(1\le k<d,\ \liminf S_k/j>0\)。则 Gamma 行在该秩严格交错，任意行距 \(1\le e\le j\) 的同秩对数位移渐近于 \(ej/S_k^2\)，含普通端点。

负二项与 Poisson 混合律倾斜后作格点差分局部极限。固定秩和发散秩分别用变形指数和双边 theta 计数。

[原文](../phase-eleven/partition-zeros/ordered/variance-drift.md) · [核验](../phase-eleven/partition-zeros/verification/variance.log)

### ML-GAMMA-VARIANCE-CROSS-GAP

在同一非退化方差条件下 \(k\to\infty\)，写 \(m=n-kj,\ p=\kappa+k\)。第 \(n+e\) 行第 \(k+1\) 根与第 \(n\) 行第 \(k\) 根的模之比的对数一致渐近于 \((j-e)j/S_k^2+1/k+jm/(p S_k^2)\)。

移位一整阈值后先对齐残量，提取阶乘项和额外一个形状单位对应的独立卷积增量。

[原文](../phase-eleven/partition-zeros/ordered/variance-drift.md) · [核验](../phase-eleven/partition-zeros/verification/variance.log)

## [满高板与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-SHARP-COMMON-INTERLACER-DESCENT

对每个由低一秩空板严格交错的秩 n≥3 的非负 Schubert 路径行，删横步所得非空贡献在乘以 c∈[0,1/(n−2)] 时保证相邻行及行差严格交错。每条包含单对上下步项、全射线共享该交错的权重射线都以此为最佳界。

在新行根处把归一化导数写作 2 加严格正的留数平方和，在最右根趋于一时趋于 2。

[原文](../phase-eleven/full-height-columns/schubert/sharp-common-descent.md)

### ML-SCHUBERT-PREFIX-AND-POINTED-SHARP-DILATIONS

连续初段上升阶乘权 s≥0 和 W 列满高板强制非空选择含指定列两族，在对应秩 n 到 n−1 间的统一放大倍数上限精确为 (n−1+s)/(n−2) 和 (n+W)/(n−2)。

首返卷积分解与满高删横步公式各自给出标量倍数，再用公共交错的尖锐降阶不等式。

[原文](../phase-eleven/full-height-columns/schubert/sharp-common-descent.md)

## [满高板与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-ONE-COLUMN-LOWER-EMPTY-COMMON

对每个高度，单列剥离项严格交错低一秩空板。单列各行权可任意非负不增，亦可与强制前缀和最高三种列高的选列集独立混合。

分别控制 Laurent 展开的两个低频系数和全部高频。由奇数秩中点公式同时得到上界和下界。

[原文](../phase-eleven/full-height-columns/schubert/one-column-common-interlacing.md)

### ML-SCHUBERT-ONE-COLUMN-BETA-RATIO-DESCENT

−1≤s≤1，秩 n≥3，单列行权 w₁=1，w_{j+1}/w_j=(j+s)/(j+1)，零权后继续取零。旧行统一放大保持全射线交错的精确非负范围为 [0,(n+s)/(n−2)]。

删横步后各行的同一权重序列整体乘以 n+s，适用公共交错降阶锐界。

[原文](../phase-eleven/full-height-columns/schubert/one-column-common-interlacing.md)

## [集合划分零点与交错](../phase-eleven/partition-zeros/README.md)

### ML-PART-CRITICAL-STRICT-WINDOW

设 \(r=W(n)\)，\(j/r^{3/2}\to b>0\)，相位到整数的距离趋于 \(\beta\)。若 \(b^2>\beta(1-\beta)\)，则普通划分从 \(n\) 至 \(n+j\) 的行最终两两严格交错。所有秩和行对的对数位移均渐近于平移系数比的对数位移。

在相邻行与整步的插入积分中分别减去旧行的实倍数，对竞争周期保留其频率，兼顾内侧合并鞍点与末端。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-critical-window.md) · [核验](../phase-eleven/partition-zeros/verification/critical-window.log) · [v1 发行](https://doi.org/10.5281/zenodo.25117011)

### ML-PART-CRITICAL-SHARP-PREFIX

令 \(r=W(N), H_*=\pi^2/6-1/4+(3/4)\log(3/2)\)。对每个 \(H>H_*\) 及充分大 \(N\)，凡 \(r^{3/2}/2-(3/8)\sqrt r\log r+H\sqrt r\le j\le N\) 都有全前缀、全允许行距严格交错，单例权任取 \(c\ge1\)。该常数最优。

将两个解析鞍点的加权项除以相应无权项。第三项高度差压过最小位移，再用 Pascal 归约和平方根过渡。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-critical-window.md) · [核验](../phase-eleven/partition-zeros/verification/critical-window.log) · [v1 发行](https://doi.org/10.5281/zenodo.25117011)

### ML-PART-CRITICAL-FIRST-LOSS

在上包络细相位 \(H_N\to H,\tau_N\to t\) 时，设 \(D=\pi^2/6+5/16+3t/2-H\)。若 \(D>0\)，首次交错失败行与首次非实根行各自除以 \(N\) 均趋于 \(\exp(2t+1/2-w)/w\)，\(w=\sqrt{1+4D}-1\)。若 \(D\le0\)，两比均趋无穷。

在 Lambert 坐标中平移有限距离，先证整段前缀的阈值，再反演严格单调的临界高度。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-first-window.md) · [核验](../phase-eleven/partition-zeros/verification/critical-window.log) · [v1 发行](https://doi.org/10.5281/zenodo.25117011)

### ML-PART-ODD-CUBE-FIRST-LOSS

令 \(A_j=2j\exp((2j)^{2/3})\)，\(p\) 是离 \((2j)^{1/3}\) 最近的正奇数。普通划分的首次交错失效与首次非实行号除以 \(A_j\) 都由 \((2j-p^3)/(6p)\) 的极限决定。下极限为 \(C_*=(2/3)\exp(1/3-2\pi^2/9)\)，恰在 \(j=p^3/2+(2-\pi^2/3)p+o(p)\) 时逼近。

取 Lambert 坐标为主项加一半对数，消去第三项尺度的高度，剩下到奇立方的归一化距离。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-resonance.md) · [核验](../phase-eleven/partition-zeros/verification/resonance.log)

### ML-PART-ODD-CUBE-COUNT

对任一首次失效行号及固定 \(C>C_*\)，在 \(2\le j\le J\) 中行号至多为 \(C A_j\) 的阈值数渐近于 \(3(T_+-T_-)(2J)^{2/3}/4\)，其中 \(T_\pm\) 为极限函数的两逆像。

用极限函数的严格两侧夹住有界距离带，在奇数立方附近逐区间计数。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-resonance.md) · [核验](../phase-eleven/partition-zeros/verification/resonance.log)

## [Schubert 行锥与跑者临界构型](../phase-eleven/row-cones-and-runner-thresholds/README.md)

### ML-SHIFTED-AFFINE-MOVING-ENDPOINT-BOXES

58 至 62 人的所列仿射构型在共同平移、反转后，所有相位同时变化至半宽 21/1180、1/60、1/61、1/62、1/63 圈，各组的整圈最大避让距离最小值仍精确为 1/(n+1)。

跟随各条开带的左右端点，枚举所有可行整数提升。用简单圈长度把严格实差分界化成整数约束，并逐个排除分支。

[原文](../phase-eleven/row-cones-and-runner-thresholds/runner/moving-endpoint-boxes.md)

## [集合划分零点与交错](../phase-eleven/partition-zeros/README.md)

### ML-GAMMA-VARIANCE-TAIL

当 \(\kappa\to\infty,\ S_0/j=O(1)\)，所有秩包括新出现的顶秩均严格交错。同秩相邻对数位移渐近于 \(\log(r(m+1+j)/r(m+1))\)。在 \(S_k/j\to0\) 或 \(k\to\infty\) 时，最远行距的交叉秩对数间隙渐近于 \(\log(1+1/k)+\log(B(r(m+j))/B(r(m)))\)。

相邻步和整步分别消去相反方向的长尾，用离散二阶差分把系数比替换到基准鞍点。

[原文](../phase-eleven/partition-zeros/ordered/variance-tail.md) · [核验](../phase-eleven/partition-zeros/verification/variance-window.log)

### ML-GAMMA-BOUNDED-DEGREE-GAPS

任意固定 \(A,D\ge1\)，充分大阈值下，\(0<\kappa\le A,\ n\le Dj\) 与随后任意 \(1\le e\le j\) 行严格交错。同秩及交叉秩正对数间隙分别至少 \(ce/j\) 与 \(c\)，其中 \(c=c(A,D)>0\)。

在连续区间模型中保留相邻差分。整数长度用 Viète 分离最远零点，单独估计形状趋零且长度趋二的退化。

[原文](../phase-eleven/partition-zeros/ordered/variance-compact.md) · [核验](../phase-eleven/partition-zeros/verification/variance-window.log)

### ML-GAMMA-VARIANCE-ALL-SHAPES

对每个 \(B>0\)，充分大 \(j\) 下所有 \(0<\kappa\le\infty\) 只要 \(N(1+W(N))+N^2/(1+\kappa)\le B^2j^2\)，通过 \(N+j\) 的全部前缀都有全窗口。同秩与交叉秩对数间隙分别至少 \(c_B e/j\) 和 \(c_B((j-e)/j+1/i)\)，\(c_B>0\)。

将所有序列分解为有界形状或发散形状。只需统一相邻同秩与整步交叉两个下界。

[原文](../phase-eleven/partition-zeros/ordered/variance-window.md) · [核验](../phase-eleven/partition-zeros/verification/variance-window.log)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-DISTANCE-THREE-RAYS-SQRT-THREE

至多 136 个点、135 个长度 √3 的观测位置，任意色数真染色的同色位置至多 67 个。

八段折线的净位移为 R/3。三份 45 项路径只能有一份达到 23 个同色位置。

[原文](../phase-eleven/unit-distance/sqrt-three-reverse-table.md)

### ML-UNIT-DISTANCE-QUADRATIC-FIELD-SIMULTANEOUS

在 Q(√5,√−3) 的任意等距副本内，存在一份三染，使所有长度 √3 的点对同色，所有长度一和二的点对异色。

将加法子群各陪集的实部模三约化至九元域，利用范数的两项赋值奇偶相反，再取常数坐标。

[原文](../phase-eleven/unit-distance/sqrt-three-reverse-table.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-FIXED-RANK-STIELTJES

固定 k 和 y>0 时，各保留列除以二项式数后为支集含开区间的 Stieltjes 矩列。每个连续截段的二项式标记在偶次时无实根，奇次时恰有一个简单负根。

将完全齐次多项式表示为独立指数变量之和的幂矩，在 N 上正混合，对广义 Vandermonde 行列式的乘积积分。

[原文](../phase-eleven/gessel-lin-zeng/row-moment-obstruction.md)

### ML-GLZ-INSERTION-POSITIVE-SCALE-EIGHT

行间插入行列式 K_m 在 y=(1/2+m/(4k))2^(−k−m) 上，对充分大 k 同时在 1≤m≤8 为正、9≤m≤k 为负。临界规范化值为 2/(3k)+O(k^(−2))。

比较二字母项的无放回取样和有放回模型，统一控制其余尾项，再用阶乘矩处理临界值。

[原文](../phase-eleven/gessel-lin-zeng/row-moment-obstruction.md)

## [集合划分零点与交错](../phase-eleven/partition-zeros/README.md)

### ML-PART-LEAN-ROUNDED-CHAIN

Lean 内核证明逐系数独立二进制指数的向外取整能沿任意有限带符号 Graeffe 链保持包围。对任意自然数系数列表，若含正常数项且检查通过，则原多项式实分裂，所有根互异且严格为负。

对角卷积逐项换指数，按任意精度表迭代后用整数端点验证 Kurtz 严格不等式。原行 36 的常数项确有非零区间宽度。

[原文](../phase-eleven/partition-zeros/lean/Rounded.lean) · [核验](../phase-eleven/partition-zeros/verification/rounded.log) · [v1 发行](https://doi.org/10.5281/zenodo.25117011)

### ML-PART-LEAN-ROUNDED-RANGE

阈值九由真实整数递推得到的第 0 至 100 行均经 Lean 内核证明实分裂且所有根互异、严格为负。第 18420 行首败归约中未闭合的前缀为 \(101\le n<18420\)。

第 36 行验证非零舍入宽度，37–42 行无平方，43–62 行一步，63–100 行两步，再用区间覆盖合并旧起点。

[原文](../phase-eleven/partition-zeros/lean/Range.lean) · [核验](../phase-eleven/partition-zeros/verification/range.log) · [v1 发行](https://doi.org/10.5281/zenodo.25117011)

## [满高板与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-FIRST-TWO-MARKS-FREE-HEIGHT

首两个内部时刻任选子集 S，再从 max(S∪{0}) 之后的前缀任取一个时刻。将所有合法选择的路径贡献相加，除以 v 后严格交错低一秩空板。末次选择允许任意非零的非负不增权。

最大节点用对数凹和完整卷积，其他节点将短段平均与长段逆向尾和分开估计。时刻二单独选择的贡献再分解到旧秩。

[原文](../phase-eleven/full-height-columns/schubert/initial-marks-free-height.md)

### ML-SCHUBERT-FIRST-MARK-SHARP-DESCENT

−1≤h≤0，首时刻强制为正，再按 w₁=1、w_{j+1}=w_j(j+h)/j 选择一个可与首时刻重合的时刻。与同权旧行全射线交错的精确非负放大范围为 [0,(n+h)/(n−2)]。

删横步时含首时刻的双标记项按 j−1 与 n−j 分裂，加权后整体降阶倍数为 n+h，代入锐界。

[原文](../phase-eleven/full-height-columns/schubert/initial-marks-free-height.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-DISTANCE-TWO-FIELD-COMMON-LAW

Q(√33,√−3)、Q(√5,√−3) 的有限构型各有等距相容真五染分布。两域都可实现且距离只取 1、√3、2 的构型有完全相同的标签联合律。

由二进与五进赋值构造两个有限商，分类公共构型为七点轮或六点三角形子集。整数穷举核对二者的有序划分分布。

[原文](../phase-eleven/unit-distance/two-field-colour-law.md)

### ML-UNIT-DISTANCE-TWO-FIELD-TREE-GLUE

两类块覆盖全部单位边，每块的旧交叠包含在一个早先块内，异类交叠仅用 1、√3、2 三种距离时，拼接图总可五染且保持每块边缘律。

逐块按交叠的条件概率取样。相容性保证每一步只用正概率事件。

[原文](../phase-eleven/unit-distance/two-field-colour-law.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-ADJACENT-POSITIVE-SHARP-RATIO

对所有充分大 k、1≤m≤k 及 y>0，P_{m−1}Q_{m+1}/(P_m Q_m)<9/8，常数最佳。趋于等号等价于 m→∞ 且 2^(k+m)x/(1/2+m/(4k))→1。

以 T/S 矩与随机整数 N 表示比值。分布集中的三段之外只剩相邻两整数，最大比值只能来自 1 和 2。二字母项的首阶修正给出严格界。

[原文](../phase-eleven/gessel-lin-zeng/row-positive-sharp-transfer.md)

### ML-GLZ-INSERTION-COMMON-DERIVATIVE

在当前列严格交错且 K_α 全实轴非负时，对四个多项式施加任意同一实系数一阶微分算子，带 α>0 的相邻行列式仍非负。

按简单极点与无穷远的主部估计复平方因子的导数，再配方得到非负性。

[原文](../phase-eleven/gessel-lin-zeng/row-positive-sharp-transfer.md)

## [Vizing 与独立点复制](../phase-eleven/vizing/README.md)

### ML-VIZING-PAIRED-INDEPENDENT-FOUR-PROJECTION

独立最小支配集分成两对，每行只接触其中一对，每个共邻点闭邻域外有该对两种专属行时，任意搭档上的每个乘积支配集都有保留锚色的逐列整数四投影。

在对邻列不交时允许双列借色。极小化邻列颜色重叠，重排剩余单列与双列，逐类检查四种颜色。

[原文](../phase-eleven/vizing/paired-roots-four-projection.md)

### ML-VIZING-PAIRED-ROOT-SINGLETON-BARRIER

存在无限多支配数四、二打包数二的二分图，其指定放置允许整数四投影，但要求单列均取原有锚列表时即使双列任取两色也不成立。

四个星与完全二分部分构造图。以树为搭档，根的双列孩子必须都显示另一对颜色，故根必须超出列表。

[原文](../phase-eleven/vizing/paired-roots-four-projection.md)

## [Vizing 与独立点复制](../phase-eleven/vizing/README.md)

### ML-VIZING-FOUR-ROOTS-MINIMAL-TRANSVERSAL

支配数四，给定独立最小四锚，其共邻图无完美匹配或恰为两条独立边时，对任意搭档的任一乘积支配集存在保留四锚、逐列不超容量的整数四投影。覆盖跨两部的独立二分四锚。

借色邻列的互补配对迫使共邻图有完美匹配。仅有匹配时，极小横截集的私有列和额外邻列提供两种颜色，未入横截集的列仍由同行锚供色。

[原文](../phase-eleven/vizing/four-roots-minimal-transversal.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-FIVE-LAYER-SECANT

无模数 3 的奇数互异覆盖至少有 203 个五倍模数。缺 3、5，缺 3、9，缺 3、5、9 时分别至少有 646、485、1436 个。只计非纯五幂时四个下界为 198、642、480、1431。

每个最大素数处按五进深度分层，分开纯素数幂与其它投影，用两段割线估计联合费用。按五进可用质量与纯幂个数取下界。

[原文](../phase-eleven/erdos-selfridge/five-layer-discount.md)

### ML-ES-FIVE-LAYER-EQUALITY

四条五倍模数总数下界若取等，则 15、35、45、55、65、75、85、95 都必须出现。若无纯五幂且缺 3，至少有 816 个五倍模数，另缺 9 时至少有 1827 个。

按纯幂数逐行计费，依次移除单项并补入下一项验证必需模数。

[原文](../phase-eleven/erdos-selfridge/five-layer-discount.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-RECIPROCAL-EXTERIOR-SUPREMUM

当 k 趋于无穷，1≤m≤k、x>1 上相邻比值 C_{k,m}(x) 减去 m/(m+1) 的上确界趋于零。故比值上确界趋于一，两个外区间合用的最佳最终行列式权重为 8/9。

初等对称函数给出逆序列的条件矩。插入一个整数后根序限制条件均值的变化，按三个尺度控制混合分布的二阶尾。

[原文](../phase-eleven/gessel-lin-zeng/row-reciprocal-exterior.md)

## [集合划分零点与交错](../phase-eleven/partition-zeros/README.md)

### ML-PART-POSITIVE-SPEED

固定 \(j\ge3\)，单例权 \(c\ge c_0>0\) 无上界，其他短块权在正紧集。仅假设旧相邻两行严格交错，所有旧根模 \(x\) 的单例权对数速度一致等于 \((D^2 A(r)/r^2+xe^r/r)^{-1}+o(1)\)，其中 \(DA(r)+xDB(r)=n\)。阈值三在有界分母、发散尾强度时旧根比趋于双向几何列。

以正标记上的行比和对数导数同时识别极限原子，分别处理变形指数和周期高斯。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-invariant-next.md) · [核验](../phase-eleven/partition-zeros/verification/speed.log)

### ML-PART-POSITIVE-EXCLUSION

普通权 \(c\ge1\) 下，若所有短距旧比较成立，则下一步不满足严格符号的根模集 \(E\) 对每个 \(u\ge1\) 满足 \(\sum_{x\in E}x/(u+x)\le\sum_{h=1}^{j-2}\binom jh(n/(ju))^{h/j}\)。固定 \(j\) 时总数至多 \(O_j(n^{1-1/(j-1)})\)，模至少 1 的至多 \(O_j((\log n)^{j-2})\)。

留数正性约束全体可疑根，平移标记后用泊松与 Beta 矩的 Hölder 界。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-invariant-next.md) · [核验](../phase-eleven/partition-zeros/verification/speed.log)

### ML-PART-MINIMUM-FORWARD

固定 \(j\ge3\)，单例权无上界且有正下界，其他短块权在正紧集。旧根处的前向余量一致至少 \(n/D^2A(a)-o(1)\)，其中 \(DA(a)=n\)。当 \(c=o(n)\) 时最右根渐近达到下界。固定权下极限为 \(1/(j-1)\)。

在负标记接触证明中归一化两种乘子，利用它们的有界仿射组合求相对速度。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-root-margin.md) · [核验](../phase-eleven/partition-zeros/verification/speed.log)

### ML-PART-LONG-LOCAL-ROW

固定 \(j\ge3\) 和允许的变权，正鞍半径 \(r\to\infty\) 时每一旧根在 \(0<|h|\le(1-\delta)r\) 都有正确行距符号。固定权下任意正紧区间 \([A,B]\) 的根数渐近于 \(n\log(B/A)/(\log n)^2\)，这些根在 \(1<\lim |h|/r<2\) 时符号反转。

分离峰的正弦因子、变形指数与周期高斯差商，正标记对数导数给局部计数。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-root-margin.md) · [核验](../phase-eleven/partition-zeros/verification/speed.log)

## [Vizing 与独立点复制](../phase-eleven/vizing/README.md)

### ML-VIZING-BIPARTITE-INDEPENDENT-FOURS

二分图 i=γ=4 时，任意独立最小四元组对任意搭档和任意支配放置都能保留锚色作逐列整数四投影。

跨两部用极小横截集，同部则该部等于全部锚，由闭邻域覆盖每条边。

[原文](../phase-eleven/vizing/partial-target-fours.md)

### ML-VIZING-PARTIAL-TARGET-FOURS

X⊆A 为独立的最小目标支配集。大小至多三，或大小四且共邻图无完美匹配或恰为匹配时，只要支配 A×V(H) 就有锚定投影，仅消耗 N[A] 内的列容量。

正常小列只约束具有非空列表的行，所有必需的同行供应皆为目标行。小秩补孤点。

[原文](../phase-eleven/vizing/partial-target-fours.md)

### ML-VIZING-HEAWOOD-TARGET-LEAVES

存在连通二分图族同时有 ρ=2r+2t、γ=2r+4t、i=3r+4t，而且一个有边的最小支配集仍可指定为全搭档整数投影的锚。

每份 Heawood 图只要求十三点，每个中心使用一片叶和该中心。分离各自的支配与容量。

[原文](../phase-eleven/vizing/partial-target-fours.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-DISTANCE-DIRECTED-SEED-LAW

1693 点底图任加一个平面点后，存在五染分布，使旧的 454 个 √3 对同色概率均至少 9/40，237 个长度二对均至多 3/10。可反复剥除新增度至多四的点后再用此结论。

按旧图 984 份五染及几何位置清单，对 2722 个位置用事件增权，其余 22 个位置逐项调整。整数核对全部期望。

[原文](../phase-eleven/unit-distance/directed-seed-law.md)

### ML-UNIT-DISTANCE-SECOND-COMMON-LAW

两数域在同色概率 (9/40,3/10) 处仍有相同完整局部分布。未扩张七边形底图的指定方向旧端点约束与两域局部约束在此点和 (1/4,1/4) 间整条线段可行。

两个有限商各六行的颜色字给出共同带标签概率。未扩张时用总权 400 的五染分布对两个端点同时给出松弛。

[原文](../phase-eleven/unit-distance/directed-seed-law.md)

## [集合划分零点与交错](../phase-eleven/partition-zeros/README.md)

### ML-PART-BOTH-MOVING-PHASE

在 \(r=W(n), b=j/r^{3/2}=1/2+O(r^{-1/2})\) 且相位从两侧以偏移 \(\delta\to0,\ \delta\sqrt r/(\log r)^2\to\infty\) 逼近半整数时，确定主副峰差至 \(o(\delta/\sqrt r)\) 所需的双侧分界。分界上方有全行距严格窗口，下方有定量简单非实根下界。

正偏移保留阶乘代价，负偏移保留超额方差，分别优化随行号移动的系数鞍点。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-moving-half.md) · [核验](../phase-eleven/partition-zeros/verification/moving-half.log)

### ML-PART-TYPICAL-FIRST

记 \(z=(2j)^{1/3},p<z<p+2\) 且 \(p\) 奇，\(d=\sqrt{3z(z-p)},r_*=z^3/p-d+3/2+\log(z/d)\)。当 \(z\min(z-p,p+2-z)\to\infty\)，两个首次失效行号均渐近于 \(r_*e^{r_*}\)。对随机整数阈值，\((W(X_j)-z^2)/z\) 弱收敛到 \([0,2]\) 的均匀分布。

在系数剩余半径上保留角损失与阶乘代价，取平方项的切线，一次排除更早的所有行。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-typical.md) · [核验](../phase-eleven/partition-zeros/verification/moving-half.log)

### ML-PART-TYPICAL-EXCEPTIONS

给定 \(0<\epsilon<1\)，两个首次失效行号任取其一，预测相对比偏离 1 超过 \(\epsilon\) 的阈值数渐近为 \((3/4)(x_\epsilon^2/6-T_c)(2J)^{2/3}\)。两行号互比偏离 1 超过 \(\epsilon\) 的数目为 \(o(J^{2/3})\)。

在两侧奇立方窗口匹配极限比值，对最近奇数参数的水平集计数。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-typical.md) · [核验](../phase-eleven/partition-zeros/verification/moving-half.log)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-DIAGONAL-COMMON-NODE-DOMAIN

奇数步已满足正留数假设时，在 H′ 的非零节点有 1+zJ/H ≥ 1−(1+u/(q−1))(z/q+n z²/((4n+2)q²))，从而两侧显式区域自动满足双步条件。

将 H′=0 转成 E 的根的两条约束，逐项补平方，再用总留数 2nz²/(2n+1) 封闭误差。

[原文](../phase-eleven/gessel-lin-zeng/diagonal-common-node-domain.md)

## [集合划分零点与交错](../phase-eleven/partition-zeros/README.md)

### ML-PART-CORRECTED-FIRST

对 \(Q_n=(j-1)P_{n+1}-tP_n^\prime\)，在 \(j\ge3\) 中按 \(n\) 排序，\(P_n\ll Q_n\ll P_{n+2}\) 第一次失败恰为 \(n=64,j=4\)，且只失去左侧。

用正比例带符号余式链证明所有更早的比较，失败行的每个阈值和两侧也逐一检查。

[原文](../phase-eleven/partition-zeros/ordinary/corrected-first.md) · [核验](../phase-eleven/partition-zeros/verification/corrected.log)

### ML-PART-CORRECTED-64-WITNESS

在 \(j=4,n=64\)，\(A=P_{64},B=P_{65},Q=3B-t A^\prime\) 均有 16 个简单负根。\(AQ^\prime-A^\prime Q\) 在 \(-1/14\) 严格为负。普通相邻两行严格交错，只有最右根不满足加强的相对速度下界。

独立按含标号 1 的块构造整数行，有理代入并在分母为二的 42 次幂的互不相交区间中隔离每个根。

[原文](../phase-eleven/partition-zeros/ordinary/corrected-first.md) · [核验](../phase-eleven/partition-zeros/verification/corrected-witness.log)

### ML-PART-THREE-SECOND

固定 \(j=3\) 及正权 \(c,b\)，第 \(i\) 个根的余量减去 \(1/2\) 再乘 \(\sqrt n\)，极限是 \((2c+1+L_i)/(8\sqrt b)\)。由变形指数给出的 \(L_i\) 严格递增至无穷，发散秩归一化余量也趋于无穷。普通权最小项的修正为正。

用乘法 Hermite 多项式的根流比较两时刻的对数间距，再从有限系统传递严格速度排序。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-margin-second.md) · [核验](../phase-eleven/partition-zeros/verification/margin-terms.log)

### ML-PART-CORRECTED-EVENTUAL

固定 \(p=j-1\ge3\)、正短块权、\(DA(a)=n\)，全根最小前向余量为 \(1/p+(p-1)(a_{p-1}/a_p-p)/(p^2a)+o(1/a)\)。普通权下对每个固定 \(j\ge4\)，RealRooted #1773 的 (R) 及 (S) 左侧在所有充分大的行号失效，阈值三的 (R) 最终严格成立。

将极小值化为负标记鞍半径的最大值，乘子二阶项由共轭峰抵消，实折点提供达到。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-margin-second.md) · [核验](../phase-eleven/partition-zeros/verification/margin-terms.log)

### ML-PART-AIRY-MINIMUM

固定 \(p=j-1\ge3\) 与正短块权。余量减去精确折点基线 \(m_f\) 再乘 \(aU_f^{2/3}\)，第 \(i\) 根处趋于 \(2(p-1)\alpha_i/(3p)\)，其中 \(-\alpha_i\) 为所用 Airy 函数的负根。发散秩必趋于正无穷，前 \(k\) 个最小余量最终按根序实现。

指数对角变量的导数积分为零，消掉二次乘子的首项。分别追踪平移三次鞍与倾斜共轭鞍。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-margin-airy.md) · [核验](../phase-eleven/partition-zeros/verification/margin-terms.log)

### ML-PART-AIRY-SHIFTS

固定 \(j\ge4\)、正短块权和根秩，行距 \(h/(R_f U_f^{1/3})\) 有界的局部符号有 Airy 差商极限。首次向后续行失号的距离渐近于相邻 Airy 参数差乘 \(R_f U_f^{1/3}\)。任意非零 \(h=o(n)\) 有同秩对数位移渐近 \(h/(R_f U_f)\)。

在共同折点圆上保留位移乘子，统一控制变化行距和差商退化。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-margin-airy.md) · [核验](../phase-eleven/partition-zeros/verification/margin-terms.log)

## [满高板与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-THREE-SHORT-HEIGHTS-AND-ONE-FREE

任意秩下，列高为一、二、三的列数任意，再加至多一根任意高度列，每个可行选列集独立给非负权且空集权一。末列行权可非负不增，变换后由低一秩空板严格交错，Z 只有简单负根。

分别证明时刻 13 与 123 的任意前缀在低一秩节点上的严格符号。半圆积分的两项相消给短前缀界，第三时刻的尾和可由完整卷积控制。其余组通过首步分解传递。

[原文](../phase-eleven/full-height-columns/schubert/three-short-heights-and-one-free.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-DIAGONAL-IMAGINARY-NODE-TEST

设 H′(q)=0 且 q 非零，B=1+E/((q−1)E′)。在前步交错假设下，1+zJ/H ≥ 1−B Re A(iq)/q+Im A(iq)/(4q)。故 B Re A(iq)/q≤1 已足够。

按极点求和并消去常数项。由节点条件给出的椭圆界与配方可逐个控制极点贡献。

[原文](../phase-eleven/gessel-lin-zeng/diagonal-imaginary-node-test.md)

## [Vizing 与独立点复制](../phase-eleven/vizing/README.md)

### ML-VIZING-FOUR-ANCHOR-PATH

支配数四，指定独立最小四元组的共邻图为四点路径，则任意搭档及任意乘积支配集均有保留指定行、逐列不超容量的四个支配集投影。于是任意非负列成本也给出四倍搭档最小成本的下界。

允许中间行单列从暂定 b 改成永久 c，以互补双列和锚行供应保证所有指定列在更新后仍被覆盖，最后借极小横截集为两侧同时补色。

[原文](../phase-eleven/vizing/four-roots-path.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-DIAGONAL-NEAR-NODE-TEST

正留数假设下，在每个非零双步节点 q 都可显式选取相对距离至多 √(10/(n+3)) 的非实 ξ，使得 M≥Im[(ξ+B|ξ|²/q)Y(ξ)]/Im ξ。

利用原点全部重数和根一的节点约束，消去展开式一次与二次项。任意复取值点另有两平方型的下界。

[原文](../phase-eleven/gessel-lin-zeng/diagonal-shifted-node-test.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-ONE-POINT-DIRECTIONAL-THREE-TENTHS

1693 点底图任加一个平面点后，存在同一真五染分布，使全部 454 个旧 √3 端对同色率至少 3/10、237 个旧长度二端对至多 23/100。

交换双色连通分量，按可补色行调整权重后重新从颜色字逐对复核。

[原文](../phase-eleven/unit-distance/eleven-joint-law.md)

### ML-UNIT-RESIDUE-ELEVEN-JOINT-TRIANGLE

仅以两个同色率联系两侧时，旧端点的有方向线性不等式与剩余域 F11 的实子域平面全体有限构型的局部真五染分布，其共同可行参数域含面积 18/726² 的三角形。

在 Madore 的约化方法上选三份明确的有限图着色，在陪集内把平移、等距与标签平均后取凸组合。

[原文](../phase-eleven/unit-distance/eleven-joint-law.md)

## [集合划分零点与交错](../phase-eleven/partition-zeros/README.md)

### ML-PART-CORRECTED-COUNT

固定 \(p=j-1\ge3\) 与正短块权，记 \(U_0=D^2A(a)/a^2,\ DA(a)=n,\ q=a_{p-1}/(pa_p)<1\)。前向余量小于或不超过 \(1/p\) 的根数均渐近于 \((1-q)y_q U_0/\pi\)，其中 \(y_q\cot y_q=q\)。普通权下即 \(n^{1-2/p}\) 阶。

正标记对数导数的 Lambert 极限给根数，负标记鞍半径给各秩余量并排除远端。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-margin-count.md) · [核验](../phase-eleven/partition-zeros/verification/margin-count.log)

### ML-PART-SHRINKING-MARGIN

固定 \(p\ge3\) 与正短块权，任取 \(i\to\infty,\ i=o(U_f)\)。根模相对折点超额渐近于 \((3\pi i/(2\sqrt2 U_f))^{2/3}\)，余量相对精确中心的增量渐近于该超额乘 \(2(p-1)/(3pa)\)。

在首根之前的实鞍比较两个对数导数的差，紧化后反演平方根密度。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-margin-count.md) · [核验](../phase-eleven/partition-zeros/verification/margin-count.log)

### ML-PART-SHORT-CANCELLATION

固定 \(p\ge3\) 与正短块权时，折点基线与 \(1/p\) 的首个不等阶由首个 \(l a_{p-l}\ne p a_{p-l+1}\) 决定，全消时为 \(p\) 阶。与 \((2p-1)/3\) 比较给出失号根数的分层，精确撞上 Airy 值的一个固定秩须另算。

把指数尾比化为线性分母加指数小量，逐阶比较短块多项式的相邻系数。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-margin-count.md) · [核验](../phase-eleven/partition-zeros/verification/margin-count.log)

### ML-PART-TANGENT-SWITCH

普通权 \(T_+\to T_c,\ z=(2j)^{1/3}\) 时，首次交错失效与首次非实行号由 \(D-D_c(z)\) 的符号决定，\(D_c(z)=\sqrt{2(1+4/z)/z}\)，判据保留 \(K/z^2\) 的过渡带。过渡带中每个指标仍只有两种渐近位置。

五阶中心鞍的实部抵消、方差与阶乘代价的精细平衡，并为两个可能的半整数相位分别构造非实行。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-tangent.md) · [核验](../phase-eleven/partition-zeros/verification/tangent.log)

### ML-PART-TANGENT-EXCEPTIONS

给定 \(\epsilon>0\)，直到整数阈值 \(J\)，首次非实行号比首次严格窗口失败行号大 \(1+\epsilon\) 倍以上的阈值只有 \(O_\epsilon(J^{1/6})\) 个。典型公式的相对误差计数在 \(0<\epsilon<1\) 时有第二项 \(-4\sqrt J/3\) 与余项 \(O_\epsilon(J^{1/3})\)。

换支带压入每个奇立方附近的短区间，再对中心模 1 用二阶导数估计和 Fejér 核。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-tangent.md) · [核验](../phase-eleven/partition-zeros/verification/tangent.log)

### ML-PART-EXCEPTION-ROUNDING

典型预测误差计数有显式整数取整和末块截断项，余项 \(o_\epsilon(J^{1/3})\)。充分大的每个奇数块中例外整数形成一个区间，自然密度一的奇数块上两种首败指标给出同一区间。

精确平移正端点，分别处理无理旋转和有理旋转，并用超越性排除有理退化中的端点取整歧义。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-count-rounding.md) · [核验](../phase-eleven/partition-zeros/verification/tangent.log)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-ROOT-THREE-UNEQUAL-BRANCHES

存在至多 32 个平面点的 31 项距离 √3 观测表，任意真染色至多 15 项同色，允许重复观测。

绕分支两端按特定顺序转动，长度五、十三、十三的三条链若分别取满则末点均与原点同色。三个末点互为单位距离，故至多一条链取满。

[原文](../phase-eleven/unit-distance/sqrt-three-unequal-branches.md)

## [Vizing 与独立点复制](../phase-eleven/vizing/README.md)

### ML-VIZING-FOUR-ANCHOR-TRIANGLE-TAIL

给定独立最小支配四元组，若其共邻图是三角形带一条悬边且各行至多接触两个锚，则任意搭档及乘积支配集都有保留锚行的整数四投影。

按两种跨行的供应分组，允许暂定组在所有跨行单列均转为永久时撤回。以永久单列数保证终止，再用极小横截集补齐每列。

[原文](../phase-eleven/vizing/four-roots-triangle-tail.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-DIAGONAL-EXPLICIT-PARAMETER-WINDOWS

采用文中调和和 T_d、R_d 和 λ 对所有 d≥1，若 0<z≤λ/(16T_d) 或 z≥max{φ²R_d,2(2+√6)(d+1)h_d}，则所有 j≤2d+1 的 F_j 全实根且非零根简单，奇数步有正留数。

用铺砖比较约束两侧极点，结合 A′(0) 的精确值和统一节点区域，逐步传递整个区间。

[原文](../phase-eleven/gessel-lin-zeng/diagonal-explicit-parameter-windows.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-NEGATIVE-POLE-SHARP-CONSTANT

n=2d−1，g=G′_n，在一切 z>0 及 g 的负实根 r 中，|r|/z 的下确界渐近为 π²/(4d²log²d)。log(1+z)=o(log d) 时达到该渐近界。

对全部二元路径求统一余弦极限，再按首项权重控制标记集合大小。

[原文](../phase-eleven/gessel-lin-zeng/diagonal-sharp-pole-scales.md)

### ML-GLZ-POSITIVE-POLE-EXACT-INFIMUM

g 在一切正参数下的正根下确界等于全双格路径 U 的首根，乘以 d² 后收敛于显式整函数的首个正根。

用一阶算子传递根的单调性，二阶倒数和限制首根尺度，再用紧集收敛确定极限。

[原文](../phase-eleven/gessel-lin-zeng/diagonal-sharp-pole-scales.md)

## [Erdős–Selfridge 奇数覆盖的最小公倍数下界](../phase-eleven/erdos-selfridge/README.md)

### ML-ES-THREE-MULTIPLES-SIXTY-FIVE

任意互异奇模数覆盖至少有 65 个三倍模数，其中至少 59 个非纯三幂。缺 5 时两界为 141、134，无纯五幂时两界为 164、157。

删去纯三幂后给两条活枝分别赋权，对第一层模数使用分支实际质量。按固定项数的最高费用是凸函数，在每个分段用两个端点控制。

[原文](../phase-eleven/erdos-selfridge/three-two-branches.md) · [v1 发行](https://doi.org/10.5281/zenodo.25118702)

### ML-ES-THREE-MULTIPLES-SIXTY-FIVE-SHAPE

若三倍模数恰有 65 个，模 3、5、9、15、27、81 均出现，有恰五个互不相交的纯三幂类，模 9、27 在同一个异于模 15 的三进首位。

在五个纯三幂的情形，六个分段中只有最末一段允许总数为 65。缺前四幂之一会使可用质量回到更强的一行。

[原文](../phase-eleven/erdos-selfridge/three-two-branches.md)

### ML-ES-THREE-AFFINE-CONDITIONAL

缺模数 15 的互异奇模数覆盖至少含 120 个三倍模数。缺 3 时至少 442 个，缺 3、5 时至少 868 个，没有纯三幂时至少 927 个。

固定三进点，利用后缀上界对五进密度帽的仿射性吸收多层五幂投影，另给含 15 的一支赋权。

[原文](../phase-eleven/erdos-selfridge/three-layer-affine.md)

## [集合划分零点与交错](../phase-eleven/partition-zeros/README.md)

### ML-PART-MARGIN-RESONANT

固定正短块权下，若 \(p=3k+2\) 且固定秩 Airy 首项与权重修正相消，显式多项式的次数 \(1\le m\le k+1\) 与首项决定 \(M_{n,i}-1/p\) 的精确等价式。\(m=1\) 时恒为负，更高各阶的两种符号均可达。

用零点方程消去四次项，选取精确参照权重并在共振的末阶检验系数。

[原文](../phase-eleven/partition-zeros/ordinary/ordinary-margin-resonant.md) · [核验](../phase-eleven/partition-zeros/verification/margin-resonance.log)

## [Vizing 与独立点复制](../phase-eleven/vizing/README.md)

### ML-VIZING-FOUR-ANCHOR-TRIANGLE-WITNESSES

独立最小支配四元组的共邻图是三角形 abc 加 cd。每个三锚公共邻居在其闭邻域外都有 a、b 的专属行时，对任意搭档有指定四锚的整数投影。

提前指定三锚单列，以专属行供应两色。将可能引入三锚共同邻居的双列同时处理，并在撤回时保留所有见证。

[原文](../phase-eleven/vizing/four-roots-triangle-witnesses.md)

## [集合划分零点与交错](../phase-eleven/partition-zeros/README.md)

### ML-PART-GAMMA-AX

固定 \(j\ge2,\kappa>0\)，分母的任意有限条相异移动逆分支在 \(\mathbb C(t)\) 上代数独立。任意解析弧上不存在持续的三条移动分支等模或两条移动分支同常模。

Ax 微分定理、无穷远阶数与反射后的线性关系消元。

[原文](../phase-eleven/partition-zeros/ordered/gamma-branch-rigidity.md) · [核验](../phase-eleven/partition-zeros/verification/gamma-physical.log)

### ML-PART-GAMMA-PHYSICAL

固定 \(j\ge2\)，实际非实根比例在正指数和正形状紧集上一致收敛到 \(F_j(\kappa)\)。极限与指数无关，由最小共轭对的有限角变差给出。实轴及补集的限制测度分别弱收敛。

分支独立性保证实轴上只有共轭对能持续并列。变形固定分支以有理极点排除振幅恒消，再数实轴变号。

[原文](../phase-eleven/partition-zeros/ordered/gamma-physical.md) · [核验](../phase-eleven/partition-zeros/verification/gamma-physical.log) · [v1 发行](https://doi.org/10.5281/zenodo.25117011)

### ML-PART-GAMMA-SHAPE-COMPONENTS

\(F_j\) 连续，每个正形状紧区间上全局次解析，过渡端点有单侧收敛 Puiseux 展开。零比例集在整条正轴上只有有限个连通分支，含 \((0,101/100]\)。

角度公式与受限解析胞腔分解结合大小形状两端定理。

[原文](../phase-eleven/partition-zeros/ordered/gamma-physical.md) · [核验](../phase-eleven/partition-zeros/verification/gamma-physical.log)

### ML-PART-GAMMA-FIXED-SINGULARITIES

指数余项上半平面零点的虚部为 \(2\pi m+\delta_m\)，偏移严格递增至 \((j-1)\pi/2\)。固定奇点至多出现于 \(\lfloor(j-2)/4\rfloor\) 个超越形状，各有一对。

正 Fourier 变换给出逆映射实部界，沿等模曲线积分，并单独控制起始指标。

[原文](../phase-eleven/partition-zeros/ordered/gamma-fixed-exceptions.md) · [核验](../phase-eleven/partition-zeros/verification/gamma-physical.log)

### ML-PART-GAMMA-MULTIPLE

固定 \(j\ge2\)，整个复平面上全部重根按完整重数计数，其占次数的比例在任意正指数与形状紧集上一致趋零。

极限测度几乎处处只有两个横截层。结合固定对分裂速率与导数方程排除重根聚集。

[原文](../phase-eleven/partition-zeros/ordered/gamma-multiple.md) · [核验](../phase-eleven/partition-zeros/verification/gamma-contacts.log)

### ML-PART-GAMMA-CURVATURE

固定 \(j\ge6\)，充分大形状时 \(F_j\) 严格递减且一阶连续可微。每个充分大的相位半周期恰有两个二阶导数跳点，在两点之间严格凹，外侧严格凸。

跟踪驻相点穿过两个真实移动端点，并保留端点速度的平方贡献。

[原文](../phase-eleven/partition-zeros/ordered/gamma-nonanalytic.md) · [核验](../phase-eleven/partition-zeros/verification/gamma-contacts.log)

### ML-PART-GAMMA-MODULUS

取 \(h=1/\eta,\ \kappa=X(\eta),\ j\ge6\)，极限非实比例对 \(h\) 的导数的连续模为 \(C\delta b^{-3}(x^3-6x^2\log x+O(x^2))\)，\(x=\log(1/\delta)\)。下一阶归一化余项有显式聚点区间。

一致控制移动窄带内外曲率，优化一个长度至多 \(\delta\) 的区间与窄带的交长。

[原文](../phase-eleven/partition-zeros/ordered/gamma-tail-modulus.md) · [核验](../phase-eleven/partition-zeros/verification/gamma-contacts.log)

## [满高板与相邻行](../phase-eleven/full-height-columns/README.md)

### ML-SCHUBERT-ADJACENT-NINE

秩 n 任意多列，高度不超过 min(9,n−1)，空集权一且每个非空选列集任取固定有限非负权，追加空行后两行只有简单负根且严格交错，n≥2 时行差严格交错旧行。

交叉行列式对权线性，奇偶行分别排除低秩与高秩中心，端点用 Jacobi 比值差。中间区间用逆递推化为正定二次型，整数 Bernstein 系数覆盖所有秩。

[原文](../phase-eleven/full-height-columns/schubert/adjacent-nine.md)

任意秩均可追加空行，行差比较从 n≥2 起。任意延长列的版本未证明。 [v1 发行](https://doi.org/10.5281/zenodo.25117695)

## [集合划分零点与交错](../phase-eleven/partition-zeros/README.md)

### ML-PART-GAMMA-TANGENCIES

固定阈值的任一正形状紧区间内，不同最小模共轭类发生相切或与重奇点等模的形状与负实标记对只有有限个。

沿假想实解析弧微分，以共同半径和参数方向消去尺度，再用 Ax 超越次数与线性式唯一分解。

[原文](../phase-eleven/partition-zeros/ordered/gamma-tangencies.md) · [核验](../phase-eleven/partition-zeros/verification/gamma-contacts.log)

### ML-PART-GAMMA-SECTOR

固定 \(j,\kappa\)，极限非实比例为零当且仅当负实标记下最小奇点辐角覆盖整个 \((0,\pi/j)\)。此时支撑是一条射线，端点由正实双根决定，内部角度严格单调且密度解析为正。

沿上半平面唯一支延拓，边界法导数给严格角度符号，概率总质量限制扇区。

[原文](../phase-eleven/partition-zeros/ordered/gamma-zero-locus.md) · [核验](../phase-eleven/partition-zeros/verification/gamma-contacts.log)

### ML-PART-GAMMA-EVENTUAL-COMPONENTS

固定 \(j\ge2\)，除有限个零比例形状外，极限非实比例为零即给所有充分大行全窗口严格交错。最终简单负根、最终相邻以及最终全窗口三种形状集都只有有限多个连通分支。避开例外形状的正紧区间上三种全行测试均可约到有限行。

相切形状有限性结合单切口、双根端点、外部根符号和大小形状两端的分离。

[原文](../phase-eleven/partition-zeros/ordered/gamma-zero-locus.md) · [核验](../phase-eleven/partition-zeros/verification/gamma-contacts.log)

### ML-PART-GAMMA-KUMMER

实 \(p>0\) 时 \(M(1,p+2,w)\) 的上根辐角和相对 \(2\pi m\) 的虚部偏移严格递增。一般 \(M(A,B,w)\) 的非实零满足 \(\Re w=(B-2A)T,\ |w|>BT,\ T>1\)，其中 \(A\) 实且 \(B>0\)。

Kummer 方程配方与正 Fourier 混合，沿单条等模曲线微分，控制起始指标。

[原文](../phase-eleven/partition-zeros/ordered/gamma-kummer.md) · [核验](../phase-eleven/partition-zeros/verification/gamma-contacts.log)

### ML-PART-GAMMA-ZETA

对大块指数级数的每个整数阶 \(N\ge2\)，在显式给出的左半平面内，超几何 \(\zeta_N\) 每个指定竖带恰有一个简单实零点。中点位移有首个振荡修正和精确指数上极限。

以上根的严格角序和间距控制共轭留数和，应用矩形 Rouché 计数，再分离第二对的位移。

[原文](../phase-eleven/partition-zeros/ordered/gamma-zeta.md) · [核验](../phase-eleven/partition-zeros/verification/gamma-contacts.log)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-SPARSE-PREFIX-WINDOW

N=2d，θ_N=1/[36(N+2)(1/2+log N)]，0<q+z≤θ_N 且 q,z>0 时 G_{N−1}'(q,z) 非零。0<z≤λθ_N/(16+λ) 时 F_j 对 q 全实根且非零根简单，1≤j≤2d+1，λ=2(√(1+φ⁻²)−1)，φ 为黄金比。

对二元路径按 B 的个数分组，约束前缀位置占用率并对插入一个位置的权重倍数取期望，得严格递减交错和和正根下界。

[原文](../phase-eleven/gessel-lin-zeng/diagonal-sparse-prefix-window.md)

## [集合划分零点与交错](../phase-eleven/partition-zeros/README.md)

### ML-PART-GAMMA-ENDPOINT-CONTACT

零比例形状上，额外最小奇点均为简单根。若仅正实双根处出现额外并列，所有固定正指数最终全行简单负实根，最终全行距严格交错恰当指数大于 1。指数至多 1 时相邻弱交错以正下密度失败。

主对合并时单独提取额外简单根的系数，比较相邻阶差，在指数一处由辐角和均方严格分离。

[原文](../phase-eleven/partition-zeros/ordered/gamma-endpoint-contact.md) · [核验](../phase-eleven/partition-zeros/verification/gamma-log-window.log)

### ML-PART-GAMMA-LOG-WINDOW

对任意固定 \(C>0\) 及充分大的 \(j\)，在 \(0<\log(1+\kappa)\le C\sqrt j\) 上，Gamma 最终全窗口严格交错、零非实比例及正实双根处无更小模奇点三者等价。

实轴尾部作一致圆周比较，紧标记上用 Lambert 分支竞争，利用两侧斜率之差在正实折点精确判定。

[原文](../phase-eleven/partition-zeros/ordered/gamma-log-window.md) · [核验](../phase-eleven/partition-zeros/verification/gamma-log-window.log)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-DENSE-PREFIX-WINDOW

若 z≥2φ²(d+1)²，0<u≤φ²，其中 φ 为黄金比，则 G_{2d−1}'(−u,z)≠0，且所有 1≤j≤2d+1 的 F_j 全实根、非零根简单，奇数步满足正留数条件。

将最后两块单格砖重铺为双格砖，逐位置条件概率给出二项分布下界，逆矩和对数比较把相邻权比压至二次界。

[原文](../phase-eleven/gessel-lin-zeng/diagonal-dense-prefix-window.md)

## [第十一期 · Gessel–Lin–Zeng 猜想](../phase-eleven/gessel-lin-zeng/README.md)

### ML-GLZ-JOINT-ZERO-FREE-ORDER

N=2d。q,z>0 且 G_{N−1}'(q,z)=0 时 q+z 的下确界在 1/[500(N+2)] 与 2/(N+1) 之间。对 0<z≤λ/[500(16+λ)(N+2)]，直至 N+1 步 F_j 全实根且非零根简单。

给定铺法后用固定 S 的实根多项式求奇偶期望，控制逆根二阶矩使好前缀贡献压过坏前缀概率。空铺法的首根给相同阶的上界。

[原文](../phase-eleven/gessel-lin-zeng/diagonal-linear-window.md)

## [集合划分零点与交错](../phase-eleven/partition-zeros/README.md)

### ML-PART-GAMMA-BANDS

到 \(\rho=\log(1+\kappa)\le C\sqrt j\) 为止，\(C>\pi\)，Gamma 最终严格交错区域及其补集各有 \((1/\pi-1/C)\sqrt j+O_C(1)\) 个连通分支。每个充分大行的两类区域有同阶下界。

实际折点间隙的解析展开在每个相位周期中定位两个单交点，反相附近由严格凸性控制。

[原文](../phase-eleven/partition-zeros/ordered/gamma-log-bands.md) · [核验](../phase-eleven/partition-zeros/verification/gamma-log-window.log)

### ML-PART-GAMMA-FIRST-BAND

首段非实区间起点 \(\rho_*(j)-\pi\sqrt j\) 在整数阈值上趋于均匀分布 \([-\pi^2/2,\pi^2/2]\)。选取较高相位周期的例外数至 \(N\) 渐近 \((7\pi^2/12+4/3)\sqrt N/\pi\)，每组七或八个，另有条件次阶律。

二阶展开求反相最小值，保留取整修正，按二次无理序列等分布计数。

[原文](../phase-eleven/partition-zeros/ordered/gamma-log-bands.md) · [核验](../phase-eleven/partition-zeros/verification/gamma-layers.log)

### ML-PART-GAMMA-FRACTION-ONSET

从非实侧以任意速率逼近对数临界边界，逐阈值的行极限非实比例满足 \(\pi F_j\sim\sqrt{-12g_j}\)。有限阈值处还有用实际折点间隙及角速度表示的两项展开。

真实双根左右的对数半径差分别按平方根和线性变化，积分竞争对的角变差。

[原文](../phase-eleven/partition-zeros/ordered/gamma-log-fraction.md) · [核验](../phase-eleven/partition-zeros/verification/gamma-layers.log)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-MOSER-RESIDUE-BOUND

F 含 √3、√11 且有剩余域为 F11 的离散赋值，F(i) 外部点诱导互不相连的 Moser 轴。除至多 19531 条轴外，若每轴有一个少于两个域内邻点的顶点或至少两根整弦，则整个有限构型能五染。

对轴的二次扩张分别检查赋值延伸与双共轭像。整弦充分时每个剩余图五染都能补回，否则域内陪集独立随机五染使单轴失败概率至多 4/5⁷，最后取并界。

[原文](../phase-eleven/unit-distance/moser-residue-bound.md)

## [七边形模的加强提升与严格向量染色](../phase-eleven/unit-distance/README.md)

### ML-UNIT-MOSER-CONGRUENCE-ESCAPE

在指定的数域并及其二次扩张内，对任意正整数 h 有一个有限连通可五染单位距离图，其每种真五染都使至少一对预先指定且 v₁₁(p−P)>h 的域内点异色。每个指定点对由三条域内单位边相连。

用有限同色组合线挑出七点，为每条线与两个颜色基准分别配置一条域外轴，十一进和实绝对值下同时选参数，保证两域内接点分别逼近目标。

[原文](../phase-eleven/unit-distance/moser-congruence-escape.md)
