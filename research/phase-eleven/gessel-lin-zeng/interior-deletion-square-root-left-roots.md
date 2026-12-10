# 线性删除比例的平方根对数尺度左端根

设 \(J_k\to\infty\) 且 \(J_k(\log k)^2/\sqrt{k}\to0\)。在任意固定紧比例区间 \(i/k\in[\alpha_-,\alpha_+]\subset(0,1)\) 上，从负无穷数起的前 \(J_k+1\) 个 Jacobi–Stirling 下降根简单。对 \(1\le j\le J_k\)，一致有
\[
       x_{k,i,j}=-\frac{k(1+a)}{ja}(1+o(1)),\qquad
       x_{k,i+1,j}-x_{k,i,j}=\frac{1+o(1)}{j a^2 f'(a)},
\]
其中 \(a\log(1+1/a)=i/k\)，\(f'(a)=\log(1+1/a)-1/(1+a)\)。所以全部这些左端根隙逐隙严格交错。可取 \(J_k=\lfloor\sqrt{k}/(\log k)^3\rfloor\)。相对于[先前的幂尺度证明](interior-deletion-growing-left-roots.md)，增加的范围来自把复角的振幅变化和指数的相位变化分开。

## 旋转积分在固定角窗上的估计

沿用[精确 Gamma 倾斜](interior-deletion-leftmost-roots.md#大标记下的倒数极限)及[正弦归一](interior-deletion-growing-left-roots.md#保留-gamma-的振幅)。取 \(H=4J_k+4\)，令 \(h\) 位于 \(\Re h\in[h_0,H]\) 和 \(|\Im h|\le c_0\) 的复条带，\(h_0,c_0>0\) 固定，取 \(h_0\) 小于全部基点的第一个正根的半径的一半，并取足够小的 \(c_0/h_0\)。置 \(L_h=(1+|h|)\log k\)。\(a\) 的实基点遍历一个固定正实紧区间，先允许足够小的固定复邻域，记 \(\vartheta=\arg a\)。则
\[
              |U_k(h,a)|\le C e^{C(1+|h|)|\vartheta|}.
\tag{1}
\]
在距实基点 \(c/(1+|h|)\) 以内，还有
\[
                        U_k(h,a)=\sin(\pi d(h,a))+o(1)
\tag{2}
\]
的一致解析估计。

为见此，原正轴尾的 \(H_k(u,v)\) 上界失去 \(C\sqrt{H/k}\log k=o(1)\) 的 Gamma 衰减速率，因此仍可剪成固定方形 \([\varepsilon k,C_1k]^2\) 并旋转 \(u\) 段。振幅逆和方形端点上的 Gamma 比至多 \(e^{C H\log k}\)，被两条端弧上的 \(e^{-c k}\) 压低。记 \(u=k(1+a)z,\ v=kv_0\)，在旋转后的方形中，\(z,v_0\) 均为处于固定紧区间的正实数。令 \(D=|z-1|+|v_0-1|\)。直接用
\[
 \delta=\frac{2h(1+a)zv_0/a}
             {1+\sqrt{1+4h(1+a)zv_0/(ka^2)}}
\]
得 \(\Re\delta\ge c\,\Re h\)、\(|\Im\delta|\le C(1+|h||\vartheta|)\)，以及
\[
               |\delta-d|\le C(1+|h|)D+C(1+|h|)^2/k .
\tag{3}
\]
其中虚部估计可从实 \(h,a\) 出发，先改变 \(\Im h\)，再沿 \(a\) 的小角弧积分，两个导数分别为 \(O(1)\) 和 \(O(1+|h|)\)。

用反射把 \(1/\Gamma(1-\delta)\) 写成 \(\Gamma(\delta)\sin(\pi\delta)/\pi\)。由于 \(\delta,d\) 均在右扇区，
\(\log\Gamma(\delta)-\log\Gamma(d)=O(|\delta-d|\log(2+|h|))\)。
其余振幅因子来自 \(k^{d-\delta}(u/(av))^\delta/((1+a)/a)^d\)，对数在
\(C|\delta-d|\log k+C(1+|h|)D\) 内。Gamma 大参数比的对数误差至多 \(C(1+|h|)^2/k\)。于是
\[
 \left|\frac{H_k(k(1+a)z,kv_0)}{E_k(h,a)}\right|
     \le C\exp\left(C(1+|h|)|\vartheta|+C L_h D
                           + C(1+|h|)^2\log k/k\right).
\tag{4}
\]
两个旋转 Gamma 密度的归一绝对值在方形内至多 \(C k e^{-c kD^2}\)。吸收 \(C L_hD\) 后的损失至多 \(e^{C L_h^2/k}\)，一致有界，给出 (1)。

在 \(|a-a_{\mathrm{real}}|\le c/(1+|h|)\) 时，式 (4) 的附加角项有界。只保留 \(D\le(\log k)/\sqrt{k}\)。外部仍由高斯尾 \(e^{-c'(\log k)^2}\) 控制，因为在该外区 \(CL_hD\le ckD^2/2\)。保留区 (3) 乘 \(\log k\) 后为 \(o(1)\)，正弦的虚部有界，所以归一被积式与 \(\sin(\pi d(h,a))\) 一致相差 \(o(1)\)。这给出 (2)。所有估计建立在略大的 \(h\) 条带与略大的 \(c\) 上，故由 Cauchy 公式，(2) 的 \(h\) 导数误差为 \(o(1)\)，\(a\) 导数误差为 \(o(1+|h|)\)。

## 固定小角窗以内的远弧

令 \(a_*>0\) 为[精确 Bernoulli 鞍半径](interior-deletion-leftmost-roots.md#取系数的两个相邻指数)。在 \(|\theta|\le\theta_0\) 的固定小角窗，\(a=a_*e^{\mathrm i\theta}\)。振幅
\(\log E_k=-d\log k+d\log((1+a)/a)+\log\Gamma(d)-\log\pi\)
的 \(\theta\) 二阶导数为 \(O(L_h)\)。其 \(\theta=0\) 的一阶导数在 \(h\) 实时纯虚。用混合导数 \(\partial_h\partial_\theta\log E_k=O(\log k)\)，对实 \(h\) 垂直移动至当前 \(h\) 可知一阶导数的实部为 \(O(\log k)\)。这里直接使用右扇区内 \(\psi(d)=O(\log(2+|h|))\)、\(\psi'(d)=O(1/(1+|h|))\) 及 \(d\) 关于 \(h\) 的线性形式。因此
\[
    \left|\frac{E_k(h,a_*e^{\mathrm i\theta})}{E_k(h,a_*)}\right|
        \le\exp\bigl(C\log k\,|\theta|+C L_h\theta^2\bigr).
\tag{5}
\]

远离固定角窗时，倒数级数的小 \(\ell\) 项仍有 \(e^{-c k}\) 的组合相位损失。其正半径的级数、振幅的逆至多 \(e^{C H\log k}\)。大 \(\ell\) 的尾依旧超指数小，所以固定窗外可直接舍去。

把 (1) 和 (5) 与 \(|W(\theta)|\le e^{-ck\theta^2}\) 相乘。在
\(\theta_k\le|\theta|\le\theta_0\)、\(\theta_k=\sqrt{B\log k/k}\) 时，总指数至多
\[
    -ck\theta^2+C(\log k+1+|h|)|\theta|+C L_h\theta^2
       \le -c' k\theta^2 .
\]
这是因为 \(L_h=o(k)\) 且 \((H+\log k)/(k\theta_k)=o(1)\)。取固定 \(B\) 充分大，远弧归一误差小于任意预设负次幂。在近弧 \(\theta_k H\log k=o(1)\)，所以相同比例振幅及固定阶 \(\theta\) 导数仍可按[幂尺度同圆证明](interior-deletion-growing-left-roots.md#同圆抽取与逐隙符号)估计。

## 保留统一根差

归一两列的主项仍为 \(\sin(\pi d(h,a_*))\)。同圆取系数的绝对误差 \(O(L_h^2/k)\) 一致趋零。用 (2) 和定半径 Rouché 圆，前 \(J_k+1\) 个根简单并正确编号，且 \(h_{i,j}=ja_* /(1+a_*)+o(1)\)。

在 \(P_i\) 根处，同圆中心化的余项 \(O(L_h^2/k^{3/2})\) 相对于 \(j/k\) 至多 \(O(H(\log k)^2/\sqrt{k})=o(1)\)。振幅对数导数乘零阶余量的误差 \(O(L_h^3/k)\) 相对于 \(j\) 至多 \(O(H^2(\log k)^3/k)=o(1)\)。用 (2) 的两个导数界，协方差主项与中值定理因此仍给
\[
                 h_{i+1,j}-h_{i,j}=
                       \frac{j}{k(1+a)^2 f'(a)}(1+o(1)).
\]
代回 \(x=-k/h\) 得统一根距。它为正，而相邻序号的 \(h\) 间距有统一的正下界，完成逐隙交错。∎
