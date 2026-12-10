# 满高列与两种短列的半数选列定理

设 \(n\ge4,\ N=n-2\)。棋盘中有任意数量的高一、高二和满高列。对一个含短列的可行指定列集，记 \(m\) 为其中满高列的数量。若 \(m\ge\lceil N/2\rceil\)，则该列集的剥离 gamma 贡献严格交错空板，即强制第一行、双短行以及一根高二列的两个可能标记之和都满足严格节点符号。秩 \(n\le15\) 时结论对所有 \(m\) 成立。

因此，若任意非负选列集权的非零项只取已覆盖的模式，则整个 \(Z\) 多项式有 \(n\) 个简单负根。允许所有不选高二列的模式，以及 \(m\le2\) 或 \(m\ge\lceil N/2\rceil\) 的模式。小秩 \(n\le15\) 无需任何权重支撑限制。空集权取一。[全部第一行标记](full-height-first-short-at-all-ranks.md) · [至多两个近满长列](double-near-full-with-short-columns.md)

## 共用正时刻分解

设 \(F\) 是强制时刻一为正的剥离贡献，\(D\) 是强制时刻一、二均为正的剥离贡献，\(C\) 是一根高二列可用时刻一或二的合计剥离贡献。沿用[两个短行恒等式](../../../phase-ten/schubert/full-column-all-short-groups.md#two-exact-short-row-identities)。以 \(F\) 的秩作为 \(n\) 时，
\[
             D=F-\binom{N}{m}E_N,\qquad
             C=F+D+F_{\mathrm{prev}},
\]
其中 \(E_N\) 是秩 \(N\) 的空板 gamma，\(F_{\mathrm{prev}}\) 是秩 \(n-1\) 对同一个 \(m\) 的第一行剥离贡献。第一个扣项来自整条路径只有一个零高度回返块的层，后一个移位来自首步在零高度横走。

在空板正节点 \(x\) 处，用 \(x^N/[\binom Nm\,xA_{N+1}(x)]\) 归一。设 \(p=N-m,\ \tau=p/N\)，继续使用[第一行标记的层公式](full-height-first-short-at-all-ranks.md#选择至少半数时)的 \(B_q,\omega_j^N,Q_{j,M}\)。记
\[
 \begin{aligned}
   A_j&=(j+1)\mathbb E B_{Q_{j,N}},\\
   H_j&=j\mathbb E B_{1+Q_{j-1,N-1}},\\
   I_j&=(j-1)\mathbb E B_{2+Q_{j-2,N-2}} .
 \end{aligned}
\]
第二项在 \(j=0\) 取零，第三项在 \(j\le1\) 取零。秩 \(n-1\) 的容量缺额是 \(p-1\)。将其回返层编号向上移一，有
\[
 \frac{\binom{N-1}{m}}{\binom{N}{m}}
       \frac{(p-1)^{\underline{j-1}}}{(N-1)^{\underline{j-1}}}
       =\omega_j^N \quad (j\ge1),
\]
所以 \(F_{\mathrm{prev}}\) 的归一和为 \(\sum_{j\ge1}\omega_j^N(H_j-I_j)\)。记 \(D_*,C_*\) 为 \(D,C\) 的归一值。由第一行标记的归一和与其零回返层 \(B_0\)，
\[
 \begin{aligned}
    D_*&=\sum_{j\ge1}\omega_j^N(A_j-H_j),\\
    C_*&=B_0+\sum_{j\ge1}\omega_j^N(2A_j-H_j-I_j).
 \end{aligned}
\tag{1}
\]
若 \(p=0\)，双短标记不可行，且合计组就是已证的第一行组。下文对双短标记取 \(p>0\)，使用 \(D_*/\tau\)。

## 十一层证书与尾部

对 \(N\ge14,\ 0\le t=2p/N\le1\)，取式 (1) 中到 \(j=10\) 的前缀。两个前缀各自减去 \(3/2\)，乘共同正分母
\[
                  2^{20}\prod_{i=-1}^{10}(N-i)\prod_{i=0}^{10}(N-i)^2 .
\]
使用[半数选列的节点递推](penultimate-half-selection.md#九层前缀)和三套整数概率分子。相同 \(j\) 时，后两套概率的分母分别较第一套少 \(2N\) 和 \(4N(N-1)\)，可直接通分。在 \(D_*/\tau\) 中，下降阶乘权的首因子 \(Nt\) 可先与 \(t/2\) 约掉。在 \(N-14\) 用幂基、在 \(X=x^2,t\) 用单位区间的 Bernstein 基。双短及合计前缀分别有 3850 和 4235 个展开系数，全部严格正，最小皆为 524288。整数 \(j>p\) 的代数项为零。[精确证书](check_full_height_dense_short_masks.py)

对 \(j\ge11\) 且 \(j\le p\)，三套反向转移的均值分别至多
\[
       \frac{(j-a)(N-1)}{2(N-j)},\qquad a=0,1,2 .
\]
由每步概率直接求和即可。反向能量给 \((B_q)_-\le q R_q\) 及 \(|B_q|\le(q+2)R_q\)。因此使用[半数证明的下降阶乘吸收界](penultimate-half-selection.md#下降阶乘压住其余层)，\(D_*/\tau\) 和 \(C_*\) 的尾负部分别至多
\[
           C_N\sum_{j\ge11} j(j+3)\tau^{j-1},\qquad
           C_N\sum_{j\ge11}(2j^2+6j-3)\tau^j .
\]
代入 \(\tau=1/2\)，两个级数分别为 \(91/256,361/1024\)，并有 \(C_N\le C_{14}\)。两尾都至多 \(833/1144<3/4\)。前缀正号遂在全部真实节点上保留。

低秩 \(4\le n\le15\) 直接由[第一行系数公式](full-height-first-short-at-all-ranks.md#选择至少半数时)生成 \(F,F_{\mathrm{prev}}\)，再由 (1) 前的恒等式取两个物理组。真节点符号的带负余数欧几里得链在 90 个双短与 102 个高二合计选择中均严格向外，包含所有可行 \(m\)。秩三以内的列均属第一行和满高定理。

可行剥离贡献的次数恰为 \(\lfloor n/2\rfloor-1\)。上述符号给其在空板 gamma 连续根隙各一枚简单负根。加权后多出的最后一枚 gamma 根位于空板最右根与零之间，转回 \(Z\) 即得定理。∎

~~~sh
python3 -B check_full_height_dense_short_masks.py
~~~
