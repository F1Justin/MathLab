# 有限旋转截取无法保留野生谱刚性

任给全代数平面的有限旋转表和有限位移表，都存在一个野生角色概率律，对表中每个旋转不变，在每个指定的位移处傅里叶系数恰为 \(1\)。在反射七边形模 \(O[1/7]\) 上，即使要求对该模的**全部**单位旋转不变，模二野生角色律在所有单位方向上的系数仍可取到 \(-13/63\)。该模上的一份真八染也会在连续投影后出现严格正的单位边同色相关。

## 全代数平面上的有限旋转约束

对 \(L\subset\mathbb C\)，记 \(D_L=\widehat{L_{\mathrm{disc}}}\) 为加法角色群， \(C_L\) 为对通常复平面拓扑连续的角色。令 \(u\) 作用为 \((u\chi)(z)=\chi(uz)\)。称概率律 \(\nu\) 野生，若 \(\nu(C_L)=0\)，记 \(\widehat\nu(z)=\int\chi(z)\,d\nu(\chi)\)。对这里的稠密子群，通常连续角色都延拓到平面，可由实频率表示。

**定理一。** 取 \(E=(\overline{\mathbb Q}\cap\mathbb R)(i)\)、\(U=\{u\in E:|u|=1\}\)。给定任意有限旋转集 \(U_0\subset U\) 和有限位移集 \(A\subset E\)，存在 \(D_E\) 上的野生概率 \(\nu\)，在 \(U_0\) 生成的子群作用下不变，且对所有 \(z\in A\) 有 \(\widehat\nu(z)=1\)。

**证明。** 先取实数域 \(F\subset\mathbb R\)，使 \(L=F(i)\) 包含 \(U_0\cup A\)。例如令 \(F\) 由这些数的实部和虚部生成。在二次扩张 \(L/F\) 中选一个惰性有限素位，且避开 \(A\) 里各数的分母。二次扩张有无穷多个惰性素位，由 Chebotarev 密度定理可知。令 \(v\) 为对应的 \(L\) 上整值赋值，\(\eta\) 为其下方有理素数，\(H_0=\{z\in L:v(z)\ge0\}\)。该素位由复共轭固定。因此

\[
2v(u)=v(u)+v(\bar u)=v(u\bar u)=0\qquad (u\in L,\ |u|=1).
\]

这些单位旋转保持 \(H_0\)。\(H_0\) 在通常拓扑稠密，因为包含实部和虚部均为分母与 \(\eta\) 互素的有理点。故其零化子 \(H_0^\perp\subset D_L\) 中唯一通常连续的角色是平凡角色。又 \(L/H_0\) 无穷，\(\eta^{-n}\) 给出无限多个不同陪集，故其紧对偶 \(H_0^\perp\) 的 Haar 概率 \(\mu_0\) 没有原子，因而是野生律。单位旋转在此零化子上是紧群自同构，故保持 \(\mu_0\)。由角色正交性，

\[
\widehat{\mu_0}(z)={\bf1}_{H_0}(z)\qquad (z\in L).
\]

取一个 \(L\)-线性投影 \(P:E\to L\)，在 \(L\) 上恒等。例如从含 \(1\) 的 \(L\)-基中取 \(1\) 的坐标。角色映射 \(D_L\to D_E\), \(\chi\mapsto\chi\circ P\)，与 \(L\) 内的旋转交换，在每个给定位移处保持角色值。若拉回角色通常连续，则限制到 \(L\) 后也通常连续。因此 \(\mu_0\) 的推前给出所求野生律。∎

同一素位给出负相关的精确版本。令 \(H_1=\{z\in L:v(z)\ge1\}\) 并记剩余域大小为 \(q=[H_0:H_1]\)。\(H_1\) 在通常拓扑稠密，因为包含 \(\eta H_0\)。\(H_0^\perp\) 在 \(H_1^\perp\) 中指数为 \(q\)。设 \(\mu_1\) 是 \(H_1^\perp\) 的 Haar 概率，取其条件于 \(H_1^\perp\setminus H_0^\perp\) 的概率律

\[
\mu_-=\frac{q\mu_1-\mu_0}{q-1},\qquad
\widehat{\mu_-}(z)=\frac{q{\bf1}_{H_1}(z)-{\bf1}_{H_0}(z)}{q-1}.
\]

