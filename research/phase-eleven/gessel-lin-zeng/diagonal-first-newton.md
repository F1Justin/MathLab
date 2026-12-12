# 固定时间第一列的锐利牛顿不等式

沿用[混合 Turán 归约](diagonal-turan-transfer.md)的 \(f_{n,m},g_{n,m}\) 与 \(J_a\)。

**定理。** 对全部 \(n\ge3\) 和实数 \(q\ne1\)，有
\[
 \begin{split}
 R_n&=\tfrac12 g_{n,1}^2-g_{n,0}g_{n,2}>0,\\
 H_{n,1}&= f_{n,1}g_{n,1}-f_{n,0}g_{n,2}>0 .
 \end{split}                                                        \tag{1}
\]
在 \(q=1\) 两式都等于零。第一式中 \(1/2\) 是对所有时间统一成立的最小常数。因此混合 Turán 归约只剩 \(2\le m\le\lfloor(n-1)/2\rfloor\)。

## 对角求导的下界

设 \(A,B,C\) 为同次实多项式，\(A\) 的根皆简单且为正。设 \(Y=B/A\) 在零点取正值 \(Y_0\)，所有极点处留数非负。置 \(Z=C/A,\ Z_0=Z(0)\ge0\)。若对某个 \(\lambda>0\)
\[
                     \lambda B^2-AC\ge0\qquad(q\in\mathbb R),
\]
则对每个实参数 \(a\)，写 \(L_a=a+q\partial_q\)，有
\[
       \lambda(L_{a-1} B)^2-(L_a A)(L_{a-2} C)
                       \ \ge\ Z_0 A^2 \qquad (q\in\mathbb R).        \tag{2}
\]

**证明。** 以 \(\delta=q\partial_q\)，\(\ell=a+\delta A/A\)，\(v_r=q/(q-r)\) 记。将非负实多项式写成共轭乘积，得
\[
 \begin{aligned}
 Y&=Y_0+\sum_r b_r v_r,\qquad b_r\ge0,\\
 P&=\lambda Y^2-Z=|h|^2,\qquad
 h=h_0+\sum_r\eta_r v_r,\quad |\eta_r|=\sqrt{\lambda}\,b_r .
 \end{aligned}
\]
求和取遍 \(A\) 的根，最后一个等式来自各二阶极点的系数。上式允许 \(A,B\) 有公共根。因为 \(\delta v_r=v_r-v_r^2\)，令 \(S=\sum_r b_r v_r^2\)，则
\[
   Y-\delta Y=Y_0+S,\qquad
   |\delta h-h|\le\sqrt{P(0)}+\sqrt\lambda\, S .
\]
将 (2) 左侧除以 \(A^2\)，得到
\[
 \begin{aligned}
 \ell^2P+\ell(\delta P-2P)+\lambda(Y-\delta Y)^2
   &=|\ell h+\delta h-h|^2+\lambda(Y_0+S)^2-|\delta h-h|^2\\
   &\ge Z_0+2\sqrt\lambda S\bigl(\sqrt\lambda Y_0-\sqrt{P(0)}\bigr).
 \end{aligned}
\]
因而在 \(Z_0\ge0\) 时得到 (2)，根处由连续性补足。∎

## 第一列的归纳

只用到 \(g_{n,1}\triangleleft g_{n,0}\)。该交错无条件成立，因为 \(g_{n,0}=f_{n,0}\)，每步 \(U_1\triangleleft U_0\)，而 \(g_{n+1,1}=U_1+U_0\)。从 \(n=2\) 的 \(3-5q,\ 2-3q\) 出发，使用[移一参数的交错保持式](diagonal-turan-transfer.md#四个交错关系)即可。两者均先略去公共的 \(1-q\) 来比较内根。

取 \(A=g_{n,0},\ B=g_{n,1},\ C=g_{n,2}\)。代入零点，由[两族递推](diagonal-turan-transfer.md)得
\[
 \begin{aligned}
 Y_0(n+1)&=\frac{n}{n+1}Y_0(n)+1,\\
 Z_0(n+1)&=\frac{n-1}{n+1}Z_0(n)+\frac{n}{n+1}(Y_0(n)-1).
 \end{aligned}
\]
这里 \(f_{n,1}=g_{n,1}-g_{n,0}\)。从 \(Y_0(1)=1,\ Z_0(1)=0\) 得
\[
               Y_0(n)=\frac{n+1}2,\qquad
               Z_0(n)=\frac{(n-2)(3n-1)}{24}\quad(n\ge2).
\tag{3}
\]
尤其 \(n\ge3\) 时 \(Z_0(n)\ge1/3\)。

初始时间三，直接算得 \(H_{3,1}/(1-q)^2\) 与 \(2R_3/(1-q)^2\) 的系数按升幂依次为
\[
 (60,-458,1248,-1425,580),\qquad
 (120,-868,2260,-2490,985).
\]
两者 Sturm 序列从第三项起，除去正比例因子后分别为
\[
 \begin{aligned}
 &(6390,-24608,20077),\ (131143,-170411),\ (1),\\
 &(13506,-49752,39575),\ (40999,-51308),\ (1).
 \end{aligned}
\]
两端无穷远处的变号数均为二，故两多项式全实轴上严格正。

设 \(R_n\ge0\)。置 \(a=n+1,\ M=L_a A,\ K=L_{a-1}B,\ W=L_{a-2}C\)。由 (2) 取 \(\lambda=1/2\)，得
\[
                       \tfrac12 K^2-MW\ge Z_0(n)A^2.
\]
在下一层除去公共的 \(1-q\)，则
\[
  f_{n+1,0}=g_{n+1,0}\ \mapsto\ M,\quad
  f_{n+1,1}\ \mapsto\ K,\quad g_{n+1,1}\ \mapsto\ K+M,\quad
  g_{n+1,2}\ \mapsto\ W+K-M+A .
\]
故有
\[
 \begin{aligned}
 \frac{R_{n+1}}{(1-q)^2}
   &=\tfrac12K^2-MW+\tfrac32M^2-MA\\
   &\ge (Z_0(n)-1/6)A^2+\tfrac32(M-A/3)^2,\\
 \frac{H_{n+1,1}}{(1-q)^2}
   &=K^2-MW+M^2-MA\\
   &\ge (Z_0(n)-1/4)A^2+(M-A/2)^2+\tfrac12 K^2.
 \end{aligned}
\]
\(A\) 的根全为正且简单，所以 \(A\) 与 \(M\) 无公共根。两下界严格正，归纳完成。最后由 (3)，\(Z_0(n)/Y_0(n)^2\to1/2\)，证明常数锐利。∎
