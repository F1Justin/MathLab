# 倒数第二行选列的外端节点带

**定理。** 设 \(N=n-2\)，固定 \(32\le m\le N\) 个高度为 \(n-2\) 的列。任一空板正 Jacobi 节点 \(x\) 若满足
\[
                         \sqrt{1-x^2}\le \frac{m}{18N},
\tag{1}
\]
则该指定列集的剥离 gamma 贡献在相应空板根处严格向外。特别地，\(m\ge72\) 时首个正节点必被覆盖，选列比例 \(m/N\) 可趋于零。

证明用带符号反向转移的正下降阶乘矩和 Jacobi 反向行的正 Newton 差。两项性质对全部合法选择规模成立。[带符号层展开](penultimate-third-selection.md#带符号层的归一)

## 带符号层的矩

对于 \(0\le j\le M\)，令 \(P_{j,M}(z)=\sum_q v_{j,M}(q)z^q\)，其中 \(\mathbf v_{j,M}\) 是正时刻展开的反向转移。写
\[
                {\cal K}=\frac{M(1+z)+z(1-z)\partial_z}{2}.
\]
由转移式直接读出 \(P_{j+1,M}=({\cal K}-j)P_{j,M}/(M-j)\)，起点 \(P_{0,M}=1\)。\({\cal K}\) 在 \(z^q(1-z)^{M-q}\) 上的特征值为 \((M+q)/2\)。故
\[
 \binom Mj P_{j,M}(z)
     =[w^j](1+w)^{M/2}\bigl(1-z+z\sqrt{1+w}\bigr)^M.
\]
取 \(z=1+s\) 并在系数提取中作 \(w=v/(1-v)\)，得到
\[
 \binom Mj P_{j,M}(1+s)
     =[v^j](1-v)^{-(M-j+1)}
                   \bigl[1+s(1-\sqrt{1-v})\bigr]^M .
\tag{2}
\]
因此对 \(0\le\ell\le j\)，
\[
 2^{-\ell}\binom j\ell\ \le\
      \sum_q v_{j,M}(q)\binom q\ell\ \le\ \binom j\ell .
\tag{3}
\]
事实上式 (2) 中 \(s^\ell\) 的系数取决于 \((1-\sqrt{1-v})^\ell\)。该级数从 \(v^\ell/2^\ell\) 开始，系数非负且总和一。保留首项给下界。由于 \((1-v)^{-(M-j+1)}\) 的系数递增，按总和一把各项移到最低次给上界。两界中出现的相同二项式化简是 \(\binom M\ell\binom{M-\ell}{j-\ell}/\binom Mj=\binom j\ell\)。

## Jacobi 反向行的 Newton 差

设 \(X=x^2\)，并用[反向递推](penultimate-half-selection.md#九层前缀)定义多项式 \(B_q(X)\)，对任意 \(X\) 采用同一递推。在实际节点处它等于 \(x^q A_{N-q}(x)/(xA_{N+1}(x))\)。令 \(D_q=B_{q+1}-B_q\)。由递推，
\[
 D_q=(X-1)B_q+X\left(1+\frac3{N-q}\right)D_{q-1}.
\tag{4}
\]
起点 \(B_0=(2N+5)/(N+1)>0\) 与 \(D_0\) 都是 \(h=X-1\) 的非负系数多项式，而且 \(D_0(1)=(1+3/N)(B_0-1)\ge1\)，此处 \(D_0(1)\) 表示 \(X=1\) 的值。故 (4) 给所有 \(B_q,D_q\) 的系数非负。

对 \(q\) 再取前向差。由
\[
  \Delta D_q=hB_{q+1}+
                 \left[h+\frac{3(1+h)}{N-q-1}\right]D_q
\]
可归纳证明，\(\Delta^\ell B_q\) 与 \(\Delta^\ell D_q\) 在定义范围内均为 \(h\) 的非负系数多项式。方括号的全部 \(q\) 差非负，因为 \(1/(N-q-1)=\int_0^1t^{N-q-2}\,dt\)。离散乘积法则保留非负系数，而 \(\Delta^\ell B=\Delta^{\ell-1}D\) 对 \(\ell\ge1\)。

当 \(0\le X\le1\)，交替代入 \(h=X-1\) 与 \(h=1-X\) 得
\[
 \big|\Delta^\ell B_k(X)-\Delta^\ell B_k(1)\big|
       \le \Delta^\ell B_k(2-X)-\Delta^\ell B_k(1).
\]
将 \(q\mapsto B_{q+k}\) 展开于 Newton 基 \(\binom q\ell\)，并用 (3)，对 \(k=0,1\) 得
\[
 \left|\sum_q v_{j,M}(q)\big[B_{q+k}(X)-B_{q+k}(1)\big]\right|
                     \le B_{j+k}(2-X)-B_{j+k}(1).
\tag{5}
\]
这条界不含带符号转移的总变差。

## 实际节点的误差界

记 \(u=\sqrt{1-X}\)，\(x'=\sqrt{2-X}=\cosh\beta\)，其中 \(0\le\beta\le u\)。保留
\[
                      R_q=\frac{(N+2)(N+3)}{(N-q+1)(N-q+2)} .
\]
反向 Gegenbauer 坐标从 \(w_{-1}=0,w_0=1\) 开始，其递推在 \(x'\ge1\) 时满足
\[
 w_{i+1}-w_i=\alpha_i(w_i-w_{i-1})+
                         (1+\alpha_i)(x'-1)w_i,\qquad 0<\alpha_i\le1.
\]
把所有 \(\alpha_i\) 取为一，就得到第二类 Chebyshev \(U_i(x')\)。由这两条正递推逐项比较，可知 \(w_i\) 在 \(x'-1\) 的系数不超过 \(U_i\)。对 \(q\ge1\)，有 \(B_q(2-X)=R_q x'^{q-1}w_{q+1}(x')\)。丢去常数项后，
\[
  0\le B_q(2-X)-B_q(1)
    \le R_q\big[x'^{q-1} U_{q+1}(x')-(q+2)\big]
    \le 2 R_q q^2(q+2)u^2 e^{2qu}.
\tag{6}
\]
最后一步用 \(U_{q+1}(\cosh\beta)=\sum_{l=0}^{q+1}e^{(q+1-2l)\beta}\)。与 \(x'^{q-1}\) 相乘后，除以 \(q+2\) 是 \(e^{\beta V}\) 对一个对称且 \(|V|\le2q\) 的有限分布的均值。因此可用 \(\cosh(2q\beta)-1\le2q^2\beta^2 e^{2q\beta}\)。在 \(q=0\) 时差为零。

记 \(p=N-m,\ \varepsilon=m/N,\ \omega_j^M=p^{\underline j}/M^{\underline j}\)。令 \(F(X)=\sum_j J_j\) 为[归一层和](penultimate-third-selection.md#带符号层的归一)，在 Jacobi 节点上等于 \(x^N S_{n,m}/[\binom Nm\,xA_{N+1}(x)]\)。在 \(X=1\)，(3) 和正 Newton 差给 \(\sum_q v_{j,M}(q) B_q(1)\ge2+j/2\)，移位的第二秩项也非负。故
\[
              F(1)\ge\sum_{j\ge0}\binom{j+2}{2}\omega_j^N
                       =\frac{\binom{N+3}{m+3}}{\binom Nm}.
\tag{7}
\]
等号部分是二项式卷积。

对误差可用 \(\omega_j^{N-1}\ge\omega_j^N\) 并吸收 \(R_{j+1}\) 的两个因子。具体地，以 \(A=N-3,\ B=m-3\) 记
\[
 R_{j+1}\omega_j^{N-1}
   \le \frac{(N+2)(N+3)}{(N-1)(N-2)}
                         \frac{\binom{A-j}{B}}{\binom AB}.
\tag{8}
\]
这是将 \(\omega_j^{N-1}\) 写成 \((N-j-1)^{\underline{m-1}}/(N-1)^{\underline{m-1}}\)，再消去前两个下降因子。把 (5)–(8) 代入层和，用
\[
 (j+1)^3(j+3)\le24\binom{j+4}{4},\qquad d=e^{2u}-1 .
\]
展开 \(e^{2uj}=(1+d)^j\)，并使用卷积
\[
 \sum_{j\ge k}\binom{j+4}{4}\binom jk\binom{A-j}{B}
               =\binom{k+4}{4}\binom{A+5}{B+k+5}.
\]
右侧第二个二项式相对 \(\binom{A+5}{B+5}\) 的比至多 \(\varepsilon^{-k}\)。因此当 \(d<\varepsilon\)，
\[
 \frac{|F(X)-F(1)|}{F(1)}
 \le48(1+\varepsilon)\left(\frac u\varepsilon\right)^2
     e^{2u}\left(1+\frac2N\right)
       \frac{m(m+3)}{(m-1)(m-2)}
             (1-d/\varepsilon)^{-5}.
\tag{9}
\]

在 (1) 下，\(2u\le\varepsilon/9\)，所以 \(e^{2u}\le9/8\) 且 \(d/\varepsilon\le1/8\)。当 \(m\ge32\)，(9) 中纯秩因子 \((1+2/N)m(m+3)/[(m-1)(m-2)]<13/10\)。即使把 \(1+\varepsilon\) 放大为二，(9) 仍至多 \(212992/252105<1\)。所以 \(F(X)>0\)。归一分母在根处与空板 gamma 导数同号，故所需向外符号严格成立。

最后，[同序节点比较](../../../phase-nine/schubert/sturm-transfer.md#same-index-spectral-comparison)及 \(c_1<4\) 给首节点 \(u<4/N\)。所以 \(m\ge72\) 时它必满足 (1)。∎
