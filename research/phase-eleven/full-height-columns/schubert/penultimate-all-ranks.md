# 最高两种列高的全秩加权 Schubert 定理

**定理。** 对任意秩 \(n\ge3\)，棋盘可以有任意多个高 \(n-2\) 与高 \(n-1\) 的列。给每个指定选列集任意有限非负权，空集权一，同一选列集的所有合法放置共用该权。所得 \(Z\) 多项式有 \(n\) 个简单负根。更强地，每个非空可行选列集的 gamma 贡献除以 \(y\) 后，都严格交错空板 gamma，任意非零的非负混合也如此。

定理消去了[已有共同大秩定理](../../../phase-ten/schubert/one-terminal-row.md)在这两种列高上的秩门槛。新的估计处理所有稀疏选列规模，包括随秩增长的规模。若 \(n\ge69,\ 1\le m\le n/6\)，在每个空板节点上，禁止选最后一行后，指定 \(m\) 列的向外商仍大于原满高商的 **四分之一**。

## 两组留数用同一列权表示

在正 Jacobi 节点 \(r\) 上工作。置
\[
 n=2L+\epsilon,\quad \epsilon\in\{0,1\},\quad
 J=L+\epsilon,\quad B=J+3/2,\quad D=L+1/2,\quad X=1-r^2.
\]
用 \(A_n=P_n^{(1,1)}/(n+1)\)，故 \(A_n(r)=0\)。在齐次化坐标中横步权为 \(r\)，上步权为 \(v=-X/4\)，对应的 gamma 变量为 \(y=v/r^2\)。写 \(F\) 为 \(m\) 个指定满高列的路径贡献，\(G\) 为强制首个内部时刻正并标记该时刻、再从其后选 \(m-1\) 个正时刻的贡献。倒转路径表明，\(m\) 个指定倒数第二行高列的贡献恰为 \(F-G\)。[反转恒等式](../../../phase-ten/schubert/one-terminal-row.md)

