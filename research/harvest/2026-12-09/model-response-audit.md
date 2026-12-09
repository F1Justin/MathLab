# 历史模型答复核验

直接读取 `package1/api_runs` 的 87 份 API 回执，提取助手可见正文，并保留原回执和摘存文本各自的 SHA-256。78 份正常完成，5 份达到输出上限，4 份调用失败。可读的 82 份正文都与 `answer.md` 摘存一致，比较时忽略首尾空白。另有一份空的摘存文件。不同回执没有逐字重复的完整正文，同一数学结果的不同表述沿同一台账标识归并。

| 原材料 | 核验范围与去向 |
| --- | --- |
| 第一批跑者答复 | `two_free_001` 的慢轨闭窗、反射长度检验和相位扫线，`prime_repair_001` 的移时网格证人，`mass_obstruction_001` 的端点容量和替换构造进入公开研究补记。`tight_orbit_001` 的 59 素数结果已经推广并发表。`two_free_solver_001` 对应既刊的精确固定速度程序。局部对齐优化、兼容替换和固定 57 人例使用原来的论文、证书和台账。 |
| `phase3_cover_*`、`phase5_odd-covers_*` 与 `phase5_frontier_shorter` | 回读局部度数判据、三进制极小构造与阶梯型单点集。用成稿核对版本与原归属。阶梯基底分类仍引 Korec。 |
| 划分答复、三期审稿、四期与五期九阈值 | 对照了有限切口计数、两个失实根窗口、结论适用的增长尺度和复验边界。四期被截断的证书答复只作来路，核验取成稿证明和可执行证书。早期连续四步归纳、Hankel 符号及递推障碍沿原证据所在条目追踪。 |
| `phase3_vizing_realization_001`、`phase3_ryser_pencils_001` 及七边形答复 | 现行图论审计给出精确的克隆计数、Ryser 二阶混合矩，及指定色类与普通色数各自的结论。七边形无条件绕行界以完成的 `phase5_graph_0001` 和技术稿为准。 |
| `phase5_runners_*`、`phase5_eulerian_*`、`phase5_overlap_benchmark` | 50 人核心有两份完整证明，Eulerian 的过渡环域有完整原稿及另一份复核，单活动边的严格细分来自完成的基准答复。Eulerian 截断稿的全阶结论以最终技术稿的三段证明及有限检查各自为准。 |
| `phase5_schubert_*`、`phase5_pole-law_*`、WT 专项审稿 | 区分两行装饰、任意形状与截断前缀，及指定轮廓、联合松弛与真自相关限制。正前缀和 Laurent 平方转移的截断表述依现存证明采用对应范围。 |
| Lean 草稿与正文中附带的程序 | 源代码片段随原件保留。只有能连接到实际编译终点及公理回执的条目登记形式化。有限复算依有实际运行回执的输入范围登记。 |

[跑者方法与复现](runner-methods.md) · [旧版证明与归属](prior-editions-audit.md) · [阈值划分](threshold-audit.md) · [图论](graph-audit.md) · [Ryser](ryser-audit.md)

[七边形模](unit-distance-technical-report.md) · [50 人核心](runner-core-F1.md) · [Eulerian](eulerian/eulerian-audit.md) · [最小重叠](overlap-independent-review.md) · [Schubert](schubert-gap-audit.md) · [Wiener–Turán](wt-archive-audit.md)

可见正文被截断的回执是 `phase4_nine_certificate_01`、`phase5_eulerian_fdfee69d450b9e`、`phase5_pole-law_63a8c63715f720`、`phase5_schubert_deb2154eca1752`。`phase4_interlacing_01` 只有截断状态及空摘存。失败的四项为 `phase5_frontier_0001`、`phase5_graph_162666596d8a87`、`phase5_overlap_0001`、`phase5_wt_0001`，均无可见正文。第五期还保留未执行队列，数学证据取实际答复与其后的证明材料。

私有冻结中的 `model-responses/responses.jsonl` 记录回复状态、可见正文摘要和摘存身份。机械提取的 `response-statements.jsonl` 给出原答复行号，供下次审计定位。完整性状态来自提供方，定理结论和证明状态以数学台账为准。复查命令随索引保留。 [研究索引](../../index/README.md)
