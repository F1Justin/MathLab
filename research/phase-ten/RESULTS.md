# 第十期研究

基线为本地研究提交 `d26de8113f17fb9dec1f26eafa6ba3633f131fcb`。[第九期结果及证明](../phase-nine/RESULTS.md)

[本次成果总表](成果总表.md)列出最终范围、运行记录和开放问题。下文保留得到这些结论的中间界。

## Schubert 棋盘

任意秩、任意多长列，甚至给每个格子独立非负权重 \(w_e\) 时，若 \(\sum_e w_e/(1+w_e)\le1/3\)，整个 \(Z\) 多项式有 \(n\) 个互异负根，普通 Jacobi 行的临界点逐根交错。若该和至多 \(1/10\)，追加单位行所得的新旧两行也严格交错，包括两个极根。旧棋盘的活动量至多 \(1/12\) 时，新末行的格数和权重可任意，两行仍严格交错。初等钩形与仅两个有权格的例子均可在活动量趋于 1 时破坏指定的 Jacobi 临界点交错。[全高度活动定理](schubert/one-third-cell-activity.md) · [独立复核](verification/one-third-cell-activity-review.md) · [相邻秩交错](schubert/one-tenth-adjacent-activity.md) · [钩形临界活动](schubert/critical-interlacer-activity-barrier.md) · [两格障碍](schubert/two-cell-interlacer-obstruction.md) · [任意新末行](schubert/unrestricted-last-cell-activity.md)

实际升阶协方差权重的全参数分类成立。对所有总次数，不超过 \(s\) 阶的子式全非负，当且仅当 Gegenbauer 参数 \(\lambda\) 为正整数或 \(\lambda>s-2\)。严格上尾把每个非整数参数的最大阶数恰好提高一阶；实际 Schubert 参数 \(3/2\) 精确到三阶，已有总次数 14 的负四阶子式。[一般分类](schubert/raised-covariance-classification.md) · [Schubert 参数的另一证明](schubert/raised-covariance-order-three.md) · [极点及留数复核](verification/raised-residues-review.md) · [三阶独立复核](verification/raised-covariance-order-three-review.md) · [全参数格点与必要性复核](verification/raised-covariance-classification-review.md)

对所有 Gegenbauer 参数 \(\lambda>1\)，还得到角区间上中心化谱迹的精确公式。令 \(B=1-h\cot h\)，变号参数为 \(3B^2/[2(3B-h^2)]-1\)，随 \(h\in(0,\pi/2]\) 严格增加。普通行 \(\lambda=3/2\) 的迹全角为负，升阶行 \(\lambda=5/2\) 的迹全角为正。[精确公式](schubert/gegenbauer-phase-trace.md) · [独立谱计算](verification/gegenbauer-phase-trace-review.md)

双长列整板已覆盖所有第二高度 \(K\le33\)、全部 \(n>K\)、全部首高及非负列权。把真实节点上的末段卷积在四组之间复用，可直接用一套定点整数控制低秩；较高秩沿用精确 Newton 证书。未决有界高度从 34 开始。[证明与各高度范围](schubert/bounded-height-convolutions.md) · [第 26 高](verification/bounded-convolution-26.log) · [第 27 至 30 高](verification/bounded-convolution-27-30.log) · [第 31 至 33 高](verification/bounded-convolution-31-33.log) · [卷积与误差复核](verification/bounded-convolution-review.md)

全秩强列子族允许任意一列的权重没有上界。若这列格子的加权平均边界距离为 \(d\)，其余格总活动至多 \(d/(12000n)\)，普通 Jacobi 临界点给出严格交错。对两条常列权长列 \(H=o(n),\ K/n\to\beta\)，已求出这个指定交错首次失效的渐近权重。\(\beta=1\) 时最先失号的是最外一对；\(\beta\) 趋零时，首先失号的节点序号为 \(\Theta(1/\beta)\)。后一个结论先取大秩、再令高度比趋零。[任意强列和有权距离](schubert/distance-weighted-strong-column.md) · [全高第二列的精确判据](schubert/terminal-column-critical-envelope.md) · [强列证明复核](verification/strong-column-envelope-review.md) · [截断第二列相图](schubert/truncated-column-critical-phase.md) 进一步直接取 \(H=o(K), K=o(n), K\to\infty\)，只要强列权 \(W H^3/K^2\to\infty\)，临界第二权为 \((10H+14)C_*/(24K^2)\) 的渐近等价，首个失号节点序号为 \(\Theta(n/K)\)。这一带的整板对所有权重仍有简单负根。[联合极限及一维常数](schubert/joint-critical-height-scale.md)

在第四个真实 Jacobi 节点，所有 \(n\ge11200\)、任意 \(H,K\) 的每个存在的双长列混合组均已证明有严格符号。该节点自 \(n=140000\) 起每一秩都有正比例数量的逐对负贡献。把末高方向缩成三个截面，再控制完整有符号和，得以覆盖这些实际负项。在 Kanako 串行核验三个截面时，两个严格余量分别超过 0.00122 和 0.02475，峰值 43,630,592 字节。[全首高与末高的证明](schubert/fourth-node-hermite.md) · [三截面回执](verification/fourth-sections.log) · [负项矩形](schubert/fourth-wave-marked-pair.md)

对每个充分大的固定缺口 \(d\)，存在 \(N_d\)，使所有 \(n\ge N_d\) 时，高度取自 \(1,2,n-1-d,n-1\) 的任何多重列、任意非负列权，均有 \(n\) 个互异负根。把末端 Bessel 积分写成圆盘上的正密度，再用对称单峰 Fourier 系数证明全部选择数的三个符号，消除了逐个选择数检验的缺口。[全选择数定理](schubert/all-cardinality-disk.md) · [随缺口变化的离散传递](schubert/binomial-terminal-cardinality.md)

