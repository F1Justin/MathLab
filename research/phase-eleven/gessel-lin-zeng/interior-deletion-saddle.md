# 线性删除比例的双鞍相位与局部交错

**定理。** 固定 \(0<\alpha_-<\alpha_+<\sqrt3-1\)。存在 \(V_0>0\)，使得在固定负实区间 \(x=-e^{-V}\)、\(V_0\le V\le V_0+1\) 内，等权 \(A_{k,i}\) 有下述双鞍余弦式，对 \(\alpha_-\le i/k\le\alpha_+\) 一致。相位沿 \(V\) 的导数为 \(k\) 量级，每个完整的相位零点邻域恰有一个简单负根。特别地，每列在此固定区间内有 \(\Theta(k)\) 个简单负根。若 \(i,i+1\) 为范围内的相邻列，且 \(A_{k,i}\) 的两个相邻根均在该区间内，则它们之间恰有一个 \(A_{k,i+1}\) 的简单负根。

这里删除数与保留数均为线性量级。固定负实区间里的根序号已超出[全列原点端 theta 带](all-columns-theta-interlacing.md)。以下从完全齐次生成函数的 Laplace 极点分解出发，先精确提取时间变元的两主波，再对标记变元转移。[原猜想](https://arxiv.org/pdf/1201.0622#page=17)

## 两个精确波

取 \(N=2k-i\)，并用[波动生成式](fixed-deletion-wave-reduction.md)的 \(\mathcal Q(t,x,w)\)。它满足
\[
 [t^Nw^i]\mathcal Q=\frac{x A_{k,i}(x)}{N!(1-x)^{3k-i+1}}.
\tag{1}
\]
令 \(a=a(w)=(w+\sqrt{4+w^2})/2\)、\(r=a^2\)，沿 \(a(0)=1\) 的支。若 \(|w|<\sqrt2\)，则 \(\Re r>0\)。事实上，写 \(a=e^\eta,\ w=2\sinh\eta\)，在该支有 \(|\sin\Im\eta|\le|w|/2<1/\sqrt2\)，而 \(\Im\eta\) 从零连续出发，故 \(|\Im\eta|<\pi/4\)。

对 \(Q_n(t,w)\) 作 Laplace 变换，\(\partial_t^{2n}Q_n\) 的变换为
\[
 \frac{s^{2n-1}}{\prod_{\ell=1}^n(s-a\ell)(s+a^{-1}\ell)}
 \qquad(n\ge1).
\]
这里 \(Q_n\) 的低于 \(2n\) 阶初始导数全为零。取 \(s=aj\) 的留数，再在 \(\mathcal Q=\sum_{n\ge0}x^n\partial_t^{2n}Q_n\) 中按 \(n=j+h\) 求和，得到
\[
 \begin{aligned}
 \mathcal Q(t,x,w)&=1+\mathcal Q^+(t,x,w)+\mathcal Q^+(-t,x,-w),\\
 \mathcal Q^+(t,x,w)&=\sum_{j\ge1} B_j(r,x)(x e^{at})^j,\\
 B_j(r,x)&=
 \frac{r^j j^{2j-1}\Gamma(1+rj)}
      {\Gamma(j)\Gamma(1+(r+1)j)}
 \,{}_0F_1(1+(r+1)j;-rxj^2).
 \end{aligned}
\tag{2}
\]
确切地，正极点在固定 \(n\) 的留数是
\[
 (-1)^{n-j}\frac{r^n j^{2n-1}\Gamma(1+rj)}
    {\Gamma(j)(n-j)!\Gamma(1+rj+n)}.
\]
对于任意固定 \(|w|\le w_1<\sqrt2\)，Gamma 比的 Stirling 估计给出 \(h=0\) 的系数至多 \(C^j\)。额外的 \(h\) 和在取绝对值后至多为 \(e^{C|x|j}\)，因为 \(|(1+(r+1)j)_h|\ge(cj)^h\)。因此 (2) 在 \(x\) 充分小及 \(t\) 的原点邻域可绝对求和。由 \(N+i=2k\)，(1) 中所取系数为正波所取系数的两倍。

## 精确的 Laplace 密度

写 \(x=-e^{-V}\)，\(d=\sqrt{-rx}\)，\(R=r+1\)，以及
\[
 \mathcal D=\sqrt{1+4d^2/R^2},\quad
 \kappa_0=2+R\log(r/R),\quad
 \kappa=\kappa_0+R\bigl(\mathcal D-1-\log((1+\mathcal D)/2)\bigr).
\tag{3}
\]
这些支取在正 \(r\) 和负 \(x\) 的相应实值。对正 \(r\) 的任意固定紧区间和充分小的 \(\sqrt{-x}\)，存在下式。它在这些实参数的一个固定复邻域继续成立。
\[
 B_j(r,x)=C_r e^{j\kappa}\int_0^\infty e^{-j u}M(u;r,x)\,du,\qquad
 C_r=\frac{\sqrt r}{\sqrt2\,\pi},
\tag{4}
\]
其中
\[
 M(u;r,x)=m_0(r,x)u^{-1/2}+O(u^{1/2})\quad(u\downarrow0),\qquad
 M(u;r,x)=O_\varepsilon(e^{\varepsilon u})\quad(u\ge1).
\tag{5}
\]
核及 \(m_0\) 关于参数全纯，且 \(m_0\) 在实参数为正。两处估计在略缩小的复邻域内一致。

为证明 (4)，用 \({}_0F_1\) 的对称区间积分，将 \(B_j\) 分解为
\[
 \frac{ r^j j^{2j-1}\Gamma(1+rj)}
      {\sqrt\pi\,\Gamma(j)\Gamma(Rj+1/2)}
 \int_{-1}^1 (1-z^2)^{-1/2}\exp(j\phi(z))\,dz,\qquad
 \phi(z)=2dz+R\log(1-z^2).
\tag{6}
\]
该积分式也可将 \(e^{2jdz}\) 展开，再对偶次项作 Beta 积分验证。

先处理 (6) 的 Gamma 因子。置
\[
 b_\ell(u)=\frac{e^{-\ell u}/(1-e^{-u})-1/u+\ell-1/2}{u}
       \qquad(\ell=0,1/2,1).
\]
对 \(\Re s>0\)，\(\log\Gamma(s+\ell)-(s+\ell-1/2)\log s+s-\tfrac12\log(2\pi)\) 等于 \(\int_0^\infty e^{-su}b_\ell(u)\,du\)。这可对 \(s\) 微分，使用 \(\Gamma'/\Gamma\) 的积分式，再用 \(s\to+\infty\) 确定常数。把三项按 \(r,1,R\) 缩放后，(6) 的前因子就是
\[
 C_r e^{j\kappa_0}\exp\left(\int_0^\infty e^{-ju}
       \left[\frac{b_1(u/r)}r-b_0(u)-\frac{b_{1/2}(u/R)}R\right]du\right).
\]
用 \(b(u)\) 记方括号。它对 \(u\ge0\) 有界，在参数的复邻域内仍然如此。缩放公式先在实 \(r>0\) 得出，复参数由全纯延拓。将指数按卷积展开得到
\[
 C_r e^{j\kappa_0}\left(1+\int_0^\infty e^{-ju}b_*(u)\,du\right),
 \qquad b_*=\sum_{l\ge1}\frac{b^{*l}}{l!}.
\]
因为 \(|b^{*l}(u)|\le C^l u^{l-1}/(l-1)!\)，\(b_*\) 在每个有限 \(u\) 区间上一致收敛，并对任意固定 \(\varepsilon>0\) 有 \(O_\varepsilon(e^{\varepsilon u})\) 的界。[NIST DLMF，Binet 及 psi 积分](https://dlmf.nist.gov/5.9)

再处理 (6) 的积分。对实参数，\(\phi\) 有唯一极大点 \(z_*=2d/[R(1+\mathcal D)]\)，极大值为 \(\phi_*=\kappa-\kappa_0\)。以 \(z=\tanh\xi\) 改变坐标，记 \(\widehat\phi(\xi)=2d\tanh\xi-2R\log\cosh\xi\)。令左右两个分支分别以 \(u=\phi_*-\widehat\phi(\xi)\) 重参数化。于是该积分为
\[
 e^{j\phi_*}\int_0^\infty e^{-ju}
 \left(\operatorname{sech}\xi_+(u)\,\xi_+'(u)-
       \operatorname{sech}\xi_-(u)\,\xi_-'(u)\right)du ,
\]
把括号记为 \(\rho(u)\)。在极大点采用解析平方根变量 \(\sqrt u\)，两个分支由 \(\sqrt u\mapsto-\sqrt u\) 相互得到。因此 \(\rho(u)=m_0u^{-1/2}+O(u^{1/2})\)，其中
\[
 m_0=\operatorname{sech}\xi_*\sqrt{2/(-\widehat\phi''(\xi_*))},\qquad
 \xi_*=\operatorname{arctanh}z_* .
\]
该构造在小 \(u\) 对参数全纯，且在任意正的有限 \(u\) 区间由普通隐函数定理保持。对充分大的 \(u\)，在相应左右半平面取
\(\log\cosh\xi=\pm\xi-\log2+\log(1+\exp(\mp2\xi))\)，其支与实轴上的函数一致，小对数由零处继续。这给出
\(\widehat\phi(\xi)=\pm 2d+2R\log2\mp2R\xi+O(e^{-2|\Re\xi|})\)。
主线性式的逆加一个指数小的收缩，给出两根 \(\xi_\pm(u)=\pm u/(2R)+O(1)\)，以及一致有界的 \(u\) 导数。因而 \(\rho(u)\) 指数衰减，并对同一复参数邻域解析。积分恒等式由实参数延拓，原积分也在这个邻域内全纯。将两个 Laplace 因子相乘，得到 (4)，其中 \(M=\rho+b_* *\rho\)，于是 (5) 成立。

## 时间系数的两主波

写 \(B=V-\kappa\)，\(B_\pm=B\pm\mathrm i\pi\)，并记 \(U=at\)。由 (4) 求几何和，
\[
 \mathcal Q^+(t,x,w)
       = C_r\int_0^\infty M(u;r,x)\frac{-1}{1+e^{B+u-U}}\,du .
\tag{7}
\]
下面取 \(V\) 在一个充分靠右的固定区间 \([V_0,V_0+1]\)，允许略大的固定邻域。参数 \(w\) 此处限制在某个固定正实紧区间的窄复邻域，保证 \(|\Im B|<\pi/4\)。在 \(u\ge1\) 的部分，被积式在 \(|U|\le\Re B+1/2\) 一致解析有界，并由 (5) 可积。由于 \(|B_\pm|-\Re B=(\Im B_\pm)^2/(|B_\pm|+\Re B)=O(1/V)\)，这个 Cauchy 半径以固定比例超过两个主极点的模。对 \(0\le u\le1\)，由 \(\cosh\) 的乘积对数求导得
\[
 [U^N]\frac{-1}{1+e^{B+u-U}}=
       \sum_{h\in\mathbb Z}\frac1{(B+u+(2h+1)\mathrm i\pi)^{N+1}}\qquad(N\ge1).
\]
这里乘积对数导数为 \(\tfrac12\tanh((B+u-U)/2)\)，它与左式只差一个常数。展开在 \(U=0\) 可逐项进行。[NIST DLMF，\(\cosh\) 无穷积](https://dlmf.nist.gov/4.36.E2)

除了 \(\pm\pi\) 的两项外，其余分母的模比 \(\max(|B_+|,|B_-|)\) 至少大一个固定比例。整个余和用三次幂的绝对收敛合并，此比例也一致。对两主项，使用 (5) 与 Beta 积分
\[
 \int_0^\infty\frac{u^{-1/2}}{(B_\pm+u)^{N+1}}\,du
  =\frac{\sqrt\pi\,\Gamma(N+1/2)}{\Gamma(N+1)} B_\pm^{-N-1/2}.
\]
将积分截在一及将 \(M\) 换成 \(m_0u^{-1/2}\) 的相对误差为 \(O(N^{-1})\)。例如误差核在 \(u\) 小时为 \(O(u^{1/2})\)，而 \(|B_\pm+u|\ge |B_\pm|(1+c u)\) 对 \(0\le u\le1\) 一致成立。远离零的误差指数小。由此记
\[
 \beta_N=\frac{\sqrt\pi\,\Gamma(N+1/2)}{\Gamma(N+1)},\qquad
 A_\pm(w,V)=C_r m_0(r,x)B_\pm^{-1/2}.
\]
式 (7) 的时间系数可写成两项和一个余项。
\[
 [t^N]\mathcal Q^+
 =\beta_N a^N\sum_{\pm} B_\pm^{-N} A_\pm(1+O(N^{-1}))
          +\mathcal E_N.
\tag{8}
\]
每个 \(O(N^{-1})\) 来自该支自己的 \(u\in[0,1]\) 积分，并关于参数全纯。\(\mathcal E_N\) 关于参数全纯，且有界于 \(C |a|^N e^{-cN}\min_\pm |B_\pm|^{-N}\)。对实 \(V,w\)，两主项互为共轭。

另在任意固定的 \(|w|\le w_1<\sqrt2\) 上，(2) 直接给出远弧粗界
\[
                       |[t^N]\mathcal Q^+|\le C |a(w)|^N/(V-S)^N
\tag{9}
\]
其中 \(S\) 固定。事实上 \(|B_j|\le C_1^j\)，所以 \(U\) 的半径 \(V-S\) 的圆上绝对求和一致有界。此界在 \(V\) 的小复邻域相应使用 \(\Re V-S\)。

## 标记鞍及相位

令 \(\lambda=i/N\)。由 \(\alpha_+<\sqrt3-1\)，\(\lambda\) 落在 \((0,1/\sqrt3)\) 的一个固定紧区间内。记
\[
 \Psi_\pm(w;\lambda,V)=\log a(w)-\log B_\pm(w,V)-\lambda\log w .
\]
在 \(y=\log w\) 的坐标中，去掉 \(-\log B_\pm\) 后的鞍点为 \(w_0=2\lambda/\sqrt{1-\lambda^2}\)。其二阶导数为 \(\lambda(1-\lambda^2)>0\)。这些点在 \(0<w<\sqrt2\) 的固定紧区间内。在其复邻域，\(-\log B_\pm=-\log V+O(V^{-1})\)，同样控制固定阶 \(y\) 导数。由隐函数定理，充分大 \(V_0\) 时两支有唯一相近鞍点 \(w_\pm\)，满足
\[
 \partial_y\Psi_\pm(w_\pm)=0,\qquad
 \log(w_\pm/w_0)=O(V^{-1}),\qquad
 Q_\pm=\partial_y^2\Psi_\pm(w_\pm)
                   =\lambda(1-\lambda^2)+O(V^{-1}).
\]
对实 \(V,\lambda\)，\(w_-=\overline{w_+}\)，并且 \(\Im\log w_+=O(V^{-2})\)。最后一点是把 \(B_\pm\) 改为实分支 \(B\) 后得到实鞍点，再注意两者的 \(y\) 导数之差只有 \(O(V^{-2})\)。记 \(U_\pm=A_\pm(w_\pm,V)/\sqrt{Q_\pm}\)，平方根由正实二阶导数继续。

在 \(|w|=|w_+|\) 取 \([w^i]\)。固定一个充分小的角宽。靠正轴的弧上使用 (8)，每一支沿自身鞍点取 \(y=\log w_\pm+\mathrm i v\)。在该弧的统一复邻域里，\(\Re\partial_y^2\Psi_\pm\) 有固定正下界，故
\[
             \Re\big(\Psi_\pm(w_\pm e^{\mathrm i v})-\Psi_\pm(w_\pm)\big)
             \le -c v^2 .
\]
将指数在 \(|v|\le N^{-2/5}\) 展开至三次，对称高斯积分消去奇项，四次项与三次项平方给相对 \(O(N^{-1})\)。外部由 \(e^{-cNv^2}\) 压低，幅度的一阶项也按奇偶性处理。因时间系数的相对余差在复邻域内全纯有界，(8) 的每支贡献为
\[
                 \frac{\beta_N}{\sqrt{2\pi N}}\,
                 U_\pm e^{N\Psi_\pm(w_\pm)}(1+O(N^{-1})).
\]
在靠正轴的弧上，(8) 的时间余项对两个主波均指数小。远离正轴的弧上用 (9)。因为 \(|w|=2|\sinh\eta|\) 且
\(|\sinh\eta|^2=\sinh^2\Re\eta+\sin^2\Im\eta\)，\(|a(w)|\) 在 \(|w|=\text{常数}\) 上的唯一最大值在正实点。在固定角宽之外，其对数有统一差距。取 \(V_0\) 足够大，使它严格支配 (9) 相对于鞍振幅的 \(O(N/V)\) 指数损失。这样远弧也指数小。

这些误差可在每个实 \(V\) 基点的 \(|\Delta V|\le c/N\) 内保持。具体地，两鞍点的 \(y\) 坐标各只变动 \(O(1/N)\)。每一局部弧可在 \(y\) 坐标平移实部到该支鞍点的位置，再按上述高斯界积分。两端连接线仍距鞍点一个固定角宽，所以指数小。余项和远弧保留原轮廓，指数余量仍成立。因此复转移的误差除以
\(\sqrt{U_+U_-}\exp(N(\Psi_+(w_+)+\Psi_-(w_-))/2)\)
及公共正系数后，为 \(O(N^{-1})\) 的解析函数。乘积平方根在实轴取正。

最后乘回两波同贡献的因子。式 (1) 的左侧为
\[
 \frac{4\beta_N}{\sqrt{2\pi N}}\,|U_+|e^{N\Re\Psi_+(w_+)}
    \left(\cos\Phi_{k,i}(V)+O(N^{-1})\right),
 \qquad
 \Phi_{k,i}=N\Im\Psi_+(w_+)+\arg U_+ .
\tag{10}
\]
归一化后的 \(O(N^{-1})\) 的一次 \(V\) 导数为 \(O(1)\)，由刚才的复圆盘和 Cauchy 公式得到。所有误差对所述 \(i/k,V\) 一致。

## 根数与相邻列

因为 \(\Psi_+\) 在鞍点对 \(y\) 的导数为零，
\[
 \frac{d}{dV}\Psi_+(w_+;\lambda,V)
       =-\frac{1-\kappa_V}{V-\kappa+\mathrm i\pi}.
\]
这里 \(\kappa_V\) 固定 \(w\) 求导，按 (3) 为 \(O(e^{-V})\)。又因 \(\Im\log w_+=O(V^{-2})\)，\(\Im\kappa=O(V^{-2})\)。于是
\[
              \Phi_{k,i}'(V)=N(\pi/V^2+O(V^{-3}))+O(1)>0 .
\]
式 (10) 的根-相位误差为 \(O(N^{-1})\)。在距离半整数 \(\pi\) 节点充分小的固定相位邻域，主余弦的导数具有固定符号且为 \(N\) 量级，导数误差仅为 \(O(1)\)。每个完整的邻域因而恰有一个简单根。根数也等于相位跨过的半整数节点数加 \(O(1)\)。这给出固定区间内的线性根数。

比较相邻列时，让 \(i\) 在长度一的区间连续变化，以 \(N=2k-i,\ \lambda=i/N\) 代入鞍式。标记指数部分的导数为
\[
        \frac{d}{di}\big(N\Psi_+(w_+;\lambda,V)\big)
                 =\log B_+ -\log a(w_+)-\log w_+ .
\]
其虚部为 \(\pi/V+O(V^{-2})\)，而 \(\arg U_+\) 的改变量是 \(O(1/k)\)。取足够大的固定 \(V_0\)，相邻列相位差在整个区间一致落在 \((0,\pi)\) 内，且距端点有严格正余量。两列的相位节点误差趋零，故基列的任意两个相邻根处，另一列的相位恰跨过一个半整数节点。由值和导数界，该间隙恰有一个简单负根。∎