以下取 \(n\ge69,\ 1\le m\le n/6\)。记
\[
 \phi(s)={}_2F_1(-L,B;2;Xs),\qquad
 \mu_i=-\frac{\int_0^1s^i\phi(s)\,ds}{(1-X)\phi'(1)},\qquad
 \nu_i=i(i+1)\mu_i,\qquad \nu_0=0 .
\]
[全秩径向矩定理](full-height-first-short-at-all-ranks.md#有限秩径向矩)给出 \(d_i=\nu_i-\nu_{i-1}>0\)，并由分部积分给出
\[
 D_i=(L+i+1)(J+1/2-i),\qquad
 X D_i\mu_i=1-\nu_{i-1},\qquad t_{i+1}=\frac{i(i+1)}{XD_i}
 \quad(1\le i\le m+1).
\tag{1}
\]

设 \(a=n+2\epsilon,\ h=m-k\)，对 \(1\le k\le m\) 定义
\[
\begin{split}
 P_k&=\frac{(m-1)!(n+1)_k(B-2)_{\underline k}D_{\underline h}}
               {(B)_m(k!)^2(k+1)h!},\qquad
 \ell_k=m(k+1)-a h,\\
 \rho_k&=\frac{n(n-1)(L+k+1)}{L(n+k-1)(n+k)}
           \frac{B+m-1}{B-2}\frac{D-h}{D}.
\end{split}
\]
无下划线表示上升阶乘。这里 \(P_k,\rho_k\) 都严格正。置
\[
 S=\sum_{k=1}^mP_k\ell_k\nu_k,\qquad
 H=\sum_{k=1}^m\rho_k P_k(\ell_k+2h)\nu_k .
\]
则有精确的两个商
\[
       \frac{F}{v r A_{n-1}(r)}=\frac{2n}{X} S,\qquad
       \frac{G}{v r A_{n-1}(r)}=\frac n2 H .
\tag{2}
\]
具体地，在[满高径向公式 (2)](../../../phase-ten/schubert/full-column-radial-moments.md)取 \(j=k-1,\ M=h\)，留数是 \(-k(k+1)P_k\ell_k\)。在[首行径向公式 (3)](../../../phase-ten/schubert/full-column-first-short-moment.md)将额外满高数取为 \(m-1\)，同一个 \(j,M\) 给 \(k(k+1)\rho_kP_k(\ell_k+2h)\)。两式中公共乘积的比化简用到
\[
 \frac{(n)_{k-1}}{(n+1)_k}=\frac{n}{(n+k-1)(n+k)},\qquad
 \frac{(D-1)_{\underline h}}{D_{\underline h}}=\frac{D-h}{D}.
\]
前一留数转为商时乘 \(n/(2v)\)，后一留数已剥离 \(v\)，只乘 \(n/2\)。这给出 (2)。

## 带定量余量的 Abel 尾和

记 \(T_k=\sum_{i=k}^mP_i\ell_i,\ T_{m+1}=0\)。由[满高比较质量 (8)](../../../phase-ten/schubert/full-column-radial-moments.md#the-single-sign-change-suffices)，\(T_1>0\)。我们证明
\[
                 T_{k+1}\ge \frac n2 (m-k)P_k
                       \qquad (1\le k\le m).
\tag{3}
\]
在 \(0\le s\le m\) 写
\[
 R_s=\frac{s(s+1)(D-m+s)}{(n+s)(B-1-s)} .
\]
直接相除得 \(P_kR_k=P_{k-1}(m-k+1)\) 对 \(2\le k\le m\) 成立。在第一个指标 \(k=1\)，此式没有前项，故在离散求和时取 \(\widehat R_1=0\)，其余 \(k\ge2\) 取 \(\widehat R_k=R_k\)。考察
\[
               \widetilde\ell_k=\ell_k+\frac n2(m-k-\widehat R_k).
\]
它的总质量仍为 \(T_1\)。从 \(k+1\) 到 \(m\) 的新尾和恰为 \(T_{k+1}-n(m-k)P_k/2\)。

修正后的 \(\widetilde\ell_k\) 仍严格递增。事实上对 \(0\le s\le m\)，
\[
 R'_s\le\frac{(2s+1)D+s(s+1)(1+D/(B-1-s))}
                     {(n+s)(B-1-s)}<\frac45 .
\]
最后使用 \(2s+1\le0.35n,\ D\le0.51n,\ s(s+1)\le0.031n^2,\ B-1-s\ge n/3\)。第一步单独用 \(R_2\le6(0.51n)/(n^2/3)<1\)（若 \(m\ge2\)）。故每步 \(\widehat R_{k+1}-\widehat R_k<1\)，而 \(\ell_{k+1}-\ell_k=a+m>n\)。于是 \(\widetilde\ell_k\) 至多从负向正变号一次。总质量为正，去掉最初负项只会增大尾和，越过变号点后余项皆正。这证明 (3)。特别地 \(T_k>0\) 对 \(1\le k\le m\) 成立，且
\[
                         S=\sum_{k=1}^m T_kd_k>0 .
\]

## 相邻两步共同控制矩的大小

我们要证明
\[
               \frac Xn\sum_{k=1}^{m-1}T_{k+1}\nu_k\le S/6 .
\tag{4}
\]
由 (1) 有 \(\nu_k=t_{k+1}(1-\nu_{k-1})\)。因 \(D_k>D_{k+1}>0\)，
\[
 d_{k+1}+t_{k+2}d_k
       =\left(\frac{t_{k+2}}{t_{k+1}}-1\right)\nu_k
       \ge\frac2k\nu_k .
\tag{5}
\]
这一步只用相邻两项之和，避免在递推系数接近一时单独估计每个差。

对 \(2\le k<m\)，由 \(T_{k+1}=T_k-P_k\ell_k\) 和 (3) 在 \(k-1\) 处给出的 \(T_k\ge nP_kR_k/2\)，得
\[
 \frac{T_{k+1}}{T_k}\le 1+\frac{2a h}{nR_k}.
\]
所以
\[
\begin{aligned}
 \frac{k}{n}Xt_{k+2}\frac{T_{k+1}}{T_k}
 &\le\frac{k(k+1)(k+2)}{nD_{k+1}}\\
 &\quad+\frac{2a}{n}\frac{(k+2)h}{n^2}
           \frac{n+k}{L+k+2}\frac{n}{D-h}\frac{B-1-k}{B-2-k}
 <\frac16 .
\end{aligned}
\tag{6}
\]
为核对常数，\(D_{k+1}\ge n^2/6,\ k,k+1\le n/6,\ k+2\le(1/6+1/69)n\)，第一项至多 \((1/6+1/69)/6\)。第二项五个因子上界依次为 \(21/10,1/100,2,3,21/20\)，其中 \((k+2)h\le(m+2)^2/4\)。两项上界之和小于 \(1/6\)。

当 \(m\ge2\)，首项用实际节点界 \(X n(n+3)\ge73/5\)，见[首节点与其余节点](penultimate-three-four-node-signs.md#首节点与其余节点)。由 \(D_2\ge n(n+3)/4-9/2\) 得 \(XD_2>18/5\)，从而 \(t_3<5/3\)。取 (5) 中 \(k=1\)，因 \(d_1=\nu_1\)，有 \(d_2>\nu_1/3\)，故 \((X/n)T_2\nu_1\le T_2d_2/12\)。

对其它 \(k\) 将 (5) 乘以 \(XkT_{k+1}/(2n)\)。右端对应 (4) 中一项。左端的 \(d_{k+1}\) 项至多 \(T_{k+1}d_{k+1}/12\)，而 \(d_k\) 项由 (6) 至多 \(T_kd_k/12\)。求和即得 (4)。\(m=1\) 时左边为空和。

## 反转损失与全部秩

直接有
\[
          0<\rho_k\le3/2,\qquad \rho_{k+1}-\rho_k\le3/n.
\tag{7}
\]
确切地，令 \(C_k=\rho_k D/(D-h)\)。因 \((L+k+1)/[(n+k-1)(n+k)]\) 随 \(k\) 递减，\(C_k\le C_1\)。用
\[
 C_1=\frac{(n-1)(L+2)}{(n+1)L}\frac{B+m-1}{B-2}
 \le\left(1+\frac4{n-1}\right)
     \left(1+\frac{2(n/6+1)}{n-1}\right)<3/2
\]
及 \(D\ge n/2\) 即得 (7)。

对 \(H\) 中含 \(\ell_k\) 的项作 Abel 求和，再对其它项用 (3)，得到
\[
\begin{aligned}
 H
 &= \sum_{k=1}^m T_k\rho_kd_k+
     \sum_{k<m}T_{k+1}(\rho_{k+1}-\rho_k)\nu_k
       +2\sum_{k<m}\rho_kP_k(m-k)\nu_k\\
 &\le \tfrac32 S+\frac9n\sum_{k<m} T_{k+1}\nu_k .
\end{aligned}
\]
由 (4) 与 \(0<X<1\)，有 \(XH<3S\)。代入 (2)，得
\[
 \frac{F-G}{v r A_{n-1}(r)}
        >\frac14\,\frac{F}{v r A_{n-1}(r)}>0 .
\]
这在每个实际正节点都成立。

余下的规模 \(m\ge\lceil(n-2)/6\rceil\) 由[六分之一选列定理](penultimate-sixth-selection.md)覆盖。该定理结合[至多十列](penultimate-nine-ten-node-signs.md)还覆盖 \(n\le68\) 的全部选列规模。任一选列集只要含满高列，将选行递增排列时仅最后一行可能超过 \(n-2\)，故该集与同规模纯满高项完全相同，可用[满高定理](full-height-gamma-interlacing.md)。

由[剥离项次数](penultimate-selected-column-gamma-roots.md)，每个可行非空项的剥离次数恰为空板次数减一。相邻空板负根处的同向商严格正，因此剥离项及非零非负混合在每个开隙恰有一个简单根。乘回 \(y\) 并加入空板，最右空板根与零之间再给一个简单根，得全部 gamma 根。只有空板时直接用其 Jacobi 根。每个负 gamma 根给出两个不同负 \(Z\) 根，奇秩另有单根 \(-1\)。∎

[小型有理数核对](check_penultimate_abel.py)直接从两个原始系数乘子检查留数与尾和。它不参与全参数证明。