双长列所有实际节点已统一覆盖到 \(K\theta\le3\pi\)。第三半波的宽区间估计在 \(900/128\) 起失效；改为枚举真实整数行并保留 Bessel 主项后，所有有理下界严格为正。[第三半波定理](schubert/true-third-wave.md) · [失败包围与新证书的推导](verification/true-third-wave-certificate.md) · [实际通过回执](verification/true-third-nodes.log) 对一般 Gegenbauer 参数，固定总次数并平衡两因子次数所得的线性化概率矩阵，所有不超过 \(s\) 阶的子式在各总次数均非负，当且仅当 \(\lambda\) 为正整数或 \(\lambda>s-1\)。实际 Schubert 升阶协方差矩阵在总次数 14 有严格负的四阶子式。[全部参数的分类与精确负对照](schubert/gegenbauer-consecutive-minors.md)

对任意 \(1\le H\le K<n\)，实际 Jacobi 节点 \(r=\cos\theta\) 满足 \(K\theta\le2\pi\) 时，双长列各个非空混合组都有严格向外符号。在第四个及以后的节点与较长列高度至少 26 的新增范围，三个装饰组逐对为正，空组由截段前缀的下界控制。整板定理还须覆盖同一秩上其余节点。[第二半波与 Gegenbauer 协方差恒等式](schubert/true-second-wave.md) · [证书推导](verification/true-second-wave-certificate.md) · [Kanako 原始回执](verification/true-second-wave.log) 任取充分大的固定缺口 \(d\)，当 \(n\ge N_d\) 时，还可在任意数量的高度 \(n-1-d\) 列中加入至多一条高度介于 \(n-1-d\) 和 \(n-1\) 的列。[连续证书的独立复核](verification/arbitrary-exceptional-height-review.md) 更一般的单调行权在已证的秩和截段条件下也继承实根性。[随机前缀与相关截断](schubert/random-prefix-profiles.md)

对所有 \(n>K\ge10^{120}\)、\(1\le H\le K\)，棋盘 \(1^p,2^q,H,K\) 在任意短列数量与独立非负列权下有恰好 \(n\) 个互异负根。两个 Bessel 积分已在每个真实节点、每个连续切点 \(0<X\le Y\le c\) 证明严格正。一个显式原函数给出 \(c\ge160\) 的统一估计，前五十个节点通过一套定向区间证书。仅第一个节点需要每单位 32 个小区间，其余用 8 个。此有限步骤在 Kanako 的 cgroup 峰值为 29,114,368 字节。[显式统一界](schubert/effective-double-height.md) · [独立复核](verification/effective-double-height-review.md) · [整板定理与量词](schubert/double-large-height.md) · [卷积原函数](schubert/incomplete-convolution.md) · [高频证明](schubert/fifty-interior-nodes.md) · [全部节点的证书](verification/all-bessel-triangles.json) · [解析复核](verification/schubert-endpoint-review.md) · [区间复核](verification/triangle-review.md)

利用带权 Jacobi–Bessel 逼近，可把无条件全秩范围推进到 $K\ge2\cdot10^{32}$，因而 $n\ge4\cdot10^{35}$ 的任意高度均成立。估计同时覆盖所有真实节点角 $0<\theta\le10^{-26}$。[配对误差](schubert/paired-edge-cutoff.md) · [可求和的两端传递](schubert/weighted-edge-transfer.md) 进一步直接读取原五十个节点的整数余量，并比较首行的局部误差，得到 $K\ge2\cdot10^{19}$、任意秩，或 $n\ge4\cdot10^{22}$、任意高度。真实角 $\theta\le10^{-13}$ 同时全部覆盖。[归一化余量](schubert/normalized-edge-slack.md) · [原证书极小值](verification/bessel-summary-minima.json) · [独立复核](verification/normalized-edge-slack-review.md)

对有界的较高列，\(K=3\) 有直接证明，已有 \(4\le K\le33\) 的全秩证书。自由极限到实际节点的传递覆盖所有 \(n\ge256K\)，当 \(K\ge2904\) 时进一步覆盖 \(n\ge64K\)。尚余范围满足 \(34\le K<2\cdot10^{19}\)、\(K<n<256K\)，其中 \(K\ge2904\) 时还须有 \(n<64K\)。所以每个 \(n\ge128\cdot10^{19}\) 均已覆盖。[256 倍秩证明](schubert/short-proportion-256.md) · [64 倍秩与整数起点的独审](verification/short-proportion-256-review.md) · [512 倍秩的全角误差](schubert/short-proportion-512.md) · [512 倍秩独审](verification/short-proportion-512-independent-review.md) · [全角自由量到有限秩的传递](schubert/free-all-to-finite.md) · [独立复核](verification/free-angular-transfer-review.md) 有限 Jacobi 秩还得到精确的部分卷积公式，只需固定个数的 Gegenbauer 端值即可求一个切段。三段的一般形式可按最短间距求和。第 21 至 25 个高度增加了 823,888 项低秩节点符号。区间端值不够紧时，围绕同一根包围区间的中点作泰勒展开，全部通过，无须进一步二分。[有界高度证书](verification/bounded-double-heights.json) · [离散端值公式](schubert/finite-prefix-primitive.md) · [三段公式和适用边界](schubert/three-piece-endpoints.md)

对任意固定列数，所有长列都足够近满时，整板有 \(n\) 个互异负根。三条长列还允许首列低比例、末列至少固定正比例、中间列任意慢地增长。任意固定的自由商严格正的前缀都可反复添列。每一步选足够高的新列，结论就同时覆盖其上的全部秩。具体可从任意一个固定高度开始，也可从已核验的任意一对高度开始。不同步变化的连续添列阈值依赖已有前缀。[近满多列证明](schubert/many-flags.md) · [独立审查](verification/many-flags-review.md) · [三列的尺度衔接](schubert/three-separated-heights.md) · [反复添列定理](schubert/iterated-separated-flags.md) · [独立审查](verification/iterated-flags-review.md) · [有明确常数的有限秩角带](schubert/angular-two-cut.md) · [中心的 Catalan 分块](schubert/free-central-blocks.md)

