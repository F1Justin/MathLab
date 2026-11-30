# 集合划分的初等证明

逐标签更新只留下每个根间隙内的一侧比较。另一侧由旧列的严格交错自动保证。两种阈值插值有一个精确的二项平均关系。在实际失败的第 18,420 行，前十二阶 Hermite 顺序主子式全为正。

## 逐标签更新

设 \(j=r+1\ge3\)，\(M_{n,p}(t)\) 同时标记所有大小至少 \(j\) 的块和所有完全由 \(p\) 个有资格标签组成的 \(r\) 元块。固定这些标签即可，具体标签无关。其次数和两个端点为

\[
 d(n,p)=\left\lfloor\frac{n+\lfloor p/r\rfloor}{r+1}\right\rfloor,\qquad
 M_{n,0}=P_{n,r+1},\qquad M_{n,n}=P_{n,r}.
\]

若要有 \(k\) 个标记块，其中 \(b\) 个为 \(r\) 元块，至少需要 \((r+1)k-b\) 个标签。用足 \(\lfloor p/r\rfloor\) 个合格的 \(r\) 元块，再取尽可能多的 \(r+1\) 元块即可达到上式。固定一个标签取消资格，按该标签所在的 \(r\) 元块分解，给出

\[
 M_{n,p-1}=M_{n,p}+\binom{p-1}{r-1}(1-t)M_{n-r,p-r}.
\]

当 \(p\ge2r\)，令 \((U,L,D)=(M_{n,p},M_{n-r,p-r},M_{n-2r,p-2r})\)，\(a=\binom{p-1}{r-1}\)，\(b=\binom{p-r-1}{r-1}\)，并写 \(U^*=U+a(1-t)L\)、\(F=L+b(1-t)D\)。假定旧列中 \(D\) 严格交错 \(L\)，\(L\) 严格交错 \(U\)，三者的次数依次增一。

