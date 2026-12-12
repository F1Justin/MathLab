# 保留四个带横线字母的全参数实根性

**定理。** 对每个 \(k\ge4\)，等权 Jacobi–Stirling 下降多项式 \(A_{k,k-4}\) 有 \(k+3\) 个简单负根。

使用[三阶证明](diagonal-third-retained.md)的时间、两族递推及记号。这里将四次式与它的一阶导数（三次式）同时推进。对后者保留一个定量的根间距，这使四次式在三个临界点处的符号可以逐个核验。

## 归纳的三个条件

记
\[
 G(t)=\sum_{m\ge0}g_{n,m}t^m,\quad
 F(t)=\sum_{m\ge0}f_{n,m}t^m,\quad
 J_a=(1-q)(a+\delta),\quad\delta=q\partial_q.
\]
下标 \(+,-\) 表示前进或退回一个时间。仍用
\[
 \begin{gathered}
 (A,B,C,E)=(g_{n,0},g_{n,1},g_{n,2},g_{n,3}),\quad
 Y=B/A,\quad Z=C/A,\quad W=E/A,\\
 R=Y^2-2Z,\quad S=Y^3-3YZ+3W,\qquad
 \widehat R=R+1,\quad \widehat S=S+6,\\
 L=n+1+\delta A/A,\quad U=Y-\delta Y,\quad M=A_-/A.
 \end{gathered}
\]
标记 \(t\) 的运算均按模 \(t^5\) 进行。定义
\[
        T=1-\tfrac12t^2+2t^3-\tfrac{57}8t^4,\qquad
        \widehat G=TG,\qquad
        {\cal J}_j(H;u)=H(\partial_u)u^j .
\]
于是 \(\partial_u{\cal J}_4=4{\cal J}_3\)。对 \(n\ge160\)，归纳以下三条，均要求在所有满足 \(A(q)\ne0\) 的实点成立。
\[
 \begin{split}
 &\widehat R\ge100,\\
 &|\widehat S|<(\widehat R-32)^{3/2},\\
 &{\cal J}_4(\widehat G;u)\text{ 在 }u\text{ 上全实根}.
 \end{split}                                                       \tag{1}
\]
第二条等价于三次式
\[
 p(q,u)=e^{16\partial_u^2}{\cal J}_3(\widehat G;u)/A
       =(u+Y)^3-3(\widehat R-32)(u+Y)+2\widehat S                    \tag{2}
\]
有三个不同实根。指数算子在多项式上取有限的 Taylor 和。

## 两端与根的速度

