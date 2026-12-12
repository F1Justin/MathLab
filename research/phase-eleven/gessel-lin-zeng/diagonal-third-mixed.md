# 第三个混合行列式与随时间增长的三阶根间距

沿用[四保留列证明](diagonal-fourth-retained.md)的记号。

**定理。** 对全部 \(j\ge7\)，第三个混合 Turán 行列式满足
\[
       H_{j,3}=f_{j,3}g_{j,3}-f_{j,2}g_{j,4}>0
                         \qquad(q\in\mathbb R,\ q\ne1).               \tag{1}
\]
在 \(q=1\) 取等号。对 \(j\ge241\) 还有更强的交错。取 \(G_j(t)=\sum_m g_{j,m}t^m,\ F_j(t)=\sum_m f_{j,m}t^m\)。两个多项式
\[
       \mathcal J_3(F_j;u)/(1-q),\qquad
       \mathcal J_4(G_j;u)/(1-q),\qquad
       \mathcal J_d(H;u)=H(\partial_u)u^d
\]
对每个实 \(q\) 在 \(u\) 上严格交错，第二个多项式的根在两侧各多一个。公共因子 \(1-q\) 在取值前约去。一般位置时两者次数为三与四，在 \(g_{j,0}/(1-q)\) 的根处同时降一次。

## 可以保留的热移量

