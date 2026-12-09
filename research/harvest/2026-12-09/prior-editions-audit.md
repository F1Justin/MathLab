# 既有待补发稿件的数学复核

本次 AI 数学复核阅读原稿、对照先行文献并检查关键推导，采用既有证书和 Lean 记录。三个校订稿执行两轮 pdfLaTeX 和逐页审阅。整套数学复算未在本机重跑。

## Singleton completion after adjoining one prime

| 陈述 | 数学与优先权检查 |
| --- | --- |
| 三素数网格上，线自由的非空均衡子集有阶梯正规形，块数 $2\le k\le p$ | 消去最高坐标幂给出切片差的可加分解。完整线禁令排除单坐标非零差，余下两份整差宽度均为一。参考切片的二值条件给出两条反向嵌套链，第三轴线自由确定基片。Korec 只分类可补全的不可约系统。 |
| 基底补全当且仅当 $k=2$ | 三种线方向均必须出现，相交禁令给出互补坐标和两个对角盒。可补全的线自由单点集合给出不可约覆盖系，故本结论等价于 Korec (1985) 定理 1(iii)，pp. 77–78。 |
| 固定块数最小值 $M_k=(k-1)pq-\binom{k}{2}(p+q-r)$ | 分别极小化三轴上的多重线性函数，把增量集中在各轴一个标签上。三个线计数和为 $k-1+kT$，最小乘积权重为 $(p-k)(q-k)$，给出原稿等号标签。Korec 定理 2(2.5)，pp. 79–80，已有 $M_2=(p-1)(q-1)+(r-1)$，$k\ge3$ 属于不同的未补全集。 |
| 新素数轴一层保留单点集，补全当且仅当 $k\le4$ | 限制与满射拉回使得双新层和单位块模型等价。$k=3,4$ 的铺法满足 $U_1=U_0\sqcup R$。对 $k=5$ 用三族可用基底线判据先推出必选垂线，余下两分支强迫线列在稿件中。有既存整数与 Lean 有限证书。更大 $k$ 限制到五块。$p\ge5$ 时最小未补全基底集为 $M_5=4pq-10p-10q+10r$。 |

原稿所说 1985 全文未找到已经失效。校订版 v1.0.1 保留定理、证明和复现 ZIP，改正文献归属。馆藏扫描只用于阅读，未进入发行包。

[Korec 1985 原文](https://gdz.sub.uni-goettingen.de/download/pdf/PPN312901348_46-47/LOG_0011.pdf) · [Korec 1984 概览](https://dml.cz/handle/10338.dmlcz/106311) · [Lam–Leung 消失和](https://arxiv.org/abs/math/9511209) · [Schnabel 素数分裂](https://arxiv.org/abs/1402.3957)

## Exact covering deficits and exclusive residue classes for divisor families

- 定理 1 的周期为 $3^hqr$，$q,r\ge5$ 是不同素数，$h\ge1$。三层截断的额外成本是 $0,3,12$，每后续一层乘三。原稿将活叶覆盖还原成两轴并集，并提供独立整数 DP 和显式达到。结论已见 Hexagon v1。
- 定理 2 的模数组成除数闭非平凡族。模 $p$ 和所有 $pq$ 强制占用不同首位。出现 $p^2$ 时另需逃逸位。各支持集合的循环使两个相交而相容的支持只能相等，终止位又确定指数。其最优性沿 Shearer 的正性比值论证。
- 定理 3 先在每活叶分离相交的外素数支持。彩色标记只处理祖先前缀冲突，至多用 $m+hi$ 个码字，所列素数范围均满足容量且至少一轴有余位。基线余项计数分成纯前缀重合、死亡叶和活叶重叠。高度 3、4 的下界只在最小外素数分别达到 37、151 时使用。高度 1、2 在 $p,q,r=5,7,11$ 时给出 $u(1155)=300$、$u(3465)=597$。
- 定理 4 在 $N=3p_1p_2p_3p_4$ 且 $5\le p_1<p_2<p_3<p_4$ 时把所有非空外支持分给两个活分支。固定单元的分配后，双元分配的任一偏离多花至少二，唯一其余的互补双元收益至多一。比较孤立最小指标与 $14\mid23$，奇偶性排除等号。两组素数 $(5,7,11,13)$ 和 $(11,13,17,19)$ 分属两支，额外量分别为 117、418。

McNew–Setty 的密度框架和 Schroeder 的排斥情形不涵盖这些强制重叠的精确最优值。保留 Öztürk 已有数值或下界的归属与范围。v2.0.0 的 TeX 误输出 Markdown 标题，暂存 v2.0.1 改为正式节标题。研究结果仍属 Hexagon 2611.01337 和 Zenodo 24644420 的同一作品。

[McNew–Setty](https://doi.org/10.1090/mcom/4209) · [Schroeder](https://michaelschroeder.ai/research/Erdos278/companion) · [Gokalp](https://doi.org/10.5281/zenodo.24587641) · [Erdős–Selfridge 目录](https://www.erdosproblems.com/7) · [Hexagon v1](https://hexagonmath.org/2611.01337v1)

## Support width in symmetric Wiener–Turán approximation

| 结果 | 数学核对 |
| --- | --- |
| 共格极点定律 | 单位圆上的每个紧偶根 $G$ 零点由非负平方和迫使各输入窗同阶消去，故边缘比 $Q/G$ 剩余极点高度正。沿小复条带确定平方根符号，平滑乘子抹掉实零点邻域并保留非圆周极点。短尾块 Vandermonde 排除偶然相消。上界截断解析边缘，局部修补覆盖，并用能量盈余精确补足成本。 |
| 两格指数损失 | 复频线上定号把近平方误差传回平滑窗。交替尾系数的非零常数量级由 beta 积分给出。物理自相关非负限制连续矩，二项差分给出指数小上界，在单位圆内传播后与已知系数矛盾。保持限定最优约束指数开放。 |
| Pell 障碍 | 负 Pell 单元的分母比值小于六。两 sinc 因子近碰撞时在半径 $\delta/(4\sqrt2)$ 的小圆内恰有一个简单零。检查 Rouché 常数及由高度 $O(1/q)$ 和周界下界 $\Omega(q^{-4})$ 到任意宽度的换算。截断平滑和丢番图分离对频率块求和得到 $O(w^{-4})$，该上界允许变号且只控制自相关。 |
| 规范 ramp 附带下界 | Akwei 提议的稳定性估计加奇重零点障碍给出单偶类的对数下界。Akwei–Williams 已在有限类得到在先对数阶。后续规范偶根稿解决另一个输入的幅度、损失和修补问题，引用而未包含前三组固定轮廓定理。 |

Ehm–Gneiting–Richards 给出紧支撑偶卷积根的经典零点判据。Akwei–Williams 公共版本 API 当次只列 v05，Carter–O’Bryant–Tao 在 arXiv 列 v1。Akwei 的外部 FLINT 核验针对已发行的有限带符号见证。暂存 WT PDF 与 GitHub v1.0.0 逐字节相同。

[Ehm–Gneiting–Richards](https://doi.org/10.1090/S0002-9947-04-03502-0) · [Akwei–Williams](https://zenodo.org/api/records/24326518/versions) · [Carter–O’Bryant–Tao](https://arxiv.org/abs/2610.36207) · [原议题及独立核验](https://github.com/FromAriel/mathis-sidon-frontier/issues/1) · [规范偶根](https://hexagonmath.org/2612.00307v1)
