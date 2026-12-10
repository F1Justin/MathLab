# 奇剩余域的范数一旋转谱界

设 \(L/F_v\) 是局部域的未分歧二次扩张，剩余域大小分别为 \(q^2,q\)，其中 \(q\) 为奇数。取公共素元 \(\pi\)，记 \(U=\{u\in L:u\bar u=1\}\)，用 \(du\) 表示其归一 Haar 概率。令 \(\psi\) 是 \(F_v\) 上导子为 \(\mathcal O_{F_v}\) 的加法角色，并定义

\[
I(b)=\int_U\psi\bigl(\operatorname{Tr}_{L/F_v}(bu)\bigr)\,du.
\]

若 \(b\in\mathcal O_L\)，则 \(I(b)=1\)。若 \(v(b)=-m<0\)，则

\[
\begin{aligned}
 I(B/\pi)&=-\frac{1}{q+1}\sum_{t\in\mathbb F_q^\times}
             \psi_0\bigl(t+\overline{N(B)}/t\bigr), &&m=1,\\
 |I(b)|&\le \frac{2}{(q+1)q^{\lfloor m/2\rfloor-1}}, &&m\ge2.
\end{aligned}
\]

这里 \(B\in\mathcal O_L^\times\)，\(\psi_0(t)=\psi(\widetilde t/\pi)\)，\(\overline{N(B)}\) 是范数的剩余值。特别地，任意 \(b\) 都有 \(I(b)\ge -2\sqrt q/(q+1)\)。导子一是有限范数图的经典 Kloosterman 算式，深导子界只需要单位圆群的同余层。 [有限域谱与 Weil 界](https://doi.org/10.1016/0377-0427(95)00261-8)

对 \(m=1\)，令 \(a=\overline{N(B)}\ne0\)。让剩余像 \(\operatorname{red}(B)u\) 跑遍范数为 \(a\) 的点。迹为 \(t\)、范数为 \(a\) 的点数是 \(1-\eta(t^2-4a)\)，其中 \(\eta\) 是二次特征并在零处取零。这是因为判别式为非平方时，\(X^2-tX+a\) 的两个根由 Frobenius 互换，判别式为非零平方时两根都在底域，只有重根能在底域同时实现该迹与范数。另一方面，\(x+a/x=t\) 在底域有 \(1+\eta(t^2-4a)\) 个解。乘 \(\psi_0(t)\) 后对 \(t\) 求和，常数项和为零，得到负号和所述公式。

对 \(m\ge2\)，写 \(b=B/\pi^m\)，令 \(k=\lceil m/2\rceil\)、\(r=m-k\)。取一个反共轭单位 \(\tau\in\mathcal O_L^\times\)，使 \(\mathcal O_L=\mathcal O_{F_v}\oplus\tau\mathcal O_{F_v}\)。它可由剩余扩张中任一非零的迹零元素提升获得。记 \(U_j=\{u\in U:u\equiv1\pmod{\pi^j}\}\)。模 \(\pi^m\)，群 \(U_k\) 的所有元素是 \(1+\pi^k\tau s\)，其中 \(s\) 跑遍 \(\mathcal O_{F_v}/\pi^r\)。必要性来自范数展开，充分性由 \((1+\pi^k\tau s/2)/(1-\pi^k\tau s/2)\) 给出。对 \(uU_k\) 积分时，有限加法角色正交性留下的必要条件是

\[
\operatorname{Tr}(Bu\tau)\equiv0\pmod{\pi^r}
\qquad\Longleftrightarrow\qquad
u^2\equiv\bar B/B\pmod{\pi^r}.
\]

右式在 \(U/U_r\) 中至多有两个解，任意两解之比平方等于一，而奇特征下平方等于一的同余类只有 \(\pm1\)。剩余范数一群大小为 \(q+1\)，它的所有元素由 \(a/\bar a\) 的剩余像给出。每个 \(U_j/U_{j+1}\) 有 \(q\) 个元素，故留下的 \(U_k\) 陪集比例至多 \(2/[(q+1)q^{r-1}]\)，其余积分为零。\(I(b)\) 为实数，因为 \(-1\in U\)。

## 固定数域上的推论

取 CM 数域 \(K/F\)。全局单位旋转群 \(U_K=\{u\in K:u\bar u=1\}\) 在任一有限组局部范数一群的乘积中稠密。取反共轭 \(\tau\in K^\times\)，用 \((1+\tau t)/(1-\tau t)\) 参数化各个局部群中除 \(-1\) 外的元素，再对 \(t\in F\) 应用弱逼近。

考虑 \(D_K=\widehat{K_{\mathrm{disc}}}\) 上一个 \(U_K\)-不变概率，假设角色可写成有限个有限地方的连续加法角色的乘积，允许这些地方依角色而变。固定有效地方后，弱逼近使参数到 \(D_K\) 的映射单射，故可在局部参数上回拉概率。每个像是可数个紧集之并，按有效地方划分成可测不变集。在分裂地方，局部旋转 \((\pi,\pi^{-1})\) 平移两个非零参数的估值。若一个非零参数的某个估值层有正概率，其所有整数平移都有同样概率，因此分裂地方的参数几乎处处为零。

若所有允许的未分裂地方都未分歧且剩余域为奇数，设 \(\beta=\sup_v 2\sqrt{q_v}/(q_v+1)\)。由局部稠密性和概率不变性可在每个有效有限组上对全部局部范数一群平均。单位方向的系数成为各地方的 \(I(b_v)\) 之积，每个因子为实数，位于 \([-\beta,1]\)。若积为负，至少一个负因子的绝对值不超过 \(\beta\)，因此全局平均的单位方向系数至少为 \(-\beta\)。有限地方混合不改变这个界。Haar 概率在每个非零位移的系数是零，也可混入。

可以在显式实二次域上令 \(\beta\) 任意小。给定 \(B\ge3\)，取 \(d=8\prod_{3\le p\le B}p-1\)，积跑遍奇素数，再取 \(F=\mathbb Q(\sqrt d)\)、\(K=F(i)\)。对每个 \(p\le B\)，\(-d\) 在 \(\mathbb Q_p\) 中是平方，所以 \(F\) 的每个相应完备化都含 \(i\)。在其余地方，\(K/F\) 由 \(\mathbb Q(i)/\mathbb Q\) 的未分歧或分裂局部扩张作基变换得到，因此每个未分裂地方都未分歧且 \(q_v>B\)。于是上述有限地方谱的所有单位系数都大于 \(-2/\sqrt B\)。 [固定数域上的非连续谱例子](finite-rotation-rigidity.md)

这给出五染转移的一条定量条件。若 \(K\) 的某个真五染经等距平均后，五个色指标的非连续谱都属于上述有限地方混合和 Haar 部分，令 \(p_j\) 为指标在通常连续平移因子上的投影。它是条件期望，故 \(p_j\ge0\)、\(\sum_jp_j=1\)。连续因子的平移延拓到实平面后有联合可测的软标签。\(U_K\) 在通常单位圆上稠密，所以这些软标签的二点相关在每个实单位方向都相等。取已知存在的一个有限非五染单位图，每个点独立按软标签取色，边坏次数期望至少一。平移和方向不变性保证各条单位边的期望相等，故单边软坏率至少 \(\delta>0\)，可取该有限图边数的倒数。五个非连续部分的谱质量之和等于 \(1-\sum_j\|p_j\|_2^2\le4/5\)。真五染的单位同色率为零，故必须有 \(\delta\le4\beta/5\)。对足够大的 \(B\)，这个不等式排除了具有所述谱支撑的五染。一般不变谱的这项支撑性质仍待处理。 [连续因子和条件期望](https://raw.githubusercontent.com/openai/math/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-Euclidean-plane-is-not-five-colorable-September-23-2026/build/sections/transfer.tex) · [有限见证给出的正坏率](https://raw.githubusercontent.com/openai/math/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-Euclidean-plane-is-not-five-colorable-September-23-2026/build/sections/introduction.tex)
