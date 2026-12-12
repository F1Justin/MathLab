# Vizing 与独立点复制

把两个因子中的独立点替换为任意数量的假孪生点后，支配两组复制点的直积，恰好等价于原图上的一个加权覆盖问题。全图的支配数只多出至多 \(|P||Q|\)，其中 \(P,Q\) 是两个核心点集。复制数共同增大时，支配数最终精确为 \(L\lambda+d\)，并有显式起始界。判据让满足条件的复制图对符合 Vizing 不等式。[定理与证明](clone-product.md)

各类型复制数可独立改变。行、列分别截在 $|P||Q|+|Q|+1$ 和 $|P||Q|+|P|+1$，给出全参数的分段仿射精确公式。通用加性误差 $|P||Q|$ 对每对核心大小均可取等。[全参数公式与取等例](clone-multiplicity-regions.md)

共同复制的精确仿射期从 $2|P||Q|+\max(|P|,|Q|)+1$ 开始。对固定基础因子的 Vizing 不等式，只需考虑每类一份或两份。[阈值与收缩证明](affine-onset.md)

[逐项结果](verification/results.jsonl)

若两个核心图每点都挂同数 \(L\) 个叶子，则直积支配数恰为 \(L|V(P)||V(Q)|+a\gamma(Q)+b\gamma(P)-ab\)，其中 \(a,b\) 是两个核心的孤立点数。星图与每点挂不同叶数的冠图还具有锐利可达的下界。 [公式与证明](pendant-corona-product.md) · [精确复算](verification/pendant-corona-product-kanako.log)

任意图与变叶数冠图的直积有逐核心块下界。冠图核心无孤立点时，支配数达到 \(|V(G)||V(Q)|\) 当且仅当每个核心点的叶子数至少为 \(\Delta(G)+1\)。完全图因子在所有变叶数下还有精确公式。 [阈值和精确公式](one-pendant-corona.md) · [复算](verification/one-pendant-corona-kanako.log)

星图与任意变叶数冠图的直积可取一个只在核心图上优化的公式。每个分量的单叶核心点少于星图叶数时公式精确。一般误差的逐分量整数界对每个星图大小都可取等。 [公式与锐例](star-variable-corona.md) · [精确复算](verification/star-variable-corona-kanako.log)

在阶数至少 14、循环边割至少 5 的连通三正则图上，只要支配放置的闭邻域令牌总松弛不超过 4，就存在整数 \(k=\gamma(G)\) 投影。这对任意非负列成本给出常数一，并证明 \(\gamma(G)=4,\ |H|=4q+2,\ \gamma(H)=q+1\) 的整个搭档类，包含 Heawood 图。 [证明](tight-neighborhood-projection.md)

对任意支配数为 5 的图 \(G\)，\(\gamma(G\square\mathrm{Heawood})\ge20\)。通过 Fano 关联矩阵反演容量，所有正容量反例只剩四型，各型都可用紧分量的距离二补色得到五个整数投影。 [证明](heawood-rank-five.md)

Heawood 图与任意支配数为 6 的图满足 Vizing 不等式，下界 24 可以取等。Fano 关联矩阵将正容量反例减至一型，其五条线上的六个令牌行形成闭邻域两两不交的打包。紧列引出的打包引理适用于任意搭档。 [证明](heawood-rank-six.md)

Heawood 图对任意搭档满足 Vizing 不等式，常数一对无边搭档可取等。它的 21 个最小支配集任选作锚，都能把任意支配放置投影成四个守容量的支配集。证明适用于有独立最小支配集且所有最小四元组均按两侧各二分布的二分图，包含固定四锚外的 Heawood 假孪生扩张。 [全搭档定理](heawood-all-partners.md)

若一个最小支配集的闭邻域覆盖 \(F\) 每条边，则任意 \(F\square H\) 支配放置都有逐列容量可行的 \(\gamma(F)\) 个整数投影。锚集独立时还保留每个锚点，任意非负列成本下成立。显式族可使支配数 \(k\) 与二打包数 \(\lceil k/2\rceil\) 的差无界；添一个特定点后分数支配数精确为 \((k+1)/2\)。 [闭邻域覆盖与任意秩投影](neighbourhood-edge-cover-projections.md)

对任意 \(t\ge0\)，构造了 \(11+2t\) 点连通图，\(\gamma=t+3\)、公平接收数与独立集支配参数均为 \(t+2\)，二打包数为 \(t+1\)。这族图也没有同支配数的 Hartnell–Rall Type \(\mathcal X\) 生成上图。全部图均满足闭邻域覆盖与锚定投影判据。 [严格分离的连通图族](connected-fair-reception-separation.md)

