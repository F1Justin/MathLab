# 六色单位距离图的七边形模提升

对每个整数 $m\ge10$，连通的反射七边形模 $Q_m$ 子图只要最小度至少五、顶点数小于 $20m/7-1$，就能逐边保持原标签提升到平面。若这一范围内的子图不能五染，其极小非五染顶点核给出恰需六色的显式平面单位距离图。这样的候选核仍待构造。[证明和坐标恢复](winding-transfer.md)

加强后的提升范围为 $N<(26m-10)/9$。整个反射七边形模另有显式严格向量 $19/5$ 染色，给每个有限候选补图的 Lovász $\vartheta$ 同一个上界。[加强提升证明](second-layer-transfer.md) · [向量染色证书](strict-vector-colouring.md)

六色候选在每个三角纤维方向的交互图都必须含平均度至少 $21/4$ 的子图。[纤维密度定理](fibre-density.md)

535 点组合种子的七辐接口全部可五染扩张。增加跨边后，得到 1693 点拼接。复算确认它恰需五色，并已保留全部单位边与五染的独立核验入口。[构造与证书](finite-seed-amalgams.md)

反射七边形局部化模的可加色数恰为八。沿单位方向复制得到每层 1154 点的精确条带，两层已证五色，三层有逐边核验的六染。[可加极值](localized-additive-eight.md) · [条带与精确转移](line-strip.md)

第二分母层的最小可加色群阶也是八，已有 643 点普通恰五色而可加恰八色的有限例子。1693 点拼接任意添加至多三个局部化模点后仍恰需五色。任意单点扩张中，每个相距二的端点对均可分别同色和异色。[第二层极值](second-layer-additive-minimum.md) · [至多三点扩张](three-point-extension-closure.md) · [单点扩张中的终端](one-point-terminal-closure.md)

连续单位方向层的最小可加色群阶，按层数 $1,2,3,4,\ge5$ 依次为 $3,4,6,6,8$。两层含一个 420 点的普通四色图，三染排除只用三角棱柱和短闭步。[方向层分类和坐标构造](direction-intervals.md)

平衡纤维三角首次在第三分母层出现非零闭合差。第二分母层仍有 $21/4$ 的交互密度下界，整个局部化模有 $36/7$ 的下界。三层条带已缩至等价的 3439 点五核。两份双层五染在全部 480 种固定拼接中均不可扩张，三层的普通五染仍待判定。[平衡三角分类](localized-fibre-triangles.md) · [三层缩点和限制类](strip-structural-reductions.md)

此前记录的 25 个外层禁色核都已用单色传播或三角形的名单条件独立验证。中层公式可接左右名单求解，逐核验证不可满足证明或逐边验证全图配色。[名单传播](strip-list-propagation.md) · [双侧搜索和证书复验](strip-certified-search.md)

三层条带已有 3402 点的真五染诱导子图。五点外层名单的全部局部障碍也已分类，给出进一步的中层必要公式。[3402 点配色](strip-partial-five.md) · [五点名单判据](strip-five-point-lists.md)

模二方向合并后三类恰给出有限域双曲线，排除了任意二周期五染。长度二方向另有全参数分类。若能构造一个相距二而在所有五染中固定同色或异色的有限单位距离组件，就能得到恰需六色的图。该组件尚待取得。[模二谱](mod-two-hyperbola.md) · [长度二方向](length-two-directions.md) · [双向构造](distance-two-terminal-dichotomy.md)

[逐项结果](verification/results.jsonl) · [整数局部证书](verification/unit-distance-exact.log)

任意两点扩张中，长度二的端点对只要包含一个新增点，同色与异色均由真五染实现。任意单点扩张中，指定的任意不同两点可取异色。分母估值给出长度二悬接的锐利增量 6 与 3。 [两点扩张](single-new-double-extension.md) · [任意点对的异色](one-extension-all-distinct.md) · [锐利分母界](mixed-distance-layer.md)

1693 点拼接任意添加至多两个局部化模点后，每个相距二的端点对都允许同色和异色的真五染。两个端点均为旧点的最后一类，由 699 份真五染闭合。 [完整定理](two-point-terminal-closure.md) · [复验收据](verification/unit-all-double-extension-kanako.log)

三点扩张中的长度二强制终端进一步缩到第三分母层。若强制终端必须位于更高分母层，则可归约为两点扩张在显式有限距离集合上的强制同色组件。 [范围与归约](triple-terminal-layer-cutoff.md) · [几何复验](verification/triple-terminal-layer-kanako.log)

