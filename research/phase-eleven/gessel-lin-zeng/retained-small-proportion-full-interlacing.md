# 固定正比例保留的全负轴严格交错

写 \(P_{k,m}=A_{k,k-m}\)，即保留 \(m\) 个带横线字母的等权 Jacobi–Stirling 下降多项式。

**定理。** 存在绝对常数 \(\varepsilon>0\) 与 \(k_0\)，对每个 \(k\ge k_0\)，
\[
             P_{k,0}\prec P_{k,1}\prec\cdots\prec P_{k,\lfloor\varepsilon k\rfloor}.
\]
每一列恰有 \(k+m-1\) 个简单负根。\(P_{k,m}\prec P_{k,m+1}\) 表示后者的每一个相邻根间隙恰含前者的一个根。起始秩和比例界是存在性常数。

此外，对任何 \(m=o(k)\) 及 \(P_{k,m}\) 的任一趋向负无穷的根 \(x\)，有
\[
                \frac{P_{k,m+1}(x)}{P_{k,m}'(x)}
                        =-\frac{k x^2}{m+1}(1+o(1)).
\tag{1}
\]

## 剩余的根处符号

首列 \(P_{k,0}\) 具有 \(k-1\) 个简单负根。[首列及相邻归纳](retained-adjacent-interlacing.md#全根计数) 为推进一列，只需在每个基列根 \(x\) 验证
\[
                         P_{k,m+1}(x)/P_{k,m}'(x)<0 .
\tag{2}
\]
事实上，这给每个内部间隙一个根。两列常数项和最高项系数都正、次数差一，所以基列最右根和零之间、最左根和负无穷之间各有一个新根。

若定理的交错部分不成立，可沿一个序列取 \(k\to\infty\)，\(m=o(k)\) 为从首列起第一次 (2) 失败的基列。由[小保留比例的任意给定右半轴](retained-sphere-right-half-line.md)，失败根必趋向负无穷。具体地，对 \(x\in[-T,0)\)，在 \([-2T,0)\) 应用该定理。根数公式保证更高次列在 \([-2T,-T)\) 中还有线性多个根，故右半轴定理第 (1) 式的右起编号交错已给出该基列根两边的高次列根及所需符号。

以下对任意 \(m=o(k)\) 以及任意基列负根 \(x\to-\infty\) 证明 (1)，从而也排除失败序列。置
\[
                 p=-1/x,\quad q=p(1-\log p),\quad N=k+m,
                 \quad \lambda=m/N,\quad i=N-2m .
\]
首先可取 \(p\ge1/(10k^3)\)。由[倒数级数](four-deletion-left-end.md#倒数级数和精确积分)，第 \(j\) 项的绝对值除以常数项等于
\[
 p^j\frac{\displaystyle\sum_{|S|=k,\ S\subset\{1,\ldots,k+j\}}
                 (\prod_{l\in S}l)e_m(l:l\in S)}
            {k!\,e_m(1,\ldots,k)}
       \le p^j\binom{k+j}{j}^3.
\]
将 \(S\) 升序排为 \(s_l\)，则 \(s_l/l\le 1+j/l\)，所以乘积比与初等对称函数比各至多为 \(\prod_{l=1}^k(1+j/l)=\binom{k+j}{j}\)。又 \(\binom{k+j}{j}\le (k+1)^j\)。当 \(p<1/(10k^3)\) 且 \(k\) 足够大时，全部 \(j\ge1\) 的上界之和小于一。

## 左侧的两条割缝与正密度

采用[球面积分恒等式 (3)–(4)](retained-sphere-right-half-line.md#球面积分)，沿用 \(H(u)=(e^u-1)/u\)，改用
\[
        \tau=p t,\qquad \sigma=-B/p,\qquad
        Y=-\frac{H(u)}{p(1-tBz)},\qquad
        \xi=\log(-U),\qquad 1+\xi+e^\xi=\sigma-J(Y)
\]
其中 \(J(Y)=Y-1-\log(-Y)\)。在零点附近取 \(U=Y\) 于 \(B=0\)。[左割缝逆函数](retained-moving-left.md#左半平面的两条割线)在去掉 \(( -\infty,0]\pm\mathrm i\pi\) 的平面取 \(|\Im\xi|<\pi\)。在 \(-y+\mathrm i\pi\) 的两侧，令 \(a_-<0<a_+\) 为 \(1+a-e^a=-y\) 的两个实解。\(\Lambda=U/(1-U)\) 的边界值之差为
\[
         r(y)=\frac{e^{a_-}}{1-e^{a_-}}
                        -\frac{e^{a_+}}{1-e^{a_+}}>0 .
\tag{3}
\]
它在零点附近为 \(\sqrt{2/y}+O(1)\)，在无穷远趋于一，故 \(r(y)\asymp1+y^{-1/2}\)。在原割缝的下侧，\(\Im\xi<\pi\) 对应 \(1-e^{a_-}>0\) 的解，故此差的顺序如 (3)。

定义
\[
 \begin{aligned}
 f(B)&=p(\sigma-J(Y))\\
     &=\frac{H(u)}{1-tBz}-B+q+
               p\big(\log H(u)-\log(1-tBz)\big),\\
 f(\beta(d))&=d,\qquad \delta=\mathrm i\pi p .
 \end{aligned}
\tag{4}
\]
在 \(|u|,|tz|,p\) 充分小及 \(|B|\le2\) 内，\(f\) 及一阶导数与 \(1-B\) 及其导数一致接近。因此 \(\beta\) 在 \(|d|\le1/2\) 上解析，靠近 \(1-d\)。两条割缝的原像为 \(B=\beta(\pm\delta-py)\)，\(y\ge0\)，下方原像对应 \(+\delta\)。在 \(u=tz=0\) 且 \(p\) 实正时，沿下方原像从端点往外，按上岸减下岸正好得到 (3)。因为 \(f'\) 近于 \(-1\)，割缝方向及跳量符号在小复邻域内保持，另一条缝取相反符号。

为保留导数界，取实基点 \(p_0\to0\)，允许 \(|p/p_0-1|\le c\) 且 \(q=p(1-\log p)\)，其中 \(c\) 足够小。固定小 \(b_0>0\)，时间外圆取 \(|B|=1+3b_0\)，取邻域使 \(f-(1-B)\) 和导数的误差均小于 \(b_0/10\)。在圆内的缝都可用 (4) 参数化，因为 \(f(B)=\pm\delta-py\) 迫使 \(p_0y\le 4b_0\)。沿缝 \(d\log|B|/dy\ge c' p_0\)，两条缝包含 \(0\le y\le b_0/p_0\)。圆上 \(\Lambda\) 一致有界，因 \(|f|\gtrsim b_0\) 排除了 \(U\to1\)，而其余 \(U\) 有 \(|U/(1-U)|=O(1)\)。

令
\[
 \begin{aligned}
 A_N(p)&=p\int_0^\infty r(y)e^{-Npy}dy,\qquad
             A_N(p_0)\asymp N^{-1}+\sqrt{p_0/N},\\
 D_N(d)&=\frac{p}{A_N(p)}
  \int_0^{b_0/p_0}
   \frac{-\beta'(d-py)\,r(y)}
        {\beta(d-py)(1-t\beta(d-py)z)}
     \left(\frac{\beta(d)}{\beta(d-py)}\right)^N dy .
 \end{aligned}
\tag{5}
\]
\(\beta'\) 表示对 \(d\) 的导数。使用 (3) 的两条跳量将 Cauchy 轮廓推到外圆，得到
\[
 [B^N]\frac{\Lambda(Y,-B/p)}{1-tBz}
   =\frac{A_N(p)}{2\pi\mathrm i}
        \left(D_N(\delta)\beta(\delta)^{-N}
                        -D_N(-\delta)\beta(-\delta)^{-N}\right)
        +O(e^{-c_1N}).
\tag{6}
\]
两条缝从截点到外圆的模均大于 \(1+c_2 b_0\)，长度有界，跳量也有界。在端点 (3) 是可积的，故无需其他围道项。

### 保留振幅的实解析性

式 (5) 对独立 \(d\) 在固定小复盘中解析。其余参数 \(u,tz\) 在固定小邻域、\(p\) 在上述相对复盘内，均有
\[
 D_N(d)=1+O(\epsilon)+O(e^{-c_3N}),\qquad
 D_{N+1}(d)-D_N(d)=O(1/N),\qquad A_{N+1}/A_N=1+O(1/N).
\tag{7}
\]
第一式中的 \(\epsilon>0\) 可任意预先取小，再取小 \(b_0\) 及参数邻域。为证明这些估计，注意
\[
   \int_0^\infty (Np_0y)^j r(y)e^{-c' Np_0y}dy
                     \le C_j A_N(p_0)/p_0
\]
对每个固定 \(j\ge0\) 成立，由 (3) 与两个 Gamma 积分即得。于是 \(A_N(p)/A_N(p_0)=1+O(c)\)，且 \(A_{N+1}/A_N\) 的估计来自额外的因子 \(e^{-py}-1\)。在 (5) 中有
\[
 \log(\beta(d-py)/\beta(d))=py(1+O(\epsilon)),\qquad
 \frac{-\beta'(d-py)}{\beta(d-py)(1-t\beta(d-py)z)}=1+O(\epsilon)
\]
只需 \(0\le y\le b_0/p_0\)。比较两个指数时，差的模至多为 \(C\epsilon Np_0 y e^{-c' Np_0y}\)，而相邻 \(N\) 的额外代价为 \(O(p_0 y)\)。遗漏的指数尾相对 \(A_N\) 指数小，故 (7) 成立。在略小邻域，固定阶导数有相同类型的界，\(p\) 的导数按 \(p\partial_p\) 计。所有独立参数为实时 \(D_N\) 为实。这一性质将使相邻列的相位误差在 \(p\) 远小于 \(1/N\) 时仍然足够小。

## 球面与标记鞍

记 \(\widetilde T_N(t)=(-p)^{-N}T_N(pt,-1/p)\)，其中 \(T_N\) 见[球面积分恒等式](retained-sphere-right-half-line.md#球面积分)。在求 \([t^m]\) 时只需保留次数至 \(m\)。在右半轴定理第 (4) 式的球面截断中，改用 \(\sigma=-B/p,\tau=pt\)。这里用固定的 \(a=\mu\) 和 \(R=C_*/\mu\)，\(C_*\) 充分大，再取 \(\mu\) 大、\(|t|\) 小，均与 \(p_0\) 无关。球面积分外部的截断余项为 \(O(e^{-c_4 N})\)。确实，第 \(r\) 项的两个缩放因子相乘抵消 \((-p)^N\) 的全部幂。对其余系数在 \(u,v\) 的充分小固定圆及 \(|B|=1-r_*/10\) 上作 Cauchy 估计，其中 \(r_*=aR^2/(1+aR^2)>0\)。这时以 \(Y=-H(u)/(p(1-v))\) 代入 (4) 的第一式，\(\Re(f/p)\) 为正且远离零，故 \(\Lambda\) 有界。所得 \(C^r e^{r_*N/4}\) 代价被径向尾 \(e^{-(N-m)r_*}\) 和 \(|t|^r\) 吸收。

在内圆盘对 (6) 的两支分别应用[球面高斯积分](retained-sphere-right-half-line.md#球面积分的驻点与尾部)，取
\[
 K=\log((1+uz)\beta(d)),\qquad K_u=K_z=0
      \ \text{于 }(u_*,z_*),\qquad G(t,d)=-K(u_*,z_*).
\]
在 \(t=0\)，有
\[
            B_{\rm c}=1+q-d,\qquad
            u_*=0,\qquad z_*=-\frac{1+p}{2B_{\rm c}},\qquad
            \det K''(u_*,z_*)=-1.
\tag{8}
\]
由隐函数定理，驻点在固定小邻域解析。为核实积分面平移的统一性，置 \(z=\mu v\)，原面为 \(v=\bar u\)，则
\[
 \mu^{-1}(K-\log B_{\rm c})=uv+O(\mu|uv|^2)+O(|u|/\mu+|t||v|).
\]
最后一项的二阶导数是 \(O(1/\mu+|t|+\mu|t|^2)\)，因为 \(\beta\) 对 \(u,tz\) 解析且导数有界。因此在 \(u,v\) 分别平移 \(u_*,z_*/\mu\) 时，边界保持固定指数损失，平移面的二次型实部一致正定，所需选择顺序与前述球面积分相同。

把单支的内圆盘积分精确定义为 \(e^{NG(t,d)}U_N(t,d)\)，即
\[
 U_N(t,d)=\frac{(N+1)\mu}{\pi}e^{-NG(t,d)}
      \int_{|u|\le R}\!
       \frac{D_N(d)\beta(d)^{-N}}{(1+\mu |u|^2)^{N+2}}dA(u),
       \qquad z=\mu\bar u .
\]
对称高斯展开给
\[
 U_N(t,d)=\frac{(1+1/N)D_N(d)|_{u_*,z_*}}
                  {(1+u_*z_*)^2\sqrt{-\det K''(u_*,z_*)}}
                     +O(1/N).
\tag{9}
\]
取 (8) 处为正的平方根。由 (7) 与固定复邻域的高斯界，\(U_N\) 解析且近于一，\(U_{N+1}-U_N=O(1/N)\)，相同界可对 \(d,t\) 求固定阶导数。独立参数为实时，原圆盘上以 \(u\mapsto\bar u\) 配对可知 \(U_N\) 为实。这里一直保留精确的 \(U_N\)，不把 (9) 的余项当作待比较的绝对相位误差。

令
\[
 g(t,d)=G(t,d)-(1-2\lambda)\log(1-pt),\qquad
 A(t,d)=U_N(t,d)\frac{1+pt}{1-pt}.
\]
驻点条件及 (4) 给出
\[
       g_t(0,d)=\frac{(1+p)^2}{2(1+q-d)}+(1-2\lambda)p .
\tag{10}
\]
实际计算为 \(\beta_t=(1+p)B_{\rm c} z_*\) 在 (8) 处成立。取 \(b\) 满足 \(b g_t(\lambda b,d)=1\)，在 \(p=q=d=\lambda=0\) 取 \(b=2\)。该解对 \(p,q,d,\lambda\) 独立解析。令
\[
   t_*=\lambda b,\qquad S=g(t_*,d)-\lambda\log b,\qquad
   d_m=e^{-m}m^m/m! .
\]
沿 \(t=t_*e^{\mathrm i\theta}\) 用[整圆归一化](small-proportion-right-half-line.md#整圆提取的统一误差)，有精确式
\[
        [t^m]A e^{Ng}
          =d_m\lambda^{-m}e^{NS}V_m(d),\qquad
        V_m(d)=A(t_*,d)F_m(d),\qquad F_m=1+O(\lambda).
\tag{11}
\]
在 \(m=0\) 取 \(d_0=\lambda^0=F_0=1\)。这是因为 \((g(t_*e^{\mathrm i\theta})-g(t_*))/\lambda=e^{\mathrm i\theta}-1+O(\lambda|e^{\mathrm i\theta}-1|^2)\)，振幅比与一的差是 \(O(\lambda|e^{\mathrm i\theta}-1|)\)，全部估计在独立的 \(d\) 复盘及 \(p\) 相对复盘一致。实参数下 \(F_m\) 及 \(V_m\) 仍实且近于一。

## 相位的相邻差和对数导数

恢复 \(d=\delta=\mathrm i\pi p\)，取
\[
    \Phi_m=N\Im S(\delta)+\arg V_m(\delta),
        \qquad B_m=A_N(p)d_m\lambda^{-m}
                           e^{N\Re S(\delta)}|V_m(\delta)|/\pi>0.
\]
由球面积分恒等式及 (6)、(11)，
\[
 P_{k,m}(-1/p)=(-1)^{N+1}N!(1+1/p)^{2k+m+1}p^{k+1}
                           B_m(\sin\Phi_m+E_m),
            \qquad |E_m|+|p\partial_p E_m|=O(e^{-c_5N}).
\tag{12}
\]
符号来自 \([\sigma^N]=(-p)^N[B^N]\)、\([\tau^m]=p^{-m}[t^m]\) 及 \(x=-1/p\)。这里只需吸收时间外圆和球面外部的指数余项。在 \(|t|=|t_*|\) 上提取时，\(|b|^{-m}\) 和 \((1-pt)^{-i-1}\) 至多损失 \(e^{O(m)}\)，\(d_m^{-1}\) 和 \(A_N^{-1}\) 是多项式量级，且 \(S\to0\)。复邻域内也可用 \(\pm\delta\) 两支之平均指数与振幅乘积平方根作共同解析归一。这给出 (12) 的导数界，因 \(p\) 有固定比例复圆盘。

由 (10) 和 \(g(0,d)=-\log(1+q-d)\)，在 \(p=q=0\) 有
\[
       S(d)=-\log(1-d)+\lambda(1-\log(2(1-d)))+O(\lambda^2).
\tag{13}
\]
这是在 \(\lambda=0\) 展开 (11) 的驻点指数。因而 \(\partial_d S\) 和 \(\partial_\lambda\partial_d S\) 在原点都等于一。利用 \(p\partial_p q=-p\log p\to0\)，独立实参数下的实解析性给
\[
 \begin{aligned}
      p\partial_p\Im S(\delta)&=\pi p(1+o(1)),\\
      \Im(S+(1-\lambda)\partial_\lambda S)(\delta)
                                &=2\pi p(1+o(1)).
 \end{aligned}
\tag{14}
\]
第二行括号内正是沿 \(N=k+m,\lambda=m/N\) 的连续导数 \(\partial_m(NS)\)。

振幅满足
\[
    p\partial_p\arg V_m(\delta)=O(p),\qquad
    \arg V_{m+1}(\delta)-\arg V_m(\delta)=o(p).
\tag{15}
\]
为见第一式，\(\log V_m(d)\) 在固定 \(d\) 盘有界且 \(d=0\) 时取实值。\(p\partial_p\) 对独立的 \(d\) 可用相对圆盘的 Cauchy 估计，代入 \(d=\mathrm i\pi p\) 后虚部至多 \(O(p)\)，链式导数的另一项也为 \(O(p)\)。第二式中，\(t_*\) 在相邻列只移动 \(O(1/N)\)，(9) 给 \(U_{N+1}-U_N=O(1/N)\)，而两个 \(F_m\) 的对数分别是 \(O(\lambda+1/N)\)。故在独立 \(d\) 盘上两列的对数差是 \(o(1)\)，它在 \(d=0\) 实值，用 \(d\) 导数界便得 (15)。

综合 (14)、(15)，
\[
      p\partial_p\Phi_m=\pi Np(1+o(1)),\qquad
      \Phi_{m+1}-\Phi_m=2\pi p(1+o(1)).
\tag{16}
\]
在基列零点 \(\sin\Phi_m=O(e^{-c_5N})\)，且 \(p\gtrsim k^{-3}\)。故下一列括号内的值为 \(2\pi p\cos\Phi_m(1+o(1))\)，基列括号的 \(x\) 导数为 \(\pi N p^2\cos\Phi_m(1+o(1))\)。两列在 (12) 外部的符号相反，遂得 (2)。

最后，由 (13) 及 (9)、(11)，
\[
 \Re\big((N+1)S_{m+1}-NS_m\big)\to1-\log2,\quad
 |V_{m+1}/V_m|\to1,
\]
其中第一式沿 \(m\) 积分 \(S+(1-\lambda)S_\lambda\)。又
\[
 \frac{d_{m+1}((m+1)/(N+1))^{-m-1}}
      {d_m(m/N)^{-m}}
        =\frac{N+1}{e(m+1)}(1+1/N)^m.
\]
由 (7) 得 \(B_{m+1}/B_m\sim N/[2(m+1)]\)。把 (12) 的其余幅度比 \((N+1)(1+1/p)\) 和括号处的比 \(2/(Np)\) 合并，得到 (1)。这也排除了原定理的全部可能失败序列。∎
