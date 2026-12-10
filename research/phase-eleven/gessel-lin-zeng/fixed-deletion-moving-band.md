# 固定删除数的幂尺度交错带

对任意固定 \(M\)，存在 \(\epsilon_M>0\)，使得当 \(k\) 充分大时，等权下降多项式 \(A_{k,i}\) 的相邻删除数 \(0\le i<M\) 在
\[
 \mathcal I_k=\{x<0:\ |\lambda(x)|\le k^{\epsilon_M}\},\qquad
 \lambda(-a)=2\sqrt{1+a}+\log a-2\log(1+\sqrt{1+a})+i\pi
\tag{1}
\]
逐负根间隙严格交错。两个相邻负根若都在 \(\mathcal I_k\)，则它们都是简单根，且其间恰有下一删除列的一个简单负根。若 \(M\ge4\)，同一结论适用于 Ma–Wang 的比较 \(D_{3r-1}A_{r+1,4}\) 与 \(A_{r,0}\)，此时用 \(r+1\) 作 (1) 中的 \(k\)。靠近负无穷和靠近原点的端点分别满足 \(-x\sim k^{2\epsilon_M}/4\) 和 \(-x\sim4e^{-2}\exp(-k^{\epsilon_M})\)。每个固定删除数的列有 \(2k-i-1-O_M(k^{1-\epsilon_M})\) 个经此证明的简单负根。四删比较中至多 \(O_M(r^{1-\epsilon_M})\) 个间隙留在这条带的外侧。

沿用[固定删数的中段相位](fixed-deletion-bulk.md)中的两路基准、标记余项与极阶。用 \(v=\log(-x)\) 作参数，在负轴选 \(\log x=v+i\pi\)。写 \(\lambda_m=2m\pi i\)、\(\zeta_m=\lambda(x)-\lambda_m\)（\(m=0,1\)），\(R(x)=\min_m|\zeta_m(x)|\)。估计用 \(\mathcal R=1+|\lambda(x_0)|\)，其中 \(x_0=-e^{v_0}\) 是负实基点。下文还允许 \(|v-v_0|\le c/\mathcal R^2\) 中的复参数，\(c>0\) 取充分小的绝对常数。\(R(x)\asymp\mathcal R\)，且 \(|h(x)|\) 与 \(|v|\) 都是 \(O(\mathcal R)\)。对实 \(x\) 这从 \(h=\sqrt{1-x}\) 和 \(\Re\lambda=2h+\log((h-1)/(h+1))\) 得到，当 \(h\ge2\) 时后一式大于 \(2h-2\)。复参数估计由 \(\partial_v\lambda=h\) 和 \(\partial_v h=-x/(2h)\) 得到，\(\lambda\) 的位移至多 \(C c/\mathcal R\)。

## 势函数在特征锥上的积分

空间变量用 \(z\) 表示，转折点集为 \(\mathcal T=2\pi i\mathbb Z\)。盘 \(|z-\lambda(x)|<R(x)\) 到 \(\lambda_0,\lambda_1\) 之外的转折点的距离至少 \(c_1/\mathcal R\)。确实，在实 \(x_0\) 上，最近危险值之外的模差最小为
\[
 \sqrt{(\Re\lambda)^2+9\pi^2}-\sqrt{(\Re\lambda)^2+\pi^2}
 =\frac{8\pi^2}{\sqrt{(\Re\lambda)^2+9\pi^2}+\sqrt{(\Re\lambda)^2+\pi^2}}.
\]
允许的复位移只会以 \(O(c/\mathcal R)\) 改变此差。对盘内接近最近两转折点的局部支，\(\log X\) 仍取趋于 \(\lambda_m\) 的支。这可先在实基点的盘中沿 \(\Im z\in(0,2\pi)\) 继续，再用两盘的重叠。沿从实基点到 \(\lambda_m\) 的线段，选一个距离端点固定为 \(\rho_0/4\) 的点，其中 \(\rho_0\) 是上一证明所用的局部半径。此点到实盘边界也是 \(\rho_0/4\)，故 \(c\) 足够小时仍在复基点的盘内。该盘与 \(|z-\lambda_m|<\rho_0/2\) 的交集是凸集，包含所选点。