有限轮转检验无法替代全代数旋转的谱刚性。任意给定有限旋转表和位移表，都存在野生旋转不变谱使这些位移的相关恰为一。在七边形模有限谱类中，单位步系数的最小值是 \(-13/63\)，另有一份真八染在连续投影后产生单位边正相关。 [谱障碍](finite-rotation-rigidity.md) · [整数复核](verification/finite-rotation-rigidity-kanako.log)

定常真染色能实现固定数域的整条负谱壳层。若一种颜色的密度为 \(m\)，在单位步上连续项为 \(m^2\)，非连续项恰为 \(-m^2\)。高斯有理平面的真二染分别取得 \(1/4\) 与 \(-1/4\)。 [定常染色构造](residue-colouring-stationary-law.md)

已把三环 Moser 名单步骤化为 20 点装置。13 个单位圆端点的五标签预染恰有 640 种不可延拓，且可完整刻画。普通五染仍须由额外单位边强迫出现这种预染。 [坐标和完整名单判据](moser-sector-anchors.md) · [整数区间复算](verification/moser-sector-anchors-kanako.log)

此前三点扩张归约到的 21 个平方距离全部通过。1693 点拼接任意加至多两点后，这些距离的指定端点可以异色。于是只需在第三分母层内寻找至多三点的长度二组件。 [证明](reduced-terminal-distances.md) · [精确复验](verification/reduced-terminal-distances-kanako.log)

1693 点拼接的任意至多两点扩张中，只要指定点对包含新点，就存在使它异色的五染，端点距离任意。 [证明](new-endpoint-inequality.md) · [精确复验](verification/new-endpoint-inequality-kanako.log)

当两个新增点相距一时，1693 点拼接的任意端点对均能异色，端点距离不限。700 份真五染覆盖 18,432 条需要检查的附件边。 [证明与补充见证](adjacent-attachment-inequality.md) · [精确复验](verification/adjacent-attachment-inequality-kanako.log)

三点扩张的任一新增长度二端点若总度至多一，两端均可同色或异色。证书核对了 9052 个第二分母层楔，排除全部低度分支。 [证明](low-degree-terminal-wedges.md) · [精确复验](verification/low-degree-terminal-wedges-kanako.log)

三点扩张中，若新增长度二端点恰有两个单位邻点且两邻点均旧，则它与另一端点可同色也可异色。因而剩余的度二分支必含新增点之间的单位边。 [证明](two-old-neighbour-wedges.md) · [精确复验](verification/two-old-neighbour-wedges-kanako.log)

在 1693 点拼接底图的任意三个连通新增模点中，两个旧端点相距二时，两种颜色关系均可实现。用 802 份逐边核验的底图五染，完成 186587 条路径、8460 个三角形和 237 对旧端点的无求解器复算。 [证明](connected-triple-terminals.md) · [Kanako 回执](verification/connected-triple-terminals-kanako.log)

断开的三点扩张也已闭合旧端点异色。结合连通分支和删点归约，在这个 1693 点底图的任意至多三点局部扩张中，两旧端点相距二就总有使两者异色的五染。断开构型的同色关系仍有待判定的组合。 [证明](disconnected-triple-terminals.md) · [纯证书复算](verification/disconnected-unequal-kanako.log)

有限阿贝尔 Cayley 图能单射保持全部单位边，恰当且仅当各反向步对应的循环子群构成直积。每种可实现的图都有忠实代数坐标，色数至多三。另归档两条各新增 36 点的精确五染轨迹及 23 份新增同色底模。 [几何分类](finite-abelian-cayley-embeddings.md) · [扩张轨迹](augmentation-trajectories.md) · [共享底模](shared-terminal-witnesses.md)

对三元 Cayley 图，即使允许非邻顶点重合，保留全部平面单位边也等价于线性三染。一般有限阿贝尔 Cayley 图若步阶仅为 2、3、4，则保单位边映射等价于普通三染，纯二、四阶时等价于二染。短环形式方向的证明也给出一般图的有理循环空间判据。 [三元线性定理](ternary-cayley-plane-homomorphisms.md) · [短环推广](short-cycle-cayley-homomorphisms.md)

第二轮共享求解留下 49 份新底图五染。874 份底模的无求解器全量遍历把断开三点的旧端点同色缺口降至 5721 个，其中独立三点 5458 个，单边加孤点 263 个。 [两轮回执与证书](shared-terminal-witnesses.md)

