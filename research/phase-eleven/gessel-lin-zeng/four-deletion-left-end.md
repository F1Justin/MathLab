# 左端到中段的四删比较

令 \(G=A_{r,0}\)、\(F=D_{3r-1}A_{r+1,4}\)，其中 \(D_\ell f=(1+\ell x)f+x(1-x)f'\)。下文证明存在绝对常数 \(B\)，使得对充分大的 \(r\)，\(G\) 在 \((-\infty,-B]\) 中的每个相邻根间隙恰含一个 \(F\) 的简单负根。这与[四删比较的右端证明](four-deletion-right-half-line.md)在固定区间重叠。因此 \(F\prec G\) 对充分大的 \(r\) 成立，等权 \(A_{k,4}\) 对充分大的 \(k\) 有 \(2k-5\) 个简单负根。结论的起始秩为存在性常数。[Ma–Wang 的充分条件](https://arxiv.org/html/2610.03111v1#S4.SS5)

## 倒数级数和精确积分

写 \(A^\#_{k,i}(y)=y^{2k-i-1}A_{k,i}(1/y)\)。等权 Jacobi–Stirling 系数的分母恒等式及其完全齐次多项式解释为
\[
 \frac{x A_{k,i}(x)}{(1-x)^{3k-i+1}}
 =\sum_{n\ge0}[w^i]h_k\bigl(j(j+w):1\le j\le n\bigr)x^n .
\]
对每个 \(k\)，右侧的 \(h_k\) 在 \(n\) 上是多项式，利用差分递推配合 \(\sum_{j=1}^n j^\ell\) 的多项式性即可验证。由有限积的差分递推，\(n=-m\) 时的延拓值为 \((-1)^k e_k(j(j-w):1\le j<m)\)。对任意多项式 \(p\)，有 \(-(\sum_{n\ge0}p(n)x^n)|_{x=1/y}=\sum_{m\ge1}p(-m)y^m\)，可逐项对单项式用 \(x\partial_x\) 验证。因而
\[
 \frac{A^\#_{k,i}(y)}{(1-y)^{3k-i+1}}
  =(k!)^2[w^i]\mathcal B_k(y,w),\qquad
 \mathcal B_k(y,w)=\frac1{(k!)^2}
    \sum_{j\ge0}e_k\bigl(l(l+w):1\le l\le k+j\bigr)y^j .
 \tag{1}
\]
这类倒数级数已用于 Schubr 的固定左端序号定理。这里以解析矩产生式估计随秩移动的整片左端。[Gessel–Lin–Zeng 原分母恒等式](https://arxiv.org/pdf/1201.0622#page=5) · [Schubr 固定序号定理](https://research.luminaryoddities.org/all-research?edition=1&paper=extreme-zeros-boundary-interlacing-jacobi-stirling-descent-polynomials)

取 \(a+b=w,\ ab=T\)。由于 \(\prod_{l=1}^{k+j}(l+a)(l+b)=\prod_{l=1}^{k+j}(l(l+w)+T)\)，其中 \(T^j\) 的系数正是 (1) 的第 \(j\) 项。把两个 Pochhammer 因子用独立的 Gamma 积分表示，对 \(T\) 开展偶函数级数并以 \(T=yuv\) 求和，得到
\[
 \mathcal B_k(y,w)=
 \mathbb E\!\left[
  (UV)^{w/2}
  \frac{\cosh(T_*\log(U/V))}
  {\Gamma(1+w/2+T_*)\Gamma(1+w/2-T_*)}
 \right],\quad
 T_*^2=w^2/4-yUV,
 \tag{2}
\]
其中 \(U,V\) 独立，密度均为 \(e^{-u}u^k/k!\)。期望中的函数对 \(T_*\) 为偶函数，与开方分支无关。

为验证在零点邻域的交换，取 \(|w|\le1/4\)。选择 \(\Re T_*\ge0\)，反射公式和 Stirling 公式给出分母倒数的上界 \(C(1+|T_*|)^C\exp(\pi|\Im T_*|)\)，小 \(|T_*|\) 处由倒数 Gamma 的整性直接控制。又 \(|T_*|\le |w|/2+\sqrt{|y|uv}\)，且 \(\sqrt{uv}(\pi+|\log(u/v)|)\le C(u+v)\)。因此 \(|y|\) 取一个固定充分小的上界时，\(e^{-u-v}\) 吸收这个指数放大，原点只损失常数次幂。积分解析，可用 Cauchy 系数公式逐项求 \(y\) 的系数。对小 \(T\) 逐项代回 Gamma 矩积分后得到 (1)，从而证明 (2)。

令 \(y=-\lambda^2\)。在 (2) 中取 \(u=s e^z,\ v=s e^{-z}\)，Jacobian 为 \(2s\)。定义 \(t^2=w^2/4+\lambda^2s^2\)。借助第二类变形 Bessel 函数的积分，
\[
 \mathcal B_k(-\lambda^2,w)=\frac4{(k!)^2}
 \int_0^\infty
 \frac{s^{2k+1+w}K_{2t}(2s)}
      {\Gamma(1+w/2+t)\Gamma(1+w/2-t)}\,ds .
 \tag{3}
\]
这里只需要 \(2K_{2t}(2s)=\int_{\mathbb R}\exp(-2s\cosh z+2t z)\,dz\)，它在 \(\Re s>0\) 解析。[DLMF 的积分式及 Gamma 比值展开](https://dlmf.nist.gov/10.32.E9) · [Gamma 比值](https://dlmf.nist.gov/5.11.iii)

## 从有界左端序号到整片左端的转移

在实 \(\lambda>0\) 定义
\[
 a(\lambda)=\sqrt{1+\lambda^2}-\lambda\operatorname{arsinh}\lambda,\qquad
 q_\pm(\lambda)=2a(\lambda)\pm i\pi\lambda,\qquad
 L_\pm(\lambda)=\log(1/\lambda)\pm i\pi/2.
\]
设 \(M=2k+1/2\)，以及
\[
 C_k(\lambda)=
 \frac{2\sqrt\pi\,\Gamma(M)}
 {\pi (k!)^2\lambda(1+\lambda^2)^{1/4}},\qquad
 \mathcal A_k(\lambda)=C_k(\lambda)|q_-(\lambda)|^{-M}.
\]
对一个实基点 \(0<\lambda_*\le\lambda_0\)，记 \(h_*=k\lambda_*\)、\(L_*=1+\log(1/\lambda_*)\)。有绝对的 \(c>0\)、\(0<\lambda_0\le e^{-3}\)、\(H_0\)，使得当 \(h_*\ge H_0\)，并且 \(|\lambda-\lambda_*|\le c/k,\ |w|\le1/L_*\) 时，
\[
 \mathcal B_k(-\lambda^2,w)
 = C_k(\lambda)\frac{q_-^{-M} e^{wL_-}-q_+^{-M}e^{wL_+}}{2i}
   + O\!\left(\mathcal A_k(\lambda_*)\left[
           k^{-1}+\frac{|w|}{h_*^2}+\frac{|w|^2}{h_*}\right]\right).
 \tag{4}
\]
所有幂与对数由正实 \(\lambda_*\) 的对应分支继续。大 \(H_0\)、小 \(\lambda_0\) 只会缩小所需一致区域。下面证明这一估计。

先在 \(|s|\ge k/4,\ |\arg s|\le1/10\) 中取 \(t\) 近 \(\lambda s\)，有 \(t-\lambda s=O(|w|^2/|\lambda s|)\)。在 Bessel 积分中将 \(z\) 移到 \(z_0+\mathbb R\)，其中 \(z_0=\operatorname{arsinh}\lambda\)。两端的连接弧因 \(\Re(s\cosh z)\) 的指数增长而消失。令 \(b=z-z_0\)，则
\[
 \cosh z-\lambda z
 =a(\lambda)+\sqrt{1+\lambda^2}(\cosh b-1)
             +\lambda(\sinh b-b).
\]
对实 \(b\)，\(|\sinh b-b|\le\cosh b-1\)，所以取 \(\lambda_0\) 足够小后，后两项乘以 \(s\) 的实部大于 \(c_0|s|(\cosh b-1)\)。在 \(|b|\le |s|^{-2/5}\) 使用二次展开，奇三次项积分为零，四次项及三次项平方给出相对 \(O(1/|s|)\) 的误差。外部由高斯上界指数压低。把 \(t\) 从 \(\lambda s\) 移动到实际值，只在被积式上乘 \(e^{2(t-\lambda s)(z_0+b)}\)。用 \(|e^z-1|\le|z|e^{|z|}\) 及同一个高斯界，所得相对误差 \(O(|w|^2/|\lambda s|)\)。因此
\[
 K_{2t}(2s)=\frac{\sqrt\pi\,e^{-2a(\lambda)s}}
                    {2\sqrt s(1+\lambda^2)^{1/4}}\,
     \left(1+O\bigl(|s|^{-1}+|w|^2/|\lambda s|\bigr)\right).
 \tag{5}
\]

Gamma 反射给出
\[
 \frac1{\Gamma(1+w/2+t)\Gamma(1+w/2-t)}
 =\frac{\Gamma(t-w/2)}{\Gamma(t+1+w/2)}
     \frac{\sin\bigl(\pi(t-w/2)\bigr)}{\pi}.
\]
在所用右扇区，Gamma 比与 \(t^{-1-w}\) 的相对误差是 \(O(|w|/|t|^2)\)。在 \(w=0\) 比值精确为 \(1/t\)。固定 \(t\)，对比值的对数加 \((1+w)\log t\) 后求 \(w\) 导数，得到 \(\log t-\tfrac12[\psi(t-w/2)+\psi(t+1+w/2)]\)，其中 \(\psi=\Gamma'/\Gamma\)。将 \(\psi(t+u)=\log t+(u-1/2)/t+O(t^{-2})\) 代入，两个 \(t^{-1}\) 项抵消。这样得到所需的 \(O(|w|/|t|^2)\)，而不引入无标记的 \(1/h_*\) 误差。

把正弦拆为两个指数项。仅在 \(|s|\ge k/4\) 拆分和移线，故 Gamma 比与开方全程解析。对每项把 \(s\) 旋转到 \(\arg s=-\arg q_\mp\)，分别消除相位振荡。此时 \(e^{-q_\mp s}\) 的模是 \(e^{-|q_\mp||s|}\)，可以在绝对值下积分。式 (5)、Gamma 比以及 \(t=\lambda s+O(|w|^2/|\lambda s|)\) 使每项在主因子之外的误差至多
\[
 O\left(|s|^{-1}+\frac{|w|}{|\lambda s|^2}+
                     \frac{|w|^2}{|\lambda s|}\right).
\]
主积分的 \(s\) 次数为 \(2k+1+w-1/2-1-w=M-1\)，故得到 \(\Gamma(M)q_\mp^{-M}\)。沿新射线每项误差乘的幂为 \(\lambda^{-w}\)，模一致有界，因为 \(|w|\le L_*^{-1}\)。此外在 \(|\lambda-\lambda_*|\le c/k\) 内，\(|q_\mp|^{-M}\) 与 \(|q_-(\lambda_*)|^{-M}\) 的比有绝对上下界。

补回 \(|s|<k/4\) 的主积分及原积分，并计入旋转起点的短圆弧，只引入指数小的相对误差。具体地，取 \(\lambda_0,c\) 足够小，使 \(|q_\pm|\le2.1\)。在 \(1\le |s|\le k/4\) 的实段和 \(|s|=k/4\) 的弧上，Bessel 积分用 \(\cosh z\ge1+z^2/2\) 配合 \(|t|\le \lambda_0|s|+O(1)\) 给出指数衰减。在弧上也可在反射公式拆开的项上分别乘 \(\exp(\pi|\Im t|)\) 而保留衰减。于是小段及短弧的未归一化积分绝对值至多 \((k/4)^{2k+O(1)}\)。\(0<s<1\) 上用 \(\cosh z\ge e^{|z|}/2\) 只失固定次 \(s\) 的幂。由 Stirling 的下界，\(\Gamma(M)/2.1^M\) 指数地大于以上上界。外侧移线在无穷远也绝对收敛，因 \(\Re(q_\pm s)\ge c|s|\)。这完成 (4)。

## 比较多项式的左端相位

在 \(x=-1/\lambda^2\) 上，记 \(\theta=\arg(1/q_-)>0\)、\(\varphi=\arg L_+>0\)。上一证明的原空间坐标满足 \(\lambda(x)\) 的实部等于 \(2a(\lambda)/\lambda\)。这里用 \(\theta,\varphi\) 表示相同的相位，避免在倒数变量中引入大的复参数。对固定 \(i\)，由 (4) 在 \(|w|=1/L_*\) 上取系数。在实轴，除以正振幅 \(\mathcal A_k|L_+|^i/i!\) 后给出
\[
 \frac{[w^i]\mathcal B_k(-\lambda^2,w)}
      {\mathcal A_k|L_+|^i/i!}
 =\sin\big((2k+1/2)\theta-i\varphi\big)
  +O_i\left(k^{-1}+\frac1{L_*h_*^2}+\frac1{L_*^2h_*}\right).
 \tag{6}
\]
同一误差在 \(|\lambda-\lambda_*|\le c/k\) 中有解析归一化，使用 \(q_-q_+\) 与 \(L_-L_+\) 的固定分支延拓正振幅。误差的一次 \(\lambda\) 导数至多是 \(O(k)\) 倍相同界。对 \(i=0\)，直接用 \(w=0\) 的 (4) 得 \(O(k^{-1})\)，故其导数误差为 \(O(1)\)。

若 \(d=\deg f\)，则反转 \(D_\ell f\) 给出
\[
 (D_\ell f)^\#=((d+1)y+\ell-d)f^\#+y(1-y)(f^\#)'.
\]
对 \(F\) 用 \(d=2r-3,\ \ell=3r-1\)，在 (1) 的分母下化成精确式
\[
 \frac{F^\#(y)}{(1-y)^{3r+1}((r+1)!)^2}
  =(r+2+y\partial_y)[w^4]\mathcal B_{r+1}(y,w).
 \tag{7}
\]
而 \(\frac{G^\#(y)}{(1-y)^{3r+1}(r!)^2}=\mathcal B_r(y,0)\)。取 \(k=r+1\)。在 (4) 的 \(q_-\) 项上应用 \(r+2+y\partial_y=k+1+\lambda\partial_\lambda/2\)。所得首因子
\[
 k(1-\lambda q_-'/q_-)=\frac{2k\sqrt{1+\lambda^2}}{q_-}
\]
使用 \(a'=-\operatorname{arsinh}\lambda\)。其余因子为 \(O(1)\)，因为 \(\lambda C_k'/C_k\) 和 \(\lambda L_-'/L_-\) 一致有界。Cauchy 估计使 (4) 的误差经此算子只增加 \(O(k)\)，与首项同阶。故在相同的倒数坐标中，\(G^\#,F^\#\) 分别除以正振幅后的两个主相位为
\[
 \sin\Phi,\quad \sin(\Phi-\Delta),\qquad
 \Phi=(2r+1/2)\theta,\qquad \Delta=4\varphi-3\theta .
 \tag{8}
\]
误差界分别为 \(O(1/r)\) 和 (6) 的 \(i=4\) 界，在略小复圆盘上仍一致。一旦再作一次 \(\lambda\) 导数，两种归一化误差都至多增加 \(O(r)\)。

取 \(\lambda_0\) 足够小，使 \(c_1/L_*\le\Delta\le\pi/4\)，这由 \(\theta\asymp\lambda\) 与 \(\varphi\asymp1/L_*\) 即得。又 \(\theta'=2\pi\sqrt{1+\lambda^2}/|q_-|^2\) 一致远离零，\(|\Delta'|\le C(1+1/(\lambda L_*^2))\)。先固定充分大的 \(H_0\)，再取大 \(r\)，则在 \(H_0/r\le\lambda\le\lambda_0\) 内，两个相位导数都为正且为 \(r\) 量级。因为 \(L_*\le 1+\log(r/H_0)\)，可同时使两种值误差小于 \(c_1/(10L_*)\)，并使导数误差小于相位导数下界的十分之一。每个 \(G^\#\) 根的相位在 \(j\pi\) 的 \(O(1/r)\) 邻域内，且每个完整的这种相位邻域恰有一根。相邻 \(G^\#\) 根的 \(\Phi-\Delta\) 之间只经过一个整数相位节点，它与两端相位的距离均远大于 \(F^\#\) 的误差。相邻端点异号，给出一个 \(F^\#\) 根。任一根都在该节点的小邻域，归一化导数严格同号，给出唯一性与简单性。

## 左端固定尺度及拼接

为在 \(k\lambda\) 有界时连接上述证明，可直接使用 (2)。对有界复 \(h=k\lambda\) 及 \(|w|\le1/4\)，设
\[
 R(h,w)=\frac{1}
 {\Gamma(1+w/2+\sqrt{h^2+w^2/4})\,\Gamma(1+w/2-\sqrt{h^2+w^2/4})}.
\]
有一致解析估计
\[
 k^{-w}\mathcal B_k(-h^2/k^2,w)=R(h,w)+O(k^{-1/2}). \tag{9}
\]
事实上将期望写为 \(Z=U/k,W=V/k\) 的函数，在 \(1/2\le Z,W\le3/2\) 上相对于 \(Z,W\) 一致 Lipschitz。\(\mathbb E(|Z-1|+|W-1|)=O(k^{-1/2})\)。其余区域的概率被 Gamma 矩母函数指数压低。由 (2) 下方的同一 Gamma 界，该归一化被积式的增长至多是 \(Z,W\) 的固定正负幂乘 \(\exp(C(Z+W))\)。各固定指数的二阶矩一致有界，由 Gamma 积分及 Stirling 比值即得。因此尾部用 Cauchy–Schwarz 控制。这证明 (9)，对紧集略作扩展还能用 Cauchy 公式取 \(h\) 导数。

在 \(w=0\)，\(R(h,0)=\sin(\pi h)/(\pi h)\)。在正整数 \(j\) 处，反射公式给出
\[
 R_w(j,0)=\frac{(-1)^{j+1}}{2j}.
\]
由 (9) 在固定 \(h\) 区域取固定标记系数，得到
\[
 \frac{[w^i]\mathcal B_k(-h^2/k^2,w)}{(\log k)^i/i!}
 =\frac{\sin(\pi h)}{\pi h}
     +\frac{i}{\log k}R_w(h,0)
     +O_i\big((\log k)^{-2}+k^{-1/2}\big).
 \tag{10}
\]
在 \(i=0\) 时保留更精确的 \(O(k^{-1/2})\)。对 \(F^\#\)，(7) 中 \(y\partial_y=h\partial_h/2\) 相对于 \(r+2\) 只给 \(O(1/r)\) 的修正。比较时 \(k=r+1\) 和 \(r\) 的 \(h\) 坐标相差 \(O(1/r)\)，所以对 \(G^\#\) 的第 \(j\) 个固定左端根，\(h=j+O(r^{-1/2})\)。式 (10) 表明 \(F^\#\) 在该处的归一化符号为 \((-1)^{j+1}\)，其中非零首差为 \(2(-1)^{j+1}/(j\log r)\)。均匀的值误差与导数误差也给出固定区域的根定位与简单性。任取固定的整数 \(j>H_0+2\)，以上定号与 (8) 的区间重叠。

固定尺度上 \(G^\#\) 的第一根在 \(h=1+o(1)\)，从 \(h=0\) 到这根无遗漏。取固定 \(B>4/\lambda_0^2\)，右端定理覆盖 \([-B,0)\)，与本证明的 \(\lambda\) 区间在固定宽度中重叠。两个重叠都含相邻根间隙。因此 \(G\) 从最左根到最右根的每一间隙都含一个 \(F\) 根。由于 \(\deg F=\deg G-1\)，这些根耗尽 \(F\) 的次数，并且严格交错。Ma–Wang 还证明 \(A_{r+1,3}\prec A_{r,0}\)，所以 \(F+A_{r+1,3}\) 也严格交错 \(G\)。插入算子恒等式
\[
 A_{r+2,4}=D_{3r}\bigl(F+A_{r+1,3}\bigr)
\]
给出最后一步。在和多项式的每个负根处，\(D_{3r}\) 的值为 \(x(1-x)\) 乘该多项式的导数。再用零点处的正数值，以及 \(3r\) 大于该多项式次数而使最高项系数严格为正，符号交替给出所有 \(2r-1=2k-5\) 个简单负根。∎

## 任意固定删除数的左端

对每个固定 \(M_0\)，上述左端估计也给出 \(A_{k,i}\) 与 \(A_{k,i+1}\) 的逐间隙交错，对 \(0\le i<M_0\) 一致成立。具体地，存在 \(B_{M_0}>0\)，使得充分大的 \(k\) 时，\(A_{k,i}\) 在 \((-\infty,-B_{M_0}]\) 内的相邻根间隙恰含一个 \(A_{k,i+1}\) 的简单负根。移动区间用 (6)，相邻相位差恰为 \(\varphi\asymp1/L_*\)。在固定尺度，(10) 给出
\[
 h_{i,j}=j+\frac{i}{2\log k}+O_{M_0,j}\big((\log k)^{-2}+k^{-1/2}\big)
\]
及每个根的简单性，故同一序号的 \(A_{k,i+1}\) 根严格在 \(A_{k,i}\) 根的右边。固定序号区间与移动区间仍可取相邻根间隙重叠。结合[移动中段](fixed-deletion-moving-band.md)，对固定删除数尚未覆盖的根集中于靠近零的一端。

[倒数级数恒等式的整数复算](check_left_reversal.py) · [Kanako 回执](verification/left-reversal-kanako.log)
