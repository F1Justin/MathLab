# 满高板非空项至少选中 ⌊n/2⌋ 列时的全秩行间严格交错

**定理。** 给秩 \(n\ge3\) 的满高板追加一行，允许任意若干列延长，列数没有上限。空集权为一，每个非空选列集可独立赋任意有限非负权，同一集合的所有合法放置在两秩间共享该权。假设获正权的非空集合大小均至少为 \(\lfloor n/2\rfloor\)。则
\[
          Z_n\ \text{严格交错}\ Z_{n+1},\qquad
          \frac{Z_{n+1}-(1+t)Z_n}{t}\ \text{严格交错}\ Z_n.
\]
三个多项式分别有 \(n,n+1,n-1\) 个简单负根。更一般地，指定集合在使用新行时的权可单独乘任意 \(\delta\in[0,1]\)。

条件约束的是选中的列数。它容许任意大的选列集支持和任意多种大小同时出现。一般单位权棋盘还含选列数很小的项。

## 旧行根上需要的符号

用 \(x=(1+t)/(1-t)\)、\(z=1-x^2\)、\(v=-z/4\)，秩 \(s\) 的齐次式为 \(Z_s(t)/(1-t)^s\)。等价地，Motzkin 路径的横步权为 \(x\)，上步权为 \(v\)。记空板为 \(A_s=P_s^{(1,1)}(x)/(s+1)\)，满高指定 \(m\) 列的贡献为 \(F_{s,m}=vD_{s,m}\)（\(m\ge1\)），不可行时取零。下文的 \(D\) 是剥离上步权的齐次式。写 \(E=A_{n-1}\)，令
\[
 R_j=\binom n{j+1} E-F_{n-1,j+1},\qquad R_{-1}=0.
\]
[行差公式](full-height-row-difference.md)给出旧行、新行及行差的齐次式
\[
 L=A_n+v\sum a_m D_{n,m},\qquad
 L_+=xL+vB,\qquad
 B=R_0+\sum a_m(R_m+\delta_m R_{m-1}).
 \tag{1}
\]
权已按大小合并，\(\delta_m\) 为加权平均。实际延长时，集合含延长列对应一，否则为零。大小 \(n\) 只在新行可能有贡献，且 \(R_n=0,\ R_{n-1}=E\)。更大的集合均无贡献。

在 \(L\) 的任一正根 \(x\) 上，令
\[
 r=A_n/E,\qquad p=A_{n-2}/E.
\]
则 \(E\ne0\)，且
\[
 0\le r\le\frac{2n+1}{n+2}x<2x,\qquad
 p=x+\frac{n+2}{n-1}(x-r)\ge0 .
 \tag{2}
\]
事实上，按[满高共同根隙](full-height-gamma-interlacing.md)及[选列根序](full-height-root-monotonicity.md)，从小到大看正根，\(L\) 的各根都从 \(A_n\) 的对应正根向右移动或留在原位，且最远以 \(D_{n,n-1}=A_{n-2}\) 的对应正根为界，最右一个以上端点一为界。此说法也可在每个根隙中对加权和直接判号，因为所有剥离项的根都不晚于 \(A_{n-2}\) 的根。变换 \(y=-z/(4x^2)\) 在正半段递增。由相邻 Jacobi 行的交错，在 \(A_n\) 的相邻正根之间恰有一个 \(E\) 的根。由三项递推
\[
      (j+3)A_{j+1}=(2j+3)xA_j-jA_{j-1},
\]
在左端 \(A_{n-2}\) 与 \(E\) 同号，到了 \(E\) 根处 \(A_{n-2}\) 与 \(A_n\) 异号。因此 \(A_{n-2}\) 的根先于 \(E\) 的根，给出 (2)。最右段三者同号，取到 \(A_n\) 根时允许 \(r=0\)。这也说明 \(E\) 严格交错 \(L\)，负根按奇偶性反射，奇秩中点由奇偶性决定。

