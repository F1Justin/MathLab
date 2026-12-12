# 双步判据两侧极点的锐利尺度

沿用[显式正参数区间](diagonal-explicit-parameter-windows.md)的 \(n=2d-1,\ N=2d,\ g=G_n'\)。记
\[
  \rho_d^-=\inf_{\substack{z>0,\ r<0\\g(r,z)=0}}\frac{|r|}{z},
       \qquad
  \rho_d^+=\inf_{\substack{z>0,\ r>0\\g(r,z)=0}} r .
\]
这里直接研究 \(g\) 的实根，不假设它的其余根也都实。

**定理。** 有
\[
 \boxed{\quad
      \rho_d^-\sim\frac{\pi^2}{4d^2\log^2d},\qquad
      \rho_d^+\sim\frac{\upsilon}{d^2}.
       \quad}
\tag{1}
\]
负侧的常数已在每个固定 \(z>0\) 上取到渐近等号。正侧的常数 \(\upsilon\) 是下列整函数的首个正根
\[
  V(w)=\sum_{i\ge0}(-w)^i
   \sum_{1\le p_1<\cdots<p_i}
       \prod_{h=1}^i
       \frac{1}{(\lfloor p_h/2\rfloor+h)(\lceil p_h/2\rceil+h)} .
\tag{2}
\]
空乘积和对应的内层和均取一。正侧还有一个逐阶精确的极值公式，见 (10)。定理确定了[前文 (3)](diagonal-explicit-parameter-windows.md#两侧极点距原点的下界)中两种尺度的最优性，研究对象是极点本身。

## 负侧的统一余弦极限

用前文的铺砖记号，令 \(S_*=\{1,3,\ldots,2d-1\}\)，\(P_B(y)=\sum_S W(B,S)y^{|S|}\)。记
\[
 D_j=\lceil j/2\rceil+|B\cap[j-1]|,\qquad
 v_p=\exp\left(\frac12\sum_{j=2p+1}^{2d}\frac1{D_j}\right)
          \quad(1\le p\le d).
\]
下文 \(d\ge2\)，置
\[
 L_d=d\log d,\qquad \alpha_B=\frac1{L_d}\sum_{p=1}^d v_p,\qquad
 Q_B(u)=\frac{(-u/L_d^2)^d P_B(-L_d^2/u)}{W(B,S_*)}.
\]
这是常数项为一的多项式。我们证明，对所有 \(B\subseteq[2d-1]\) 及任意固定复紧集上的 \(u\)，一致地有
\[
                   Q_B(u)=\cos(\alpha_B\sqrt u)+o(1).
\tag{3}
\]
右侧用偶次幂级数定义，无需选取平方根分支。因
\(v_p\le \exp(h_d-h_p)\le d/p\)，故 \(0\le\alpha_B\le1+o(1)\) 一致成立。

固定整数 \(i\ge1\)。考虑含 \(2i\) 块单格砖的铺法，令 \(m_1<\cdots<m_{2i}\) 是这些砖在 \(d+i\) 块砖中的序号。对应的格子是 \(x_h=2m_h-h\)。若在格子 \(j\) 之前有 \(a_j\) 块单格砖，覆盖 \(j\) 的砖的序号为 \(\lceil(j+a_j)/2\rceil\)。所以
\[
 \frac{W(B,S)}{W(B,S_*)}
    =\prod_{j=1}^{2d}\left(1+\frac{\Delta_j}{D_j}\right),\qquad
 \Delta_j=\sum_{\substack{1\le h\le2i\\x_h<j}}
                            \mathbf1_{\{2\nmid(j+h)\}} .
\tag{4}
\]
当 \(m_{2i}\le d\) 时，有
\[
       \log\frac{W(B,S)}{W(B,S_*)}
                  =\sum_{h=1}^{2i}\log v_{m_h}+O_i(1/m_1).
\tag{5}
\]
事实上，(4) 取对数后的一次近似误差至多为常数乘
\(i^2\sum_{j>x_1}D_j^{-2}=O_i(1/m_1)\)。对每个 \(h\)，在 \(j>x_h\) 的和中只取一种奇偶性，因 \(1/D_j\) 递减，与取全部项的一半相差 \(O_i(1/m_h)\)。把下限从 \(x_h\) 改到 \(2m_h\) 只涉及 \(h\) 个位置，也有同阶误差。

由[前缀比较及铺砖公式](diagonal-explicit-parameter-windows.md#两侧极点距原点的下界)，每个铺法均有
\[
         \frac{W(B,S)}{W(B,S_*)}\le
                \frac{(d+i)!^2}{d!^2}\prod_{h=1}^{2i}\frac1{m_h}.
\tag{6}
\]
故 \(m_1<\lceil\log d\rceil\) 或 \(m_{2i}>d\) 的总贡献为 \(o(L_d^{2i})\)，因为受限位置的倒数和为 \(O_i(1+\log\log d)\)，其余位置的倒数和各为 \(O_i(\log d)\)。对 \(\prod_h v_{m_h}\)，小端同样可略去。由 (5)，
\[
 \frac{[y^{d-i}]P_B}{W(B,S_*)}
        =e_{2i}(v_1,\ldots,v_d)+o(L_d^{2i})
        =\frac{(\sum_p v_p)^{2i}}{(2i)!}+o(L_d^{2i})
\tag{7}
\]
一致成立。最后一式只需排除重复下标，因 \(\sum_p v_p^2=O(d^2)\)。

对全部 \(0\le i\le d\)，由 (6) 得
\[
                |[u^i]Q_B|\le
                  \frac1{(2i)!}\left(\frac{2h_{2d}}{\log d}\right)^{2i}.
\]
右侧括号有绝对常数上界。配合固定 \(i\) 的 (7)，在任意复紧集上截断级数并控制两条尾项，就得到 (3)。

## 从余弦到首个负根

把 \(q=-zu/L_d^2\) 代入[前文 (2)](diagonal-explicit-parameter-windows.md#两侧极点距原点的下界)。对 \(u>0\)，零点等价于
\[
               \sum_B (zu/L_d^2)^{|B|} W(B,S_*)\, Q_B(u)=0.
\tag{8}
\]
给定 \(0<\epsilon<\pi^2/4\)，当 \(0\le u\le\pi^2/4-\epsilon\) 时，由 (3) 和 \(\alpha_B\le1+o(1)\)，充分大的 \(d\) 下所有 \(Q_B(u)\) 同时严格正。这给出 (1) 负侧对所有 \(z>0\) 的下界。

反向甚至允许 \(z=z_d>0\) 且 \(\log(1+z_d)=o(\log d)\)。对固定 \(u>0\)，将 (8) 的正权归一为 \(B\) 的分布。由前文的系数比较 \((j+1)C_{j+1}\le T_d C_j\)，有
\[
                   \mathbb E |B|\le (zu/L_d^2)T_d .
\]
因此 \(\log(1+|B|)/\log d\to0\) 依概率成立。记 \(m=|B|\)，由 \(D_j\le\lceil j/2\rceil+m\) 得
\[
       v_p\ge\exp(h_{d+m}-h_{p+m})
                         \ge\frac{d+m+1}{p+m+1}.
\]
对 \(p\) 求和，配合先前的上界，得到 \(\alpha_B\to1\) 依概率成立。于是 (8) 左侧除以总权后由 (3) 趋于 \(\cos\sqrt u\)。取 \(u=\pi^2/4+\epsilon\) 得严格负号，故首个正 \(u\) 根趋于 \(\pi^2/4\)。这证明了负侧结论。

## 正侧的精确极小值

固定 \(S\)，令
\[
 U_S(q)=\sum_B W(B,S)(-q)^{|B|},\qquad
                   p_j=j-|S\cap[j-1]|.
\]
从 \(U_{S,1}=1\) 出发，逐步加入位置 \(j-1\)，即有
\[
         U_{S,j}=(p_j+q\partial_q)\big((1-q)U_{S,j-1}\big),
            \quad 2\le j\le2d,\qquad U_{S,2d}=U_S.
\tag{9}
\]
所得多项式每一步的根都简单且位于 \((0,1)\)，并分别随每个 \(p_j>0\) 增大而右移。具体地，设乘入 \(1-q\) 后的根为 \(r_i\)，则新根满足
\(p_j+\sum_i q/(q-r_i)=0\)。左侧在各连续区间严格递减，在零与第一根之间及每对相邻根之间各有一个零点。固定正 \(q\) 时它对 \(p_j,r_i\) 的偏导都严格正，所以新根分别随这些参数增大而右移。

因为 \(S_*\) 给出所有 \(p_j\) 的同时最小值，在 \(U_{S_*}\) 的首根左侧各 \(U_S\) 均严格正。而将 \(\sum_S(z/q)^{|S|}U_S\) 乘以 \((q/z)^d\)，当 \(z\to\infty\) 时在该首根邻域一致趋于 \(U_{S_*}\)。首根简单，故
\[
                 \rho_d^+=\min\{q>0: U_{S_*}(q)=0\}.
\tag{10}
\]

最后计算尺度。按升序 \(p_1<\cdots<p_i\) 将 \(B\) 的位置逐个加入。第 \(h\) 次，对所有 \(j>p_h\)，第 \(j\) 个因子从 \(\lceil j/2\rceil+h-1\) 升至 \(\lceil j/2\rceil+h\)，于是
\[
  \frac{W(B,S_*)}{W(\varnothing,S_*)}
           =\prod_{h=1}^i
             \frac{(d+h)^2}{(\lfloor p_h/2\rfloor+h)(\lceil p_h/2\rceil+h)} .
\]
因此 \(U_{S_*}(w/d^2)/W(\varnothing,S_*)\) 在复紧集上一致趋于 (2)。确实，固定 \(i\) 时逐项收敛，且各系数绝对值至多 \(18^i/i!\)，因为 \(i\le2d-1\)，而 \(h=1\) 时把分母倒数对全部 \(p_h\ge1\) 求和得到 \(\sum_{j\ge1}j^{-2}<2\)。

为保证极限有正根，记 \(U_{S_*}\) 各根的倒数为 \(\beta_j\)，令 \(w_p=W(\{p\},S_*)/W(\varnothing,S_*)\)。有 \(\sum\beta_j=T_d=\sum w_p\)。由前缀比值随已加入位置数递减，
\(\sum_{i<j}\beta_i\beta_j\le\sum_{i<j}w_iw_j\)，故
\[
             \sum\beta_j^2\ge\sum w_p^2\ge w_1^2=(d+1)^4/4.
\]
于是
\(1/T_d\le\rho_d^+\le4T_d/(d+1)^4\)。所以 \(d^2\rho_d^+\) 的极限点存在且均为 \(V\) 的正根。若某极限点之前还有正根，则由 Hurwitz 定理，所取子列的缩放多项式在该较小根的邻域也有根，且这些根全实，违反 (10)。故所有极限点均为首个正根，证明 (1)。∎
