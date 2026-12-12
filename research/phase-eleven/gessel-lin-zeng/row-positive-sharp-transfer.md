# 固定秩相邻判据在正半轴的最佳统一常数

沿用[固定秩矩表示](row-moment-obstruction.md)的 \(x=y/(1+y)\)、\(P_m,p_m\) 与 \(Q_m=P_m+J P_{m-1}\)，其中 \(J=y(1+y)\partial_y+1+(k+2)y\)。对 \(1\le m\le k\) 定义
\[
 K_\alpha=P_m Q_m-\alpha P_{m-1}Q_{m+1},\qquad
 C_{k,m}(x)=\frac{P_{m-1}Q_{m+1}}{P_m Q_m}.
\]

**定理。** 对所有充分大的 \(k\)，同时对全部 \(1\le m\le k\) 和全部 \(0<x<1\)，有
\[
                      C_{k,m}(x)<9/8,\qquad K_{8/9}>0 .
\tag{1}
\]
\(9/8\) 是与秩、列号和 \(x\) 都无关的最佳最终上界。更精确地，沿任意 \(k\to\infty\) 的序列，
\[
  C_{k,m}(x)\longrightarrow 9/8
   \quad\Longleftrightarrow\quad
  m\longrightarrow\infty,\qquad
  \frac{2^{k+m}x}{1/2+m/(4k)}\longrightarrow1.
\tag{2}
\]
因此任意固定 \(\alpha>8/9\) 都在任意大的秩上失效。

在 \(Q_m\) 的根处，所有 \(\alpha>0\) 给出同一个符号判据。正半轴 \(y>0\) 属于外部区间。最后一节给出允许这种参数的公共微分传递。原阵列的根所在的 \(-1<y<0\) 仍需另证。

## 同一个随机比值

