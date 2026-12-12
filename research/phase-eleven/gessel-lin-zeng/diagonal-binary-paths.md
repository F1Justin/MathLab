# 固定时间对角的二元路径公式

取 \(n\ge1,\ 0\le m\le\lfloor n/2\rfloor\)。记 \([j]=\{1,\ldots,j\}\)，没有相邻元素的集合称为独立集。对 \(B,S\subseteq[n-1]\) 记
\[
              W(B,S)=\prod_{j=1}^n
                  \left(j+|B\cap[j-1]|-|S\cap[j-1]|\right).
\]
每个因子至少为一。

**定理。** 等权 Jacobi–Stirling 下降多项式满足
\[
 u^{n-1} A_{n-m,n-2m}(1+1/u)
       =\sum_{B\subseteq[n-1]}u^{|B|}
                 \sum_{\substack{S\subseteq[n-1]\ \text{独立}\\|S|=m}}
                                   W(B,S).
\tag{1}
\]
任意固定 \(B\) 时，对 \(S\) 求和的多项式
\[
             P_B(y)=\sum_{S\ \text{独立}}W(B,S)y^{|S|}
\tag{2}
\]
具有 \(\lfloor n/2\rfloor\) 个简单负根。特别地，(1) 中的 \(u\) 的每一个幂次都由这族实根多项式的系数之和给出。

## 逐步变参数的交错

推广[对角阈值定理](diagonal-endpoint-sharp-threshold.md)的参数，允许每一步有独立的 \(\gamma_j\ge1/2\)。置 \(p_0=1,\ p_j=p_{j-1}+\gamma_j\)，\(D_j=t^{\gamma_j}\partial_t\)。令
\[
 W_0=t,\quad W_1=tD_1 W_0,\qquad
 W_j=t D_j(W_{j-1}-D_{j-1}W_{j-2}).
\]
仍有 \(W_j=t^{p_j}B_j(-1/t)\)，且
\[
 C_j=(p_j-y\partial_y)B_j,\qquad
          B_j=(p_{j-1}-y\partial_y)(B_{j-1}+y C_{j-2})
          \quad(j\ge2),\quad B_0=B_1=1.
\tag{3}
\]
原证明的比值改写为
\[
       \frac{W_j}{D_j W_{j-1}}
        =t\left(1-\frac{(D_{j-1} W_{j-2})'}{W_{j-1}'}\right)
        =t\frac{B_j(-1/t)}{C_{j-1}(-1/t)} .
\]
右侧的导数比恰由上一步比值的倒数
\(D_{j-1}W_{j-2}/W_{j-1}\) 的部分分式得到。仅用到了
\(p_{j-1}>\lfloor j/2\rfloor\)、\(p_j-\lfloor j/2\rfloor\ge1\) 且后者在奇步严格大于一。故[同一交错证明](diagonal-endpoint-sharp-threshold.md#根与导数根之间的严格交错)逐步适用，\(B_j\) 的根全简单负，且与 \(C_{j-1}\) 严格交错。

现在取 \(\gamma_j=1+\mathbf1_{j\in B}\)。于是 \(p_{j-1}=j+|B\cap[j-1]|\)。将 (3) 在最后一步分成两项。第一项未选 \(j-1\)，最后一个因子即 \(p_{j-1}-|S|\)。第二项选了 \(j-1\)，故 \(j-2\) 未选，末两个因子为
\[
               (p_{j-1}-|S|)(p_{j-2}-(|S|-1)).
\]
归纳得 \(B_n=P_B\)，证明 (2) 的断言。

## 从路径返回原阵列

用[对角恒等式 (6)](diagonal-endpoint-sharp-threshold.md#两个极限与正参数端点)，令 \(t,z>0,\ u=zt\)，则
\[
 \frac{-a_n(-zt,z)}{z^{n+1}}=
       t^{n+1}(1+u)u^{n-1}
       \sum_{m=0}^{\lfloor n/2\rfloor}
           (-1/t)^m A_{n-m,n-2m}(1+1/u).
\tag{4}
\]
左侧由同一节的递推给出，算子均为
\(D_j=t\partial_t+z t^2\partial_t\)。在每个展开项中 \(D_1,\ldots,D_n\) 各出现一次，故可按取第二项的位置集展开。先取 \(B\subseteq[n-1]\)，再合并第 \(n\) 个算子的两种选择。根据上节，其总贡献为
\[
                     t^{n+1}(1+u) u^{|B|}P_B(-1/t).
\]
与 (4) 比较。因 \(u,t\) 可在正半轴独立变化，取 \((-1/t)^m\) 的系数即得 (1)。∎

取补集 \(I=[n-1]\setminus B\)，令 \(X^I=\prod_{j\in I}X_j\)，则 (1) 定义了原阵列的一个多仿射细化
\[
 \mathcal P_n(\mathbf X,y)=
      \sum_{I\subseteq[n-1]}X^I
         \sum_{S\ \text{独立}}y^{|S|}
              \prod_{j=1}^n\bigl(2j-1-|I\cap[j-1]|-|S\cap[j-1]|\bigr),
 \qquad
 \mathcal P_n(X,\ldots,X,y)
       =\sum_m A_{n-m,n-2m}(1+X)y^m.
\]
多仿射性指每一个 \(X_j\) 的次数至多一。每个 \(X^I\) 系数在 \(y\) 上全实根。全部变元的联合稳定性仍需证明。