第一时刻强制为正的路径给 \(R_0=[w^{n-1}]M^2=n A_{n-1}^{(2)}=4A_n'/(n+3)\)，其中 \(M=\sum A_j w^j\)，上标二指参数为 \((2,2)\) 且在一处归一的 Jacobi 多项式。[系数公式](two-full-columns-row-extension.md#full-column-summation-and-the-last-row)和[导数恒等式](penultimate-near-maximal-selection.md#按正时刻数展开)遂给
\[
 \frac{R_0}E=\frac{4n(1-xr)}{(n+3)z},\qquad
 \sum a_m D_{n,m}/E=4r/z .
\]
若 \(xr\le1\)，置 \(\kappa=0\)。否则置
\[
               \kappa=\frac{n}{n+3}\left(x-\frac1r\right).
\]
把负的 \(R_0/E\) 分摊到每个选列项。下面证明，对 \(\lfloor n/2\rfloor\le m\le n-1\)，
\[
 \boxed{\quad
 \frac{R_m-\kappa D_{n,m}}{\binom n{m+1} E}>\frac1{32},
 \qquad
 \frac{R_{m-1}}{\binom n m E}>\frac18 .
 \quad}
 \tag{3}
\]
这保证 \(B/E>0\)。若仅有空集及旧行不可行的集合，直接用 \(r=0\) 即可。

## 向低秩递推的界

令 \(u_j=A_{n-1-j}/E,\ b_j=xu_j-u_{j-1}\)，其中 \(u_{-1}=r\)。记
\[
 T_j=\frac{n+2-j}{n-1-j},\qquad
 H_j=\frac{\binom{n+2}3}{\binom{n+2-j}3}.
\]
由递推，对 \(0\le j\le n-2\)，
\[
 u_{j+1}=xu_j+T_j b_j,\qquad b_{j+1}=-z u_j+xT_j b_j,\qquad
 zu_{j+1}^2+b_{j+1}^2=zu_j^2+T_j^2 b_j^2 .
\]
(2) 给 \(z+(x-r)^2\le1\)，故
\[
        \sqrt z\,|u_j|\le H_j,\qquad |b_j|\le H_j .
 \tag{4}
\]
当 \(xr>1\) 时 \(x^2>1/2,\ b_0<0,\ 0\le p\le x\)，进而 \(b_1,b_2\le0\)。于是 \(u_1=p,\ u_2,u_3\le p\)（只取存在的下标）。再往后每步的正部至多增加 \(H_{j+1}\)。又
\[
 (x-1/r)p\le (1-1/r)(2-r)\le 3-2\sqrt2<7/40,\qquad
 x-1/r<1/2 .
\]
因此
\[
   \kappa u_{j+1}\le\frac{n}{n+3}
       \left(\frac7{40}+\frac{(j-2)_+}{2}H_{j+1}\right).
 \tag{5}
\]

## 非负核展开

写 \(C=xw+vw^2 M\) 计一个回返块。路径有 \(\ell\) 个块时有 \(s-\ell\) 个正内部时刻。因 \(C^2=(1+xw)C-xw-vw^2\)，置
\[
 \sum_{\ell\ge1} U_{\ell-1}(w) q^{\ell-1}
   =\frac1{(1-q)(1-qxw)+vq^2w^2},\qquad
 Q_{\ell,j}=[w^j]U_{\ell-1}(w).
\]
二次递推给 \(C^\ell-U_{\ell-1} C\) 为次数至多 \(\ell\) 的多项式。由此对 \(m\ge1\)
\[
 D_{s,m}=\sum_{\ell=1}^{s-m}\binom{s-\ell}m
                   \sum_{j=0}^{\ell-1} Q_{\ell,j} A_{s-2-j},
 \qquad
 Q_{\ell,j}=\sum_{a=0}^{\lfloor j/2\rfloor}
       \binom{j-a}a\binom{\ell-1-j+a}a x^{j-2a}(z/4)^a .
 \tag{6}
\]
这里每一项皆有非负核。特别地在 \(q=1/2\) 取系数，得到
\[
             \sum_{\ell\ge1} 2^{1-\ell}Q_{\ell,j}\le 2^{1-j}.
 \tag{7}
\]
确实，左边为 \(2^{1-j}[w^j](1-xw-zw^2/2)^{-1}\)。后一个系数至多一，因为 \(x+z/2\le1\)。所以再对 \(j\) 求和至多为四，乘 \((j-2)_+\) 后求和至多为一。

## 所有秩的估计

先取 \(n\ge21\)，令 \(k=n-1-m\le(n-1)/2\)，下降阶乘写为 \((a)_{\underline j}\)。使用
\[
 \frac{H_\ell}{(n)_{\underline\ell}}
 \le \frac1{(n-3)_{\underline\ell}}
\]
（逐因子用 \((n+2-j)(n-3-j)\le(n-j)(n-1-j)\)）。在 (6) 中取 \(s=n-1\)，对 \(R_m/E\) 的误差项用 (4)。除以 \(\binom n{m+1}\) 后，核前的因子至多为
\[
 \frac{\sqrt z}{4}
 \frac{(k)_{\underline{\ell+1}}}{(n-3)_{\underline{\ell+1}}}
 \le \frac{\sqrt z}{4}\,2^{-\ell-1}\frac{n-1}{n-4}.
\]
末步只需保留前两个超过 \(1/2\) 的因子。对 \(R_{m-1}\) 将 \(k\) 换成 \(k+1\)，最多前四个因子超过 \(1/2\)。由 (7)，
\[
 \left|1-\frac{R_m}{\binom n{m+1} E}\right|
 \le\frac{\sqrt z}4\frac{n-1}{n-4},\qquad
 \left|1-\frac{R_{m-1}}{\binom n m E}\right|
 \le\frac{\sqrt z}4\frac{(n+1)(n-1)}{(n-4)(n-6)} .
 \tag{8}
\]
若 \(\kappa=0\)，已得 (3)。否则 \(\sqrt z<5/7\)。

在 (6) 中取 \(s=n\)，用 (5)。令 \(q_0=k/(n-1)\le1/2\)。常数 \(7/40\) 项的核因子满足
\[
       \frac{m+1}{n+3}\,
       \frac{(k)_{\underline{\ell-1}}}{(n-1)_{\underline{\ell-1}}}
       \le (1-q_0)q_0^{\ell-1}.
\]
将 (7) 的证明中的 \(1/2\) 换为 \(q_0\)，由 \(x+z/(4(1-q_0))\le1\)，核按 \(j,\ell\) 的总和至多为 \(1/(1-q_0)^2\)，而 \((m+1)/(n+3)\le1-q_0\)。所以常数项总贡献至多为 \(7/20\)。

余下项只需 \(\ell\ge4\)。因 \((n-k)(k)_{\underline{\ell-1}}\) 在 \(\ell-1\le k\le(n-1)/2\) 递增，在 \(k=(n-1)/2\) 取界，并将 \(H_{j+1}\) 放大到 \(H_\ell\)，得
\[
 \frac{n}{n+3}\frac{\binom{n-\ell}m}{\binom n{m+1}} H_\ell
 \le\frac12\,H_1\,2^{1-\ell}
                \frac{(n-1)(n-3)}{(n-4)(n-6)} .
\]
事实上，除首因子外，只需对
\((k)_{\underline{\ell-1}}/(n-4)_{\underline{\ell-1}}\)
保留前三个超过 \(1/2\) 的因子。由带 \((j-2)_+\) 的 (7)，
\[
 \frac{\kappa D_{n,m}}{\binom n{m+1} E}
 \le \frac7{20}+\frac14\frac{23}{20}\frac{24}{17}.
\]
(8) 的第一项误差至多为 \((5/28)(20/17)\)。相减后余量大于 \(1/32\)，第二项误差至多为 \(22\cdot20/(4\cdot17\cdot15)<7/8\)，得到 (3)。

对 \(3\le n\le20\)，直接在 (6) 中将 \(x\) 的非负幂放大到一。对 (4) 所界的项用 \(z/4\le1/4\)，对 (5) 所界的项用 \(z/4\le1/8\)，保留精确的二项式和 \(H_j\)。[有限有理数证书](check_half_row_extension.py)逐项求和，(3) 两个左端所得下界的最小值分别为
\[
 \frac{915383559719}{6323917050880}\quad(n=19,m=9),
 \qquad \frac16\quad(n=3,m=1).
\]
运行 `python3 -B check_half_row_extension.py` 即可复核。

回到 (1)。在 \(L\) 的全部正根上 \(B\) 与 \(E\) 同号，负根同理由奇偶性得到。若 \(L\) 有中点根，\(B(0)/E(0)>0\)，因为行差的各路径在中点存活时都只含成对步，空集的强制首步项非零。故 \(B\) 严格交错 \(L\)，而 \(L_+\) 在 \(L\) 的根处与 \(E\) 异号。在 \(x=\pm1\) 处 \(L_+=(\pm1)^{n+1}\)，两端各给一个额外根，得到全部严格交错。用 \(t=(x-1)/(x+1)\) 换回即得定理。∎
