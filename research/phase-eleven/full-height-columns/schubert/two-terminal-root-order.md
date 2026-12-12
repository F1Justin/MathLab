# 两个连续强制时刻的根序与连续参数

令 \(N\ge2\)，记 \(E_N\) 为空板 gamma 多项式，\(F_{N,j}\) 为指定 \(j\) 个满高列的贡献。对任意实数 \(c>N-1\)，定义
\[
          U_m(c)=\binom{c}{m+1}E_N-F_{N,m+1},\qquad 0\le m\le N-1 .
\]
实二项式用下降阶乘定义。

**定理。** 设 \(e=\lfloor N/2\rfloor\)，按递增次序记 \(E_N\) 的各根为 \(\xi_1,\dots,\xi_e\)，置 \(\xi_0=-\infty\)。每个 \(U_m(c)\) 有 \(e\) 个简单负根，满足
\[
        \xi_{i-1}<\beta_{0,i}(c)<\beta_{1,i}(c)<\cdots<
                       \beta_{N-1,i}(c)=\xi_i .
\]
当 \(m<N-1\) 时，\(\beta_{m,i}(c)\) 随 \(c\) 严格增加。因此固定 \(E_N(y)\ne0\) 的 \(y<0\)，按 \(m\) 看 \(U_m(c)(y)/E_N(y)\) 的符号只能由负向正变化。参数范围 \(c>N-1\) 对整组结论是锐利的，因为在边界 \(U_{N-1}(N-1)=0\)。

\(c=N+1\) 给出[一个强制时刻的行差](row-difference-root-order.md)。\(c=N\) 则恰好强制两个连续内部时刻为正。这一解释及连续两次追加行的公式见文末。

## 连续参数的增量