预先固定每行的标签时，逐列得到 \(k\) 个整数支配投影有一个充要条件。任意支配数 \(k\) 的基图作 \(k\) 重团扩张都满足该条件。\(k\ge3\) 时，\(C_{3k-2}\) 排除了该规则一切较小的统一团大小，给出精确门槛。支配数二的图可固定任意最小支配对。 [固定标签与锐界](fixed-row-projections-and-clique-blowups.md)

对 \(n=(2d+1)(k-1)+1\)、\(k\ge3\) 的环幂 \(C_n^d\)，非均匀团扩张可用预置行标签作全搭档整数投影，当且仅当 \(k\mid d\) 或每个团至少有 \(k\) 点。若 \(k\nmid d\)，任何合格方案中每个团都实际出现全部标签。 [非均匀团阈值](nonuniform-blowups-of-cycle-powers.md)

[用两个相邻列判定全搭档支配投影](universal-row-map.md)给出任意固定行映射保持每个笛卡尔积支配集的充要条件，搭档 \(K_2\) 就能检验。由此可在原图外给新增点任意连边，同时保留支配数、分数支配数及已有的锚定逐列整数投影。

设 $k=\gamma(F)$，$r$ 为最大度点中闭邻域两两不交的最大点数。若 $n\ge k\Delta$ 且点连通度 $\kappa\ge 2r(\Delta+1-n/k)$，任意搭档及非负列成本均有常数一投影。后一式严格且 $n>2k$ 时，每个含边的搭档分量还给普通乘积下界多加一。所有有限射影平面、仿射平面的点线关联图都满足严格情形。[点割与有限平面](vertex-cuts-and-plane-incidence.md)

[点与超平面](projective-space-incidence.md)在所有 $d\ge3$ 的有限射影空间上给任意搭档和非负列成本以系数 $2(q+1)$。除 $\mathrm{PG}(3,2)$ 外，每个含边分量再使普通下界多一。例外图与每点挂一叶的 $K_{30}$ 恰取等。

[广义四边形](generalized-quadrangle-incidence.md)给所有 $\mathrm{GQ}(q,q)$ 关联图的全搭档带权不等式，普通下界再加含边分量数。非等阶时若 $(s-t)^2<4(s+t+1)$，单图支配数也恰为 $2st+1$。

**[任意有限广义四边形的支配数](generalized-quadrangle-domination.md)**　对所有 $s,t\ge1$，点线关联图的支配数恰为 $2st+1$，给出了 Héger 与 Hernandez Lucas 第 5 节一般参数问题的证明。

[全部最小支配集](generalized-quadrangle-minimum-sets.md)在 $s,t\ge2$ 时恰由一面旗的距离二层和一个端点组成。旗及端点唯一，总数为 $2(s+1)(t+1)(st+1)$。

[非等阶广义四边形的两侧行权](generalized-quadrangle-unequal.md)给所有 $2\le s<t$ 及其对偶的全搭档带权不等式。与等阶结论合并，厚参数全覆盖，普通乘积下界统一增加含边分量数。

[完全多部图的一次细分](complete-multipartite-subdivision.md)对至少三部，或两部均至少二点的情形，给出系数 $n-1$ 的全搭档带权不等式和普通含边分量加项。其中完全二部图给出全部薄广义四边形。至此任意有限广义四边形的关联图均满足 $\gamma(F\square H)\ge(2st+1)\gamma(H)+b(H)$。

[独立四锚分成两对的支配投影](paired-roots-four-projection.md)允许任意搭档和非负列成本。若每行只接触一对锚且共邻点外两种专属行都存在，逐列容量足够投影为四个支配集。另构造出单列必须改色的无限族。

[四锚共邻图与极小横截集](four-roots-minimal-transversal.md)去掉了专属邻居条件。给定独立最小支配四元组，只要共邻图没有完美匹配或恰为两条独立边，就得到全搭档整数四投影。特别适用于二分图中跨两部的独立最小支配四元组。

[二分图和部分目标的四投影](partial-target-fours.md)覆盖 $i(G)=\gamma(G)=4$ 的每个二分图及其任意独立最小四元组。部分目标只消耗目标闭邻域内的容量，可相加得到同时满足 $\rho=2r+2t,\ \gamma=2r+4t,\ i=3r+4t$ 的连通二分图全搭档整数投影。

[共邻图为四点路径时的投影](four-roots-path.md)补齐所有森林。给定支配数四及独立最小四元组，只要其共邻图是森林，就对任意搭档存在保留四个指定行的整数投影。

[三角形带悬边的四锚投影](four-roots-triangle-tail.md)允许两类跨行。结合森林情形，若四锚共邻图不含四边形且每行接触至多两锚，就有任意搭档上的锚定整数四投影。

[三锚公共邻居的专属见证](four-roots-triangle-witnesses.md)允许三角形带悬边的共邻图出现三色行。若原图无三角形，只需三角形上不接悬边的两锚各有一名专属非锚邻居。
