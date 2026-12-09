# 历史改写、冷分支与上游快照

以 MathLab 提交 `b1e77e1a2086c36f56a3a358dece0bd1abf46cc8` 为比对基线。检查本地主仓的 refs、worktree、reflog 及 Git 对象库，恢复两份冷 bundle，并比对工作区留下的三份 Goldbach 浅克隆。合并得到 9,088 个不同的路径、文件模式和对象组合。在 MathLab 本体及两份 bundle 中，有 127 段定理类文本与当前版不同，其中 91 段超出原有机械目录。三份上游快照另有 44,509 段仅见于那些副本的抽取文本，主要是 Lean 声明。来源版本与覆盖清单保存在工作区冷归档 `private/git-history/`。[检索入口](../../index/README.md)

筛查 MathLab 的旧文本时，Schubert 的秩与节点引理沿用单、双列稿及第四节点审计，独立的有限域分类已整理成英文专题。早期划分的阈值九连续窗、三次碰撞及弧段符号各按原证明的有限范围，固定阈值分类沿用正式版。Wiener–Turán 的版本分歧对照指定轮廓宽度、规范偶根及定性对称化三份论文。跑者的旧下界沿用兼容替换最终版，固定 58 人、冻结 57 人和近同步 50 人各有不同数学对象。未闭合的引理和数值预报保留为工作记录。抽取记录包含改写、辅助声明及开放问题，各项数学验收以逐定理台账为准。[Schubert 审计](schubert-gap-audit.md) · [划分审计](threshold-audit.md) · [WT 旧稿审计](wt-archive-audit.md) · [早期结果](historical-supplements.md)

## 早期有限根证书

设 \(P_{n,j}(t)\) 按大小至少 \(j\) 的块数枚举 \([n]\) 的集合划分。2026 年 12 月 9 日在 Kanako 串行重跑两份不同判据的证书，固定 Python 3.13.5、python-flint 0.9.0、单核、2 GiB 和零 swap。[重跑原始输出](kanako-partition-witnesses.log)

