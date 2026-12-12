# MathLab 第十一期

[成果总表](成果总表.md) · [12 月 12 日发行与复核](closeout/2026-12-12.md) · [12 月 10 日初版](closeout/publications.md)

- [四次 Cayley 染色与全秩高度证书](quartic-colouring/README.md)
- [宽板严格交错与二次铅笔](wide-board-interlacing/README.md)
- [Schubert 行锥与跑者临界构型](row-cones-and-runner-thresholds/README.md)
- [双长列的短高度交错](short-height-interlacing/README.md)
- [线性秩界与 Gamma 实根性](linear-rank-interlacing/README.md)
- [相邻秩端点比较](endpoint-comparison/README.md)
- [满高板全秩实根性与根迁移](full-height-columns/README.md)
- [双列公共根的角度局部化](angular-localization/README.md)
- [双列首段分离与有序实根性](first-edge-separation/README.md)
- [双列相邻行交错](two-column-interlacing/README.md)
- [近满高三列与保矩细分](three-columns-and-moment-mesh/README.md)
- [固定列数交错与八次范数](fixed-columns-and-octic-colouring/README.md)
- [中央交错与锐利三重关联界](central-interlacing-and-incidence/README.md)
- [集合划分零点与交错](partition-zeros/README.md)
- [Gamma 连续形状相图](gamma-phase-diagram/README.md)
- [WT 正概率平滑与连续跑者目录](wt-positive-smoothing/README.md)
- [Jacobi 混合和的首列归一化](jacobi-first-cut-normalization/README.md)
- [Schubert 第七、第八正 Jacobi 节点](jacobi-first-cut-mean/README.md)
- [Schubert 中央全秩、前十三节点和高频界](jacobi-higher-positive-nodes/README.md)
- [Erdős–Selfridge 奇数覆盖的最小公倍数下界](erdos-selfridge/README.md)
- [单位距离图与平面三点扩张](unit-distance/README.md)
- [Heawood 全搭档与笛卡尔积支配](vizing/README.md)
- [Gessel–Lin–Zeng 增长删除数与固定保留数的全根交错](gessel-lin-zeng/README.md)


2026 年 12 月 9 日。本轮得到有限域平面 Cayley 染色的最小障碍次数全分类，闭合增长阈值在 \(j/W(n)\to1\) 的非实根缺口，并推进 Schubert 相邻行、Gamma 有序六次条带、WT 窗口近似和多平台最小重叠。证明及计算材料为本地研究稿，外部审查尚未进行。

## 移位孤独跑者

把既有全圆前缀决策推广到任意有理残余。若新增 \(k\) 人、半径满足 \(2dk<1\)，最大速度无界当且仅当至多 \(k-1\) 人已闭覆盖残余的全部正长度分量。其余情况用最长残余段逐层给出所有速度的上界。[证明](runner/finite-extension.md)