\(dh/dz=1/2-1/(2h^2)\) 给出盘内 \(|h(z)|=O(\mathcal R)\)。从基点沿线段走时，只要 \(|h|\ge1\)，导数模至多一，所以初值大或最后一次穿过单位圆都给出该界。由 \(z=2h+\log((1-h)/(1+h))\) 在 \(h=0\) 的展开，有
\[
 |V(z)|\le C\big(1+\operatorname{dist}(z,\mathcal T)^{-2}\big).
\tag{2}
\]
当 \(h\) 不小，势的显式表达式 \(V=-X(4+X)/(16h^6)\) 一致有界。当 \(h\) 小，\(\operatorname{dist}(z,\mathcal T)\le C|h|^3\)，恰给 (2)。

设 \(|t|<R(x)\)。特征锥用实参数 \(a,b\) 表示为空间点 \(z=\lambda(x)+a t\) 与时间 \(bt\)，其中 \(|a|+b\le1,\ b\ge0\)。写 \(s=(1-|a|)|t|\)。对每个 \(\lambda_m\) 都有
\[
 |z-\lambda_m|\ge s+|\lambda(x)-\lambda_m|-|t|.
\tag{3}
\]
略去半径 \(\rho_0/2\) 的两个最近转折点邻域。在剩下的锥内，当 \(s\le s_0\) 时，用 (2) 及 (3) 得到 \(C[1+(s+c_1/\mathcal R)^{-2}]\) 的势界。这里 \(s_0\) 是足够大的固定常数。

当 \(s\ge s_0\)，\(z\) 与基点位于同一个开半平面 \(\pm\Re z>0\)，且 \(|\Re z|\ge s-C/\mathcal R\)。因为 \(R(x)-|\Re\lambda(x)|=O(1/\mathcal R)\)，有
\[
 \operatorname{sgn}(\Re\lambda(x))\,\Re z
 \ge |\Re\lambda(x)|-|a||t|\ge s-C/\mathcal R.
\]
在这个半平面内沿基点到 \(z\) 的线段，\(\Re h>0\)。若 \(h\) 变为纯虚数，\(z=2h+\log((1-h)/(1+h))\) 要求 \(\Re z=0\)，与线段的位置矛盾。右半平面由 \(\Re z\le2\Re h\) 得 \(|V(z)|\le C/s^2\)。左半平面则满足 \(|1-h|/|1+h|\le e^{\Re z}\)，所以 \(|1-h|\le Ce^{-s}\)，从而 \(|V(z)|\le Ce^{-s}\)。于是两个最近转折点邻域之外的势沿全锥满足
\[
 |t|^2\iint_{|a|+b\le1,\ b\ge0}
       |V(\lambda(x)+a t)|\,{\bf1}_{\rm outside}\,da\,db
 \le C\log(2+\mathcal R).
\tag{4}
\]
对每个 \(a\)，\(b\) 区间的长度为 \(1-|a|\)。代换 \(s=(1-|a|)|t|\) 后，待估积分就是上述势界乘 \(s\,ds\) 在两边各加一次。

## 传播的多项式控制

记 \(R_i(t,x)\) 为[上一证明定义的余项](fixed-deletion-bulk.md#标记余项的极阶)，\(U_i=h^{1/2}R_i\)，以及 \(p_1=-1/3,\ p_i=3/2-i\)（\(i\ge2\)）。需要把那里的传播界改为
\[
 |R_i(t,x)|\le C_i\mathcal R^{B_i}\,(R(x)-|t|)^{p_i},
 \qquad |t|<R(x).
\tag{5}
\]
这里 \(B_i\) 为依赖 \(i\) 的常数。

两最近转折点邻域内的初值仍由同一个局部极部控制，常数不依赖基点。它们的积分贡献直接用上一证明的负幂权积分。对于锥内的空间点 \(z=\lambda(x)+a t\) 和任一时间 \(bt\)，由 (3) 有
\[
 |z-\lambda_m|-|bt|\ge\delta_0+(1-|a|-b)|t|,\qquad \delta_0=R(x)-|t|.
\]
所以在 \(|z-\lambda_m|<\rho_0/2\) 时，点 \((bt,z)\) 在局部锥内，且积分 \(|VU_i|\) 至多为 \(C_i\delta_0^{p_i}\)。这是上一证明的权积分，若把右侧的整个锥都用于该上界，仍只损失一个常数。

初值在上述两个邻域外有多项式上界。到所有其他转折点距离至少 \(c_1/\mathcal R\)，所以 \(|h|\ge c_2\mathcal R^{-1/3}\)。若端点 \(z\) 到最近两转折点距离均不小于 \(\rho_0/2\)，则从 \(\lambda(x)\) 到 \(z\) 的线段到这两点距离仍至少 \(\rho_0/4\)。事实上若 \(w=\lambda_m-\lambda(x)\)，\(v_1=z-\lambda(x)\)，则 \(|w|\ge R(x)\ge |v_1|\) 且 \(|w-u v_1|\ge |w-v_1|/2\) 对 \(0\le u\le1\) 成立，由三角不等式和 \(|w-u v_1|\ge(1-u)|v_1|\) 得出。在这条线段上积分 \((\log X)'=1/h\) 得 \(|\log X|=O(\mathcal R^{4/3})\)。初值是 \(X,\sqrt X,\log X\) 的有限有理组合，分母可取 \(1-X\) 的幂，因为 \(1/(1\pm\sqrt X)=(1\mp\sqrt X)/(1-X)\)。故有多项式界。自由传播的初速度还需在线段上做一次积分，增加至多 \(O(\mathcal R)\)；在近端小邻域内依然用 \(|\rho|^{p_i-1}\) 的积分。把这些项与近端势的贡献合并，Duhamel 的源项至多为 \(C_i \mathcal R^{B_i'}\delta_0^{p_i}\)，因为 \(\delta_0\le R(x)\)。