| 最早可见证明（台北） | 证书结论与本轮验证 |
| --- | --- |
| 11 月 29 日 00:58:46，`e7de53a62703fa0445d898db7a412bfce76c7c96` | \(P_{800000,17}\) 次数 47,058，有非实共轭对。令 \(T(w)=P_{800000,17}(1+w)\)，取 \(z_0=11.140718e^{0.53069533 i}\)、\(B(z)=\sum_{a\ge17}z^a/a!\)、\(w=(800000-z_0e^{z_0})/(z_0B'(z_0))\)。在 \(\Im w>0\) 处，归一化对数导数的虚部 \(\Im[wT'(w)/(100000T(w))]<-0.00503\)。若全根实，则该虚部严格为正。192 个中心片与 30,394 个外弧区间的 Arb 比较全部重现。[原始证书](https://github.com/F1Justin/MathLab/blob/e7de53a62703fa0445d898db7a412bfce76c7c96/research/priority-frontier/partitions/finite_alias_counterexample.md) |
| 11 月 29 日 01:19:40，`004aef7bf789636802bcac926bb97b0690fcca50` | 次数 2,222 的 \(P_{20000,9}\) 在以 \(-0.51445632717+0.00113548603i\) 为中心、半径 \(10^{-10}\) 的圆盘内恰有一个计重数的零点。以 131,072 项 Fourier 求和和 Cauchy 尾界验证 Rouché 不等式。重跑确认共轭圆内各有一个简单根。[原始证书](https://github.com/F1Justin/MathLab/blob/004aef7bf789636802bcac926bb97b0690fcca50/research/priority-frontier/partitions/finite_20000_root.md) |

两份证明收在 11 月 29 日的早期工作稿。正式固定阈值论文进一步给出 \(j=9\) 的最早失败行 18,420 和完整根数。保留两项有限证书供复现和优先权定位，出版引用沿用该体系。[工作稿](../../../papers/partitions/nonreal-big-blocks.tex) · [正式固定阈值 v4](https://hexagonmath.org/2611.01129v4) · [原公开问题](https://mathoverflow.net/questions/462360/set-partitions-with-big-blocks-real-rooted-polynomials)

Gamma 截止六的旧稿 `147900d87aa95879d253a3e1337dff97a76e4d26` 把全半径角比较归约为在 \(1/2\le b\le1\) 上验证一个固定的 24 次有理多项式的正性。`de2d33227cfddfde652c76516f4763d3d902df03` 已补带定向舍入的验证。此次用另一份有理 Bernstein 检查器复算，整个区间的 Bernstein 系数最小值为 \(2245115009460408559/21760956850913280000>1/512\)，无需二分。这项辅助结论进入现有 Gamma 证明链。[原归约](../../phase-ten/ordered/cutoff-six-strip-reduction.md) · [精确检查器](../../phase-ten/ordered/check_cutoff_six_strip.py) · [Gamma 论文](https://doi.org/10.5281/zenodo.24780945)

WT 的 `eb9060d1789b3971308350b7feae35c765a4c946` 原笔记固定 \(N>2\)。当 \(\eta^N\le\tau\le\eta\log(1/\eta)\) 时，构造能量 \(4/3\)、质量一、自相关非负的有限偶窗，其自相关两范数误差 \(\varepsilon\asymp\eta\)，外矩 \(T\asymp\tau\)，最小完整表成本 \(D(V)\asymp\eta^2+\tau\)。半径 \(O_N(\log(1/\eta))\) 的表可实现上界。证明按振幅补偿覆盖误差，按支撑长度控制外矩。规范偶根论文及证明附录的 `prescribed-tail-cost`、`prescribed-tail-radius` 给出精确同时规定 \(\varepsilon,T\) 的结果，沿用该版本引用。[原笔记](../../phase-ten/wt/prescribed-tail-cost.md) · [规范偶根论文](../../../papers/wt-derandomization/canonical-ramp.tex)

## 有限域与单位距离图

11 月 29 日 15:52:18 的 `ae9600d4c4561d48f82a68c08b76dfa32decdc79` 已证明三次五染及任意依独立线性型分离的五染都可线性化。随后 16:04:55 的 `b1bcacae3d3f2c0a4daa7732a0a57124903de541` 完成全部有限域分类。正文从无零二次差分提取秩一切片，将三次式分解为独立单变元项。其余有限域的反例用二元图上的 Frobenius 或 \(x^3\)，并证明其最低可能次数。英文报告复核了这些推导及特征二、三的情形。小域验证覆盖 \(\mathbb F_5\) 的全部 3,125 个函数，其余检查范围见复现包。[英文短稿及原始证明](../../../papers/editions/cubic-cayley/) · [Zenodo](https://doi.org/10.5281/zenodo.24993144) · [有限域方向集](https://doi.org/10.1016/j.jcta.2003.09.006) · [阿贝尔 Cayley 图染色](https://doi.org/10.1016/j.laa.2023.07.016)

| 原始提交（台北） | 恢复的命题与核验范围 |
| --- | --- |
| `ae9600d4c4561d48f82a68c08b76dfa32decdc79`，11 月 29 日 15:52:18 | \(\mathbb F_5^d\) 中有零点的二次式，在给定坐标中有某个支撑至多三、Lee 重量至多四的零点。权四由 \((x-2)^2+2(y-2)^2\) 达到。由二维非退化二次型和秩一 Schur 补证明。用于将七边形模的三次染色障碍限制到有限顶点。 |
| 同一提交 | 反射七边形模 \(M\) 的无向步在 \(M/2M\) 化为 63 个非零元。字符谱最小值 \(-13\) 与 63 度，经 Hoffman 界给独立数 \(\le700\)，故任意经该二元商因子化的染色至少用六色。本轮另写枚举器，重得 4,096 个字符的完整谱。 |
| `f3ff0360a53011b13449eba0e79ec41a876afd3e`，11 月 29 日 16:01:16 | 1,059,288 个实际平面点的诱导单位距离图连通，色数恰五，且任何 \(M/5M\) 坐标上的三次函数都无法给该图正确染色。将每个低 Lee 重量中心乘六，再连到父中心的六步桥，保留原来的模五测试边。模六的 604 个类和 2,603 条边给出可用五染，含 \(G_{449}\) 给出下界。原构造还用相同五染扩到包括所有整数环中心和 \(G_{449}\) 平移的指定无限诱导图。 |
| `12465dd46f3af3559483789a28cad6d6efd78a5f`，11 月 29 日 16:06:07 | \(\mathbb F_5^3\) 内若 \(z+h(x,y)\) 在某个 Cayley 图上正确染色且 \(\deg h\le4\)，则 \(z+\ell(x,y)\) 可正确染色。限定类也包含沿某个方向有非零常数差分的四次式。原证按齐次四次部分 18 个轨道逐一检查 1,406,250 个化简剖面，每个均有公共斜率。本轮已用原程序重算全部 1,406,250 个化简剖面。一般四次染色仍开放。 |
| `d819a16aeeb721dec143578e53fcf340401b8755`，11 月 29 日 16:48:05 | 20 轮旋转图 5,755 点和 52,122 边，色数五。25 轮 Galois 与旋转闭包内保留的诱导子图 25,445 点和 304,129 边，色数五。全闭包有 26,083 点和 323,316 边。若它包含色数超过五的子图，该子图必取特定 179,802 条边中的至少 84 条。504 个坏边集各含 560 条边，每条在其中最多出现六次。 |

用 Heule–Przybocki 固定提交的 \(G_{449}\) 坐标，在 Kanako 重跑模六五染、两份有限图颜色证书及坏边集轨道。原来两个可五染有限图、连通百万点图的精确计数与轨道覆盖下界全部重现。原作者的非四染下界与固定坐标作为输入，原笔记记录了独立的全点对范数回放。反射七边形模的普通色数仍在五与六之间。上述有限图结论保留为放大构造的严格核验和障碍，有限域定理独立发行。[有限图重跑](kanako-graph-patches.log) · [代数染色重跑](kanako-algebraic-colouring.log) · [原 \(G_{449}\) 坐标及证书](https://github.com/bprzybocki/G449/tree/125bfda97ed1d336f84694de04dedcfb349c5164) · [Heule–Przybocki](https://arxiv.org/abs/2611.28518) · [模图提升报告](unit-distance-technical-report.md)

## 上游证明与优先权

- **HJSW 两周期。** 对每个奇素数 \(p\) 以及平移 \(t\in\mathbb F_p\)，每个非零 \(x\) 的 \((x+t,x^{-1})\) 有四个 \(2p\times2p\) 内的模提升。任取无三共线子集，点数至多 \(3(p-1)\)。在互反配对上，两满格与一侧四格加另一侧三格都产生对角三共线。配对使用 \(x\leftrightarrow x^{-1}\)，将 \(1,-1\) 配在一起。上游证明由 guo-xiao-yan 合入 #3271，SaladDay 合入 #3592，后者对 \(t=(p-1)/2\) 形式化取得等号。等号构造归 Hall–Jackson–Sudbery–Wild。现有文献另有模弧提升的更广上界，Kamenetsky 的新构造使用更大的支撑族。两项沿上游证明引用。[上界合并](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/3271) · [等号合并](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/3592) · [经典构造](https://arxiv.org/html/2508.07632v2#S2.SS2) · [模弧结果](https://rstation.ai/problems/no_three_in_line/papers/2/v3) · [12 月新预印本](https://arxiv.org/abs/2612.02903)
- **十七正方形的加权击中障碍。** 在边长 \(4661/1000\) 的容器中，有限个有理点取自然数权，若每个可放入的开单位正方形内的点权均至少 \(q>0\)，则总权必超过 \(17q\)。560 个合法开方块的整数权总和为 136,270,632，任一点的覆盖权至多 8,015,919。双重求和给出严格不等式。Lean 检查了 70 个对称轨道生成的证书及 49 个区域。Catcherog 的 #3763 已合入。此项排除了单点权证书，现有复合荷载下界和其他最优性主张各依自己的证书。[上游合并及 Lean](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/3763) · [十七方块实时文献表](https://squaremath.org/cases/17.html)
- **Goldbach 与整数桶。** 上游派生笔记的开头谈四条，最终文件实际列出十四个模块。RH 短区间迭代、\(1+4\) 分解、GRH 轮模下界和四素数等按各自的上游声明引用。三整数桶的有序二、三阶计数由 \(x+y+z=0\) 中的范数 \(S=x^2+xy+y^2\) 和 \(xyz=z^3-Sz\) 决定。取 \(d=y-x\)，可行层条件为 \(d^2+3z^2=4S,\ 0\le d\le3z,\ d+z\equiv0\pmod2,\ d+z\le2m,\ m+z\le B\)。该路线另设无平方因子范数计数和连续误差的证明任务。MathLab 自己提交并获验收的两个 Goldbach 结论见独立回执。[上游派生模块](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/0713b880df3c912d627b94e1815735e191a625c4/research/notes/derived-results-2026-11-29.md) · [整数桶原问题](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/0128594b96adbbe6743836588f918d2cbacc76e5/research/hash-phase-2.md) · [MathLab 自有提交](goldbach-derivatives-audit.md)
