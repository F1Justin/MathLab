# 左端根的对数删除尺度

设 \(A_{k,i}\) 为等权 Jacobi–Stirling 下降多项式，\(x_{k,i,j}\) 为从负无穷端起的第 \(j\) 个负实根。固定 \(A>0\) 与正整数 \(J\)，令 \(L=\log k\)、\(\alpha=i/L\)。充分大的 \(k\) 下，对全部整数 \(0\le i\le A L\)，前 \(J+1\) 个根简单，且对 \(1\le j\le J\) 一致有
\[
 \begin{aligned}
 \frac{x_{k,i,j}}{k^2}
    &= -\frac{1}{j(j+\alpha)}+O_{A,J}(L^{-1}),\\
 x_{k,i+1,j}-x_{k,i,j}
    &=\frac{k^2}{j(j+\alpha)^2 L}+O_{A,J}(k^2 L^{-2}).
 \end{aligned}
\]
因而 \(x_{k,i,j}<x_{k,i+1,j}<x_{k,i,j+1}\)。若 \(i/\log k\to a\)，相邻列同序根差乘 \(\log k/k^2\) 后趋于 \(1/[j(j+a)^2]\)。[原猜想](https://arxiv.org/pdf/1201.0622#page=17) · [固定删除数的左端](four-deletion-left-end.md#任意固定删除数的左端)

## 倒数坐标的统一极限

记 \(A^\#_{k,i}(y)=y^{2k-i-1}A_{k,i}(1/y)\)，沿用[倒数级数和 Gamma 积分](four-deletion-left-end.md#倒数级数和精确积分)
\[
  \frac{A^\#_{k,i}(y)}{(1-y)^{3k-i+1}}=(k!)^2[w^i]\mathcal B_k(y,w).
\]
取 \(y=-h^2/k^2\)。写 \(U=kZ,V=kW\)，其中 \(U,V\) 独立且服从形状 \(k+1\)、速率一的 Gamma 分布。则 \(F_k(h,w)=k^{-w}\mathcal B_k(-h^2/k^2,w)\) 为下式的期望
\[
 (ZW)^{w/2}\,
 \frac{\cosh(t\log(Z/W))}{\Gamma(1+w/2+t)\Gamma(1+w/2-t)},
 \qquad t^2=w^2/4+h^2 ZW .
\]
被积式在 \(t\) 上为偶函数。因此固定任意 \(H,r<\infty\)，对 \(|h|\le H, |w|\le r\) 有
\[
 F_k(h,w)=R(h,w)+O_{H,r}(k^{-1/2}),\qquad
 R(h,w)=\frac1{\Gamma(1+w/2+\sqrt{h^2+w^2/4})
                 \Gamma(1+w/2-\sqrt{h^2+w^2/4})} . \tag{1}
\]
确实，Gamma 反射公式和复 Stirling 比值对 \(\Re t\ge0\) 给出倒数积上界 \(C(1+|t|)^C e^{\pi |\Im t|}\)，其中 \(C\) 可依赖于 \(r\)。又 \(|t|\le C(1+\sqrt{ZW})\)，且 \(\sqrt{ZW}|\log(Z/W)|\le C(Z+W)\)。所以被积式由
\[
 C(Z^C+Z^{-C})(W^C+W^{-C})e^{C(Z+W)}
\]
控制。对大 \(k\)，这个上界的二阶矩一致有限，由 Gamma 分布的矩公式直接得出。这也允许从原公式的 \(w\) 小圆盘解析延拓到固定圆盘 \(|w|\le r\)。\((Z,W)\notin[1/2,3/2]^2\) 的概率指数小，由 Cauchy–Schwarz 可去掉该区域。另一方面，被积式在此方形上对 \(Z,W\) 一致 Lipschitz，且 \(\mathbb E(|Z-1|+|W-1|)=O(k^{-1/2})\)。代入 \((1,1)\) 就得到 (1)。在稍大的固定圆盘上作同样估计，Cauchy 公式给出有限次偏导数的对应界。

## 相邻删除数之差

对 \(f(w)=\sum_{m\ge0}f_mw^m\) 定义
\[
 Q_i f=\frac{i!}{L^i}[w^i](e^{Lw}f(w))
       =\sum_{m\ge0}\frac{i^{\underline m}}{L^m}f_m .
\]
取 \(r>A+1\)，当 \(0\le\alpha\le A+1\) 时，\(Q_i\) 在 \(|w|\le r\) 的上确界范数下有一致范数上界，并且
\[
 Q_i f = f(\alpha)+O_{A,r}(L^{-1}\sup_{|w|\le r}|f(w)|).
\]
对 \(i>0\)，\(i^{\underline m}/i^m\) 是从 \(i\) 个对象中有放回地抽 \(m\) 次皆不同的概率。并集界给出 \(|\alpha^m-i^{\underline m}/L^m|\le \binom m2\alpha^{m-1}/L\) 对 \(m\ge2\) 成立。\(i=0\) 时比较完全相等。用 Cauchy 系数界求和即得估计。更重要的是，落阶乘的有限差分给出精确恒等式
\[
                         L(Q_{i+1}-Q_i)f=Q_i(f').
\]
令 \(P_i(h)=Q_iF_k(h,\cdot)\)。这些函数与倒数多项式在有界的 \(h\) 域内只相差不为零的因子。由 (1) 及精确差分，
\[
 \begin{aligned}
 P_i(h)&=R(h,\alpha)+O_{A,H}(L^{-1}),\\
 L(P_{i+1}(h)-P_i(h))&=R_w(h,\alpha)+O_{A,H}(L^{-1}).
 \end{aligned} \tag{2}
\]
第一式同样可对 \(h\) 微分。差分先作用于系数抽取再估计误差，故误差在相邻列比较里仍比一阶差小一个 \(L^{-1}\) 因子。

## 根的位置、次序与差距

对实 \(\alpha\ge0\)，倒数 Gamma 函数的零点在非正整数。故 \(R(h,\alpha)\) 的零点恰为 \(\pm H_j(\alpha)\)，其中 \(H_j(\alpha)=\sqrt{j(j+\alpha)}\)，\(j=1,2,\ldots\)。这些零点简单。对 \(\alpha\in[0,A+1]\)，前 \(J+2\) 对的间距有正的统一下界，\(R_h\) 在前 \(J+1\) 对零点处远离零。用 (2) 在各根的小圆以及半径介于 \(H_{J+1}(\alpha),H_{J+2}(\alpha)\) 的同心圆上作 Rouché 比较。\(P_i\) 从原点起恰有对应的 \(J+1\) 对简单根，共轭对称使它们均为实根。每个正根 \(h_{i,j}\) 有 \(h_{i,j}=H_j(\alpha)+O_{A,J}(L^{-1})\)。

在 \(h_{i,j}\) 处使用 (2) 的差分式，再在 \(h_{i,j},h_{i+1,j}\) 间对 \(P_{i+1}\) 使用中值定理，得
\[
 h_{i+1,j}-h_{i,j}
   =-\frac{R_w(H_j(\alpha),\alpha)}{L R_h(H_j(\alpha),\alpha)}
      +O_{A,J}(L^{-2})
   =\frac{j}{2L H_j(\alpha)}+O_{A,J}(L^{-2}).
\]
最后一式对 \(R(H_j(\alpha),\alpha)=0\) 微分即得。该差为正且小于相邻序号的统一间距。代回 \(x=-k^2/h^2\) 得定理中的两条公式与左端严格交错。∎
