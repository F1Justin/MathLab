# MathLab 第二次成果收割 · 2026 年 12 月 9 日

[逐定理台账](../../index/README.md) · [发行、DOI 与投稿编号](publications.md) · [匿名复验](anonymous-publications.json) · [Git 源文件冻结](repo-source-freeze.jsonl)

| 成果 | 原始证据与本轮处置 |
|---|---|
| 一般 Schubert | b7fc6e2、ae8ff7d、6ada04b、5a66e13、dd754a7 的主体计数、公共环域、共形偏离和极端根组成独立论文。将 Darboux 端点近似改写为首回符号的双端系数卷积，由另一个模型上下文重构核实。精确程序核对 255 个小秩掩码。第四节点的四组 54 格片全部补验，封闭所有合法阶的该节点符号。[论文](../../../papers/editions/schubert-general/) · [236 份来源与版本对照](schubert-gap-audit.md) · [第四节点证明接合](schubert-fourth-node.md) |
| 增长阈值集合划分 | 审查临界尺度、对数斜率、正幂范围和两个交错窗。恢复四份仅见本地的证明、两只核验器，以及第一鞍点证明的本地增量。[逐定理审计](threshold-audit.md) · [65 份来源身份](threshold-sources.json) · [五次有序条带](ordered-quintics.md) · [Gamma 与采样 Turán 旧稿对照](late-partition-archive-audit.md) |
| Vizing | 恢复 9b04774 的全部有理参数线、最小分数支配数与固定四参数平方比无界。把原克隆计数写明为下界 \(5L\)，精确归属已有三元组图种子。[证明与文献审计](graph-audit.md) |
| 开放固定宽度网格 | 第二期两对完整状态向量给出全宽度公式。三行需求三和五行需求二的九个精确例外由逐坐标周期和归纳得到。完整原跑回执与本轮逐坐标核验各有记录。[图证书审计](graph-audit.md) |
| 最小重叠 | 从 9ac8366 和 phase5_overlap_benchmark 恢复单平台二分障碍、三分构造和多平台压力条件。三个有理例重跑所有正负滞后。[独立审查](overlap-independent-review.md) |
| Ryser | 从 phase3_ryser_pencils_001 原答复找回 Git 笔记遗漏的第二混合矩、73/79/83 阶限制及 73 阶点型表。点型满足汇总矩，几何可实现性仍开放。[逐定理审计](ryser-audit.md) |
| Eulerian 矩阵平方 | 找回本地正对数相位网格、混合项过渡环域和两个既有端点界。合并三段给出 \(\log n\ge1200\) 的有效全行结论。旧证书覆盖 \(n\le1040\)，本轮独立检验重跑到 33。[英文技术报告](../../../papers/editions/eulerian-matrix-square/eulerian-matrix-square.pdf) · [证明与复现](eulerian/eulerian-audit.md) |
| 孤独跑者 | 50 人近同步核心与八人自由扩展的精确最优有两份原始证明，另有有限扩展决策。三页英文稿合并独立证明与有限决策。一般 58 人仍开放。另恢复两速补位、素数网格证人与局部端点容量。[技术稿与复现](runner-core/) · [来源与核验](runner-core-F1.md) · [方法补记](runner-methods.md) |
| 有限域 Cayley 染色 | 从第四期冷分支找回三次染色可线性化的全部有限域分类。其他域各有二维反例，且障碍次数最小。已发布原始推导、完整英文证明与小域复现。[公开报告](https://doi.org/10.5281/zenodo.24993144) · [历史审计](git-history-audit.md) |
| 单位距离图 | 恢复反射七边形模的 \(19m/7-1/2\) 提升阈值、三角格纤维和染色充分条件。方向分类已有独立论文，普通色数仍为五或六。[技术报告](unit-distance-technical-report.md) |
| Goldbach | 核对三份历史提交及上游任务。条件拆分和无条件 \(n/500000\) 比较已获上游 Lean 验收，父任务和纯素数下界仍开放。[精确状态](goldbach-derivatives-audit.md) |
| 既刊版本补齐 | Singleton 基底分类及二块极小值明确归 Korec。奇数覆盖修正标题排版。WT 固定轮廓的共格极点、两格损失和 Pell 界首次补 Zenodo。采样 Turán 沿用同族 DOI，三篇跑者既刊稿首次补 Zenodo。[WT 旧稿审计](wt-archive-audit.md) · [数学与归属审核](prior-editions-audit.md) · [平台核对](publications.md) |

## 保留的技术范围

- 50 人核心的技术稿限于指定近同步相位与固定核心，允许八个任意整数速度及相位。固定 57 人的 Lean 工程核验的是另一数学对象。
- Eulerian 巨大的中间有限区间尚无全行证明。最终交错和统一正相位网格的起始阶仍为存在性。
- 反射模的商提升、纤维和染色充分条件保留为结构报告。有限商的构造须达到明确提升条件才可用于平面问题。
- 任意 Schubert 形状的全实根性仍开放。第四节点已覆盖全部合法秩。其余节点的符号和五阶波附近的有限反例另见专项审计。
- 增长阈值 \(j/W(n)\to1\)、若干共振斜率、跨平方根尺度的全窗交错和严格的 \(3/8\) 下侧对应式均未纳入主稿。阈值四的 128 分片 Arb 已补验，五次有序条带的 486 行已补齐精确 Sturm 计数。

## 档案范围

公开主仓库由首个提交 9c5345f 起建立可检索索引。核对两个现行 worktree、stash、reflog、两个冷 Git bundle、封存源包和 87 份模型回执。旧 bundle 有 12 个当前分支外的修订。逐树扫描另定位 127 段 MathLab 历史版陈述，其中有旧版覆盖、同题更强版、严格有限例及未完证明。重跑两份划分根证书与第四期单位距离图的颜色证书，核实若干上游证明的原贡献者。[早期证书](historical-supplements.md) · [历史逐树审计](git-history-audit.md) · [模型答复审计](model-response-audit.md)

完整本地 SHA-256 清单、压缩包成员清单、私有通信底稿和旧版本投稿包位于工作区的 _archive/publication/second-harvest-20261209/。公开索引同步保存已审成果、内核声明的确切范围和原文抽取入口。待核的抽取项包括同题不同证明、复算中间量、未完成论证和开放命题。额外付费 API 支出为零。[内核证据核对](formal-scope.md)
