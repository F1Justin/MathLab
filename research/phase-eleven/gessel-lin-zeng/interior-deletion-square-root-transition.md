# 线性删除比例的平方根过渡区左端根

设 \(A_{k,i}\) 为等权 Jacobi–Stirling 下降多项式，令 \(x_{k,i,j}\) 表示从负无穷数起的第 \(j\) 个负根。固定 \(0<\alpha_-<\alpha_+<1\) 和 \(C>0\)。设 \(i/k\in[\alpha_-,\alpha_+]\) 且 \(1\le J_k\le C\sqrt{k}\)，记
\[
 f(a)=a\log(1+1/a)=i/k,\qquad
 f'(a)=\log(1+1/a)-1/(1+a).
\]
充分大的 \(k\) 下，两列 \(A_{k,i},A_{k,i+1}\) 的前 \(J_k+1\) 个负根均简单。对 \(1\le j\le J_k\)，一致有
\[
 x_{k,i,j}=-\frac{k(1+a)}{ja}(1+o(1)),\qquad
 x_{k,i+1,j}-x_{k,i,j}=\frac{1+o(1)}{j a^2 f'(a)}.
\tag{1}
\]
因此 \(x_{k,i,j}<x_{k,i+1,j}<x_{k,i,j+1}\)。下文还给出倒数坐标 \(h=-k/x\) 的 \(o(1)\) 精度相位定位。式 (1) 把[临界对数窗](interior-deletion-critical-log-left-roots.md)推进到任意固定倍数的 \(\sqrt{k}\)。

## Gamma 积分的两个指数项

用[反向级数与精确 Gamma 积分](interior-deletion-leftmost-roots.md#大标记下的倒数极限)的记号 \(\mathcal B_k\) 和 \(H_k\)。此节把 \(a\) 当作积分变量，写
\[
 A=1+a,\quad c(a)=A/a,\quad d=h c(a),\quad s=1+|h|,\quad
 E=k^{-d}c(a)^d\Gamma(d)/\pi,\quad
 \ell=d[\psi(d)+\log c(a)-\log k].
\]
令 \(H=4J_k+4\)。在 \(\Re h\in[h_0,H]\)、\(|\Im h|\le c_0\) 的条带上一致估计，也允许稍微扩大此条带。常数 \(h_0>0\) 稍后取定，\(c_0/h_0\) 充分小。\(a\) 位于所需正实紧区间的固定小复邻域，记 \(\vartheta=\arg a\)。各对数选取在正实时实值的支，\(d\) 在右扇区，且 \(|d|\asymp s\)。

设
\[
\begin{aligned}
 D_k(h,a)&=\exp\left[-\frac{d\ell}{ka}-\frac{d^2}{2ka}
               +\frac{(\ell+d)^2-\pi^2d^2}{2kA}
               +\frac{(\ell-d)^2-\pi^2d^2}{2k}\right],\\
 \Phi(h,a)&=d-\frac{d^2}{ka}
                  +\frac{d}{k}\left(\frac{\ell+d}{A}+\ell-d\right),\\
 T_k(h,a)&=\frac{\mathcal B_k(-h/k,ka)}{\mathcal B_k(0,ka)\,E D_k(h,a)} .
\end{aligned}
\tag{2}
\]
我们将证明在整个固定小复邻域上
\[
 |T_k(h,a)-\sin(\pi\Phi(h,a))|
 \le C_1\,\frac{s(\log k)^3}{k}\,
       \exp\left(C_1 s|\vartheta|+
                         \frac{C_1 s^2(\log k)^2}{k}\vartheta^2\right).
\tag{3}
\]
所有常数可统一选取，只依赖比例区间、\(C\) 和固定复邻域。

沿用[固定复角窗的剪尾与旋转](interior-deletion-square-root-left-roots.md#旋转积分在固定角窗上的估计)。原实轴被积因子 \(H_k(u,v)\) 的上界只失去 \(O(\sqrt{H/k}\log k)=o(1)\) 的 Gamma 衰减速率。故可剪成固定方形 \([\varepsilon k,C_0 k]^2\)，再旋转 \(u\) 段到 \(\arg A\)。旋转端弧上 \(\delta=O(H)\)，Gamma 比的放大是 \(e^{O(H\log k)}\)。选小 \(\varepsilon\) 和大 \(C_0\) 后，实轴剪尾与端弧的 Gamma 权均为 \(e^{-c k}\)，这里已经计入实轴上复 Gamma 归一可能造成的 \(e^{O(k)}\) 因子。除以 \(E D_k\) 只损失 \(e^{O(H\log k+(\log k)^2)}\)。

置 \(u=kAz,\ v=kv_0\)，且 \(Z=z-1,\ Y=v_0-1,\ D=|Z|+|Y|\)。旋转后两条完整射线的 Gamma 密度为
\[
 g_{K}(t)=\frac{K^{K+1}}{\Gamma(K+1)}t^K e^{-Kt}\quad(t>0),
 \qquad K=kA,\ k .
\]
在选定方形内，两密度的绝对值之积至多 \(C_2 k e^{-c_1 kD^2}\)。记 \(\delta=\sqrt{(ka)^2/4+huv/k}-ka/2\)。在 \(D\le B_0\log k/\sqrt{k}\) 内，
\[
\begin{aligned}
 \delta&=d+d(Z+Y)-d^2/(ka)
             +O(sD^2+s^2D/k+s^3/k^2),\\
 \log\frac{\Gamma(1+ka)}{\Gamma(1+ka+\delta)}
       &=-\delta\log(ka)-\frac{\delta(\delta+1)}{2ka}
                        +O\bigl(s^3/k^2+s/k^2\bigr).
\end{aligned}
\tag{4}
\]
第一式从平方根展开，第二式沿 \(t=0\) 至 \(t=\delta\) 积分
\(\psi(1+ka+t)=\log(ka)+(t+1/2)/(ka)+O((1+|t|)^2/k^2)\)。

反射公式将 \(H_k/E\) 写成 \(e^R\sin(\pi\delta)\)，其中
\[
 R=(d-\delta)\log k+(\delta-d)\log c(a)+\delta\log(z/v_0)
      +\log\Gamma(\delta)-\log\Gamma(d)-\frac{\delta(\delta+1)}{2ka}
      +O(s^3/k^2+s/k^2).
\]
由 \(\psi'(d)=O(1/s)\)、(4) 以及 \(s=O(\sqrt{k})\)，分别得到
\[
 R\pm \mathrm i\pi\delta
 =-\frac{d\ell}{ka}-\frac{d^2}{2ka}
       \ \pm\mathrm i\pi\left(d-\frac{d^2}{ka}\right)
       +P_{1,\pm} Z+P_{2,\pm}Y
       + O\left(\frac{s(\log k)^3}{k}\right),
\tag{5}
\]
其中 \(P_{1,\pm}=\ell+d\pm\mathrm i\pi d\)，\(P_{2,\pm}=\ell-d\pm\mathrm i\pi d\)。例如 \(\delta\log(z/v_0)=d(Z-Y)+O(sD^2+s^2D/k)\)，而 \(\log\Gamma(\delta)\) 的线性化余项为 \(O(|\delta-d|^2/s)\)。乘 \(\log k\) 后，(4) 的第一式余量至多 \(C_3 s(\log k)^3/k\)。[Gamma 和 digamma 的复扇区展开](https://dlmf.nist.gov/5.11)

方形内 \(D>B_0\log k/\sqrt{k}\) 的原被积因子由[原振幅界](interior-deletion-square-root-left-roots.md#旋转积分在固定角窗上的估计)给出
\[
 |H_k/E|\le C_4 e^{C_4 s|\vartheta|+C_4 s\log k\,D+C_4 s^2\log k/k}.
\]
取 \(B_0\) 充分大，密度的 \(e^{-c_1 kD^2}\) 吸收线性项，除以 \(D_k\) 后仍得到 \(e^{-c_2(\log k)^2+C_4 s|\vartheta|}\) 的尾界。式 (5) 的线性指数积分也可补足到完整两条射线。方形内用同样的高斯尾估计，固定方形外用 \(g_K\) 的指数尾，线性指数只改变 Gamma 速率 \(O(\sqrt{k}\log k)=o(k)\)。式 (5) 的常数指数除以 \(D_k\) 后至多 \(e^{O((\log k)^2+s|\vartheta|)}\)。

完整线性指数积分为
\[
 M(K,P)=\int_0^\infty g_K(t)e^{P(t-1)}\,dt
       =e^{-P}(1-P/K)^{-(K+1)}
       =e^{P^2/(2K)}\left(1+O\left(\frac{s(\log k)^3}{k}\right)\right).
\tag{6}
\]
这里 \(|P|=O(s\log k)\) 且
\((|P|/k)+(|P|^2/k^2)+(|P|^3/k^2)=O(s(\log k)^3/k)\)。为在 (5) 的积分误差中控制绝对权，写 \(K=x+\mathrm i y\)、\(P=u+\mathrm i v\)。以 \(g_K\) 的绝对质量 \(O(1)\) 为基准，取模积分与 \(|M(K,P)|\) 的比正是复二项比
\[
 \frac{|(1-P/K)^{K+1}|}{(1-u/x)^{x+1}}.
\]
其对数为
\[
 \frac12\left(\frac{u^2}{x}-\Re\frac{P^2}{K}\right)
       +O\left(\frac{s(\log k)^3}{k}\right)
   =\frac{x(v-yu/x)^2}{2|K|^2}
       +O\left(\frac{s(\log k)^3}{k}\right).
\tag{7}
\]
\(\ell\) 的 \(h\) 导数为 \(O(\log k)\)、角导数为 \(O(s\log k)\)，故
\(\Im \ell=O(\log k+s\log k\,|\vartheta|)\)。对四个 \(P\)，有
\(|v-yu/x|=O(s+\log k+s\log k\,|\vartheta|)\)。由 \(s=O(\sqrt{k})\)，(7) 至多 \(O(1+s^2(\log k)^2\vartheta^2/k)\)。

将 (6) 代入 (5)，两个指数项的主项恰为 \(D_k e^{\pm\mathrm i\pi\Phi}\)。由 (2)，\(\partial_h\Phi=O(1)\)、\(\partial_\vartheta\Phi=O(s)\)，并且实 \(h,a\) 给实 \(\Phi\)。所以 \(|e^{\pm\mathrm i\pi\Phi}|\le C_5 e^{C_5s|\vartheta|}\)。结合 (7) 的绝对积分界、(5) 的一致余量与已经压低的尾项，得到 (3)。选用扩大的条带和小复邻域时，同一推导仍成立。

## 解析移动的取系数半径

令 \(a_*>0\) 满足 \(\sum_{l=1}^k ka_* /(l+ka_*)=i\)，并记
\[
 V=\sum_{l=1}^k\frac{ka_*l}{(l+ka_*)^2}=k a_*f'(a_*)+O(1),\qquad
 \mathcal L(h,a)=\log\mathcal B_k(0,ka)+\log E+\log D_k(h,a).
\]
由 Riemann 和，\(a_*=a(i/k)+O(k^{-1})\)。用 \(\mathcal D=a\partial_a\) 表示对数导数。固定阶 \(a\) 导数下，\(\log E\) 的导数规模是 \(O(s\log k)\)，\(\log D_k\) 的是 \(O(s^2(\log k)^2/k)\)。相应的混合 \(h,a\) 导数分别是 \(O(\log k)\) 与 \(O(s(\log k)^2/k)\)。

存在全纯 \(a_s=a_s(h)\) 使 \(\mathcal D\mathcal L(h,a_s)=i\)，且
\[
 a_s-a_*=O(s\log k/k),\qquad a_s'(h)=O(\log k/k),\qquad
 V_s=\mathcal D^2\mathcal L(h,a_s)=V+O(s\log k).
\tag{8}
\]
确实在 \(b=\log(a/a_*)\) 中，基准方程线性项为 \(Vb\)，余项为 \(O(k|b|^2+s\log k)\)，故半径 \(C_6 H\log k/k\) 的圆上可用 Rouché 得唯一解；再用局部方程得到第一项及隐函数导数。实 \(h\) 时 \(a_s\) 实正，由 \(a_s'\) 的界知条带上 \(\arg a_s=O(\log k/k)\)。

取 \(w=ka_s(h)e^{\mathrm i\theta}\) 的整圆，同时抽取 \(i\) 和 \(i+1\)。在固定小角窗内设
\[
 K_h(\theta)=\exp\{\mathcal L(h,a_s e^{\mathrm i\theta})
                       -\mathcal L(h,a_s)-\mathrm i i\theta\},
 \qquad G(\theta,h)=T_k(h,a_s e^{\mathrm i\theta}).
\]
此窗内 \(|K_h(\theta)|\le e^{-c_3 k\theta^2}\)。因为一阶项由鞍方程消掉，\(\mathcal D^2\log\mathcal B_k(0,ka)\) 在正基点为 \(V\asymp k\)，在该窗内由三阶 \(O(k)\) 界及 (8) 保持实部 \(\ge c_4 k\)。两项附加振幅的二阶导数为 \(o(k)\)。

只保留 \(|\theta|\le\theta_k=B\log k/\sqrt{k}\) 的近弧。对固定角窗以内的远弧，(3) 给
\[
 |G(\theta,h)|
 \le C_7\exp\{C_7 s|\theta|+C_7 s^2(\log k)^2\theta^2/k\},
\]
其中 \(\arg a_s=O(\log k/k)\) 可吸收进常数。故 \(K_hG\) 的远弧质量小于任意固定负次幂。在固定角窗外，沿用[反向级数的组合角衰减](interior-deletion-leftmost-roots.md#取系数的两个相邻指数)，取正半径基准 \(|ka_s|\)。对级数指数 \(q\le k/4\)，每一积项选中至少 \(k/4-O(1)\) 个 \(l\in[k/2,k]\)，使固定窗外相位损失 \(e^{-c_5 k}\)，而按正半径对这些项求绝对和至多 \(e^{O(H\log k)}\) 倍的 \(\mathcal B_k(0,k|a_s|)\)。对 \(q>k/4\)，未乘 \(y^q\) 的界是 \(e^{O(k)+3q}\) 倍，乘 \(|y|^q\le(H/k)^q\) 后为超指数小。把基准换成 \(\mathcal B_k(0,ka_s)\) 只损失 \(e^{O(k|\arg a_s|^2)}\)，除以 \(E D_k\) 改变指数至多 \(O(H\log k+(\log k)^2)\)。因而固定窗外亦可舍去。

近弧上有
\[
 K_h(\theta)=e^{-V_s\theta^2/2}+O(k|\theta|^3e^{-c_6 k\theta^2}).
\tag{9}
\]
定义 \(\Phi_s(h)=\Phi(h,a_s(h))\)、\(\zeta(h)=\pi\mathcal D\Phi(h,a_s(h))\)。由 (2)、(8)，
\[
\begin{aligned}
 \Phi_s(h)&=h c(a_*)+O(s^2\log k/k),&
 \Phi_s'(h)&=c(a_*)+O(s\log k/k),\\
 \zeta(h)&=-\pi h/a_*+O(s^2\log k/k),&
 |\Im\Phi_s(h)|&=O(1).
\end{aligned}
\tag{10}
\]
例如 \(\Phi-d\) 的 \(a\) 导数为 \(O(s^2\log k/k)\)，\(h\) 导数为 \(O(s\log k/k)\)。在近弧上展 \(\Phi\) 至一次，角余项为 \(O(s\theta^2)\)。由 (3) 得
\[
 G(\theta,h)=S(\theta,h)+O\left(\frac{s(\log k)^3}{k}e^{C_8 s|\theta|}\right),
 \qquad S(\theta,h)=\sin\{\pi\Phi_s(h)+\mathrm i\zeta(h)\theta\}.
\tag{11}
\]

## 共同高斯振幅和相邻根差

令 \(Q_h\) 为以 \(K_h\) 对近弧积分后除以其积分的线性泛函，\(Q_0\) 为在全实轴上以 \(e^{-V_s\theta^2/2}\) 作同样归一。由 (9)，近弧积分为 \(\sqrt{2\pi/V_s}(1+O(k^{-1/2}))\) 且非零，\(Q_h\theta=O(k^{-1})\)，\(Q_h e^{-\mathrm i\theta}=1+O(k^{-1})\)。\(\Re V_s\ge c_7k\) 及 \(s=O(\sqrt{k})\) 允许所有绝对矩界附带 \(e^{C_8s|\theta|}\)。

对于 \(b=i,i+1\)，将 \([w^b]\mathcal B_k(-h/k,w)\) 乘 \((ka_s)^b e^{-\mathcal L(h,a_s)}\)，再除以
\[
 \frac{1}{2\pi}\int_{-\theta_k}^{\theta_k}
                K_h(\theta)e^{-\mathrm i(b-i)\theta}\,d\theta .
\]
这些非零因子在条带内全纯，实 \(h\) 时皆为实数。记所得为 \(P_b\)。Cauchy 整圆公式与远弧界给
\[
 P_i=Q_hG+O(k^{-M}),\qquad
 P_{i+1}=\frac{Q_h(e^{-\mathrm i\theta}G)}{Q_h e^{-\mathrm i\theta}}+O(k^{-M})
\tag{12}
\]
对任意固定 \(M\) 成立。令 \(\mathfrak D(h)=\exp(\zeta(h)^2/(2V_s))\)，其模与逆模一致有界。高斯指数积分给
\[
 Q_0 S=\mathfrak D\sin(\pi\Phi_s),\qquad
 Q_0(\theta S)=\frac{\mathrm i\zeta}{V_s}\mathfrak D\cos(\pi\Phi_s).
\tag{13}
\]
所以 (9)、(11)、(12) 给两个 \(P_b/\mathfrak D\) 的共同主项 \(\sin(\pi\Phi_s)\)，误差 \(O(\log^3 k/\sqrt{k})\)。缩小条带后，由 Cauchy 公式得到同阶 \(h\) 导数误差。

取 \(h_0>0\) 使所有基点均有 \(0<c(a_*)h_0<1/2\)，并与两端点保持统一距离。在实轴上 \(\Phi_s\) 严格增加。令 \(h_R\) 为 \(\Phi_s(h_R)=J_k+3/2\) 的解，落在 \((h_0,H)\)。在以 \(h_0,h_R\) 为两竖边、以 \(\Im h=\pm c_0/2\) 为两横边的矩形上，(10) 给 \(\Phi_s(u+\mathrm i v)=\Phi_s(u)+\mathrm i c(a_*)v+o(1)\)。故 \(\sin(\pi\Phi_s)\) 在边界模有统一正下界。由导数与 \(c(a_*)\) 一致接近，\(\Phi_s\) 在矩形内单叶，其整数值 \(1,\ldots,J_k+1\) 分别对应唯一实点。围绕这些点另取互不相交的固定半径小圆，同样有统一下界。两次用 Rouché 得各列在矩形内恰有 \(J_k+1\) 个根，每个小圆内一个，皆为简单实根。进一步缩小误差给
\[
 \Phi_s(h_{b,j})=j+O(\log^3 k/\sqrt{k}),\qquad
 h_{b,j}=\frac{ja_*}{1+a_*}(1+o(1)).
\tag{14}
\]
[固定首根定理](interior-deletion-leftmost-roots.md#根序与差距)排除 \(0<h<h_0\) 的额外根，故这里的序号确是从负无穷端计数的序号。由反向级数恒等式，坐标为 \(x=-k/h\)。

为使根差误差也在固定 \(j\) 时足够小，先在两个因子中都消去常数项。以下协方差是双线性的。由 (11) 和
\[
 |S(\theta,h)-S(0,h)|\le C_9 s|\theta| e^{C_9s|\theta|}
\]
可得
\[
 \operatorname{Cov}_{Q_h}(e^{-\mathrm i\theta},G)
 =-\mathrm i\operatorname{Cov}_{Q_h}(\theta,S)
                  +O\left(\frac{s(\log k)^3}{k^{3/2}}\right).
\]
确实 \(e^{-\mathrm i\theta}-1+\mathrm i\theta=O(\theta^2)\) 乘 \(S-S(0)\) 用绝对三次矩；(11) 的误差乘 \(e^{-\mathrm i\theta}-1\) 用绝对一次矩。由 (9) 将 \(\operatorname{Cov}_{Q_h}(\theta,S)\) 换成 \(Q_0(\theta S)\) 的误差是 \(O(s/k^{3/2})\)；先在 \(\theta S\) 中减去 \(\theta S(0)\)，再用 \(Q_h\theta=O(k^{-1})\) 和 \(Q_h(S-S(0))=O(s/\sqrt{k})\)。因此在 \(h=h_{i,j}\)，由 (12) 和 (13) 有
\[
 \frac{P_{i+1}(h)}{\mathfrak D(h)}
     =\frac{\zeta(h)}{V_s(h)}\cos(\pi\Phi_s(h))+o(j/k)
\tag{15}
\]
一致成立，因为在这些点 \(s\asymp j\)，而 \((\log k)^3/\sqrt{k}\to0\)。
两列在对应小圆内的 \(h\) 导数主项是 \(\pi c(a_*)(-1)^j+o(1)\)。在两根之间用中值定理、(10) 和 (15)，得
\[
 h_{i+1,j}-h_{i,j}
   =-\frac{\zeta(h_{i,j})}{\pi c(a_*) V_s(h_{i,j})}+o(j/k)
   =\frac{j}{k(1+a)^2 f'(a)}(1+o(1)).
\]
移回 \(x=-k/h\) 得 (1)。不同序号的 \(h\) 间距有统一正下界，同序根差为正且一致趋零，故逐隙严格交错。

## 显式相位修正

在以下公式中 \(d,\ell,A\) 取 \(a=a_*\)，仍令 \(c=c(a_*)\)。由 \(\mathcal D\log E=-(\ell+d)/A\)，鞍方程再展开一次给
\[
 \log(a_s/a_*)=\frac{\ell+d}{A V}
                   +O\left(\frac{s^2(\log k)^2}{k^2}\right).
\]
使用 \(\mathcal D\Phi=-d/A+O(s^2\log k/k)\)，即得
\[
 \Phi_s(h)=d-\frac{d^2}{ka_*}
    +\frac{d}{k}\left(\frac{\ell+d}{A}+\ell-d\right)
    -\frac{d(\ell+d)}{A^2 V}
    +O\left(\frac{s^3(\log k)^2}{k^2}\right).
\tag{16}
\]
对 \(j\le J_k+1\)，记 \(\ell_j=j[\psi(j)+\log c-\log k]\)。由 (14)、(16) 并在修正项中取 \(h=j/c\)，两列均有统一定位
\[
 h_{b,j}=\frac{j}{c}+\frac{1}{c}\left[
       \frac{j^2}{ka_*}
       -\frac{j}{k}\left(\frac{\ell_j+j}{A}+\ell_j-j\right)
       +\frac{j(\ell_j+j)}{A^2 V}\right]+o(1).
\]
这里替换 \(h\) 在各修正项的误差为
\(O(s^3(\log k)^2/k^2)+o(1)\)，由 (10) 和 (14) 得出。在 \(j\asymp\sqrt{k}\) 时，括号内保留 \(O(\log k)\) 与 \(O(1)\) 的相位修正。∎
