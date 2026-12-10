# 线性删除比例的临界对数窗左端根差

固定 \(0<\alpha_-<\alpha_+<1\) 与任意常数 \(C>0\)。设 \(i/k\in[\alpha_-,\alpha_+]\)，\(J_k\le C\sqrt{k}/\log k\)，并令
\[
 f(a)=a\log(1+1/a)=i/k,\qquad
 f'(a)=\log(1+1/a)-1/(1+a).
\]
充分大的 \(k\) 下，从负无穷数起的前 \(J_k+1\) 个等权 Jacobi–Stirling 下降根简单。对 \(1\le j\le J_k\)，一致有
\[
 x_{k,i,j}=-\frac{k(1+a)}{ja}(1+o(1)),\qquad
 x_{k,i+1,j}-x_{k,i,j}=\frac{1+o(1)}{j a^2 f'(a)}.
\tag{1}
\]
故这些左端根隙均严格交错。与[原平方根对数带](interior-deletion-square-root-left-roots.md)相比，保留了 Gamma 积分中有限量级的振幅变化，并在同圆差分中使用中心协方差。

## 两条 Gamma 射线的高斯振幅

沿用[反向积分](interior-deletion-leftmost-roots.md#大标记下的倒数极限)。记
\[
 A=1+a,\qquad c(a)=\frac{1+a}{a},\qquad d=h c(a),\qquad
 E_k(h,a)=k^{-d}c(a)^d\Gamma(d)/\pi .
\]
令 \(H=4J_k+4\)，取 \(\Re h\in[h_0,H]\)、\(|\Im h|\le c_0\) 的固定高度条带，其中 \(h_0>0\) 小于全部基点首根坐标的一半，\(c_0/h_0\) 足够小。正实 \(a\) 的基点取在固定紧区间内，之后允许一个固定小复邻域。在这个邻域，\(d\) 在右扇区，且 \(|d|\) 与 \(1+|h|\) 同阶。

定义
\[
 \ell=\ell_k(h,a)=d\bigl[\psi(d)+\log c(a)-\log k\bigr],
 \qquad
 D_k(h,a)=\exp\left(\frac{\ell^2}{2k}\left[1+\frac1A\right]\right).
\tag{2}
\]
因为 \(H\log k=O(\sqrt k)\)，\(|\ell|=O(\sqrt k)\)，故 \(D_k\) 及其逆一致有界。记
\[
 U_k(h,a)=\frac{\mathcal B_k(-h/k,ka)}{\mathcal B_k(0,ka)E_k(h,a)},
 \qquad
 T_k(h,a)=U_k(h,a)/D_k(h,a).
\]
我们将在 \(|a-a_{\rm real}|\le c/(1+|h|)\) 上得到
\[
                            T_k(h,a)=\sin(\pi d)+o(1).
\tag{3}
\]
误差的 \(h\) 导数为 \(o(1)\)，\(a\) 导数为 \(o(1+|h|)\)，均在略小区域。固定复角窗内还需要 \(|U_k|\le C_1\exp(C_1(1+|h|)|\arg a|)\)。

先按[固定角窗估计](interior-deletion-square-root-left-roots.md#旋转积分在固定角窗上的估计)控制原实轴尾并旋转 \(u\)。它在此只用到 \(\sqrt{H/k}\log k=o(1)\)、\(H\log k=o(k)\) 以及 \((H\log k)^2/k=O(1)\)。后一个量来自吸收高斯权中的线性项。因此固定角窗的绝对界仍成立，固定紧方形之外的误差仍指数小。旋转后令 \(u=kA z,\ v=k v_0\)，写 \(Z=z-1,\ Y=v_0-1,\ D=|Z|+|Y|\)。两个 Gamma 密度的归一绝对值在方形上至多 \(C k e^{-c_1 kD^2}\)，完整旋转射线的归一总质量为一。

反射后，被积因子除以 \(E_k\) 写为 \(e^R\sin(\pi\delta)\)。在 \(D\le T/\sqrt{k}\)、\(T=(\log k)^{1/4}\) 内，
\[
 \delta-d=d(Z+Y)+O\bigl((1+|h|)D^2+(1+|h|)^2/k\bigr).
\]
由复 Stirling 与右扇区内 \(\psi'(d)=O((1+|h|)^{-1})\)，
\[
\begin{aligned}
 R={}&(d-\delta)\log k+(\delta-d)\log c(a)
       +\delta\log(z/v_0)+\log\Gamma(\delta)-\log\Gamma(d)\\
    &\quad +O((1+|h|)^2/k) \\
   ={}&\ell(Z+Y)+o(1)
\end{aligned}
\tag{4}
\]
一致成立。具体地，\((1+|h|)D=O(T/\log k)\)，而线性近似 \(\delta-d-d(Z+Y)\) 乘 \(\log k\) 为 \(O(T^2/\sqrt{k}+1/\log k)\)。Gamma 对数的二次余项是 \(O(|\delta-d|^2/(1+|h|))\)。在缩小的 \(a\) 邻域中，\(\Im d\) 有界，故此处 \(\sin(\pi\delta)=\sin(\pi d)+o(1)\)。[Gamma 与 digamma 的右扇区展开](https://dlmf.nist.gov/5.11)

对 \(D>T/\sqrt k\) 的方形内部分，绝对权仍由 \(C k\exp(-c_1 kD^2+C_2\sqrt{k}D)\) 控制，积分为 \(o(1)\)。同样的控制允许将线性因子 \(\exp(\ell(Z+Y))\) 的积分补到完整射线。这个线性因子的两维积分精确为
\[
 e^{-2\ell}\left(1-\frac{\ell}{kA}\right)^{-(kA+1)}
             \left(1-\frac{\ell}{k}\right)^{-(k+1)}
    =D_k(h,a)(1+O(k^{-1/2})).
\tag{5}
\]
这里第一条射线按 \(z>0\) 积分，复速率 \(kA-\ell\) 的实部仍为正。等式右边由 \(|\ell|=O(\sqrt k)\) 在两个对数中展开得到。绝对积分一致有界，所以 (4) 的一致加性误差积分后仍为 \(o(1)\)。这证明 (3)。在略宽的 \(h\) 条带与稍大的缩小 \(a\) 邻域中作相同估计，再用 Cauchy 公式，可得所述两个导数界。

## 带相位的 Bernoulli 圆

令 \(a_*>0\) 为[精确 Bernoulli 半径](interior-deletion-leftmost-roots.md#取系数的两个相邻指数)，即 \(\sum_{l=1}^k ka_*/(l+ka_*)=i\)。则 \(a_*=a+O(k^{-1})\)，方差 \(V=k a_* f'(a_*)+O(1)\)。记
\[
 W(\theta)=e^{-{\rm i}i\theta}
       \frac{\mathcal B_k(0,ka_*e^{{\rm i}\theta})}{\mathcal B_k(0,ka_*)}.
\]
在 \(|\theta|\le\theta_k=\sqrt{B\log k/k}\) 的近弧上，把归一振幅并入权：
\[
 M_h(\theta)=
 \frac{E_k(h,a_*e^{{\rm i}\theta})D_k(h,a_*e^{{\rm i}\theta})}
      {E_k(h,a_*)D_k(h,a_*)}.
\tag{6}
\]

远弧仍可丢弃。固定小角窗外沿用倒数级数的组合衰减，指数 \(-c k\) 支配 \(O(H\log k)\)。固定窗以内，振幅比 \(E_k(h,a_*e^{{\rm i}\theta})/E_k(h,a_*)\) 仍满足[复角的模界](interior-deletion-square-root-left-roots.md#固定小角窗以内的远弧)，而 \(D_k\) 有界且远离零。与 \(U_k\) 的固定角窗绝对界及 \(|W|\le e^{-c k\theta^2}\) 相乘，给总指数
\[
   -c k\theta^2+O((H+\log k)|\theta|+H\log k\,\theta^2).
\]
在 \(\theta_k\le|\theta|\le\theta_0\)，线性和二次误差均可吸收。取固定 \(B\) 充分大，远弧误差相对于 \(\int W\) 为任意预设的负次幂小量。

对于实 \(h\)，\(\partial_\theta\log M_h(0)\) 纯虚。对复 \(h\) 定义实数
\[
                       q_k(h)=\frac{1}{\mathrm i}\,
                              \partial_\theta\log M_{\Re h}(0).
\]
由 \(\log E_k\) 的导数界与 (2)，\(|q_k(h)|=O(\sqrt{k})\)。确实 \(\ell\) 的固定阶 \(a\) 导数为 \(O((1+|h|)\log k)\)，故 \(\log D_k\) 的固定阶 \(a\) 导数有界，其混合 \(h,a\) 导数为 \(O(\log k/\sqrt{k})\)。原振幅的二次 \(\theta\) 导数为 \(O(\sqrt{k})\)，混合 \(h,\theta\) 导数为 \(O(\log k)\)。所以在近弧上一致有
\[
             \log M_h(\theta)=\mathrm i q_k(h)\theta
                           +O(\log k\,|\theta|+\sqrt{k}\theta^2)
                         =\mathrm i q_k(h)\theta+o(1).
\tag{7}
\]
此处 \(q_k(h)\) 只用于模和矩的估计，解析归一始终用原式 (6)。

令 \(\mathbb E_h\) 为近弧上以 \(WM_h\) 积分后除以它的积分。Bernoulli 核在近弧上一致为 \(\exp(-V\theta^2/2)(1+o(1))\)。由 (7) 及高斯 Fourier 积分，
\[
\begin{aligned}
 \frac{\int_{\rm near}WM_h}{\int W}
        &= e^{-q_k(h)^2/(2V)}+o(1),\\
 \mathbb E_h\theta &=\mathrm i q_k(h)/V+o(k^{-1/2}),\\
 \mathbb E_h\theta^2 &=1/V-q_k(h)^2/V^2+o(k^{-1}).
\end{aligned}
\tag{8}
\]
由于 \(|q_k(h)|/\sqrt V\) 有统一上界，首式给归一分母的正下界。绝对矩仍为 \(O(k^{-s/2})\)，且
\[
                           \operatorname{Cov}_h(\theta,\theta)=1/V+o(k^{-1}).
\tag{9}
\]
这里协方差为双线性中心化，不对第二个变量取共轭。

## 同圆中心化与根差

两列各除以自己的非零近弧振幅质量后，归一系数函数可写成
\[
 P_i(h)=\mathbb E_h G(\theta,h)+O(k^{-A_1}),\qquad
 P_{i+1}(h)=\frac{\mathbb E_h(e^{-{\rm i}\theta}G(\theta,h))}
                    {\mathbb E_h e^{-{\rm i}\theta}}+O(k^{-A_1}),
 \quad G(\theta,h)=T_k(h,a_*e^{{\rm i}\theta}).
\tag{10}
\]
这里 \(A_1\) 可预先固定得任意大。式 (8) 保证两个归一因子在条带上全纯非零。实 \(h\) 时，近弧的分子与分母均有共轭对称。

近弧满足 \((1+|h|)\theta_k=o(1)\)，所以完全在 (3) 的缩小邻域中。由 Cauchy 估计，\(G\) 的固定阶 \(\theta\) 导数是 \(O((1+|h|)^s)\)。式 (8) 给两个函数均为 \(T_k(h,a_*)+O((1+|h|)k^{-1/2})+O(k^{-A_1})\)。因此它们及 \(h\) 导数分别一致趋近 \(\sin(\pi d(h,a_*))\) 及其导数。沿用[定半径小圆与条带矩形](interior-deletion-growing-left-roots.md#同圆抽取与逐隙符号)做 Rouché，并用固定首根结果排除条带左方的额外根。得到两列同序根 \(h_{i,j},h_{i+1,j}\) 都距 \(h_j=j a_* /(1+a_*)\) 为 \(o(1)\)，一致至 \(j=J_k+1\)，且均为简单实根。

在 \(h=h_{i,j}\)，\(\mathbb E_h G=O(k^{-A_1})\)。于是 (10) 中的分子可直接写成 \(\operatorname{Cov}_h(e^{-{\rm i}\theta},G)+O(k^{-A_1})\)。将两个因子各展开到一次项，常数项完全消掉，二次余项用 (8) 的绝对三次、四次矩控制。由 (9)，
\[
 P_{i+1}(h_{i,j})=
       -{\rm i}\,G_\theta(0,h_{i,j})(1/V+o(k^{-1}))+o(j/k),
\]
因为 \((1+|h_{i,j}|)^2 k^{-3/2}=o(j/k)\)。由 (3) 的 \(a\) 导数估计以及根定位，
\[
             -{\rm i}G_\theta(0,h_{i,j})
                       =a_*\partial_a\sin(\pi d(h_j,a_*))+o(j).
\]
用两列相同的 \(h\) 导数主项在两根之间取中值，得
\[
 h_{i+1,j}-h_{i,j}
             =\frac{j}{k(1+a)^2 f'(a)}(1+o(1)).
\]
原坐标 \(x=-k/h\) 给 (1)。同序差严格正，而相邻序号在 \(h\) 坐标中的距离有统一正下界，所以逐隙交错。∎
