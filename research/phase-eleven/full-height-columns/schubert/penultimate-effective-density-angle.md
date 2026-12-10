# 角向误差与倒数第二行的有效秩界

**定理。** 令 \(N=n-2\)，固定 \(m\) 个高度 \(n-2\) 的列，\(1\le m\le N\)。若 \(m^3\ge 8\,000\,000 N^2\)，则这个指定选列集的 gamma 贡献除以 \(y\) 后严格交错空板 gamma。给定 \(m\ge\delta N\)，一个显式秩阈值是 \(n\ge2+\lceil8\,000\,000\,\delta^{-3}\rceil\)。同类贡献取任意非负混合，加入空板及含满高列的任意非负选列贡献，所得 \(Z\) 多项式具有 \(n\) 个简单负根。

该条件可与[先前的 \(m^5\) 有效界](penultimate-effective-density.md)并用。改进来自正 Jacobi 节点离 \(x=1\) 越远时，正时刻展开的前段误差衰减越快。

## 带角向权的耦合

保留[先前归一与记号](penultimate-effective-density.md#归一后的极限和)。\(\varepsilon=m/N,\ X=x^2,\ \tau=1-\varepsilon\)，\(F_{N,p}(X)\) 是精确归一值，其极限为 \(\Phi(\tau,X)\)。仍令 \(L_0=\lfloor N/4\rfloor\)，只改进 \(j\le L_0\) 的前段。置
\[
                 \rho=\max(x,1/2),\qquad b=(1+\rho)/2 .
\]
于是 \(b\ge3/4\)，且 \(1-b\ge(1-X)/4\)。

前段的[反向递推估计](penultimate-effective-density.md#前段的有限误差)在 \(q\ge1\) 实际给 \(|B_q-B_q^\infty|\le 6(q+2)^2 x^{q-1}/N\)，因为两项的公式都有因子 \(x^{q-1}\)。所以对全部 \(0\le q\le L_0+1\) 有 \(|B_q-B_q^\infty|\le12(q+2)^2\rho^q/N\)。同样，对 \(q\ge0\)
\[
       |B_{q+1}^\infty-B_q^\infty|\le3\rho^q,\qquad
                     |B_q^\infty|\le2(q+2)\rho^q .
\]
其中 \(q=0\) 用 \(B_0^\infty=2,\ B_1^\infty=4X-1\) 直接核对。

耦合 \(Q_{j,M}\) 与 \(Y_j\sim\mathrm{Binomial}(j,1/2)\)，\(M=N,N-1\)。以独立的 \(U_i\sim{\rm Uniform}(0,1)\) 生成两套增量 \(K_i,I_i\)，其中 \(I_i=\mathbf1_{\{U_i\le1/2\}}\)，而 \(K_i\) 的阈值是近满转移式中的 \(1/2+(i-q)/[2(M-i)]\)。因此 \(K_i\ge I_i\)。错配时 \(I_i=0\)，且 \(U_i\) 必须落在确定区间 \(\mathcal I_i=(1/2,1/2+i/[2(M-i)]]\)。逐步有
\[
 \mathbf1_{\{K_i>I_i\}}\rho^{Y_j}
       \le \mathbf1_{\{U_i\in\mathcal I_i\}}
                           \rho^{\sum_{\ell\ne i}I_\ell}.
\]
右边两个因子独立，其期望为 \(i b^{j-1}/[2(M-i)]\)。对 \(i\) 求和得
\[
 \mathbb E\bigl[(Q_{j,M}-Y_j)\rho^{Y_j}\bigr]
       \le b^{j-1}\sum_{i=0}^{j-1}\frac{i}{2(M-i)}
       \le \frac{j(j-1)b^{j-1}}{3N}.
\]
从 \(B^\infty_{Y_j+k}\) 逐项走到 \(B^\infty_{Q_{j,M}+k}\)，其中 \(k=0,1\)，每步绝对量至多 \(3\rho^{Y_j}\)。前述权重估计给
\[
 \left|\mathbb E B_{Q_{j,M}+k}-\mathbb E B^\infty_{Y_j+k}\right|
          \le\frac{14(j+3)^2 b^j}{N},
   \qquad
       \left|\mathbb E B^\infty_{Y_j+k}\right|\le2(j+3)b^j.
\tag{1}
\]

## 有效阈值

令 \(\sigma=1-\varepsilon/2\)、\(r_0=\sigma b\)。用 (1) 和[下降阶乘权差界](penultimate-effective-density.md#前段的有限误差)，两个秩的前段误差之和至多
\[
 \begin{aligned}
 &\frac{28}{N}\sum_{j\ge0}(j+1)(j+3)^2r_0^j\\
 &\quad +\frac{16}{3N}\sum_{j\ge1}(j+1)(j+3)
         \left(j+\frac{\varepsilon j(j-1)}2\right) r_0^{j-1}
   \ \le \frac{455}{N(1-r_0)^4}.
 \end{aligned}
\]
与先前的几何级数估计相同，第一和至多 \(9/(1-r_0)^4\)，第二和至多 \(8/(1-r_0)^4+15\varepsilon/(1-r_0)^5\)。这里用 \(\varepsilon\le2(1-r_0)\)。由
\[
 1-r_0=(1-\sigma)+\sigma(1-b)
       \ge\frac{\varepsilon}{2}+
                  (1-\varepsilon/2)\frac{1-X}{4}
       \ge\frac{\varepsilon+1-X}{4}
\]
可得前段绝对误差至多
\[
                         \frac{116480}{N(\varepsilon+1-X)^4}.
\tag{2}
\]

在[自由极限的有理式](penultimate-effective-density.md#归一后的极限和)中，置 \(s=\tau/(2-\tau)\)，\(D=1-X+X(1-s)^2\)，\(K=(1+s^2)/(1+s)\)。其分子为 \( (1-s)[(1+2s)D/(1+s)+2KX(2-s)]\)。方括号至少为 \(D+X\ge1\)，因为两项的乘子都至少为一。又 \(1-s\ge\varepsilon\)，所以
\[
                    \Phi(\tau,X)\ge\frac{\varepsilon}{D^2}
                           \ge\frac{\varepsilon}{(1-X+4\varepsilon^2)^2}.
\]
令 \(H=\varepsilon+1-X\)。由 \(1-X+4\varepsilon^2\le4H\)，式 (2) 除以 \(\Phi\) 至多 \(1\,863\,680/(N\varepsilon H^2)\le1\,863\,680/(N\varepsilon^3)\)。在定理条件下，这只占 \(\Phi\) 的不到四分之一。

[先前证书](penultimate-effective-density.md#后段的绝对界)给后段误差绝对值至多 \(25n^6\varepsilon^{-1}e^{-m/8}\)。此时 \(m\ge8\,000\,000,\ n\le2m^{3/2},\ \varepsilon^{-1}\le m^{1/2}\)，因此 \(100n^6/\varepsilon^2\le6400m^{10}<e^{m/8}\)。最后一步由 \(e^{m/8}\ge(m/8)^{20}/20!\) 即得。因 \(D\le1\)，后段误差小于 \(\varepsilon/4\le\Phi/4\)。所以 \(F_{N,p}>\Phi/2>0\) 在每个实际 Jacobi 正节点成立，空板逐个开隙的严格交错随之成立。∎
