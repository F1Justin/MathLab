# 集合划分零点

[154 页合订稿](../../../papers/editions/partition-zeros/partition-zeros.pdf) · [LaTeX 源码](../../../papers/editions/partition-zeros/partition-zeros-source.zip) · [独立复算包](../../../papers/editions/partition-zeros/partition-zeros-reproduction.zip) · [解压复算回执](../../../papers/editions/partition-zeros/edition-replay.log)

[发行版及补充材料](https://doi.org/10.5281/zenodo.25117011) 含第 36、37 章。原合订基线取 [8389abe](https://github.com/F1Justin/MathLab/tree/8389abe06193a27e456a22e2f4b627a8374bb425)，逐定理登记见[总索引](../../index/RESULTS.md)。

**[单位 Gamma 形状的全阶定理](ordered/unit-theorem.md)**　对每个 \(0<\kappa\le1,\ j\ge2,\ n\ge0\)，第 \(n\) 行恰有 \(\lfloor n/j\rfloor\) 个简单负实根。任意连续 \(j+1\) 行两两严格交错，后行的同秩根更靠右。这是对所有起点都能保证的最大窗口。固定阈值、固定顺位的根在归一化坐标中一致趋向同一个边缘。

**[有序点两侧的统一邻域](ordered/above-unit.md)**　存在绝对常数 \(\eta>0\)，使上述全行全行距结论在 \(0<\kappa\le1+\eta\) 仍成立。允许指数与尺度在 \((1,1)\) 附近独立变化。对每个固定 \(A\ge1\)，矩形 \(.99\le a\le A,\ 0\le\lambda\le1.01\) 上有与阈值无关的统一最终行号。\(\eta\) 与行号上界均未数值化。[大标记证明](ordered/above-large.md) · [有理界](ordered/check_above.py) · [回执](verification/above.log)

\(\kappa=1\) 给出按大块数计数的有序集合划分猜想。另有[直接证明](ordered/all-orders.md)，其中阈值 2–4 引用先行文献，5–16 用[整数证书](ordered/ordered-cones.md)，15–59 用[有限乘子](ordered/ordered-medium.md)，60 起用[区段求和](ordered/ordered-sixty.md)。下表的 Gamma 证明可从圆铺法极限独立启动。

| 阈值 | 全行证明 | 精确核验 |
| --- | --- | --- |
| 2 | [两种行距](ordered/two.md) | [回执](verification/two.log) |
| 3 | [相邻行](ordered/three.md) · [全行距](ordered/three-window.md) | [前缀](verification/three-window.log) · [常数](verification/three-bounds.log) |
| 4–12 | [旧行根处的变系数递推](ordered/gamma-cones.md) | [整数证书](ordered/gamma) · [前缀](verification/gamma-start.log) · [回放](verification/gamma-cones.log) |
| 11–199 | [形状区间上的乘子](ordered/gamma-bridge.md) | [逐阈值回执](verification/gamma-bridge.log) |
| 200 起 | [统一乘子](ordered/gamma-medium.md) | [有理界](verification/gamma-medium.log) |

| 其他结果 | 证据 |
| --- | --- |
| 独立尺度 \(0\le\lambda\le1\)、任意指数 \(a>0\) 的所有行有精确公共正值区间。首个正实奇点合并处给出负实根模的下确界。 | [端点定理](ordered/gamma-fold.md) · [有理界](ordered/check_gamma_fold.py) · [回执](verification/gamma-fold.log) |
| 记 \(N=n/j\)。固定阶导数的第 \(k=o(N)\) 个近端根、同排间距和跨行位移有一致渐近式。位置和跨行位移可展至任意阶，覆盖独立的有界非负形状和单位尺度，全阈值无相对增长限制。 | [展开](ordered/unit-edge.md) · [全阈值一致性](ordered/unit-edge-uniform.md) |
| 同一参数域的 \(j\ge4\) 只需证明同秩根逐行右移。最远行距交错和下一行的简单负根提前成立。 | [递推](ordered/gamma-window.md) · [有理界](ordered/check_gamma_window.py) · [回执](verification/gamma-window.log) |
| 普通划分 \(j\sim b W(n)^{3/2}\) 的整行零点有显式对数半径与方向联合分布。实根比例由负轴最小项决定。并列处，同一极限参数可以实现两个权重间的任意比例。 | [相图与证明](ordinary/bulk.md) · [精确下包络](ordinary/check_bulk.py) · [回执](verification/bulk.log) |
| 对任何固定 \(B>0\) 与充分大 \(j\)，在 \(N(1+W(N))+N^2/(1+\kappa)\le B^2j^2\) 下，全体正形状直到普通极限都有完整严格窗口。同秩与交叉秩的对数间隙分别至少 \(c_Be/j\) 和 \(c_B((j-e)/j+1/i)\)。覆盖有界次数的所有形状。 | [统一定理](ordered/variance-window.md) · [局部方差退化](ordered/variance-tail.md) · [有界形状](ordered/variance-compact.md) · [复算](ordered/check_variance_window.py) · [回执](verification/variance-window.log) |
| 固定 \(j\) 时，每个正形状的实际非实根比例都收敛。极限是有限个角度差之和的补数，随形状连续，零比例集合在整个正轴上只有有限多个连通分支。 | [比例公式](ordered/gamma-physical.md) · [分支独立性](ordered/gamma-branch-rigidity.md) · [代数核验](ordered/check_gamma_physical.py) · [回执](verification/gamma-physical.log) |
| 指数余项在上半平面的零点，虚部相邻间距严格大于 \(2\pi\)。每个阈值至多有 \(\lfloor(j-2)/4\rfloor\) 个形状可能出现固定奇点，且只能出现在超越形状。 | [严格间距与固定奇点](ordered/gamma-fixed-exceptions.md) |
| 大块指数级数的非零上根在各阶都有严格递增的辐角和偏移。由此得到每个整数阶超几何 \(\zeta\) 函数在显式左半平面内的单实零点、间距与首项位移。 | [Kummer 零点](ordered/gamma-kummer.md) · [级数倒数的 Mellin 变换](ordered/gamma-zeta.md) |
| 重根按完整重数计入后，其占比在正参数紧集上一致趋零，范围覆盖整个复平面。 | [复平面重根](ordered/gamma-multiple.md) |
| 固定 \(j\ge6\)，非实根比例在大形状端严格递减，每个充分靠后的相位半周期有两处二阶导数跳跃。换到倒数坐标后，一阶导数的连续模主阶是 \(\delta\log^3(1/\delta)\)。 | [曲率跳跃](ordered/gamma-nonanalytic.md) · [精确连续模](ordered/gamma-tail-modulus.md) · [有理核验](ordered/check_gamma_contacts.py) · [回执](verification/gamma-contacts.log) |
| 各固定阈值的零比例集合可由负实标记下的角度覆盖判定。除有限个形状外，零比例都给出从某行起的全行距严格交错。正形状紧区间只要避开这些例外，全行性质就化为有限前缀。 | [实根区域](ordered/gamma-zero-locus.md) · [相切形状有限性](ordered/gamma-tangencies.md) |
| 对任意固定 \(C>0\)、充分大的 \(j\) 及 \(0<\log(1+\kappa)\le C\sqrt j\)，Gamma 最终全窗口严格交错，当且仅当分母在正实双根处没有模长更小的奇点。若另有等模对，独立指数的严格交错分界恰为 1。 | [有限阈值判据](ordered/gamma-log-window.md) · [临界端点](ordered/gamma-endpoint-contact.md) · [精确核验](ordered/check_gamma_log_window.py) · [回执](verification/gamma-log-window.log) |
| 固定 \(C>\pi\)，到 \(\log(1+\kappa)=C\sqrt j\) 为止，Gamma 最终严格交错区域有 \((1/\pi-1/C)\sqrt j+O_C(1)\) 个连通分支。首个非实区间的起点在 \(\pi\sqrt j+O(1)\)，并有七或八个连续阈值组成的例外组。 | [分支与首区间](ordered/gamma-log-bands.md) · [有限阈值的平方根律](ordered/gamma-log-fraction.md) · [有理核验](ordered/check_gamma_layers.py) · [回执](verification/gamma-layers.log) |
| Gamma 的鞍点标准差与阈值之比有界、次数趋于无穷时，局部方差未退化的根秩有全行距严格交错和统一位移。最远行距上还得到严格间隙的首项。 | [行差证明](ordered/variance-drift.md) · [恒等式](ordered/check_variance.py) · [回执](verification/variance.log) |
| \(\rho=\log(1+\kappa)\sim c\sqrt j\) 时，全相位实际非实根比例有有限和公式，实轴限制的支撑至多分两段。跨过边界，非实比例按平方根增长。 | [定理](ordered/phase-mass.md) · [区间复算](ordered/check_phase_mass.py) · [回执](verification/phase-mass.log) |
| \(\sqrt j=o(\rho),\ \rho=o(j)\)时，实根比例仅在奇分母有理相位附近保留。完整复零点分布分解为射线和面积两部分。两项相图均先取行极限。 | [定理与证明](ordered/fast-shape.md) |
| 普通划分只要已知前缀上的严格相邻交错，就可推出全行距及下一行的最远行距。增加单例权保持此前缀的严格交错。 | [代数归纳](ordinary/ordinary-new.md) · [起步复算](ordinary/check_singleton.py) · [回执](verification/singleton.log) |
| 在普通划分的旧根处分解所需符号。任意有限回溯仍可容纳两类违反该符号的辅助前史。真实递推在阈值 3 的首次相邻交错失败若存在，必牵涉最右根以外的根。 | [分解与构造](ordinary/ordinary-signed.md) · [最右根](ordinary/ordinary-signed-right.md) · [整数核验](ordinary/ordinary-signed-start.py) · [回执](verification/ordinary-signed-start.log) |
| RealRooted #1773 提出的导数修正夹逼在所有 \(j\ge3\) 中首次失效恰为 \(j=4,n=64\)。\(t=-1/14\) 给出负 Wronskian，唯一违反的是最右根。原来第 64、65 行仍严格交错。 | [证明](ordinary/corrected-first.md) · [整数链](ordinary/check_corrected.py) · [独立隔离](ordinary/check_corrected_witness.py) · [首败回执](verification/corrected.log) · [区间](verification/corrected-witness.log) |
| 普通权 \(j=3\) 的最小前向余量从上方趋于 \(1/2\)，每个固定 \(j\ge4\) 从下方趋于 \(1/(j-1)\)，故导数修正的左侧比较在每个充分大的行号上失败。固定正短块权下最右根最终唯一取得最小值，前端各固定秩的余量有显式修正及失号行距。 | [二阶项](ordinary/ordinary-margin-second.md) · [Airy 端点](ordinary/ordinary-margin-airy.md) · [有理核验](ordinary/check_margin_terms.py) · [回执](verification/margin-terms.log) |
| 固定 \(p=j-1\ge3\)，普通权违反导数修正的根有渐近 \(C_p n^{1-2/p}\) 个。给出常数、变权下的层次及从固定秩到发散秩的过渡。 | [根数与权重](ordinary/ordinary-margin-count.md) · [系数核验](ordinary/check_margin_count.py) · [回执](verification/margin-count.log) |
| 在普通划分可能首次失效的根中，有一组正标记不等式同时限制全部根的位置与个数。只假定上一行交错，即可用正轴系数比求每根的单例权速度。 | [正标记不等式与极限](ordinary/ordinary-invariant-next.md) · [有理核验](ordinary/check_ordinary_speed.py) · [回执](verification/speed.log) |
| 固定 \(j\ge3\) 及正短块权，最小前向余量趋于 \(1/(j-1)\)，最靠近零的根渐近取等。单个大半径根处的行距符号可延伸到正鞍半径的任意固定真分数，常数 1 锐。 | [全秩余量与行距](ordinary/ordinary-root-margin.md) · [回执](verification/speed.log) |
| 若 \(j^2\ge8N(1+\log(2N))\)，普通划分从第 0 行到第 \(N\) 行在所有允许行距上严格交错，对任意单例权 \(c\ge1\) 成立。 | [系数比证明](ordinary/ratio-window.md) · [常数核验](ordinary/check_ratio_window.py) · [回执](verification/ratio-window.log) |
| 存在绝对常数 \(A,N_0\)，当 \(N\ge N_0,\ A(\log N)^{3/2}\le j\le N\)，普通划分对每个 \(c\ge1\) 均有全前缀、全行距严格交错。\(c=1\) 时另给平方根尺度以上的全秩对数位移及内侧秩的一致速度。 | [平方根过渡](ordinary/ordinary-transition-outer.md) · [内侧秩](ordinary/ordinary-transition-inner.md) · [恒等式](ordinary/check_transition.py) · [回执](verification/transition.log) |
| 令 \(r=W(N)\)。上行界 \(j\ge r^{3/2}/2-(3/8)\sqrt r\log r+H\sqrt r\) 的最优第三项常数同样控制整个前缀、全部允许行距和每个单例权 \(c\ge1\)。另有依赖相位的更精细判据，以及首次交错失效和首次出现非实根的行号渐近比。 | [严格窗口](ordinary/ordinary-critical-window.md) · [首次失效](ordinary/ordinary-first-window.md) · [复算](ordinary/check_critical_window.py) · [回执](verification/critical-window.log) |
| 令 \(z=(2j)^{1/3}\)，\(p\) 为小于 \(z\) 的最大奇数，\(d=\sqrt{3z(z-p)}\)。自然密度一的整数阈值上，首次交错失效和首次非实行号都渐近于 \(r_*e^{r_*}\)，其中 \(r_*=z^3/p-d+3/2+\log(z/d)\)。给出任意固定误差容限下例外数的渐近常数。 | [双侧相位](ordinary/ordinary-moving-half.md) · [首次失效分布](ordinary/ordinary-typical.md) · [复算](ordinary/check_moving_half.py) · [回执](verification/moving-half.log) |
| 正短块权下，固定秩在 Airy 主项恰好相消时，有限多项式的首项决定余量偏差的符号与阶。最后一阶只能为负。 | [平局判据](ordinary/ordinary-margin-resonant.md) · [有理核验](ordinary/check_margin_resonance.py) · [回执](verification/margin-resonance.log) |
| 奇数立方附近，首败位置有两种可能。判别带在归一化参数上收窄到 \(O(z^{-2})\)。至 \(J\) 为止，两个首败行号之比超过 \(1+\epsilon\) 的阈值至多 \(O_\epsilon(J^{1/6})\) 个。典型公式的例外数有含整数取整的第三项。 | [换支定理](ordinary/ordinary-tangent.md) · [端点取整](ordinary/ordinary-count-rounding.md) · [精确核验](ordinary/check_tangent.py) · [回执](verification/tangent.log) |
| 令 \(A_j=2j\exp((2j)^{2/3})\)。普通划分的两个首次失效行号除以 \(A_j\) 的下极限均为 \((2/3)\exp(1/3-2\pi^2/9)\)。逼近下极限恰需 \(j=p^3/2+(2-\pi^2/3)p+o(p)\)，其中 \(p\) 为奇数。 | [奇立方与计数](ordinary/ordinary-resonance.md) · [复算](ordinary/check_resonance.py) · [回执](verification/resonance.log) |
| 对数凹分布的双频傅里叶模比有精确最优上界。由此纯解析证明所有 \(j\ge2\) 的指数尾的圆周实部唯一最小点。 | [极值与角向定理](ordinary/ordinary-fourier.md) |
| 固定 \(j\ge3\) 时，单例权无上界也有统一的最终全行距交错。其余块权为 1、单例权 \(c\ge1\) 时，\(4\le j\le8\) 对全部 \(c\) 成立，\(j\ge9\) 的全行全行距成功集为 \((c_j,\infty)\)，其中 \(c_j>1\) 是代数数。 | [阈值 3](ordinary/ordinary-three.md) · [阈值 4 起](ordinary/ordinary-contact.md) · [临界点判据](ordinary/ordinary-new.md#an-exact-ray-criterion) |
| 普通划分的第一弧最大点在每个圆周、每个正倾斜量下独占上半圆最大值，当且仅当 \(2\le j\le8\)。每个 \(j\ge9\) 都有显式失效弧和至少两次并列。 | [证明](ordinary/circle-split.md) · [有理界](ordinary/check_circle_split.py) · [回执](verification/circle.log) |
| 大块终点的多元细化恰在 \(n<2j\) 时实稳定。有序点上，间距 \(j\) 的每对可行终点都严格正相关。内部极限的该相关性有唯一形状分界。 | [证明](ordered/endpoint-correlation.md) · [独立复算](ordered/check_endpoint_correlation.py) · [回执](verification/endpoint.log) |

有序点的阈值 2–4 引用下表先行成果。阈值 5–16 的[整数证书](ordered/cones)刻画所有可能导致归纳失败的历史，可用[标准库程序](ordered/cones/verify_cone.py)独立[回放](verification/cones.log)。阈值 15–59 的[乘子](ordered/check_medium.py)和 60 起的[统一估计](ordered/check_sixty.py)只需有理数计算，分别附[乘子回执](verification/medium.log)和[大阈值回执](verification/sixty.log)。

[早期大阈值证明](ordered/large-cutoffs.md)、[固定阈值证明](ordered/fixed-shapes.md)和[有限约化](ordered/finite-reduction.md)还处理独立尺度。第一版实递推给出[有序界](ordered/ordered-direct.md)与[单位区间界](ordered/gamma-direct.md)，随后改进到[阈值一万](ordered/gamma-ten-thousand.md)。上表列出现在的全行结论。

[Lean 前缀证书](lean/README.md)已证明带符号 Graeffe 链的实分裂回推与严格系数判据，并从原始递推核过阈值九的第 0–100 行。逐系数向外取整、任意长度的平方链和终端严格比较已接入内核。首败最小性还需第 101–18419 行的内核证书。[舍入定理](lean/Rounded-notes.md) · [内核证明](lean/Range.lean) · [回执](verification/range.log)

## 起点与边界

记 \(X_j(z)=\sum_{1\le m<j}z^m/m!\)，\(Y_j=e^z-1-X_j\)，
\[
 R_{n,j}^{(\kappa)}(t)=n![z^n](1-(X_j+tY_j)/\kappa)^{-\kappa}.
\]
每个有 \(b\) 块的无序划分权重为 \((\kappa)_b/\kappa^b\)。\(\kappa=1\) 排序所有块，\(\kappa=\infty\) 取指数极限。下表按量词区分基线中的论文、后续证明和证书。

| 范围 | 已有结论和证据 |
| --- | --- |
| 普通固定阈值 | 全行实根的阈值恰为 1–8。4–8 的简单负根与全行距 \(1,\ldots,j\) 严格交错已有分段分析和计算证书。\(j=1\) 的 Touchard 行在正行号有零根。还要区分原题统一乘上的 \(t\)。[分类稿 v5](../../../papers/editions/large-blocks/large-blocks.tex) · [公开版](https://hexagonmath.org/2611.01129v4) · [前人工作](https://www.symmetricfunctions.com/realRootedSetPartitions.htm) |
| 阈值 9 | 首败 18420，2044 个简单负根和一对非实根。前缀经带符号 Graeffe 变换和严格系数不等式核验，原行另用符号和圆盘计数。[纯 Lean 终点](../../phase-ten/lean/Row18420PureKernel.lean)在 \(-60293/125000\) 证不分裂。[形式范围](../../phase-ten/verification/row18420-review.md) · [独立整数复算](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-7286964751) · [形式化发布](https://github.com/F1Justin/MathLab/releases/tag/row18420-kernel-v1.0.0) |
| 根符号归纳 | 阈值 4 在 \(p=7,8,9\) 三个真实采样族分别有系数 \(10,35/8,14/5\) 的严格 Turán 传递。正比例标签数结论有充分大行号和密度条件。[原稿](../../../papers/partitions/eligible-triple-turan.tex) · [归纳障碍](../../phase-six/partitions/elementary.md) · [上游问题](https://github.com/PerAlexandersson/RealRooted/issues/1773) |
| 普通增长阈值 | \(r=W(n),\,j/r^{3/2}\to b>0,\,\|j/r\|_{\mathbb R/\mathbb Z}\to\beta\)。\(b^2>\beta(1-\beta)\) 时最终全实，反向严格不等式给非实根。最大失败阈值减 \(\tfrac12r^{3/2}-\tfrac38\sqrt r\log r\) 后除以 \(\sqrt r\) 的上极限是 \(\pi^2/6-1/4+(3/4)\log(3/2)\)。[主阶稿](https://hexagonmath.org/2612.00873v1) · [两侧判据](../row-cones-and-runner-thresholds/threshold/strict-real-region.md) · [边界细化](../row-cones-and-runner-thresholds/threshold/first-half-boundary-constant.md) · [三阶上包络](../row-cones-and-runner-thresholds/threshold/upper-envelope-next-constant.md) |
| 有序点 | [Schubr](../../phase-nine/ordered/schubr-audit.md) 给 \(j=2,3,4\) 的全行全行距和固定阈值、比例阈值的最终交错。[ProgramComputer](https://github.com/ProgramComputer/open-math-research/tree/main/topics/ordered-large-blocks) 另报全阈值统一最终相邻交错及旧行 \(n<5j\) 的结论。[Zuo](https://github.com/AlexZander-666/ordered-partition-large-blocks) 有低次及有界比例结果，另给出[阈值二](https://github.com/AlexZander-666/ordered-partition-threshold-two)、[三](https://github.com/AlexZander-666/ordered-partition-threshold-three)、[四](https://github.com/AlexZander-666/ordered-partition-threshold-four)的全行全窗口证明。MathLab [次数至 13](../first-edge-separation/ordered/full-next-strips.md) 覆盖所有阈值和包含 1 的某个共同开区间，仅断言单行。 |
| Gamma 全行与整行 | 各固定 \(j\) 有随 \(j\) 而定的 \((0,\kappa_j]\) 全行全行距区间。次数至 3 已覆盖全阈值、全单位形状。比例阈值最终整行覆盖全部形状及普通端点。[Gamma 稿](https://hexagonmath.org/2612.00306v1) · [三次带](../../phase-ten/ordered/cubic-all-cutoffs.md) · [小形状](../../phase-ten/ordered/small-shape-all-fixed-cutoffs.md) · [增长次数](../linear-rank-interlacing/ordered/earlier-root-separators.md) · [有界方差](../gamma-phase-diagram/ordered/bounded-variance-gamma.md) |
| 连续相图 | 阈值 9 的第 18421 行等有断开的实根集，局部碰撞可发生在整行已非实的参数内。固定 \(j\ge6\) 的充分大行有断开的实根集。先 \(n\to\infty\)，再 \(\rho=\log(1+\kappa)\sim c\sqrt j\) 且相位收敛时，极限测度有 Lambert 分支判据，反相有显式非实质量。[碰撞与证书](../../phase-nine/ordered/gamma-collisions.md) · [固定形状测度](../../phase-ten/ordered/fixed-cutoff-zero-measure.md) · [大形状比例](../../phase-ten/ordered/finite-shape-nonreal-expansion.md) · [相图](../gamma-phase-diagram/ordered/log-shape-phase-diagram.md) |

[既有来源审计](../../phase-ten/verification/closeout-ordered-elementary.md)与[归档追索](../../harvest/2026-12-09/late-partition-archive-audit.md)保留历史版本。新工作沿用同一登记体系。外部论文的结论按作者记录列出。这里没有重放整套既有大规模计算。

## 复算

在本目录使用 Python 3.9 或更高版本并启用断言，运行各项链接的程序。单位形状的整数结式和相图区间算术使用 python-flint 0.9.0，反向递推的整数证书用标准库回放，重新搜索乘子需 highspy 1.16.1 与 NumPy 2.2.4。其余脚本只需标准库。MathLab 的研究任务通过 [Kanako 入口](../../phase-nine/run_on_kanako.py) 串行执行。每份回执给出主机、资源限制和退出状态。[独立审查](verification/review.md) · [SHA-256](verification/SHA256SUMS)

尚待解决的部分包括普通划分全行距的统一代数证明、阈值九剩余前缀的 Lean 内核证书、单位区间以外的完整连续形状边界和普通增长阈值临界等式上的全行判据。
