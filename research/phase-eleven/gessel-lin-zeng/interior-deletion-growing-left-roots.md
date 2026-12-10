# 线性删除比例的幂尺度左端交错

取任意紧区间 \([\alpha_-,\alpha_+]\subset(0,1)\) 及 \(0<\eta<1/3\)。在 \(i/k\in[\alpha_-,\alpha_+]\) 时，令 \(a>0\) 满足 \(a\log(1+1/a)=i/k\)，并写 \(f'(a)=\log(1+1/a)-1/(1+a)\)。对充分大的 \(k\)，从负无穷数起的前 \(\lfloor k^\eta\rfloor+1\) 个根简单。对 \(1\le j\le\lfloor k^\eta\rfloor\)，一致有
\[
  x_{k,i,j}=-\frac{k(1+a)}{ja}(1+o(1)),\qquad
  x_{k,i+1,j}-x_{k,i,j}=\frac{1+o(1)}{j a^2 f'(a)} .
\]
因而这整个左端范围内相邻列严格逐隙交错。这里 \(j\) 可随秩按任意严格小于三分之一次的幂增长。[固定左端序号与原记号](interior-deletion-leftmost-roots.md)

## 保留 Gamma 的振幅

在倒数坐标 \(y=-h/k\) 写 \(d=h(1+a)/a\)，并以
\[
     E_k(h,a)=\frac{k^{-d}((1+a)/a)^d\Gamma(d)}{\pi}
\]
作为非零振幅。取 \(H=4k^\eta+4\)。以下将 \(h\) 限在固定高度的复条带，\(\Re h\) 自一个小正数到 \(H\)，将 \(a\) 限在距一个固定正实紧区间不超过 \(c/(1+|h|)\) 的邻域。可取 \(c>0\) 小，使 \(\Re d\) 统一远离零且 \(|\Im d|\) 有界。记
\[
       U_k(h,a)=\frac{\mathcal B_k(-h/k,ka)}
                           {\mathcal B_k(0,ka)E_k(h,a)} .
\]
在该区域，统一有
\[
                        U_k(h,a)=\sin(\pi d)+o(1).
\tag{1}
\]
在略小区域，\(h\) 导数误差为 \(o(1)\)，\(a\) 导数误差为 \(o(1+|h|)\)。

为验证 (1)，用[精确复 Gamma 倾斜](interior-deletion-leftmost-roots.md#大标记下的倒数极限)，保留其中的 \(\delta=\sqrt{(ka)^2/4+huv/k}-ka/2\)。在正轴有 \(|\delta|\le C\sqrt{Huv/k}\)。因此原证明的三段 Gamma 比估计此处给
\[
     |H_k(u,v)|\le C
                   \exp\!\bigl(C\sqrt{H/k}\,(u+v)\log k\bigr).
\]
因 \(\sqrt{H/k}\log k=o(1)\)，在正轴剪去固定的 \([\varepsilon k,Ck]^2\) 之外仍只丢指数小量。振幅的逆至多 \(e^{C_1H\log k}\)。在方形和相应旋转的端点弧上，\(|\delta|=O(H)\)，故归一后的 Gamma 因子整体至多 \(e^{C_2H\log k}\)。旋转 \(u\) 到 \(\arg(1+a)\)，令 \(u=k(1+a)z,v=kv_0\)。

选取 \(\eta<\beta<(1-\eta)/2\)，仅保留 \(|z-1|,|v_0-1|\le k^{-\beta}\)。旋转后其余质量至多 \(e^{-c k^{1-2\beta}}\) 乘固定次的 \(k\) 和 \(e^{C_2H\log k}\)，因此仍指数小。在保留区域，Taylor 展开给
\[
 \delta=d+O\bigl(|h|k^{-\beta}+|h|^2/k\bigr),\qquad
 \frac{\Gamma(1+ka)}{\Gamma(1+ka+\delta)}
   =(ka)^{-\delta}\exp\!\bigl(O((1+|h|)^2/k)\bigr).
\]
第二式把 \(\log\Gamma\) 的导数在长 \(O(1+|h|)\) 的线段上积分。由于 \(\Re d\) 远离零，Gamma 反射式
\(1/\Gamma(1-\delta)=\Gamma(\delta)\sin(\pi\delta)/\pi\)
可以在保留区域使用。比值 \(\Gamma(\delta)/\Gamma(d)\) 的对数为 \(O(|\delta-d|\log(2+|h|))\)。归一振幅后剩余指数因子的对数同样至多
\[
 C(1+|h|)k^{-\beta}\log k+C(1+|h|)^2\log k/k=o(1).
\]
于是归一被积式为 \(\sin(\pi d)+o(1)\)，绝对误差一致。旋转后的 Gamma 积总质量为一，绝对质量一致有界，得 (1)。分别以固定半径和 \(c_1/(1+|h|)\) 的半径使用 Cauchy 公式，即得两种导数界。

## 同圆抽取与逐隙符号

令 \(a_*\) 由 \(\sum_{l=1}^k ka_*/(l+ka_*)=i\) 确定，故 \(a_*=a+O(k^{-1})\)。和[同圆协方差证明](interior-deletion-leftmost-roots.md#取系数的两个相邻指数)一样，使用 Bernoulli 权 \(W(\theta)\) 及其归一平均 \(\langle\cdot\rangle\)。方差 \(V=k a_* f'(a_*)+O(1)\)。仍有
\[
 \langle\theta\rangle=O(k^{-1}),\quad
 \langle\theta^2\rangle=1/V+O(k^{-3/2}),\quad
 \langle|\theta|^s\rangle_{\rm abs}=O(k^{-s/2}),
\]
其中最后一个平均在分子取 \(|W|\)。

对尺度 \(|h|\le H\)，远弧估计中 \(\ell\le k/4\) 的正半径级数上界换成 \(e^{C H\log k}\)，因为 \((C|h|\log k)^\ell/\ell!\) 可逐项求和。\(\ell>k/4\) 仍由 \(e^{Ck+3\ell}(H/k)^\ell\) 给超指数尾。振幅的逆也至多 \(e^{C_1 H\log k}\)。取 \(\theta_k=\sqrt{B H\log k/k}\)，\(B\) 为足够大的固定常数，则 \(|\theta|>\theta_k\) 的归一误差指数小。\(\eta<1/3\) 保证 \(\theta_k H\log k=o(1)\)。

在近弧令
\[
      g(\theta,h)=\frac{E_k(h,a_*e^{\mathrm i\theta})}{E_k(h,a_*)}
                         U_k(h,a_*e^{\mathrm i\theta}).
\]
近弧全部落在 (1) 的 \(a\) 邻域内。固定阶 \(\theta\) 导数的上界为 \(C_s((1+|h|)\log k)^s\)。对 \(U_k\) 这是 Cauchy 界。对 \(E_k\) 则先微分其对数并使用 \(\theta_k H\log k=o(1)\)，使振幅比一致有界。

同圆给两列归一函数 \(P_i(h)=\langle g\rangle\)、\(P_{i+1}(h)=\langle e^{-\mathrm i\theta}g\rangle/\langle e^{-\mathrm i\theta}\rangle\)，省略已控制的远弧误差。取系数的归一公因子是 \(1/E_k(h,a_*)\)，在条带上无零无极点。由高斯矩，两列都等于 \(U_k(h,a_*)+O((1+|h|)^2\log^2 k/k)\)，故一致趋近 \(\sin(\pi d(h,a_*))\)。其 \(h\) 导数也同样一致，取较小条带应用 Cauchy 公式。

在 \(h_j=j a_* /(1+a_*)\) 周围取不交的定半径小圆。在条带上再取一个矩形，左右边的实坐标分别满足 \(d=1/2\) 和 \(d=\lfloor k^\eta\rfloor+3/2\)，上、下边取固定非零高度。正弦在所有这些边界上一致远离零。因此 Rouché 定理给每个小圆恰一根，且在矩形内没有额外根。原点到左边之间已由固定序号证明排尽。实系数保证小圆内的根为简单实根，并从左端正确编号。两列实际根均距 \(h_j\) 为 \(o(1)\)。

在 \(P_i\) 的根 \(h_{i,j}\) 上，\(g(0,h_{i,j})=O((1+h_{i,j})^2\log^2 k/k)\)。同圆中心化后的另一列首项为
\[
  P_{i+1}(h_{i,j})=-\mathrm i\,g_\theta(0,h_{i,j})/V+
       O\left(\frac{(1+h_{i,j})^2\log^2 k}{k^{3/2}}\right).
\]
误差为 \(o(j/k)\)。\(g_\theta(0,h_{i,j})\) 中，振幅的对数导数乘以 \(g(0,h_{i,j})\)，总量至多 \(O((1+h_{i,j})^3\log^3 k/k)=o(j)\)。由 (1) 的 \(a\) 导数界，因而
\[
 -\mathrm i\,g_\theta(0,h_{i,j})
   =a_*\partial_a\sin(\pi d(h_j,a_*))+o(j).
\]
该主项为 \(j\) 量级。用均匀的 \(h\) 导数和中值定理，得到
\[
         h_{i+1,j}-h_{i,j}=\frac{j}{k(1+a)^2 f'(a)}(1+o(1)).
\]
在 \(x=-k/h\) 中这给所述根差。相邻序号的 \(h\) 间距有正的统一下界，而同序差 \(O(k^{\eta-1})\) 趋零，故逐隙严格交错。∎