加入至多两个新增局部化模点后，底图扩张中每对不同点都能在某份五染中异色，端点距离不限。精确检查闭合全部 1432278 对旧端点的最后分支。第三轮 922 份五染的断开三点同色复算只留下 594 个待补组合。 [任意双点定理](old-pair-disconnected-double.md) · [第三轮回执](shared-terminal-witnesses.md)

分类七边形模各分母层中全部 \(3^{m/2}\) 长度的位移，导出 \(\sqrt3\) 的 294 个精确方向，并独立复核 De Neve 等人的 33 点双距离六色图。1693 点底图的 454 对 \(\sqrt3\) 端点都可同色，故这个底图内没有强制异色组件。 [方向分类与证书](sqrt-three-directions.md)

在任意至多三点局部化扩张中，所有相距二的两个旧端点都可同色，也可异色。984 份底模的无求解器全量回放为零缺口。任意单点扩张中的 \(\sqrt3\) 端点也都有同色与异色见证。 [三点完整定理](three-old-terminals-complete.md) · [根号三单点定理](sqrt-three-directions.md)

长度二的两个终端和它们的中点均为新增点时，两种端点关系都能实现。度数归约后的 31503 条路径全部由经过逐边核验的底图五染覆盖。 [证明](new-terminal-midpoints.md) · [复算](verification/new-terminal-midpoints-kanako.log)

1693 点底图的任意至多三点局部化模扩张中，每个相距 2 的点对在普通五染中均可同色、也可异色。新增终端的九类剩余几何位置至此闭合。在这个底图及局部化模中，长度二强制组件至少需要四个新增点。 [全三点定理](three-point-terminal-closure.md) · [断开核验](verification/disconnected-new-terminals-kanako.log) · [连通核验](verification/connected-new-terminals-kanako.log)

反射给出新的三端充分条件。若原组件的任意五染一旦让 \(u,v\) 同色就也迫使 \(w\) 同色，且固定端点对的等距变换让 \(w\) 与像点相距一，则两份组件并合后强制 \(u,v\) 异色。长度二和 \(\sqrt3\) 都有精确模坐标判据，可分别接入现有双距离见证。 [三端引理](reflection-three-terminal-lemma.md)

对任意 \(h\ge1\)，分母层 \(M_{h+1}\) 外的任意平面点在 \(M_h\) 中至多有 \(2h+1\) 个单位邻点，且 43 上方的素位为每个 \(h\) 给出等号坐标。对 \(h=2\)，三接触只可能来自一对直径端点，或来自 \(\delta,\delta^2\) 型有限旋转圆弧。 [分母层外接触锐界](outside-layer-contact-bound.md)

1693 点底图加入任意至多三个平面点仍恰需五色。任一相距二的旧点对仍可分别同色和异色。两种独立精确算法给出相同的十四个 \(M_3\) 外三接触圆心，它们各恰有三个旧邻点，与模块内部候选无混合单位边。 [全平面三点定理](planar-three-point-closure.md)

任意复共轭稳定的坐标域中，若域内诱导子图能五染，则顶点极小的非五染扩张至少需要七个域外点。六染的对应下限为十。域外最小度三、四的几何门槛分别是六、九；六点三棱柱若每点有两个域内接点，则六点属于同一个二次扩张。 [域外点下限与取等几何](field-escape-degree-bound.md)

对 1693 点底图，任意至多七个新增平面点所得非五染图，删去所有数域 \(K=\mathbb Q(e^{i\pi/21})\) 外新增点后仍非五染。一般七域外临界构型只能是 Moser 轴，七个域外点都需接两个域内点，其二次域分支由 \(\sqrt{33}\) 决定。底图所有模十一候选弦均相切，从而排除外部七点分支。 [七点 Moser 归约与复算](seven-outside-moser-reduction.md)

两张旧点对反射拼接分别有 3133 点和 3135 点，均已独立重建完整单位边并核验显式六染。两图的普通五染与等色五染判定仍开放。 [精确坐标与六染](reflected-seed-amalgam-candidates.md)

对固定 1693 点底图，\(K\setminus M_3\) 中恰有 6368 个两接触点与 14 个三接触点。公开了全体精确坐标与邻点表。证明由 16 个全分裂素数的平方剩余筛及 12 个整数迹的准确反演组成。 [双接触分类](double-contact-field-classification.md)

1693 点底图的任意至多四点平面扩张若不能五染，删去 \(M_3\) 外新增点后仍不能五染。精确排除全部含外点的最小度五候选，纯 \(M_3\) 的四点情形另待判定。 [四点分母层归约](planar-four-point-reduction.md)

