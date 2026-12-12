# 满高 Schubert 板的行间交错只剩有界宽度

**定理。** 有绝对整数 \(M\)，使秩 \(n\ge2\) 的任意满高板只要有至少 \(M\) 列，追加任意一行后，单位权的 \(Z_n\) 严格交错 \(Z_{n+1}\)，行差 \((Z_{n+1}-(1+t)Z_n)/t\) 严格交错 \(Z_n\)。三者分别有 \(n,n+1,n-1\) 个简单负根。\(M\) 与秩无关。这里没有算出 \(M\) 的数值。

允许每个选列集 \(S\) 有独立指定的有限非负权 \(a(S)\)，空集权一。使用新行时该集的贡献再乘任意 \(\delta(S)\in[0,1]\)。旧列高均为 \(n-1\)，实际延长若干列对应于 \(S\) 含有延长列时取一，其余取零。以下任一条件都足够，允许增大同一个绝对常数 \(M\)。

1. 每个有正权的非空集至少含 \(M\) 列。
2. 存在 \(p_j\in[0,1]\)，满足 \(a(S\cup\{j\})\ge p_j a(S)\) 对 \(j\notin S\) 成立，且 \(\sum_j p_j\ge M\)。特别地，独立列权 \(w_j\) 只需 \(\sum_j\min(1,w_j)\ge M\)。

证明的要点是同时估计强制新行项和旧行项。当选列数相对于秩趋于零时，两项的首阶抵消决定最终符号。下文的复积分对任意慢的选列数增长都适用。

## 根处的不等式

沿用[半秩选列定理](half-row-extension.md)的齐次坐标及公式 (1)–(4)。写
\[
 x=\frac{1+t}{1-t},\quad s=\sqrt{1-x^2},\quad v=-s^2/4,\quad
 A_j=\frac{P_j^{(1,1)}(x)}{j+1},\quad E=A_{n-1}.
\]
在旧行 \(L\) 的任意正根，\(0<x<1\)，\(E\ne0\)，且
\[
 r=A_n/E\in[0,2x],\qquad
 \kappa_0=\begin{cases}x-1/r&xr>1,\\0&xr\le1,\end{cases}
 \qquad \kappa=\frac n{n+3}\kappa_0.
\]
指定 \(m\ge1\) 列时写 \(F_{n,m}=vD_{n,m}\)，\(R_m=\binom n{m+1}E-F_{n-1,m+1}\)。由旧行根方程和行差公式，
\[
 \sum_{S\ne\varnothing} a(S)D_{n,|S|}/E=4r/s^2,\qquad
 R_0/E=4n(1-xr)/((n+3)s^2).
\]
故从各项减去 \(\kappa D_{n,m}\)，连同 \(R_0\) 留下非负余量。需要控制
\[
 P_m=\frac{R_m+\delta R_{m-1}-\kappa D_{n,m}}{\binom n{m+1}E},
 \qquad 0\le\delta\le1,\quad 1\le m<n.                       \tag{1}
\]

**引理。** 有绝对常数 \(c>0,m_0\)，对 \(m_0\le m<n\) 一致有 \(P_m\ge c((m+1)/n)^2\)。所有 \(1\le m<n\) 都有 \(|P_m|\le C n^8\)。