它也野生，在 \(L\) 的全部单位旋转下不变，且对这些单位步有 \(\widehat{\mu_-}(u)=-1/(q-1)\)。上述正系数构造可视作已有固定数域 \(p\)-adic 非刚性备注的零化子版本。负系数和定理一分别给出取消效应的显式符号以及全代数域内有限旋转测试的精确极限。[Galán 的固定数域备注](https://github.com/decalion89/chromatic-number-of-the-plane/blob/cb660f322dce47a773f347d39818ffc46e6ca72c/notes/six_over_fields.md#L184-L189)

## 有限商给出的旋转轨道

**定理二。** 设 \(R\subset\mathbb C\) 是通常稠密的含幺子环，\(\pi:R\to Q\) 是到非零有限环的满含幺同态。令 \(V\subset R^\times\) 是任一由模长一元素组成的子群。存在支撑在 \(\widehat{R_{\mathrm{disc}}}\) 上有限多个非连续角色的 \(V\)-不变概率，其傅里叶系数在全部 \(u\in V\) 上相等且为实数，至多 \(-1/(|Q|-1)\)。

对 \(Q\) 的任一非平凡加法角色 \(\chi\)，在其 \(\pi(V)\) 轨道上均匀取角色，再与共轭轨道平均，随后沿 \(\pi\) 拉回。非平凡性在满射拉回和单位乘法下保留，且这些角色均在稠密子群 \(\operatorname{char}(Q)R\) 上为一。因此该概率野生。其在任一 \(u\in V\) 上的傅里叶系数为

\[
a_\chi=\frac1{|\pi(V)|}\sum_{t\in\pi(V)}\operatorname{Re}\chi(t).
\]

\(\pi(V)\) 只含单位，避开零，故对全部加法角色求和得到零。平凡角色贡献 \(1\)，余下 \(|Q|-1\) 个角色中至少一个有 \(a_\chi\le-1/(|Q|-1)\)。若 \(V\) 含 \(-1\)，上述系数在共轭平均前已经为实数，可取单一轨道均匀律。

若 \(R\) 收在某个数域的有限分母环 \(\mathcal O_L[1/N]\) 中，可取任一不在 \(N\) 上方的素位，把模该素位约化限制到 \(R\)，以其像为 \(Q\)。有限组代数单位旋转总能放在这样的稠密 \(R\) 中，加入 \(i,1/2\) 保证通常稠密，再加入各旋转的逆元保证乘法作用可逆。若指定单位步全由这些旋转及其逆元生成，轨道系数在所有指定单位步上同时成立。

## 七边形模上的锐利值和真染色反例

设 \(R=\mathbb Z[\xi,1/7]\)、\(\xi=e^{i\pi/21}\)，全体单位步为 \(V=\delta^{\mathbb Z}\langle\xi\rangle\)。模二商 \(Q\simeq F_{64}^2\)，单位步的像是恰含 \(63\) 点的群 \(S=\{(t,t^{-1}):t\in F_{64}^\times\}\)。用 \(F_{64}=\mathbb F_2[g]/(g^6+g+1)\)。非平凡角色 \(\chi_{a,b}(x,y)=(-1)^{\operatorname{Tr}(ax+by)}\) 在 \(S\) 的轨道平均，在每个单位步 \(s\in V\) 上都给相同的值，因为 \(\pi(s)S=S\)。[方向分类](../../phase-three/heptagon.md) · [模二商和全谱](mod-two-hyperbola.md)

若 \(a,b\) 中只有一个为零，系数为 \(-1/63\)。若都非零，系数为 \(K(ab)/63\)，其中

\[
K(c)=\sum_{t\ne0}(-1)^{\operatorname{Tr}(t+c/t)}.
\]

取 \(a=1\)、\(b=1+g^3+g^5\)，得 \(K(ab)=-13\)。已有完整整数谱给出 \(K(c)\ge-13\)。任一支撑在模二非平凡角色上的 \(V\)-不变概率是各轨道均匀律的凸组合，因此 \(-13/63\) 在这个明确的谱类中锐利。复算以整数 \(41\) 代表 \(1+g^3+g^5\)，并在每个单位剩余步分别计算该轨道的和。[整数复算](verify-finite-rotation-rigidity.py)

更直接的是从真正的单位边染色得到反例。令 \(c:Q\to(\mathbb F_2)^3\) 为已核验的八染角色，满射，且 \(c(s)\ne0\) 对所有 \(s\in S\) 成立。用均匀的 \(a\in Q,r\in S\) 随机取染色 \(z\mapsto c(a+r\pi(z))\)。得到平移和单位旋转不变的真染色律。对任一色 \(j\)，设 \(f_j\) 为原点色指示函数。在均匀参数空间上，通常连续的平移向量恰是平移不变向量。因为每个 \(2R\) 中的平移都恒等，对稠密 \(2R\) 上的趋近连续性迫使任何平移在该向量上恒等。对 \(a\) 取平均因此给出连续投影 \(p_j\equiv 1/8\)。等式对诱导的染色律也成立，因为每个平移轨道中的每色密度都是 \(1/8\)。取 \(b_j=f_j-p_j\)，对每个单位步 \(s\) 有

\[
\langle f_j,T_s f_j\rangle=0,\qquad
\langle p_j,T_s p_j\rangle=\frac1{64},\qquad
\langle b_j,T_s b_j\rangle=-\frac1{64}.
\]

其中 \(b_j\) 的谱支撑在模二非平凡角色，方差为 \(7/64\)，归一化的谱系数是 \(-1/7\)。这里的正负相关恰好抵消。原稿在正向转移中需要从 \(0=\langle f_j,T_s f_j\rangle\) 推出 \(\langle p_j,T_s p_j\rangle=0\)，而此处投影的结果是 \(1/64\)。[八染角色及矩阵](localized-additive-eight.md) · [OpenAI 命题 4.2 原始转移步骤](https://raw.githubusercontent.com/openai/math/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-Euclidean-plane-is-not-five-colorable-September-23-2026/build/sections/transfer.tex)

## 两篇原稿的有限坐标边界

- OpenAI 定理 2.3 对**全**代数旋转给出野生律等于 Haar，因此每个非零代数位移的谱系数为零。命题 4.2 把这一步用在真染色指标的非连续剩余项。定理一只削弱旋转不变性的要求，点域仍是全 \(E\)，就使系数在任意预先给定的有限测试处可取最大值 \(1\)。定理二及七边形八染进一步给出可能抵消连续项的负值。这限制的是从一般野生性与有限旋转约束直接推出谱消失的论证。染色专属的五标签条件仍可能带来额外约束。[OpenAI 定理 2.3](https://raw.githubusercontent.com/openai/math/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-Euclidean-plane-is-not-five-colorable-September-23-2026/build/sections/spectral.tex)
- 几何端的命题 7.1 从弱可测染色的平滑与极限中选出共同排除两种颜色的连通集。引理 8.8 到命题 8.10 的三环分支已有精确七点 Moser 坐标。决定颜色的是命题 7.1 导出的开域三标签限制，随后再作一次共同平移避开零测集。七点本身无法提供这份标签限制。原稿推论 1.5 回到图紧致性取得有限见证，未给出点表。[连通排除集的提取](https://raw.githubusercontent.com/openai/math/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-Euclidean-plane-is-not-five-colorable-September-23-2026/build/sections/interfaces.tex) · [七点几何证书](https://raw.githubusercontent.com/openai/math/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-Euclidean-plane-is-not-five-colorable-September-23-2026/build/sections/angular.tex)
- Glazer 团队《A unit distance graph of chromatic number 6 with \(<\mathrm{TREE}(3)\) vertices》2026 年 12 月 8 日稿定理 8.1 和 8.3 论证目标算术句 \(\exists u\,I(u)\) 有满足长度界的形式推导。定理 8.5 结合 A2 下降和 A1 解码，给出顶点数、坐标次数和最小多项式高度均 \(<\mathrm{TREE}(3)\) 的普通六色图。定理 8.3(iv) 与 Gate D 逐字区分纸面存在的推导与可运行的对象。公开的 Lean 接口需要一个已经构造且通过 \(\texttt{checkDomain}\) 的闭合 \(\texttt{RWProof}\)，或经 \(\texttt{analyzeCutDAG}\) 检验的具体 \(\texttt{CutDAG}\)，并需要长度界。OpenAI 原始 Lean 的高阶结论没有这个数据类型。公开稿的推论 8.6 已经给出由有界代数数形成的整个有限顶点集，其色数为六或七。取这个集合或枚举其中子集，未从几何论证提取一份具体六色图。[Glazer 团队原稿，公开版 \(\texttt{23e5bff}\)](https://github.com/elliotglazer/hadwiger-nelson-tree3/blob/23e5bff96a96b777d1e3d0c5c208030e264955c0/manuscript/main.pdf) · [Lean 提取接口](https://github.com/elliotglazer/hadwiger-nelson-tree3/blob/23e5bff96a96b777d1e3d0c5c208030e264955c0/closure/protocol_c_lean/ProtocolC/UnconditionalMathlibEndToEnd.lean) · [公开审查范围](https://github.com/elliotglazer/hadwiger-nelson-tree3/blob/23e5bff96a96b777d1e3d0c5c208030e264955c0/RESEARCH_STATUS.md)