任意平面四点扩张只要有一个新增点至多接触两个旧点，就仍可五染。纯 \(M_3\) 的两接触星心分支精确检查 111,306 个总度合格构型，全部有显式底模延拓。 [两接触星心定理](local-four-star-centres.md)

在 1693 点底图上任加至多四个彼此无单位边的平面点，扩张恰需五色。四点分母层归约后，反向底模位列穷尽 2744 个高接触位置的独立四点覆盖，结果零缺口。 [独立四点全平面定理](independent-four-attachments.md)

若四个新增平面点的诱导单位图连通，1693 点底图的扩张恰需五色。四点归约与低旧度闭合后，2,528,677 个最小度合格构型全部有底图五染延拓。 [连通四点全平面定理](connected-four-plane-attachments.md)

1693 点底图任加至多四个平面点仍恰需五色。此前层归约和星心、连通、独立三类结果，加上四个不连通有边分支的零缺口复算，穷尽了全部构型。由这个底图构造非五染扩张至少需要五个新增点。 [全平面四点定理](planar-four-point-closure.md)

对任意固定底图及允许的底图五染，至多十个新增点的极小延拓障碍可由单位圆交点逐层有限搜索，至多七层。1693 点底图五点搜索已具体缩为 38,059 个至少二接触的位，以及叶子几何限定的一接触中心。 [十点有限化和五点搜索域](small-extensions-circle-intersections.md)

对旧端点 980、1006 和指定的三个独立新增点，任意与三点都无单位边的第四个平面点仍允许旧端点同色。两批正向模型合为 114 份不同底图五染，无求解器逐边复核覆盖全部 285 个难例。 [指定三点的四点端点定理](pinned-four-terminal-closure.md)

1693 点七边形底图加入一个只有一个旧邻点的中心及四个独立叶点，所得图仍恰需五色。精确数域归约后，984 份已核验五染覆盖全部 57,197 个非平凡星形构型。 [证明与守卫复算](five-point-single-old-star.md)

1693 点底图的任意五点平面扩张，只要某个新增点的旧单位邻点数至多一，所得图恰需五色。四个有边叶形均已穷尽，与独立叶形合计核完 135,913 个构型。五点非五染搜索因此全部落在已认证的 38,059 个至少两旧接触位置。 [一旧邻点全闭合](five-point-single-old-closure.md)

五点平面非五染扩张若存在，五个新增点必全在 \(M_3\)，各有至少两个旧单位邻点。非局部的完整阈值搜索只剩七组构型，皆有五染。待查位置池因此缩为 31,677 个精确局部点。 [五点第三分母层定理](planar-five-point-reduction.md)

固定三个独立附件后，再加入任意至多两个与它们及彼此均无单位边的平面点，旧端点 980、1006 仍可同色。115 份专用五染覆盖了全部 3,682,947 个非平凡点对，最紧点对仍有 14 份见证。 [固定三点的五点端点定理](pinned-five-terminal-closure.md)

固定三点后，再加与这三点无单位边的任何一对平面点，旧端点 980、1006 仍可同色。新增两点自身相邻的分支精确核完 18,121 条边，最紧一条仍有 17 份见证。 [有边附件定理](pinned-adjacent-terminal-closure.md)

固定三个原附件后，任意再加至多两个平面点，仍有真实五染使旧端点 980、1006 同色。含固定边的最后三支核完 35 个单点、375 个相邻对、95,528 个非相邻对。 [固定三点后的任意两点定理](pinned-five-unrestricted-terminal-closure.md)

五个独立新增点的增量选择搜索已固定运行回执。935 个极小阻断列中启用 108 列后选择求解返回 UNKNOWN，本轮无正式候选。 [限时搜索记录](independent-five-lazy-search.md)

若新增图断开，且某个新增点至多有两个旧邻点，任意五点平面扩张仍恰需五色。111,306 个四点分量的见证集均不能被任何合格孤点阻断。 [两旧邻点的断开支闭合](five-point-disconnected-two-old-closure.md)

构造一个 4437 点、33,226 条精确单位边的七边形高接触扩张，给出逐边核验的显式六染。底图保证色数至少五，完整五染限时搜索返回 UNKNOWN。 [精确坐标、六染及求解回执](dense-seed-4437.md)