前三列的结果还可去掉首对高度的分离要求。存在绝对常数 $C$，任意 $H\le K$、$L\ge CK$ 的三长列棋盘在所有 $n>L$、所有独立非负权下均有 $n$ 个互异负根。任意固定 $m\ge3$ 也有只依赖 $m$ 的 $C_m$，使从第三列起每列高度至少为前列的 $C_m$ 倍时同一结论成立。[三列证明](schubert/three-linear-separation.md) · [三列独立复核](verification/three-linear-separation-review.md) · [任意固定列数](schubert/many-linear-separations.md) · [任意固定列数的独立复核](verification/many-linear-separations-review.md)

自由极限中的双截断量现在有固定长度的端点公式。它在全部高度、所有角度 $0<\theta\le1/1000$ 下给出四种所需符号。有限秩还可把反转递推写成各项非负权重的相邻配对展开。当角度随秩接近谱端时，前缀各项可有不同符号。存在一个在整个谱区间非负的显式多项式，它在真实最大节点的反转泛函上取负值，排除了用正测度把有限秩直接平均为自由情形的路线。[自由端点](schubert/free-double-endpoints.md) · [小角证明](schubert/free-small-angle.md) · [独立复核](verification/free-double-review.md) · [反转泛函反例](schubert/reverse-chebyshev-measure.md)

双长列的前三个正 Jacobi 节点已对所有允许秩和高度完成。按 Dyck 路的上步数分层，三个节点分别只需深度 8、13、17 的整数多项式。三长列也在最大节点取得全高度、全秩的四组符号。自由极限中，所有高度在全谱 $0\le r\le1$ 均具有所需严格符号。最后的角带通过精确的整数高度插值归约为同一个三变量不等式，其统一下界超过 $1/4$。一般第 $i$ 个真实节点只需深度 $12i$ 即可把相对于首层的截断误差压到 $1/60000$ 以下。[最大节点](schubert/dyck-degree-reduction.md) · [第二、三节点及一般深度](schubert/dyck-interior-nodes.md) · [锥的独立复核](verification/dyck-interior-review.md) · [三长列与小秩精确余量](schubert/dyck-many-heights.md) · [自由中心谱](schubert/free-central-certificate.md) · [自由角带与任意高度](schubert/free-angular-interpolation.md) · [整数回执](verification/free-angular-all.json) · [独立复核](verification/angular-interpolation-review.md)

在充分大秩，指定至少 $C\sqrt n$ 条满高列时，四组混合系数在全部真实正节点同时具有严格符号。若指定列占固定正比例，还可把其共同高度改为 $n-1-d$，容许 $d\le c_\delta\sqrt n$。对实际满高列，径向矩公式进一步控制到每个选择数，并允许任意多独立列权。[含两种短列的整板证明](schubert/full-column-all-short-groups.md) · [无短组独立复核](verification/full-column-radial-review.md) · [四组整板独立复核](verification/full-column-all-short-review.md) · [满高列数证明](schubert/square-root-full-columns.md) · [独立审查](verification/square-root-full-columns-review.md) · [可增长的共同亏高](schubert/growing-terminal-deficit.md) · [独立审查](verification/growing-terminal-deficit-review.md)

在充分大秩，给任意固定的共同亏高 $d$，可以同时放入任意多列 $n-1-d$ 和任意两种短列，每个权重独立。允许两种长列高度 $n-2,n-1$ 自由混合的结论也已得到。[固定亏高的全列数证明](schubert/equal-terminal-all-counts.md) · [独立复核](verification/equal-terminal-all-counts-review.md) · [两种末端高度](schubert/one-terminal-row.md) · [独立复核](verification/one-terminal-row-review.md)

最高三种长列 $n-3,n-2,n-1$ 可任意混合，物理列数与权重均无上限。对任意固定末端亏高上界 $d$，所有混合模式在选列密度低于一个只依赖 $d$ 的正常数时也成立。[最高三种高度](schubert/mixed-last-three-heights.md) · [独立复核](verification/mixed-last-three-review.md) · [有界亏高混合的低密度定理](schubert/dilute-mixed-terminal-heights.md) 在充分大秩，九种长列高度 $n-9,\ldots,n-1$ 现可任意混合，各高度的重数和非负权重均任取。按选中行数分层的有理证书验证了末端长度 $d\le8$ 的全部截止型。[分层准则与整板定理](schubert/terminal-cardinality-certificate.md) · [长度 4、5 的运行记录](verification/terminal-profiles-4-5.json) · [长度 6 至 8 的运行记录](verification/terminal-profiles-6-8.json) · [终端分层证书独立复核](verification/terminal-cardinality-review.md)

在真实中心谱 $0<r\le1/2$，若 $K\ge30000$ 或 $n\ge220000$，双长列四组混合系数均有严格符号。实际全谱还覆盖 $K\sin\theta\ge10^6$。这两条有效界无须逐个检查高秩节点。[中心谱与明确秩界](schubert/finite-central-cutoff.md) · [中心卷积复核](verification/finite-central-cutoff-review.md) · [高频界](schubert/finite-upper-frequency.md) · [高频界复核](verification/finite-upper-frequency-review.md)

固定上步数 $p\ge1$ 的均匀 Motzkin 游走，其正高度内部时刻总数与从 $[n]$ 均匀选取 $p+1$ 个数的次大值同分布。由此得到满高棋盘的两指标计数矩阵在 $p\ge1$ 上所有子式严格为正。增加任一满高列权时，新旧 Gamma 系数之比随 $p$ 严格增加。还可任意固定满高列权，增加高度一列的总权重，得到同样的严格比较。[次大值定律和严格全正性](schubert/full-columns-total-positivity.md) · [首行短装饰](schubert/first-row-total-positivity.md) · [直接路径计数回放](verification/positive-time-law.log) · [两前缀联合分布及单调性的边界](schubert/two-prefix-occupation.md)

## WT