取 \(a=n/3,\ b=7n/8\)。用下标 \(0,\infty\) 表示在零点和无穷远处的值。由[三阶证明的两端递推](diagonal-third-retained.md#三阶矩与修正三次式)，
\[
 \begin{array}{ll}
 Y_0=(n+1)/2, &R_0=(13n+1)/12,\\
 Y_\infty=(2n+1)/3,&
 Z_\infty=4(n-1)n(n-2)/(9(2n-1)),\quad R_\infty<14n/9.
 \end{array}
\]
最后一行将端点参数 \(2n+1\) 代入递推即得。三次式 \(v^3-3hv+2s\) 全实根时，各根绝对值至多 \(2\sqrt h\)。因此 (2) 的根在零点均小于 \(-a\)，在无穷远处均落在 \((-b,-a)\)。这里用到
\[
 Y_0-2\sqrt{R_0-31}>a,\qquad
     a<Y_\infty-2\sqrt{R_\infty-31}
       \le Y_\infty+2\sqrt{R_\infty-31}<b .
\]

四次式 \({\cal J}_4(\widehat G;u)/A\) 在两端各系数也都严格正。前三个非首项系数已由[三阶证明](diagonal-third-retained.md#三阶矩与修正三次式)给出。对常数项，在任一端点、时间 \(j\ge19\)，该证明的 \((f_{j,2}/g_{j,0})_{\rm end}\ge j^2/24\) 给出
\[
 W(j+1)\ge (1-3/(j+1))W(j)+j^2/30 .
\]
由 \((j-18)^3-(1-3/(j+1))(j-19)^3\le6j^2\) 得
\(W(j)\ge(j-19)^3/180\)。故在两端
\[
 \frac{g_{n,4}}A\ge(1-3/n)(1-3/(n-1))W(n-2)
       \ge(1-3/n)(1-3/(n-1))\frac{(n-21)^3}{180}
       > n^2/4+8.
\]
只需保留 \(g_{n,4}\) 中来自 \(f_{n-1,3}\) 的项。结合 \(Z\le n^2/2,\ Y>0\)，得 \([t^4]\widehat G/A>0\)。

以下速度估计同时适用于 (2) 及未施加指数算子的
\(p_0={\cal J}_3(\widehat G;u)/A\)。后者的根也全实且简单，两端的界由
\(Y_0-2\sqrt{R_0+1}>a\) 与
\(a<Y_\infty-2\sqrt{R_\infty+1}\le Y_\infty+2\sqrt{R_\infty+1}<b\)
得到。为统一叙述，暂以 \(p\) 代表其中任一三次式，设其三个根为 \(\lambda_j\)。在避开 \(A\) 的根和 \(0\) 的一般实点，有
\[
 \boxed{\quad
    \beta_j=\delta\lambda_j-\lambda_j
       \ \ge\ a+\frac{(\lambda_j+a)^2}{b-a},
       \qquad \sum_j\beta_j=3U.
 \quad}                                                            \tag{3}
\]
下面给出速度界所需的穿越细节。对 \(t_j=(\lambda_j+a)/q\)，从[三阶的第一次穿越计数](diagonal-third-retained.md#两次按实根穿越计数)可知每条连续分支都不下降。的确，平移后的三次式在零点有三个负根，内极点的发散根方向不变。每个一般水平的正向穿越数减反向穿越数为 \(d+3\)，\(d=n-1\)。关于 \(q\) 的方程次数至多 \(d+3\)，所以没有反向穿越。若导数在一点为负，相邻的一般水平必有反向穿越，矛盾。特别地 \(\beta_j\ge a\)。

对第二次计数，考虑
\[
                   z_j=\frac1{t_j}+\gamma q,\qquad
                    0<\gamma<1/(b-a).
\]
在 \(q\to-\infty\) 时三支均趋于正无穷，在 \(q\to+\infty\) 时均趋于负无穷。可先将平移常数 \(a\) 作任意小的向下扰动，以避开 \(p(q,-a)=0\) 在 \(A/(1-q)\) 的内根处及 \(q=1\) 处的有限个例外值。这里该方程理解为乘以 \(A/(1-q)\) 后的多项式方程。在内根处 \(B/(1-q)\ne0\)，故关于平移量的二次项不消失，在 \(1\) 处则三次项不消失。为保证无穷远的严格界，先固定 \(\gamma\) 再取足够小的扰动。方程 \(p(q,-a)=0\) 有 \(d\) 个实根，按第一次计数取水平零的极限即可，次数为 \(d\)。这些根全简单。否则由[穿越中的重数论证](diagonal-third-retained.md#两次按实根穿越计数)，在相应 \(q\) 处 \(u=-a\) 也为重根，与三次式的根简单矛盾。因此 \(z_j\) 合计有 \(d\) 次从负无穷跳至正无穷的极点穿越。原来 \(A/(1-q)\) 的根处发散的 \(t_j\) 取倒数后延拓为零，其余两根从两侧趋向同一多重集。在零点三支均趋于零。

每个一般水平现在需要 \(d+3\) 次净下降穿越，而代入 \(u=q/(z-\gamma q)-a\) 并清分母后，关于 \(q\) 的次数仍至多 \(d+3\)。故 \(z_j'\le0\)。令扰动趋于零，再令 \(\gamma\uparrow1/(b-a)\)，由
\(z_j'=\gamma-(\beta_j-a)/(\lambda_j+a)^2\) 得 (3)。遇到 \(\lambda_j+a=0\) 直接用第一步的界。求和公式由 \(\sum\lambda_j=-3Y\) 得到。

## 纯求导和三次式的间距

定义 \(\mathcal D H=\sum_m J_{n+1-m}([t^m]H)t^m\)。由[两次穿越计数](diagonal-third-retained.md#两次按实根穿越计数)，四次式
\[
                 Q(u)={\cal J}_4(\mathcal D\widehat G;u)/A_+
\]
全实根。原计数把三支换为四支，将 \(n-2+\delta\) 换成 \(n-3+\delta\) 即可。内极点处根和为 \(-4Y/q\)，两端系数正性已证。设
\[
 y=Y-U/L,\qquad
 p^*(u)=Q'(u)/4=(u+y)^3-3r(u+y)+2s .
\]
其中 \(r,s\) 正是[三阶证明的式 (7)](diagonal-third-retained.md#修正量在递推中的抵消)。

下面强化 \(r,s\) 的估计。取 \(\epsilon=3/2\)，令
\[
 w=e^{-\epsilon\partial_u^2/2}p .
\]
若 \(h=\widehat R-32\)，则 \(w\) 在 \(v=u+Y\) 下为
\(v^3-3(h+\epsilon)v+2\widehat S\)，根全简单。对 \(w\) 的根，记 \(H=h+\epsilon\)，有
\[
 (v^2-H)^2(4H-v^2)=4(H^3-\widehat S^2)
      \ge4\epsilon H^2.
\]
由 \(v^2(4H-v^2)\le4H^2\) 得
\[
                  |w''/w'|\le2/\sqrt\epsilon .                     \tag{4}
\]
对任何首一的三次式 \(P\)，纯求导在归一化后的作用为
\[
 {\cal L}P=P+L^{-1}(\delta+u\partial_u-3)P .
\]
对于 (2)，有
\[
 (\delta+u\partial_u-3)p=-\sum_{j=1}^3\beta_j\,p/(u-\lambda_j).
\]
用 \([u\partial_u,\partial_u^2]=-2\partial_u^2\) 得
\[
 e^{(32-\epsilon)\partial_u^2/2}p^*
   =w-\frac1L\left(\sum_j\beta_j
             e^{-\epsilon\partial_u^2/2}\frac p{u-\lambda_j}
                                      -32w''\right).               \tag{5}
\]
对每个 \(j\)，\(p/(u-\lambda_j)\) 与 \(p\) 弱交错，施加 \(e^{-\epsilon\partial_u^2/2}\) 后，相应的比值在 \(w\) 的根处仍有非负留数。可以从
\((1-\epsilon\partial_u^2/(2N))^N\) 逐次分成两个实一阶因子来验证。若 \(\deg Q<\deg P\)，\(Q/P\) 的留数非负且 \(P\) 只有简单实根，则在 \(P+cP'\) 的根处，\((Q+cQ')/(P+cP')\) 的留数为 \((Q/P)'/(P'/P)'\ge0\)。新分母仍有简单实根，取极限即得所需结论。各比值求和为 \(w'/w\)，故 (5) 括号中多项式除以 \(w\) 的所有留数至少为
\[
                  a-64/\sqrt\epsilon>0\qquad(n\ge160).
\]
因此 (5) 全实根，从而
\[
                          |s|\le(r-61/2)^{3/2}.                    \tag{6}
\]

这里还要用到未加热的 \(p_0\) 的最小根间距
\[
                             m_0\ge\sqrt{96}.                      \tag{7}
\]
在 \(v=u+Y\) 中，把距离最近的两根写为 \(t\pm h\)，第三根为 \(-2t\)，则 \(0<h\le|t|\)。于是
\(\widehat R=t^2+h^2/3,\ \widehat S=t(t^2-h^2)\)。
由 \((1-x)^{2/3}\ge1-x\) 对 \(0\le x\le1\) 成立，
\[
          32\le\widehat R-|\widehat S|^{2/3}\le4h^2/3 .
\]
这证明了 (7)。

对 \(r\) 的下界，逐项使用[三阶的平方分解](diagonal-third-retained.md#两个统一估计)，将 \(\widehat R-8\) 换成 \(\widehat R-100\)。以 \(\rho\) 表示 \(A\) 的内根，写
\[
 \begin{gathered}
 v_\rho=q/(q-\rho),\qquad
 Y=Y_0+\sum_\rho b_\rho v_\rho,\quad U=Y_0+V,\quad
 V=\sum_\rho b_\rho v_\rho^2,\\
 D=Y_0^2-(\widehat R_0-100)=2Z_0+99\ge n^2/5,\qquad
 d_0=Y_0-\sqrt{\widehat R_0-100}\ge n/4 .
 \end{gathered}
\]
得到
\[
 \begin{aligned}
 r&\ge100-200/L+(D+2d_0V)/L^2\\
  &\ge100-\frac{40000}{3D}+\frac{D+2d_0 V}{4L^2}
   \ge97+\frac{D+2d_0 V}{4L^2}.
 \end{aligned}                                                     \tag{8}
\]
同一部分分式估计给出
\[
 \left|\frac ML\right|^2\le
      4r\left(\frac5{n^4}+\frac{4(n+1)}{n^3}\right)
      \le r/36.
\]
由三阶的抵消公式 \(\widehat R_+=r+3,\ \widehat S_+=s+10+3M/L\)，恢复 (1) 的前两条。第二条具体使用
\[
 (r-29)^{3/2}-(r-61/2)^{3/2}
    \ge(9/4)\sqrt{r-61/2}>10+\sqrt r/2
                   \qquad(r\ge97).
\]

## 四次式的余项

令 \(A_{--}=g_{n-2,0},\ B_-=g_{n-1,1}\)，并记
\[
 \Gamma(u)=M(u+Y_--14+6q+M_-)
          =\frac{(u-14+6q)A_-+B_-+A_{--}}A .
\]
置 \(P(t)=1+t-t^2+2t^3-5t^4\)。则有
\[
 \frac{\widehat G_+}{A_+}=
  P(t)\frac{\mathcal D\widehat G}{A_+}
  +\frac{M}{L}\bigl(t^3+(Y_--13+6q+M_-)t^4\bigr).                 \tag{9}
\]
为核对余项，先列出低阶的精确关系
\[
 \begin{aligned}
 f_{n,1}&=B-A,\\
 f_{n,2}&=C-B+2A-(1-q)A_-,\\
 f_{n,3}&=E-C+2B-5A-(1-q)(B_--6A_-+A_{--}).
 \end{aligned}
\]
由 \(g_{n,j}-f_{n,j}=J_{n+1-j}f_{n-1,j-1}\) 逐项代入，使用
\(J_a((1-q)h)=(1-q)(J_{a+1}h-h)\) 可得这些式子。
在 \(\mathcal DG/A_+\) 中以 \(y,z,w,x\) 依次记 \(t,\ldots,t^4\) 的系数，则 \(G_+/A_+\) 的前三个非常数项由[三阶式 (8)](diagonal-third-retained.md#修正量在递推中的抵消)给出，第四个为
\[
 x+w-z+2y-5+
       \bigl(Z-5Y+22+B_-/A-(13-6q)M+A_{--}/A\bigr)/L.
\]
而 \(\mathcal D\widehat G/A_+\) 的第四个为
\[
 x-z/2+2y-57/8+(Z-6Y+57/2)/L .
\]
两边乘入 \(T,P\) 就给出 (9)。

在 \(p^*(u)=0\) 处需要的余项界是
\[
                      \left|\frac{\Gamma(u)}{L p^{*'}(u)}\right|
                           <\frac7{80}.                            \tag{10}
\]
仍在所有分母非零的一般实点计算。下面的 \(\lambda_i,\beta_i\) 专指未加热的 \(p_0\)。因
\[
   p^*=p_0-\frac1L\sum_i\beta_i\frac{p_0}{u-\lambda_i},
\]
每个根 \(u\) 异于 \(\lambda_i\)，在该根处令 \(d_i=|u-\lambda_i|\)，则
\[
 {\cal B}=|L p^{*'}(u)|=|p_0(u)|\sum_i\frac{\beta_i}{d_i^2},\qquad
 {\cal B}^2\ge3\sum_{i<j}\beta_i\beta_j d_k^2,
       \quad\{i,j,k\}=\{1,2,3\}.                                   \tag{11}
\]
最后一步对三个正数用 \((x_1+x_2+x_3)^2\ge3\sum_{i<j}x_i x_j\)。

先证明对每个 \(j\) 均有
\[
                  \frac{|\Gamma(u)|}{\sqrt U}
                     \le\frac65\sqrt{\beta_j}
                              +\frac{3}{2\sqrt n}\,d_j.              \tag{12}
\]
由[三阶部分分式](diagonal-third-retained.md#两个统一估计)，
\[
 M=1/n-\sum e_\rho v_\rho,\qquad
 \sum\frac{e_\rho}{1-\rho}=1+1/n,\qquad
       \frac{e_\rho}{b_\rho}=\frac1{(1-\rho)U_-(\rho)} .
\]
在求部分分式时把 \(u\) 视为常数。\(\Gamma\) 在无穷远处有界，在 \(1\) 处奇点可消，其 \(v_\rho\) 项的系数为
\(-e_\rho(u+Y_-(\rho)-14+6\rho+M_-(\rho))\)。
故
\[
 \frac{\Gamma(u)^2}U\le
 \frac{(u+n/2-14+1/(n-1))^2}{n^2Y_0}
  +\sum_\rho\frac{e_\rho}{1-\rho}\,
    \frac{(u+Y_-(\rho)-14+6\rho+M_-(\rho))^2}{U_-(\rho)} .           \tag{13}
\]
在时间 \(n-1\)，将 \(Y_-\) 与 \(M_-\) 的部分分式相加。相应极点记为 \(\sigma\)，系数为 \(b^-_\sigma-e^-_\sigma\)。有
\[
 \sum_\sigma\frac{(b^-_\sigma-e^-_\sigma)^2}{b^-_\sigma}
 \le\frac{n-2}{6}-\frac2{n-1}+\frac{2n}{(n-1)^2}\le n/6 ,
\]
这里用了 \(Y_{-,\infty}-Y_{-,0}=(n-2)/6\) 和上一时间的留数估计。再次用 Cauchy–Schwarz，(13) 中每个带 \(U_-(\rho)\) 的分式至多为
\[
         \frac2n(u+n/2-14+6\rho+1/(n-1))^2+n/6.
\]
对 \(0\le\rho\le1\) 由 (3) 得
\[
 |u+n/2-14+6\rho+1/(n-1)|
   \le d_j+\sqrt{(13n/24)(\beta_j-a)}+n/6 .
\]
将其代入 (13)，令 \(x=\sqrt{\beta_j-a},\ z=\sqrt a\)，得
\[
 \frac{|\Gamma(u)|}{\sqrt U}
 \le\sqrt{1+1/n+1/n^2}
      \left\{\sqrt{2/n}\,d_j+
       \sqrt{\left(\sqrt{13/12}\,x+z/\sqrt6\right)^2+z^2/2}\right\}.
\]
根号内的二次型至多为 \((7/5)(x^2+z^2)\)，减法所得二阶矩阵的两个顺序主子式为正。因 \(n\ge160\)，这给出 (12)。

设 \(i,j,k\) 互异。把 (12) 对 \(j,k\) 的两个界分别乘 \(d_k,d_j\)，取欧氏范数。使用
\(d_j^2+d_k^2\ge m_0^2/2,\ \beta_j,\beta_k\ge a\)，得
\[
 \frac{|\Gamma(u)|}{\sqrt U}
  \le \left(\frac{6\sqrt2}{5m_0}+\frac{3}{2\sqrt{2na}}\right)
                   \sqrt{\beta_j d_k^2+\beta_k d_j^2}.
\]
平方后乘 \(\beta_i\) 并对 \(i\) 求和。用 \(\sum\beta_i=3U\)、(11) 得
\[
 \frac{|\Gamma(u)|}{\mathcal B}
   \le \frac4{5m_0}+\frac1{2\sqrt{na}}
   \le\frac4{5\sqrt{96}}+\frac{\sqrt3}{320}
   <\frac7{80},
\]
证毕。

## 临界点的符号

在 \(Q\) 的三个临界点 \(u\) 处，\(v=u+y\) 满足
\[
 v^3-3rv+2s=0,\qquad
 (v^2-r)^2(4r-v^2)=4(r^3-s^2)\ge4\cdot62\,r^2 .                    \tag{14}
\]
最后一步用到 (6)、(8) 及
\(r^3-(r-61/2)^3\ge3(61/2)(1-61/(2r))r^2\)。
外侧两个临界点有 \(v^2>r\)，中间的临界点有 \(v^2<r\)。因 \(Q\) 全实根且首一，前者的函数值非正，后者非负。

用 (9) 比较下一时间的两个四次式。将自变量平移为 \(u-1\)，乘子分别为
\[
 \begin{aligned}
 e^{-t}P(t)&=1-\tfrac32t^2+\tfrac{10}3t^3-\tfrac{61}8t^4,\\
 e^{-t}P(t)/T(t)&=1-t^2+\tfrac43t^3-t^4
 \end{aligned}
 \qquad\pmod {t^5}.
\]
余项中的 \(-13\) 在平移后变为 \(-14\)，即上节估计的 \(\Gamma\)。所以
\[
 \begin{aligned}
 {\cal J}_4(\widehat G_+;u-1)/A_+
     &=Q(u)-18(v^2-r)+80v-183+24\Gamma(u)/L,\\
 {\cal J}_4(G_+;u-1)/A_+
     &=Q(u)-12(v^2-r)+32v-24+24\Gamma(u)/L .
 \end{aligned}                                                     \tag{15}
\]
对第一行，只需估计 \(80v-183\) 中与所需符号相反的部分。外侧临界点取正部，至多为 \(80|v|\)。内侧临界点取负部的绝对值，至多为 \(80|v|+183\)。由 (14)，
\[
 \frac{|v|}{|v^2-r|}\le\frac1{\sqrt{62}},\qquad
 \frac1{|v^2-r|}\le\frac1{\sqrt{62r}}.
\]
当 \(v^2\le r\) 时第一项还可改为 \(\sqrt3/(2\sqrt{62})\)，因为
\(v^2(4r-v^2)\le3r^2\)。用 \(p^{*'}=3(v^2-r)\) 与 (10)，第一行的反向扰动除以 \(18|v^2-r|\) 至多为
\[
 \frac{\max(80,40\sqrt3+183/\sqrt{97})}{18\sqrt{62}}+
            4\cdot\frac7{80}<1 .
\]
第二行相应的上界为
\[
 \frac{\max(32,16\sqrt3+24/\sqrt{97})}{12\sqrt{62}}+
            6\cdot\frac7{80}<1 .
\]
因此两行都在三个临界点上依次取严格的负、正、负号。由首一性，两四次式都全实根。一般位置以外、只要 \(A_+\ne0\)，由连续性得到全实根。由 (6)、(8) 的严格余量，(1) 的前两条在这些点也成立。至此完成归纳。

## 有限证书与原阵列

用[整系数脚本](check_diagonal_quartic.py)验证 \(n=160\) 的起点。先将各项除以 \(1-q\)，以 \(a,y,z,w,h\) 记 \(A,B,C,E,g_{n,4}\) 所得的五个多项式。检查下列三个多项式在整条实轴上严格为正。

1. \(y^2-2az-99a^2\)，次数 \(318\)。
2. 系数按降幂为 \(a,3y,6z+93a,6w+93y+12a\) 的三次式判别式，次数 \(636\)。
3. 系数按降幂为
\[
       a,\quad4y,\quad12z-6a,\quad24w-12y+48a,\quad
                          24h-12z+48y-171a
\]
的四次式判别式的 \(27\) 倍，次数 \(954\)。对一般四次式 \(a u^4+b u^3+c u^2+d u+e\)，该量等于
\[
 4(12ae-3bd+c^2)^3-(72ace+9bcd-27ad^2-27b^2e-2c^3)^2.
\]

为验证正性，给定待验多项式 \(p(q)\) 及次数 \(D\)，分别对
\(p(-x),p(1+x),(1+x)^Dp(1/(1+x))\) 验证 \(x>0\) 的严格正性，另验常数项正。若各系数均非负且有一个为正则结束。否则可先去掉两端若干非负项再除以正单项式，只在这个下界通过时接受。基本细分先按二的整次幂正比例缩放自变量，清分母得到 \(P(x)\)。在 \(1\) 处验正，递归验证
\(P(1+x)\) 和 \((1+x)^{\deg P}P(1/(1+x))\) 在正半轴严格正。全部计算使用整数。

前两项给出 (1) 的前两条。第三项保证相应二元齐次四次式的射影根始终互异，故实射影根的个数在实轴上恒定。这包括最高次系数偶尔消失、一个根在无穷远处的情形。在 \(q=0\) 以 Sturm 序列核验四根全负，即得 (1) 的最后一条。运行 `python3 -B check_diagonal_quartic.py --only base` 可复算[起点证书](verification/diagonal-quartic-kanako.log)。

由 (15)，在时间 \(j\ge161\) 未修正的四次式也在标记上全实根。用[三阶证明的第一次穿越计数](diagonal-third-retained.md#两次按实根穿越计数)，得
\[
               {\cal J}_4(G_j;qt)/(1-q)
\]
对每个实 \(t\) 都在 \(q\) 上全实根。令 \(t=0\)，得到 \(g_{j,4}/(1-q)\) 全实根。其根都在 \((0,1)\) 内，理由与[三阶证明末段](diagonal-third-retained.md#起点闭合与简单根)相同。若有至少三重根，则由穿越中的重数论证，在这个 \(q\) 固定时 \(t=0\) 也是至少三重根，故其导数对应的未修正三次式有重根。然而该三次式的判别式在整条实轴上严格正，已由三阶证明得到。

所以 \(g_{j,4}\) 只含简单根和二重根，\(1\) 是简单根。由
\(f_{j+1,4}=J_{j-3}g_{j,4}\)，每个二重根在新多项式中成为简单根。其余内根的简单性由
\[
    (j-3+qg_{j,4}'/g_{j,4})'=-\sum_{\rho}\frac{m_\rho\rho}{(q-\rho)^2}<0
\]
得到，其中 \(m_\rho\) 是根的重数。每两个相邻不同根之间和零与首根之间各有一个简单根，另有简单根 \(1\)。[固定时间恒等式](diagonal-turan-transfer.md)给出 \(k\ge158\) 的结论。

对初段 \(4\le k\le157\)，脚本直接用[原阵列插入递推](README.md#等权猜想)生成至多保留四个字母的各列。在递增的正二进有理数处以整数算术计算 \(A_{k,k-4}(-x)\) 的符号，计入零点和正无穷远的符号，略去恰好为零的采样值。每个多项式都有 \(k+3\) 次变号，恰等于次数。运行 `python3 -B check_diagonal_quartic.py --only early` 可复算[初段证书](verification/diagonal-quartic-kanako.log)。∎
