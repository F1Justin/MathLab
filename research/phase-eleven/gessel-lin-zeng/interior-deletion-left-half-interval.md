# 线性删除比例的左半区间交错

设 \(A_{k,i}\) 为等权 Jacobi–Stirling 下降多项式，把负根 \(x_{k,i,j}\) 从负无穷数起编号。固定 \([\alpha_-,\alpha_+]\subset(0,1)\)。存在 \(\rho_0>0\)，使充分大的 \(k\) 下，对于所有 \(i/k\in[\alpha_-,\alpha_+]\)，每列在 \(x\le-1/\rho_0\) 有 \(\Theta(k)\) 个负根，这些根全简单。基列任意两端均在该半区间的相邻根满足
\[
                 x_{k,i,j}<x_{k,i+1,j}<x_{k,i,j+1}.
\tag{1}
\]
这两列的夹入根从负无穷端计数时具有同一序号 \(j\)。

特别地，对任意正整数序列 \(J_k=o(k)\) 及 \(1\le j\le J_k\)，一致有
\[
 x_{k,i,j}=-\frac{k(1+a)}{ja}(1+o(1)),\qquad
 x_{k,i+1,j}-x_{k,i,j}=\frac{1+o(1)}{j a^2 f'(a)},
 \qquad f(a)=a\log(1+1/a)=i/k.
\tag{2}
\]
证明用反向 Gamma 积分和取系数轮廓组成的三个变量。下文的统一鞍点从 \(h=-k/x\asymp\sqrt{k}\) 起，与[平方根过渡区](interior-deletion-square-root-transition.md)重叠，并一直延伸到 \(h\asymp k\)。[靠原点的半区间](interior-deletion-right-half-interval.md)使用正向生成函数。

## 反射后的三个变量

置 \(\alpha=i/k,\ \rho=h/k=-1/x\)。以下先略扩初始的紧比例区间，以同时包含 \(i/k\) 和 \((i+1)/k\)。本节起让 \(a\) 成为取系数变量，记
\[
 \eta=\log a,\quad A=1+a,\quad b(a)=A\log A-a\log a,\quad I(z)=z-1-\log z .
\]
以 \(a_\alpha=f^{-1}(\alpha)>0\) 为取系数圆基点。沿用[反向级数和精确 Gamma 积分](interior-deletion-leftmost-roots.md#大标记下的倒数极限)的 \(\mathcal B_k\) 和 \(H_k\)。在小角窗内把 Gamma 积分的第一变量旋转到 \(\arg A\)，令原变量 \(u=kAz,\ v=kt\)。取
\[
 \Delta=\frac{\sqrt{a^2+4\rho Azt}-a}{2},\qquad
 B=\frac{\Delta}{\rho}=\frac{2Azt}{a+\sqrt{a^2+4\rho Azt}} .
\]
当 \(z,t\) 在固定正区间内、\(a\) 在 \(a_\alpha\) 的小复邻域内且 \(\rho\) 在小右扇区内，\(B\) 延拓至 \(\rho=0\)，并远离零。令
\[
\begin{aligned}
 G&=a\log a+\Delta\log\Delta-(a+\Delta)\log(a+\Delta)
                                      +\Delta\log(Az/t),\\
 F_\pm(\eta,z,t;\alpha,\rho)
    &=b(a)-\alpha\eta-AI(z)-I(t)+G\pm\mathrm i\pi\Delta .
\end{aligned}
\tag{3}
\]
对数采用正实处实值的支。取 \(\rho\) 实正时 \(F_-\) 与 \(F_+\) 共轭，即对复变量亦有 \(F_-(\bar\eta,\bar z,\bar t)=\overline{F_+(\eta,z,t)}\)。在下文的计算区域，\(\log\Delta=\log\rho+\log B\)。

记 \(R(s)\) 为[复 Stirling 展开](https://dlmf.nist.gov/5.11)中的精确解析余项，亦即
\[
 \Gamma(1+s)=\sqrt{2\pi}\,s^{s+1/2}e^{-s+R(s)},\qquad R(s)=O(1/|s|)
\]
在闭右扇区内。用反射公式，Gamma 比的参数为 \(ka,k\Delta,k(a+\Delta)\)。将两个 Gamma 密度与 \(\mathcal B_k(0,ka)=\Gamma(1+kA)/[\Gamma(1+ka)\Gamma(1+k)]\) 相乘，精确抵消 \(kA,ka\) 的 Stirling 余项。于是局部三维积分的振幅为
\[
 M_k=
 \frac{A}{2\pi^2\sqrt{(a+\Delta)B}}\,
        \exp\{R(k\Delta)-R(k(a+\Delta))-2R(k)\}.
\tag{4}
\]
具体地，取 \(w=ka\) 提取 \(i\) 次系数后的积分为
\[
 k^{-i}\rho^{-1/2}\int
 M_k\,\frac{e^{kF_+}-e^{kF_-}}{2\mathrm i}\,\frac{d\eta}{2\pi\mathrm i}\,dz\,dt
\tag{5}
\]
加上后文估计的剪尾。式 (5) 在固定小角窗及固定 Gamma 方形内成立。它以完整的 \(R(k\Delta)\) 作振幅。对于 \(k\Re\rho\ge\sqrt{k}/2\)，在稍大的局部复邻域中，\(M_k\) 及其逆有界，固定阶变量导数一致有界。这从 \(|k\Delta|\asymp k|\rho|\) 与 Cauchy 估计得到。邻域也允许 \(|\Im h|\le c_0\) 的固定高度。

## 固定角窗与 Gamma 尾

令 \(r=|\rho|\)。固定小角窗以外，在正半径 \(k a_\alpha\) 估计[反向级数](interior-deletion-leftmost-roots.md#取系数的两个相邻指数)。级数指数 \(q\le k/4\) 时，每个乘积至少选中 \(k/4-O(1)\) 个 \(l\in[k/2,k]\)，故取得固定角损失 \(e^{-c k}\)。在正半径，把 \(q\) 项除以 \(\mathcal B_k(0,k a_\alpha)\)，用全部乘积乘倒数初等对称和，并乘 \(r^q\)，所得上界是
\[
 (C r)^q e_q\bigl(k/l:1\le l\le \lfloor 5k/4\rfloor\bigr).
\]
各 \(q\) 求和至多 \(\prod_{l\le5k/4}(1+C r k/l)=\exp(O(kr(1+|\log r|)))\)。将对数和按 \(l\le rk\) 及 \(l>rk\) 分开，第一段用 \(\sum_{l\le rk}\log(C' rk/l)=O(rk)\)，第二段为 \(O(rk\sum_{rk<l\le5k/4}1/l)\)。对 \(q>k/4\)，仍可用未乘 \(r^q\) 的 \(e^{C_1 k+3q}\) 上界。取固定上限 \(r\le r_0\) 充分小，两个部分均比正实基点的指数小 \(c_1k\)。

在小角窗内，令 \(w=ka,\ \delta=\sqrt{w^2/4+\rho uv}-w/2\) 用原 Gamma 坐标表示。对 \(u,v>0\) 以及 \(u\) 旋转经过的小角扇区，\(\delta\) 在固定右扇区，且 \(|\delta|\le C_2\sqrt{r|u|v}\)。这由分母 \(\sqrt{w^2/4+\rho uv}+w/2\) 的辐角小且模 \(\gtrsim |w|+\sqrt{r|u|v}\) 得出。反射后用 Beta 积分
\[
 \left|\frac{\Gamma(1+w)\Gamma(\delta)}{\Gamma(1+w+\delta)}\right|
 \le \mathrm B(1+\Re w,\Re\delta)\le(\Re\delta)^{-1}
\]
和 \(|\sin\pi\delta|\le C_3\min(1,|\delta|)e^{\pi|\Im\delta|}\)。连同 \(\sqrt{|u|v}\,|\log(|u|/v)|\le C_4(|u|+v)\)，得
\[
                    |H_k(u,v)|\le C_5 e^{C_5\sqrt r(|u|+v)}.
\tag{6}
\]
故选小 \(\varepsilon>0\) 和大 \(L>1\)，原轴上的方形 \([\varepsilon k,L k]^2\) 之外及旋转 \(u\) 的两端弧均有相对误差 \(e^{-c_2 k}\)。原轴上，实 Gamma 矩母函数在速率 \(1-C_5\sqrt r>0\) 下给两尾；可令内外尾指数胜过复 Gamma 归一的 \(e^{O(k)}\) 代价。端弧则用 \(\Re[(1+a)\log(u/k)-u/k]\) 直接得同一结论。取 \(r_0\) 更小后，上述界在所需角窗、比例区间与 \(h\) 条带上一致。旋转后的 \(z,t\) 在固定正紧区间之内，且 \(1\) 与四端点均有统一正距离。

在固定方形及固定小角窗内，\(\Delta=O(r)\)。式 (3) 的 \(G\pm\mathrm i\pi\Delta\) 与所有固定阶 \(\eta,z,t\) 导数为 \(O(r(1+|\log r|))\)。在 \(G=0,\Delta=0\) 的基准指数上，\(\eta=\log a_\alpha+\mathrm i\theta\) 的实部比 \(\theta=0\) 时小至少 \(c_3\theta^2\)，因为二阶导数在基点为 \(a_\alpha f'(a_\alpha)>0\)。\(z,t\) 偏离 \(1\) 的实部损失来自 \(-\Re A\, I(z)-I(t)\)。因此可进一步剪成以 \((\log a_\alpha,1,1)\) 为中心的足够小固定直积盒，\(\eta\) 沿竖线，\(z,t\) 沿实线。盒外至少损失 \(c_4 k\) 指数，取 \(r_0\) 小可压低 \(O(kr(1+|\log r|))\) 的扰动。以上指数误差均相对 \(k^{-i}e^{k[b(a_\alpha)-\alpha\log a_\alpha]}\)；这一基准与两个鞍指数之差也仅为 \(O(kr(1+|\log r|))\)。

## 两个三维驻点

令 \(Y=(\eta,z,t)\)、\(Y_0=(\log a_\alpha,1,1)\)。当 \(\rho=0\) 时，\(Y_0\) 是 (3) 的共同驻点，Hessian 为
\[
          \operatorname{diag}(a_\alpha f'(a_\alpha),-(1+a_\alpha),-1).
\tag{7}
\]
唯一近邻驻点 \(Y_\pm\) 存在，且 \(Y_\pm-Y_0=O(r(1+|\log r|))\)。同样，令 \(Y_{\rm R}\) 为去掉 \(\pm\mathrm i\pi\Delta\) 后的近邻驻点。它在实参数上为实点，且
\[
 Y_\pm-Y_{\rm R}=\mp\mathrm i\pi
       [\nabla^2(F_\pm\mp\mathrm i\pi\Delta)(Y_{\rm R})]^{-1}
       \nabla\Delta(Y_{\rm R})+O(r^2).
\tag{8}
\]
这些结论来自统一的隐函数定理。为处理 \(\rho\) 的对数，在局部令 \(q=\rho\log\rho\)，把 \(\rho,q\) 暂取为独立参数，随后代回；因为 \(\Delta=\rho B\)，所用函数对 \(\rho,q\) 全纯。式 (8) 在去虚部鞍上展开驻点方程，二次余项与 Hessian 的虚扰动均为 \(O(r^2)\)。驻点及其固定阶 \(\alpha\) 导数的界可在复比例邻域取定。

对两个指数项分别平移局部盒到 \(Y_\pm+(\mathrm i\theta,s,t')\)，其中三个增量均取固定小对称实区间。逐个变量用 Cauchy 定理，连接段总有一坐标在原盒的边界附近；由上一节的基准指数差及 \(Y_\pm-Y_0=O(r(1+|\log r|))\)，它们仍指数小。设
\[
 J=\operatorname{diag}(\mathrm i,1,1),\quad
 Q_\pm=-J^T(\nabla^2 F_\pm)(Y_\pm)J,\quad
 U_\pm=M_k(Y_\pm)/\sqrt{\det Q_\pm},\quad
 F_\pm^*=F_\pm(Y_\pm;\alpha,\rho).
\]
由 (7)，\(Q_\pm\) 在固定正定对角阵附近，平方根按正实基点延拓。实增量 \(\xi=(\theta,s,t')\) 上指数差的实部为 \(\le-c_5|\xi|^2\)。在 \(|\xi|\le k^{-2/5}\) 作高斯展开，奇一次振幅项与奇三次指数项的积分均为零。余项由 \(O(|\xi|^2+k|\xi|^4+k^2|\xi|^6)\) 的高斯积分控制。完整积分因而有相对误差 \(O(1/k)\)，在每个波上分别成立：
\[
 [w^i]\mathcal B_k(-h/k,w)
  =\frac{\sqrt{2\pi}\,k^{-i-3/2}\rho^{-1/2}}{2\mathrm i}
       \left(U_+e^{kF_+^*}(1+O(1/k))
                       -U_-e^{kF_-^*}(1+O(1/k))\right)
       +\text{指数小余项}.
\tag{9}
\]
这里统一取 \(\rho=h/k\)，\(\Re h\in[\sqrt{k}/2,2\rho_0 k]\)、\(|\Im h|\le c_0\)。\(\rho_0\) 相对于上述 \(r_0\) 取小。所有局部振幅的导数界均已计入 (4) 的精确余项，因而 (9) 的相对误差是 \(O(1/k)\)。

## 相位与全区间编号

在实 \(h\) 上，\(F_-^*=\overline{F_+^*}\)，\(U_-=\overline{U_+}\)。令
\[
                  \Theta_i(h)=k\,\Im F_+^*+\arg U_+ .
\tag{10}
\]
复条带中分别以 \((F_+^*-F_-^*)/(2\mathrm i)\) 和 \(\log(U_+/U_-)/(2\mathrm i)\) 延拓两项。由 (8)，\(\Im F_+^*=\pi\rho\, c(a_\alpha)+O(\rho^2(1+|\log\rho|))\)，其中 \(c(a)=(1+a)/a\)。驻点消去 \(Y_+\) 的导数，因此
\[
\begin{aligned}
 \partial_\rho\,\Im F_+^*
   &=\pi c(a_\alpha)+O(\rho(1+|\log\rho|)),\\
 \partial_\alpha\,\Im F_+^*
   &=-\Im\eta_+,\qquad
 \Im\eta_+=\frac{\pi\rho}{a_\alpha^2 f'(a_\alpha)}
                 +O(\rho^2(1+|\log\rho|)).
\end{aligned}
\tag{11}
\]
第一行可从实鞍 \(Y_{\rm R}\) 出发比较：\(\partial_\rho G\) 在 \(Y_{\rm R}\) 为实，其变量导数为 \(O(1+|\log\rho|)\)，乘 \(Y_+-Y_{\rm R}=O(\rho)\)；\(\partial_\rho\Delta\) 在基点为 \(c(a_\alpha)\)。第二行用 (7)、(8) 和 \(\partial_\eta\Delta(Y_0)=-\rho/a_\alpha+O(\rho^2)\)。相同的复延拓给 \(\partial_\rho(F_+^*-F_-^*)=O(1)\)，因为 \(Y_+-Y_-=O(r)\)。由 (4) 的界，\(\partial_\alpha\log U_\pm=O(1)\)，且 \(\partial_\rho\log U_\pm=O(1/r)\) 可在半径为 \(c_6 r\) 的 \(\rho\) 圆内用 Cauchy 公式得到。

因此固定高度的复 \(h\) 条带上 \(\Im\Theta_i\) 有界。将 (9) 除以非零的解析共同振幅
\[
  \sqrt{2\pi}\,k^{-i-3/2}\rho^{-1/2}
       \sqrt{U_+U_-}\exp\left(\frac{k}{2}(F_+^*+F_-^*)\right)
\]
后，得到 \(\sin\Theta_i(h)+O(1/k)\)。缩窄条带后，误差的一次 \(h\) 导数亦为 \(O(1/k)\)。同时
\[
\begin{aligned}
 \Theta_i'(h)&=\pi c(a_\alpha)+O(\rho(1+|\log\rho|)+1/h),\\
 \Theta_{i+1}(h)-\Theta_i(h)&=-\Im\eta_+(\alpha,\rho)+O(1/k).
\end{aligned}
\tag{12}
\]
第二式沿 \(\alpha\) 移动 \(1/k\)，因驻点的 \(\alpha\) 导数有界。故相邻相位差为负，模 \(\asymp \rho\)，并一致小于 \(\pi/2\)。近似误差 \(O(1/k)\) 相对于 \(\rho\ge1/(2\sqrt{k})\) 为 \(o(\rho)\)。

在实轴滑动的每个完整整数 \(\pi\) 相位节点附近，值和导数界保证恰有一个简单实根，根距节点 \(O(1/k)\)；其余实点由正弦下界排除。两列的同一整数节点根的 \(h\) 差严格为正，且比相邻节点间距小。另一方面，[平方根过渡区](interior-deletion-square-root-transition.md#共同高斯振幅和相邻根差)给出直到任意固定倍数 \(\sqrt k\) 的编号，且两列相同序号的 \(h\) 差为 \(o(1)\)。可取 \(h\in[\sqrt{k},2\sqrt{k}]\) 内的共同节点作重叠点，使两个阶段在两列中对应的真实序号对齐。由 (12)，重叠区内的匹配在一段统一有正下界的相邻节点距离内唯一。于是 \(h\le \rho_0 k\) 的各段都编号连续，根数为 \(\Theta(k)\)，严格交错得证。

## 锐差与所有 \(o(k)\) 左端序号

在 \(h_{i,j}\ge\sqrt k\) 且 \(h_{i,j}\le \rho_0 k\) 时，记 \(\rho=h_{i,j}/k\)。由 (11)、(12) 和同一相位节点的一阶差，得
\[
 h_{i+1,j}-h_{i,j}
     =\frac{\Im\eta_+(\alpha,\rho)}
                  {\partial_\rho\Im F_+^*(\alpha,\rho)}
         +O(1/k).
\tag{13}
\]
为见误差统一，先用 (12) 得 \(h\) 差为 \(O(\rho)\)。在此距离内 \(\partial_\rho\Im F_+^*\) 的改变量为 \(O(1/k)\)，因为它在复 \(\rho\) 小圆上有界，二次导数为 \(O(1/\rho)\)。\(\alpha\) 变动 \(1/k\) 的影响亦是 \(O(1/k)\)。相位振幅导数 \(O(1/h)\) 乘 \(O(\rho)\) 后是 \(O(1/k)\)。换回 \(x=-k/h\)，(13) 同时给固定 \(\rho\) 范围的相邻根差主项
\[
 x_{k,i+1,j}-x_{k,i,j}
    =\frac{1+o(1)}{k\rho^2}\,
          \frac{\Im\eta_+(\alpha,\rho)}
               {\partial_\rho\Im F_+^*(\alpha,\rho)} .
\tag{14}
\]

在重叠区，(10)、(11) 给 \(\Theta_i/\pi=h c(a_\alpha)+O(\log k)\)，而平方根定理的相位定位给 \(j=h c(a_\alpha)+O(\log k)\)。此后每跨一个节点，整数相位与实际序号均增一。因此在全三维鞍区
\[
                       j=\frac{k}{\pi}\Im F_+^*(\alpha,\rho)+O(\log k).
\tag{15}
\]
由相位导数的正下界，\(j=o(k)\) 对应 \(\rho=o(1)\)。在此尺度，(11)、(15) 给 \(j=h c(a_\alpha)(1+o(1))\)，(13) 给 \(h_{i+1,j}-h_{i,j}=(1+o(1))\rho/[a_\alpha(1+a_\alpha)f'(a_\alpha)]\)。由 (14) 得 (2)。低于重叠区的全部序号直接用平方根定理。∎
