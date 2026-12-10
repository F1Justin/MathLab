# 全部内部删除比例的双鞍交错

**定理。** 对任意紧区间 \([\alpha_-,\alpha_+]\subset(0,1)\)，存在固定 \(V_0>0\)，使得在 \(x=-e^{-V}\)、\(V_0\le V\le V_0+1\) 上，等权 Jacobi–Stirling 下降多项式 \(A_{k,i}\) 具有一致的双鞍余弦渐近式，适用于所有 \(\alpha_-\le i/k\le\alpha_+\)。每列在这个固定负实区间有 \(\Theta(k)\) 个简单负根。对范围内的相邻列 \(i,i+1\)，基列的每个两端均在该区间内的相邻根间隙恰含下一列的一个简单负根。

[先前的内部双鞍](interior-deletion-saddle.md)使用 \(w\) 圆，对删除比例有 \(\sqrt3-1\) 的上限。这里将取系数轮廓换到双曲坐标，保留同一对精确时间主波。[Gessel–Lin–Zeng 原文](https://arxiv.org/pdf/1201.0622#page=17)

## 正波可以在双曲坐标直接延拓

令 \(N=2k-i\)、\(\lambda=i/N\)，写
\[
 w=2\sinh\eta,\qquad a=e^\eta,\qquad r=e^{2\eta},\qquad
 x=-e^{-V}.
\]
把[正波留数和](interior-deletion-saddle.md#两个精确波)视为 \(\eta\) 的函数
\[
 \mathcal Q^+(t,x;\eta)=\sum_{j\ge1}B_j(r,x)(x e^{e^\eta t})^j,\qquad
 B_j(r,x)=
 \frac{r^j j^{2j-1}\Gamma(1+rj)}
      {\Gamma(j)\Gamma(1+(r+1)j)}
 \,{}_0F_1(1+(r+1)j;-rxj^2).
\tag{1}
\]
它在任意固定紧矩形 \(|\Im\eta|\le\theta_0<\pi/4\) 的邻域内全纯于 \(\eta\) 和小 \(t\)，只要 \(V\) 足够大。此处 \(\Re r>0\)。原留数和的正极点与负极点互不碰合，且在整个矩形可取一致的 \(|B_j|\le C_1^j\)，由 Gamma 比的 Stirling 界与 \({}_0F_1\) 级数直接得到。写 \(K_N(\eta,V)=[t^N]\mathcal Q^+(t,x;\eta)\)。以 \(U=e^\eta t\) 取系数，在 \(|U|\le\Re V-S\) 上的绝对求和给出
\[
                        |K_N(\eta,V)|\le C e^{N\Re\eta}(\Re V-S)^{-N}.
\tag{2}
\]
这里 \(S\) 是由矩形决定的固定常数。

在 \(\eta=0\) 的邻域，\(w=2\sinh\eta\) 可逆。原两波恒等式及 \(N+i=2k\) 给出
\[
 [t^Nw^i]\mathcal Q
       =2\underset{\eta=0}{\operatorname{Res}}
             K_N(\eta,V)(2\sinh\eta)^{-i}\coth\eta.
\tag{3}
\]
因此只需围绕 \(\eta=0\) 积分。整个矩形内 \(\sinh\eta\) 唯一的零是原点，\(\coth\eta\) 也仅在那里有极点。这使两波拆分中 \(w\) 坐标的支点不限制 (3) 的轮廓。

## 右边驻点与另外三边的余量

沿用[时间系数转移](interior-deletion-saddle.md#时间系数的两主波)的 \(\kappa\)、\(B_\pm=V-\kappa\pm\mathrm i\pi\) 和 \(\beta_N=\sqrt\pi\,\Gamma(N+1/2)/\Gamma(N+1)\)。在固定正实 \(\eta\) 紧区间的窄复邻域，其两个解析主项分别为
\[
       \beta_N e^{N\eta} B_\pm^{-N} A_\pm(1+O(N^{-1})),
 \qquad A_\pm=C_r m_0(r,x)B_\pm^{-1/2}.
\tag{4}
\]
各项的相对误差是解析函数。两项之外的时间系数误差严格指数小。式 (4) 只使用 \(r\) 的局部复邻域，故适用于任何有限的正实 \(\eta\) 紧区间。完整轮廓其余部分用 (2)。

定义相位函数
\[
           \Psi_\pm(\eta)=\eta-\log B_\pm-\lambda\log(2\sinh\eta).
\]
对不含 \(-\log B_\pm\) 的部分，驻点为
\(\eta_0=\operatorname{arctanh}\lambda>0\)，其二阶导数是 \((1-\lambda^2)/\lambda>0\)。所取删除比例等价于 \(\lambda\) 处在 \((0,1)\) 的一个固定紧区间内。因 \(-\log B_\pm=-\log V+O(V^{-1})\)，在此实驻点集合的复邻域可用一致的隐函数定理，得到两驻点
\[
 \Psi_\pm'(\eta_\pm)=0,\qquad
 \eta_\pm=\eta_0+O(V^{-1}),\qquad
 Q_\pm=\Psi_\pm''(\eta_\pm)=\frac{1-\lambda^2}{\lambda}+O(V^{-1}).
\tag{5}
\]
实参数上两驻点互为共轭。将 \(B_\pm\) 改为 \(V-\kappa\) 时的驻点是实数，两种扰动的 \(\eta\) 导数仅相差 \(O(V^{-2})\)，故 \(\Im\eta_\pm=O(V^{-2})\)。

取 \(\theta_0<\pi/4\) 且 \(\sin(2\theta_0)>\max\lambda\)。在 (3) 取矩形 \(-u_*\le\Re\eta\le u_*\)、\(|\Im\eta|\le\theta_0\)，其中 \(u_*=\Re\eta_+\)。消去 \(V^{-N}\) 后，粗界 (2) 对应的实指数除以 \(N\) 是 \(f(u,\theta)+O(V^{-1})\)，其中
\[
             f(u,\theta)=u-\lambda\log|2\sinh(u+\mathrm i\theta)|.
\]
在右边 \(u=u_*\)，\(f\) 仅在 \(\theta=0\) 最大，因为
\(|\sinh(u+\mathrm i\theta)|^2=\sinh^2u+\sin^2\theta\)。
左边比右边同角度严格小 \(2u_*\)。在水平边 \(\theta=\pm\theta_0\)，有
\[
 \partial_u\big[u-\lambda\log|2\sinh(u+\mathrm i\theta_0)|\big]
   =1-\lambda\frac{\sinh(2u)}{\cosh(2u)-\cos(2\theta_0)}>0 .
\tag{6}
\]
确实，比值在非负 \(u\) 至多 \(1/\sin(2\theta_0)\)，因为
\[
  (\cosh(2u)-\cos(2\theta_0))^2
    -\sin^2(2\theta_0)\sinh^2(2u)
      =(\cos(2\theta_0)\cosh(2u)-1)^2.
\]
对负 \(u\) 比值为负。因此水平边的最大值在右端，严格低于右边正实点的最大值。

驻点指数满足 \(\Re\Psi_\pm(\eta_\pm)=f(u_*,0)-\log V+O(V^{-1})\)。三条远边及右边远离正轴的固定角宽部分，存在统一的正指数差。取 \(V_0\) 充分大，这个差支配 (2) 中固定常数造成的 \(O(V^{-1})\) 损失。因此这些部分均指数小。

## 相位、简单根及相邻列

右边靠正轴的部分经过两主波各自的驻点。以 \(\eta=\eta_\pm+\mathrm i v\) 积分，由 (5) 有 \(\Re(\Psi_\pm(\eta)-\Psi_\pm(\eta_\pm))\le-c v^2\)。先在对称小段作高斯展开，截取 \(|v|\le N^{-2/5}\)。奇次项在对称积分中消失，其余相对误差为 \(O(N^{-1})\)。外部由高斯界压小。(4) 的相对时间误差在自己的积分中也是 \(O(N^{-1})\)。考虑 (3) 的 \(\coth\eta\) 因子，令
\[
            U_\pm=\frac{A_\pm(\eta_\pm,V)\coth\eta_\pm}{\sqrt{Q_\pm}}.
\]
平方根从正实的二阶导数继续。最后 (3) 为
\[
 \frac{4\beta_N}{\sqrt{2\pi N}}|U_+|e^{N\Re\Psi_+(\eta_+)}
  \bigl(\cos\Phi_{k,i}(V)+O(N^{-1})\bigr),\qquad
                \Phi_{k,i}=N\Im\Psi_+(\eta_+)+\arg U_+ .
\tag{7}
\]
归一化误差的一次 \(V\) 导数为 \(O(1)\)。为见此，在实 \(V\) 基点的 \(c/N\) 圆盘内分别移动两主波的局部竖线，移动量 \(O(1/N)\)。连接线仍有固定指数差。其他部分不移动。两主项的共轭振幅及平均指数可用 \(\sqrt{U_+U_-}\exp(N(\Psi_+(\eta_+)+\Psi_-(\eta_-))/2)\) 解析继续，由 Cauchy 公式给出导数界。

固定 \(\eta\) 时 \(\kappa_V=O(e^{-V})\)，而 \(\Im\kappa(\eta_+)=O(V^{-2})\)。驻点条件消去 \(\eta_+'\)，所以
\[
 \Phi_{k,i}'(V)=N(\pi/V^2+O(V^{-3}))+O(1).
\]
相邻列沿 \(N=2k-i,\ \lambda=i/N\) 连续比较。驻点指数 \(N\Psi_+\) 的 \(i\) 导数为
\(\log B_+-\eta_+-\log(2\sinh\eta_+)\)，其虚部为 \(\pi/V+O(V^{-2})\)。振幅相位的改变量是 \(O(1/k)\)。因此 (7) 的相位随 \(V\) 严格增大，且相邻列相位差一致介于 \(0,\pi\) 之间，留有固定正余量。

实际根只能位于半整数 \(\pi\) 相位节点的 \(O(N^{-1})\) 邻域。值和导数误差保证每个完整节点邻域恰有一个简单负根。相位跨过的节点数为线性量级。对任意基列相邻根，下一列的相位恰跨过一个节点，由 (7) 逐隙得到严格交错。∎
