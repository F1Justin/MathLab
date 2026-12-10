# 三维左端鞍的绝对根序号

沿用[三维左半轴](interior-deletion-left-half-interval.md)的记号。固定紧内部比例区间，取 \(\rho=h/k\) 及该文的 \(\rho_0\)。在这一半轴上将相位定义为
\[
 \Theta_i(h)=k\Im F_+^*(i/k,\rho)+\arg U_+(i/k,\rho),
\]
其中 \(F_+^*\) 采用原积分对数的支，\(\arg U_+\) 取靠近零的支。对于所有位于 \(\sqrt{k}\le h_{i,j}\le \rho_0 k\) 的实际负根 \(h_{i,j}=-k/x_{k,i,j}\)，一致有
\[
                    \Theta_i(h_{i,j})=\pi j+O(k^{-1}).
\tag{1}
\]
这里 \(j\) 是从负无穷数起的根序号。因此固定左半轴上的根数为
\[
 \#\{j:x_{k,i,j}\le -1/\rho_0\}
       =\frac{k}{\pi}\Im F_+^*(i/k,\rho_0)+O(1).
\tag{2}
\]

## 重叠区的二阶相位

置 \(a=a_\alpha=f^{-1}(\alpha)\)、\(A=1+a\)、\(c=A/a\) 及 \(d=hc\)。下式中的偏导作用在三维变量 \(Y=(\eta,z,t)\)，其中 \(a=e^\eta\) 在求导时为变量，随后取值 \(Y_0=(\log a_\alpha,1,1)\)。令
\[
 B_0(Y)=czt,\qquad L=\log(\rho c^2),\qquad
 G_1(Y)=B_0(Y)\,[L+2\log z-1].
\]
在 \(Y_0\) 的固定小邻域，\(\Delta(a+\Delta)=\rho Azt\) 给
\[
 \Delta=\rho B_0-\rho^2 B_0^2/a+O(\rho^3).
\]
将此代入[反射后的指数](interior-deletion-left-half-interval.md#反射后的三个变量)，有
\[
 G=\Delta\bigl[\log\Delta-\log a-1+\log(Az/t)\bigr]+O(\Delta^2)
   =\rho G_1+O(\rho^2(1+|\log\rho|)).
\tag{3}
\]
余项对固定阶 \(Y\) 导数保有同阶界。这里 \(\log B_0-\log a+\log(Az/t)=2\log c+2\log z\)，因此一次项中的 \(t\) 只留在 \(B_0\) 内。

记 \(F_{\rm R}=F_+-\mathrm i\pi\Delta\)，其驻点 \(Y_{\rm R}\) 在实 \(\alpha,\rho\) 时为实数。令 \(H_0=\operatorname{diag}(a f'(a),-A,-1)\) 为基准 Hessian。由 (3) 和驻点方程，
\[
 Y_{\rm R}-Y_0=-\rho H_0^{-1}\nabla G_1(Y_0)
                             +O\bigl(\rho^2(1+|\log\rho|)^2\bigr).
\tag{4}
\]
再令 \(H_{\rm R}=\nabla^2 F_{\rm R}(Y_{\rm R})\)。从实鞍到正波鞍的改变量是
\[
 Y_+-Y_{\rm R}=-\mathrm i\pi H_{\rm R}^{-1}\nabla\Delta(Y_{\rm R})
                                                        +O(\rho^2).
\]
首项纯虚且 \(O(\rho)\)。把 \(F_{\rm R}\) 在实鞍处展至二次，把 \(\mathrm i\pi\Delta\) 展至一次，两项的首个修正均为实数。它们的虚部余量为 \(O(\rho^3)\)，故
\[
 \frac{1}{\pi}\Im F_+^*
   =\Delta(Y_{\rm R})+O(\rho^3)
   =\rho c-\rho^2c^2/a
      -\rho^2(\nabla B_0)^T H_0^{-1}\nabla G_1
      +O\bigl(\rho^3(1+|\log\rho|)^2\bigr).
\tag{5}
\]
所有未标位置的梯度均取在 \(Y_0\)。由于 \(\partial_\eta c=-c/A\) 和 \(\partial_\eta L=-2/A\)，
\[
 \nabla B_0=(-c/A,c,c)^T,\qquad
 \nabla G_1=(-c(L+1)/A,\ c(L+1),\ c(L-1))^T .
\]
故 (5) 给
\[
 \frac{k}{\pi}\Im F_+^*
    =hc-\frac{d^2}{ka}
      +\frac{d^2}{k}\left[\frac{L+1}{A}+L-1
                                      -\frac{L+1}{A^2 a f'(a)}\right]
      +O\bigl(k\rho^3(1+|\log\rho|)^2\bigr).
\tag{6}
\]

振幅的相位也可在实鞍上比较。\(M_k(Y_{\rm R})\) 为正数，\(\det[-J^T H_{\rm R}J]=\det H_{\rm R}>0\)，所以 Hessian 行列式的平方根在实鞍为正实值。正波鞍比它移动 \(O(\rho)\)，两个对应解析因子均远离零、变量导数有界，给 \(\arg U_+=O(\rho)\)。在[三维振幅](interior-deletion-left-half-interval.md#反射后的三个变量)的 Stirling 余项中，\(\partial_Y R(k\Delta)=O(1/(k\rho))\)，因为 \(\Delta/\rho\) 在复邻域远离零，而 \(R(k\Delta)=O(1/(k\rho))\) 可用 Cauchy 公式求导。故从实鞍移动所产生的 Gamma 余项相位为 \(O(1/k)\)。另外 \(R(k(a+\Delta))\) 的变量导数为 \(O(1/k)\)，而 \(R(k)\) 实值。

## 绝对节点匹配

在 \(\sqrt{k}\le h\le 2\sqrt{k}\) 上，式 (6) 的余项为 \(O((\log k)^2/\sqrt{k})\)。比较[平方根过渡公式 (16)](interior-deletion-square-root-transition.md#显式相位修正)。其参数满足 \(a_*-a=O(1/k)\)、\(V=k a f'(a)+O(1)\)。用 \(a\) 替换 \(a_*\) 时，主项 \(hc\) 的误差是 \(O(h/k)\)，修正项为 \(O((\log k)/k)\)。同时
\[
 \ell=d[\psi(d)+\log c-\log k]
      =d\log(\rho c^2)+O(1)=dL+O(1),
\]
因为 \(d\asymp\sqrt k\) 且 \(\psi(d)-\log d=O(d^{-1})\)。这个 \(O(1)\) 在各二阶修正项中乘上 \(O(d/k)\)。据此，(6) 与平方根相位逐项相同，给
\[
                      \Theta_i(h)/\pi-\Phi_s(h)
                             =O((\log k)^2/\sqrt k)
\tag{7}
\]
在全部重叠区一致成立。

平方根定理给重叠区真实第 \(j\) 根的相位 \(\Phi_s(h_{i,j})=j+O((\log k)^3/\sqrt{k})\)。三维高斯估计又给 \(\Theta_i(h_{i,j})/\pi=n+O(k^{-1})\)，其中 \(n\) 是对应的整数节点。由 (7) 两个整数相同。三维鞍的相位严格递增，每跨过一个完整节点恰有一个简单实根，故编号在整个鞍区连续，得到 (1)。最后用 \(\arg U_+=O(\rho)\) 和单调相位在固定端点计数，即得 (2)。∎
