# 双步节点的虚轴取值判据

沿用[统一节点区域](diagonal-common-node-domain.md)的全部假定及记号。记
\[
     A=\frac{zf}{g},\qquad B=1+\frac{u}{q-1},\qquad u=E(q)/E'(q),
     \qquad H'(q)=0,\qquad q\ne0 .
\]
**定理。** 每个这样的实节点都满足
\[
          1+\frac{zJ(q)}{H(q)}
             \ \ge\ 1-B\,\frac{\Re A(\mathrm i q)}q
                         +\frac{\Im A(\mathrm i q)}{4q}.
\tag{1}
\]
特别地，当 \(B\Re A(\mathrm i q)/q\le1\) 时，双步归约要求的严格正性自动成立。这里 \(B>0\)，且 \(A\) 的每个极点为实数、留数严格负，故 \(\Im A(\mathrm i q)/q>0\)。

虚轴判据还给出同一绝对值两侧的不同作用。固定 \(s>0\)，若 \(\Re A(\mathrm i s)\ge0\)，则 \(-s\) 一旦是节点就有严格正号。若 \(\Re A(\mathrm i s)\le0\)，则 \(s\) 一旦是节点就有严格正号。此判据只给出充分条件。

## 同号极点

写 \(A=z-\sum_r c_r/(q-r)\)，其中 \(r\) 遍历 \(g\) 的非零根，\(c_r>0\)。先设 \(E(q)\ne0\)，令 \(w=u/(q-r),\ t=(q-r)/q,\ b=B-1\)，随各极点取值。由 \(A(0)=0\) 消去常数项，[节点展开式 (8)](diagonal-common-node-domain.md#极点逐项估计) 等价于
\[
  1+\frac{zJ}{H}
       =1+\sum_r \frac{c_r}{(q-r)^2}
                       \left(1-2w+B\,\frac q r\right).
\tag{2}
\]
同号极点 \(qr>0\) 的每一项都非负。若 \(w\le1/2\) 直接成立，否则由前文 (3) 的平方和约束，
\[
 (1+2t^2)w^2+b^2\le1+tw+b,
\tag{3}
\]
从而
\[
 1-2w+B(1+t)
     \ge (1-w+t/2)^2+(b+t/2)^2+(2w^2-1/2)t^2\ge0.
\]
又 \(q/r=1/(1-t)\ge1+t\)，故得所述结论。

## 将两侧极点一同估计

以下不分极点符号，证明
\[
              (1-2w)\bigl(1+(1-t)^2\bigr)+2B-t^2/4\ge0 .
\tag{4}
\]
记
\[
   P=2-2t+t^2,\qquad L=1+2t^2,\qquad C=5-2t+3t^2/4.
\]
由 (3)，
\[
       L(w-t/(2L))^2+(b-1/2)^2\le(5+t^2/L)/4 .
\]
故 (4) 左侧用 Cauchy–Schwarz 不等式下估为
\[
            C-tP/L-\sqrt{(5+t^2/L)(1+P^2/L)} .
\]
为说明此量非负，直接展开得
\[
 16L\left[(C-tP/L)^2-(5+t^2/L)(1+P^2/L)\right]
   =t^2\left[18t^2(t-10/3)^2+209t^2-704t+616\right].
\]
最后的二次式判别式为 \(-19360\)，首项系数正。因此 \(C-tP/L\) 不为零，且在 \(t=0\) 为正，证明 (4)。

由于 \(\sum_r c_r/r=-z\)，有
\[
      \frac{\Re A(\mathrm i q)}q
            =-\sum_r\frac{c_r q}{r(q^2+r^2)},\qquad
      \frac{\Im A(\mathrm i q)}q
            =\sum_r\frac{c_r}{q^2+r^2}.
\]
将 (2) 减去 (1) 的右侧，所得恰为
\[
          \sum_r\frac{c_r}{(q-r)^2\bigl(1+(1-t)^2\bigr)}
           \left[(1-2w)\bigl(1+(1-t)^2\bigr)+2B-t^2/4\right].
\]
由 (4) 得 (1)。当 \(E(q)=0\) 时，按[前文的单根扰动](diagonal-common-node-domain.md#极点逐项估计)移动该节点所重合的 \(g\) 的根。扰动保持 \(A(0)=0\)，且虚轴取值和 (1) 左侧都连续，令扰动趋于零即可。∎
