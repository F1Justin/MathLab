# 任意固定倍数对数删除的全部根交错

**定理。** 任意固定 \(A>0\)，存在 \(k_0(A)\)，使对每个 \(k\ge k_0(A)\)，等权 Jacobi–Stirling 下降多项式 \(A_{k,i}\) 在
\[
                       0\le i\le \lfloor A\log k\rfloor
\]
时有恰好 \(2k-i-1\) 个简单负根。在这个范围内 \(A_{k,i+1}\prec A_{k,i}\)，即基列每个相邻根间隙有下一列的一个根。对数是自然对数。

[有界左端序号](logarithmic-deletions-left-roots.md)和[任意给定右半轴](small-proportion-right-half-line.md)已覆盖两端。以下在倒数变量 \(x=-1/\lambda^2\)、\(h=k\lambda\) 中接通 \(H\le h\le k\lambda_0\)。核心是把反射 Gamma 积分的两条波单独保留到标记系数提取之后。每一支的解析误差在取相邻列之差时都会多出一个逆对数因子。

## 单支相对误差

沿用[倒数 Gamma 积分和 Bessel 表示](four-deletion-left-end.md#倒数级数和精确积分)的 \(\mathcal B_k\)，
\[
 \begin{aligned}
 \frac{A^\#_{k,i}(-\lambda^2)}{(1+\lambda^2)^{3k-i+1}}
    &=(k!)^2[w^i]\mathcal B_k(-\lambda^2,w),\\
 \mathcal B_k(-\lambda^2,w)
    &=\frac4{(k!)^2}\int_0^\infty
     \frac{s^{2k+1+w}K_{2t}(2s)}
           {\Gamma(1+w/2+t)\Gamma(1+w/2-t)}\,ds,
       \qquad t^2=w^2/4+\lambda^2 s^2 .
 \end{aligned}
\tag{1}
\]
写
\[
 \begin{aligned}
 a(\lambda)&=\sqrt{1+\lambda^2}-\lambda\operatorname{arsinh}\lambda,
 &q_\pm&=2a(\lambda)\pm\mathrm i\pi\lambda,\\
 L_\pm&=\log(1/\lambda)\pm\mathrm i\pi/2,
 &M&=2k+1/2,\qquad
 C_k=\frac{2\sqrt\pi\,\Gamma(M)}
 {\pi(k!)^2\lambda(1+\lambda^2)^{1/4}}.
 \end{aligned}
\]

固定常数 \(C_0>0\)。存在充分小的 \(0<\lambda_0<e^{-3}\) 和常数 \(C_1,C_2\)，使实基点 \(0<\lambda_*\le\lambda_0\)、\(h_*=k\lambda_*\) 满足
\[
          1\le R\le C_0\log k,\qquad h_*\ge C_1(1+R)^2
\tag{2}
\]
时，在 \(|w|\le R,\ |\lambda-\lambda_*|\le 1/k\) 内有
\[
 \mathcal B_k(-\lambda^2,w)=\frac{C_k}{2\mathrm i}\left[
  q_-^{-M}e^{wL_-}(1+E_-)-q_+^{-M}e^{wL_+}(1+E_+)\right],
 \qquad |E_\pm|\le C_2\frac{(1+R)^2}{h_*}.
\tag{3}
\]
误差在双盘中解析，实参数下两支共轭。证明如下。

在 \(s\ge k/4\) 取 \(t\) 近 \(\lambda s\)，用反射公式写
\[
 \frac1{\Gamma(1+w/2+t)\Gamma(1+w/2-t)}
  =\frac{\Gamma(t-w/2)}{\pi\Gamma(1+t+w/2)}
                \sin(\pi(t-w/2)).
\]
把正弦拆成两项，先在实线上定义每一支的精确积分。将 \(0<s<k/4\) 的原积分（含外因子）记作 \(J\)，在两个方括号分项乘好 \(C_k\) 后分别加入 \(+\mathrm i J,-\mathrm i J\)。这样确定的 \(E_\pm\) 与估计时所用的基点、半径无关。实参数下两个误差配对。

对正弦中的正指数项，把射线旋转到 \(\arg s=-\arg q_-\)。负指数项用 \(q_+\)。整个扇形取 \(|\arg s|\le1/10\)，在 \(|s|\ge k/4\) 中，(2) 给
\[
 t=\lambda s+O(R^2/|\lambda s|),\qquad
 \frac{\Gamma(t-w/2)}{\Gamma(1+t+w/2)}
   =(\lambda s)^{-1-w}\left(1+O((1+R)^2/|\lambda s|)\right).
\tag{4}
\]
确实，\(|\lambda s|\gtrsim h_*\)，沿两 Gamma 参数之间的线段，
\(\psi(t+b)=\log t+O((1+R)/|t|)\)，由[Stirling 公式](https://dlmf.nist.gov/5.11)直接得到。积分后把 \(\log t\) 换为 \(\log(\lambda s)\) 只再损失 \(O((1+R)R^2/|\lambda s|^2)\)。式 (2) 可保证指数化后的误差为 (4)。反射指数中的 \(t\) 换为 \(\lambda s\) 也有此界。

在同一个扇形内，
\[
 K_{2t}(2s)=\frac{\sqrt\pi\,e^{-2a(\lambda)s}}
                    {2\sqrt s(1+\lambda^2)^{1/4}}
       \left(1+O\left(|s|^{-1}+R^2/|\lambda s|\right)\right).
\tag{5}
\]
取 \(z_0=\operatorname{arsinh}\lambda\)，把 \(2K_{2t}(2s)=\int_{\mathbb R} e^{-2s\cosh z+2tz}dz\) 移到 \(z=z_0+b\)，\(b\) 实。由于
\[
 \cosh z-\lambda z=a(\lambda)+\sqrt{1+\lambda^2}(\cosh b-1)
                                     +\lambda(\sinh b-b),
\]
后两项乘 \(s\) 的实部至少为 \(c|s|(\cosh b-1)\)。在 \(|b|\le |s|^{-2/5}\) 展开至三次，奇三次项积分为零，余项的高斯积分给相对 \(O(1/|s|)\)。外段有指数衰减。\(t-\lambda s\) 带来的因子 \(e^{2(t-\lambda s)(z_0+b)}\) 与一之差至多 \(C R^2(1+|b|)e^{C|b|}/|\lambda s|\)，所以相同积分界给出 (5)。

于是 \(s\) 的幂精确合为 \(s^{M-1}\)，\(w\) 因子为 \(e^{wL_\mp}\)，其余误差相对于这一支为 \(O((1+R)^2/h_*)\)。沿旋转后的射线积分，\(q_\mp s\) 为正实，故误差积分也保持这一相对界。式 (4)–(5) 保证扇形内无奇点，且外圆弧在半径增大时消失。主积分补至零点为 \(\Gamma(M)q_\mp^{-M}\)。

以下核实小段 \(J\)、旋转起始弧和补回的主积分只造成指数小误差，也验证 (1) 在所用标记圆盘的解析延拓。对 \(1\le s\le k/4\)，取 \(\Re t\ge0\)。由 \(|t|\le |\lambda|s+R\) 和 \(\cosh z\ge1+z^2/2\)，有
\[
        |K_{2t}(2s)|\le C s^{-1/2}\exp(-2s+|t|^2/s).
\]
若 \(|t|\le 4(1+R)\)，两个倒数 Gamma 因子由反射和 Stirling 估计至多为 \(\exp(C(1+R)\log(2+R))\)。若 \(|t|>4(1+R)\)，反射后沿 Gamma 参数间线段用 \(\psi=O(\log(2+|t|))\)，上界为 \(\exp(C(1+R)\log k+\pi |t|)\)。取小 \(\lambda_0\)，可将 \(s\) 的正指数代价吸收到 \(-2s\) 中。\(|s|=k/4\) 的旋转起始弧用 (4)–(5) 分支估计，得到相同界。对 \(0<s<1\)，用 \(\cosh z\ge e^{|z|}/2\) 在两半轴分别积分，得 \(|K_{2t}(2s)|\le C\Gamma(2R+4)s^{-2R-4}\)。故各小段在去掉 \((k!)^{-2}\) 后均至多为
\[
                       (k/4)^{2k}\exp(O_{C_0}(\log^2 k)).
\]
补回的主积分用相同上界。由 \(|q_\mp|\le2.1\) 和 \(|e^{wL_\mp}|\ge\exp(-O_{C_0}(\log^2 k))\)，上述估计相对主项指数小，因为 \(2/(2.1e)>1/4\)。原积分中的 Bessel 函数和倒数 Gamma 乘积均为 \(t\) 的偶整函数，因此小段无需选择解析平方根即可延拓。大段用 (4)–(5) 的可积估计，得到所需解析性。这就证明 (3)。

## 相邻列的相位差

固定 \(i\le A\log k\)，取 \(L=L_-\)，令
\[
 d_i=\frac{i!}{L^i}[w^i]e^{wL}E_-(\lambda,w),\qquad
 Q_i f=\frac{i!}{L^i}[w^i]e^{wL}f(w).
\]
在满足 (2) 的局部圆盘，若 \((i+1)/|L|\le R/2\)，写 \(\delta=C_2(1+R)^2/h_*\)，则
\[
          |d_i|,|d_{i+1}|\le2\delta,\qquad
          |d_{i+1}-d_i|\le \frac{4\delta}{R|L|}.
\tag{6}
\]
第一式将 \(Q_i f\) 按 \(w^m\) 项展开，乘数是 \(i^{\underline m}/L^m\)，再用几何级数求和。第二式利用[精确差分](logarithmic-deletions-left-roots.md#相邻删除数之差) \(L(Q_{i+1}-Q_i)f=Q_i(f')\)，并将 \(\sum_{m\ge0}(m+1)2^{-m}=4\) 用于导数系数。这里只用到同一误差函数 \(E_-\)，所以相邻列比较多得到 \(|L|^{-1}\)。另由 Cauchy 公式，实基点的 \(|d_i'|,|d_{i+1}'|\le 2k\delta\)。

在 \(H\le h_*=k\lambda_*\le k\lambda_0\) 可作如下选择。当 \(h_*\le\sqrt k\) 时，\(\Re L\ge(\log k)/2-O(1/H)\)，取 \(R=8(A+1)\)。当 \(h_*>\sqrt k\)，取 \(R=8(A+1)\log k\)。这保证两段的半径条件在整个 \(1/k\) 复圆盘成立。先固定 \(C_0=8(A+1)\)，再选大 \(H\)，即可使 (2) 成立并令 \(\delta\) 一致任意小。两段采用同一解析函数的系数，估计用的半径变化不会改变相位。

在实轴记 \(\theta=\arg(1/q_-),\ \varphi=\arg L_+\)，\(\lambda\) 从零起取连续支。由 (3)，
\[
 [w^i]\mathcal B_k(-\lambda^2,w)
   = C_k |q_-|^{-M}\frac{|L|^i}{i!}|1+d_i|\,\sin\Phi_i,
 \qquad \Phi_i=M\theta-i\varphi+\arg(1+d_i).
\tag{7}
\]
由 (6)，
\[
                 \Phi_{i+1}-\Phi_i=-\varphi+O(\delta/(R|L|)).
\]
因为 \(\sin\varphi=\pi/(2|L|)\)，此差严格在 \((-\pi/2,0)\)。而
\[
    \theta'=\frac{2\pi\sqrt{1+\lambda^2}}{|q_-|^2},\qquad
    \varphi'=\frac{\pi}{2\lambda |L|^2},\qquad
    \frac{i\varphi'}{k}\le\frac{\pi R}{4h|L|}.
\]
取大 \(H\) 后，(6) 的导数界与最后一式保证 \(\Phi_i',\Phi_{i+1}'\asymp k\) 且均为正。因此 \(H/k\le\lambda\le\lambda_0\) 的全部根简单，任意基列相邻根之间，下一列的相位恰跨过一个整数 \(\pi\) 节点。这给出整段逐隙严格交错。

## 完成根数

取固定整数 \(J>H+3\)。[对数删除左端定理](logarithmic-deletions-left-roots.md)保证从 \(h=0\) 起前 \(J+1\) 个根的存在、简单性和逐隙严格交错，且 \(h_{i,j}=\sqrt{j(j+i/\log k)}+O_{A,J}(1/\log k)\)。故此段的末尾间隙完全落在 (7) 的内部。再取 \(T>4/\lambda_0^2\)，由[小比例右半轴定理](small-proportion-right-half-line.md)，充分大 \(k\) 时全部 \(i\le A\log k+1\) 在 \([-T,0)\) 内简单且相邻列严格交错。后一重叠区 \(\lambda_0/2\le\lambda\le\lambda_0\) 由 (7) 含有线性多个相邻间隙。于是每列每个相邻负根间隙都有下一列的一个简单负根。

最后从 \(A_{k,0}\) 的 \(2k-1\) 个简单负根出发。按[初列插入及次数论证](fixed-deletion-adjacent-interlacing.md#拼接与次数)，若基列有 \(2k-i-1\) 个简单负根，全部相邻间隙所得的 \(2k-i-2\) 个下一列负根恰耗尽其次数。对 \(i\) 逐列归纳，即得结论。∎