对给定的光滑内部自相关靶 \(B\)，完整有限表的最优极限成本等于一个显式 Fourier 积分减去正测度凸集的加权投影距离平方项。最优测度唯一；对任意固定光滑方向的小扰动，距离项恰好为零，因而得到全部阶数的成本。另有任意逼近坡形自相关的一族靶，使真实成本与该 Fourier 积分之比趋零。对给定的实际紧窗，还得到允许谱零点的全表对偶式。盒窗在第一个非零谱零点处已经展示有限时域证书的 \(1/M\) 锐阶。[精确积分](wt/exact-interior-cost.md) · [一般投影与有限表恢复](wt/positive-measure-projection-cost.md) · [独立复核](verification/positive-measure-projection-cost-review.md) · [定量反例](wt/vanishing-entropy-ratio.md) · [任意紧窗的对偶](wt/every-window-table-dual.md) · [盒窗锐阶](wt/table-horizon-rate.md)

给定光滑偶扰动 \(E\) 且 \(\operatorname{supp}E\subset(-1,1)\)、\(\int E=E(0)=0\)，若 \(V*V=A+\eta E+o_{L^1}(\eta)\)，所有完整表的成本偏差除以 \(\eta^2\) 的下极限至少为 \(\frac{2}{3\pi}\int |\widehat E(\xi)|^2/(\xi^2\widehat A(\xi)^2)\,d\xi\)。一族半径 \(O(\log(1/\eta))\) 的完整可行表达到同一系数。半线方程的最小范数解把差一阶原函数的能量恰好平分。[证明及可行表](wt/directional-quadratic-cost.md) · [独立的实空间核证明](verification/directional-quadratic-cost-review.md)

非负对称单窗的严格成本间隙已提高到 \(3/12500\)，是第八期 \(3/20000000\) 的 1600 倍。任意符号的窗若达到该成本预算，负质量至少为 \(523336697/(5\cdot10^{11})\)。在成本偏差趋零时，最优有限 Fourier 测试的极限等于规范偶根的全部负质量。另已证明，若成本指数超过 \(\rho/2\)，外区至少要有 \(c\log(1/\delta)\) 个彼此分离的长至 \(2\delta R\) 的区间，各自承载指数大的加权净质量。[双约束有理分离](wt/two-constraint-fourier.md) · [独立复核](verification/two-constraint-fourier-review.md) · [极限分离值](wt/limit-fourier-negative-mass.md) · [外区间数量下界](wt/logarithmic-exterior-packets.md)

充分大的核心半径 \(a\) 已有完整可行修正，半径至多 \((983/500)a+o(1)\)，窗改动为 \(O(\delta_a)\)，外区一阶矩和相应最佳表的成本余量均为 \(\Theta(a\delta_a)\)。按最终半径 \(R\)，成本为 \(\Theta(R^{-1/2}e^{-500\rho R/983})\)。同一单割线 Green 势与高斯修正的充分条件要求放大倍数严格大于 1.95。无条件最小倍数仍开放。[1.966 的构造](wt/green-radius-1966.md) · [1.95 的机制下界](wt/arcsine-radius-barrier.md) · [独立复核](verification/green-arcsine-radius-review.md)

完整 WT 修正已达到支撑半径 \(1.97a+o(1)\)，保持 \(O(\delta_a)\) 改动、精确能量、全滞后非负与双覆盖。按最终半径 \(R\) 计，其最佳可行表的成本余量为 \(\asymp R^{-1/2}e^{-100\rho R/197}\)。单对割线的 Green 势与高斯肩这一充分条件还受到来自物理系数和外轮廓的下界。[1.97 构造](wt/green-radius-197.md) · [独立复核](verification/green-radius-197-review.md) · [与采样密度无关的机制下界](wt/green-radius-barrier.md)

非负对称单窗配任意可行表时，\(\alpha\beta>8/9+1/12500\)。把整条六频 Fourier 测试多项式代入真实续生方程的伴随算子，以同一张 Gram 矩阵控制交叉项。这把上一次 \(1/65000\) 的严格间隙放大了 5.2 倍。[证明](wt/reflected-fourier.md) · [有理证书回执](verification/reflected-fourier.log) · [独立复核](verification/reflected-fourier-review.md)

给定充分小的自相关误差 \(\varepsilon=\|V*V-A\|_1+\|V*V-A\|_\infty\) 及任意有限 \(\tau>0\)，存在满足全部约束的窗口和确定性对称表，误差恰为 \(\varepsilon\)，支撑外一阶矩恰为 \(\tau\)。声明半径的最优量级为
\[
 \log(1/\varepsilon)+\log^+(1/\tau)+\tau/\varepsilon .
\]
固定这两个数，在全部归一化单偶窗口和全部可行表上取下确界，成本偏差的最优量级为 \(\Theta(\varepsilon^2+\tau)\)。下界控制误差的正尖峰和负凹陷。构造同时精确达到给定的误差和一阶矩。[精确处方与半径律](wt/prescribed-tail-radius.md) · [全体表成本下界](wt/uniform-cost-stability.md) · [独立复核](verification/uniform-cost-review.md)

第八期硬截窗的负凹陷可以用**同阶大小**的改动修好。将硬核半径记作 \(a\)，则有半径至多 \(2a+1\) 的完整可行窗，与硬截窗的 \(L^1+L^2\) 距离为 \(O(a^{-3/2}e^{-\rho a})\)，精确满足质量和能量条件。仅由原凹陷已知，任何半径上的正平方修复都需要该阶的 \(L^2\) 改动。这个构造给出放大倍数 2。对给定最终窗口半径 \(r\)，该族自相关误差为 \(\Theta(r^{-3/2}e^{-\rho r/2})\)，外区一阶矩和指定窗口的最优表成本均为 \(\Theta(r^{-1/2}e^{-\rho r/2})\)。紧支撑双峰的边缘按剩余长度衰减，外端符号用真实尾部的振荡控制。[锐利修复及完整证明](wt/optimal-cutoff-repair.md) · [独立复核](verification/tapered-peaks-review.md)