对于其余势项，在特征锥的全域用测度
\(d\mu=|t|^2 {\bf1}_{\rm outside}|V(\lambda(x)+a t)|\,da\,db\)。
每次迭代都只积分在前一时间以前，连续 \(j\) 次积分落在全锥直积的一个时间排序部分。乘积测度在时间标签置换下不变，故 \(j\) 次迭代的范数至多 \(\mu(\text{锥})^j/j!\)。由 (4) 求和只引入 \(\exp(C\log(2+\mathcal R))\) 的因子。这样得到 (5)，乘回 \(h^{-1/2}\) 的基点值也有多项式界。

## 两路基准解的统一系数估计

对每一路 \(W_m\)，最近对为 \(\pm\zeta_m(x)\)，下一临界值与该对的模差至少 \(c_3/\mathcal R\)。同前所述，此差对实基点由虚部差直接算得，且在所用的复参数邻域保持成立。记 \(R_m=|\zeta_m(x)|\)，取外圆半径 \(R_m+c_4/\mathcal R\) 并在两主临界值作径向割线。

临界值附近的逆展开可在统一的绝对尺度上作。对原映射 \(f(Y)=Y-2u\,\sinh(Y/2)\)，\(u^2=x\)，在 \(f(Y_*)=\zeta_m\) 的临界点上，\(u\cosh(Y_*/2)=1\) 且 \(u\sinh(Y_*/2)=\pm h\)。所以
\[
 f(Y_*+q)-f(Y_*)=q-2\sinh(q/2)\mp2h(\cosh(q/2)-1).
\]
除以 \(\mp h q^2/4\) 后，是在统一小 \(q\) 圆内等于 \(1+O(q)\) 且导数有界的解析函数，因为 \(|h|\ge c>0\)。开方再反演，得到统一的 Puiseux 展开。对每支 \(W_m\)，去掉两个主平方根项后，局部余项是常数加 \(O(\mathcal R^B |t\mp\zeta_m|^{1/2})\)。偶性使两个局部常数相同，可减去同一个常数。主幅 \(C_m\) 满足 \(|C_m|\asymp (|h|R_m)^{-1/2}\)，第一路就是[上一证明的系数 \(C\)](fixed-deletion-bulk.md#首项与负根)。

外圆上也有统一的多项式界。设 \(\xi=u\cosh(Y/2)\)。当 \(|\xi-1|\) 小时，沿 \(\xi\) 到 \(1\) 的短线段，用 \(dY/d\xi=\pm2/\sqrt{\xi^2-x}\) 延拓到某个临界点。整个线段 \(|\xi^2-x|\ge c|h|^2\)。由 \(df/dY=1-\xi\)，实际的 \(t=f(Y)\) 到某个临界值距离至多 \(C|\xi-1|^2/|h|\)。因此 \(W_m=1/[2(1-\xi)]\) 在离全部临界值至少 \(c_5/\mathcal R\) 的外圆上是 \(O(\sqrt{\mathcal R})\)，未落在 \(\xi\) 小圆内时直接有常数界。

对余项取 Cauchy 积分，在割线两侧及半径 \(R_m/n\) 的两个小圈上估计局部 \(O(\mathcal R^B |t\mp\zeta_m|^{1/2})\)。当 \(n\ge C\mathcal R^2\) 时，两个小圈都在外圆内。沿割线令 \(y\) 为距离临界值的径向长度，相应的积分界由
\(\int_0^{c_4/\mathcal R} y^{1/2}e^{-ny/(2R_m)}\,dy\)
给出。外圆的贡献有因子 \(\exp(-c_6 n/\mathcal R^2)\)。设 \(c_n=4^{-n}\binom{2n}{n}\)，这给出
\[
 [t^n]W_m=(1+(-1)^n)C_m c_n\zeta_m^{-n}
 +O\!\left(R_m^{-n}\mathcal R^B
                 [n^{-3/2}+\exp(-c_6n/\mathcal R^2)]\right).
\tag{6}
\]
以上外圆和割线可用[中段证明的逆函数延拓](fixed-deletion-bulk.md#首项与负根)得到，极限开口由割线两侧的局部平方根支确定。

## 交错与计数

将 (5) 和 (6) 代入[紧区间的复原公式](fixed-deletion-bulk.md#首项与负根)。现在可在半径 \(R(x)(1-1/N)\) 的 \(t\) 圆上，对 \(v\) 和 \(t\) 分别用半径 \(c'/N\) 和 \(c'R(x)/N\) 的复圆盘取导数。因为 \(\partial_v\lambda=h=O(\mathcal R)\)，取 \(\mathcal R^2=o(N)\) 就保持在前述参数邻域和圆盘内。\(v\) 导数即 \(\Theta_x\)。复原时，标记 \(w\) 的任意固定次数只给有限个导数项，系数对 \(\mathcal R\) 至多多项式增长。于是当 \(\mathcal R\le N^{1/4}\) 时，紧区间公式 (8)、(9) 的归一化相位误差和其一次 \(v\) 导数可统一取为
\[
 O_M(\mathcal R^{B_M}N^{-1/6}),\qquad
 O_M(\mathcal R^{B_M}N^{5/6})
\tag{7}
\]
对一个固定 \(B_M\) 成立。低次微分的主模型项由 (6) 少一个 \(N\) 次幂。其余项由 (5) 取 \(\mathcal R/N\) 的径向距离，最弱的 \(p_1=-1/3\) 给出 \(N^{i-2/3}\)，保留了与首项 \(N^{i-1/2}\) 的间隔。这里多项式因子也吸收了各正振幅中的 \(|h|\)、\(\mathcal R\) 和 \(|\log(-x)+i\pi|\)。

相邻删除数的相位余量 \(\min(\psi,\pi-\psi)\) 至少为 \(c/\mathcal R\)。四删比较中同样有 \(\min(\Delta,\pi-\Delta)\ge c/\mathcal R\)。确实 \(v\to-\infty\) 时，\(\ell-v\) 有界，\(\pi-\Delta=\pi/|v|+O(v^{-2})\)；\(v\to+\infty\) 时，\(\ell\asymp e^{v/2}\) 且 \(\Delta=4\pi/v+O(v^{-3})\)。紧区间的正性由[四删相位表](fixed-deletion-bulk.md#四删充分比较的符号)给出。主相位在 \(v\) 上的导数模至少 \(c N/\mathcal R^2\)，因为 \(\partial_v\theta=-\pi h/|\lambda|^2\) 且 \(\partial_v\psi,\partial_v\Delta\) 有界。

取 \(\epsilon_M>0\) 足够小，例如选 \(B_M\) 后使 \(\epsilon_M(B_M+3)<1/12\)，并取 \(\epsilon_M<1/4\)。由 (7)，相位误差小于交错余量，导数误差小于主相位在各根小区间内的导数。紧区间证明的异号与严格单调于是覆盖整个移动区间 (1)。如要在 (1) 的边界外取邻域，可用上界 \(2k^{\epsilon_M}\)，同一比较仍成立。

最后两个移动端点的 \(\ell\) 分别为 \(\pm\sqrt{k^{2\epsilon_M}-\pi^2}\)。角度长度是 \(\pi-O(k^{-\epsilon_M})\)，所以整数相位的计数留下至多 \(O_M(k^{1-\epsilon_M})\) 个根。由 \(\ell=2\sqrt{1-x}+\log(-x)-2\log(1+\sqrt{1-x})\) 得到 (1) 后所列的两端尺度。此结论只使用等权生成函数。