对 58、62、81、84、94 人做了连续相位改良、换速、删减和精确覆盖复查。62、81、94 人各有一组有理配置恰达到临界半径，并由各自的两人瓶颈环证明，在固定速度的小相位邻域内无法改成严格反例。58 和 84 人的两组近失排除了任意单人换速换相，量词仅限于各自其余跑者固定。严格的剩余规模尚未攻克。[试验与复算](runner/search.md) · [公开基线](https://www.munimtech.com/research/shifted-lonely-runner-82-83)

58 与 60 人另有一套仿射临界构型。在各自的连续相位盒内，两槽允许任意整数换速换相仍无法改进。若所有新速度均为对应的 59 或 61 的正整数倍，则排除至二十三槽。[临界配置](row-cones-and-runner-thresholds/runner/truncated-affine-threshold.md) · [多槽折叠证明](row-cones-and-runner-thresholds/runner/folded-many-replacements.md)

## Schubert 拟阵

双长列 \(1^p,2^q,H,K\) 在 \(K\le86\) 时全秩实根，在 \(n\le544\) 时覆盖全部合法列高。所有秩的中央正节点 \(0<r\le1/2\)、从最右侧起的前十三个正节点，以及 \(K\sin\theta\ge500\) 的正节点均已有严格混合符号，允许任意独立有限非负列权。[全秩短高度](short-height-interlacing/schubert/double-through-86.md) · [秩 544 内全节点](jacobi-higher-positive-nodes/schubert/finite-all-angular.md) · [第十三节点](jacobi-higher-positive-nodes/schubert/further-positive-nodes.md) · [中央全秩](jacobi-higher-positive-nodes/schubert/central-mid-ranks.md) · [全高度 500 与半秩 225 界](jacobi-higher-positive-nodes/schubert/upper-500-and-225.md)

满高板允许任意秩、任意列数和任意非负选列集权，整个 \(Z\) 有与秩相等的简单负根。独立列权增加时，每个 Gamma 根严格右移，\(Z\) 的非中心根远离 \(-1\)。[满高实根性](full-height-columns/schubert/full-height-gamma-interlacing.md) · [严格根迁移](full-height-columns/schubert/full-height-root-monotonicity.md)

若 \(n\ge118K\)，双长列在全部角区有严格混合符号，因而全行有 \(n\) 个简单负根。这把此前同一范围的秩高倍数从 256 降到 118。 [全角度比例界](jacobi-higher-positive-nodes/schubert/short-proportion-118.md)

在 \(n\sin\theta\ge2650\) 的实际正 Jacobi 节点，双长列的所有有效混合组均严格外向，列高任意。于是从右数第 1021 个及其后的正节点全部闭合。 [统一节点指标界](jacobi-higher-positive-nodes/schubert/large-node-index.md)

在外侧角区 \(r\ge63/64\)，频率门槛降至 \(n\sin\theta\ge900\)，从右数第 289 个及其后的正节点对所有合法双长列高度闭合。反射半区 \(K>n/2\) 在整个 \(r\ge1/2\) 角区也满足同一频率界。 [外侧节点与反射半区](jacobi-higher-positive-nodes/schubert/outer-node-index.md)

双长列全部合法高度在 \(n\ge2.25\cdot10^{13}\) 时都有 \(n\) 个简单负根，允许任意独立有限非负列权。更紧的 Bessel 转移将此前无高度限制的秩门槛 \(4\cdot10^{22}\) 压低了九个数量级。 [全角度大秩定理](jacobi-higher-positive-nodes/schubert/large-rank-22-trillion.md)

任意底板及其相邻行扩张，在每部分统一加足够多的单位权全高列后严格交错。所需宽度只依赖秩，旧列可以带任意非负权。固定原底板时，最靠近零的根有锐利首项 \(-(m-1)!q^{-(m-1)}\)。一般双长列及无宽度条件的相邻行交错仍开放。[宽板相邻行](schubert/wide-row-interlacing.md)

## Gamma 集合划分

在有序点 \(\kappa=1\)，任意阈值 \(j\ge2\) 的次数不超过十的所有行都有简单负根，并共享一个包含 \(\kappa=1\) 的开形状区间。区间宽度为存在性结论。次数继续增长的有序行和连续形状全相图仍开放。 [十次及以下全参数证明](row-cones-and-runner-thresholds/ordered/full-nine-ten.md)

## WT 逼近

在实际支撑 \([-R,R]\)、质量一、能量 \(4/3\) 的类上，得到到规范偶根 \(W\) 的最小 \(L^2\) 距离的精确公式。指数为 \(\rho\)，因子为 \(R^{-3/2}\)，前导常数随半径振荡，有精确的上下极限。全滞后自相关非负和双覆盖表约束下的最优指数仍开放。[锐利常数](wt/profile-projection.md)

## 有限域 Cayley 染色

在 \(\mathbb F_q^2\) 上，最低障碍次数对每个有限域得到精确分类。\(q=2,3,5\) 时任意真染色蕴含线性真染色。在原三次定理中仍可线性化的 \(\operatorname{char}\mathbb F_q>3,\ q\equiv1\pmod3\) 各域，首次障碍恰在五次，四次不存在。构造的图的色数恰为 \(q\)。高维的四次问题已有大域范数判据，另给出高次奇单项式的余类判据和显式充分域阶界。[平面全分类](cayley/plane-degree.md) · [高次与高维](cayley/higher-degrees.md)

对 \(a\ne0\)，四次式 \(xy(xy-a)\) 在每个 \(q>2\) 的有限域上恰需 \(q\) 色。在偶特征上可由加法映射真染，并排除域线性真染。对更高次的乘积水平集，最优色数可化为投影单射的最大独立子空间。相对迹族的精确色数为 \(q\) 或 \(q|K|\)，子域水平集族为 \(q^2/|K|^{\gcd([F:K],2)}\)。[乘积水平集全参结果](cayley/product-level-colouring.md)

二维 \(K\)-线性乘积水平集的色数已全参数分类，常规值为 \(q^2/|K|^2\)。恰在水平集是某个二次子域的标量倍、且上方扩张为偶次时，色数降为 \(q^2/|K|^4\)。任意正维水平集的独立数上界 \(|S|^2\) 也有完整取等判据。[二维分类与锐利上界](cayley/two-dimensional-product-levels.md)

高次乘积水平集有锐利的独立数缺口。若 \(m=\dim_K S\ge2\)，且 \(S\) 不是子域的标量倍，则 \(\alpha(G_S)\le |K|^{2m-2}\)。每个基域和每个 \(m\ge2\) 都有取等例。所有水平集都跳过 \(\alpha=|K|^{2m-1}\) 这一档。 [证明与范数构造](cayley/product-level-gap.md)

对维数 \(m\ge4\) 的非子域型乘积水平集，锐界 \(\alpha=|K|^{2m-2}\) 有完整取等判据。水平集须含 \(m-1\) 维子域的一条标量线，且上方扩张为偶次。每个最大独立集都是相应二次共轭图的平移。三维有不含这种标量线的取等例。 [取等分类](cayley/product-level-extremizers.md)

对五次和六次多项式，真步的相互作用及其范数块已有结构定理。七次及以上则可利用极化的正维奇点恢复满坐标线性范数。 [五次相互作用](row-cones-and-runner-thresholds/cayley/maximal-step-interactions.md) · [六次分解](row-cones-and-runner-thresholds/cayley/sextic-norm-blocks.md) · [高次极化](row-cones-and-runner-thresholds/cayley/higher-norm-polars.md)

在 \(\mathbb F_3^3\) 上，非空 Cayley 图或者线性三染，或者至少需要七色，七色界有显式取等。七边形模的 729 点三元约化为范数一图，精确谱给出至少五色，并排除所有不超过 27 点的无环加法商五染。 [证明、见证和复算](cayley/ternary-rank-three.md)

七边形模的范数一图中，所有 81 点无环加法商的独立数至多 13，且有取等。不超过 81 点的商图最少恰需七色，显式七染回拉后通过 729 点原图全部 10206 条边。原图的最优加法染色恰用九色。 [锐界、七色色号和复算](cayley/norm-one-rank-four.md)

## Eulerian 矩阵平方

全行简单实根性及去零后的严格相邻交错已连续验证到第 1500 行。从第 1501 行到已有大阶定理之间仍有缺口。 [有向舍入证书](row-cones-and-runner-thresholds/eulerian/finite-1500.md)

## 增长阈值集合划分

若 \(j/W(n)\to1\)，每个充分大行有简单非实根。\(j\) 在 \(W(n)^{3/2}\) 尺度时，主阶实根和非实根的两个开区均已判定。临界曲线上的对数尺度分界及两个开半圆内的下一常数也已求得，完整边界相图仍开放。 [斜率一的中心](threshold/poisson-center.md) · [斜率一的下侧](threshold/poisson-lower-shoulder.md) · [主阶实根区](row-cones-and-runner-thresholds/threshold/strict-real-region.md) · [临界常数](row-cones-and-runner-thresholds/threshold/first-half-boundary-constant.md)

## Erdős 最小重叠

对任意多个活动平台，给出严格二分存在的充要条件，以及指定首阶方向时、逐个活动格点在一阶或二阶严格下降的充要条件。三等分有独立的线性充分判据和两活动平台的有理达例。存在某个严格改善细分的一般问题仍开放。 [多平台判据](overlap/plateau-dual.md) · [三等分判据与见证](row-cones-and-runner-thresholds/overlap/linear-trisection.md)

## 证据

[Kanako 原始回执与近失数据](verification) · [逐项证据与来源](verification/results.jsonl) · [本轮文件摘要](verification/SHA256SUMS)
