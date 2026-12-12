# 内部比例的唯一复驻点与两条严格相位不等式

取 \(x=-s<0\)，\(h=1+s\)，\(V=-\log s\)。写 \(i\) 为删除数，\(m=k-i\) 为保留数，\(\beta=m/k\in(0,1)\)，\(N=k+m\)。对上半平面中的 \(P\) 定义
\[
 R(t)=1-ht-t(1-t)P,\qquad
 I_j(P)=\int_0^1\frac{t^j}{R(t)}dt,\qquad
 F(P)=P I_2(P)-\beta(1-I_0(P)).
\]
**定理。** 对任意 \(s>0,\ 0<\beta<1\)，\(F\) 在上半平面恰有一个根 \(P_*\)，该根简单。令 \(u,v\) 为
\[
                   z^2+(h+P_*)z+P_*=0
\tag{1}
\]
的两根。它们互异、均在下半平面，并满足 \((1+u)(1+v)=x\)。写
\[
 a(z)=1-\frac{\log(1+z)}z,\qquad
 \tau=-u/v,\qquad B=v(a(u)+a(v)),\qquad
 \mathcal S=-N\log B-i\log(1-\tau)-m\log\tau .
\tag{2}
\]
在 \(a\) 中取 \(-\pi<\arg(1+z)<0\)。沿约束 \((1+u)(1+v)=x\) 将 \(\tau\) 作局部坐标。则 (1) 给出 (2) 的非退化驻点，两种根序给出同一对数模和相同的相位导数（相邻列相位按模 \(2\pi\) 计）。在该点，
\[
 \boxed{\quad
  \Im\frac{1}{N}\partial_V\mathcal S
                  =\Im\frac1{a(u)+a(v)}>0,\qquad
  0<\arg\exp(\partial_i\mathcal S)
      =\arg\left(-\frac{uv(a(u)+a(v))}{u+v}\right)<\pi .
       \quad}
\tag{3}
\]
对 \(i\) 求导时固定 \(k,V\) 并连续变化 \(i\)。两式在内部比例及 \(s\) 的紧集上保有严格余量。

这是[删除端正波](interior-deletion-all-ratios.md)和[保留端球面积分](retained-sphere-right-half-line.md)的共同驻点。定理解决候选驻点的唯一性、非退化性及相位方向。要由此得到内部比例在整个负轴的实际根交错，还需证明根计数所用取系数轮廓由相应驻点支配。

## 两种坐标

先允许 \(P\) 为任意上半平面点。若 (1) 有实根，则取虚部迫使该根为 \(-1\)，与 \(s>0\) 矛盾。在 \(P\) 为大正纯虚数时，两根分别近于 \(-P-s\) 和 \(-1+s/P\)，均在下半平面。由连续性，对所有 \(P\) 成立。此时 \(R(t)=(1+tu)(1+tv)\)，且
\[
 \log(1+u)+\log(1+v)=\log s-\mathrm i\pi,\qquad
 a(z)=\int_0^1\frac{zt}{1+zt}\,dt .
\tag{4}
\]
以下先在 \(u\ne v\) 及 \(d\tau/du\ne0\) 处计算。

在[时间正波](interior-deletion-global-time-waves.md)的坐标中 \(\tau=1/r=e^{-2\eta}\)，取 \(Q=1/(1+u)\)。于是
\[
        \tau s Q^2+(1+\tau)Q=1,\qquad v=-1-sQ .
\]
正实 \(\tau\) 处取正根，再作局部延拓。用此二次式及 (4) 得到
\[
    V+\mathrm i\pi-\kappa
      =V+\mathrm i\pi-2(1+sQ)-(1+1/\tau)\log Q
      =v(a(u)+a(v))=B .
\tag{5}
\]
因此 \(N\eta-N\log B-i\log(2\sinh\eta)=\mathcal S\)。

