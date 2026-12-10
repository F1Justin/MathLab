# 反射七边形模的严格向量 \(19/5\) 染色

**定理。** 反射七边形模 \(M=(1-\xi^6)^{-1}\mathbb Z[\xi]\) 的整个单位距离图有显式严格向量 \(19/5\) 染色。对其任一有限子图 \(F\)，\(\vartheta(\overline F)\le19/5\)。若 \(6\mid m\)，同一向量颜色也适用于标量商 \(Q_m\)。[严格向量色数与 Lovász \(\vartheta\) 的等价](https://arxiv.org/abs/cs/9812008)

令 \(\xi=e^{\pi i/21}\)、\(U=\langle\xi\rangle\)，\(S\) 为 126 个单位步。方向分类给出 \(S=U\sqcup\delta U\sqcup\bar\delta U\)。令 \(\mathcal D\) 为 42 个转动 \(x\mapsto \xi^j x\) 和 42 个反射 \(x\mapsto \xi^j\bar x\) 组成的群。它在 \(S\) 上恰有两个轨道 \(U\) 与 \(S\setminus U\)。[单位方向分类](../../phase-three/heptagon.md)

用 \((1-\xi^6)x\) 的升幂整数系数表示 \(x\)。令 \(\ell:M\to\mathbb Z/6\) 为与以下权向量作点积后取模六的加法映射。

\[
(1,4,1,5,0,1,5,2,5,0,1,4)
\]

| 轨道内 \(\ell\) 的值 | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| \(U\) | 0 | 6 | 9 | 12 | 9 | 6 |
| \(S\setminus U\) | 12 | 6 | 12 | 36 | 12 | 6 |

两个轨道中 \(\cos(\pi\ell(s)/3)\) 的均值分别为 \(-15/42\) 和 \(-30/84\)，都是 \(-5/14\)。定义

\[
V(x)=\frac{1}{\sqrt{84}}
   \big(\cos(\pi\ell(gx)/3),\ \sin(\pi\ell(gx)/3)\big)_{g\in\mathcal D}.
\]

每个 \(V(x)\) 是单位向量。若 \(y-x\in S\)，则

\[
\langle V(x),V(y)\rangle
 = \frac{1}{84}\sum_{g\in\mathcal D}\cos(\pi\ell(g(y-x))/3)
 = -\frac5{14}
 = -\frac1{19/5-1}.
\]

故 \(V\) 给出所称的严格向量染色。当 \(6\mid m\) 时每个 \(\ell\circ g\) 都在 \(mM\) 上为零，向量由剩余类决定。表中计数和余弦均值可用 [verify-vector-colouring.py](verify-vector-colouring.py) 的整数运算重得。

**谱推论。** 对任意实权 \(w_s\) 满足 \(\sum_{s\in S}w_s=1\)，单位步的 Fourier 符号满足

\[
\inf_{\chi\in\widehat M}\ \sum_{s\in S} w_s\,\operatorname{Re}\chi(s) \ \le\ -5/14 .
\]

取 84 个角色 \(x\mapsto e^{i\pi\ell(gx)/3}\)，上式所用的符号在这些角色上的均值正好是 \(-5/14\)。因此，仅依赖单位边权和最小 Fourier 特征值的比值界，至多给出 \(19/5\) 的色数下界。这和同模内五色的已公开的 449 点图同时成立。若要在该模内证明六色，单独做边权优化或者计算任一候选补图的 Lovász \(\vartheta\)，都不足以给出目标下界。[449 点图](https://arxiv.org/abs/2611.28518)