当 \(m\ge\lfloor n/2\rfloor\)，下界已由[半秩选列定理的 (3)](half-row-extension.md#旧行根上需要的符号)给出。余下设
\[
 j=m+1,\qquad T=j/n\le1/2,\qquad Y=T/(1-T),\qquad
 \rho=s+T,\quad d=|1-xr|.
\]
以下常数都是绝对的。符号 \(\lesssim,\asymp\) 分别表示单向和双向的常数倍控制。

## 系数公式和粗界

取 \(a=x+\mathrm i s\)，定义
\[
 D(w)=(w-a)(w-\bar a),\quad
 C(w)=\frac{1+xw-\sqrt{D(w)}}2=xw+vw^2\mathcal A(w),
 \qquad \mathcal A(w)=\sum_{k\ge0}A_kw^k=\frac1{1-C(w)} .
\]
根号在原点取一。以下 \(y\) 仅为取二项式系数的标记，写
\[
 q=(1+y)^{-1},\qquad \lambda=1-q,\qquad b=1+\delta y .
\]
由长度 \(N\) 且有 \(\ell\) 个回返块的路径有 \(N-\ell\) 个正内部时刻，得
\[
 \begin{split}
 H(y)&=\frac{[w^{n+1}]}{vE}
 \left\{ b C(w)-
    (b v q^2w^2+\kappa\lambda w)\frac{C(w)}{1-qC(w)}\right\},\\
 P_m&=\binom nj^{-1}[y^j](1+y)^n H(y).                     \tag{2}
 \end{split}
\]
事实上，分式中 \(C^\ell\) 有因子 \(q^{\ell-1}\)。第二项的两部分分别产生
\(\binom{n-1-\ell}{j}+\delta\binom{n-1-\ell}{j-1}\) 和 \(\binom{n-\ell}{j-1}\)。这也说明 \((1+y)^nH(y)\) 是多项式。两部分中 \(\ell=N\) 对应 \(N=n-1,n\)，乘回 \((1+y)^n\) 后至多一次，故在 \(j\ge2\) 时可略去。

半圆分布的矩公式 \(\mathcal A(w)=\mathbb E[1/(1-(x+\mathrm i s X)w)]\) 中，\(X\) 在 \([-1,1]\) 具有密度 \(2\sqrt{1-X^2}/\pi\)。公式可由偶矩 \(\mathrm{Cat}_k/4^k\) 展开。故 \(|A_k|\le1\)，单位圆盘内 \(\Re\mathcal A>1/2\)，从而 \(|C|\le1\)。对 \(1\le\ell<N\le n\) 有
\[
              |[w^N]C^\ell/v|\lesssim \ell(1+n^2s^2).        \tag{3}
\]
把幂函数在 \(xw\) 展开一次，线性项给至多 \(\ell\)。余项模至多 \(\ell^2 |v|^2|\mathcal A|^2\)，因为两点连线在单位圆盘内。在半径 \(1-1/n\) 上 \(|\mathcal A|^2\) 的圆周均值为 \(O(n)\)，得 (3)。

又由[倒推能量界](half-row-extension.md#向低秩递推的界)，\(u_k=A_{n-1-k}/E\) 满足 \(|u_{k+1}|\le |u_k|+\binom{n+2}3/\binom{n+1-k}3\)，故 \(|E|^{-1}=|u_{n-1}|\lesssim n^3\)。在 (2) 中略去 \(\ell=N\)，各二项式与 \(\binom nj\) 的比至多 \(n\)，得到引理的粗界。

若 \(ns<1\)，从矩公式得 \(E\) 有绝对正下界。确实 \(|x+\mathrm i sX|^{n-1}\ge x^{n-1}\)，辐角的绝对值至多 \((n-1)\arcsin(1/n)<1\)。并且
\[
 |A_n-xE|\le s\left|\mathbb E[X((x+\mathrm i sX)^{n-1}-x^{n-1})]\right|
 \le n s^2 ,
\]
故 \(\kappa\lesssim ns^2\)。定 \(j\to\infty\)，上列两类二项式比依次为 \(O(e^{-T\ell/2})\)、\(O(T e^{-T\ell/2})\)，由下降阶乘逐因子比较即得。(3) 给 \(P_m=1+\delta j/(n-j+1)+O(s^2/T^2+ns^2/T)\)，误差为 \(O(1/j)\)。下文取 \(ns\ge1\)。

## 旧行分母

需要精确到端点量级的估计
\[
                     |E|^{-1}\lesssim n^{3/2}\sqrt{s}\,(s+d).             \tag{4}
\]
对概率密度 \(3(1-u^2)/4\) 的 Jacobi 核 \(K=\sum_{k<n} A_k(x)^2/h_k\)，
\(h_k=6/((k+1)(k+2)(2k+3))\)。Christoffel–Darboux 和导数公式给
\[
 K=\frac{n(n+1)(n+2)}6\frac{E^2}{s^2}
     \{n(s^2+(x-r)^2)+2r(r-x)\}
 \lesssim n^4 E^2 (s+d)^2/s^2 .
\]
这里 \(s^2A_n'=n(E-xA_n)\)，\(s^2E'=(n+2)(xE-A_n)\)，且 \(|x-r|\lesssim s^2+d\)，\(s\ge1/n\)。

为证 \(K\gtrsim n/s^3\)，令 \(x=\cos\theta\)，\(k=\lfloor(n+1)/2\rfloor\)，取
\[
 J(u)=\left(\frac{\sin(ku/2)}{k\sin(u/2)}\right)^4,\qquad
 p(\cos\phi)=J(\phi-\theta)+J(\phi+\theta).
\]
这是次数小于 \(n\) 的多项式，\(p(x)\ge1\)。用 \(J(u)\lesssim(1+n\,\mathrm{dist}(u,2\pi\mathbb Z))^{-4}\) 和 \(|\sin\phi|\le s+\mathrm{dist}(\phi\pm\theta,2\pi\mathbb Z)\)，得积分 \(\int_0^\pi |p(\cos\phi)|^2\sin^3\phi\,d\phi\lesssim s^3/n\)。再对正交展开用 Cauchy–Schwarz 即得所需下界，证明了 (4)。

## 两个分支点的主项

在 \(y\) 的小圆盘 \(|y-Y|\le c_0 T\) 内考虑 (2)，其中 \(c_0>0\) 为足够小的绝对常数。当 \(s\ge K_0T\) 时还考虑整个圆周 \(|y|=Y\)，其中 \(K_0\) 是足够大的绝对常数。后一情形中 \(T\) 很小。这两处都称为主区域。记
\[
 \mathscr D(w)=\lambda(1-qxw)+v q^2w^2,\qquad
 U(w)=b-\frac{bv q^2w^2+\kappa\lambda w}{\mathscr D(w)}
     =\frac{\lambda\{b(1-qxw)-\kappa w\}}{\mathscr D(w)} .
\]
若 \(C_+,C_-\) 是二次方程的两支，\((1-qC_+)(1-qC_-)=\mathscr D\)。因此 (2) 大括号内的两支之差恰是 \(C_+-C_-\) 乘以 \(U\)。

令 \(L_*(w)=l_0+l_1w\) 为 \(U\) 在 \(a,\bar a\) 的线性插值，置
\[
 \mathcal P(y)=
     \frac{1+\mathrm i(r-x)/s}{2} U_0(a)
    +\frac{1-\mathrm i(r-x)/s}{2} U_0(\bar a),                 \tag{5}
\]
其中 \(U_0\) 用 \(\kappa_0\) 代替 \(\kappa\)。定义用于比较的正尺度
\[
 \mathcal M=
 \begin{cases}
    T^2/\rho^2 + T s^2 d/\rho^4,&xr\le1,\\
    T^2(\rho^2+d^2)/\rho^4,&xr>1 .
 \end{cases}                                                \tag{6}
\]
将证在整个主区域内一致有
\[
                     H(y)=\mathcal P(y)+O(\mathcal M/j).       \tag{7}
\]

### 分支附近的插值界

在 \(w=a,\bar a\) 处，\(\mathscr D(w)=(\lambda\mp\mathrm i qsw/2)^2\)，上号配 \(a\)。在 \(y=Y\) 时，平方前的模与 \(\rho\) 同阶。小复扰动仍有此界，当 \(s\ge K_0T\) 时整个圆周也有此界。因 \(\mathscr D'=O(\rho)\) 在有界 \(w\) 上成立，故两点周围半径 \(c_1\rho\) 的圆盘内都有 \(|\mathscr D|\asymp\rho^2\)。

在这两个圆盘内，\(U\) 及 \(U-b\) 的模分别至多为常数乘以
\[
        A=\frac{T(\rho+\kappa)}{\rho^2},\qquad
        B=\frac{s^2+\kappa T}{\rho^2}.
\]
记 \(J_0=\min(A,B)\)。缩小圆盘一个固定倍数后有
\[
 |l_1|\lesssim J_0/\rho,\qquad
 |U(w)-L_*(w)|\lesssim J_0|D(w)|/\rho^2 .                    \tag{8}
\]
事实上可用两圆盘并集的边界作插值余项积分，分母含 \((z-a)(z-\bar a)(z-w)\)，在边界每个因子模均至少为常数乘以 \(\rho\)，周长为 \(O(\rho)\)。常数 \(b\) 插值无误，故两种界可取小。这也覆盖两点相互接近的情况。

### 切口和外圆

将根号写成两个主支 \(\sqrt{1-aw}\sqrt{1-\bar a w}\)。在半径 \(1+c_2\rho\) 的圆盘内，沿 \(a,\bar a\) 向外作径向切口，\(c_2>0\) 取得充分小。这个区域没有 \(1-qC\) 的零点。更精确地，若 \(R=\rho+|1-w|\)，则有
\[
                      |1-q C(w)|\gtrsim R .                 \tag{9}
\]
先在 \(|w|\le1\) 看 \(1+2y-xw+\sqrt D\)。在 \(y=Y\) 时，根号实部非负，故总实部至少为 \(1-x\Re w+2Y\)。若 \(s\ge1/64\) 已足够，因为 \(1-x\ge s^2/2\)。否则 \(x>0.99\)。若 \(|\Im w|\le s/2\)，用 \(\Re D=(\Re w-x)^2+s^2-(\Im w)^2\ge3s^2/4\) 控制 \(s\)。若 \(|\Im w|>s/2\) 且 \(\Re w\le x\)，根号虚部与 \(\Im w\) 异号或为零，故总虚部的模控制 \(|\Im w|\)。最后若 \(\Re w>x,\ |\Im w|>s/2\)，则 \(|\Im w|\le s,\ \Re D\ge0\)，所以 \(|\Im\sqrt D|\le\sqrt{(1-x)s}\le s/8\)，总虚部的模仍控制 \(|\Im w|\)。因此有 (9)，同理允许主区域中的 \(y\) 扰动。外环中沿半径从单位圆延伸，因
\[
 |(\sqrt D)'|\lesssim 1+\sqrt{s/\operatorname{dist}(w,\{a,\bar a\})},
\]
总变化至多 \(O(c_2\rho+\sqrt{c_2\rho s})\)。这证明 (9)，也适用于切口两侧的边界值。

在 (2) 的大括号中减去 \(L_* C\)。沿两道切口，写 \(w=(1+u)a\) 或 \((1+u)\bar a\)。由 (8) 所得跳跃量至多为
\(O(J_0[u(s+u)]^{3/2}/\rho^2)\)。用 Cauchy 公式将系数积分变形到外圆和切口，后者对 \(H\) 的误差至多
\[
 \frac{C J_0}{\rho^2 s^2 |E|}
 \int_0^{c_2\rho} e^{-cnu}[u(s+u)]^{3/2}\,du
       \ \lesssim\ \frac{J_0(s+d)}{n\rho^2},                 \tag{10}
\]
末步用了 (4) 和 \(ns\ge1\)。

外圆上须避免损失一个随 \(n\) 增长的因子。再减去一次多项式 \(b-L_*\)，被积函数的分子成为
\[
       W=(b-L_*)(C-1)-(bv q^2w^2+\kappa\lambda w)\frac C{1-qC}.
\]
有 \(|C-1|\lesssim R,\ |b-L_*|\lesssim BR/\rho\)，后式由一个插值点的值与 (8) 得出。因此 \(|W|\lesssim B R^2/\rho\)。在外圆上，每个分支点到 \(w\) 的距离都至少为常数乘以 \(R\)。这是因为径向距离至少 \(c_2\rho\)，而 \(|1-a|\le2s\)。故每条弧上的当前支可解析延拓到 \(w\) 周围半径 \(c_3R\) 的圆盘，取 \(c_3\) 充分小时，导数界和 (9) 保留同样的估计。Cauchy 估计给出前四阶角导数界 \(O(B R^{2-k}/\rho)\)。

逐弧对系数积分分部积分四次。切口端点有 \(R\asymp\rho\)，各边界项至多 \(O(B\rho^{1-k}n^{-k-1})\)，\(0\le k\le3\)。最后一项用 \(\int R^{-2}\,d\arg w=O(1/\rho)\)，得 \(O(B/(n^4\rho^2))\)。计入外圆半径和归一化，外圆总误差至多
\[
       \frac{C B\rho^2 e^{-cn\rho}}{s^2|E|}
                 \ \lesssim\ \frac{J_0(s+d)}{n\rho^2}.
\]
确实两边之比由 (4) 至多为常数乘以
\((B/J_0)(n\rho)^4(ns)^{-3/2}e^{-cn\rho}\)，且 \(B/J_0\lesssim \rho/T\le n\rho\)。

### 恢复主项

插值部分的精确系数是
\[
       l_0+l_1 A_{n-2}/E=l_0+l_1(2x-r)+\frac{3l_1(x-r)}{n-1}.
\]
末项由 (8) 受 (10) 控制。前两项正是 (5) 使用 \(\kappa\) 的形式。改用 \(\kappa_0\) 时，插值值与斜率的改变量分别为 \(O(\kappa_0 T/(n\rho^2))\) 和 \(O(\kappa_0 T/(n\rho^3))\)，从一个插值点移到 \(2x-r\) 的距离为 \(O(s+d)\)。故这一步误差为 \(O(\kappa_0 T(\rho+d)/(n\rho^3))\)。

当 \(xr>1\) 时，\(\kappa_0\lesssim d\)，用 \(J_0\le A\) 即知全部误差为 \(O(\mathcal M/j)\)。当 \(xr\le1\) 时，取 \(J_0=\min(T/\rho,s^2/\rho^2)\)，直接得 \(J_0(s+d)\le T+s^2 d/\rho^2\)。这就证明了 (7)。

## 主项符号和取系数

置 \(h=1+\lambda\)。在 \(w=a\) 处用 \(1-qxa=\lambda-\mathrm i qsa\)，并把分母除以 \(a^2\)，得到 \((2\lambda x-\mathrm i h s)^2/4\)。对另一支将 \(\mathrm i\) 改为 \(-\mathrm i\)。先在实 \(\lambda\) 上使用
\[
 (1+\mathrm i(r-x)/s)\bar a=r+\mathrm i(rx-1)/s .
\]
将右边乘以 \((2\lambda x+\mathrm i h s)^2\) 取实部得到下式的 \(D_*\)，再多乘 \(\lambda x-\mathrm i s\) 后取实部得到 \(R_*\)。所得有理恒等式也适用于复参数。于是
\[
 \begin{split}
 \mathcal P(y)&=\frac{4\lambda(b\,R_*-\kappa_0 D_*)}
                       {(4\lambda^2x^2+h^2 s^2)^2},\\
 R_*&=4\lambda^3x^2+h\lambda(3-\lambda)s^2
                     +(1-rx)h q^2 s^2,\\
 D_*&=4\lambda x h-r(4\lambda x^2+h^2s^2).
 \end{split}                                                 \tag{11}
\]
主区域内分母的模与 \(\rho^4\) 同阶。我们证明
\[
     \mathcal P(Y)\gtrsim\mathcal M,\qquad
     |\mathcal P(y)|\lesssim\mathcal M\quad\text{在主区域内}.  \tag{12}
\]
若 \(xr\le1\)，在 \(Y\) 处三项非负，前两项之和与 \(T\rho^2\) 同阶，第三项与 \(ds^2\) 同阶。复上界同样直接。

若 \(xr>1\)，有 \(x>1/\sqrt2\)，且抵消后
\[
 R_*-\kappa_0D_*=\lambda x
     \left\{r(4-q^2s^2)+4h/r-4(2-\lambda)hx\right\}.            \tag{13}
\]
在主区域内大括号为 \(O(T^2+s^2+d^2)\)。为看清一次项消失，先以 \(x=1,s=0\) 代入大括号，所得为 \(4((r-1)^2/r+\lambda(1/r-1)+\lambda^2)\)，且 \(|r-1|\lesssim s^2+d\)。参数还原只改变 \(O(s^2)\)。同样 \(|yR_*|\lesssim T(T^2+s^2+d^2)\)，复上界成立。

下界取 \(y=Y,\lambda=T,q=1-T\)。设 \(A_*=4-q^2s^2\)。由平方恒等式
\[
 rA_*+4h/r=2\sqrt{4hA_*}+
             \left(\sqrt{rA_*}-2\sqrt{h/r}\right)^2 .
\]
括号平方记为 \(V\)。由
\[
 A_*-(2-T)^2hx^2=(3-T)T^2+(3+2T-4T^2+T^3)s^2
\]
及 \(\sqrt{hA_*}+(2-T)hx\le4\sqrt h\)，(13) 的右边至少为
\[
        Tx\{\sqrt h((5/2)T^2+3s^2)+V\}.
\]
额外项 \(\delta Y R_*\) 的负部至多 \(T q h\,rx s^2\le2Ts^2\)。因 \(3/\sqrt2>2\)，相加后仍有下界 \(cT(T^2+s^2+V)\)。而 \(r\) 与 \(2\sqrt{h/A_*}\) 的差的平方受 \(V\) 控制，后者所比较的数为 \(1+O(T+s^2)\)。于是 \(d^2\lesssim V+T^2+s^2\)，证明 (12)。

最后在 \(y=Y e^{\mathrm i\theta}\) 上对 (2) 取系数。归一化的核为
\[
 \frac{(1+Y)^n}{Y^j\binom nj}
          (1-T+T e^{\mathrm i\theta})^n e^{-\mathrm i j\theta}.
\]
其圆周均值为一，模至多 \(C\sqrt j\, e^{-cj\theta^2}\) 对 \(-\pi\le\theta\le\pi\) 成立。这由 Stirling 界及 \(1-T\ge1/2\) 得出。取固定小角 \(\theta_0>0\)，使 \(|\theta|\le\theta_0\) 落在主区域小圆盘的内半盘。由 (7)、(12) 和 Cauchy 导数估计，
\[
               H(y)=\mathcal P(Y)+O(\mathcal M(|\theta|+1/j)).
\]
若 \(s\ge K_0T\)，余弧已由 (7)、(12) 和指数衰减控制。

若 \(1/n\le s<K_0T\)，有 \(1\le ns\le K_0j\)。对余弧把 (2) 展开成有限和，先将 \(q\) 的幂与 \((1+y)^n\) 相乘，避免 \(Y=1\) 的表面奇点。每个求和项的核中，若含 \(q^k\)，归一化后其模至多
\[
 C\sqrt j\,(1-T)^k
       \left|1-T+T e^{\mathrm i\theta}\right|^{n-k}
              \lesssim\sqrt j\,e^{-c j}\qquad(0\le k\le n).
\]
其中 \(\lambda=yq\) 已提取一个 \(y\)。由 (3)，各 \(N=n-1,n\) 的 \(\ell<N\) 项的绝对系数 \(|[w^N]C^\ell/v|\) 之和至多 \(C n^2(1+j^2)\)，\(\ell=N\) 的一项也至多 \(4n^2\)。再用 (4) 得
\[
  |E|^{-1}\lesssim \sqrt j(j+nd),\qquad
  n^2(s^2+\kappa T)\lesssim j^2+\mathbf1_{xr>1}jnd .
\]
因而除指数衰减外，全部费用由 \(j\) 的固定多项式乘以 \(1+nd\)（若 \(xr\le1\)）或 \(1+(nd)^2\)（若 \(xr>1\)）控制。由 (6)，第一种情形 \(\mathcal M\gtrsim1+nd/j^3\)，第二种 \(\mathcal M\gtrsim1+(nd/j)^2\)。故余弧的贡献为 \(o(\mathcal M/j)\)，即使 \(j\) 增长得任意慢也成立。

综上，\(P_m=\mathcal P(Y)+O(\mathcal M/\sqrt j)\)。由 (6)、(12) 和 \(\rho\le3/2\)，下界成立，引理得证。

## 从选列集回到整板

记 \(a_m\) 为所有 \(m\) 元集的权和。第一种条件下，可行的非空选列项由引理均给严格正贡献。大小为 \(n\) 的集合只多出 \(\delta R_{n-1}=\delta E\)，更大的项为零。没有可行正权项时 \(r=0\)，空集本身给严格正贡献。

第二种条件下设 \(D_*=\sum p_j\)。双计数给 \((m+1)a_{m+1}\ge(D_*-m)a_m\)。令 \(m_* = m_0+12\)。当 \(D_*\ge 2m_*\) 且 \(n\ge2m_*+2\) 时，写 \(b_m=a_m\binom n{m+1}\)，便有
\[
            b_{m+1}\ge c_* n b_m\quad(0\le m<m_*)
\]
其中 \(c_*>0\) 只依赖于 \(m_*\)。因 \(b_0=n\)，有 \(b_{m_*}>0\)。引理表明 \(m<m_0\) 的非空项总损失至多 \(C n^8\sum_{1\le m<m_0}b_m=O(n^{-5}b_{m_*})\)，而 \(m_*\) 处的正贡献至少为 \(c n^{-2}b_{m_*}\)。其余项均已非负。故充分大的 \(n\) 一致成立。

对剩余的每个固定 \(n\ge3\)，有
\[
 \frac{b_{m+1}}{b_m}\ge
 \frac{(D_*-m)(n-m-1)}{(m+1)(m+2)}
 \qquad(0\le m\le n-2,\ D_*>n).
\]
于是 \(\sum_{m=1}^{n-2}b_m=O_n(b_{n-1}/D_*)\)，而 \(m=n-1\) 处由半秩定理的 (3) 至少贡献 \(b_{n-1}/32\)。与粗界合用，对充分大的 \(D_*\) 得所需符号。在 \(n=2\) 时 \(R_0=2E,R_1=E\) 直接给出符号。有限个秩的常数取最大即可，整个证明无须 \(\delta(S)\) 随包含关系单调。

这样在所有旧行正根处行差与 \(E\) 同号。反射给负根，奇秩中点处的符号由只含成对步的路径和空集非零项给出。由 \(L_+=xL+vB\) 及 \(L_+(\pm1)=(\pm1)^{n+1}\) 逐隙得到严格交错，换回 \(t\) 即得定理。∎

本证明沿用[按回返块展开](../../../phase-ten/schubert/positive-density-full-columns.md)的二次方程。式 (2) 把两种回返标记合并后再取系数，(8)–(10) 在两分支点同时插值，保留了 \(m/n\to0\) 时 (13) 的消去。

[精确代数复核](check_unbounded_selection.py)用整数多项式插值核对 (11)、(13) 及其平方恒等式，另用正时刻计数和回返卷积两路核对 (2) 至秩 12。运行 `python3 -B check_unbounded_selection.py`。
