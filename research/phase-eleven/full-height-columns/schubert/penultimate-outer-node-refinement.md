# 外端节点带扩张到 \(m/(8N)\)

**定理。** 设 \(N=n-2\)，固定任意 \(1\le m\le N\) 个高度为 \(n-2\) 的列。若空板正 Jacobi 节点 \(x\) 满足
\[
                              \sqrt{1-x^2}\le \frac{m}{8N},
\]
则指定选列集的剥离 gamma 贡献在相应空板根处严格向外。特别是 \(m\ge31\) 时，首个正节点在所有秩上都严格向外。

由[至多十列](penultimate-nine-ten-node-signs.md)及[五分之一选列](penultimate-fifth-selection.md)的全秩定理，只须考虑 \(m\ge11,\ m/N<1/5\)，所以 \(N\ge55\)。沿用[外端节点的矩方法](penultimate-outer-node-moments.md)，记 \(X=x^2,\ u=\sqrt{1-X},\ \varepsilon=m/N\)。

在其证明式 (6)，对 \(x'=\sqrt{2-X}=\cosh\beta\)，有
\[
 \frac{x'^{q-1}U_{q+1}(x')}{q+2}=\mathbb E e^{\beta V_q}.
\]
这里 \(V_q\) 是 \(q-1\) 个独立等概率正负一变量，加上一个在 \(q+1,q-1,\ldots,-(q+1)\) 上均匀的独立变量。因而 \(V_q\) 对称、\(|V_q|\le2q\)，并且
\[
                \mathbb E V_q^2=(q-1)+\frac{(q+1)(q+3)}3
                                    =\frac{q(q+7)}3 .
\]
这给出更紧的差界
\[
 0\le B_q(2-X)-B_q(1)
       \le \frac{R_q q(q+7)(q+2)}6\,u^2e^{2qu}.
\tag{1}
\]
用的只是 \(\cosh t-1\le \tfrac12 t^2e^{|t|}\) 及 \(\beta\le u\)。在 \(q=0\) 时差为零。

把 (1) 代入相同的 Newton 矩估计，展开层和后，可用
\[
   (j+1)^2(j+3)(j+8)
               \le \tfrac43(j+1)(j+2)(j+3)(j+4)
\]
及[同一倾斜卷积](penultimate-outer-node-moments.md#实际节点的误差界)。故原式 (9) 的前因子 \(48\) 可替换为 \(16/3\)。记 \(d=e^{2u}-1\)，得到
\[
 \frac{|F(X)-F(1)|}{F(1)}
   \le \frac{16}{3}(1+\varepsilon)
        \left(\frac{u}{\varepsilon}\right)^2
        e^{2u}\left(1+\frac2N\right)
        \frac{m(m+3)}{(m-1)(m-2)}
        (1-d/\varepsilon)^{-5}.
\]
在 \(u\le\varepsilon/8,\ \varepsilon\le1/5\)，有 \(e^{2u}\le20/19\) 及 \(d/\varepsilon\le5/19\)。用 \(m\ge11,\ N\ge55\)，可将纯秩因子界为 \(4389/2475\)。于是上式至多
\[
       \frac{16}{3}\frac65\frac1{64}\frac{20}{19}
                   \frac{4389}{2475}\left(\frac{19}{14}\right)^5
              =\frac{2476099}{2881200}<1 .
\]
因 \(F(1)>0\)，所需节点符号严格成立。最后，[首节点的 Bessel 界](penultimate-five-six-node-signs.md#覆盖真实节点的三个区间)给 \(c_1<31/8\)，同序比较给 \(u<c_1/N\)。所以 \(m\ge31\) 已保证首节点落在此带。∎