完整约束允许严格小于 2 的放大倍数。存在固定 $\beta<2$，每个充分大的硬截半径 $s$ 都有支撑在 $[-\beta s,\beta s]$ 的完整可行同阶修复。按最终半径 $R$ 衡量，同一机制给出 $\eta>\rho/2$，在每个充分大的 $R$ 取得自相关误差 $\Theta(e^{-\eta R})$、外区一阶矩和最优表成本 $\Theta(Re^{-\eta R})$。这两个无条件指数与放大倍数的最优值仍开放。[修复、能量与表覆盖证明](wt/subdoubling-gaussian-window.md) · [外区插值](wt/exterior-cut-interpolation.md) · [独立复核](verification/subdoubling-gaussian-review.md)

给定充分大的原硬截半径 $a$，现可取支撑半径 $Ba+o(1)$、改动 $O(\delta_a)$，其中 $B=199/100$。给定最终半径 $R$，自相关误差为 $\Theta(R^{-3/2}e^{-\rho R/B})$，外区一阶矩与该窗口的最优成本均为 $\Theta(R^{-1/2}e^{-\rho R/B})$。两个局部正峰控制原截窗的单位尺度凹陷，外侧有符号修正同时抵消整条射线上的 Fourier 分支贡献。[1.99 倍的严格证明](wt/one-percent-repair.md) · [该组常数的独立复核](verification/one-percent-review.md) · [正峰构造](wt/positive-core-repair.md) · [独立复核](verification/positive-core-review.md) · [外区插值独立复核](verification/wide-cut-review.md) · [较弱前因子的直接证明](wt/endpoint-gaussian-rate.md) · [其独立复核](verification/endpoint-gaussian-review.md) 半平面解析插值进一步允许使用与半径无关的光滑脉冲。节点密度的连续优化有精确对偶；这种对通用解析核使用两套固定相位采样的方法有 $7/4$ 倍的自身障碍。[连续半径准则](wt/half-plane-cut-radii.md) · [对偶与最优密度](wt/cut-potential-duality.md) · [独立复核](verification/half-plane-potential-review.md)

反向的新定理证明，对内区误差充分小的任意非负偶卷积平方，外区一阶矩至少为 \(e^{-(\rho-d)r}\)，其中 \(d>0\)。归一化完整 WT 表因而都满足 \(\Delta\ge c e^{-(\rho-d)r}\)，包括随机表。正性把损失直接传入一阶矩与成本。有符号平方在内区误差为 \(O(r^{-2})\) 时，其锐利绝对外矩为 \(r^{-1/2}e^{-\rho r}\)。正平方按单独半径优化的精确指数仍在 \(\rho/2\) 至 \(\rho-d\) 之间。[严格外区损失](wt/strict-exterior-loss.md) · [独立复核](verification/strict-exterior-review.md) · [有符号卷积平方下界](wt/adaptive-band-moment.md) · [频带审查](verification/band-limited-moment-review.md)

在有符号窗的总绝对外矩达到 $\exp(-\rho r+o(r))$ 时，每个比例区间 $[r,(1+\alpha)r]$ 内的负质量本身也有指数 $\rho$。对非负对称单窗与任意允许的表，七项整数谱因子和三个有理切点给出成本严格大于 $8/9+701/2{,}000{,}000{,}000$。[负质量的定位](wt/adaptive-band-moment.md) · [有理分离证明](wt/tilted-fourier-separator.md) · [锐利常数换算](verification/fourier-separator-review.md)

对非负对称单窗，现已把全部允许的表的成本下界提高到 $\alpha\beta>8/9+1/65000$。把更新方程在正负两个半轴相反射，可以显式求出自相关误差在 $[0,1]$ 内的积分算子，并用真实的表能量余量约束它。原七项整数 Fourier 证书随之给出上述界。[更新方程的反演与稳定性](wt/renewal-reflection-stability.md) · [独立复核及改进常数](verification/renewal-reflection-review.md)

对锐利规模的截窗修复再增加一个可直接检验的尾部条件，就能严格确定半径。若 $\int_a^R e^{\rho t}|V(t)|dt=O(a^{-1/2})$，最小支撑放大倍数恰为 2；已构造的窗达到 2，且该积分为 $O(a^{-1})$。证明在一个完整振荡周期采样滞后，低于两倍半径时，非负性将迫使支撑在 $[1,B]$ 上的测度具有另一支撑在 $(0,1)$ 内的非零测度的全体矩。[精确倍数与支撑矛盾](wt/doubling-tail-rigidity.md) · [独立复核和定量加强](verification/doubling-tail-review.md)

若最终半径为 $R$ 的窗满足 $\log(1+\int e^{\rho t}|V(t)|dt)=o(R)$，三个量的最优指数都恰为 $\rho/2$，分别是自相关的 $L^1$ 误差、内区误差趋零时的外区一阶矩，以及完整单偶窗的最优表成本。支撑为 $2a+O(1)$ 的构造同时取到三个指数。更弱的标量条件只需控制 $\widehat V(i\rho)$。严格低于两倍半径的同阶修复必须产生指数大的带符号右尾净积分。任意完整可行窗的无条件最优指数仍开放。[指数定理](wt/subexponential-tilt-exponent.md) · [独立审查](verification/subexponential-tilt-review.md) · [标量条件和半径余量](wt/single-laplace-exponent.md)

## Gamma 集合划分

每个固定阈值 \(j\ge2\) 的通常标记 \(s=x/\kappa\) 都有恰好支撑在 \((-\infty,0]\) 上的极限零点分布，分布函数由截断指数的第一负向逆支显式给出。极限顺序为先取行号、再取形状。阈值三至六另有直接的定向舍入证书。[全阈值证明](ordered/all-cutoffs-typical-real-law.md) · [纯解析的负射线比较](ordered/negative-mark-comparison.md) · [低阈值核验与独审](verification/low-cutoff-binary64-independent-review.md) · [Pareto 临界带](ordered/pareto-transition-layer.md)

当 \(j=3,4,5\) 时，每个充分大的固定有限形状都有起始行，此后每个窗口 \(n,\ldots,n+j\) 中各行有简单负根，且两两严格交错。阈值二覆盖全部固定正形状；从阈值六起，充分大的固定形状出现正比例非实根。阈值三至五的中间形状仍有未决情形。[分离折点的整行计数和相邻符号](ordered/large-fixed-shape-small-cutoffs.md) · [阈值二全形状](ordered/quadratic-bounded-shapes.md)