固定 1693 点种子，在平面任加五点且其中至少一点与种子有至多两条单位边时，所得图恰需五色。连通分支用 984 个逐边核验的种子着色覆盖 3,741,759 个带星心的精确构型，连同已证断开分支完成全局归约。尚待检验的五点阻碍全在 11,832 个种子接触位置。 [五点三接触归约](five-point-three-old-reduction.md)

删除 4437 点图的全部新增点内部边后，五色松弛在限时内返回 UNKNOWN。本次回放保存精确删除范围与冲突计数，并给出若找到松弛五着色就能延拓任意独立新增点的归约。 [松弛回放](dense-seed-edge-relaxation.md)

固定任意底图的 \(k\) 染，若新增单位图二分且每点最多有 \(k-2\) 个旧邻，则五个新增点必可延拓。六点阈值可达，唯一可能的障碍形状为 \(\Theta_{1,3,3}\)，其全部失败名单有显式刻画和有理单位距离实现。 [锐利二名单延拓](bipartite-two-list-attachments.md)

奇剩余域上未分歧二次扩张的局部范数一平均，在导子一恰为归一负 Kloosterman 和。深导子由同余陪集给出统一衰减。显式 CM 数域族可使有限地方混合的负谱下界趋零，并给出有明确谱支撑假设的五色转移。 [局部范数旋转谱](local-norm-rotation-spectrum.md)

任意至多五个平面新增点若每点对种子最多有三条单位边，扩张必恰需五色。若新增图二分可放宽至六点。另逐对证实 1693 点种子的 1,422,096 个非邻旧点对均可取同色，结合既有异色证书给出两种关系。 [名单延拓与旧对](three-old-list-flexibility.md)

固定 1693 点种子，任意断开的五点平面扩张若有一个新增点至多三条旧单位边，必仍需五色。潜在断开五点障碍只余 5426 个四旧接触起的位置。 [三旧接触的断开闭合](five-point-disconnected-three-old-closure.md)

归档 4437 图的逐个加入高接触中心搜索。前六步的独立附件松弛得到真五染，活动中心到 54 个时限时 UNKNOWN，保存活动集合、六份新底染和原始回执。 [增量搜索记录](dense-seed-incremental-search.md)

把 4437 点候选的 54 个活动位置全部加入种子，并保留新增点之间的九条单位边，得 1747 点真诱导图。完整 10,693 条边已有逐边核验的五染，因此此候选恰需五色。 [1747 点图与配色证书](dense-active-1747.md)

1747 点图增添 196 个位置，得到 1943 点、12,468 条完整单位边的真五染。四次缩批前的未决活动集合也已保留。 [1943 点图与证书](dense-induced-1943.md)

从固定 1943 点真五染精确延拓，取得 3942 点、27,689 条完整单位边的真五染。对同一配色，余下 495 个位置均已被邻点用尽五色。 [3942 点图和五染](dense-induced-3942.md)

五点扩张若包含旧度至多三的点，且新增图的最大度至多二，必仍恰需五色。两条未闭形状已由 15,053,454 个两臂候选和 34,221 个实际无弦五圈的完整复算排除。 [五点路径与五圈](five-point-mixed-degree-two-closure.md)

以 3942 点五染为试探相位在实际 4437 点图逐次撤销固定色。最终固定色集为空，限时状态仍为 UNPINNED_UNKNOWN，完整过程按原结果保存。 [逐次解锁回执](dense-release-search.md)

混合五点扩张的四个新增邻点若围绕一个恰三旧接触的星心，238,144 个真构型全部有五染。 [四邻星心闭合](five-point-three-old-four-neighbours.md)

五点新增度最大为三时，代表三星心有恰三个旧邻点、第五点接两片星叶的 391,435 个真构型全部五染。 [双叶闭合](five-point-three-old-two-shared.md)

最后的三旧代表三星心单叶分支也已闭合。连同前两支，若五点极小阻碍含三旧接触点，则所有最大新增度点都必须各至少有四个旧邻点。 [单叶与三旧星心闭合](five-point-three-old-one-shared.md)

混合五点扩张若含旧度三点且新增最大度为四，现已全部排除。高旧度星心的 243,321 个精确真构型都找到五染，与此前三旧星心一起闭合全支。 [混合四邻闭合](five-point-mixed-four-neighbours-closure.md)

五点混合扩张中度三代表星心的非邻点若接两片星叶，最新 576,841 个高旧度星心构型均五染，连同低旧度星心覆盖全部双叶构型。 [混合双叶闭合](five-point-mixed-two-shared-closure.md)
