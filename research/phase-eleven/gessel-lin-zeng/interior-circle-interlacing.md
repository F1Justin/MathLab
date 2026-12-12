# 内部比例在任意负实紧区间的交错与锐利根处比值

取 \(x=-s<0,\ V=-\log s,\ h=1+s,\ N=2k-i,\ \beta=(k-i)/k\)。用[第一象限时间转移](interior-quadrant-transfer.md)的
\[
 Z=(\sqrt{w^2+4h}-w)/2,\quad P=-Z^2,\quad
 T(w)=-Z\Omega(P),\quad L=\sqrt{w^2+4h},
 \qquad \mathcal S=-N\log T(w)-i\log w .
\]
以 \(\mathrm i\) 表示虚数单位，\(i\) 表示删除数。[统一驻点定理](interior-unified-saddle.md)在上半平面给出唯一的 \(P_*\)。令
\(w_*=(h+P_*)/\sqrt{-P_*}\)，其中根号取正实部。

**定理。** \(w_*\) 在第一象限。令 \(\beta\) 在 \((0,1)\) 的任意紧区间，\(x\) 在任意给定负实紧区间。则充分大 \(k\) 下，\(A_{k,i}\) 在此区间的根均简单，每个根 \(x=-s\) 满足
\[
 \boxed{\displaystyle
 \frac{A_{k,i+1}(x)}{A_{k,i}'(x)}
   =\frac{s}{N^2 h}\,
       \frac{\Im(T(w_*)/w_*)}{\Im(1/\Omega(P_*))}
                       \bigl(1+O(k^{-1})\bigr)>0 .}
\tag{1}
\]
两相邻列在此区间严格交错。在每个长度为正的固定负实区间，每列有 \(\Theta(k)\) 个根。所有估计对上述紧集一致。

## 作为标记平方函数的时间势

在上半平面 \(Y\)，取第一象限的 \(w=\sqrt Y\)。令
\[
            D(w)=wT_w/T,\qquad G(Y)=-D(w)/(2Y).
\]
证明 \(G\) 是实线上正测度的 Cauchy 变换。先写
\[
       I_j=\int_0^1\frac{t^j\,dt}{1-ht-Pt(1-t)},\qquad
       D(w)=\left(-1+\frac{2P}{P+h}\frac{I_2}{I_1}\right)^{-1}
\tag{2}
\]
如[第一象限转移的式 (10)](interior-quadrant-transfer.md#最大值原理与指数精度的局部主项)。在整个闭上半平面的有限 \(P\) 处，\(I_2/I_1\) 都在第一象限。实边界上由[统一驻点式 (12)](interior-unified-saddle.md#两个矩的严格半平面不等式)，有
\[
       I_1=C+\mathrm i D_0,\qquad I_2=t_0(I_1-c_0),
       \qquad D_0,t_0,c_0>0 .
\]
故比值虚部为正。若 \(C\le0\)，实部为正。若 \(C>0\)，同一证明中有 \(c_0<D_0\)，故 \(Cc_0<C^2+D_0^2\)。在内部 \(I_1\) 无零点，在闭上半平面无穷远该比值一致趋于一。分别对实部、虚部使用最小值原理得证。

在 \(Y>0\) 上，\(-h<P<0\)，故 \(\Im D>0\)。在 \(Y<0\) 上，若 \(-4h\le Y<0\)，则 \(|P|=h,\ \Im P\ge0\)，从而 \(P/(P+h)\) 的实部为 \(1/2\)，虚部非负。若 \(Y<-4h\)，则 \(0<P<h\)。两种情形皆有 \(\Im D<0\)。于是 \(\Im G(Y+\mathrm i0)<0\) 对一切非零实 \(Y\) 成立。

由 \(T\) 在 \(w=0\) 邻域解析非零，\(G(Y)=O(|Y|^{-1/2})\) 于零点。无穷远处 \(P\to0\)，由 (2) 有 \(G(Y)=1/(2Y)+O(|Y|^{-2})\)。在其他实边界点 (2) 都连续，包括 \(Y=-4h\)。将下半平面函数定义为 \(\overline{G(\bar Y)}\)，在上下半圆分别用 Cauchy 公式，原点小弧与无穷远大弧均消失，得
\[
      G(Y)=\int_{\mathbb R}\frac{d\mu(t)}{Y-t},\qquad
      d\mu(t)=-\frac{1}{\pi}\Im G(t+\mathrm i0)\,dt .
\tag{3}
\]
密度可积且可积对数矩有限。因 \(G=-\partial_Y\log T(\sqrt Y)\)，积分一次并取实部得
\[
       -\log|T(w)|=C_s+\int_{\mathbb R}\log|w^2-t|\,d\mu(t).
\tag{4}
\]

## 严格圆周极大与径向极小

令 \(w=e^{u+\mathrm i\theta},\ 0\le\theta\le\pi/2\)。对固定 \(u\)，(4) 中的对数为
\[
       \tfrac12\log(e^{4u}+t^2-2te^{2u}\cos(2\theta)).
\]
它对 \(\cos(2\theta)\) 凹，对 \(t\ne0\) 严格凹。对
\(\phi(u,\theta)=k^{-1}\Re\mathcal S\)，有
\(\phi_\theta=(N/k)\Im D\)。上节证明这一导数在左端正而右端负。于是每个半径在开角区间内有唯一极大点 \(\theta(u)\)，且 \(\phi_{\theta\theta}<0\) 于此处，由 (4) 在内部二次求导即可看出。令 \(M(u)=\phi(u,\theta(u))\)，则
\[
          M''=\phi_{uu}-\frac{\phi_{u\theta}^2}{\phi_{\theta\theta}}>0,
\]
因为 \(\phi\) 调和。当 \(u\to-\infty\)，\(T\) 趋于非零极限，当 \(u\to+\infty\)，\(|T|\asymp e^{-u}\)。由 \(0<i<N\)，\(M\) 在两端都趋于正无穷。因此有唯一极小点，对应的 \(w\) 在第一象限且是 \(\mathcal S\) 的驻点。

在该点 \(D=-i/N\)，由 (2) 得
\[
         (1-\beta)P I_2+\beta(P+h)I_1=0 .
\]
这正是[统一驻点](interior-unified-saddle.md)的 \(P I_2-\beta(1-I_0)=0\)，故对应 \(P=P_*\)，并且 \(w=w_*\)。写
\[
      H_*=k^{-1}(w\partial_w)^2\mathcal S\big|_{w=w_*},
      \qquad B_*=\frac1{\sqrt2\,\pi\sqrt{L_* T_*}\sqrt{H_*}} .
\]
\(\Re H_*>0\)，第二个根号取正实部，第一个根号取[时间转移](interior-quadrant-transfer.md)的支。驻点在参数的局部复邻域内解析，在给定实紧集上离坐标轴有正距离。因而任意充分小的固定角窗外有一致严格的指数损失，角窗内有一致的二次下降。

## 精确的标记系数与导数

记 \(T_*=T(w_*)\)、\(\mathcal S_*=\mathcal S(w_*)\)，\(\beta_N=\sqrt\pi\,\Gamma(N+1/2)/\Gamma(N+1)\)，并设
\[
 U_{k,i}=\frac{\beta_N}{\sqrt{2\pi k}} B_* e^{\mathcal S_*},
 \qquad
 R_{k,i}=[w^i]Q_N(w,-s)=\frac{x A_{k,i}(x)}{N!h^{3k-i+1}} .
\]
则
\[
 \begin{aligned}
 R_{k,i}&=4\Re U_{k,i}+O(|U_{k,i}|/k),\\
 \partial_V R_{k,i}
        &=4\Re\bigl(U_{k,i}\,\partial_V\mathcal S_*\bigr)+O(|U_{k,i}|).
 \end{aligned}
\tag{5}
\]
事实上在半径 \(|w_*|\) 上，因 \(Q_N(-w)=(-1)^N Q_N(w)\)，\(N+i=2k\)，Cauchy 积分等于第一象限弧积分的实部乘四，积分元为 \(d\theta/(2\pi)\)。外弧上用[闭象限上界 (3)](interior-quadrant-transfer.md)与严格指数差，误差相对 \(|U_{k,i}|\) 指数小。对 \(\partial_V\) 亦然。为此先固定实基点的半径、角窗及外弧，在 \(V\) 的一个固定实邻域里对
\[
                Q_N(w,-e^{-V})w^{-i}e^{-\mathcal S_*(V)}
\]
仍有统一指数损失。它在固定小复邻域有 \(e^{Ck}\) 粗界，由[时间转移的式 (8)](interior-quadrant-transfer.md#最大值原理与指数精度的局部主项)即得。上下半圆盘的双常数估计给出更小复邻域上的指数损失，再用 Cauchy 估计即可。各处可用有限覆盖，半径在求导时始终固定。

内弧用[单波式 (2)](interior-quadrant-transfer.md)，此式的解析误差可直接求导。将 \(\theta-\arg w_*=v/\sqrt k\)，则
\[
                  \mathcal S-\mathcal S_*
           =-H_*v^2/2+C_3v^3/\sqrt k+O(v^4/k).
\]
在 \(|v|\le k^{1/12}\) 内展开，三次指数项与一次振幅项的积分均因奇性为零，余项由高斯乘多项式控制，相对误差 \(O(k^{-1})\)。其余部分有 \(e^{-c k^{1/6}}\) 损失。求导时，在固定 \(w\) 的积分内，主项多乘以 \(\partial_V\mathcal S\)，除以 \(k\) 后仍是有界解析振幅。其驻点值等于 \(k^{-1}\partial_V\mathcal S_*\)。其余振幅导数只需 \(O(1)\) 界。这就得到 (5)。

## 根处符号与交错

[两条严格相位不等式](interior-unified-saddle.md)给出
\[
       \partial_V\mathcal S_*=\frac{N}{\Omega(P_*)},
       \qquad E_*=\exp(\partial_i\mathcal S_*)=\frac{T_*}{w_*},
       \qquad \Im(1/\Omega(P_*))>0,\quad \Im E_*>0 .
\tag{6}
\]
这里 \(i\) 作连续参数，固定 \(k,V\)。其二阶导数作用于 \(\mathcal S_*\) 为 \(O(1/k)\)，\(B_*\) 的相对变化为 \(O(1/k)\)。又 \(\beta_{N-1}/\beta_N=1+O(1/k)\)，故
\(U_{k,i+1}=U_{k,i} E_*(1+O(1/k))\)。
在 \(R_{k,i}=0\) 处，写 \(U_{k,i}=|U_{k,i}|e^{\mathrm i\psi}\)，则 \(\cos\psi=O(1/k)\)、\(|\sin\psi|=1+O(k^{-2})\)。由 (5)–(6)
\[
 \frac{R_{k,i+1}}{\partial_V R_{k,i}}
       =\frac{\Im E_*}{N\Im(1/\Omega(P_*))}\,(1+O(1/k)),
\]
且分子、分母均非零。由 \(dx/dV=s\) 及 \(R\) 的归一化，左侧等于
\((Nh/s)A_{k,i+1}/A_{k,i}'\)。这证明了 (1)。

最后，\(\partial_V\arg U_{k,i}=N\Im(1/\Omega(P_*))+O(1)\asymp k\)。完整的相邻余弦极值间至少有一根，且每个根只能在余弦零点的 \(O(1/k)\) 相位邻域内。由 (5) 的导数式，该邻域内导数同号，故恰有一根。相邻列相位差由 (6) 在模 \(2\pi\) 意义下落在 \([\delta,\pi-\delta]\) 内，某个 \(\delta>0\) 对紧集一致。将实区间略向两边扩张以覆盖端点附近的完整相位区间，各相邻根之间便恰有另一列一个根，且给出所述线性根数。∎
