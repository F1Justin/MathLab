# 嵌套拟阵的余秩三推论及严格留数

## 实际覆盖的 Ferrers 形状

设分拆 $\lambda$ 有 $n$ 个正部，缺失的部按零计。棋盘的行宽依次为 $\lambda_2-1,\ldots,\lambda_n-1$。故

```math
\lambda_4\le3
   \quad\Longleftrightarrow\quad
           \text{高度至少三的列至多有两根}.
```

于是[双长列定理](theorem.md)给出**任意 $\lambda_4\le3$ 的正部形状**恰有 $n$ 个简单负根。秩一直接用 $1+t$。头三个部没有上界。

特别地，余秩至多三的嵌套拟阵满足实根性。按[原题的旗标定义](https://www.symmetricfunctions.com/realRootedOpenProblems.htm#conjNestedMatroidZ)，若整个地面集有 $n+d$ 个元素，先取 $q'_n=\min(q_n,n+d)$，再反向取 $q'_i=\min(q_i,q'_{i+1}-1)$。因基的行号严格递增，允许的基不变。于是 $\lambda_{n+1-i}=q'_i-i$ 是非负分拆，$\lambda_1\le d$。反向标号便是 Schubert 形状。对不含 loop 的拟阵，有零部时先去掉相应的必在每个基中的元素（coloop），余秩不变，恢复时每个乘 $1+t$，故此时允许重根。这里用的是 $Z$ 对直和的乘法性，也可由平坦格的直积及 Kazhdan–Lusztig 递推逐项得到。空拟阵的多项式为一。若采用先删除 loop 的约定，删去这些元素只会降低余秩。关于棋盘表示，见 [SymCat 的 Motzkin–rook 公式](https://www.symmetricfunctions.com/schubertMatroidZ.htm)和 [Mogensen 资料包中的推导](https://github.com/ianmogensen/math-notes/blob/9510212040233d9f72cd67d4a8c6f2b587f9be73/results/nested-matroid-z/proofs/02-motzkin-formula.md)。

## 所有双截止向量

采用 [Mogensen 的留数判据 (1)](https://github.com/ianmogensen/math-notes/blob/9510212040233d9f72cd67d4a8c6f2b587f9be73/results/nested-matroid-z/proofs/03-residue-families.md) 的记号。令

```math
G_n(z)=\sum_p\binom n{2p}\mathrm{Cat}_p z^p .
```

固定非空选列集，在每组严格递增且满足各列高度上界的行上，求所有在这些时刻为正的长度 $n$ 的 Motzkin 回路的和。每次上升给 $z$，其余步给一。所得多项式为 $H_{n,\mathbf e}$，其中 $\mathbf e$ 是从后向前将前一上界取到不超过后一上界减一后所得的严格递增向量。若首项小于一则整项为空，以下只论非空。有效上界在 $1,\ldots,n-1$ 中，至多两项大于二。特别地，**任意两个不同的有效上界**都适用。

置 $m=\lfloor n/2\rfloor$，记 $G_n$ 的简单负根为 $\alpha_1<\cdots<\alpha_m$。则

```math
w_i=\frac{H_{n,\mathbf e}(\alpha_i)}
                {\alpha_i G_n'(\alpha_i)}>0,\qquad
 \frac{H_{n,\mathbf e}(z)}{G_n(z)}
             =\sum_{i=1}^m w_i\frac{z}{z-\alpha_i}.                  \tag{1}
```

事实上取 $z=(x^2-1)/(4x^2)$。空板和选列集的 Jacobi 形式分别是 $x^nG_n(z)$ 与 $x^n H_{n,\mathbf e}(z)$。在 $x>0$ 有 $dz/dx=1/(2x^3)>0$，故双长列定理中的严格外向符号正好给出 (1) 的第一式。第二式由留数相同、两端在无穷远有界且都在零处为零得到。

由 (1)，任意非零非负线性组合 $J$ 的 $J/z$ 都有 $m-1$ 个简单负根，每个 $(\alpha_i,\alpha_{i+1})$ 中恰有一根。因为 $(J/z)/G_n$ 具有严格正留数，每个开隙内由正无穷严格降至负无穷。混合的这些向量可以来自不同棋盘，只要秩相同。

**单参数根的极值。** 记 $J/z$ 的上述隙内根为 $\eta_i$，另置 $\eta_m=0$。保持空项固定，非空部分同时乘参数 $s>0$。则 $G_n+sJ$ 的第 $i$ 个根随 $s$ 严格增加，精确值域为 $(\alpha_i,\eta_i)$。确实 $F=J/G_n$ 在各隙中有 $F'=\sum_i w_i(-\alpha_i)/(z-\alpha_i)^2>0$，这里 $w_i$ 取相应线性组合。根满足 $F=-1/s$，故导数为 $1/(s^2F')$，两端由 $s\to0^+$ 和 $s\to\infty$ 取得极限。该断言要求整个非空部分同比例变化。

## 固定落子位置的反检验

[Mogensen 反例表第 9 项及 12 月 26 日更正](https://github.com/ianmogensen/math-notes/blob/9510212040233d9f72cd67d4a8c6f2b587f9be73/results/nested-matroid-z/OBSTRUCTIONS.md)涉及一个容易混淆的区别。秩四有 $G_4=1+6z+2z^2$。只强制第二时刻为正时，

```math
F_2=G_4-G_2^2=4z+z^2.
```

在 $\alpha=(-3-\sqrt7)/2$ 处 $F_2(\alpha)/\alpha=4+\alpha>0$，而 $G'_4(\alpha)<0$。所以单独这一位置违反 (1)。截止高度为二的单列还含 $F_1=G_4-G_1G_3=3z+2z^2$，两者之和除以 $z$ 为 $7+3z$，在两个根处都与 $G'_4$ 同号。本文所谓独立选列权，对一次选列的所有合法位置共同生效。若另设行权，须保持文中初段分解的条件。