令 \(l=m-1,\ h=k+l,\ \theta=l/k\)。对每个整数 \(N\ge1\)，用[矩表示](row-moment-obstruction.md#指数随机变量的表示)中的独立均值一指数随机变量定义
\[
 S=\sum_{j=1}^N j E_j,\qquad T=\sum_{j=1}^N j^2 E_j,\qquad
 V=T/S,\qquad b_l(N)=\mathbb E[S^{k-l}T^l]/k!.
\]
在 \(N\) 及指数变量上取联合概率分布，按 \(x^{N-1}S^{k-l}T^l\) 乘原测度后归一。下文 \(\mathbf E\) 指该分布的期望。\(N\) 的相对权重为
\[
                          w_N=e^{-sN} b_l(N),\qquad s=-\log x .
\]
设 \(\lambda=m/(k+1),\ \beta=(m+1)/(k+1)\)。直接有
\[
 C_{k,m}(x)=\frac{m}{m+1}
       \frac{\mathbf E[(1-\beta)V^2+\beta N V]}
            {\mathbf E[V]\,\mathbf E[(1-\lambda)V+\lambda N]} .
\tag{3}
\]
事实上 \(p_i=(1-x)^{k+2}\sum_{N\ge1} x^{N-1}b_i(N)\)，而 \(Jp_i\) 正好将 \(b_i(N)\) 换成 \(Nb_i(N)\)。因而 \(Q_i/\binom{k+1}{i}\) 的对应系数为
\((1-i/(k+1))b_i(N)+(i/(k+1))N b_{i-1}(N)\)。代入比值便得 (3)。当 \(m=k\) 时忽略系数为零的项。

## 大整数主导时的集中

先证
\[
             s=o(k)\quad\Longrightarrow\quad
             C_{k,m}(x)=\frac m{m+1}(1+o(1)).                       \tag{4}
\]
可沿子列假设 \(\theta\to\theta_*\in[0,1]\)，且 \(s\) 在扩充正半轴有极限。

先固定 \(N\) 看条件分布，写 \(r_j=j/N\)。将指数变量除以其和所得的向量 \(z\) 在原测度下均匀分布于单纯形，与总和独立，由变量代换的 Jacobian 直接得到。置 \(U_1=\sum r_jz_j,\ U_2=\sum r_j^2 z_j\)。条件分布在此单纯形上按 \(U_1^{k-l}U_2^l\) 加权，且 \(V/N=U_2/U_1\)。所以
\[
 b_l(N)=N^h\binom{N+k-1}k\,\mathbb E[U_1^{k-l}U_2^l],\qquad
            N^h\le b_l(N)\le N^h\binom{N+k-1}k .                    \tag{5}
\]
下界只取 \(E_N\) 贡献。

* 若 \(N=o(k)\)，\(V/N\to1\) 依概率成立。因为 \(U_1\le U_2/U_1\le1\)，在 \(V/N\le1-\epsilon\) 上权不超过 \((1-\epsilon)^k\)，而归一化分母至少为 \(\eta^{N-1}(1-\eta)^k\)，只须限制 \(z_N>1-\eta\)，其中 \(0<\eta<\epsilon\)。此时 (5) 给出 \(\log b_l(N)=h\log N+o(k)\)。
* 若 \(N/k\to\infty\)，则 \(V/N\to2/3\) 依概率成立，并且
\[
 \log b_l(N)=(h+k)\log N-\log k!-(k-l)\log2-l\log3+o(k).
\tag{6}
\]
确实，在原测度下 \(U_1,U_2\) 在 \(1/2,1/3\) 的任意固定邻域外的概率为 \(O(e^{-cN})\)。把它们写成 \(\sum r_j^i E_j/\sum E_j\)，对 \(i=0,1,2\) 用 \(-u-\log(1-u)\le2u^2\)（\(|u|\le1/2\)）作指数矩估计即可。加权分母至少为 \(e^{-O(k)}\)，故集中性保持。在邻域内上下夹住权，最后令邻域缩小，就得到期望的对数主项。再用 \(\log\binom{N+k-1}k=k\log N-\log k!+O(k^2/N)\)。

剩下 \(N/k\to\rho\in(0,\infty)\)。此时有
\[
 \begin{split}
 \frac{\log b_l(N)-h\log k}{k}
   \longrightarrow{}&(1+\theta_*)\log\rho+H(\theta_*)\\
      &+\inf_{\xi,\eta\ge0,\ \xi+\eta<1}
       \left[-(1-\theta_*)\log\xi-\theta_*\log\eta
           -\rho\int_0^1\log(1-\xi r-\eta r^2)\,dr\right],
 \end{split}                                                       \tag{7}
\]
其中 \(H(\theta)=(1-\theta)\log(1-\theta)+\theta\log\theta\)，系数为零的对数项均取零。并且 \(V/N\) 依概率趋于只依赖 \(\rho,\theta_*\) 的严格正数。

为证 (7)，先在有限阶最小化
\[
          -(k-l)\log\xi-l\log\eta-\sum_{j=1}^N\log\lambda_j,\qquad
          \lambda_j=1-\xi r_j-\eta r_j^2.
\]
这是严格凸最小化。若某对数项系数为零，相应变量取零。其余边界处目标趋于正无穷，故极小点唯一。记 \(s_i=\sum_j r_j^i/\lambda_j\)，则
\(\xi s_1=k-l,\ \eta s_2=l\)。这些极小点满足 \(\xi+\eta\le1-c_\rho\) 对充分大的 \(k\) 成立。否则
\[
          \frac{k}{N}=\frac1N\sum_j(1/\lambda_j-1)
\]
会发散，只需用 \(\lambda_j\le1-(\xi+\eta)r_j^2\)，先在远离一的截断区间作 Riemann 求和，再趋近一。于是极小点收敛到 (7) 中的唯一极小点，直接取一阶方程的极限即可。此时 \(s_i/N\) 趋于相应的正积分。

改用独立速率 \(\lambda_j\) 的指数变量，置 \(L_i=\sum r_j^i E_j\)。新测度下 \(L_i\) 的均值为 \(s_i\)，方差为 \(O(N)\)。原测度加权后的密度相对于新测度，除常数外为
\[
 \exp\bigl(-(k-l)\phi(L_1/s_1)-l\phi(L_2/s_2)\bigr),
            \qquad \phi(u)=u-1-\log u .
\]
此量至多一，在 \(|L_i-s_i|\le C\sqrt N\) 上有正常数下界，取足够大的固定 \(C\) 使该事件在新测度下概率至少一半。因此加权后 \(V/N=L_2/L_1\) 仍趋于 \(\lim s_2/s_1>0\)。把常数乘回，
\[
       b_l(N)=\frac{N^h}{k!}\,
           \frac{s_1^{k-l}s_2^l e^{-k}}{\prod_j\lambda_j}\,
                          \exp(O(1)).
\]
用 \(s_1=(k-l)/\xi,\ s_2=l/\eta\) 和 Stirling 公式，即得 (7)。零系数情形直接略去相应因子。在趋近零系数时，\(s_i/N\) 有正有限极限，故相应归一化的对数项也连续。

现在恢复 \(N\) 的分布。按 \(s\) 的三种极限，分别取尺度 \(M\) 如下。令 \(u=N/M\)，在 \(0<u<\infty\) 的紧子区间上，\(\log w_N/k\) 减去与 \(N\) 无关的量后有以下极限。
\[
\begin{array}{c|c|l}
 \text{条件}&M&\text{极限}\\ \hline
 s\to\infty,\ s=o(k)&h/s&(1+\theta_*)(\log u-u)\\
 s\to0&(h+k)/s&(2+\theta_*)(\log u-u)\\
 s\to s_*\in(0,\infty)&k&\text{式 (7) 右侧在 }\rho=u\text{ 处的值}-s_* u
\end{array}
\]
各结论对任意收敛的 \(u\) 序列成立，因此在紧集上一致。第三行中仿射函数族关于 \(u\) 的下确界是凹函数，另有严格凹的对数项。三行的极大点都唯一。

为说明尾部，第一、三行分别减去 \((h/k)\log M\)，第二行减去
\(((h+k)\log M-\log k!-(k-l)\log2-l\log3)/k\)。
由 (5) 及 \(\binom{N+k-1}k\le(N+k)^k/k!\)，三行减去这些常数后均有统一上界
\[
                  (h/k)\log u+\log(1+u)-c u+C
\]
对沿该子列充分大的 \(k\) 成立，其中 \(c>0,C\) 固定。故极大点 \(u_*\) 在内部。在任意固定极大点邻域中可用不少于常数乘 \(M\) 个格点作分母下界。靠零端用 \(O(M)\) 个格点的上界，远端按单位区间分组每组至多 \(M+1\) 个格点，使用线性指数衰减。由紧区间上的严格极大性，\(N/M\to u_*\) 在二阶矩意义下成立，且 \(V/M\) 同样均方收敛到一个正数，因为条件集中性在趋近 \(u_*\) 的序列上一致，且 \(0<V\le N\)。代入 (3)，注意 \(\beta-\lambda=1/(k+1)\)，就得 (4)。

## 相邻整数主导与最佳常数

其余子列可设 \(s/h\to\sigma\in(0,\infty]\)。若 \(\sigma=\infty\)，只有 \(N=1\) 有贡献到主阶。若 \(\sigma<\infty\)，则只有
\[
                  \log N-\sigma N
\]
在正整数上的极大点有贡献到主阶。由 (5)，对固定 \(N\) 这就是 \(\log w_N/h\) 的极限。尾部可用
\(\binom{N+k-1}k\le2^{N+k}\) 和指数衰减控制到二阶矩，\(\sigma=\infty\) 时先除以 \(w_1\)。严格凹性给出单个整数或相邻两整数。对固定 \(N\)，条件下 \(V\to N\)。故若只有一个整数，(4) 的结论仍成立。若是 \(N,N+1\)，则
\[
 C_{k,m}(x)=\frac m{m+1}
       \left(\frac{\mathbf E[N_{\rm rand}^2]}
                       {\mathbf E[N_{\rm rand}]^2}+o(1)\right)
 \le\frac m{m+1}\left(1+\frac1{4N(N+1)}+o(1)\right).
\tag{8}
\]
这里 \(N_{\rm rand}\) 表示按两点相对权重归一后的随机整数。上界由
\(N_{\rm rand}^2=(2N+1)N_{\rm rand}-N(N+1)\) 对均值求极大得到，最大值只在均值 \(2N(N+1)/(2N+1)\) 取到。

因此逼近或超过 \(9/8\) 时，必有 \(m\to\infty\)，主导的两个整数为 \(1,2\)，且 \(w_2/w_1\to1/2\)。由[矩表示的式 (10)](row-moment-obstruction.md#所有比例共用的尺度)，该比值要求
\[
             d=\tfrac12+\tfrac m{4k},\qquad
             c=\frac{2^{k+m}x}{d}\longrightarrow1 .
\]
反过来，若 \(m\to\infty\) 且 \(c\to1\)，则正是这个两点分布，从而得到 (2)。

最后必须排除从上侧趋于等号的情形。令 \(\vartheta=m/k\)，\(G=\vartheta(1-\vartheta)/(16d^2)\)。将[两种字母的抽样公式](row-moment-obstruction.md#所有比例共用的尺度)精确到下一阶，得到对全部 \(m\) 一致的
\[
       2^{-k-m}b_m(2)=\frac1d-
                \frac{\vartheta(1-\vartheta)}{16kd^3}+O(k^{-2}).
\tag{9}
\]
具体地，从 \(k\) 个位置有放回抽 \(j\) 次，每次相应权为 \(1\) 或 \(1/2\)，均值为 \(v=1-\vartheta/2\)。在无碰撞条件下乘积期望为
\[
             v^j-\frac{\binom j2}{k}\,
                  \frac{\vartheta(1-\vartheta)}4 v^{j-2}
                         +O(j^4/k^2).
\]
当 \(j<2\) 时校正项取零。对 \(j\le\sqrt k/2\)，由排除每个指定的碰撞，分子中每对减去
\((v^2+\vartheta(1-\vartheta)/4)v^{j-2}/k\)，分母中每对减去 \(1/k\)。任意两个不同碰撞事件交集概率为 \(k^{-2}\)，故余量如上。其余 \(j\) 由 \(2^{-j}\) 的尾和控制。乘 \(2^{-j}\) 求和即得 (9)。

写 \(q_i=Q_i/\binom{k+1}i\)。当 \(c\) 在一的固定小邻域内时，用 (9) 及[三以上字母尾估计](row-moment-obstruction.md#所有比例共用的尺度)，有
\[
 \begin{aligned}
 p_{m+\nu}&=1+2^\nu c\left(1-\frac Gk-\frac{\nu}{4dk}\right)
                        +O(k^{-2}),\\
 q_{m+\nu}&=1+2^\nu c\left(1-\frac Gk-\frac{\nu-\vartheta}{4dk}\right)
                        +O(k^{-2}).
 \end{aligned}
\]
第一行对存在的 \(\nu=-1,0,1\) 使用，第二行取 \(\nu=0,1\)。\(m=k\) 时 \(q_{k+1}=Jp_k\) 也满足第二行。于是
\[
 \begin{aligned}
 p_m q_m-\tfrac89\frac m{m+1}p_{m-1}q_{m+1}
  ={}&\frac{(1-c)^2}{9}
   +\frac8{9(m+1)}(1+c/2)(1+2c)\\
   &+\frac{2-\vartheta}{6dk}
        +O\left(\frac{|1-c|}{k}+\frac1{k(m+1)}+\frac1{k^2}\right).
 \end{aligned}
\tag{10}
\]
其中 \(G\) 的一级贡献在 \(c=1\) 抵消。沿任何 \(m\to\infty,\ c\to1\) 的序列，余量为 \(o(1/k)\)，第三项至少为 \(2/(9k)\)。故左侧严格正。这与任何 \(C_{k,m}(x)\ge9/8\) 的无穷序列矛盾，证明 (1)。∎

## 为什么允许改变行列式权重

对任意 \(\alpha>0\)，在 \(Q_m\) 的根处都有 \(K_\alpha=-\alpha P_{m-1}Q_{m+1}\)，故[行间交错判据](row-moment-obstruction.md#一个直接的行间交错判据)不变。此外，只要当前各列依次严格交错，若 \(K_\alpha\ge0\) 在整条实轴成立，则对任意公共微分算子
\(\mathcal L=a(y)+b(y)\partial_y\)，其中 \(a,b\) 为实多项式，有
\[
      (\mathcal LP_m)(\mathcal LQ_m)
              -\alpha(\mathcal LP_{m-1})(\mathcal LQ_{m+1})\ge0
\tag{11}
\]
在整条实轴成立。这里是对四个已构成的多项式施加同一算子。

确实，记 \(A=P_{m-1},\ R=P_m/A,\ B=Q_m/A,\ K=K_\alpha/A^2\)。则 \(R,B\) 都有严格正的一次项斜率和负的实极点留数。将 \(K_\alpha\) 写成共轭多项式的乘积，得 \(K=|h|^2\)，\(h\) 的极点至多简单，线性部分的斜率模平方至多为 \(R,B\) 斜率之积，因为 \(Q_{m+1}/A\) 的二次首项为正。而 \(Q_{m+1}/A\) 在有限处至多有简单极点，故 \(h\) 在每个极点的留数模平方恰为 \(R,B\) 相应留数之积。于是由 Cauchy–Schwarz 不等式，\(|h'|^2\le R'B'\)。令 \(\ell=a+bA'/A\)，将 (11) 左侧除以 \(A^2\)，所得为
\[
     \ell^2 K+\ell b K'+b^2R'B'
      =|\ell h+bh'|^2+b^2(R'B'-|h'|^2)\ge0 .
\]
极点处用连续性即可。这个传递只用到一次公共求导，对构造下一秩时新引入的加法仍需独立论证。