对每个充分大的固定阈值 \(j\)，依次取行号 \(n\to\infty\)、形状 \(\kappa\to\infty\)，通常标记 \(s=x/\kappa\) 的极限零点分布全部支撑在负实射线上，有限行的非实根比例也依次趋零。再令 \(j\to\infty\)，\(-j^{-1}\log|s|\) 收敛到生存函数为 \(1/a\)（\(a\ge1\)）的 Pareto 律。证明通过截断 Poisson 分布的特征函数比较每个圆上全部逆支，只在负射线出现共轭竞争。[全半径及真实行计数](ordered/high-cutoff-global-real-law.md) · [独立复核](verification/high-cutoff-global-real-review.md) · [Pareto 律及内端余项](ordered/high-cutoff-typical-pareto.md) · [内端估计复核](verification/high-cutoff-pareto-review.md)

对每个固定阈值 \(j\ge6\)，所有充分大行的整行实根形状区域都不连通。在同一个固定有限形状区间里，第 \(n\) 行至少有 \(c_j n\) 个不同的横截二重根形状。三个主奇点等模的标记附近，每个相位周期恰有一次碰撞，临界点的间距、密度和局部平方根分裂系数均有渐近公式；形状增加时，实根对在某些区间离开实轴，在另一些区间恢复。另有只有两个主奇点的窄形状区间，其中每次碰撞都恢复一对实根。后者的局部分裂系数与前者有不同的行号阶数。[整行不连通](ordered/linear-collision-growth.md) · [三奇点折叠](ordered/linearly-many-distinct-folds.md) · [管内精确计数复核](verification/distinct-folds-review.md) · [双奇点折叠](ordered/stationary-two-branch-folds.md) · [独立复核及四臂根分布](verification/stationary-two-branch-folds-review.md)

固定 \(j\ge6\)，记 \(X(\eta)=\sum_{k=1}^{j-1}\eta^k/k!=\kappa\)，取 \(v\in(0,\pi/2)\) 使 \(v\cot v=1-\cos(2\pi/(j-1))\)。先取大行极限，再增大形状，真实非实根比例的首项为 \(jv/(\pi\eta)\)。原阈值九的锐阶因而是 \(\kappa^{-1/8}\)。归一化后，这些非实根集中在两条显式 Lambert 弧上。两段互不重合的负实根计数与非实弧的质量给出相同的首项常数。在 \(2\le j\le5\) 这一级的常数为零。[锐比例证明](ordered/sharp-nonreal-fraction.md) · [独立复核](verification/sharp-nonreal-fraction-independent-review.md) · [条件分布](ordered/conditional-nonreal-law.md) · [大有限形状的全阶展开](ordered/finite-shape-nonreal-expansion.md) · [展开二阶系数与双切换复核](verification/finite-shape-nonreal-expansion-review.md)

每个固定阈值 \(j\ge2\) 都存在一个正形状区间，其内全部行在所有 \(1,\ldots,j\) 移位上严格交错。按单位几何平均数缩放零点后，根绝对值的对数方差在零形状的导数，阈值二为 \(4/3\)，所有 \(j\ge3\) 为 \(-j(j-1)/(j+1)\)。对每个较高阈值，这个方差在某个有限正形状达到全局最小。在全部正形状，即使极限零点含复数，方差仍有精确的主辐角平方修正。[全行小形状定理](ordered/small-shape-all-fixed-cutoffs.md) · [Mellin 变分](ordered/cutoff-mellin-contraction.md) · [复零点与全局极小](ordered/complex-logarithmic-spread.md) · [独立复核](verification/cutoff-mellin-review.md)

第 14712、15105、15733、16769 行在阈值九的整行实根形状集合均不连通。第 14712 行在 \(\kappa=2333\pm10^{-8}\) 的整个闭区间有非实根。第 15733 行的十八个局部折叠及两处整行边界见下文。[四行证明与证书](ordered/smaller-disconnected.md)

记 \(d=\lfloor n/j\rfloor\ge2\)。若 \(j\ge(d+2)^{40d^2}\)，全部 \(0<\kappa\le1\) 都有 \(d\) 个简单负根。沿 \(d^3\log(d+2)=o(\log j)\) 的序列，结论最终同时覆盖所有正形状及普通极限。各阈值同时覆盖形状全区间的全阶结论仍开放。阈值二、三、四的有序端点已有全阶交错定理。[Schubr 原文范围](../phase-nine/ordered/schubr-audit.md)固定行反演公式还经第 48 行六个系数与独立递推直接核对。[统一证明](ordered/reciprocal-rod-gaps.md) · [独立审查](verification/gamma-proportional-review.md) · [反演公式](ordered/fixed-row-reversion.md) · [第 48 行回放](verification/row-reversion-48.json)

对所有 $j\ge2$，次数 $d=\lfloor n/j\rfloor\le3$ 的每一行在 $0<\kappa\le1$ 都有恰好 $d$ 个互异负根。由高阈值的全形状定理以及剩余有限行判别式的连续性，存在一个共同的 $\kappa_*>1$，使同一结论对全部 $0<\kappa<\kappa_*$ 成立。三次情形用两个无量纲系数比控制其判别式，两变量分别凹。小阈值的 779 个三次判别式在逆形状参数上所有系数均严格为正，所以这些行还覆盖全部形状和普通极限。[二次行](ordered/quadratic-all-cutoffs.md) · [三次行及参数范围](ordered/cubic-all-cutoffs.md) · [779 行证书](verification/gamma-cubic-small-all.json) · [独立复核](verification/gamma-cubic-all-review.md)

