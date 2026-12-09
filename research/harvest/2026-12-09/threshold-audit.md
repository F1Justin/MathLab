# 大块集合划分的增长阈值审计

设 \(P_{n,j}(t)=\sum_\pi t^{L_j(\pi)}\)，其中遍历 \([n]\) 的全部无序集合划分，\(L_j(\pi)\) 计数大小至少为 \(j\) 的块。下文 \(r=W(n)\)，即 \(r e^r=n\)。\(j\) 是整数。数学审查由另一个模型上下文从原始证明复推。已有公开工作笔记的日期来自 Git 首次添加记录。本轮新增付费调用为零，有限计算只重跑下文的标准库小规模一致性检验。

## 成果

| 标识 | 精确范围与结论 | 原始材料 | 验收与归属 |
|---|---|---|---|
| PART-GROW-POWER | 对每个固定 \(\alpha>0\)，存在 \(N_\alpha\)，对所有 \(n\ge N_\alpha\) 同时覆盖 \(n^\alpha\le j\le n\)，每行恰有 \(\lfloor n/j\rfloor\) 个简单负根。 | [全幂范围](https://github.com/F1Justin/MathLab/commit/fca8bd1) · [正权 Radau](https://github.com/F1Justin/MathLab/commit/50108cb) · [局部离散鞍点](https://github.com/F1Justin/MathLab/commit/8eb3269) | 审查通过，增长阈值主稿定理 1。阈值统一，起点存在性结论。 |
| PART-GROW-LOG-HIGH | \(j/r\to c>1,\ 2c\notin\mathbb Z\)，每个充分大行至少有常数倍 \(Q=n/r^2\) 个相异简单非实根。在 \(t=1+Qu/B_j(r)\)、\(\lambda=e^{2\pi i c}\) 下，局部线为 \(\Re((\lambda-1)u)=2\pi^2\)，相邻位移 \(2\pi i/[Q(\lambda-1)]+o(Q^{-1})\)。 | [二鞍点证明](https://github.com/F1Justin/MathLab/commit/8d505d2) · [原工作稿](https://github.com/F1Justin/MathLab/commit/2f7675b) | 审查通过，主稿定理 2 第一项。原始模长反例与 [一般非共振模长法](https://github.com/F1Justin/MathLab/commit/aecd92e) 保留为替代证明。 |
| PART-GROW-LOG-LOW | \(j/r\to c\in(0,1),\ 2\exp(1/c-1)\notin\mathbb Z\)，每个充分大行有 \(\Omega_c(n/j^3)\) 个相异简单非实根。若 \(\rho A_j'(\rho)=n\)，未标记块大小在 \(\rho\) 下的均值与方差为 \(m,V\)，则 \(Q=A_j(\rho)V/m^2\)，\(t=Qu/B_j(\rho)\)，把上行中的 \(\lambda\) 换成 \(\exp(2\pi i\exp(1/c-1))\) 后同一位移公式成立。 | [小块主鞍点](https://github.com/F1Justin/MathLab/commit/194a636) | 审查通过，主稿定理 2 第二项。对每个 \(L>0\) 和充分大整数 \(j\) 有失败行 \(n>e^{Lj}\)。 |
| PART-GROW-HALF | 固定半整数 \(c>1,\ j/r\to c,\ \liminf\lvert j-cr-c+(c-1)^{-1}\rvert>0\)，则存在 \(\Omega_c(n/r^2)\) 个相异简单非实根。高侧缩放中局部直线 \(\Re u=-\pi^2\)，间距 \(\pi/Q+o(Q^{-1})\)。 | [二阶分裂](https://github.com/F1Justin/MathLab/commit/5ce08a0) | 审查通过，主稿定理 3。保留对余量的严格条件。 |
| PART-GROW-CRITICAL-LOW | 对每个 \(0<b<1/2\)，存在 \(\alpha_b\in(1/2,1)\)，任意 \(j/r^{3/2}\to b\)、\(j/r\bmod1\to\alpha_b\) 的序列有 \(\Omega_b(n/r^2)\) 个相异简单非实根。可对每个充分大 \(n\) 取 \(j=\lfloor r(\lfloor b\sqrt r\rfloor+\alpha_b)\rfloor\)。在等高弧局部全纯坐标中间距 \(2\pi i/Q+o(Q^{-1})\)。 | [临界变分](https://github.com/F1Justin/MathLab/commit/14c4164) · [简单弧根](https://github.com/F1Justin/MathLab/commit/ee39050) | 审查通过，主稿定理 5。固定 \(b=10^{-4}\) 的显式计数仅保留为较早技术材料。 |
| PART-GROW-LOG-ALL | 存在绝对 \(A,N_0>0\)，对每个 \(n\ge N_0\) 与 \(A(\log n)^{3/2}\le j\le n\)，每个零点为简单负根。 | [原始拼接](https://github.com/F1Justin/MathLab/commit/357e837) | 审查通过，电子证明附录，已被精确上边界覆盖。 |
| PART-GROW-LAMBERT | \(j/(\log n)^{3/2}\to\infty,\ j=o(\sqrt n)\) 时，任意固定 \(C>0\)，按模计数前 \(\lfloor Cn(1+r)/j^2\rfloor\) 根全为简单负根，原坐标及 \(t-1\) 坐标分别成立。保留相同 \(j\)，对 \(1\le l\le j\) 与后行严格交错。 | [Lambert 圆计数](https://github.com/F1Justin/MathLab/commit/7bb010c) · [Airy 位移](https://github.com/F1Justin/MathLab/commit/0c2de97) | 审查通过，电子证明附录。数到绝对秩，限定 \(C\) 固定。 |
| PART-GROW-AIRY | 同上增长条件，初始固定秩及 \(i\le I_n=o(d^{2/11})\) 的每个秩，\(d=D^2A_j(r_0)/j^2,\ DA_j(r_0)=n\)，行差 \(x_{n,i}-x_{n+l,i}=(1+o(1))l/DB_j(r_c)\) 对 \(1\le l\le j\) 一致，\(r_c\) 为精确折叠鞍点半径。 | [Airy 位移](https://github.com/F1Justin/MathLab/commit/0c2de97) | 审查通过，电子证明附录。原笔记单独讨论实根排序。 |
| PART-GROW-CRITICAL-INNER | \(j/r^{3/2}\to b\in[1/2,\infty)\) 且 \(b\) 有限，任意固定 \(C>0\)，绝对秩不超过 \(Cn(1+r)/j^2\) 的根为简单负根并在每个 \(1\le l\le j\) 方向严格交错。 | [临界内区](https://github.com/F1Justin/MathLab/commit/776a0b1) | 审查通过，电子证明附录。端点 \(b=1/2\) 依赖固定标记幅度区间的严格高度差。 |
| PART-GROW-CRITICAL-OUTER | 固定 \(b>1/2\)，\(j\ge b r^{3/2}\) 且 \(kj^2/(n\log n)\to\infty,\ 1\le k<\lfloor n/j\rfloor\)，则在 \(t-1\) 坐标有恰含 \(k\) 根的无根边界圆。\(j\ge r^{3/2}/2\) 的端点也成立。 | [严格常数](https://github.com/F1Justin/MathLab/commit/1d3fadb) · [端点](https://github.com/F1Justin/MathLab/commit/523a31f) | 审查通过，电子证明附录。实系数截弧与复系数插值分开估计。 |
| PART-GROW-ENVELOPE | 令 \(J(n)=\max(\{j\in[2,n]\cap\mathbb Z:P_{n,j}\text{ 有非实根}\}\cup\{0\})\)。则 \(J(n)\sim r^{3/2}/2\)。对每个 \(\gamma<3/8\) 和充分大 \(n\)，所有 \(j\ge r^{3/2}/2-\gamma\sqrt r\log r\) 的零点为简单负根，故 \(\liminf (r^{3/2}/2-J(n))/(\sqrt r\log r)\ge3/8\)。 | [首阶](https://github.com/F1Justin/MathLab/commit/b4edb02) · [二阶单边](https://github.com/F1Justin/MathLab/commit/1ebb9dc) | 审查通过，主稿定理 6 与电子证明附录。下侧有选定阈值，未得到二阶下侧匹配。 |
| PART-GROW-FIRST | 每个充分大整数 \(j\) 有失败行，最早的 \(n_{\rm first}(j)\) 满足 \(\log n_{\rm first}(j)\sim(2j)^{2/3}\)。 | [首败](https://github.com/F1Justin/MathLab/commit/ae89a64) | 审查通过，主稿推论 7。相位层可为每个整数 \(j\) 反选样本规模。 |
| PART-GROW-LATE | 对充分大整数 \(j\)，由固定阈值最终定理可定义最后失败 \(n_{\rm last}(j)\)。则 \(\liminf_{j\to\infty}(\log n_{\rm last}(j)/j-\log j-\log\log j)\ge1-\log(4\pi^2)\)。 | [末败下界](https://github.com/F1Justin/MathLab/commit/185679a) | 审查通过，电子证明附录。保留单边范围，不把有限 \(c<1\) 推广到未分析的全部序列。 |
| PART-GROW-INTERLACE-HIGH | \(N\) 充分大且 \(3\sqrt N\log N\le j\le N\)，每对 \(N-j\le v<w\le N\) 的正次数行按 \(x_{w,i}<x_{v,i}<x_{w,i+1}\) 严格交错，右端在有对应秩时成立。 | [大阈值窗](https://github.com/F1Justin/MathLab/commit/fde1a8b) | 审查通过，主稿定理 8。 |
| PART-GROW-INTERLACE-LOW | \(j/(\log n)^{3/2}\to\infty,\ j=o(\sqrt n)\)，从 \(n\) 至 \(n+j\) 的正次数行全窗严格交错，方向同上。 | [两种系数插入](https://github.com/F1Justin/MathLab/commit/3c4eb96) · [对数窗](https://github.com/F1Justin/MathLab/commit/6d9b586) | 审查通过，主稿定理 9 与电子证明附录。内区、外区和最外端均有绝对秩计数。 |
| PART-GROW-BULK | \(j/(\log n)^{3/2}\to\infty,\ j=o(\sqrt n)\)，在一个实区间内给出 \((1-o(1))\lfloor n/j\rfloor\) 个简单负根，其间任意滞后 \(1,\ldots,j\) 的行恰有一个简单根。 | [密度一与乘子](https://github.com/F1Justin/MathLab/commit/5cc87a4) | 复推了相角差与导数符号。独立密度一技术证明，结论由低区全窗定理覆盖。 |
| PART-GROW-OUTER-UNIFORM | \(j\) 充分大，对每个 \(n\ge j\)，至少 \(\min(\lfloor n/j\rfloor,\lfloor j/(20\log j)\rfloor-1)\) 个最大模根为简单负根。 | [统一外区](https://github.com/F1Justin/MathLab/commit/730c49b) | 主稿外区引理证明。旧稿在转回 \(t\) 时用半径相差 1 的夹逼，仍持有绝对秩。 |
| PART-GROW-SQUARE | \(j/\sqrt n\to C\in(0,\infty)\) 时简单负根比例下极限至少 \(\min(1,C^2/\pi^2)\)。原稿另得 \(j\ge(\pi+\epsilon)\sqrt n\) 的全行结论，以及 \(j^2/(n\log n)\to\lambda>0\) 时前固定秩由变形指数的零点控制。 | [阶数梯度](https://github.com/F1Justin/MathLab/commit/fde1a8b) | 全行结论由正幂定理覆盖。变形指数位置及证明留原有技术笔记，笔记未声称平方根附近全窗交错。 |
| PART-GROW-COUNT-LEMMA | 正且对数凹的系数，局部对数在半径 \(100/d\) 解析并以相对 \(o(1)\) 曲率近似 \(-d\)，\(d\to0,\ dk,d(D-k)\to\infty\) 时有绝对计数 \(k\) 的无根边界圆。 | [离散傅里叶矩形](https://github.com/F1Justin/MathLab/commit/8eb3269) | 审查通过，主稿证明。关键是用两频而非单一高斯近似在负轴附近消除竞争。 |

## 原始材料的边界

- 固定阈值四的全行、任意滞后 1–4，阈值 5–8 的精确第一鞍点与全阶计数、每个固定 \(j\ge4\) 的最终交错、每个 \(j\ge9\) 存在失败行，归既有分类。18420 的首败、根数及 Lean 核验范围按已公开 v4。20000 行 \(j=9\) 的半径 \(10^{-10}\) 圆和 800000 行 \(j=17\) 的符号检查在旧工作稿中独立证明，保留为有限源证据。增长阈值新稿引用旧分类，不重发这些有限反例。[既有 v4](https://hexagonmath.org/2611.01129v4) · [20000 证书](https://github.com/F1Justin/MathLab/commit/004aef7) · [800000 证书](https://github.com/F1Justin/MathLab/commit/e7de53a)
- 原始 [有限 \(n=10^{100},j=340\) 证书](https://github.com/F1Justin/MathLab/commit/f6c5297) 通过精确角窗和 128-bit Arb 给出超过 \(10^{88}\) 个非实根（含重数）；本轮采用书面界，未复跑原程序，留作有限技术报告。阈值 5–8 分角覆盖、9–127 的矩证书和条件 Poisson 均值至少 128 的理论界照原发表链，不以本轮做过有限复算记账。
- 三次根、四次根、五次根和六次根的旧正幂区间分别附有 \((\log n)^{5/3},(\log n)^{7/4},(\log n)^{9/5},(\log n)^2\) 因子。正权乘子和折叠区证明是不同技术路线，最强全幂结论已收入主稿。这些旧界不另投稿。[三次根](https://github.com/F1Justin/MathLab/commit/dcee02e) · [四次根](https://github.com/F1Justin/MathLab/commit/428a5ef) · [五次根](https://github.com/F1Justin/MathLab/commit/4a16819) · [六次根](https://github.com/F1Justin/MathLab/commit/f869d1f)
- 本轮特意保留 \(j/r\to1\)、整数上侧斜率、半整数抵消条件失效、下侧几何均值共振、全窗跨 \(\sqrt n\) 尺度和 \(3/8\) 修正的下侧匹配为未涵盖。主稿不据有限数值外推这几段。
- Gamma 加权稿改变权重，采样 Turán 稿研究标记标签移动；两者引用同一原始组合问题但结论和模型不同。公开分类摘要里的三项 Turán 转移覆盖阈值四的指定采样，不能计作本文增长阈值结果，也不能代替更长的 Turán 附录。[Gamma](https://doi.org/10.5281/zenodo.24780945) · [分类 v4 与 Turán 摘要](https://hexagonmath.org/2611.01129v4)

## 本地独有材料

以下发现来自将公开仓库的 `research/priority-frontier/partitions/` 与工作区同名目录逐字节比较。日期使用工作区修改记录和章节引用仅作线索；当前 Git 所有可见分支没有对应的首次添加提交。

| 标识 | 原始文件 | 数学内容与处置 |
|---|---|---|
| PART-LOCAL-CROSSOVER | `crossover_winding.md`，SHA-256 `f596ae823b7f88fe7547f2af9e5dd4b8a09f35066e0ee088d28e0c798ebf3c30` | 对固定 \(\alpha>0\)、\(n^\alpha\le j\le n^{1/5}\)、\(V=n/j^2,L=\log n\)，在 \(V/2\le n-jk\le2VL^2\) 的每个 \(k\) 直接从原 EGF 在 \(t\) 或 \(t-1\) 坐标得到计数 \(k\)。复核了精确二阶作用量 \(E''=-(TB)(D^2A+(TB)D^2\log B)/K_\gamma\) 和双模连续绕数。低半径的 \(P\tau\) 项不可删。可作正幂证明的替代技术说明。 |
| PART-LOCAL-FOUR-INNER | `first_negative_root.md`，SHA-256 `3fead52105eba51bf768ef56418a8495310a7a7a53b7deb75cb771aad06f377e` | 阈值四，\(r+r^2+r^3/2=n,\ q=r^{-1/3},a=r+1-q,H=13/4\)。对 \(n\ge1928\)，\(U_n=e^{-a}(A'(a)-(n+1)/a+H/q)/(1-e^{-a}A'(a))\) 有 \(P_n(-U_n)<0\)，给出最内负根显式上界。附 128 分片的区间代码 `check_first_negative_root.py`，报告严格上界 \(-1/25\)，本轮在 Kanako 原参数重放通过。[原证明](proof-sources/first_negative_root.md) · [复跑回执](kanako-partition-four.log)。 |
| PART-LOCAL-FOUR-SQRT | `growing_outer_ranks.md`，SHA-256 `5ab4ed6304e1997442bd00080593a09c601231fe03b07cec9c20d48146f65b7f` | 阈值四，\(n=4m+s,\ m\ge10000,\ \sqrt2\pi(K+s/4)\le\sqrt m/10\) 时，外侧 \(K\) 含复杂模长绝对秩为简单负根，滞后 1–4 交错。以四指数的精确完整圆计数为核心。保留相位窗与定量误差的原稿。 |
| PART-LOCAL-FOUR-LINEAR | `linear_outer_ranks.md`，SHA-256 `ef7b48ad30abca0827725bab67bbbd8caa18805bbfd52eb6bd0abca66ba27e43` | 在同一阈值四下，\((K+s/4)\pi\le0.70m/10000,\ m\ge10000\) 时给出线性数量的外端根及滞后 1–4 的严格交错。证明用四个真实鞍点和同伦，补充固定阈值论文未单列的绝对相位括号。根已知存在，独立价值在可定位的首批线性秩。 |
| PART-LOCAL-FIRST-SADDLE | 本地扩展 `exact_first_saddle.md`，SHA-256 `372c73be746c4e4c28f1c93ae0543b59651b59a26b91eee660d2f67466c04660` | 阈值 \(5,6,7,8\)，第一鞍点随 \(x\) 增长时半径减小而角度增大。对 \(0<l\le j\) 有 \(-l\pi/j<\Theta(n+l,x)-\Theta(n,x)<0\)。这是连续测试点交错，仍需全系数的符号或带根估计才能单用。另存 `check_first_saddle_radius.py` 的有限预检。 |

其余镜像差异中，`effective_bulk.md`、`small_threshold_saddles.md`、`growing_threshold.md`、`fixed_threshold_inner.md`、`interlacing_four.md` 可追至目录重排后的相对链接替换。标准库复现只证明生成函数系数恒等式在所列有限范围相符。

## 优先权与对外说明

- 2024 年 1 月 17 日的原问题包含任意 \(j\) 和滞后至 \(j\) 的交错猜想。Zhan 的 2023-K17 报告研究相同统计的递推与交错。2026 年 12 月 8 日更新的 SymCat 认可 18420 固定反例和 Lean 源包，把其他固定阈值结论归给 Fang；Alexandersson 单例辅助与所有块都至少 \(j\) 的两个受限模型已经有不同的一般定理。[原问题](https://mathoverflow.net/q/462360) · [报告](https://kurser.math.su.se/pluginfile.php/16103/mod_folder/content/0/2023/2023_K17_report.pdf?forcedownload=1) · [现行目录](https://www.symmetricfunctions.com/realRootedOpenProblems.htm#large-blocks-in-set-partitions)
- RealRooted #1773 中上游独立精确重算了 18420、18517 的 Laguerre 反例测试，覆盖有限固定阈值。2026 年 12 月 3 日已有 Lean 回帖。增长阈值稿适合在取得稳定稿件链接后于原议题简短补充，重点是两个参数的量词、临界常数和非共振限制。草稿可另交项目负责人，重复提醒有限反例没有必要。[原议题](https://github.com/PerAlexandersson/RealRooted/issues/1773)
- Abdelli 2026 年 12 月 4 日版覆盖有序划分，指数式分母与本文模型不同。Bell 系数对数凹性借自 Asai–Kubo–Kuo，精确 Bell 比率借自 Grunwald–Serafin。Lambert 和 Airy 的分支及零点采用 DLMF 约定。对 arXiv、Hexagon、Zenodo、MathOverflow、GitHub 和 SymCat 用模型名、阈值和 Lambert 关键词联合检索；在已查的可读记录中，未发现第三方给出此处的无序增长阈值包络、临界弧根或相邻间距。仍可能存在未索引稿件。[有序划分](https://doi.org/10.5281/zenodo.24835198) · [Bell 对数凹](https://arxiv.org/abs/math/0104137) · [Bell 比率](https://arxiv.org/abs/2408.14182) · [Lambert 函数](https://dlmf.nist.gov/4.13) · [Airy 零点](https://dlmf.nist.gov/9.9)