沿用[对角乘子](row-difference-root-order.md#适用于行差的对角乘子) \(T\) 和记号
\[
 d=N-1,\quad p=d-1,\quad A=L_d^{(1)},\qquad
 {\cal L}_a=-x\partial_x^2+(x-a-1)\partial_x.
\]
记 \(P_m={\cal L}_{-1}^{\underline{m+1}}A\)。同一系数公式给出
\[
      U_m(c)/\binom c{m+1}=T[K_m(-z)],\qquad
      K_m=A-P_m/c^{\underline{m+1}} .
\]
置 \(\theta=2/(c-d)>0,\ B=A-\theta A'\)，有 \((c-{\cal L}_{-1})A=(c-d)B\)，故
\[
   K_0=\frac{c-d}{c}B,\qquad
   K_{m+1}-K_m=\frac{c-d}{c^{\underline{m+2}}}G_{m+1},\qquad
   G_{m+1}={\cal L}_{-1}^{\underline{m+1}}B\quad(0\le m\le p).
\tag{1}
\]
由 \({\cal L}_{-1}A=-xL_p^{(3)}\) 及 \(({\cal L}_{-1}-1)(xf)=x{\cal L}_1 f\)，
\[
 P_m=-x{\cal L}_1^{\underline m}L_p^{(3)},\qquad
 G_{m+1}=-x{\cal L}_1^{\underline m}\bigl(L_p^{(3)}-\theta(L_p^{(3)})'\bigr).
\tag{2}
\]
第二式也可由 \(B=(1-\theta)L_d^{(1)}+\theta L_d^{(2)}\) 得到。

## 任意正斜率下的比较

设 \(r=p-m,\ F=L_r^{(3+m)},\ f=F-\theta F'\)，记
\[
               {\cal K}_m h=x^{-1}e^x\partial_x^m(x^{m+1}e^{-x}h).
\]
由 [Rodrigues 公式及根序](row-difference-root-order.md#两组-laguerre-多项式)，(2) 除以 \(-x\) 后分别为 \({\cal K}_m F,{\cal K}_m f\)。当 \(r>0\)，\(f\) 的各根严格晚于 \(F\) 的对应根，因为 \(f/F=1-\theta F'/F\) 在每个根隙严格递增，并在最后一段由负无穷增至一。此顺序经 \({\cal K}_m\) 保持。\(r=0\) 时两式相同，均为 \(p!L_p^{(1)}\)。

接下来证明 \(G_{m+1}/(-x)\) 的各根随 \(m\) 增加严格向左移动。设 \(r>0\)。下一步的输入是 \(-f'\)，故
\[
       G_{m+2}/(-x)={\cal K}_m g,\qquad
       g=-x f''+(x-m-2)f'=r f+3f'+(\theta-1)F'.
\tag{3}
\]
最后一步用 \(xF''+(m+4-x)F'+rF=0\) 及其导数。在 \(f\) 的每个根 \(u\) 处，\(F'/f'>0\)，因为 \(F(u)=\theta F'(u)\)，且 \(F(u)\) 与 \(f'(u)\) 同号。另有
\[
             \frac{f'(u)}{F'(u)}
                     =1-\theta+\frac{\theta(m+4+\theta r)}{u}.
\]
故
\[
                \frac{g(u)}{f'(u)}
                       =3+(\theta-1)\frac{F'(u)}{f'(u)}>0 .
\]
对 \(\theta\ge1\) 直接成立，对 \(0<\theta<1\) 用 \(f'(u)/F'(u)>1-\theta\)。于是 \(g/f\) 的极点留数严格正，多项式部分为常数 \(r\)。它在零处取正值，因为 \(g(0)=-(m+2)f'(0)>0\)。故在零与首根之间和每个根隙都有一个简单根，逐个早于 \(f\) 的根。施行 \({\cal K}_m\) 得到断言。

## 增量根处的符号

记 \(u_i,b_i\) 分别为 \(A,B\) 的递增正根，\(p_{m,i},g_{m+1,i}\) 分别为 (2) 的递增非零根。刚才的比较给出
\[
 u_i<b_i<u_{i+1},\qquad
 u_i<p_{m,i}\le g_{m+1,i}\le g_{1,i}< b_{i+1}
                    \qquad(1\le i\le p).
\tag{4}
\]
左侧下界用到 \(L_p^{(1)}\) 与 \(A\) 的交错。为看出最右界，在 \(B\) 的根 \(b_i\) 处有
\[
       ({\cal L}_{-1} B)(b_i)=3B'(b_i)+(\theta-1)A'(b_i).
\]
与 (3) 处相同，\(B'(b_i)/A'(b_i)>0\) 且
\(B'(b_i)/A'(b_i)=1-\theta+\theta(2+\theta d)/b_i\)，所以右侧与 \(B'(b_i)\) 同号。这样 \(g_{1,i}\) 严格介于 \(b_i,b_{i+1}\) 之间。

固定 \(0\le m\le p\)，取 \(x=g_{m+1,i}\)。若 \(x\le u_{i+1}\)，则 \((-1)^i A(x)\ge0\)，且 \((-1)^i(-P_m(x))\ge0\)，因为 \(p_{m,i}\le x\) 而下一根存在时严格大于 \(u_{i+1}\)。\(m<p\) 时后者严格，\(m=p\) 时 \(x\) 为 \(L_p^{(1)}\) 的根，前者严格。若 \(x>u_{i+1}\)，则 \(b_i<x<b_{i+1}\)，且对 \(1\le j\le m\) 有 \(g_{j,i}\ge x\)，在 \(i>1\) 时还有 \(g_{j,i-1}<b_i\)。因此 \((-1)^iK_0(x)>0\)，\((-1)^iG_j(x)\ge0\)。由 (1) 求和。两种情形都得到 \((-1)^iK_m(x)>0\)。

\(K_m(0)=A(0)>0\)，最高次项系数符号为 \((-1)^d\)，因 \(c>d\)。故 \(K_m\) 在零、各 \(g_{m+1,i}\) 和正无穷划出的 \(d\) 个开区间各有一个简单根。在其第 \(i\) 个根处，(1) 使 \(K_{m+1}\) 取符号 \((-1)^i\)，所以 \(K_{m+1}\) 的各根严格向左移动。反射后经 \(T\) 保留严格的向右次序，详见[伸缩比较](row-difference-root-order.md#在增量的零点判号)。终点 \(K_d=A\)。

最后，\(F_{N,m+1}/E_N\) 在每个根隙严格递增，源于[选列根序的留数公式](full-height-root-monotonicity.md#motion-of-the-whole-polynomial)。对 \(m<d\)，\(U_m(c)\) 的最高次系数为正，因 \(F_{N,m+1}\le_{\rm coeff}\binom d{m+1}E_N\)。所以 \(F_{N,m+1}/E_N=\binom c{m+1}\) 在每个 \((\xi_{i-1},\xi_i)\) 中都有唯一解，且随 \(c\) 严格向右移动。结合前面的比较即得定理。∎

## 两次追加行的精确分解

写 \(R_m=\binom{N+1}{m+1}E_N-F_{N,m+1}\)，\(U_m=U_m(N)\)，并令 \(U_{-1}=U_N=0\)。对长度 \(N+2\) 的 Motzkin 路径，强制最后内部时刻为正，再从其余时刻选择 \(m\) 个正时刻。若倒数第二个内部时刻为零，末两步是一上一下，删去后贡献为 \(F_{N,m}\)。若也为正，则按它是否入选分成两类。剥去一次上步权，有
\[
                     R_m=F_{N,m}+U_m+U_{m-1}.
\tag{5}
\]
这说明 \(U_m\) 正是强制最后两个内部时刻均正，再从早先的时刻选择 \(m\) 个正时刻的剥离贡献，因为上述定义由 Pascal 恒等式满足同一递推和初值。

从秩 \(N\) 的 \(W\) 个满高列出发，第一次追加行时延长 \(e_1\) 列，第二次在这些列中延长 \(e_2\) 列。设 \(S=W-e_1,\ T_0=W-e_2\)，
\[
 a_l=\binom Wl,\quad b_l=a_l-\binom Sl,\quad c_l=a_l-\binom{T_0}l,\quad
 d_l=c_l-e_2\binom S{l-1}\quad(l\ge1),\qquad a_0=1 .
\]
\(b_l,c_l\) 分别是允许使用第一、第二新行的 \(l\) 元列集数。两行同时使用时，\(d_l\) 还扣去仅有一列可达第一新行且它也可达第二新行的集合。记三秩 gamma 多项式为 \(L_N,L_{N+1},L_{N+2}\)。按最后两个内部时刻的选取情况，
\[
 \begin{split}
 \frac{L_{N+2}-L_{N+1}}y
   &=\sum_{m=0}^{N}\big\{(a_m+c_{m+1})F_{N,m}
            +(a_m+b_{m+1}+c_{m+1}+d_{m+2})U_m\big\}\\
   &=\sum_{m=0}^{N}(a_m+c_{m+1})R_m
                      -(e_2+1)\sum_{l=1}^N\binom Sl U_{l-1}.
 \end{split}
\tag{6}
\]
第二行用 (5) 及 \(a_{m+1}+c_{m+2}-b_{m+1}-d_{m+2}=(e_2+1)\binom S{m+1}\)。当 \(S=0\)，扣除项消失，回到[满高旧板的任意延长](all-ranks-arbitrary-row.md)。一般 \(S>0\) 时，(6) 给出第二行差的精确修正，在中间行根处的判号已由[全秩两行定理](two-row-all-ranks.md)完成。
