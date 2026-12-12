# 纯虚标记下的交错与时间增长上界

沿用[波动方程](fixed-deletion-wave-reduction.md)的 \(Q_n(w,x)=[t^n]\mathcal Q(t,x,w)\)。令 \(q=1/(1-x)\)，\(\mathcal D=q(q-1)\partial_q\)，定义
\[
 a_{-1}=0,\quad a_0=q,\qquad
 a_n(q,z)=q\mathcal D(a_{n-1}+z\mathcal D a_{n-2})\quad(n\ge1).
\]
由波动方程及初值，
\[
             Q_n(w,x)=\frac{w^n}{n!}a_n(q,1/w^2).
\tag{1}
\]
因此固定时间 \(n\) 时，\(a_n\) 同时汇集了原阵列的 \(k=n-m,\ i=n-2m,\ 0\le m\le n/2\) 项。

**定理。** 对每个实 \(\xi\ge0\)，\(a_n(q,-\xi)\) 的零点全部实且非负。更精确地，
\[
         \frac{a_n(q,-\xi)}{\mathcal D a_{n-1}(q,-\xi)}
\tag{2}
\]
将上半平面送入上半平面，约去公因子后给出交错。定义
\[
 U_\xi(p)=\int_0^p\frac{2r\,dr}{(1+r)(1+\sqrt{1+4\xi r})},
 \qquad -\pi<\arg p<\pi
\tag{3}
\]
并在负实轴下侧取边界值。若 \(p_n\to p< -1\) 为实数、\(\xi_n\to\xi\ge0\) 为非负实数，则
\[
 \limsup_{n\to\infty}
       \left|\frac{a_n(-1/p_n,-\xi_n)}{n!}\right|^{1/n}
                         \le |U_\xi(p-\mathrm i0)|^{-1}.
\tag{4}
\]
在割平面内部得到等式极限。特别地，若 \(x=-s<0,\ h=1+s,\ w=\mathrm i y,\ y>0\)，则
\[
             \limsup_{n\to\infty}|Q_n(w,x)|^{1/n}
             \le\frac{y}{|U_{1/y^2}(-h-\mathrm i0)|}.
\tag{5}
\]
上界允许 \(s,y\) 随 \(n\) 趋于给定的正数。

## 交错

记 \(c_n(X)=-a_n(-X,-\xi)\)，\(D=X(1+X)\partial_X\)。递推为
\[
             c_n=XD(c_{n-1}+\xi D c_{n-2}),\qquad c_0=X .
\]
故 \(c_n\) 系数非负，次数 \(2n+1\)，首项系数为 \((2n-1)!!\)。