**一侧比较自动成立。** 写 \(L\) 的根为 \(\rho_1<\cdots<\rho_d<0\)。因 \(D/L\) 在 \(\rho_i\) 处的残数为正，\(F/L\) 是非负常数与正残数简单分式之和。它在极点间严格递减，且 \(L(z)/F'(z)<0\) 于 \(F\) 的每个根 \(z\)。若 \(F\) 次数不降，\(F\) 在 \((-\infty,\rho_1)\) 和每个相邻根间隙各有一根。若次数降一，只在每个相邻间隙各有一根。\(U^*\) 在各旧根处的符号等于 \(U\) 的符号，且 \(U^*(0)>0\)。故它在每个相邻间隙和 \((\rho_d,0)\) 各有一根，并在次数不降的情形下多一根落在 \((-\infty,\rho_1)\)。两次更新是否降次一致，因为前后 \(U\) 和 \(L\) 的次数均相差一。按递增顺序记 \(U^*\) 的根为 \(u_i\)、\(F\) 的根为 \(z_i\)。每个 \(z_i<u_{i+1}\) 已由不同间隙确定，只需证同一间隙内 \(u_i<z_i\)。

**一个精确的判据。** 在 \(F(z)=0\) 处，

\[
 L(z)U^*(z)=(1-z)T(z),\qquad T=aL^2-bUD.
\]

结合 \(L(z)F'(z)<0\)，所需符号 \(U^*(z)F'(z)<0\) 当且仅当 \(T(z)>0\)。第五期给出了除法形式 \(UD/L^2<a/b\)。去掉除法后，取 \(W=\operatorname{rem}(F'T,F)\) 并用

\[
 \mathcal B_F(W)(X,Y)=\frac{F(X)W(Y)-W(X)F(Y)}{X-Y}.
\]

在根处作 Vandermonde 合同，系数矩阵化为 \(\operatorname{diag}(F'(z_i)^2T(z_i))\)。因此正定性与上述全部根点条件严格等价。也可用带权 Hermite 形式 \((\sum_i T(z_i)z_i^{a+b})_{0\le a,b<\deg F}\)。幂和和余式都能在有理数上直接算出。常数 \(F\) 对应空条件。Lean 文件核验无除法的符号等价，锚点斜率条件由书面残数论证给出。 [Lean](SampledTurán.lean)

**定性信息的限制。** \(r=3,\ n=8,\ p=6\) 时 \(a=10,b=1\)。取抽象多项式

\[
 D=2,\qquad L=49+3t,\qquad U=10+4010t+120t^2.
\]

它们保留该列的三个次数和在 \(1\) 的 Bell 值 \(2,52,4140\)。\(U(-49/3)<0\)，旧列严格交错。系数仍满足 \(U'\preceq_{\rm lr}L\preceq_{\rm lr}U\) 及对应的下边比较。更新后 \(F=51+t\)，\(U^*=500+3550t+90t^2\)，而 \(U^*(-51)=53540>0\)。这排除了只用旧相邻交错、次数、Bell 总量和似然比夹逼的闭合论证。真实递推还必须提供一个同间隙内的定量比较。 [核验](check_elementary.py)

## 阈值阶梯是逐标签标记的二项平均

令 \(F_n(h,t)\) 把大小 \(r\) 的块赋权 \(1+h(t-1)\)，更大块赋权 \(t\)，其余赋权 1。独立地以概率 \(q\) 激活每个标签。不同 \(r\) 元块所用标签不交，因此每块的期望权重为 \(1+q^r(t-1)\)，可以逐块相乘。按活跃标签数条件化得到

\[
 F_n(q^r,t)=\sum_{p=0}^n \binom np q^p(1-q)^{n-p} M_{n,p}(t).
\]

对 \(q\) 求导，Bernstein 基的导数给出相邻两项之差。代入逐标签增量，再用

\[
 \binom{n-1}{p}\binom{p}{r-1}=\binom{n-1}{r-1}\binom{n-r}{p-r+1},
\]

得到 \(\partial_h F_n=\binom nr(t-1)F_{n-r}\)，并由多项式恒等式延拓至端点。Alexandersson 更新第 \(k+r\) 行并在第 \(k+r-1\) 行根处取导，由此出现 \(F_k,F_{k-1}\)。对阶梯起点的单例权重 \(c\)，他的 Beta 加权和还可直接写成

\[
 L_k=r\int_0^1 (1-v)^{r-1}\bigl(F_k(c+v)-F_k(c)\bigr)\,dv,
\]

因为 \(F_k(c+v)=\sum_i\binom{k}{i}v^iF_{k-i}(c)\)，其他权重固定。逐标签比较用行距 \(r\) 的根点，连续阶梯比较用行距一的移动根点。逐个混合行取得的符号无法直接转移到二项平均，因为根点随参数改变且行列式对两个混合物是双线性的。

同一分解给出两类标签的共同递推。写 \(q_0=n-p\) 为不合格标签数，令越界二项式为零。增加一个不合格标签时，

\[
\begin{aligned}
 M_{n+1,p}={}&(1+t\partial_t)M_{n,p}
 +\sum_{h=1}^{r-1}\sum_e \binom pe\binom{q_0}{h-e}M_{n-h,p-e}\\
 &+t\sum_{e=0}^{r-1}\binom pe\binom{q_0}{r-e}M_{n-r,p-e}.
\end{aligned}
\]

已标记块被延长仍带一个标记，计入 \(t\partial_t\)。末项只在原 \(r\) 元块已有不合格标签时产生新标记。若增加的是合格标签，再加 \((t-1)\binom p{r-1}M_{n-r+1,p-r+1}\)，左边成为 \(M_{n+1,p+1}\)。这一对递推提供了归纳时的真实列间关系，仍须找出能在两种更新下传播的定号量。 [阶梯流](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-7182666597) · [Beta 端点证明](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-7183253286)

## 两个合格块的取消边界

固定 \(j=r+1\)，写 \(A=P_{n,j}\)、\(B=P_{n-r,j}\)、\(C=P_{n-2r,j}\)。考虑从 \(p\) 个合格标签取消一个，\(2r\le p<3r\)。设
\[
 s=1-t,\qquad c=\binom{p-1}{r},\qquad d=\binom{p-r-1}{r}.
\]
在标记权重中选出零、一或两个使用 \(t-1\) 的合格块，给出
\[
 U^*=A-csB+\tfrac12 cd\,s^2C,\qquad F=B-dsC.
\]
系数 \(cd/2\) 先选择一个合格块，再从剩余标签选择第二块，最后消除顺序。

当 \(p=2r\) 时 \(d=0\)。锚点恢复为普通行 \(F=B\)，而 \(U^*\) 在每个锚点上的值恰为 \(A\) 的值。若普通行已满足间距 \(r\) 的有向交错，则取消边界这一对也满足严格交错。证明只用 \(B\) 的负根、锚点符号和 \(\deg U^*=\deg F+1\)。这个边界也有直接负对照。取 \(j=9,n=18420,p=16\)，\(B\) 属于已证全实根前缀，且 \(\deg A=\deg U^*\)。若该取消步的交错成立，相同的锚点符号将迫使 \(A\) 全实根，与整数 Laguerre 证书矛盾。

当 \(2r+1\le p<3r\) 时 \(d>0\)。若 \(C\prec B\) 为普通行的有向比较，则 \(F\) 的锚点都简单且负，因为 \(F\) 在 \(C\) 的根上与 \(B\) 同值，且 \(\deg F=\deg C+1\)。由 \(C\prec B\)，\(B/C\) 在每个极点有负残数，商部分的斜率非负。因此在任一锚点 \(z\)，
\[
 F'(z)/C(z)=(B/C)'(z)+d>0.
\]
代入 \(B(z)=d(1-z)C(z)\) 后，同间隙条件等价于
\[
 A(z)C(z)<\frac{c}{2d}B(z)^2
 \quad\text{于 }B(z)-d(1-z)C(z)=0.
\]
这使双标记条带内部只涉及三条普通行与一个线性锚点。阈值四的首个内部取消 \(p=7\) 对应 \(c=20,d=1\)。该断言仍缺对所有 \(n\) 的证明。对 \(p=2r\) 的结论依赖普通行比较，因而不能从阈值三单独推出阈值四的全阶初等证明。

## 九条路线的边界

| 路线 | 已知结果与剩下的证明义务 |
|---|---|
| Weyl 伴随递推与可达状态 | \(P_{n+1}=(1+tD)P_n+\sum_{h=1}^{j-2}\binom nhP_{n-h}+t\binom n{j-1}P_{n-j+1}\)。任意有序 PF 窗口即使满足次数上限也会失败。第五期在有界微分阶数与有界有理乘子次数条件下证明至少要用 \(j\) 个连续旧输入。可达专用的相关状态仍可行。 [通用反例](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-6254879685) |
| 根点符号预算与残数支配 | 在简单负根 \(\rho\) 处，\(P_{n+1}(\rho)P_n'(\rho)<0\) 与原预算 \(G/(-\rho P_n')<1\) 等价。Alexandersson 的余式–Bezoutian、延迟父块端点和修正多项式分别处理了组合依赖与部分夹逼。仅凭偏序、根值符号或常数项归一化仍缺所有根的预算。 [根点矩阵](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-6289515456) · [延迟父块定理](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-6311422841) · [修正夹逼](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-6339876506) |
| 系数似然比与全正性 | 对 \(0\le n\le m\le n+j\) 有 \(P_m'\preceq_{\rm lr}P_n\preceq_{\rm lr}P_m\)。它控制计数分布和系数交叉积。上面的三元组说明把这一条件加入标签归纳仍不够。 [系数证明](../../../snapshot/research/partitions/coefficient_ladder.md) |
| 有序提升 | 将大块排序相当于乘系数 \(k!\)。普通 \(j=4,n=11\) 得 \(312676+318671t+94446t^2\)，判别式 \(-16572783743\)。限制小块只能为单例的计数族有另一套递推。 [原反例](../../../snapshot/research/partitions/ordered_lift_obstruction.md) · [SymCat](https://www.symmetricfunctions.com/realRootedSetPartitions.htm) |
| 移位 Hankel | 阈值四从 \(n=8\) 起 \(M_1,M_2,M_1M_3-M_2^2>0\)，由最高五项和 Newton 系数的有限符号初始化推出。若 \(P_n\) 已有简单负根，保证至少两个严格正残数。每阶标量矩均正与 \(TP_2\) 同时成立仍可有负行列式。 [推导和反例](../../../certificates/partitions/rootwise-margins/shifted-hankel-derivation.md) |
| 固定阶 Hermite | 阈值八的 \(\min(m,12)\) 阶形式已证正定。倒序极限使任意固定 \(d\) 对每个固定 \(j\) 最终正定。下节给出阈值九的实际失败行也通过 12 阶的证书。欲用该路线证明全行，阶数须随次数增长或由递推证明全阶符号。 [原推导](elementary-threshold.tex) |
| Touchard 乘子、阶梯流与行列式 | 通用符号在 \((j,n)=(3,1051),(4,7000)\) 失效。只改变一个线性因子的铅笔避开这些见证，仍缺全阶证明。第一阶梯已由替换定理处理。后续参数范围有有限结果式和 Bernstein 证书，\(2\to3\) 起点有全阶 Beta 严格符号，\(3\to4\) 内部锚点仍开放。 [乘子反例](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-7142706426) · [后续复算](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-7155218018) · [第一阶梯](https://github.com/PerAlexandersson/RealRooted/pull/2651) |
| 稳定与多变量提升 | 均匀代表得到 Lorentzian 提升。一个优先标签的稳定来自已知相邻交错，两个优先标签在 \(n=2j\) 即使取正外场也失败。按剩余标签数分色的因子和自然行列式多元化也有小反例。第五期的竖直截面在 \(n=j(j-1)\) 对每个 \(j\ge3\) 有非实根，排除了整截面实根作为逐标签的充分条件。 [上游多变量检查](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-7141592644) |
| 逐标签根点 Turán | \(r\le p<2r\) 的严格比较由普通 \(j\) 的行距 \(r\) 交错推出。中间列的精确义务是 \(T>0\) 于 \(F\) 的根。第五期严格交错复算覆盖 \(n\le360,\ j=3,\ldots,9\)。第 18,420 行使 \(j=9,p=8,\ldots,15\) 的比较全部失败，因为该列在低阶锚点上的符号与真实失败行相同。 [有限复算](label-marking-360.log) · [失败证书](../../../papers/editions/large-blocks/check_laguerre_dyadic.py) |

## 阈值九的负对照

对 \(n=jm+s\)，令 \(A=\sum_{h=1}^{j-1}z^h/h!\)、\(H=j!B_j(z)/z^j\)，并定义倒序系数 \(q_l=(m)_l[z^{s+jl}]e^AH^{m-l}\)。它们对应 \((m!/n!)P_{n,j}(j!t)\)。对 \(Q(z)=\sum q_lz^l\)，根幂和由 \(m-zQ'/Q\) 给出。取 \(j=9,n=18420\)，只需要 \(q_0,\ldots,q_{22}\) 便能求出前十二阶顺序主子式。

**十二阶全部严格正，整行仍有一对非实根。** 一对共轭非实根在全阶实 Hermite 形式上给出一个负方向，但低次多项式未必能分开这一对根与另外 2,044 个根。用实系数插值多项式在这对根上取 \(i,-i\)、其余根上取零，全阶 Hermite 二次型值为 \(-2\)。 [有理幂级数与 Hermite 行列式重算](check_elementary.py) · [第 18,420 行原多项式计数](https://github.com/F1Justin/MathLab/releases/tag/large-blocks-v4.0.0)

下一步可在 \(3\to4\) 的第一取消列 \(p=n\) 证明 \(T>0\)，或先处理 \(2r+1\le p<3r\) 的第一个内部锚点。再检查两类标签递推如何传播相应不等式。完整初等证明仍开放。
