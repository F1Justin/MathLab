# 反射七边形局部化模的最优可加八染

设 \(\xi=e^{i\pi/21}\)、\(O=\mathbb Z[\xi]\)、\(\pi_7=1-\xi^6\)，并令 \(M_h=\pi_7^{-h}O\)。称 \(C:M_h\to A\) 为可加真染色，如果 \(A\) 是有限阿贝尔群，\(C\) 是加法同态，且对每个单位步 \(s\) 有 \(C(s)\ne0\)。局部化模 \(O[1/7]\) 采用同一定义。若允许有限非阿贝尔目标群，同态的实际像仍为阿贝尔群，最小阶相同。

**定理。** \(M_2\) 没有阶六的可加真染色。\(O[1/7]\) 的可加真染色所需最小群阶恰为八，\((\mathbb F_2)^3\) 实现最小值。

## 阶六在第二分母层消失

取 \(\delta\) 为之前构造的一个非整数单位步，以升幂系数写成

\[
7\delta=(-1,3,2,0,1,-4,1,3,3,-4,-5,-2).
\]

它是已发表的单位类 \(\delta U\) 或 \(\delta^{-1}U\) 中的一员，\(U=\langle\xi\rangle\)。因而 \(M_h\) 的单位步是 \(S_h=\bigcup_{k=-h}^{h}\delta^kU\)。以旋转或反射替换这一代表元保留 \(S_h\)。[固定版本的方向分类与阶五排除](https://github.com/F1Justin/MathLab/blob/386fbf3877ccfe7c4be87b85109a023f600a4c7e/research/phase-three/heptagon.md) · [论文版本](https://hexagonmath.org/2611.01438v1)

阶六的阿贝尔群同构于 \(\mathbb F_2\times\mathbb F_3\)。因为 \([M_h:O]=49^h\) 与六互素，向此群的同态由其在 \(O\) 上的限制唯一确定。单位步分母的 \(7\) 幂在两个模数下可逆，所以可在 \(O/2O,O/3O\) 分别算出步值。

令 \(b\in\mathbb F_2^{12}\) 和 \(a\in\mathbb F_3^{12}\) 为两个角色，均用未缩放的 \(O\) 升幂基。对固定 \(b\)，只有 \(b(s)=0\) 的步要求 \(a(s)\ne0\)。令 \(D_b\subset\mathbb F_3^{12}\) 为这些步的三元化简。取 \(D_b\) 中的 \(r\) 个独立向量作基。基步彼此独立且每个都是实际限制，所以 \(a\) 对它们的值必须在 \(\{1,2\}^r\)。逐个检查其余步在这组基上的同次数码。若有一个通过的基值，则完全延伸到十二维的方式恰有 \(3^{12-r}\) 种。

二元角色在旋转 \(x\mapsto \xi^j x\) 与 Galois 变换 \(\xi\mapsto\xi^l\) 的共同作用下有 29 个轨道。这些作用保持 \(S_h\)。比较每个轨道代表留下的三元基值，再乘以二元轨道大小，得到下表。程序的枚举仅用有限域整数算术，也核对了 \(M_1\) 的既有 8568 个阶六角色。[精确复算](verify-localized-additive-eight.py) · [既有阶六对照](https://github.com/F1Justin/MathLab/blob/90309dd786545f5b0d934173ea2f2debfc5db8e1/research/phase-three/heptagon_quotients.md)

| 层数 \(h\) | 单位步数 | 有三元补全的二元轨道数 | 真染色角色数 |
| ---: | ---: | ---: | ---: |
| 1 | 126 | 6 | 8568 |
| 2 | 210 | 0 | 0 |

## 局部化模恰需八个加法标签

\(7\) 与 \(\pi_7^6\) 在 \(O\) 中相伴，故 \(\bigcup_h M_h=O[1/7]\)；其全部单位步为 \(\delta^kU\)（\(k\in\mathbb Z\)）。可加七染不可能，因为 \(O[1/7]\) 中每个 \(x\) 都可写成 \(7y\)，而阶七的群被 \(7\) 消去，故任何同态都为零。可加六染已由 \(M_2\) 排除。阶五的阿贝尔群同构于 \(\mathbb F_5\)，由固定版本的 \(M_1\) 模五角色枚举排除。阶不超过四时，已发表的 \(G_{449}\subset M_1\) 已要求五个颜色。[固定来源中的阶五排除](https://github.com/F1Justin/MathLab/blob/386fbf3877ccfe7c4be87b85109a023f600a4c7e/research/phase-three/heptagon.md#colourings-and-the-obstruction-modulo-five) · [\(G_{449}\) 的非四染证书](https://github.com/bprzybocki/G449/tree/125bfda97ed1d336f84694de04dedcfb349c5164)

定义 \(C:O[1/7]\to(\mathbb F_2)^3\)。将原升幂基系数的 \(7\) 幂分母按模二化简，再取下列三行点积。

\[
\begin{pmatrix}
0&0&0&0&0&0&0&0&0&1&1&0\\
0&0&0&0&1&0&1&1&1&0&1&0\\
1&1&1&1&0&1&0&1&0&0&1&1
\end{pmatrix}.
\]

在 \(O/2O\) 中，\(\delta^3=\xi^7\)，所以 \(\delta^k U\) 的残余方向只需检验 \(k=-1,0,1\)。这些单位步共给出 63 个不同的剩余类，上述三行在每个剩余类上的值都非零，且七个非零值都出现。故该映射给出全局可加八染。第二分母层的阶七排除随后由[独立模七证书](second-layer-additive-minimum.md)补齐。局部化模的普通色数也仍待判定。[整数复算](verify-localized-additive-eight.py)
