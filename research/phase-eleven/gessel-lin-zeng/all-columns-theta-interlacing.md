# 全参数等权列在原点端的严格交错

**定理。** 固定 \(D>\pi^2\)。当 \(k\) 充分大时，以下结论对同一行的所有删除数 \(0\le i\le k\) 一致成立。记 \(L_i=2k-i\)，\(J_i=\lfloor\sqrt{L_i\log k/D}\rfloor\)。等权 Jacobi–Stirling 下降多项式 \(A_{k,i}\) 从原点起的前 \(J_i+1\) 个根均为简单负根。按离原点由近到远记作 \(g_{i,1},g_{i,2},\ldots\)。对 \(0\le i<k\) 和 \(1\le j\le J_i\)，有
\[
                         g_{i,j}>g_{i+1,j}>g_{i,j+1}.
\tag{1}
\]
尤其，每对相邻列均有至少 \(\lfloor\sqrt{k\log k/D}\rfloor\) 个严格交错的最右根间隙。删除数和保留数可以同时随 \(k\) 线性增长。

证明沿用前文的 theta 根计数，并新增对标记抽样的统一估计。它同时控制代理尺度的局部变化和相邻删除数的系数比。[任意固定删数](fixed-deletion-adjacent-interlacing.md) · [固定保留数](retained-adjacent-interlacing.md) · [原猜想](https://arxiv.org/pdf/1201.0622#page=17)

## 几何和与有限总体标记

写
\[
 Z_i(n)=\frac{[z^i]\mathrm{JS}(n+k,n;z)}{\binom{k}{i}},\qquad
 \sum_{n\ge1}Z_i(n)x^{n-1}
       =\frac{A_{k,i}(x)}{\binom{k}{i}(1-x)^{3k-i+1}} .
\tag{2}
\]
设 \(\alpha=i/k\)、\(q_\ell=(\ell/n)^2\)、\(b_\ell=n/\ell-1\)，其中 \(1\le\ell<n\)。把小于 \(n\) 的字母重数记作 \(a_\ell\)，余下位置用 \(n\) 补足。由完全齐次式 \(\mathrm{JS}(n+k,n;z)=h_k(\ell(\ell+z):1\le\ell\le n)\)，\(Z_i(n)/n^{L_i}\) 是下式在 \(\sum_\ell a_\ell\le k\) 上的和。
\[
 \prod_{\ell<n}q_\ell^{a_\ell}
       \sum_{r=0}^i A_r^{(i)} e_r(b),\qquad
 A_r^{(i)}=\frac{(i)_r}{(k)_r}.
\tag{3}
\]
这里 \((i)_r\) 是下降阶乘，\(e_r(b)\) 的变量把 \(b_\ell\) 重复 \(a_\ell\) 次。等式来自均匀抽出 \(i\) 个标记位置，并把标记乘积展开为各个 \(b_\ell\) 因子的子集和。给定 \(r\) 个位置同时被抽中的概率正是 \(A_r^{(i)}\)。[Gessel–Lin–Zeng 的对角分母恒等式](https://arxiv.org/pdf/1201.0622#page=5)

令
\[
 c_\ell=\frac{q_\ell b_\ell}{1-q_\ell}=\frac{\ell}{n+\ell},\quad
 B_n(0)=\prod_{\ell<n}(1-q_\ell)^{-1},\quad
 F(\mathbf c,\alpha)=\prod_{\ell<n}(1-\alpha c_\ell)^{-1}.
\]
去掉 (3) 的重数截断所得的精确和为 \(B_n(0)U_i(\mathbf c)\)，其中
\[
 U_i(\mathbf c)=\sum_{r=0}^i A_r^{(i)}h_r(\mathbf c).
\tag{4}
\]
这是将 \(\sum_a\prod q_\ell^{a_\ell}\prod(1+t b_\ell)^{a_\ell}\) 先按 \(\ell\) 求几何和，再取 \(t\) 次数得到的。定义代理
\[
 B_n(\alpha)=B_n(0)F(\mathbf c,\alpha)
   =\frac{n^{n-1}}{(n-1)!}
      \prod_{\ell<n}\bigl(1+(1-\alpha)\ell/n\bigr)^{-1},
 \qquad v_{i,n}=B_n(\alpha)n^{L_i}.
\tag{5}
\]
因为 \(A_r^{(i)}\le\alpha^r\)，对全体 \(n\) 有 \(0<Z_i(n)\le v_{i,n}\)。

考察 \(0<\alpha\le1\)。取独立几何随机量 \(Y_\ell\)，尾比 \(t_\ell=\alpha c_\ell\le1/2\)，并记 \(T=\sum_\ell Y_\ell\)。将这个概率分布用权
\[
 D_i(h)=A_h^{(i)}/\alpha^h\quad(0\le h\le i),\qquad D_i(h)=0\quad(h>i)
\]
再归一化，记得 \(\mathbb E_i\)。此时 \(U_i/F=\mathbb E D_i(T)\)。权函数随 \(h\) 递减，因此 \(T\) 在 \(\mathbb E_i\) 下的一切递增非负矩不超过原几何和。这由独立副本给出的负协方差直接得到。对 \(D_i(h)>0\)，有
\[
 0\le 1-\frac{D_i(h+s)}{D_i(h)}\le \frac{C s(h+s)}{i}\qquad(s\ge1).
\tag{6}
\]
确实，当 \(h<k/2\) 时，单步比为 \((1-h/i)/(1-h/k)\)，而相对亏损至多 \(2h/i\)。当 \(h\ge k/2\) 时，亏损至多一，同样被 \(2h/i\) 控制。对 \(i=k\) 和截断端点也成立。将单步亏损沿 \(s\) 步相加即得 (6)。

几何无记忆性给出
\[
 \Pr_i(Y_\ell\ge s)
        =t_\ell^s\frac{\mathbb E D_i(T+s)}{\mathbb E D_i(T)} .
\]
由 (6)、\(\mathbb E_i T\le C\alpha n\) 以及 \(\sum_{s\ge1}s^2t_\ell^s\le C t_\ell\)，可得
\[
 0\le \frac{t_\ell}{1-t_\ell}-\mathbb E_iY_\ell
          \le \frac{C c_\ell(\alpha n+1)}{k}.
\tag{7}
\]
这对任意至多 \(n\) 个取值于 \([0,1/2]\) 的 \(c_\ell\) 都一致。对 \(i=0\)，取 \(U_0=F=1\) 且 \(Y_\ell=0\)。

令 \(\delta_i(\mathbf c)=\log(U_i/F)\)。其 \(c_\ell\) 导数等于 (7) 两个均值之差除以 \(c_\ell\)，在 \(c_\ell=0\) 以连续方式定义。于是
\[
 -C n^2/k\le\delta_i(\mathbf c)\le0,\qquad
 |\delta_i(\mathbf c(n+1))-\delta_i(\mathbf c(n))|\le C n/k .
\tag{8}
\]
第一个界沿从零到 \(\mathbf c\) 的线段积分。第二个界把 \(\mathbf c(n)\) 补一个零，与 \(\mathbf c(n+1)\) 比较。原有坐标的绝对变化量之和至多 \(1/2\)，新增坐标也至多 \(1/2\)，故直接积分即可。

截断尾可用 \(A_r^{(i)}\le\alpha^r\) 界于 \(B_n(\alpha)\) 乘一个几何尾概率，其各项尾比为 \(q_\ell(1+\alpha b_\ell)\le\ell/n\)。用指数参数 \(1/(2n)\)，得到
\[
 \Pr\Big(\sum a_\ell>k\Big)\le \exp(-k/(2n)+2H_{n-1}).
\]
例如 \(e^{1/(2n)}-1\le2/(3n)\) 对 \(n\ge2\) 成立，每个几何矩因子的对数因此至多 \(2/(n-\ell)\)。\(n=1\) 的尾为零。结合 (8)，在 \(n\le C_0\sqrt{k\log k}\) 内，截断相对无截断和的误差至多 \(\epsilon_k=e^{-c\sqrt{k/\log k}}\)，常数只依赖 \(C_0\)。所以
\[
        Z_i(n)=v_{i,n}\exp(\delta_i(\mathbf c(n)))(1+O(\epsilon_k)).
\tag{9}
\]

## 相邻列的一阶系数比

对 \(i<k\)，有精确差分式
\[
 U_{i+1}-U_i
      =\sum_{r=0}^i \frac{(r+1)A_r^{(i)}}{k-r}h_{r+1}(\mathbf c).
\]
由 \((i+1)_h-(i)_h=h(i)_{h-1}\) 即得。另一方面，
\[
 (r+1)h_{r+1}(\mathbf c)
     =\sum_{\sum y_\ell=r}\mathbf c^{\mathbf y}
                      \sum_\ell(y_\ell+1)c_\ell ,
\]
由同一个 \(r+1\) 次单项式按每个变量的次数计权即可验证。故上述差分式给出
\[
 \frac{U_{i+1}}{U_i}
       =1+\mathbb E_i\frac{\sum_\ell(Y_\ell+1)c_\ell}{k-T}.
\tag{10}
\]
在 \(T\le k/2\) 将分母的倒数替换为 \(1/k\)，误差至多 \(C\mathbb E_i[(T+n)T]/k^2=O(n^2/k^2)\)。在 \(T>k/2\) 使用 \(T\le i<k\)，并用原几何和的固定指数矩 \(e^{O(n)}\) 控制尾部，得到指数小的误差。把分子中的边际均值换成未倾斜的均值，由 (7) 损失 \(O(n^2/k)\)。结合 (9)，对 \(n\le C_0\sqrt{k\log k}\) 有
\[
 \frac{Z_{i+1}(n)}{Z_i(n)}
 =\frac1n\left[1+\frac{G_n(\alpha)}{k}
        +O\left(n^2/k^2+\epsilon_k\right)\right],\qquad
 G_n(\alpha)=\sum_{\ell<n}\frac{c_\ell}{1-\alpha c_\ell}.
\tag{11}
\]
概率法也包括 \(i=0\)，此时 (10) 的 \(T\) 为零。这里 \(0\le G_n(\alpha)\le n\)。将和式写成 \(\sum_{\ell<n} f_\alpha(\ell/n)\)，其中 \(f_\alpha(t)=t/(1+(1-\alpha)t)\)，得 \(|G_{n+1}(\alpha)-G_n(\alpha)|\le C\)，以及
\[
 \left|G_{n+1}(\alpha)/(n+1)-G_n(\alpha)/n\right|\le C/n .
\tag{12}
\]

## 实际尺度与 theta 局部式

固定一列，省去 \(i\) 下标，记
\[
 w_s=Z(s)/Z(s+1),\qquad \widetilde w_s=v_s/v_{s+1},\qquad L=L_i.
\]
令 \(\mu=1-\alpha\)。由 (5) 得
\[
 \log B_{s+1}(\alpha)-\log B_s(\alpha)
       =1-\int_0^1\log(1+\mu t)\,dt+O(1/s)
\tag{13}
\]
对 \(\alpha\in[0,1]\) 统一成立。阶乘部分的连续两项比为 \((1+1/s)^s\)，对剩余乘积用函数 \(\log(1+\mu t)\) 的梯形求和即可得 (13)。由 (8)–(9)，在 \(s+1\le C_0\sqrt{k\log k}\) 时，
\[
                 \log w_s=\log\widetilde w_s+O(s/k+\epsilon_k).
\tag{14}
\]
同时，\(\log \widetilde w_{s+1}-\log\widetilde w_s\ge c L/(s+1)^2\) 在此区间一致成立，因为 \(L\log((s+1)^2/(s(s+2)))\) 是主要增量，而 (13) 只产生 \(O(1/s)\)。对 \(s\ge2j\)，(13) 中有界的乘积增量还给出 \(\log(\widetilde w_s/\widetilde w_j)\ge cL/j\)，只要 \(j\le C_0\sqrt{k\log k}\)。这两个界用于左右截断尾。

取固定小常数 \(c_0>0\)，先考虑 \(j\ge c_0\sqrt k\)，且 \(a=L/j^2\ge D_*/\log k\)，其中 \(\pi^2<D_*<D\) 固定。可以取任意固定的 \(C_0\) 足够大，覆盖所有这里的 \(j\) 和 \(2j+O(1)\)。对 \(|\ell|\le K\log k\)，累加 (13)–(14) 和 \(\log(s/(s+1))\) 的 Taylor 展开，得到
\[
 \log\!\left(\frac{Z(j+\ell)}{Z(j)}w_j^\ell\right)
 =-a\ell(\ell-1)/2+
 O\!\left(\frac{L(1+|\ell|)^3}{j^3}
                  +(1/j+j/k)(1+|\ell|)\right).
\tag{15}
\]
具体地，\((\log(s/(s+1)))'=1/[s(s+1)]\)，在每一步替换为 \(1/j^2\) 所失的量至多为 \(C(1+|s-j|)/j^3\)。表中所有量均对 \(k\le L\le2k\) 一致。

令 \(x=-w_j z\)、\(q=e^{-a}\)，归一化级数与 theta 函数分别为
\[
 \mathcal Z_j(z)=\frac{\sum_{n\ge1}Z(n)x^{n-1}}{Z(j)x^{j-1}},
 \qquad
 \Theta_q(z)=\sum_{\ell\in\mathbb Z}(-1)^\ell q^{\ell(\ell-1)/2}z^\ell .
\]
在所考察的圆和环域上，\(|x|<1\) 对充分大的 \(k\) 一致成立。确实，(13)–(14) 给出 \(\log w_j=L\log(j/(j+1))+O(1)\)，而 \(q^{-3/4}\) 在 \(j\ge c_0\sqrt k\) 上有一致上界。
在 \(q^{3/4}\le |z|\le q^{-3/4}\) 上，(15) 给出两者中央和之差为 \(O(k^{-1/2}(\log k)^C)\)，同样允许乘任意固定次的 \(\ell\)。为控制外部项，若 \(1\le n\le2j\)，代理归一化项由 \(e^{-c a\ell(\ell-1)}\) 控制，\(\ell=n-j\)。改用实际尺度和系数至多乘 \(\exp(Cj^2/k+C(j/k)|\ell|)\)，用到 (8)、(9)、(14) 及全 \(n\) 的 \(Z(n)\le v_n\)。在 \(|\ell|>K\log k\) 上，取固定 \(K\) 足够大后尾和可压到 \(O(k^{-B})\)，其中 \(B\) 可任意固定。若 \(n>2j\)，代理先衰减 \(e^{-c L}\)，此后每步衰减 \(e^{-cL/j}\)。这个尾和可吸收相同的实际尺度因子、环域上的 \(z^\ell\) 以及任意固定幂的 \(j,\ell\)。比较相邻列时，也可吸收 \(e^{n/k}\)，因为 \(\partial_\alpha\log B_n(\alpha)=G_n(\alpha)\le n\)，故 \(v_{i+1,n}\le e^{n/k}v_{i,n}/n\)。

因此，\(\mathcal Z_j-\Theta_q\) 及其一次 \(z\) 导数均为 \(O(k^{-1/2}(\log k)^C)\)。相邻尺度的几何中点给出的边界在 \(z\) 坐标中模长为 \(q^b,q^{-b'}\)，其中 \(1/3\le b,b'\le2/3\)，因为相邻的 \(\log w_j\) 差由 (15) 等于 \(a+o(a)\)。Jacobi 三重积为
\[
 \Theta_q(z)=(1-z)P_q(z),\qquad
 P_q(z)=\prod_{m\ge1}(1-q^m)(1-q^m z)(1-q^m/z).
\]
在两条边界圆上，逐因子估计得 \(|\Theta_q(z)|\ge (1-q^{1/3})^3 P_q(1)\)。又有
\[
 P_q(1)\ge e^{-\pi^2/(2a)}\ge k^{-\beta},
 \qquad \beta=\pi^2/(2D_*)<1/2 .
\]
第一式用 \(\log P_q(1)=-3\sum_{r\ge1}(r(e^{a r}-1))^{-1}\) 即得。[Jacobi 三重积](https://dlmf.nist.gov/17.8.E1)

在两条边界圆上应用辐角原理，上述环域的根数等于 \(\Theta_q\) 在其中的根数，即一个。固定 \(0<\nu<1/2-\beta\)。在 \(|z-1|\le k^{-\nu}\) 内，逐项对 \(P_q\) 作对数求导得 \(|P_q'(z)/P_q(z)|\le C\sum_{m\ge1}q^m/(1-q^m)=O((\log k)^2)\)。同样可将根定位到 \(z=1+O(k^{-\nu})\)，并有 \(\Theta_q'(z)=-(1+o(1))P_q(1)\)。误差在全部参数上一致。唯一根由共轭对称性为实根，因 \(x=-w_j z\) 为负且根数按重数计，故为简单负根。

当 \(j\le2c_0\sqrt k\)，将 \(c_0\) 收小。在 \(x=-w_jz\)、\(|z-1|\le1/10\) 中，第一、第二主项精确归一化为 \(1-z\)。其余模型项从这两项起每步衰减的比例至多 \(\rho\)，其中 \(\rho\) 可随 \(c_0\) 收小。这里用到 (13) 的尺度分离及 \(s\ge2j\) 的全尾界。由 (9)，\(Z(j)\ge v_j/2\)，而 (14) 保证 \(w_j/\widetilde w_j=1+O(j/k)\)，故实际级数的其余项仍由几何和 \(O(\rho)\) 控制。小圆内因此恰有一个简单负根。在 \(|x|=\sqrt{w_jw_{j+1}}\) 上则是第 \(j+1\) 项严格占优，圆内恰有 \(j\) 个根。两种计数在 \(c_0\sqrt k\le j\le2c_0\sqrt k\) 内重叠，锚定了全部根序号。

## 在一列的根上定下一列的符号

设 \(g=g_{i,j}=-w_j z_j\)。比较 \(i+1\) 列时，先减去
\[
            \left(\frac1j+\frac{G_j(\alpha)}{jk}\right)
                                \sum_{n\ge1}Z_i(n)g^{n-1}=0 .
\]
当 \(j\ge c_0\sqrt k\) 时，由 (11)–(12)，\(|\ell|\le K\log k\) 的比较因子满足
\[
 j^2\left[\frac{Z_{i+1}(j+\ell)}{Z_i(j+\ell)}
             -\frac1j-\frac{G_j(\alpha)}{jk}\right]
      =-\ell+O(k^{-1/2}(\log k)^C).
\]
沿用已证明的带权 theta 比较和尾界，在 \(g\) 处将下一列除以 \(Z_i(j)g^{j-1}/j^2\) 后，所得为
\[
                 -z_j\Theta_q'(z_j)+O(k^{-1/2}(\log k)^C)>0 ,
\tag{16}
\]
因为导数主项至少为 \((1+o(1))k^{-\beta}\)。

当 \(j\le2c_0\sqrt k\)，改减 \(1/j\) 乘零值。此时第 \(j+1\) 项的归一化主差为 \(j^2(1/(j+1)-1/j)=-j/(j+1)\)，再乘 \(-z_j\) 就是至少 \(9/20\) 的正数。第 \(j\) 项的贡献为 \(O(c_0^2)\)。在 \(n\le3c_0\sqrt k+O(1)\) 的其余项，使用
\(j^2|1/n-1/j|\le|\ell|(1+|\ell|)\) 及 (11) 的 \(O(j^2/k)\) 误差，以几何尾求和。在 \(n>3c_0\sqrt k+O(1)\) 的项，\(v_{i+1,n}\le e^{n/k}v_{i,n}/n\) 与至少 \(c_0\sqrt k+O(1)\) 步的衰减使尾和为指数小。取足够小的绝对 \(c_0\)，得到与 (16) 同一正号。因此 \(A_{k,i+1}(g_{i,j})\) 的符号为 \((-1)^{j-1}\)。

由 (11)，相邻两列同序尺度的比为 \((j+1)/j\cdot(1+O(j/k))\)。在 \(j\ge c_0\sqrt k\)，它相对于 1 的改变量及根的定位误差都小于相邻尺度之间的 \(\Omega(1/\log k)\) 间距。在小 \(j\) 区间，各相邻尺度之间的比例可取充分大，而同序尺度比有绝对界。故两列根的定位给出 \(g_{i+1,j}>g_{i,j+1}\)，且 \(g_{i+1,j-1}>g_{i,j}>g_{i+1,j+1}\)，其中 \(g_{i+1,0}=0\)。在后一范围中，已知符号 \((-1)^{j-1}\) 和下一列在零处的正值迫使 \(g_{i,j}>g_{i+1,j}\)。这就得到 (1)。对 \(j\le J_i+2\)，\(L_i-1\) 也满足所需的 \(a\ge D_*/\log k\)，所以配对时能使用两列各自的根序号和边界根。

在 \(c_0\sqrt k\le j\le J_i\)，(16) 还给出一致的根位移
\[
                       g_{i,j}-g_{i+1,j}=(1+o(1))\,\frac{|g_{i,j}|}{j}.
\tag{17}
\]
确实，将下一列在 \(g_{i,j}\) 的值用自己的第 \(j\) 项归一化后，(16) 给出 \((1+o(1))P_q(1)/j\)。在两根之间，下一列自己的 \(z\) 导数为 \(-(1+o(1))P_{q'}(1)\)，其中 \(q'=\exp(-(L_i-1)/j^2)\)。两列的 \(P_{q'}(1)/P_q(1)=1+o(1)\)，因为对 \(a\) 的对数导数为 \(O((1-q)^{-3})\)，而 \(a\) 只变动 \(1/j^2\)。用均值定理并乘回下一列的尺度，该尺度是 \((1+o(1))|g_{i,j}|\)，即得 (17)。∎