对阈值二，每个 $n\ge2$、每个 $0<\kappa\le1/16$ 都有恰好 $\lfloor n/2\rfloor$ 个互异负根。这个形状范围与行号无关。证明令生成函数的两个奇点按指定夹角移动，在同一组 Gegenbauer 分离点上同时控制所有低次系数。对一般解析的二次分母扰动也有相应的全行实根保持定理。[一般定理](ordered/quadratic-denominator-stability.md) · [有明确常数的证明](ordered/explicit-quadratic-shapes.md) · [独立复核](verification/quadratic-denominator-review.md) 在 $0<\kappa\le10^{-4}$，第 $n$ 行与第 $n+1,n+2$ 行都严格交错。给定任意有限正数 $K$，存在共同起始行 $N(K)$，此后两个移位的严格交错同时覆盖全部 $0<\kappa\le K$。[两个行间移位](ordered/quadratic-interlacing-window.md) · [全形状统一渐近证明](ordered/quadratic-all-shapes-asymptotic.md) · [任意有界形状区间](ordered/quadratic-bounded-shapes.md) · [交错独立复核](verification/quadratic-bounded-interlacing-review.md) · [两端固定序号根的渐近公式](ordered/quadratic-two-edges.md)

阈值二整行负根绝对值有极限分布。以主 Lambert 根的辐角作坐标，极限测度是 $[0,\pi/2]$ 的均匀分布，整条实轴上的分布函数误差为 $O(1/n)$。在二参数扩展中固定尾部尺度，分布与分母指数无关；其 Stieltjes 变换和所有逆矩均有显式公式。[分布及其两端的证明](ordered/quadratic-bulk-law.md) · [独立复核](verification/quadratic-bulk-review.md)

实际形状 $\kappa$ 改变时，阈值二的物理根绝对值的对数均值为 $\log(2/\kappa)$，方差为 $\pi^2/3+4\int_0^\kappa \log U(v)\,dv/v$。先取大行极限、再令 $\kappa\to\infty$，典型根绝对值为 $\kappa$ 阶，同时在 $e^{-\kappa}$ 尺度存在精确可辨的根群，按 $\kappa$ 放大累计根质量后其极限总质量为 2。[精确对数方差与 Mellin 公式](ordered/quadratic-log-spread.md) · [三个尺度及先后极限](ordered/quadratic-large-shape.md)

对于每个固定阈值 $j\ge2$ 和每个固定正的有限形状，存在与行号无关的圆盘，所有充分大行在盘外的根都是简单负实根。移位 $1,\ldots,j$ 的各行在外区两两严格交错；固定序号的最外端根还允许行距达到 $cn$。给出了外根计数的有界误差、固定序号根的 $n^j$ 尺度以及同余数邻行的 $n^{j-1}$ 间距。全复平面的经验零点测度也有唯一极限，等于最近生成函数奇点模长的对数的负 Laplacian 乘 $j/(2\pi)$。固定尾部尺度后，该测度与分母指数无关。[外根定位与计数](ordered/fixed-cutoff-exterior.md) · [外区交错和间距](ordered/exterior-interlacing-window.md) · [随根增长的交错行距](ordered/root-dependent-exterior-interlacing.md) · [外部定理独立复核](verification/fixed-cutoff-exterior-review.md) · [复零点测度](ordered/fixed-cutoff-zero-measure.md) · [测度独立复核](verification/fixed-cutoff-zero-measure-review.md)

对每个固定 $j\ge2$，现已证明存在一个与行号无关的 $\kappa_j>0$，使全部 $0<\kappa\le\kappa_j$ 上的每一行都有简单负根，且所有行距 $1,\ldots,j$ 都严格交错。包括阈值九。证明用圆杆递推确定起始次序，并排除首个重根或共根进入三个不同的谱区。[全部行与全部移位的证明](ordered/small-shape-all-fixed-cutoffs.md)

固定行的 Gamma 判别式在逆参数上的确切次数为 $L=(d-1)(2(n-1)-(j-1)d)$。在负倒数 $-1/m$ 处有 $d-m$ 个射影根汇于无穷远，排出强制因子 $\prod_{m=1}^{d-2}(1+m\beta)^{d-m-1}$。固定 $m,j$ 后，强制重数对所有充分大 $n$ 恰好达到等号。还有无限族有限行出现额外重数。余下次数给出正临界参数数目及实根区域连通分支的上界。独立整数结式验算同时证明 $2\le j\le5$、次数四至六的 42 行在全部正形状和普通极限均有简单负根。[判别式与共振族](ordered/discriminant-divisors.md) · [精确重数的独立证明](verification/gamma-divisors-review.md) · [42 行结果](verification/gamma-divisors.json)

第 15733 行有至少二十个不同的正临界形状。十八个互不相交的有理盒各有一个横截二重根，其中十个随 $\kappa$ 增大发生实根对离开实轴，八个发生恢复。每个盒内另有严格的逆 Laguerre 不等式，故其中的折叠都与至少两处整行实根边界不同。整个 $\kappa=7138\pm10^{-12}$ 闭区间同时有至少六对不同非实共轭根。结合每次变化的方向，正判别式零点的总重数至少二十四，闭区间严格左侧至少十八，严格右侧至少六。[十八次折叠与计数](ordered/eighteen-folds.md) · [全部有理盒](verification/gamma-fold-family-15733.json) · [六对根的采样证明](ordered/sampled-logarithmic-inertia.md) · [负惯性独立审查](verification/gamma-inertia-review.md) · [十八个同步非实标记](verification/gamma-fold-family-markers.json) · [折叠及判别式计数复核](verification/eighteen-folds-review.md)

## 阈值四的采样不等式

对每个固定 \(j\ge4\)，存在 \(c_j>0,N_j\)，使 \(n\ge N_j\)、\(j-1\le e\le c_j n\) 时，全部真实活动强度 \(0<\eta\le1\) 上下两行都严格负交错，上行的每个根随活动严格向右移动。这覆盖全部次线性标签列数，也覆盖一个固定的正比例。另在满活动时，真实常数项的 \(n\log n\) 主系数在标签比例 \((j-2)/(j-1)\) 出现折角；阈值四为 \(2/3\)。这个折角给出组成与鞍点的转变，交错的最优密度仍开放。[正密度定理](elementary/linear-ordinary-activity.md) · [双删除恒等式](elementary/ordinary-amplitude-deletions.md) · [独立复核](verification/linear-ordinary-activity-review.md) · [常数项的组成转变](elementary/eligible-density-transition.md)