在 \(q\) 坐标证明 (2)。省略参数 \(-\xi\)。初始 \(a_1/\mathcal D a_0=q\)。设 \(G=a_{n-1}\) 的根全实非负，且 \(G/H\) 将上半平面送入上半平面，其中 \(H=\mathcal D a_{n-2}\)。因 \(\deg H=\deg G-1\)，
\[
                    \frac H G=\sum_r\frac{b_r}{q-r},\qquad b_r\ge0 .
\]
确实实极点若有高阶，在其上方虚部会变号，而简单极点的留数符号由上半平面的虚部非正决定。\(H'/G'\) 也有同形展开，所有极点非负。为看出这一点，\(G\) 的重根 \(r\) 若重数为 \(d\)，在导数比中的留数为 \((1-1/d)b_r\)。其余 \(G'\) 的根 \(\rho\) 均简单，介于 \(G\) 的相邻不同根之间，且 \(G''(\rho)/G(\rho)<0\)，由对数导数求导即得。在 \(\rho\) 的留数为
\[
               (H/G)'(\rho)\,G(\rho)/G''(\rho)\ge0 .
\]
于是
\[
 \frac{a_n}{\mathcal D a_{n-1}}
              =q-\xi q\,\frac{H'}{G'}
\]
的极点留数均非正，多项式部分斜率一。这证明 (2)。分母的根全实，所以分子也只有实根。\(c_n(X)>0\) 对 \(X>0\) 成立，排除了负根，归纳完成。

## 对数级数逐阶收敛

令 \(p=1/X\)，定义 \(C_n\) 及 \(E_n\) 为
\[
 c_n(X)=(2n-1)!!X^{2n+1} C_n(p),\qquad
 \delta=p\partial_p,\qquad
 E_n=(1+p)\left(1-\frac{\delta}{2n-1}\right).
\]
于是 \(C_0=1,\ C_1=1+p\)，且
\[
 C_n=E_n C_{n-1}
    +\xi p(1+p)\left(1-\frac{1+\delta}{2n-1}\right)E_{n-1}C_{n-2}.
\tag{6}
\]
所有 \(C_n(0)=1\)。记 \(L_n=\log C_n\)，\(X_n=C_n/C_{n-1}\)，\(Y_n=E_n C_{n-1}/C_{n-1}= (1+p)(1-\delta L_{n-1}/(2n-1))\)。除 (6) 以 \(C_{n-1}\)，有
\[
 X_n=Y_n+\xi p(1+p)\frac{Y_{n-1}}{X_{n-1}}
 \left(1-\frac{1+\delta L_{n-2}+\delta\log Y_{n-1}}{2n-1}\right).
\tag{7}
\]
在 \(\xi\) 的任意实紧区间 \([0,M]\)，\(\log X_n\) 的每个固定次数的系数都一致收敛。逐阶证明，写 \(d_{n,j}=[p^j]\log X_n\)。取对数后，由 (7)，
\[
       d_{n,j}=-\frac{j}{2n-1}\sum_{\ell<n}d_{\ell,j}+f_{n,j}.
\tag{8}
\]
除显式首项外只用到了更低次数的系数及其平均。因此由归纳假定，\(f_{n,j}\) 一致趋于连续函数 \(f_j\)。写 \(A_n=n^{-1}\sum_{\ell\le n}d_{\ell,j}\)，则
\[
 A_n=A_{n-1}+
      \frac{f_{n,j}-(1+j(n-1)/(2n-1))A_{n-1}}{n}.
\]
从任意充分大的起点起，减去 \(f_j/(1+j/2)\) 后，一致误差满足
\(e_n\le(1-1/n)e_{n-1}+o(1/n)\)，故 \(e_n\to0\)。代回 (8) 得到 \(d_{n,j}\) 的同一极限。常数项恒为零，归纳成立。

于是 \(L_n/n\) 与 \(\log X_n\) 逐系数同趋于 \(l=l(p)\)。令 \(Y=(1+p)(1-\delta l/2)\)，由 (7)
\[
                   e^l=Y(1+\xi pY e^{-l}).
\]
置 \(U=p^2 e^{-l}/2\)，上式成为
\[
                 (1+p)U'(1+\xi(1+p)U')=p .
\]
选择 \(U'=p+O(p^2)\) 得到 (3)。这还证明 \(l\) 在原点有正收敛半径。

## 由矩到边界

第一节给出 \(C_n(p)=\prod_{j=1}^{2n+1}(1+t_{n,j}p)\)，其中 \(t_{n,j}\ge0\)，允许零值。即使第 \(n\) 行使用不同的 \(\xi_n\to\xi\)，测度
\[
                   \mu_n=\frac1n\sum_j\delta_{t_{n,j}}
\]
的总质量趋于二，对 \(d\ge1\) 的矩趋于 \((-1)^{d-1}d[p^d]l\)。一阶矩有界给出紧性，每一高阶矩有界保证低阶矩在弱极限下保持。由 \(l\) 的收敛半径，极限矩至多指数增长。因此极限测度支集有界，且由多项式逼近知各弱极限一致，记作 \(\mu\)。

在割平面内局部一致有
\[
                \frac1n L_n(p)\longrightarrow
                   L(p)=\int\log(1+tp)\,d\mu(t).
\]
这里对数取原点值为零的支。大 \(t\) 处由一阶矩截尾，有限部分由弱收敛得到。原点附近 \(L=l\)，所以由恒等定理 \(p^2 e^{-L(p)}/2=U_\xi(p)\) 在全割平面成立。又 \(((2n-1)!!/n!)^{1/n}\to 2\)，这证明了内部极限。

若 \(p_n\to p<-1\)，任取 \(\varepsilon>0\)，有
\[
 \frac1n\log|C_n(p_n)|\le\int\log|1+t(p_n-\mathrm i\varepsilon)|\,d\mu_n(t)
              \longrightarrow\Re L(p-\mathrm i\varepsilon).
\]
代入 \(c_n\) 的归一化，再令 \(\varepsilon\downarrow0\)，得到 (4)。式 (3) 的边界值在 \(p<-1\) 存在，因路径可在 \(-1\) 下侧固定绕开，可能的平方根端点可积。结合 (1) 即得 (5)。∎
