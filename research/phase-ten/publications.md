# 2026 年 12 月 3 日的发行与验收

成果冻结在 [5b9fb09](https://github.com/F1Justin/MathLab/commit/5b9fb09a3f2d9bbf608beb2d251d5e54df17f7d8)，论文与四个版本标签固定在 [2eb35f3](https://github.com/F1Justin/MathLab/commit/2eb35f3859e24f8f89d0f150066dd8766409fc65)。Git 保留第九、十期的 23 个原研究提交。第八期 37 项、第九期 160 项、第十期 602 项，共 799 个研究文件已逐一编录。[成果总表](成果总表.md) · [冻结文件的完整哈希](verification/frozen-source-sha256.txt)

| 论文与附录 | 公开 GitHub 发行 | 公开 Zenodo DOI | Hexagon 投稿编号 |
|---|---|---|---|
| 普通集合划分实根分类，36 页；含采样 Turán 主稿 5 页、证明 64 页 | [large-blocks v5](https://github.com/F1Justin/MathLab/releases/tag/large-blocks-v5.0.0) | [10.5281/zenodo.24780977](https://doi.org/10.5281/zenodo.24780977) | 2611.01129v4，更新既有论文 |
| 一根或两根长列的加权 Schubert 拟阵，14 页 | [schubert-jacobi v2](https://github.com/F1Justin/MathLab/releases/tag/schubert-jacobi-v2.0.0) | [10.5281/zenodo.24780805](https://doi.org/10.5281/zenodo.24780805) | 2612.00305v1 |
| Gamma 加权集合划分，6 页；证明 79 页 | [gamma-large-blocks v1](https://github.com/F1Justin/MathLab/releases/tag/gamma-large-blocks-v1.0.0) | [10.5281/zenodo.24780945](https://doi.org/10.5281/zenodo.24780945) | 2612.00306v1 |
| Sidon 窗口与表问题的规范偶根，含证明共 151 页 | [wt-width v2](https://github.com/F1Justin/MathLab/releases/tag/wt-width-v2.0.0) | [10.5281/zenodo.24780685](https://doi.org/10.5281/zenodo.24780685) | 2612.00307v1 |

四份 Hexagon 主稿的源文件均已上传。平台完成 PDF 编译并将四份稿件列为 **Ready for moderator review**。11:39 UTC 匿名访问时，四个新版本页面均返回 404，普通划分旧 v3 返回 200；阅读全文可使用上表公开 DOI 或 GitHub。[四份受理状态与匿名 HTTP 核对](verification/hexagon-submissions.json)普通划分的旧 Hexagon v3 给出第 18517 行反例；最小性、整行计数和 $j=4,\ldots,8$ 的全阶交错已见较后的 GitHub v4，现随 v4 的 Hexagon 修订提交。WT 此稿沿既有 GitHub 宽度论文展开；此前的确定性对称逼近论文在 Hexagon 和 Zenodo 仍为独立作品。[普通划分既有 v3](https://hexagonmath.org/2611.01129v3) · [普通划分 GitHub v4](https://github.com/F1Justin/MathLab/releases/tag/large-blocks-v4.0.0) · [既有 WT 确定性逼近](https://doi.org/10.5281/zenodo.24644408)

四个 GitHub 论文发行共 25 个附件，匿名发行记录返回的文件长度、SHA-256 与本地冻结包逐项一致；四份主稿 PDF 也分别通过匿名完整下载的 SHA-256 比较。Zenodo 的四个公开条目保存同一组文件。源码、数学复现包、BibTeX 和哈希随稿发布。Gamma 证明附录随后修正四个复现日志的路径与三个等价的排版命令；同一发行页附有固定版本的勘校 PDF。[GitHub 附件明细](verification/github-publications.json) · [Zenodo 核验](verification/zenodo-publications.json) · [Gamma 附录勘校](https://github.com/F1Justin/MathLab/blob/43f9f25822f1a68260e633d7c429134d1f6c2ab4/papers/partitions/gamma-large-blocks-proofs.pdf)

## Lean 与对外交流

第 18420 行的单行反例从无序带标号集合划分的组合定义进入整数递推。Lean 4.35.0 的 357 个块分别为 288 个行块、23 个输入块和 46 个平方块。原始块已有运行回执；最终模块使用其已核验的依赖编译。`#print axioms` 的实际输出如下。[原始构建记录](verification/lean-original-row.json) · [逐块记录](verification/lean-all-blocks.json) · [两条最终声明](https://github.com/F1Justin/MathLab/blob/86f811ff942271f620e01e80e89aeb11104ee037/research/phase-ten/lean/Row18420PureKernel.lean)

~~~text
'MathLab.PhaseTen.Counterexample.row18420_laguerre' depends on axioms: [propext, Classical.choice, Quot.sound]
'MathLab.PhaseTen.Counterexample.row18420_not_splits' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

35,055,190 字节的公开 ZIP 包含 872 个本地 Lean 模块、固定的 Lean/Mathlib 环境说明以及串行重放驱动。匿名完整下载的 SHA-256 为 `f7d59443b8f8d4f7b05eece5ef0d74a8a53e746a108f081cca13677f900b5c55`。解压后逐一核对了 872 个模块输入。本次发行沿用已有内核构建回执，未另外重做整包编译。首败最小性、共轭对数和所有阈值分类由独立的数学论证及证书承担。[Lean 发行包](https://github.com/F1Justin/MathLab/releases/tag/row18420-kernel-v1.0.0) · [审计与范围](verification/row18420-review.md)

RealRooted #1773 已收到一次公开更新，载明精确取值、组合桥、公理及复现入口。上游采用 Lean 4.36.0，已针对其固定提交准备可以直接应用的模块文档补丁；证明迁入上游工具链需独立适配。John Akwei 的原议题收到一次综合跟进，正文与本地归档逐字核对，随附完整 WT 论文及复现发行。[RealRooted 回帖](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-7376174574) · [上游要求与本地补丁](verification/upstream-realrooted.md) · [Akwei 原议题跟进](https://github.com/FromAriel/mathis-sidon-frontier/issues/1#issuecomment-7376806501)

## 验收边界和下轮候选

- Schubert 两个区间多项式程序的整数分母改为乘以向外舍入的标量倒数。原 Kanako 短核验通过 Fourier 掩码 0、1，修正后的掩码 2、3 因启动时可用内存低于 6 GiB 暂缓。结束前查询指定单元 `mathlab-phase-nine.service` 为 inactive，主机可用 5,787,228 KiB。54 个格片的加强结论须有整份回执。全高度单长列与本文已列出的双长列定理有各自独立的已收证据。[两个短样本的原始输出](verification/fourth-fourier-short.log) · [证书与范围](verification/closeout-schubert.md)
- 有序四次条带的 56 行已有精确 Sturm 输出。五次条带的 486 行前缀尚待受限工位，论文采用已核实的四次结论。Gamma 下一轮可研究第 18420 行实根集合的全部分量及整个小形状区间。[四次回执](verification/gamma-small-ordered-quartics.json) · [低次、碰撞与参数区域](verification/closeout-ordered-elementary.md)
- 其余候选为双长列中间高度缺口、完整 WT 的无条件最优指数和按成本计的最优负质量模量、全标签的初等归纳，以及 RealRooted 对整条证明链的 4.36 工具链移植。[Schubert](verification/closeout-schubert.md) · [WT](verification/closeout-wt.md) · [Turán](verification/closeout-ordered-elementary.md)

本次核验与发行未使用新增付费 API。平台编辑审查和外部作者的后续回复另行跟踪。