阈值四、物理活动 \(\eta=1\) 时，任取 \(\varepsilon>0\) 和固定根数 \(k\)，所有充分大秩、\(e/n\ge2/3+\varepsilon\) 的高密度行，在真实采样行离零最近的 \(k\) 个根上满足严格 Turán 不等式。证明给出了首项正余量与相邻根的位移。满标签在普通标记零处还有完整非负三块权的代数曲率定理。另有真实采样的反号例发生于延伸的活动范围。[高密度物理根](elementary/dense-physical-inner-phase.md) · [零标记代数定理](elementary/dense-zero-mark-curvature.md) · [扩展活动的反号](elementary/dense-negative-activity-samples.md)

保留 Airy 转折点随活动移动的一阶项后，对每个固定 \(M\) 已覆盖普通活动 \(e\le M n^{22/27}\)。对任意标签密度，已证活动尺度内每个固定的近零 Airy 窗均有唯一简单实根，速度也有带相对误差的首项。[平移转折点](elementary/translated-airy-activity.md) · [独立复核](verification/translated-airy-activity-review.md) · [根速度](elementary/airy-root-velocity.md)

对某个绝对常数 \(c>0\)，阈值四在普通活动下现已覆盖 \(3\le e\le c n^{7/9}\) 的所有标签数和充分大的行。把有限标记因子的 Gamma 积分相对于同方向的零点乘积估计，使移动鞍点上活动导数的相对误差仍趋零。[幂次增强](elementary/polynomial-ordinary-activity.md) · [复 Gamma 小尾、圆鞍及折点独审](verification/polynomial-ordinary-activity-review.md)

阈值四取普通活动 \(\eta=1\) 时，对每个预先给定的 \(M<\infty\)，充分大的第 \(n\) 行容许全部 \(3\le e\le M n^{2/3}\) 的标签数，上下两行严格负交错。一般 \(j\ge4\) 的相应指数是 \((j-2)/(j-1)\)。另由配对的 Euler 乘子得到任意有限标签密度的起始多项式及逐次删标签交错。[任意固定倍数的证明](elementary/bounded-ordinary-activity.md) · [鞍点与 Airy 过渡独审](verification/bounded-ordinary-activity-review.md) · [全密度起始与删标签](elementary/finite-high-label-deletion.md)

\(p=7\) 的 \(10B(z)^2-A(z)C(z)>0\) 已覆盖全部允许行和全部根位，双标记的 \(p=8,9\) 也得到全阶交错。对 \(n\ge2006\)，证明控制外端、中间和内折区的实际根。之前的有限行用二进有理分离点衔接，其中第 10 至 2005 行按强度 10 重放了 501,994 个分离点。第 9 行的特例表明更强的 \(AC<0\) 条件可以失效。全阶证明仍使用鞍点积分。另有纯代数的双系数交错区域和唯一临界强度公式；一般阈值八、九之间的纯代数分界尚未建立。[全阶定理](elementary/all-rows.md) · [渐近起点审查](verification/effective-turan-review.md) · [代数参数域](elementary/two-coefficient-interlacing.md) · [分离点](verification/turan-separators.gz) · [回放范围与哈希](verification/turan-evidence.json)

对所有实际标签数，根点 Turán 式还可等价写为一个活动变量的分数幂在指定点的严格凹性。第九行、九个合格标签、普通标记 $-100$ 给出严格反例，排除了以“活动多项式全实根”作为闭合条件。同一反例在整个负活动半轴仍满足所需曲率。阈值四的第 6 至 42 行共 703 个可比较的标签位置，其曲率经精确 Sturm 检查在整条非正实轴为正。阈值二则有纯代数的全阶定理，允许每个单元素块拥有独立的标记概率。[活动曲率](elementary/label-activity.md) · [703 项全半轴回放](verification/full-label-curvature.log) · [独立单元素权与删标签交错](elementary/weighted-singleton-interlacing.md)

固定 $j\ge4$，记 $E=e+1$。当 $E^2\log^2(2E)\le c_{j,K}n$、$0<\eta E^{j-1}\le K n^{j-3}$，任意固定 $K$ 下，充分大行的上下两个实际多项式所有根均简单、为负且严格交错。阈值四、普通活动 $\eta=1$ 时，任意固定倍数的 $n^{1/3}$ 个标签均可使用。双边指数 $\exp(Az+D/z)$ 的各同余截面给出临界尺度全部有限位置的根。每个截面的零点简单、为负，相邻截面严格交错。[全行及任意固定密度](elementary/bounded-density-tags.md) · [临界根与截面](elementary/critical-density-edge.md) · [小密度下的全行证明](elementary/mixed-anchor-transfer.md) · [混合截面及小密度传递的独立审查](verification/mixed-anchor-review.md) · [有界密度与双边截面独立复核](verification/critical-density-tags-review.md)

## 第 18420 行 Lean

阈值九的原始无序集合划分多项式 $P_{18420}$ 已获端到端纯内核证明。在精确有理点 $t=-60293/125000$ 有 $P'(t)^2<P(t)P''(t)$，所以 $P_{18420}$ 在实数域上不能分裂。系数从带标签集合的非空块划分计数出发。Lean 将 288 个行区块、23 个乘子区块、46 个平方区块接到实际递推，传播全部 18420 个系数误差，再验证三个有理区间的最坏端点。两个最终定理在 Kanako 的 Lean 4.35.0 给出同一公理列表 `[propext, Classical.choice, Quot.sound]`。最终模块在已核验依赖上用时 1.07 秒，该次作业峰值 456,454,144 字节。[纯内核定理](lean/Row18420PureKernel.lean) · [完整证书推导](lean/true-jets.md) · [最终内核输出与分模块哈希](verification/lean-original-row.json) · [整数区块及哈希](verification/lean-all-blocks.json) [独立重编译与字面命题检查](verification/lean-independent-row.log) · [复现入口](lean/replay_row18420.py) · [组合对象与信任边界复核](verification/row18420-review.md)
