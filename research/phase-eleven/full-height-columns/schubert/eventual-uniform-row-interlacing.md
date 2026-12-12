# 满高 Schubert 板在充分大秩下的全宽度行间严格交错

**定理。** 存在绝对整数 \(N\)。对每个 \(n\ge N\)，从任意多列、每列高 \(n-1\) 的满高旧板出发，追加任意一行，均有
\[
 Z_n\ \text{严格交错}\ Z_{n+1},\qquad
 \frac{Z_{n+1}-(1+t)Z_n}{t}\ \text{严格交错}\ Z_n .
\]
三者分别有 \(n,n+1,n-1\) 个简单负根。每个选列集的权可独立取有限非负数，空集权一。同一集合在两秩共享其权，使用新行的项还允许乘以任意独立因子 \(\delta\in[0,1]\)。秩门槛与列数、权重、延长方式均无关。

结合[绝对宽度定理](unbounded-selection-interlacing.md)，单位权的满高旧板只剩有限多个秩、宽度与延长列数的组合。两个门槛仍未显式化。本定理要求旧板满高。

## 统一的根处检验

沿用[绝对宽度定理的记号和引理](unbounded-selection-interlacing.md#根处的不等式)。在旧行正根取
\[
 0<x<1,\quad s=\sqrt{1-x^2},\quad S=s^2,\quad v=-S/4,\quad
 E=A_{n-1},\quad r=A_n/E\in[0,2x],\quad d=xr-1 .
\]
本篇的 \(d\) **带符号**。写 \(a=n/(n+3)\)，当 \(d>0\) 时置 \(\kappa=ad/r\)，否则置零。设 \(a_m\) 为大小 \(m\) 的总权，\(\delta_m\) 为该大小使用新行时的加权平均因子。置 \(F_{n,0}=A_n,\ F_{n,m}=vD_{n,m}\) 对 \(m\ge1\)，并记
\[
 R_m=\binom n{m+1}E-F_{n-1,m+1},\qquad R_{-1}=0 .
\]
由[行差公式](full-height-row-difference.md)，需在
\[
  \sum_{m=0}^{n-1}a_m F_{n,m}=0
 \quad\text{时证明}\quad
  \sum_{m=0}^{n-1}a_m(R_m+\delta_m R_{m-1})/E>0 .             \tag{1}
\]
大小 \(n\) 另有非负项 \(a_n\delta_n\)，可略去。由于 \(R_0/E=-4ad/S\) 及旧行根方程，我们也可以对 \(m\ge1\) 逐项证明
\[
                  (R_m+\delta_m R_{m-1}-\kappa D_{n,m})/E>0. \tag{2}
\]
若没有正权非空项，则 \(r=0\) 直接成立。由前文引理，(2) 在 \(m\ge m_0\) 一致成立，其中 \(m_0\) 为绝对常数。

反设存在 \(n\to\infty\) 的失效序列，选一个使 (1) 失败的正根。取子列使 \(ns\) 趋于无穷或收敛到某个有限的 \(c\ge0\)。

## 当 \(ns\) 趋于无穷

对每个固定 \(m\ge1\) 证明 (2)。写
\[
 M(w)=\sum_{N\ge0} A_N w^N,\qquad
 X_{k,N}=[w^N]M(w)^k,\qquad U_{k,N}=X_{k,N}/E.
\]
[回返公式](full-height-row-difference.md#满高选列与强制首行的互补关系)给出
\[
 \begin{split}
 F_{n,m}&=\sum_{i=0}^m(-1)^i\binom{n+1}{m-i}X_{i+1,n},\\
 R_m&=\sum_{i=0}^m(-1)^i\binom n{m-i} X_{i+2,n-1}.
 \end{split}                                                \tag{3}
\]
从 \(M=1+xwM+vw^2 M^2\) 展开 Catalan 幂，或用 Lagrange 反演，得
\[
 X_{k,N}=\sum_{b=0}^{\lfloor N/2\rfloor}
       \frac{k(N+k-1)!}{b!(b+k)!(N-2b)!}v^b x^{N-2b}
   =\binom{N+k-1}{k-1}\frac{A_{N+k-1}^{[k-1]}(x)}
                                      {A_{N+k-1}^{[k-1]}(1)} .             \tag{4}
\]
方括号上标为导数。第二个等号也可直接对和式检查，它满足
\(S f''-(2k+2)xf'+N(N+2k+1)f=0\)，在一处等于上述二项式，恰为 Jacobi 方程求导后的归一化。

当 \(k\) 固定，\(N=n,n-1\) 时，
\[
       U_{k,N}=O_k\left(\frac{s+|d|}{s^k}\right).
                                                               \tag{5}
\]
确实，邻近固定个秩的 \(A_l/E=O_k(1)\)，且
\((A_{l-1}-xA_l)/E=O_k(S+|d|)\) 对 \(n\le l\le n+k\) 成立。初值是 \(-d\)，用
\(A_{l+1}-xA_l=l(xA_l-A_{l-1})/(l+3)\) 逐步得到。由 \(S A_l'=l(A_{l-1}-xA_l)\)，再将 Jacobi 方程逐次求导，有
\[
     |A_l^{[i]}/E|\lesssim_k (n/s)^i(1+|d|/s).
\]
每一步系数为 \(O_k(1/S)\) 与 \(O_k(n^2/S)\)，使用 \(ns\ge1\) 即可。在一处的 \(i\) 阶导数为
\(l^{\underline i}(l+3)^{\overline i}/(2^i(i+1)!)\)，故得 (5)。

前三个必要的量可算得更精确。由 (4)、\(A_{n+1}/E=1+2d-3d/(n+3)\) 及微分方程，
\[
 \begin{split}
 U_{2,n-1}&=-4ad/S,\\
 U_{2,n}&=4(r-xd/S)+O((1+|d|/S)/n),\\
 U_{3,n-1}&=-12(1+2d)/S+O((1+|d|/S)/(nS)).
 \end{split}                                                   \tag{6}
\]
第二式精确为 \(4(n+1)(r-a x d/S)/(n+4)\)，第三式直接使用 \(12 A_{n+1}''/((n+4)(n+5)E)\)。

令 \(b_m=m/(n+1-m)\)，将 (3) 代入
\[
      V_m=\frac{S(R_m+\delta_m R_{m-1}-\kappa D_{n,m})}
                   {4\binom n m E}.
\]
由 (5)–(6)，
\[
 \begin{split}
 V_m={}&-ad+\kappa r\\
 &+b_m\left(3(1+2d)-a\delta_m d+\kappa r
              -4\kappa(r-xd/S)+\mathcal E_m\right),\\
 \mathcal E_m={}&O_m\left(\frac{(1+|d|/s)(1+\kappa/s)}{ns}\right).
 \end{split}                                                   \tag{7}
\]
这里 \(\binom{n+1}m/\binom n m=1+b_m\)，\(\binom{n+1}{m-1}/\binom n m=b_m(1+O_m(1/n))\)。在 \(R_m\) 内从 \(i=2\) 起，除出 \(b_m\) 后的余项由 \(O_m((s+|d|)/(ns^2))\) 控制，后续每阶多一个 \(O_m(1/(ns))\)。在 \(\kappa D_{n,m}\) 中从 \(i=2\) 起相应为 \(O_m(\kappa(s+|d|)/(ns^3))\)。\(\delta_m R_{m-1}\) 中从 \(i=1\) 起也受 (7) 的误差控制。

若 \(d\le0\)，则
\[
        V_m=a|d|+3b_m+O_m(b_m|d|)+o_m(|d|+b_m)>0.
\]
误差中的 \(b_m |d|/(ns^2)=O_m(|d|/(ns)^2)\)，故允许 \(d\) 任意接近零。若 \(d>0\)，首行恰好消去，且
\[
       V_m/b_m=3+(3-\delta_m)d+\frac{4x^2d^2}{(1+d)S}
                          +o_m(1+d^2/S)>0 .
\]
此处 \(x^2>1/2,\ 0<d\le1\)。至此所有固定 \(m<m_0\) 也满足 (2)，排除 \(ns\to\infty\)。

## 有界频率的极限函数

设 \(ns\to c<\infty\)。写 \(g(z)=2J_1(z)/z,\ g(0)=1\)。对固定 \(m\) 定义
\[
 G_0(z)=g(z),\qquad
 G_m(z)=-\frac{z^2}{4m!}\int_0^1 (1-u)u^m g(z\sqrt u)\,du \quad(m\ge1).
\]
在 \(x=\sqrt{1-z^2/n^2}\) 处有局部一致的展开
\[
               n^{-m}F_{n,m}(x)=G_m(z)+J_m^*(z)/n+O_m(n^{-2}) .           \tag{8}
\]
这里 \(J_m^*\) 是某个整函数，不需算出。由 (4)，
\(n^{1-k} X_{k,n}\) 的极限是
\(k\sum_{b\ge0}(-z^2/4)^b/(b!(b+k)!)\)。对 \(b\le n^{1/4}\) 展开有限个阶乘比的乘积与 \(x^{n-2b}\) 至一次，二次余项在固定紧集上由
\(O_k((1+b)^4/n^2)\) 乘以绝对级数项控制。这来自乘积中各因子相对一的偏差绝对值和为 \(O_k((1+b)^2/n)\)。更大的 \(b\) 对任意固定逆幂都可略去，因为下降阶乘归一化后至多一，递增的因子只有固定个，分母含两个阶乘。代入 (3)，对 \(m\ge1\) 利用
\[
 \sum_{i=0}^m\frac{(-1)^i(i+1)}{(m-i)!(b+i+1)!}
       =\frac{b}{m!\,b!(b+m)(b+m+1)}
\]
即得 (8)，该等式用二项式的交错部分和即可验证。

在同一 \(x\) 取相邻阶，即将 (8) 的 \(z\) 换为 \((1+1/n)z\) 或 \((1-1/n)z\)。因所有列都延长时
\(F_{n+1,m}-xF_{n,m}=v(R_m+R_{m-1})\)，且 \(R_{m-1}=O_m(n^m)\)，故当 \(c>0\) 时
\[
 \begin{split}
 E&\longrightarrow g(c),\qquad n(A_n-E)\longrightarrow c g'(c),\\
 \frac{R_m}{n^{m+1}}&\longrightarrow
        \frac{g(c)}{(m+1)!}-G_{m+1}(c)
      =-\frac4{c^2}\{mG_m(c)+cG_m'(c)\}.
 \end{split}                                                    \tag{9}
\]
第二行的第一个表达式直接来自 \(R_m\) 的定义。第二个表达式来自两秩的差，(8) 中未知的一次修正精确相消。

以下使用三个符号事实。

* 若 \(c>0,\ g(c)=0\)，则 \(g'(c)\ne0\)，且 \(G_m(c)/g'(c)>0\) 对所有 \(m\ge1\) 成立。这是[完整标记的矩不等式](../../../phase-ten/schubert/many-flags.md#strict-moment-inequalities-at-every-bessel-node)，该文中 \([z^m]\mathcal G(z,c)=c^mG_m(c)\)。
* 若 \(c>0,\ g(c)\ne0\)，置 \(h_m(c)=G_m(c)/g(c)\)。有 \(h_0=1\)，而对每个 \(m\ge1\) 有 \(h'_m(c)<0\)。事实上，以 \(u=z^2\) 为自变量，有限秩的比值 \(n^{-m}F_{n,m}/A_n\) 将上半平面映入下半平面。因为 [gamma 根隙与留数](full-height-root-monotonicity.md#motion-of-the-whole-polynomial)给出 \(F_{n,m}/A_n\) 在 gamma 变量中是上半平面自映射，而变量代换为 \(-u/(4(n^2-u))\)。由 (8) 取极限，分母在上半平面无零点，这也可由有限秩分母全实根与 Hurwitz 定理得到。极限不是常数，在零点附近一次系数为 \(-1/(4m!(m+1)(m+2))\)。故在解析的正实点其导数严格为负。若首个非常数 Taylor 项次数大于一，则上方虚部会变号。最后用 \(2c>0\) 换回 \(c\)。
* 在上项情形，若 \(i<k\)，不可能同时 \(h_i(c)<0\) 和 \(h_k(c)>0\)。对有限秩，在每个无极点的负 gamma 区间，各比值随 gamma 变量严格增加，同一根隙中的零点随选列数向右移动，见[满高根序定理](full-height-root-monotonicity.md#moving-the-selected-set-roots)。最左一段各比值为正，最右一段各非空比值为负，原点为共同零点。在内部根隙，较早过零的比值仍负时，较晚过零的必负。若极限出现所述严格反序，(8) 会给出同样的有限秩反序。

## Bessel 节点及零频率

若 \(c=0\)，则 \(E\to1\)，所有固定 \(m\ge0\) 均由 \(R_m\) 的定义及 \(G_{m+1}(0)=0\) 得 \(R_m/(\binom n{m+1} E)\to1\)。对随 \(n\) 趋于无穷的 \(m<n\) 也成立。事实上只要 \(ns\) 有界，由[回返块的粗界 (3)](unbounded-selection-interlacing.md#系数公式和粗界)，
\[
 |F_{N,k}|\le C s^2\sum_{\ell=1}^{N-k}\ell\binom{N-\ell}k
       = C s^2\binom{N+1}{k+2},\qquad k\ge1,\quad N=n-1,n.                 \tag{10}
\]
故 \(F_{n-1,m+1}/\binom n{m+1}=O((m+2)^{-2})\)。抽取固定或趋于无穷的下标子列即知所有 \(R_m/E\) 同时为正，排除这一情形。

若 \(c>0,\ g(c)=0\)，则 \(E\to0\)。只需对每个固定 \(1\le m<m_0\) 核对 (2)。由 (9)，\(R_m/n^{m+1}\to-G_{m+1}(c)\)，而 \(D_{n,m}/n^{m+2}\to-4G_m(c)/c^2\)，两个极限均与 \(g'(c)\) 异号。若 \(E\) 与 \(g'(c)\) 异号，由
\[
                 n(xr-1)E=n(xA_n-E)\longrightarrow c g'(c)
\]
得 \(\kappa=0\)，(2) 成立。若同号，则 \(n\kappa\to+\infty\)，故 (2) 中减去的项占优，仍得到严格正号。两种情形均用到了 \(R_{m-1}=O_m(n^m)\)。

## 其余端点位置的加权比较

现在 \(c>0,\ g(c)\ne0\)。将 (1) 中的权按 \(a_m\binom n{m+1}\) 归一化为概率。每个大小对应两个实数
\[
   f_{n,m}=\frac{n F_{n,m}}{\binom n{m+1}E},\qquad
   b_{n,m}=\frac{R_m+\delta_m R_{m-1}}{\binom n{m+1}E}.
\]
若 (1) 失败，则在平均 \(f=0\) 的条件下平均 \(b\le0\)。固定这些点，在平均 \(f=0\) 的概率中极小化平均 \(b\)，可取至多两个大小。确实有三个或更多正坐标时，存在非零的扰动保持总质量和平均 \(f\)，沿不增加目标的方向移动至某一坐标消失。这里仅在给定 \(x\) 上作线性比较，不要求新概率来自另一块棋盘。

抽子列使这两个下标各自固定或趋于无穷，概率也收敛。趋于无穷者由 (10) 满足
\[
           f_{n,m}=O(1/(m+2)),\qquad
           b_{n,m}\ge 1-o(1).
\]
后式用到 \(R_{m-1}/(\binom n m E)\to1\)，故即使 \(\binom n m/\binom n{m+1}\) 很大，其附加项仍非负。对固定大小，(8)–(9) 给出
\[
 f_{n,m}\longrightarrow (m+1)!\,h_m,\qquad
 b_{n,m}\longrightarrow -\frac{4(m+1)!}{c^2}
      \left\{m h_m+c h_m'+\frac{cg'}g h_m\right\}.
\]
将固定下标的极限概率乘 \((m+1)!\) 记作 \(p_m\)，逃向无穷的总概率记为 \(p_\infty\)。对平均 \(f\) 取极限，对平均 \(b\) 取下极限，后者只用到无穷下标项的下界，得到
\[
      \sum_m p_m h_m=0,\qquad
      0\ge p_\infty-\frac4{c^2}
                   \left(\sum_m m p_m h_m+c\sum_m p_m h_m'\right).         \tag{11}
\]
第一式和符号次序给出 \(\sum m p_m h_m\le0\)。事实上正号所在下标均小于负号所在下标，在两者之间取一个数并从 \(m\) 中减去即可。若有任何正权的固定非空大小，导数和严格为负。否则第一式迫使 \(p_0=0\)，于是 \(p_\infty=1\)。两者均与第二式矛盾。

每一种极限都已排除，故有统一的 \(N\)。按[根处符号计数](unbounded-selection-interlacing.md#从选列集回到整板)，负根由反射得到，中点由成对步直接判号，最后在两端各补一根即得两组严格交错。∎
