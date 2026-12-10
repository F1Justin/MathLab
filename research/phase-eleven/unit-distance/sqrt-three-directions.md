# 位移长度 \(\sqrt3\) 的七边形模方向

记 \(K=\mathbb Q(\xi)=\mathbb Q(\zeta_7,\zeta_3)\)，其中 \(\xi=e^{\pi i/21}\)，令 \(a=\sqrt{-3}=\omega-\bar\omega\)，\(\omega=\zeta_3=e^{2\pi i/3}\)。对每个分母层 \(M_h\) 和整数 \(m\ge0\)，该层中长度为 \(3^{m/2}\) 的全部位移恰为
\[
 a^m\delta^k\xi^j,
 \qquad -h\le k\le h,\quad 0\le j<42 .
\]
特别地，\(M_3\) 有 294 个 \(\sqrt3\) 有向位移。 [单位方向分类](../../phase-three/heptagon.md)

在 \(\mathbb Q(\zeta_7)\) 中，素数 \(3\) 不分歧，且 \(\operatorname{ord}_7(3)=6\)，所以它只有一个上方素位，剩余次数六。添入 \(\zeta_3\) 时，\(\zeta_3-1\) 满足 Eisenstein 多项式 \(Y^2+3Y+3\)，故在该位全分歧二次。因此 \(K\) 中 \(3\) 的上方仍只有一个素位 \(\mathfrak p\)，并有 \(v_{\mathfrak p}(3)=2\)、\(v_{\mathfrak p}(a)=1\)。复共轭固定 \(\mathfrak p\)。

若 \(z\in M_h\) 且 \(|z|^2=3^m\)，则 \(z\bar z=3^m\) 是数域等式，给出 \(v_{\mathfrak p}(z)=m\)。在其他素位，除以 \(a^m\) 不改估值。因此 \(z/a^m\in M_h\) 且长度为一。反向乘以 \(a^m\) 即可。对于 \(\sqrt3\) 的端点 \(x,y=x+au\)，两个公共单位邻点为 \(x+\omega u\) 和 \(x-\bar\omega u\)，都在同一分母层，彼此还相距一。模二时 \(a=1+2\omega\equiv1\)，故 \(\sqrt3\) 方向与单位方向具有相同的模二像。约化到 \(\mathcal O/\mathfrak p\simeq\mathbb F_{729}\) 时 \(a\equiv0\)，所以该约化把每个长度 \(\sqrt3\) 的位移化为零。 [模三范数一图](../cayley/ternary-rank-three.md)

De Neve 等人给出一个 33 点的 \(\{1,\sqrt3\}\) 距离图，色数为六。若找到一份在所有普通五染中强制两个 \(\sqrt3\) 端点异色的有限单位距离组件，该组件可替换此图的所有 \(\sqrt3\) 边。此处给出七边形模中需要搜索的全部方向。 [De Neve 等人的定理与表 1](https://doi.org/10.1080/00029890.2025.2559554)

由表 1 的根式坐标独立得到 81 条单位边和 32 条 \(\sqrt3\) 边。穷举可用色最少的未染顶点，按首次出现的次序引入新标签，排除五染并逐边核对一份六染。若强制异色组件有 \(n\) 点，全部替换的图至多有 \(33+32(n-2)\) 点。 [原文精确坐标](https://imec-publications.be/bitstreams/047ef2bb-3b95-4912-b2f5-107e9171a89f/download#page=15) · [无求解器复算](verify-sqrt-three-witness.py)

1693 点拼接底图恰有 454 对点相距 \(\sqrt3\)。在已逐边验证的 922 份底图五染中，每对都有一份同色见证，最少的一对也有 58 份。这排除了仅用该底图内部点对充当强制异色组件。 [底图整数复算](search-sqrt-three-lock.py) · [底图回执](verification/disconnected-last-and-sqrt-three-base-kanako.log) · [33 点复算回执](verification/sqrt-three-and-disconnected-983-kanako.log)

同色结论也覆盖任意一个新增局部化模点。若两端都旧且新增点度至多四，先在底图实现同色再补回该点。若新增点是终端且至多有一个旧邻点，先在底图把另一端与该邻点染成异色，再把新增点染成另一端的颜色。无邻点时直接补色。\(M_3\) 之外的新增点至多有一个旧邻点。于是它们之外的情况由 294 个精确方向枚举。对 984 份逐边核对的底模，1245776 个两旧端点组合和 10958 个新旧端点组合均找到同色见证。长度 \(\sqrt3\) 的异色由任意双点扩张的更强结论给出。 [高分母引理](one-point-extension.md) · [任意距离异色](old-pair-disconnected-double.md) · [984 份五染及回执](three-old-terminals-complete.md)
