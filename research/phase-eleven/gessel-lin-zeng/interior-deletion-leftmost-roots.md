# 线性删除比例的左端根与锐利根差

设 \(A_{k,i}\) 为等权 Jacobi–Stirling 下降多项式。固定 \(0<\alpha_-<\alpha_+<1\) 及正整数 \(J\)，令 \(\alpha=i/k\in[\alpha_-,\alpha_+]\)。设 \(a=a(\alpha)>0\) 是
\[
                      a\log(1+1/a)=\alpha
\tag{1}
\]
的解。写 \(x_{k,i,j}\) 为从负无穷数起的第 \(j\) 个负根。

**定理。** 充分大的 \(k\) 下，前 \(J+1\) 个根均简单。对 \(1\le j\le J\)，一致有
\[
\begin{aligned}
   \frac{x_{k,i,j}}{k}
     &= -\frac{1+a}{ja}+O(k^{-2/5}\log k),\\
   x_{k,i+1,j}-x_{k,i,j}
     &=\frac{1}{j a^2\{\log(1+1/a)-1/(1+a)\}}+o(1).
\end{aligned}
\tag{2}
\]
因而在任意固定左端序号，邻列逐隙严格交错。这个尺度随 \(k\) 线性增长。系数抽取的一阶协方差决定第二式的常数。[原猜想](https://arxiv.org/pdf/1201.0622#page=17) · [对数删除尺度](logarithmic-deletions-left-roots.md) · [内部比例的右侧交错](interior-deletion-right-half-interval.md)

## 大标记下的倒数极限

令 \(A^\#_{k,i}(y)=y^{2k-i-1}A_{k,i}(1/y)\)。沿用[倒数级数与精确 Gamma 积分](four-deletion-left-end.md#倒数级数和精确积分)，有
\[
 \frac{A^\#_{k,i}(y)}{(1-y)^{3k-i+1}}=(k!)^2[w^i]\mathcal B_k(y,w),
 \quad
 \mathcal B_k(y,w)=\frac{1}{(k!)^2}\sum_{\ell\ge0}
     e_k\bigl(l(l+w):1\le l\le k+\ell\bigr)y^\ell .
\tag{3}
\]
其中 \(\mathcal B_k(0,w)=\prod_{l=1}^k(1+w/l)\)。对复 \(a\) 在任意正实紧区间的一个固定小邻域内，令
\[
 d(h,a)=\frac{h(1+a)}{a},\qquad
 F_k(h,a)=k^{d(h,a)}
              \frac{\mathcal B_k(-h/k,ka)}{\mathcal B_k(0,ka)}.
\]
对任意固定 \(|h|\le H\)，有一致解析估计
\[
       F_k(h,a)=G(h,a)+O(k^{-2/5}\log k),\qquad
       G(h,a)=\frac{((1+a)/a)^{d(h,a)}}{\Gamma(1-d(h,a))}.
\tag{4}
\]
对紧集内部的固定阶导数有同阶界。下文验证含大标记 \(w=ka\) 的一致性。

在精确积分中，把 \(t^2=w^2/4+huv/k\) 的平方根取在右半平面，令 \(\delta=t-w/2\)。利用 \(u,v\) 对称，双曲余弦的两个积分相等。把 \(u^w\) 并入第一项 Gamma 密度，可写成
\[
 \frac{\mathcal B_k(-h/k,w)}{\mathcal B_k(0,w)}
 =
 \frac{\int_{u,v>0}e^{-u-v}u^{k+w}v^k
       H_k(u,v)\,du\,dv}{\Gamma(k+w+1)\Gamma(k+1)},\qquad
 H_k(u,v)=\frac{\Gamma(1+w)(u/v)^\delta}
                 {\Gamma(1+w+\delta)\Gamma(1-\delta)}.
\tag{5}
\]
在原对称积里平方根的分支可交换。先以小 \(w\) 验证积分与级数相等，再在右半平面的窄扇区解析延拓。具体地，在紧 \(w\) 集上若 \(|t|\) 大，反射与 Stirling 公式给倒数 Gamma 积至多 \((1+|t|)^{O(1)}e^{\pi|\Im t|}\)。指数只损失 \(C\sqrt{|y|}(u+v)\)，因为 \(\sqrt{uv}\,|\log(u/v)|\le C(u+v)\)。当 \(uv\) 很小，在远离 \(w=0\) 的右扇区取 \(t=w/2+O(|y|uv/|w|)\)，可在原点附近保持两个 Gamma 型幂；\(w=0\) 的小盘由原积分恒等式覆盖。于是对 \(y=-h/k\) 和大 \(k\)，解析延拓在固定 \(k\) 的紧集上由可积函数控制。[Gamma 反射和比值公式](https://dlmf.nist.gov/5.5.E3) · [复 Stirling 公式](https://dlmf.nist.gov/5.11)

为在 \(|w|\asymp k\) 控尾，\(\Re w\ge c k\)、\(\Re t\ge0\) 给
\[
        |\delta|=\frac{|h|uv/k}{|t+w/2|}
                    \le C\sqrt{uv/k}.
\]
这里 \(|t+w/2|\ge c'(|t|+|w|)\ge c'|\delta|\)。所以 \((u/v)^\delta\) 的模至多 \(\exp(C(u+v)/\sqrt k)\)。若 \(|\delta|\le c_0 k\)，取 \(c_0\) 充分小，Gamma 比的对数在右扇区沿长 \(|\delta|\) 的线段估计。连同 \(1/\Gamma(1-\delta)\) 的粗界，得到其模至多 \(C\exp(C|\delta|\log k)\)。

若 \(|\delta|>c_0 k\) 且 \(\Re\delta\ge-1/2\)，反射后余下的比值为
\[
 \frac{\Gamma(1+w)\Gamma(\delta)}{\Gamma(1+w+\delta)}
   =\frac{w+1+\delta}{\delta}\,
      \mathrm B(w+1,1+\delta),
\]
其模统一有界，反射正弦至多 \(e^{\pi|\Im\delta|}\)。若 \(\Re\delta<-1/2\)，分母的两个 Gamma 参数分别在右半平面，并且 \(|w+\delta|,|\delta|\ge c_1 k\)。Stirling 公式与 \((w+\delta)-\delta=w\) 给对数模上界 \(C(k+|\delta|)\)。例如实部乘以 \(\log|\cdot|\) 的项合并后至多 \(Ck\)，辐角项至多 \(C(k+|\delta|)\)。在此区 \(k\le|\delta|/c_0\)，因此三种情形统一给出
\[
                      |H_k(u,v)|\le C\exp\{C(\log k)(u+v)/\sqrt k\}.
\tag{6}
\]

可先将 \(u,v\) 限制在 \([\varepsilon k,C_0 k]\)。事实上，在正轴使用实形状 \(k+\Re w+1\) 控制第一项分布，归一误差 \(\Gamma(k+\Re w+1)/|\Gamma(k+w+1)|\) 至多 \(e^{Ck}\)。给定 (6)，Gamma 矩母函数使方形外的质量至多 \(e^{-c_2 k}\)，其中通过选小 \(\varepsilon\)、大 \(C_0\) 可令指数胜过上述归一误差。该结论可直接对两尾分别用 Markov，不等式中的 \(C\log k/\sqrt k\) 只将速率从一改为 \(1-o(1)\)。

在这个方形内 \(\delta\) 保持有界，而且在所需小扇区由正实平方根解析延拓。保持 \(v\) 实，令 \(u\) 的有限径向段旋转至 \(\arg(1+a)\)。两个端点圆弧的归一 Gamma 指数均小于 \(-c_3 k\)。这可从相位 \((1+a)\log(u/k)-u/k\) 直接看出，内端 \(\log\varepsilon\) 与外端 \(-C_0\cos\arg(u)\) 分别压低实部。此段的 \(k^{d}H_k\) 只受固定次 \(k\) 的放大。写 \(u=k(1+a)z,\ v=kv_0\)，其中 \(z,v_0>0\)。第一条射线的归一绝对质量一致有界，Stirling 公式给其离开 \(z=1\) 的指数 \(-k\Re(1+a)(z-1-\log z)\)。实 \(v\) 的对应指数为 \(-k(v_0-1-\log v_0)\)。故可再只留 \(|z-1|,|v_0-1|\le k^{-2/5}\)，其余误差是多项式因子乘 \(e^{-c_4 k^{1/5}}\)。

在保留区域，
\[
 \delta=d(h,a)+O(k^{-2/5}),\qquad
 \frac{\Gamma(1+ka)}{\Gamma(1+ka+\delta)}
          =(ka)^{-\delta}(1+O(k^{-1})).
\]
因此 \(k^d H_k=G(h,a)+O(k^{-2/5}\log k)\)。归一 Gamma 积的总质量为一，旋转余项与尾误差已压低。这证明 (4)。在略大的紧集上作同样估计后，导数结论由 Cauchy 公式得到。

## 取系数的两个相邻指数

现在取实 \(a_k>0\) 使 \(\sum_{l=1}^k ka_k/(l+ka_k)=i\)。统一的 Riemann 和给 \(a_k=a(\alpha)+O(k^{-1})\)，其中 (1) 的导数
\[
               f'(a)=\log(1+1/a)-1/(1+a)>0
\]
在所取区间远离零。以下在同一个半径 \(ka_k\) 同时抽取 \(i,i+1\) 两个系数。简记 \(a_k=a_*\)，令 \(p_l=ka_* /(l+ka_*)\)，
\[
 W(\theta)=e^{-\mathrm i i\theta}\prod_{l=1}^k
                  (1-p_l+p_l e^{\mathrm i\theta}),\qquad
 V=\sum_{l=1}^k p_l(1-p_l)=k a_* f'(a_*)+O(1) .
\]
记 \(\langle g\rangle\) 为以 \(W\) 在 \([-\pi,\pi]\) 积分后除以其积分。分母为 \(2\pi\) 乘独立 Bernoulli 和取值 \(i\) 的概率，渐近为 \(\sqrt{2\pi/V}\)。为见此，在 \(\theta=0\) 附近展开
\[
           W(\theta)=\exp\{-V\theta^2/2+O(k|\theta|^3)\},
           \qquad |W(\theta)|\le e^{-c k(1-\cos\theta)} .
\]
绝对界用 \(l\in[k/2,k]\) 的至少 \(k/2\) 个参数远离零和一。积分在高斯尺度给
\[
 \langle\theta\rangle=O(k^{-1}),\quad
 \langle\theta^2\rangle=1/V+O(k^{-3/2}),\quad
 \frac{\int |W(\theta)\theta^s|\,d\theta}{\int W(\theta)\,d\theta}=O(k^{-s/2}).
\tag{7}
\]
第一式用高斯核的奇部分积分为零，三次指数项给 \(O(k^{-1})\)。另有 \(\langle e^{-\mathrm i\theta}\rangle=1+O(k^{-1})\)。

对 \(\mathcal B_k(-h/k,w)\) 也可把远弧丢掉。对 \(\ell\le k/4\)，式 (3) 的每一积项至少选择了 \(k/4-O(1)\) 个 \(l\in[k/2,k]\)。在那里
\[
       |l+ka_*e^{\mathrm i\theta}|
         \le(l+ka_*) e^{-c(1-\cos\theta)} .
\]
另外，正实半径的 \(\ell\) 项相对 \(\mathcal B_k(0,ka_*)\)，在乘 \(y^\ell\) 后，至多 \((C_H\log k)^\ell/\ell!\)。这是因为把 \(e_k\) 写成全部 \(k+\ell\) 项的乘积乘以倒数的 \(e_\ell\)，新加 \(\ell\) 因子的乘积至多 \((C k^2)^\ell\)，而所有倒数之和至多 \(C\log k/k\)。对 \(\ell>k/4\)，使用
\(\binom{k+\ell}{k}[(k+\ell)(k+\ell+ka_*)]^k\) 控制 \(e_k\)。相对于正半径的 \(\ell=0\) 项，未乘 \(y^\ell\) 的比值至多 \(e^{C k+3\ell}\)，从而乘 \(|y|^\ell\le(H/k)^\ell\) 后为超指数小。取 \(\theta_k=\sqrt{B\log k/k}\)，常数 \(B\) 足够大，则 \(|\theta|\ge\theta_k\) 的部分在下文归一中是任意预先指定的负次幂小量。估计对紧 \(h\) 集成立。

在 \(|\theta|\le\theta_k\)，定义
\[
 g(\theta,h)=k^{d(h,a_*)-d(h,a_*e^{\mathrm i\theta})}
                       F_k(h,a_*e^{\mathrm i\theta}).
\]
固定阶数 \(s\) 的 \(\theta\) 导数一致为 \(O((1+\log k)^s)\)，由 (4) 的解析估计与 \(\theta_k\log k=o(1)\) 立即得出。将同一正因子 \(k^{d(h,a_*)}\) 用于两列，定义
\[
       P_b(h)=k^{d(h,a_*)}
          \frac{[w^b]\mathcal B_k(-h/k,w)}{[w^b]\mathcal B_k(0,w)},
          \quad b=i,i+1 .
\]
Cauchy 积分给 \(P_i=\langle g\rangle+O(k^{-A})\)，\(P_{i+1}=\langle e^{-\mathrm i\theta}g\rangle/\langle e^{-\mathrm i\theta}\rangle+O(k^{-A})\)。这里含 \(g\) 的积分只取近弧，远弧误差 \(A>0\) 可按需固定。由 (7) 作二阶估计，两列都是 \(F_k(h,a_*)+O(\log^2 k/k)\)，亦有相同的 \(h\) 导数估计。

## 根序与差距

\(G(h,a)\) 的零点恰为 \(h_j(a)=ja/(1+a)\)，均为简单正根。在各个固定根的圆盘与半径介于 \(h_{J+1},h_{J+2}\) 的大圆上用 (4) 及 Rouché 定理。结合实系数，\(P_i,P_{i+1}\) 从 \(h=0\) 起各有同序的简单正根 \(h_{i,j},h_{i+1,j}\)，分别距 \(h_j(a_*)\) 为 \(O(k^{-2/5}\log k)\)。由 (3)，这些恰是原多项式从负无穷端数起的根，坐标为 \(x=-k/h\)。

在 \(h=h_{i,j}\)，式 (7) 给 \(g(0,h)=O(\log^2 k/k)\)。所以在
\(\langle(e^{-\mathrm i\theta}-1)g(\theta,h)\rangle\)
中，常数项的贡献为 \(O(\log^2 k/k^2)\)，首项是 \(-\mathrm i\,g_\theta(0,h)/V\)，其余由绝对三次矩至多 \(O(\log^2 k/k^{3/2})\)。而
\[
  g_\theta(0,h)=\mathrm i a_*
      [\partial_a F_k(h,a_*)-\log k\,\partial_a d(h,a_*) F_k(h,a_*)]
          =\mathrm i a_*\partial_a G(h_j(a_*),a_*)+o(1).
\]
于是
\[
          P_{i+1}(h_{i,j})
              =\frac{a_*}{V}\partial_a G(h_j(a_*),a_*)+o(k^{-1}).
\]
用该根附近的 \(P_{i+1}'=\partial_h G(h_j(a_*),a_*)+o(1)\)，得到
\[
  h_{i+1,j}-h_{i,j}
        =\frac{a_*}{V}\,h'_j(a_*)+o(k^{-1})
        =\frac{j}{(1+a)^2 f'(a)\,k}+o(k^{-1}).
\]
其中利用 \(G(h_j(a),a)=0\) 及 \(h'_j(a)=j/(1+a)^2\)。代回 \(x=-k/h\) 即得精确根差 (2)。它为正，相邻序号的间距则为 \(k\) 量级，故 \(x_{k,i,j}<x_{k,i+1,j}<x_{k,i,j+1}\)。∎