在[球面驻点](retained-sphere-right-half-line.md#球面积分的驻点与尾部)的坐标中，改写其第一变量为 \(U\)，记 \(H(U)=(e^U-1)/U\)，
\[
 Y=\frac{xH(U)}{1+\tau\zeta z},\qquad
 \zeta=Y-1-\log(-Y)+\mathrm i\pi,\qquad K=\log((1+Uz)\zeta).
\]
在原有解析支的普通点，\(K_U=K_z=0\) 化为
\[
       U=\frac{\tau(Y-1)}{1+\tau\zeta z},
       \qquad \zeta z=-(Y-1)H'(U)/H(U).
\]
消元给 \(1-e^{-U}=\tau(Y-1)\)、\(1+\tau\zeta z=e^{-U}H(U)\)、\(Y=xe^U\)。故 \(e^U=Q\) 满足同一二次式，\(Y=1+v\)。在 (4) 的支上
\[
      \zeta=v a(v),\qquad U H'(U)/H(U)=-a(u),\qquad
                  (1+Uz)\zeta=v(a(u)+a(v)).
\]
从而球面积分驻点指数 \(-NK-i\log(1-\tau)-m\log\tau\) 也化为 (2)。

直接对 (5) 求导得 \(\tau B_\tau=-v a(u)\)、\(B_V=-v\)。例如对 \(Q\) 的二次式隐微分后，所有含 \(Q_\tau\) 的项与显式的对数导数合并为 \(1+sQ+(\log Q)/\tau\)。于是
\[
 \frac{\tau}{k}\partial_\tau\mathcal S
   =\frac{(v+\beta u)a(u)-(u+\beta v)a(v)}
          {(u+v)(a(u)+a(v))}
   =\frac{(v-u)F(P)}{(u+v)(a(u)+a(v))}.
\tag{6}
\]
最后一步来自 (4) 和
\[
 \frac{v a(u)-u a(v)}{v-u}=P I_2,\qquad
 \frac{v a(v)-u a(u)}{v-u}=1-I_0 .
\]
交换 \(u,v\) 时，\(\tau\) 变为 \(1/\tau\)，\(B\) 变为 \(-\tau B\)。代入 (2) 仅引入对数支的纯虚常数，\(e^{\partial_i\mathcal S}\) 不变。

## 上半平面的根数

写
\[
        d(t)=\frac1t-\frac{s}{1-t},\qquad
        A(t)=\beta+(1-\beta)t .
\]
因 \(R(t)=t(1-t)(d(t)-P)\)，
\[
             F(P)=\int_0^1
                  \frac{\beta h+P A(t)}{(1-t)(d(t)-P)}dt .
\tag{7}
\]
\(d(t)\) 从 \(+\infty\) 严格降到 \(-\infty\)，对每个实 \(w\) 记 \(t_w=d^{-1}(w)\)，
\[
 W(w)=\frac{1}{(1-t_w)|d'(t_w)|}>0 .
\]
从上半平面取边界，
\[
   \Im I_1(w)=\pi W(w),\qquad
   \Im I_2(w)=\pi t_wW(w),\qquad
   \Im F(w)=\pi W(w)(\beta h+wA(t_w)).
\tag{8}
\]
为验证这些等式，在 \(d(t)\) 坐标把极点附近的光滑密度减去其在 \(w\) 的值。差项连续收敛到实主值的相应部分，常数项在对称区间 \([-c,c]\) 上的虚部积分为 \(\int_{-c}^c y/(t^2+y^2)dt\to\pi\)。对 (7) 中的分子也可先把 \(P\) 换为 \(w\)，差的代价为 \(O(y\log(1/y))\)。各边界函数在实轴局部实解析，亦可由 (4) 的显式对数在下面给出的实边界根处延拓。

\(\beta h+d(t)A(t)\) 乘 \(t(1-t)\) 后为
\[
                     \beta+(1-\beta)t-h t^2.
\]
它在 \((0,1)\) 中有唯一零点 \(t_0\)。令 \(w_0=d(t_0)=-\beta h/A(t_0)<0\)，则 \(\Im F(w)\) 在 \(w<w_0\) 为负、在 \(w>w_0\) 为正。而在 \(w_0\) 处，(7) 的分子为 \(w_0(1-\beta)(t-t_0)\)，与分母同号，故 \(F(w_0)>0\)。

为控制无穷远，记
\[
       b(z)=\frac{\log(1+z)}{z},\qquad
       c(z)=\frac{1-b(z)}z=\int_0^1\frac{t}{1+tz}\,dt .
\]
部分分式给
\[
 I_0=\frac{\log(1+u)-\log(1+v)}{u-v},\qquad
 I_1=\frac{b(v)-b(u)}{u-v},\qquad I_2=\frac{c(v)-c(u)}{u-v}.
\tag{9}
\]
当 \(|P|\to\infty\)，可取 \(u=-P-s+O(1/P)\)、\(v=-1+s/P+O(1/P^2)\)。由 (9)，在闭上半平面一致有
\[
 I_0=O(\log|P|/|P|),\qquad
 PI_1=-\log|P|+O(1),\quad PI_2=-\log|P|+O(1).
\tag{10}
\]
因此 \(F(P)=-\log|P|+O(1)\)。沿实轴从左到右，\(F\) 从负实轴附近经下半平面到达正实轴，又经上半平面回到负实轴附近。闭合的大上半圆全在负实轴的窄角内，曲线绕原点恰好一周。由辐角原理，\(F\) 在上半平面恰有一个简单零点。

这一零点不对应二重的 \(u=v\)。若二者相等，则 \(u=-1-\mathrm i\sqrt s\)。在 (6) 后的差商中取极限，\(F(P)=0\) 将给
\[
 \beta=\frac{a(u)-u a'(u)}{a(u)+u a'(u)}
       =2\frac{(1+u)a(u)}u-1.
\]
但 \(\Im[(1+u)a(u)/u]=\int_0^1 t(1-t)\Im u/|1+tu|^2\,dt<0\)，不可能为实。又 \(\tau=u(1+u)/(u+h)\) 的导数只在 \(u^2+2hu+h=0\) 时消失，其两根均实。\(dP/du\ne0\) 也由 (1) 的单根性得到。由 (4)，\(\Im(a(u)+a(v))<0\)，而 \(u+v=-h-P\ne0\)。所以 (6) 在 \(P_*\) 确实给非退化驻点。

## 两个矩的严格半平面不等式

以下不等式对任意上半平面 \(P\) 成立，
\[
             \Im I_1>0,\qquad
                    \boxed{\ \Im(I_2/I_1^2)<0\ } .
\tag{11}
\]
第一式直接对积分取虚部。第二式先在实轴验证。对任一实边界点 \(w\)，可取
\[
 u=-1-A,\qquad v=B_1-1,\qquad A>0,\quad B_1=s/A>0,\quad
                       t_w=1/(1+A).
\]
此时 \(1+tu\) 在 \(t=t_w\) 消失，按下半平面取 \(\log(1+u)=\log A-\mathrm i\pi\)。由 (9)，写 \(I_1=C+\mathrm i D\)，
\[
 C=\frac{-t_w\log A-b(v)}{A+B_1},\qquad
 D=\frac{\pi t_w}{A+B_1}>0,\qquad
 I_2=t_w(I_1-c(v)).
\tag{12}
\]
最后一式来自积分中 \((t-t_w)/(1+tu)=-t_w\)。所以
\[
          \Im(I_2/I_1^2)
           =\frac{t_w D}{|I_1|^4}
                         \left(2C c(v)-C^2-D^2\right).
\tag{13}
\]
若 \(C\le0\) 即为负。若 \(C>0\)，必有 \(A<1\)、\(b(v)<-t_w\log A\)。对 \(v=B_1-1\)，积分逐点给出 \(c(v)\le b(v)\)、\(B_1 c(v)\le1\)。故
\[
       \frac{(A+B_1)c(v)}{t_w}
              \le 1+A-A\log A\le2<\pi .
\]
从而 \(c(v)<D\)，(13) 中括号不超过 \(c(v)^2-D^2<0\)。

最后由 (10)，\(I_2/I_1^2=O(|P|/\log|P|)\) 在闭上半平面一致成立。在半径 \(R\) 的上半圆盘对虚部用最大值原理，圆弧上界乘圆弧的调和测度控制内部上界。固定内部点的圆弧调和测度为 \(O(1/R)\)，例如它在 \(P=r e^{\mathrm i\phi}\) 处等于
\[
      \frac4\pi\sum_{j\ge0}
        \frac{(r/R)^{2j+1}\sin((2j+1)\phi)}{2j+1},
\]
由常数一的正弦级数得到。令 \(R\to\infty\)，虚部非正，强最大值原理及严格边界值给出 (11)。

## 相位符号

因 (4)，\(\Im(1/(a(u)+a(v)))>0\)。这与 \(B_V=-v\) 和驻点条件给出 (3) 的第一式。第二式中，固定 \(k\) 对 \(i\) 求导，驻点消去 \(\tau\) 的导数，故
\[
           \exp(\partial_i\mathcal S)
                =\frac{\tau B}{1-\tau}
                =-\frac{P(a(u)+a(v))}{u+v}.
\]
在 \(F(P)=0\) 处令 \(\Sigma=u+v=-h-P\)，由积分式得
\[
 \begin{aligned}
      P I_2&=\beta(1-I_0),\qquad
         \Sigma I_1=(1-\beta)(1-I_0),\\
      a(u)+a(v)&=\Sigma I_1+2P I_2=(1+\beta)(1-I_0).
 \end{aligned}
\]
消元即得
\[
      \exp(\partial_i\mathcal S)
         =-\frac{1+\beta}{1-\beta}P I_1
         =\frac{(1+\beta)\beta h}{1-\beta}
              \frac1{\beta/I_1+(1-\beta)I_2/I_1^2}.
\]
由 (11)，分母的虚部严格负，故结果在上半平面。唯一简单根在参数的每个局部邻域内解析，两个方向的严格余量因而在紧集上一致。∎
