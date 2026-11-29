# 第三阶段数学研究

2026 年 11 月 29 日。本分支从第二阶段的最后一次公开提交开始。每份研究笔记给出精确定理、先行工作、证明和复现入口。[第二阶段基线](https://github.com/F1Justin/MathLab/commit/04092bc51192edbaed42658bb700602230ca1190) · [第一阶段论文与证书](https://github.com/F1Justin/MathLab/releases/tag/v1.1.0)

| 方向 | 本轮得到的结果 | 证明与复现 |
|---|---|---|
| 无序集合划分 | **每一行都只有实根，当且仅当阈值 $1\le j\le8$。** 本轮证明 $j=5,6,7,8$ 的第 $n$ 行恰有 $\lfloor n/j\rfloor$ 个互异负根。 | [分类证明与证书](partition_classification.md) · [分类论文](../../papers/partitions/threshold-classification.pdf) · [阈值五详证](all_rows_five.md) · [Lean 引理](PartitionClassification.lean) |
| Erdős–Selfridge 奇数覆盖 | 对除数封闭的任意模数族，给出共享素因子的类能全部互斥的充要条件。对 $a\ge1$ 和互异素数 $q,r\ge5$，求出周期 $3^a qr$ 的精确最小漏盖数。 | [互斥构造及 Lean 引理](cover_cycles.md) · [漏盖数与复现](cover_defect.md) · [论文 PDF](../../papers/covering/ternary-tower.pdf) |
| Vizing 的笛卡尔积支配猜想 | 在连通分裂图上实现 Aliabadi–Krop 极值参数线的每个有理点，分数支配数也能同时取到下限。固定四个因子不变量，实际平方图的支配比可以任意大。 | [图族、证明与穷举](vizing.md) |
| Ryser 超图覆盖猜想 | 对 9 月反例论文的一种仿射平面构造，偶数阶至少 64，奇数素数幂阶至少 73。73 阶至少有 68 个点同处五条指定删除线上。 | [点线计数与小阶排除](ryser.md) |
| Erdős 最小重叠 | 在 Leon 的 9,408 段构造上取得精确有理上界 $0.38085601258718311139\ldots$，比修正总质量后的原构造约小 $2.60\times10^{-12}$。 | [位移证明与整数证书](overlap.md) |
| Hadwiger–Nelson 平面染色 | 在 Heule–Przybocki 449 顶点图用到的 98 个方向上，允许任意平移后的图色数仍恰为五。完整模上 126 个方向的最少加法颜色数为六，已给出圆染色上界 $28/5$。 | [方向分类与 Lean 染色核验](heptagon.md) · [非线性染色障碍](heptagon_quotients.md) |
| 偏序集 1/3–2/3 猜想 | 对 18、24、30 元的特定宽度三偏序集作精确搜索，分别用添加关系后的线性扩张计数复核最小样本。此次样本均高于三分之一。 | [搜索范围、最小样本与方法](counterexamples.md) |

**分界与行间交错。** 小阈值的先行证明、第二阶段的阈值四定理和每个 $j\ge9$ 的反例族，与本轮四个正例合起来给出全分类。即使 $j\ge9$，固定阈值后仍只有有限多个失败行。阈值五至八的证明使用整数相位的交替符号，同时控制小半径、紧半径范围和两个鞍点并合的区域。紧半径部分另有消去行号的谐波证书。行间交错的验证范围分别为阈值五至七的前 4,096 行和阈值八的前 6,000 行，每个阈值都检查了一至 $j$ 的全部行距。阈值四已有全阶交错定理，五至八的全阶交错仍待证明。[小阈值先行工作](https://www.symmetricfunctions.com/realRootedOpenProblems.htm) · [阈值四](../priority-frontier/partitions/all_rows_four.md) · [固定阈值的渐近定理](../priority-frontier/partitions/fixed_threshold_rows.md) · [九以上的反例族](../priority-frontier/partitions/every_threshold_from_nine.md) · [十二个外侧根](outer_roots.md) · [随行号线性增长的外侧根数](sector_ranks.md)

## 文献如何影响了选题

* 奇数覆盖的 11 月预印本给出了若干小周期候选。9 月 Schroeder 已发布带 Lean 材料的九素因子下界和 $9\,704\,539\,845$ 的周期下界。因此小周期重算没有列作纪录。转向精确漏盖数后，8 月 Öztürk 提出的三个奇素数公式以及 4 月的相关计算也已列作先行工作。[11 月预印本](https://doi.org/10.5281/zenodo.24587641) · [9 月论文与形式化](https://michaelschroeder.ai/research/NinePrimeSupport/companion) · [三素数猜想](https://www.researchgate.net/publication/412442828_Closed-form_nonexistence_certificates_for_odd_covering_systems) · [长期研究档案](https://the-omega-institute.github.io/trureturing-mdbook/Problems/erdos-7-odd-covering-systems.html)
* Vizing 方向从最新 $2/3$ 界证明的命题 6.1 和注 6.3 出发。另一篇 11 月预印本研究小图的标号证书和局部线性规划。早在 2009 年 Aharoni 和 Szabó 已证明弦图与任意因子满足 Vizing 不等式。本轮研究的分裂图属于这一类，价值在于实现极端参数并解释原方法丢失的信息。[Aliabadi–Krop](https://arxiv.org/html/2607.01109v3#S6) · [aiXiv 的 11 月预印本](https://aixiv.online/abs/2611.03001) · [Aharoni–Szabó](https://page.mi.fu-berlin.de/szabo/PDF/vizing.pdf)
* Ryser 一般猜想已有 2026 年 9 月的反例论文。平面至少六色也已有 9 月证明，11 月可用一个精确坐标的五色图检验寻找有限六色见证的方法。本轮对特定 Ryser 构造给出必要条件，对 449 点图方向的所有平移给出显式五染色。[Ryser 反例论文与证明范围](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/docs/162.md) · [平面六色下界](https://github.com/openai/math/blob/main/preprints/The-Euclidean-plane-is-not-five-colorable-September-23-2026/paper.pdf) · [Heule–Przybocki](https://arxiv.org/html/2611.28518v1)
* 最小重叠的已发表界、形式证书和排行榜数值更新不同步。复算从当前榜首公开数组入手。Price 公布的下界 $0.38055470$ 已超过另一份登记预测的上端 $0.3804226780\ldots$。该比较引用 Price 的已公布证书，本轮独立重算的是上界的全部格点位移。[公开主榜](https://einsteinarena.com/problems/erdos-min-overlap) · [Price 的证书](https://github.com/Leeham06972452/erdos-36-lower-bound) · [构造与预测登记](https://github.com/teorth/optimizationproblems/blob/main/constants/1b.md)
* 偏序集方向依据 10 月大宽度及大范围结果选取搜索对象。集合划分对照提出者的开放问题页、MathOverflow 讨论、上游 GitHub 研究记录和第一阶段 Hexagon 修订稿，核对已有渐近定理、小阈值证明及原猜想的量词。[Aires 等](https://arxiv.org/html/2609.30888v2) · [Alexandersson 的问题目录](https://www.symmetricfunctions.com/realRootedOpenProblems.htm) · [MathOverflow 原题](https://mathoverflow.net/questions/462360/set-partitions-with-big-blocks-real-rooted-polynomials) · [上游讨论](https://github.com/PerAlexandersson/RealRooted/issues/1773) · [Hexagon 修订稿](https://hexagonmath.org/2611.01129v2)

## 扩展调查

Frankl 并闭集猜想适合用区间算术检查熵方法的极限。Costa 和 Sadhu 的 10 月预印本同时给出下界和其方法的数值天花板。Quantavane 随后公告了更高数值，公开页面将论文发行列为后续步骤。本轮将该公告保留为待核的归属信息。[Costa–Sadhu](https://arxiv.org/abs/2610.02295) · [Quantavane 公告](https://quantavane.com/major-results/union-closed-sets-conjecture/)

实数分离子集和问题与已有的覆盖对偶证书更接近。Notik 已用有理分室证书求出 $n\le8$ 的精确值，并证明两个整数构造族在各自分室内最优。跨分室搜索 $n=9$ 需要排除所有潜在更优的实数构型。这给出了与既有对偶工具匹配、能通过有限证书结束的候选问题。[Notik 的预印本与证书入口](https://arxiv.org/abs/2611.17360)

Erdős–Straus 猜想已有验证至 $10^{18}$ 的计算报告。Chamberland 在 2026 年把恰有两个分母被素数 $p$ 整除的解，等价地写成一个除数表示条件。这给出了筛选例外素数的算术约束，最终反例还须排除恰有一个分母被 $p$ 整除的解。[Mihnea–Bogdan](https://arxiv.org/abs/2509.00128) · [Chamberland 定理 1](https://math.colgate.edu/~integers/aa42/aa42.pdf)

优美树标号猜想的已发表计算覆盖至 35 个顶点。11 月一份预印本给出在任意树上附加大量叶顶点的充分条件，可据此排除一类高叶密度构造。循环 Hadamard 猜想在 9 月已有一般性证明文稿，本轮将反例搜索资源留给前两个问题。[Fang 的计算](https://arxiv.org/abs/1003.3045) · [叶扩张阈值预印本](https://hexagonmath.org/pdf/2611.01141v1) · [循环 Hadamard 证明与形式化范围](https://github.com/openai/math/blob/main/lean/docs/179.md)

本分支发表的是有公开提交时间的研究笔记。证明与计算由 AI 主导，独立 API 审查在隔离的上下文中进行，关键有限结果附确定性复现材料。Lean 核验范围逐条写在相应笔记内。第三阶段尚无独立人类同行审稿或期刊录用。

本轮通过项目原有的 Responses API 账本结算 13 次 GPT-6.2 Astra 调用，共 11.880560 美元。截至 2026 年 11 月 29 日，49 次项目调用累计 41.055280 美元，90 美元预算余额 48.944720 美元，在途预留为零。最后一次审查独立推导了闭合路径的误差界，并提出用最高两项压住远端角度的方法。将该方法加强后，实部至少 1,024 的闭合估计只需检查标量常数。[数学推导与审查范围](partition_classification.md)
