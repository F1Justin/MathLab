# 倒数第二行选列的有效秩界

**定理。** 设 \(n\ge3,\ N=n-2\)，固定 \(m\) 列高为 \(n-2\) 的列，\(1\le m\le N\)。若
\[
                             m^5\ge16000 N^4,
\tag{1}
\]
则该指定列集的 gamma 贡献除以 \(y\) 后严格交错空板 gamma。特别地，对给定 \(0<\delta\le1\)，阈值 \(n\ge2+\lceil16000\delta^{-5}\rceil\) 覆盖所有 \(m\ge\delta(n-2)\)。取这些贡献的任意非负混合，加上含满高列的选列贡献与空板，仍得到 \(n\) 个简单负 \(Z\) 根。

前期的共同秩阈值定理同时覆盖更多短列和更稀疏的选列规模，给出的是存在性阈值。这里的增量是空短掩码下显式的有限秩条件，以及在实际 Jacobi 节点上的统一有限误差。条件 (1) 可与[全秩近满区](penultimate-near-maximal-selection.md)并用。[已有渐近定理](../../../phase-ten/schubert/one-terminal-row.md)

## 归一后的极限和

保留[近满层展开](penultimate-near-maximal-selection.md#按正时刻数展开)中的记号 \(p=N-m,\ \tau=p/N,\ B_q=x^q A_{N-q}/(xA_{N+1})\)，用 \(\varepsilon=1-\tau=m/N\)，并置 \(X=x^2\)。这里 \(x>0\) 是 \(A_n\) 的正根。记
\[
 F_{N,p}(X)=\frac{x^N S_{n,m}(y)}{\binom Nm\,xA_{N+1}(x)} .
\]
我们将证明，对 \(N\ge16,\ m\ge2\)，
\[
 \left|F_{N,p}(X)-\Phi(\tau,X)\right|
      \le \frac{4000}{N\varepsilon^4}
             +\frac{25n^6}{\varepsilon}e^{-m/8},
                 \qquad \Phi(\tau,X)\ge\varepsilon .
\tag{2}
\]

设 \(U_j\) 是第二类 Chebyshev 多项式。反向 Gegenbauer 递推的极限是 \(w_j=U_j(x)\)，因此
\[
 B_0^\infty=2,\qquad B_q^\infty=x^{q-1}U_{q+1}(x)\quad(q\ge1),\qquad
 G(s):=\sum_{q\ge0} B_q^\infty s^q=\frac{2-s}{1-2Xs+Xs^2}.
\]
最后一式用初值 \(B_1^\infty=4X-1\) 和递推 \(B_{q+1}^\infty=2X B_q^\infty-XB_{q-1}^\infty\) 即得。令 \(Y_j\sim\mathrm{Binomial}(j,1/2)\)。近满层展开中第 \(j\) 层的极限为
\[
          (j+1)\tau^j\left[\mathbb E B_{Y_j}^\infty
                      +(1-\tau)\mathbb E B_{Y_j+1}^\infty\right].
\tag{3}
\]
此处 \(|B_q^\infty|\le q+2\)，级数绝对收敛。把 (3) 对 \(j\) 求和，使用 \(\sum_{j\ge q}(j+1)\binom jq v^j=(q+1)v^q/(1-v)^{q+2}\)，得
\[
 \Phi(\tau,X)=(1-\tau/2)^{-2}\bigl[G(s)+(s+1-\tau)G'(s)\bigr],
                                    \qquad s=\frac{\tau}{2-\tau}.
\tag{4}
\]
写 \(D=1-2Xs+Xs^2\)、\(K=s+1-\tau=(1+s^2)/(1+s)\)。大括号通分后的分子为
\[
                   (2-s-K)D+2KX(2-s)(1-s).
\]
有 \(0<D\le1\)，且 \(2-s-K=(1-s)(1+2s)/(1+s)\ge1-s=2\varepsilon/(1+\varepsilon)\ge\varepsilon\)。这给出 (2) 的下界。

## 前段的有限误差

令 \(L=\lfloor N/4\rfloor\)，以下取 \(j\le L\)。记 \(w_i=C_{N+1-i}^{(3/2)}(x)/C_{N+1}^{(3/2)}(x)\) 并置 \(w_{-1}=0\)。[反向能量不等式](penultimate-near-maximal-selection.md#jacobi-节点上的系数和负部)给 \(|w_{i-1}-xw_i|\le1\)。因此把递推写成
\[
 w_{i+1}=2xw_i-w_{i-1}+\frac{w_{i-1}-xw_i}{N+3-i}
\]
并逐步代入，得到对 \(q\le L+1\) 的估计
\[
 |w_{q+1}-U_{q+1}(x)|
  \le\sum_{i=0}^q\frac{|U_{q-i}(x)|}{N+3-i}
  \le\frac{2(q+1)(q+2)}{3N}.
\]
在这个范围，\(1\le R_q\le5/2\) 且 \(R_q-1\le4(q+1)/N\)，由 \(R_q=(N+2)(N+3)/[(N-q+1)(N-q+2)]\) 直接得到。于是
\[
                         |B_q-B_q^\infty|\le\frac{6(q+2)^2}{N}
                          \qquad(0\le q\le L+1).
\tag{5}
\]
其中 \(q=0\) 可直接比较 \(B_0=2+3/(N+1)\)。

令 \(Q_{j,M}\) 为近满证明中 (6) 的 \(j\) 步计数，\(M=N,N-1\)。虽可有 \(p>N/4\)，在前 \(L\) 步此转移仍非负且保持总质量。第 \(i\) 步的增加概率是 \(1/2+(i-q)/[2(M-i)]\)。用同一组独立均匀变量与 \(Y_j\) 耦合，则 \(Q_{j,M}\ge Y_j\)，且 \(\mathbb E(Q_{j,M}-Y_j)\le j(j-1)/(3N)\)。对 \(q\ge1\)，恒等式 \(xU_{q+2}-U_{q+1}=T_{q+3}\) 给 \(|B_{q+1}^\infty-B_q^\infty|\le1\)，\(q=0\) 的差也至多 \(3\)。借助 (5)，对 \(k=0,1\) 可得
\[
              |\mathbb E B_{Q_{j,M}+k}-\mathbb E B_{Y_j+k}^\infty|
                            \le\frac{7(j+3)^2}{N}.
\tag{6}
\]

下降阶乘权 \(\omega^M_j=p^{\underline j}/M^{\underline j}\) 在 \(j>p\) 时为零，可把它写成 \(\prod_{i<j}(p-i)_+/(M-i)\)。当 \(m\ge2\)，每因子和 \(\tau\) 均在 \([0,\sigma]\)，其中 \(\sigma=1-\varepsilon/2\)。因子与 \(\tau\) 的距离至多 \(4(1+\varepsilon i)/(3N)\)，所以
\[
                 |\omega^M_j-\tau^j|
       \le\frac{4}{3N}\left(j+\varepsilon j(j-1)/2\right)\sigma^{j-1}
                   \qquad(1\le j\le L).
\tag{7}
\]
结合 (6)–(7) 与 \(|B^\infty_q|\le q+2\)，前 \(L+1\) 层的两个秩之差合计至多
\[
 \frac{14}{N}\sum_{j\ge0}(j+1)(j+3)^2\sigma^j
 +\frac{8}{3N}\sum_{j\ge1}(j+1)(j+3)
           \left(j+\frac{\varepsilon j(j-1)}2\right)\sigma^{j-1}
 \le \frac{4000}{N\varepsilon^4}.
\tag{8}
\]
具体地，第一和至多 \(9/(1-\sigma)^4\)，第二和至多 \(8/(1-\sigma)^4+15\varepsilon/(1-\sigma)^5\)。这三项可分别用三次、三次、四次连乘的几何级数求和。

## 后段的绝对界

用首回返级数把界延伸到全部时间层。令 \(\mathcal A(z)=\sum_{k\ge0} A_k(x)z^k\)，\(C(z)=1-1/\mathcal A(z)\)。因为
\[
 \mathcal A(z)=\mathbb E\frac1{1-zZ},\qquad
 Z=x+i\sqrt{1-X}\,T
\]
且 \(T\) 服从 \([-1,1]\) 上的标准半圆分布，有 \(|Z|\le1\)，从而 \(\operatorname{Re}\mathcal A(z)>1/2\) 且 \(|C(z)|\le1\) 对 \(|z|<1\) 成立。将全部零高度内部时刻赋权 \(q\) 得 \(C/(1-qC)\)。故秩 \(k\) 恰有 \(j\) 个零高度内部时刻的原始系数为 \([z^k]C^{j+1}\)，Cauchy 界给其绝对值至多一。[终端回返生成式](../../../phase-ten/schubert/terminal-deficits.md)

在节点 \(x\) 处，记 \(\widetilde y=(X-1)/4=x^2y\)。保持近满层展开的两秩分组，第 \(j\) 层为
\[
    \frac{\omega^N_j[z^n]C^{j+1}
        +(\omega^N_j-\omega^N_{j+1})x[z^{n-1}]C^{j+1}}
          {\widetilde y\,xA_{n-1}(x)}.
\tag{9}
\]
第二个权重由 \(\binom{N-1-j}{m-1}=\binom{N-j}{m}-\binom{N-j-1}{m}\) 得到。由于 \(0\le\omega^N_j-\omega^N_{j+1}\le\omega^N_j\le\tau^j\)，分子绝对值至多 \(2\tau^j\)。归一分母满足
\[
           |\widetilde y\,xA_{n-1}(x)|\ge \frac1{8n^6} .
\tag{10}
\]
为核对 (10)，在 \(A_n=0\) 时，Christoffel–Darboux 和 \(A_0=1\) 给
\[
 |A_{n-1}(x)|^2\ge \frac{6(1-X)}{n^2(n+1)(n+2)}.
\]
这里使用权 \(1-x^2\) 下的平方范数 \(h_k=4/[(k+1)(k+2)(k+3/2)]\)，以及 \((1-X)A_n'=nA_{n-1}\)。半圆表示给 \(\max_{[-1,1]}|A_n|\le1\)，由 Markov 不等式得 \(1-X\ge n^{-2}\)。另令 \(\theta=\arccos x\)。\(v(\theta)=(\sin\theta)^{3/2}A_n(\cos\theta)\) 满足
\[
 v''+\left((n+3/2)^2-\frac{3}{4\sin^2\theta}\right)v=0 .
\]
在中心 \(\theta=\pi/2\)，按奇偶性 \(v\) 或 \(v'\) 为零。乘 \(v\) 在节点至中心积分，应用该区间的一端 Dirichlet Poincaré 界，得 \(\pi/2-\theta\ge\pi/[2(n+3/2)]\)，故 \(x\ge1/(2n)\)。这三式给出 (10)。[Gegenbauer 范数](https://dlmf.nist.gov/18.3#T1) · [实际节点的微分方程](../../../phase-nine/schubert/sturm-transfer.md#same-index-spectral-comparison)

实际层在 \(j>L\) 的绝对和至多 \(16n^6\tau^{L+1}/\varepsilon\le16n^6 e^{-m/4}/\varepsilon\)。极限层在同段的绝对和至多
\[
   \sum_{j>L}2(j+1)(j+3)\tau^j
       \le(\sqrt{\tau})^{L+1}\frac{48}{\varepsilon^3}
       \le\frac{48}{\varepsilon^3}e^{-m/8}.
\]
因 \(N\ge16\) 且 \(\varepsilon\ge1/N\)，两者合计至多 \(25n^6 e^{-m/8}/\varepsilon\)。这完成 (2)。

## 代入有效阈值

由 (1)，\(N\varepsilon^5\ge16000\)，故 (8) 至多 \(\varepsilon/4\)。同一条件给 \(m\ge16000\)、\(n\le2m^{5/4}\)、\(\varepsilon^{-1}\le m^{1/4}\)。于是 \(100n^6/\varepsilon^2\le6400m^8<e^{m/8}\)，最后一个不等式可由 \(e^{m/8}\ge(m/8)^{16}/16!\) 与 \(250^8>6400\cdot16!\) 直接核对。式 (2) 给 \(F_{N,p}\ge\varepsilon/2>0\)。在所有正 Jacobi 节点上，归一分母的符号都与空板 gamma 的导数同向。由逐个开隙的符号计数得到严格交错，非负混合及 \(Z\) 根的结论随之成立。∎
