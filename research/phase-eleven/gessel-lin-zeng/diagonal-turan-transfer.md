# 固定时间对角的混合 Turán 行列式

用[固定时间恒等式](diagonal-endpoint-sharp-threshold.md#两个极限与正参数端点)中的 \(F_n=a_n\)，写
\[
 D=q(q-1),\quad F_0=G_0=q,\quad
 F_{n+1}=qD G_n',\qquad G_{n+1}=F_{n+1}+zD F_n'.
\]
剥去各项在零点处的幂，定义
\[
 f_{n,m}=(-1)^n q^{m-n-1}[z^m]F_n,\qquad
 g_{n,m}=(-1)^n q^{m-n-1}[z^m]G_n .
\]
两族从 \(f_{0,0}=g_{0,0}=1\) 出发，范围分别为 \(0\le m\le\lfloor n/2\rfloor\) 与 \(0\le m\le\lceil n/2\rceil\)。范围外一律置零。记
\[
 \begin{aligned}
 J_a P&=(1-q)(aP+qP'),\\
 U_m&=J_{n+1-m}g_{n,m},\qquad V_m=J_{n+1-m}f_{n,m},\\
 f_{n+1,m}&=U_m,\qquad g_{n+1,m}=U_m+V_{m-1}.
 \end{aligned}                                                    \tag{1}
\]
这些关系逐项求导即得。对 \(n\ge1\)，有
\[
 f_{n,m}=(-1)^{n-1}(1-q)q^{n-1}A_{n-m,n-2m}((q-1)/q).                 \tag{2}
\]

**归约定理。** 设 \(N\ge1\)。只需验证下列一元非负性条件
\[
 \boxed{\quad
 H_{n,m}=f_{n,m}g_{n,m}-f_{n,m-1}g_{n,m+1}\ \ge0
 \quad(q\in\mathbb R),\qquad
 3\le n<N,\quad 1\le m\le\lfloor(n-1)/2\rfloor .
 \quad}                                                           \tag{3}
\]
则所有 \(1\le n\le N\) 的非零 \(f_{n,m},g_{n,m}\) 在 \(1\) 有简单根，另有 \(n-1\) 个简单根落在 \((0,1)\)。固定时间 \(n\)，分别在两族内增大 \(m\) 一步时，这 \(n-1\) 个根严格交错且逐根左移。因此 \(2k-i\le N\) 的全部 \(A_{k,i}\) 有简单负根。

条件 (3) 只用到前一层的四个系数，除去公共因子 \((1-q)^2\) 后次数至多为 \(2n-2\)。以下证明其充分性。全参数非负性仍待证明。

## 同时求导的行列式引理

设实多项式 \(A,B,C,E\) 次数相同，首项系数同号。\(A\) 有简单正根，且
\[
 x=\frac{B}{qA}=\frac{b_0}{q}+\sum_{A(r)=0}\frac{b_r}{q-r},
 \qquad y=\frac{q C}{A}=c_\infty q+c_*-\sum_{A(r)=0}\frac{c_r}{q-r}
\]
满足 \(b_0,c_\infty>0\)，\(b_r>0,\ c_r\ge0\)。若
\[
                           AE-BC\ge0\quad\text{在整条实轴上},
\]
则对任意实数 \(a\)，以 \(L_a=a+q\partial_q\) 记，有
\[
        (L_a A)(L_a E)-(L_{a-1} B)(L_{a+1} C)>0
                       \qquad(q\in\mathbb R,\ q\ne0).              \tag{4}
\]

**证明。** 非负实多项式 \(AE-BC\) 可写作 \(p\bar p\)，其中 \(\bar p\) 表示共轭系数多项式。实根的重数折半，非实根按共轭对取一半，零多项式取 \(p=0\)。于是
\[
 \Delta=E/A-xy=|h|^2,\qquad
 h=p/A=h_\infty+\sum_r\frac{\eta_r}{q-r}\qquad(q\in\mathbb R)
\]
在无极点处成立。由二阶极点的系数，\(|\eta_r|^2=b_rc_r\)。Cauchy–Schwarz 不等式给出
\[
 |h'|^2\le
 \left(\sum_r\frac{b_r}{(q-r)^2}\right)
 \left(\sum_r\frac{c_r}{(q-r)^2}\right).
\]
写 \(\ell=a+qA'/A\)，将 (4) 左侧除以 \(A^2\) 得
\[
 \ell^2\Delta+q\ell\Delta'-q^2x'y'
   =|\ell h+qh'|^2+q^2(-x'y'-|h'|^2)
   \ \ge\ q^2 c_\infty\left(\frac{b_0}{q^2}
                             +\sum_r\frac{b_r}{(q-r)^2}\right).
\]
乘回 \(A^2\)，在每个根 \(r\) 处下界的极限至少为
\(r^2 c_\infty b_r A'(r)^2>0\)。故无须排除这些点。∎

## 四个交错关系

同层非零多项式均取常数项正的归一化，暂时略去公共的 \(1-q\)。若略去后 \(P,Q\) 都有 \(d\) 个简单内根，写
\[
 P\triangleleft Q
 \quad\Longleftrightarrow\quad
   p_1<q_1<p_2<q_2<\cdots<p_d<q_d .
\]
其中 \(p_i,q_i\) 分别为 \(P,Q\) 的根，\(d=0\) 视为空条件。\(d>0\) 时这等价于 \(Q/P\) 的每个留数严格负，或 \(P/Q\) 的每个留数严格正。对于固定一侧的交错关系，另一侧的正线性组合仍满足该关系，允许在组合中另加固定侧的非负倍数。上述断言均可在固定侧各根处比较符号，再用两端的符号验证。

先记录 (1) 中的两个初等规则。若 \(P\) 含公共根 \(1\)，其余根在 \((0,1)\) 内且简单，则 \(J_aP\) 在 \(a>0\) 时除 \(1\) 外的每个根恰好位于 \(0\) 与 \(P\) 的首根之间或 \(P\) 的各相邻根之间。因为
\[
        (a+qP'/P)'=-\sum_{P(r)=0}\frac{r}{(q-r)^2}<0 .
\]
若 \(P\triangleleft Q\)，则 \(R=Q/P=c-\sum d_r/(q-r)\)，其中 \(c>0,\ d_r>0\)，求和仅含内根。在 \(J_aP\) 的内根 \(\rho\) 处，
\[
 \frac{J_{a+s}Q}{(1-q)P}(\rho)
       =s R(\rho)+\rho R'(\rho).
\]
当 \(s=1\) 时右侧为 \(c+\sum d_r r/(\rho-r)^2>0\)，即使 \(Q\) 与 \(P\) 成正比也成立。当 \(s=0\) 且 \(d>0\) 时仍严格为正。由分母对数导数的下降性，\(J_{a+s}Q/J_aP\) 的内极点留数皆严格负。因此
\[
       J_a P\triangleleft J_{a+1} Q,\qquad
       J_a P\triangleleft J_a Q\quad(d>0).                          \tag{5}
\]

现以 \(n\) 归纳证明根的位置与以下四式，省去时间下标，仅在双方存在时使用。
\[
 f_{m+1}\triangleleft f_m,\qquad
 g_{m+1}\triangleleft g_m,\qquad
 f_m\triangleleft g_m\ (m\ge1),\qquad
 g_{m+1}\triangleleft f_m .                                         \tag{6}
\]
始终有 \(f_0=g_0\)。时间一的非零项全为 \(1-q\)。时间二的 \(f_0=g_0,\ f_1,\ g_1\) 除去 \(1-q\) 分别为 \(2-3q,\ 1-2q,\ 3-5q\)，满足 (6)。

设 \(n\ge2\) 已成立。由第二式和 (5)，有 \(U_{m+1}\triangleleft U_m\)，即下一层第一式。由第四式和 (5)，\(U_m\triangleleft V_{m-1}\) 对 \(m\ge1\) 成立。因此 \(U_m+V_{m-1}\) 有足数简单内根，且位于这两项之间，给出下一层第三式。若最高项只含 \(V_{m-1}\)，则它的根由单次 \(J_a\) 直接得到。所有和在 \(1\) 的简单根保留，因为各项的内根个数相同且常数项同号。

对第四式，\(U_{m+1}\) 与 \(V_m\) 都在 \(U_m\) 之左，后者使用第三式与 (5) 的同参数情形。\(m=0\) 时 \(V_0=U_0\)，而 \(U_1\triangleleft U_0\)。所以 \(g_{n+1,m+1}=U_{m+1}+V_m\triangleleft U_m\)。

余下第二式在 \(m=0\) 时已由第四式给出。若 \(m\ge1\) 且 \(U_{m+1}=0\)，则 \(g_{n+1,m+1}=V_m\)。由第三、第一式和 (5)，\(V_m\triangleleft U_m\) 且 \(V_m\triangleleft V_{m-1}\)，故它也在两者之和的左侧。

最后设 \(m\ge1\) 且 \(U_{m+1}\ne0\)，恰为 (3) 的指标范围。把
\[
 (A,B,C,E)=(g_{n,m},g_{n,m+1},f_{n,m-1},f_{n,m})/(1-q)
\]
代入引理。由旧层第二、第四式，\(B/A\) 的各留数正，\(C/A\) 的各留数负。各极点均正，\(B(0)/A(0)>0\)，无穷远处 \(C/A\) 的极限正，因此所需部分分式成立。除去的公共因子只将 (4) 中的 \(a\) 改为 \(n+1-m-q/(1-q)\)，可逐点选取。由 (3)、(4) 得
\[
            U_m V_m-U_{m+1}V_{m-1}>0\qquad(0<q<1).                \tag{7}
\]
在 \(U_m+V_{m-1}\) 的内根 \(\rho\) 处，\(U_m(\rho)\ne0\)，且
\[
 \frac{U_{m+1}+V_m}{U_m}(\rho)
       =\frac{U_m V_m-U_{m+1}V_{m-1}}{U_m^2}(\rho)>0,\qquad
 \frac{(U_m+V_{m-1})'}{U_m}(\rho)
       =(V_{m-1}/U_m)'(\rho)>0 .
\]
故 \(g_{n+1,m+1}/g_{n+1,m}\) 在其每个内极点留数严格正。第二式成立，归纳完成。最后由 (2) 与 \(q\mapsto(q-1)/q\) 的严格递增性返回原阵列。∎

[精确检查脚本](check_diagonal_turan.py)按 (1) 生成两族，在 \(\pm\infty\) 处比较 \(H_{n,m}/(1-q)^2\) 的整系数 Sturm 序列变号数，另验零点处取值为正。[Kanako 复算](verification/diagonal-turan-kanako.log)运行 `python3 -B check_diagonal_turan.py --time 35`，覆盖 (3) 的 272 个行列式，约去公共因子后全在实轴上严格正。
