# 有限域乘积水平集的 Cayley 染色

在有限域 \(F=\mathbb F_{p^e}\) 上取顶点集 \(F^2\)。每条坐标轴上的非零差都是允许的边差，此外保留指定乘积 \(xy\) 的差 \((x,y)\)。坐标轴的每条平行线都是 \(q=|F|\) 点完全图，因而任何这类图都至少需要 \(q\) 色。单个非零乘积的边来自有限域双曲线。[双曲线 Cayley 图](https://arxiv.org/abs/1405.7657)

## 一个非零乘积的四次图

固定 \(d\in F^\times\)，令边差为 \(xy=0\) 或 \(xy=d\) 的非零点。这是四次式 \(xy(xy-d)\) 所定义的 Cayley 图。其色数对每个 \(q>2\) 都恰为 \(q\)，在 \(q=2\) 时为四。对 \(q>2\)，存在 \(F\)-线性的 \(q\) 染当且仅当特征为奇数。

若特征为奇数，换元归约到 \(d=1\)。取非零 \(b\) 使 \(-b\) 为非平方，用 \(x+by\) 作颜色。两条轴上的非零差均有非零颜色差。若双曲线差 \((t,t^{-1})\) 同色，则 \(t^2=-b\)，矛盾。

若 \(q=2^e\) 且 \(e\ge2\)，仍先归约到 \(d=1\)。写 \(\operatorname{Tr}=\operatorname{Tr}_{F/\mathbb F_2}\)。选 \(b\ne0,1\) 使 \(\operatorname{Tr}(b^{-1})=1\)。迹为一的集合有 \(q/2\) 个元素，因此可以避开 \(1\)。由迹配对非退化且 \(1,b\) 在 \(\mathbb F_2\) 上独立，可选 \(a\) 使

\[
\operatorname{Tr}(a)=1,\qquad \operatorname{Tr}(ab)=0 .
\]

定义 \(L(t)=t+b\operatorname{Tr}(at)\)。两次施行 \(L\) 得到恒等映射，故 \(L\) 是加法置换。使用 \(L(x)+y\) 作颜色即可区分所有非零轴差。若存在同色的双曲线差，则

\[
t^2+b\operatorname{Tr}(at)t+1=0 .
\]

当 \(\operatorname{Tr}(at)=0\) 时，等式强制 \(t=1\)，与 \(\operatorname{Tr}(a)=1\) 矛盾。另一种情况除以 \(b^2\) 得到 \(u^2+u=b^{-2}\)。右边的绝对迹为一，左边的绝对迹为零。故该染色成立。在特征二，任意 \(F\)-线性的 \(q\) 染需形如 \(\alpha x+\beta y\)，其中 \(\alpha\beta\ne0\) 才能区分两条轴。但平方映射是置换，双曲线上总有 \(t^2=\beta/\alpha\)，故不存在这样的线性染色。\(q=2\) 时三个非零点都为边差，图是 \(K_4\)。

## 加法水平集的精确染色公式

令 \(S\) 为 \(F\) 的任意 \(\mathbb F_p\)-线性子空间，定义 \(G_S\) 的边差为两条坐标轴上的非零点及满足 \(xy\notin S\) 的点。令 \(r(S)\) 是满足下列条件的 \(\mathbb F_p\)-子空间 \(U\le F^2\) 的最大维数。

- \(U\) 的两个坐标投影都单射。
- 对每个 \((x,y)\in U\)，有 \(xy\in S\)。

则有精确等式

\[
\alpha(G_S)=p^{r(S)},\qquad
\chi(G_S)=p^{2e-r(S)}.
\]

特别地，存在取到最少颜色的 \(\mathbb F_p\)-线性染色。

证明时，先把任意独立集平移到含零，记其 \(\mathbb F_p\)-线性张成为 \(W\)。写 \(Q(x,y)=xy\)。独立性给出 \(Q(u),Q(v),Q(u-v)\in S\)。差 \(Q(u)+Q(v)-Q(u-v)\) 是双线性项，因此从两个独立集元素的条件可推出 \(Q(W)\subseteq S\)。

取 \(A=W\cap(F\times\{0\})\)、\(B=W\cap(\{0\}\times F)\)，两个子空间相交于零。因独立集的两个投影都单射，其大小至多为 \(p^{\dim W-\max(\dim A,\dim B)}\)。在 \(W\) 中取 \(A\oplus B\) 的一个补空间 \(C\)。例如 \(\dim A\ge\dim B\) 时，选单射 \(J:B\to A\)，取子空间 \(\{b+J(b):b\in B\}\oplus C\)。它的两个投影均单射，且恰有上述维数。若 \(\dim B\) 更大则交换两轴。这证明每个独立集的大小都被一个独立子空间的大小控制。最大独立子空间的陪集给出取等染色。

## 何时恰好只需 \(q\) 色

设 \(S\ne F\)，记迹正交补为

\[
A_S=\{\lambda\in F:\operatorname{Tr}_{F/\mathbb F_p}(\lambda s)=0\text{ 对每个 }s\in S\}.
\]

固定 \(\lambda_0\in A_S\setminus\{0\}\)，令 \(K\) 为由全部 \(\lambda/\lambda_0\) 生成的子域，其中 \(\lambda\in A_S\)。更换 \(\lambda_0\) 不改变 \(K\)。则

\[
\chi(G_S)=q\quad\Longleftrightarrow\quad [F:K]\ \text{为偶数}.
\]

在此条件成立时，没有 \(F\)-线性的 \(q\) 染。若 \(S=F\)，图就是坐标轴图，色数为 \(q\)。

为证判据，\(\chi(G_S)=q\) 等价于 \(r(S)=e\)。两个投影均单射的 \(e\) 维子空间必是某个可逆 \(\mathbb F_p\)-线性映射 \(L:F\to F\) 的图。条件 \(xL(x)\in S\) 等价于对每个 \(\lambda\in A_S\)，双线性形 \(\operatorname{Tr}_{F/\mathbb F_p}(\lambda xL(y))\) 为交替形。令 \(B(x,y)=\operatorname{Tr}_{F/\mathbb F_p}(\lambda_0 xL(y))\)。它非退化且交替。对于 \(a=\lambda/\lambda_0\)，形 \(B(ax,y)\) 也交替，所以 \(B(ax,y)=B(x,ay)\)。乘法算子互相交换，满足此等式的域元素对加、乘和取非零逆元封闭，故等式对所有 \(a\in K\) 成立。

用 \(K/\mathbb F_p\) 的迹配对定义新的形 \(\beta\)。对每个 \(x,y\)，令 \(\beta(x,y)\) 为满足

\[
\operatorname{Tr}_{K/\mathbb F_p}(k\beta(x,y))=B(kx,y)
\qquad(k\in K)
\]

的唯一元素。上面的等式说明 \(\beta\) 是 \(K\)-双线性的，且 \(B\) 的非退化性推出 \(\beta\) 非退化。若特征为奇数，自伴性和反对称性给 \(B(kx,x)=0\)。若特征为二，写 \(k=s^2\) 得 \(B(kx,x)=B(sx,sx)=0\)。于是 \(\beta\) 为交替形，故 \(\dim_K F=[F:K]\) 必须为偶数。

反过来，在偶维的 \(K\)-空间 \(F\) 上选一个非退化交替形 \(\beta\)，令 \(B=\operatorname{Tr}_{K/\mathbb F_p}\beta\)。\(B\) 非退化，因为对任一 \(x\ne0\)，可将某个使 \(\beta(x,y)\ne0\) 的 \(y\) 乘以 \(K\) 中的标量，使其迹非零。由 \(F/\mathbb F_p\) 迹配对，存在可逆的 \(\mathbb F_p\)-线性 \(L\) 满足 \(B(x,y)=\operatorname{Tr}_{F/\mathbb F_p}(\lambda_0 xL(y))\)。对 \(\lambda\in A_S\)，取 \(a=\lambda/\lambda_0\)，有

\[
\operatorname{Tr}_{F/\mathbb F_p}(\lambda xL(x))=
B(ax,x)=\operatorname{Tr}_{K/\mathbb F_p}(a\beta(x,x))=0 .
\]

所以 \(L\) 的图是所需独立子空间。最后，若有 \(F\)-线性的 \(q\) 染，某个颜色类的平移图必为 \(y=cx\)，其中 \(c\ne0\)。它要求所有 \(cx^2\in S\)。特征二时平方映射为置换。奇特征时两项平方之差再极化，得到所有 \(2cxy\in S\)。两种情形都迫使 \(S=F\)。

## 相对迹给出的另一条精确色数

设 \(K\subseteq F\)，\(\lambda_0\in F^\times\)，且 \(S=\ker(\operatorname{Tr}_{F/K}(\lambda_0\,\cdot))\)。写 \(d=[F:K]\)。此时完整色数为

\[
\chi(G_S)=
\begin{cases}
q,& d\text{ 为偶数},\\
q|K|,&d\text{ 为奇数}.
\end{cases}
\]

把张成、坐标投影和补空间的证明都放在 \(K\) 上即可得到最佳独立子空间。相对迹的极化形在 \(F^2\) 上非退化，故其全奇异子空间至多 \(d\) 维。奇数 \(d\) 时，一个两个投影均单射的 \(d\) 维子空间将给出 \(F\) 上非退化的 \(K\)-交替形，矛盾。令 \(r=2\lfloor d/2\rfloor\)，取两组相对迹对偶基 \(u_i,v_i\)，即 \(\operatorname{Tr}_{F/K}(\lambda_0u_i v_j)=\mathbf 1_{i=j}\)。在前 \(r\) 个坐标将 \(v_i\) 两两交换，并给每对其中一个加负号。其对应的 \((u_i,\pm v_j)\) 张成一个 \(r\) 维全奇异子空间，两投影都单射。故 \(r\) 达到上界，陪集给出显示的色数。

取 \(K=\mathbb F_2\) 时，边差由 \(xy(1+\operatorname{Tr}_{F/\mathbb F_2}(\lambda_0 xy))\) 的零集给出。这个次数 \(q+2\) 的族随 \(e\) 的奇偶分别恰需 \(2q\) 或 \(q\) 色。对一般的真子空间 \(S\)，上一节的子域 \(K\) 满足 \(S\supseteq\ker(\operatorname{Tr}_{F/K}(\lambda_0\,\cdot))\)。当 \([F:K]\) 为奇数时，这给出 \(pq\le\chi(G_S)\le q|K|\)。下界用到色数是 \(p\) 的幂。[七边形模二图的四次特例](../unit-distance/length-two-directions.md)

## 子域乘积水平集

设 \(S=cK\)，其中 \(K\subseteq F\) 是子域，\(c\in F^\times\)。记 \(d=[F:K]\)、\(g=\gcd(d,2)\)，则

\[
\alpha(G_S)=|K|^g,\qquad \chi(G_S)=q^2/|K|^g.
\]

可以在 \(K\) 上沿用前面的独立子空间公式，因为 \(S\) 是 \(K\)-线性空间。在一个非零的独立 \(K\)-子空间中，固定 \((x_0,y_0)\ne(0,0)\)。任取另一个非零点 \((x,y)\)，则两点的坐标均非零，且

\[
\frac{x_0y_0}{c}=a_0\in K^\times,\qquad
\frac{xy}{c}=a_1\in K^\times,\qquad
\frac{x_0y+xy_0}{c}\in K.
\]

令 \(t=x/x_0\)，第三项等于 \(a_1/t+a_0t\)。于是 \(t\) 在 \(K\) 上的次数至多二。\(F/K\) 中这样的元素恰落在相对度数为 \(g\) 的子域 \(E\)。所以第一投影包含于 \(x_0E\)，独立子空间至多 \(g\) 维。

当 \(g=1\)，子空间 \(\{(t,ct):t\in K\}\) 达到上界。当 \(g=2\)，使用 \(\{(t,ct^{|K|}):t\in E\}\)，因为坐标乘积为 \(c\) 乘以 \(E/K\) 的范数。两种构造的两个投影均单射。其陪集给出达到下界的染色。

在一般加法水平集上，剩余定量问题是确定同时满足多条迹条件、且两个投影都单射的最大子空间维数。
