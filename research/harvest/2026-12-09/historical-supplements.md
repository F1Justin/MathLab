# 早期研究结果补记

## 最小重叠与旧数值见证

9408 格的有理函数给出上界 \(0.38085601258718311138\ldots\)。Leon 提供初始形状及几乎全部数值性能。原程序逐一比较全部有符号整数格点，使用两个独立整数卷积，格点之间用线性插值。12 月 9 日核对的公开台账含更强见证，例如 \(0.3808556290331312\)。此项作为早期精确证书保存。[原始 MathLab 证明与数据](../../phase-three/overlap.md) · [公开上界台账](https://teorth.github.io/optimizationproblems/constants/1b.html)

## 集合划分与有限搜索

阈值九第 18682 行的有向复数 Fourier 证书，是上半平面对数导数判据的独立正例。全行分类锁定的首败在 18420。原阈值八浮点搜索后来由解析及精确分类覆盖。三组宽三偏序的线性扩张计数核实的是所在样本的平衡值，留作搜索方法和负结果记录。[原始报告](../../phase-three/counterexamples.md) · [全行分类](https://doi.org/10.5281/zenodo.24780977)

## 标签递推与根点判据

最早找到的移位 Hankel 推导完成于 11 月 26 日 22:39（台北），位于本地原答复 package1/api_runs/community_root_margins_001/answer.md。阈值四的四个余类各需三个最高项符号。原有理差分程序本轮重放，十二列通过。这里验证的是全阶符号归纳的有限初值。正定性推出至少两个严格正根点残数。对照例说明即使所有标量矩严格为正且满足似然比夹逼，也可能有负移位 Hankel 行列式。原证明和部分残数的位置比较已进入普通划分论文。[独立有理校验](../../../certificates/partitions/rootwise-margins/shifted-hankel-derivation.md) · [正式源码](../../../papers/partitions/partitions.tex)

第五期原答复 phase5_partitions_0001/answer.md 的固定截止结论可浓缩为三条。固定若干行偏移及乘子的多项式次数，充分大秩后所有 \(\{t^hP_{n+u,j}\}\) 线性独立。最高项随秩的有理多项式使无限次线性依赖归约为符号关系，令 \(t=1\) 后 Bell 数的尺度 \((n/\log n)^u\) 让某项严格支配。把有界阶 Euler 微分展开到最低行位移，可见更新至少需要连续 \(j\) 条旧行。在逐标签覆盖模型，负标记的竖直截面于 \(n=j(j-1)\) 有非实根，证明用两种覆盖轮廓的首项和显式 Rouché 误差。采样 Newton 判据只用指定锚点。后续采样 Turán 稿证明了若干实际锚点范围。[原始研究归档对照](../../phase-six/partitions/elementary.md) · [正式 Turán 源码](../../../papers/partitions/eligible-triple-turan.tex)

## 跑者的局部规则

11 月 26 日的本地原答复 public_rule_001/answer.md 已写出最左未覆盖点递归和速度类压缩。每次只选择速度 \(v\)，行中心 \(r\) 与左端 \(f\) 决定 \(a=-vr\bmod1,\ h=-1-vf\)。同一 \(\gcd(v,M)\) 类只需保留预算数目的最小可用速度，因为换速保留旧关联并加长所有服务区间。兼容替换论文将方法用于局部截止 12 的有限排除。这个局部模型与 50 人核心的全圆覆盖决策各有假设。[兼容替换源码](../../../papers/runners/compatible-replacements.tex) · [归档 DOI](https://doi.org/10.5281/zenodo.24990686)

## 四次幂端点的局部与整体

固定 \(a=1,J=12\) 的端点切片，两条平方方程模各奇素数有非奇异根，在 \(s=39\) 附近有二进根。CRT 可同时通过任意有限素数的检查，并满足充分大正 \(s\) 上的实数条件。另一方面 \(s\ge395\) 时指定整数夹在相邻平方之间。测试小奇数只留 \(s=1,q=0\)，但 \(v^2=20\)。故此切片无正整数碰撞。四次幂论文使用端点曲线推出全序列定量的间隔界，固定切片的障碍留在旧证明。原始工作区文件为 research/package2-followup/quartic/endpoint.md，§6。[四次幂正式稿](../../../papers/editions/quartic-intervals/quartic-intervals.tex)

## 反射七边形模

原笔记的四条障碍处理分别选特征的颜色类、小特征商、整数环的 49 个平移，以及六染色纤维内仿射五标号。它们与方向分类和商图提升分别登记。原始代码和独立计算记录保留，普通平面问题及模上的普通五染色仍开放。[原始排除定理](../../phase-three/heptagon_quotients.md) · [本轮结构报告](unit-distance-technical-report.md)

## 冷 Git bundle

冷 bundle 中 12 个提交位于本次调查启动时的主仓库 refs 以外。早期偶窗稿的有限基数 13689 比较及固定轮廓基数下界，已进入后来正式偶窗稿。早期阈值五、八的严格符号与普通划分的旧分类，已在新作品族相应证明中承接。[偶窗最终源](../../../papers/editions/even-windows/single-even-window.tex) · [普通划分作品族](https://doi.org/10.5281/zenodo.24780977)

Delannoy 和圆柱辅助定理的原文件见提交 6ad3da1f，有两个 Delannoy 分支式及两个有限到无限的圆柱传递。划分的收弧损失和符号饱和判据见 457a9423，有三个独立 Lean 声明。已从 Git 对象逐字节恢复三个文件，存于本地冷归档 recovered-lean，并登记源文件 SHA-256。原提交记录历史检查。本轮持有恢复源码与历史证据。
