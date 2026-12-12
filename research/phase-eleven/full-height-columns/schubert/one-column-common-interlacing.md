# 任意列高与低一秩空板的共同交错

**定理。** 设 \(n\ge2\)，\(A_i=P_i^{(1,1)}/(i+1)\)，\(v=(x^2-1)/4\)。令
\[
 J_{n,j}=A_n-A_j A_{n-j},\qquad
              U_{n,H}=\sum_{j=1}^{H}J_{n,j},\qquad 1\le H<n .
\]
在每个 \(A_{n-1}\) 的零点 \(r\) 都有
\[
                           \frac{U_{n,H}(r)}{v(r)A_{n-2}(r)}>0.    \tag{1}
\]
因而每个 \(U_{n,H}/v\) 都严格交错 \(A_{n-1}\)。任取
\(w_1\ge w_2\ge\cdots\ge w_{n-1}\ge0\)，
\(A_n+\sum_j w_j J_{n,j}\) 都由 \(A_{n-1}\) 严格交错，换回 \(t\) 有 \(n\) 个简单负根。

在 Schubert 路径中，\(J_{n,j}\) 代表时刻 \(j\) 为正，\(U_{n,H}\) 对应一个高 \(H\) 的选中列。此前的[单切点定理](../../../priority-frontier/schubert/single_cut.md)对任意非负行权给出 \(A_n'\) 交错。[相邻单列定理](../../../priority-frontier/schubert/discrete_cut_interlacing.md)在两行共享各时刻权重时比较实际两行。本定理的比较对象是 \(A_{n-1}\)，因此 **任意高度的单列项、[强制前缀](forced-prefix-convolution.md)和[最高三种列高](three-height-empty-interlacing.md)中的可行项可以独立赋非负权再相加**，空集权一。涉及多列的选择要逐集满足相应条件。

## 两个低频系数

记 \(\ell=n-2,\ u=1-x^2\)，取
\[
 c_n=\frac{n-1}{n+2},\qquad
 a_n=\frac{4c_n n(n+1)}{(n+3)(n+4)},\qquad
 b_n=c_n\left(\frac{4(n+1)(2n+3)}{(n+4)(n+3)}-2\right).
\]
在 \(A_{n-1}(r)=0\) 时，\(A_n(r)=-c_n A_{n-2}(r)\)。完整内部卷积为
\[
  (1-r^2)\sum_{j=1}^{n-1}
      A_j(r)A_{n-j}(r)/A_{n-2}(r)= a_n-b_n(1-r^2).                   \tag{2}
\]
这是因为 \(v\sum_{j=0}^n A_j A_{n-j}=A_{n+2}-xA_{n+1}\)，而节点处
\(A_{n+1}=(2n+3)rA_n/(n+3)\)。
我们将用 \(a_n,c_n\) 递增及 \(b_n<nc_n/2\)。最后一个不等式等价于 \(n^3-5n^2+24>0\)，在整数 \(n\ge2\) 上成立。

设 \(2H+1\le n\) 且 \(H\ge2\)。用[反向 Jacobi 递推](forced-prefix-convolution.md#反向-jacobi-多项式的系数比较)的 \(Q_i,C_\ell(a,b)\) 记
\[
           S_{n,H}(x)=u\sum_{j=2}^H A_j(x)Q_{j-2}(x).
\]
在节点处这就是 (2) 左边只求到 \(H\) 的值，因为 \(j=1\) 的乘积为零。令 \(x=(z+z^{-1})/2,\ h_k=[z^{2k}]S_{n,H}\)，记 \(c_i^*=[s^i]\sqrt{1-s}\)，负指标取零。逐项相乘并交换两坐标得
\[
               h_k=2\sum_{a+b\le H-2} C_\ell(a,b)
                             c^*_{b+2-k} c^*_{a+2+k}.               \tag{3}
\]
这里 \(h_0,h_1>0\)，且两者随 \(n\) 不增，因为两个平方根系数均为负，而 \(C_\ell(a,b)\) 随 \(\ell\) 不增。

对于 \(2\le k\le H\)，有 \(h_k<0\)。具体地，固定 \(a\)，写 \(b=k-2+t\)，则 \(0\le t\le M=H-a-k\)。当 \(M\ge0\) 时，
\(\ell-2a-b\ge2M+k+1-t\)。因此[前缀证明的 (4) 至 (6)](forced-prefix-convolution.md#每一个非零频率都严格为负)适用，给出
\(\sum_{t=0}^M c_t^* C_\ell(a,k-2+t)>0\)。
再乘以负的 \(c^*_{a+2+k}\) 即得。

由于 \(S_{n,H}(1)=0\)，代入 \(x=\cos\theta\) 得
\[
      -4h_1u\ \le\ S_{n,H}(x)
       =-4h_1u+2\sum_{k=2}^H(-h_k)(1-\cos(2k\theta))
       \ \le\ 2h_0+4h_1 .                                         \tag{4}
\]
在固定 \(H\) 时只须对 \(N=2H+1\) 控制两个低频系数。此时
\[
           S_{N,H}(x)=\tfrac12\{a_N(1-A_{N-1}(x))-b_Nu\}.             \tag{5}
\]
两边在 \(A_{N-1}\) 的每个根处都等于 (2) 的一半，在一处同为零，次数均至多 \(N-1\)，所以恒相等。由于 \(A_{N-1}\) 的 Laurent 展开含有严格为正的常数项和二次频率项，由 (5) 得
\[
                   4h_1<b_N/2,\qquad 2h_0+4h_1<a_N .
\]
利用单调性，(4) 对一切 \(n\ge N\) 给出
\[
                 -H c_n u < S_{n,H}(x)<a_n,\qquad -1<x<1.           \tag{6}
\]
这里用到 \(b_N/2<Nc_N/4\le Hc_n\)。\(H=1\) 时取 \(S_{n,1}=0\)，结论仍成立。

## 长前缀与权重

对 \(2H+1\le n\)，(6) 左边正是 (1) 所需的下界。其余情形 \(H\ge n/2\)，令 \(h=n-1-H\)，取 \(S_{n,0}=0\)。由 (2) 和 (6) 右边，在节点上有
\[
    -u\,U_{n,H}/A_{n-2}
       = (Hc_n-b_n)u+a_n-S_{n,h}>0 .
\]
这也覆盖了 \(n=2\)。故 (1) 总成立。取 \(w_n=0\)，按
\(\sum_j w_j J_{n,j}=\sum_H(w_H-w_{H+1})U_{n,H}\)
合并，即由 (1) 和端点符号得到共同交错。∎

## 改变相邻行的权重

对 \(n\ge3\) 和 \(-1\le s\le1\)，取 \(w_1=1,\ w_{j+1}=w_j(j+s)/(j+1)\)，记 \(V_n=\sum_{j=1}^{n-1} w_j J_{n,j}\)。对任意 \(T\ge0\)，比较
\[
                A_n+TV_n,\qquad A_{n-1}+bT V_{n-1}.
\]
**精确范围为 \(0\le b\le(n+s)/(n-2)\)**，其中 \(b\) 限于非负数。范围内相邻行严格交错，行差也严格交错旧行。越过上界，所有充分大的 \(T\) 都使旧行最大根超过新行最大根。

事实上，令 \(J_{n-1,0}=J_{n-1,n-1}=0\)。由分秩乘积法则，
\[
 {\cal D}_n J_{n,j}=(n-j)J_{n-1,j}+jJ_{n-1,j-1},
                 \qquad {\cal D}_n V_n=(n+s)V_{n-1}.
\]
各权非负不增，故 (1) 给出全射线共同交错，又因 \(w_1=1\) 存在只用一对上下步的路径。应用[降阶锐界](sharp-common-descent.md)即得。两端 \(s=-1,1\) 分别为只选首时刻和满高单列。

[核验器](check_one_column_common.py)在秩 3 至 40 直接重建全部高度的切点多项式，检查剥离项和整行的负余式链、全部短段的 Laurent 号型、中点恒等式和五种参数的端点交错。运行 `python3 -B check_one_column_common.py` 可复现 [Kanako 记录](../verification/one-column-common-kanako.log)。
