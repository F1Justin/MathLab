# 满高 Schubert 板的行差分量随选列数的根序

设 \(n\ge2,\ N=n-1,\ e=\lfloor N/2\rfloor\)。采用[行差公式](full-height-row-difference.md#满高选列与强制首行的互补关系)的 gamma 变量 \(y\)，记 \(E_N\) 为空板，\(F_{N,j}\) 为指定 \(j\) 列的满高贡献。令
\[
       R_m=\binom{N+1}{m+1} E_N-F_{N,m+1},\qquad 0\le m\le N .
\]
这是强制首时刻为正、再选 \(m\) 个正时刻后剥去一次上步权的行差分量。

**定理。** 若 \(e>0\)，记 \(E_N\) 的根为 \(\xi_1<\cdots<\xi_e<0\)，置 \(\xi_0=-\infty\)。每个 \(R_m\) 在第 \(i\) 个区间 \((\xi_{i-1},\xi_i]\) 中有唯一简单根 \(\beta_{m,i}\)，且
\[
       \xi_{i-1}<\beta_{0,i}<\beta_{1,i}<\cdots<
                     \beta_{N-1,i}=\beta_{N,i}=\xi_i .
\tag{1}
\]
于是对任意 \(y<0\) 且 \(E_N(y)\ne0\)，按 \(m=0,\ldots,N\) 排列的 \(R_m(y)/E_N(y)\) 的符号只能从负向正变化，允许过渡处出现零。\(N=1\) 时各分量均为正常数。

## 适用于行差的对角乘子

以下 \(N\ge2\)。取 \(d=N-1\)，用算子 \(T\) 对 \(z^q\) 的系数乘
\[
          t_q=\frac{q!}{N-q}\binom{N-q}{q}\quad (0\le q\le e)
\]
并将更高次项置零。其指数生成函数为
\[
 \sum_q t_q\frac{z^q}{q!}=\frac{\lambda_+^N+\lambda_-^N}{N},
 \qquad \lambda_\pm=\frac{1\pm\sqrt{1+4z}}2.
\]
两边乘 \(N\) 后满足递推 \(U_N=U_{N-1}+zU_{N-2}\)，初值 \(U_1=1,\ U_2=1+2z\)。代入 \(z=-1/(4\cos^2\theta)\)，其中 \(\theta=(2j-1)\pi/(2N),\ 1\le j\le e\)，给出全部负根。

记上述指数生成函数为 \(\phi(z)=\phi(0)\prod_j(1+\mu_j z)\)，其中 \(\mu_j>0\)。对任意非零实根多项式 \(f(t)\)，固定 \(\Im z>0\) 并依次施行 \(1+\mu_j z\partial_t\)。每一步的输入 \(h(t)\) 若所有根都在闭下半平面内，则在 \(\Im t>0\) 时，\(h'(t)/h(t)\) 虚部非正，不可能等于虚部为正的 \(-1/(\mu_j z)\)。故输出仍只有闭下半平面内的根。于是 \(\phi(z\partial_t)f(t)\) 在 \(\Im z,\Im t>0\) 时不为零。从上方令 \(t\to0\)，由 Hurwitz 定理，
\[
      \left.\phi(z\partial_t)f(t)\right|_{t=0}
         =\sum_q t_q z^q [t^q] f(t)=T[f](z)
\]
在上半平面无根或恒为零。它是实系数多项式，故 \(T\) 保持实根性。

写
\[
 {\cal L}_a=-x\partial_x^2+(x-a-1)\partial_x,\quad
 A=L_d^{(1)},\quad B=L_d^{(2)},\quad
 P_m={\cal L}_{-1}^{\underline{m+1}}A,\quad
 K_m=A-\frac{P_m}{(N+1)^{\underline{m+1}}}.
\]
下划线表示下降阶乘，约定 \(\binom{-1}0=1\)。Laguerre 多项式按
\(L_h^{(a)}(x)=\sum_q\binom{h+a}{h-q}(-x)^q/q!\) 归一，因而也定义了 \(a=-1\) 的情形。我们有
\[
             E_N(y)=T[A(-z)](y),\qquad
       \frac{R_m(y)}{\binom{N+1}{m+1}}=T[K_m(-z)](y).
\tag{2}
\]
第一个等式逐项检查即得
\(t_q\binom N{q+1}/q!=\binom N{2q}\mathrm{Cat}_q\)。
由二次求和
\(A=\sum_{h=0}^{N-1}(N-h)L_h^{(-1)}\)，并且
\({\cal L}_{-1}L_h^{(-1)}=hL_h^{(-1)}\)，两式也可直接按系数核对。故 \(P_m/(m+1)!\) 在这个基下的系数为 \((N-h)\binom h{m+1}\)。反射再应用 \(T\)，常数项为零，而对 \(1\le q\le e\)，其 \(y^q\) 系数为
\[
       \frac1q\binom{N-q-1}{q-1}
          \sum_{h=1}^{N-1}(N-h)\binom h{m+1}\binom{h-1}{q-1}.
\]
这恰是[正内部时刻计数](selected-column-gamma-roots.md#factorization-of-the-coefficients)给出的 \([y^q]F_{N,m+1}\)，故 (2) 成立。

## 两组 Laguerre 多项式

由 \((N+1-{\cal L}_{-1})A=2(A-A')=2B\)，
\[
 K_0=\frac{2B}{N+1},\qquad
 K_{m+1}-K_m=\frac{2G_{m+1}}{(N+1)^{\underline{m+2}}},
 \qquad G_{m+1}={\cal L}_{-1}^{\underline{m+1}}B .
\tag{3}
\]
令 \(p=d-1\)，当 \(0\le m\le p\) 时有
\[
   P_m=-xH_{3,m},\qquad G_{m+1}=-xH_{4,m},\qquad
        H_{a,m}={\cal L}_1^{\underline m}L_p^{(a)} .
\tag{4}
\]
这是因为 \({\cal L}_{-1}L_d^{(b)}=-x L_{d-1}^{(b+2)}\) 且
\(({\cal L}_{-1}-1)(xf)=x{\cal L}_1 f\)。当 \(d\le m\le N\) 时 \(P_m=0\)，所以 \(K_d=K_{d+1}=A\)。

对 \(a=3,4\)，\(H_{a,m}\) 都有 \(p\) 个简单正根，在零点取正值。各根随 \(m\) 增加严格向左，止于 \(L_p^{(1)}\) 的对应根。在相同 \(m<p\) 下，\(H_{3,m}\) 的根严格早于 \(H_{4,m}\) 的对应根。

这里给出比较的细节。按[下降阶乘的 Rodrigues 公式](full-height-gamma-interlacing.md#the-two-laguerre-bounds)，令
\[
 f_m=L_{p-m}^{(a+m)},\qquad
 {\cal K}_m f=x^{-1}e^x\partial_x^m(x^{m+1}e^{-x} f),
 \qquad H_{a,m}={\cal K}_m f_m.
\]
若输入在零处为正且只有简单正根 \(r_j\)，每次对 \(x^b e^{-x}f(x)\) 求导，\(b>0\)，新的正根由
\[
                          b/x+\sum_j 1/(x-r_j)=1
\]
确定。在以零、各正根与正无穷为端点的每个区间都有唯一单根，且随每个 \(r_j\) 严格增加。在输入为常数时新根就是 \(b\)。所以 \({\cal K}_m\) 使正根数增加 \(m\)，保持正根的严格逐坐标比较。各步在零点剥去 \(x^{b-1}\) 后仍取正值。\(m=p\) 时得到 \(p! L_p^{(1)}\)。

当 \(m<p\)，由 [Laguerre 微分方程](https://dlmf.nist.gov/18.8)和[导数关系](https://dlmf.nist.gov/18.9)，\(f_{m+1}=-f_m'\) 且
\[
    \partial_x(x^{m+2} e^{-x} f_m')
      =-x^{m+1} e^{-x}\{(p-m)f_m+(a-1)f_m'\}.
\]
故 \(H_{a,m+1}=(p-m){\cal K}_m(f_m+(a-1)f_m'/(p-m))\)。括号内的多项式除以 \(f_m\)，得
\(1+(a-1)\sum_j1/(x-r_j)/(p-m)\)。它在零处取值 \(1-(a-1)/(a+m+1)>0\)，每个极点左侧趋于负无穷且逐隙严格下降，故新根逐个向左移动。把 \(a=3\) 换成 \(4\) 时 \(f_m\) 换成 \(f_m-f_m'\)，比值 \(1-\sum_j1/(x-r_j)\) 则给出逐个向右的移动。再施行 \({\cal K}_m\) 即得所需比较。

## 在增量的零点判号

令 \(u_i,b_i\) 分别为 \(A,B\) 递增排列的正根，令 \(p_{m,i},g_{m+1,i}\) 分别为 \(H_{3,m},H_{4,m}\) 的对应根。对 \(1\le i\le p\)，有
\[
  u_i<b_i<u_{i+1},\qquad
  u_i<p_{m,i}\le g_{m+1,i}\le g_{1,i}< b_{i+1}.
\tag{5}
\]
第一项比较来自 \(B=A-A'\)。第二组的左界来自 \(L_{d-1}^{(1)}\) 与 \(A\) 的交错，因为 \(xA'=dA-(d+1)L_{d-1}^{(1)}\)。其右界来自
\[
            -b_i L_{d-1}^{(4)}(b_i)=({\cal L}_{-1}B)(b_i)=3 B'(b_i).
\]
因此 \(g_{1,i}\) 严格位于 \(b_i,b_{i+1}\) 之间。

固定 \(0\le m\le p\)，写 \(g_i=g_{m+1,i}\)。我们断言 \((-1)^i K_m(g_i)>0\)。

* 若 \(g_i\le u_{i+1}\)，则 \((-1)^i A(g_i)\ge0\)。由 \(p_{m,i}\le g_i\)，且下一根存在时 \(p_{m,i+1}>u_{i+1}\)，故 \((-1)^i(-P_m(g_i))\ge0\)。当 \(m<p\) 时 \(p_{m,i}<g_i\) 使第二项严格。当 \(m=p\) 时 \(g_i\) 是 \(L_{d-1}^{(1)}\) 的根，第一项严格。用 \(K_m\) 的定义合并两项。
* 若 \(g_i>u_{i+1}\)，则 \(b_i<g_i<b_{i+1}\)，故 \((-1)^i K_0(g_i)>0\)。对每个 \(1\le j\le m\)，有 \(g_{j,i}\ge g_i\)，而在 \(i>1\) 时 \(g_{j,i-1}\le g_{1,i-1}<b_i\)。故 \((-1)^iG_j(g_i)\ge0\)，由 (3) 累加即得断言。

由 \(K_m(0)=A(0)>0\)，且其 \(x^d\) 项系数为
\[
        \frac{(-1)^d}{d!}\left(1-
        \frac{d^{\underline{m+1}}}{(N+1)^{\underline{m+1}}}\right),
\]
以零、各 \(g_i\) 和正无穷为端点的 \(d\) 个开区间中各有一个 \(K_m\) 的简单根 \(\alpha_i\)。在第 \(i\) 个区间内 \(G_{m+1}\) 的符号是 \((-1)^i\)，所以 \(K_{m+1}(\alpha_i)\) 也取这个符号。取 \(\alpha_0=0\)，得到每个 \((\alpha_{i-1},\alpha_i)\) 都有 \(K_{m+1}\) 的一个简单根。这也涵盖 \(p=0\)，此时直接用零点及无穷远处的符号。

反射后 \(K_m(-z)\) 的各负根随 \(m\) 严格向右移动，直到 \(m=d\)。用[对角乘子的根序比较](full-height-gamma-interlacing.md#monotonicity-of-the-coefficient-multiplier)将这个次序传到 (2)。具体地，把较早的一组负根乘以充分接近一的 \(\lambda<1\)，仍严格早于后一组。\(T\) 与变量伸缩可交换，输出次数固定为 \(e\)，根均为负。于是伸缩后的弱序蕴含原来的严格序。最后一组输出为 \(E_N\)。由[行差定理的根隙判号](full-height-row-difference.md#节点符号与锐利边界)，\(R_0\) 的第 \(i\) 个根严格大于 \(\xi_{i-1}\)。结合上述严格序得到 (1)。

若 \(\xi_{i-1}<y<\xi_i\)，则 \(R_m(y)/E_N(y)\) 在 \(y<\beta_{m,i}\) 时为正，在 \(y>\beta_{m,i}\) 时为负，因为各多项式的最高次系数为正。\(y>\xi_e\) 时所有比值为正。于是符号只能按所述方向变化。∎