先加强[四阶证明的归纳条件](diagonal-fourth-retained.md#归纳的三个条件)。对每个 \(n\ge160\)，令 \(d=n/5\)。有
\[
 \widehat R\ge5n/8,\qquad
              |\widehat S|<(\widehat R-d)^{3/2}.                    \tag{2}
\]
如前在 \(A=g_{n,0}\ne0\) 处使用。时间 \(160\) 的起点正是原证书。把四阶证明的热移 \(32\) 换成 \(d\)，保留损耗 \(\epsilon=3/2\)。在零点和无穷远处，三次式的根离中心的距离上界 \(2\sqrt{\widehat R-d}\) 只会减小。因 \(\widehat R\ge5n/8>d\)，速度估计仍可使用，式 (5) 所需的下界为 \(n/3-2d/\sqrt\epsilon>0\)。因此纯求导三次式的矩满足
\[
                       |s|\le(r-d+3/2)^{3/2}.                       \tag{3}
\]
同时把平方分解的下界从 \(100\) 换成 \(5n/8\)，则
\[
   D=2Z_0+5n/8-1=n^2/4+n/24-5/6\ge n^2/4 .
\]
原来的 \(d_0\ge n/4\) 不变。故按[四阶式 (8)](diagonal-fourth-retained.md#纯求导和三次式的间距)有
\[
 r\ge5n/8-\frac{4(5n/8)^2}{3D}+\frac{D+2d_0V}{4L^2}
           \ge5n/8-25/12+\frac{D+2d_0V}{4L^2},\qquad
                 3|M/L|\le \sqrt r/2.                               \tag{4}
\]
由 \(\widehat R_+=r+3,\ \widehat S_+=s+10+3M/L\)，第一条直接传递。因 \(r\ge97,\ r-d+3/2\ge17r/25\)，有
\[
 (r+3-(n+1)/5)^{3/2}-(r-d+3/2)^{3/2}
  \ge \tfrac{39}{20}\sqrt{r-d+3/2}>10+\sqrt r/2.
\]
第二条也传递。这证明 (2)。相应地，未加热的三次式 \(p_0\) 的最小根间距由[四阶式 (7)](diagonal-fourth-retained.md#纯求导和三次式的间距)提高至 \(\sqrt{3d}\)。

## 三次式的根附近

以下取 \(n\ge240,\ j=n+1\)，先在一般实点计算。继续用四阶证明的
\[
 \begin{aligned}
 Q(u)&=\mathcal J_4(\mathcal D\widehat G;u)/A_+,\quad
 p(u)=Q'(u)/4=(u+y)^3-3r(u+y)+2s,\\
 P(u)&=\mathcal J_4(G_+;u-1)/A_+,\qquad
 K(u)=\mathcal J_3(F_+;u-1)/A_+ .
 \end{aligned}
\]
其中 \(y=Y-U/L\)，此处的 \(p\) 即四阶证明的 \(p^*\)。由[四阶式 (15)](diagonal-fourth-retained.md#临界点的符号)与纯求导的前三个系数，
\[
 \begin{aligned}
 P(u)&=Q(u)-4p'(u)+32(u+y)-24+24\Gamma(u)/L,\\
 K(u)&=p(u)-p'(u)+6(u+y)-16-6(u+Y-7)/L,\\
 \Gamma(u)&=M(u+Y_--14+6q+M_-).
 \end{aligned}                                                       \tag{5}
\]
第二式可直接核对。由 \(F_+=\mathcal DG\)，
\(\mathcal J_3(F_+;u)/A_+=p(u)+3(u+y)-12-6(u+Y-6)/L\)，再平移为 \(u-1\)。

设 \(\xi\) 是 \(p\) 的任一根，记
\[
 v=\xi+y,\quad l=\frac{3v}{p'(\xi)},\quad m=\frac1{p'(\xi)},\qquad
 \alpha=-\frac{Q(\xi)}{p'(\xi)}\ge0.
\]
最后一个符号来自 \(Q\) 全实根。由 (3)、(4)，\(r>147,\ d-3/2\ge46.5,\ (d-3/2)/r\le8/25\)。于是
\[
 (v^2-r)^2(4r-v^2)=4(r^3-s^2)\ge4\cdot99\,r^2 .
\]
确实 \(46.5(3-3\cdot8/25+(8/25)^2)>99\)。由 \(p'(\xi)=3(v^2-r)\) 得
\[
                        |l|\le0.101,\qquad |m|\le1/360 .            \tag{6}
\]
同一间距论证还给出 \(p\) 的最小根间距至少为 \(\sqrt{3(d-3/2)}\)。

还需要两个一致估计。对 \(|\tau|\le0.18,\ t=1+\tau\)，有
\[
 \left|\frac{m}{L}(\xi+t+Y-7)\right|\le0.0064,\qquad
 \left|\frac{m}{L}\Gamma(\xi+t)\right|\le0.064.                     \tag{7}
\]

为证明 (7)，在[四阶的速度界](diagonal-fourth-retained.md#两端与根的速度)中改取
\[
                         a=9n/25,\qquad b=5n/6 .
\]
因为 \(n\ge240\)，有 \(Y_0-2\sqrt{R_0+1}>a\) 以及
\(a<Y_\infty-2\sqrt{R_\infty+1}\le Y_\infty+2\sqrt{R_\infty+1}<b\)。
以 \(\lambda_i\) 记 \(p_0\) 的根，\(\beta_i=\delta\lambda_i-\lambda_i\)，
\(d_i=|\xi-\lambda_i|,\ m_0=\min_{i\ne j}|\lambda_i-\lambda_j|\ge\sqrt{3d}\ge12\)。
由[四阶式 (11)](diagonal-fourth-retained.md#四次式的余项)，
\[
 \mathcal B=|Lp'(\xi)|,\qquad
 \mathcal B^2\ge3\sum_{i<j}\beta_i\beta_j d_k^2
                 \ge3a^2\sum_i d_i^2,\qquad \{i,j,k\}=\{1,2,3\}.
\]
有 \(|\xi+Y|\le(\sum d_i^2/3)^{1/2}\)，而
\(\sum d_i^2\ge2m_0^2\)，后者由两端根之距至少为 \(2m_0\) 得到。因此
\[
 \frac{|\xi+t+Y-7|}{\mathcal B}
       \le\frac1{3a}\left(1+\frac{6.2}{\sqrt{2d}}\right)<0.0064.
\]

再在四阶式 (13) 取 \(u=\xi+t\)。对 \(0\le\rho\le1\)，
\[
 |\xi+t+n/2-14+6\rho+1/(n-1)|
      \le d_j+\sqrt{(b-a)(\beta_j-a)}+7n/50.
\]
沿用该式后的 Cauchy–Schwarz 估计，令 \(x=\sqrt{\beta_j-a}, z=\sqrt a\)，得
\[
 \frac{|\Gamma(\xi+t)|}{\sqrt U}
 \le\sqrt{1+1/n+1/n^2}
 \left\{\sqrt{2/n}\,d_j+
  \sqrt{\left(\sqrt{71/75}\,x+\frac{7\sqrt2}{30}z\right)^2+
                                              \frac{25}{54}z^2}\right\}
 \le\frac{3d_j}{2\sqrt n}+\frac{27}{25}\sqrt{\beta_j}.
\]
末步使用根号内二次型不超过 \((23/20)(x^2+z^2)\)，直接比较二阶矩阵即得。将任意两个这样的估计按[四阶式 (12) 后的求和](diagonal-fourth-retained.md#四次式的余项)合并，得到
\[
 \frac{|\Gamma(\xi+t)|}{\mathcal B}
         \le\frac{18}{25m_0}+\frac1{2\sqrt{na}}<0.064 .
\]
这证明 (7)。

## 在移动后的根上比较

由 (5) 在 \(\xi\) 处作精确的三次展开，
\[
 \frac{K(\xi+t)}{p'(\xi)}
  =\tau+l(1+\tau^2)+m(\tau^3+3\tau-12)
                     -\frac{6m}{L}(\xi+t+Y-7).
\]
在 \(|\tau|\le0.18\) 时，除首项外其余项的绝对值之和至多为
\[
 0.101(1+0.18^2)+(0.18^3+3\cdot0.18+12)/360
                            +6\cdot0.0064<0.18 .
\]
故每个区间 \((\xi+0.82,\xi+1.18)\) 内都有 \(K\) 的根。由 \(p\) 的间距，三个区间互不相交，所得三根均简单。取其中的根 \(\xi+t\)。由 \(Q'=4p\)，有
\[
 \frac{Q(\xi+t)}{p'(\xi)}=-\alpha+2t^2+\frac43lt^3+mt^4 .
\]
代入 (5)，再减去 \(4K(\xi+t)/p'(\xi)=0\)，得
\[
 \begin{aligned}
 \frac{P(\xi+t)}{p'(\xi)}
   ={}&-\alpha-2+2\tau^2+l(-4\tau+4\tau^3/3)
                        +m(45-6\tau^2+\tau^4)\\
     &+\frac{24m}{L}\bigl(\Gamma(\xi+t)+\xi+t+Y-7\bigr).
 \end{aligned}
\]
于是由 (6)、(7)，
\[
 \frac{P(\xi+t)}{p'(\xi)}
 \le-2+2\cdot0.18^2+4\cdot0.101\cdot0.18
             +45/360+24(0.064+0.0064)<-0.04 .                       \tag{8}
\]
三次式 \(K\) 在各根的导数与 \(p\) 在相应根的导数同号，故 \(P\) 的根严格夹住 \(K\) 的根。

令 \(c=A_+/(1-q)\)，将 \(K,P,p\) 同时乘以 \(c\)，就得到系数在全部实轴连续的多项式。上述符号比较保持到每一个有限极限根。具体地，由 (6) 前的估计，
\[
                 |c p'(\xi)|\ge3\sqrt{99}\,|c|\sqrt r.
\]
而 \(c^2r\) 在整条实轴上严格正，见[四次式在首项消失处的根](diagonal-fourth-adjacent.md#四次式在首项消失处的根)。所以有限极限根仍简单，(8) 保留严格符号。若 \(c=0\)，\(cp\) 与 \(cK\) 同时降为二次且首项系数均为 \(3J_n B/(1-q)\ne0\)，\(cP\) 降为三次且首项系数为 \(4J_nB/(1-q)\)。\(cp,cK\) 各有一个根发散，其余两根的配对和间距保持。由两者首项系数相同，导数符号仍对应，故 \(cK\) 与 \(cP\) 严格交错。\(c\ne0\) 的例外点只需用三个有限根的比较。

由于 \(cP,cK\) 首项同号且严格交错，\((cP)'(cK)-(cP)(cK)'\) 在实轴上严格正。可将 \(cK/(cP)\) 展为正留数部分分式，在分母根处取极限。于 \(u=1\) 取值恰得 \(144H_{j,3}/(1-q)^2>0\)。这证明 \(j\ge241\) 的结论。

## 有限初段

\(7\le j\le160\) 已有[初段证书](verification/diagonal-fourth-adjacent-kanako.log)。对于 \(161\le j\le240\)，[补充脚本](check_third_mixed.py)对 \(H_{j,3}/(1-q)^2\) 采用[同一整数细分方法](diagonal-fourth-retained.md#有限证书与原阵列)。运行 `python3 -B check_third_mixed.py` 可复算[检查结果](verification/third-mixed-kanako.log)。∎
