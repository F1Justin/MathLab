# 非等阶厚广义四边形的两侧行权

设 \(F\) 为有限 \({\rm GQ}(s,t)\) 的点线关联图。利用对偶，令 \(2\le s<t\)。置
\[
       P=s+1,\quad Q=t+1,\quad C=PQ,\quad p=st,\quad
       k=2p+1=\gamma(F).
\]
支配数和等号结构分别见[支配数定理](generalized-quadrangle-domination.md)与[最小支配集分类](generalized-quadrangle-minimum-sets.md)。

**定理。** 对任意有限简单图 \(H\)，任意支配 \(F\square H\) 的集合 \(D\) 和非负列成本 \(z_h\)，有
\[
 \sum_{h\in V(H)}z_h |S_h|\ge k\gamma_z(H),\qquad
 S_h=\{v:(v,h)\in D\}.
\]
其中 \(\gamma_z(H)\) 为支配集的最小成本。普通下界满足
\[
                      \gamma(F\square H)\ge k\gamma(H)+b(H)
\]
其中 \(b(H)\) 为含边连通分量数。

## 要控制的列费用

沿用[两份行投影](vertex-cuts-and-plane-incidence.md#两份支配集和一个点割)。每个点行的两份支配集各赋权 \(k/(4P(p+1))\)，每个线行的两份各赋权 \(k/(4Q(p+1))\)。因为两侧各有 \(P(p+1),Q(p+1)\) 个顶点，合计权重为 \(k\)。

固定一列 \(S=S_h\)，设其含 \(a\) 点、\(b\) 线，置 \(m=a+b,\ r=k-m\)。令
\[
 U=V(F)\setminus N_F[S],\quad B=N_F[U],
\]
其点、线数分别为 \(x,y\) 和 \(X,Y\)。写
\[
                   W=Qx+Py,\qquad L=W+QX+PY .
\]
每行两份支配集在该列合计出现 \(2-\mathbf1_U-\mathbf1_B\) 次。该列使用的总权重为 \(k-kL/(4C(p+1))\)。因此只需证明
\[
              L> C(2+2/k)r\qquad(0<m<k).                           \tag{1}
\]
空列出现零次，\(m\ge k\) 时权重至多 \(k\)，\(m>k\) 时也有严格余量。完成 (1) 后按列成本加权即得带权结论。若连通有边的搭档在普通下界取等，则非空列均恰有 \(k\) 个令牌，形成一个最小支配集。因 \((P+Q)(p+1)>2k\)，每个空列有至少三个非空邻列。如非空列内有边，删除一端仍支配。否则任选空列替换其两个非空邻列，仍能支配。这排除了取等，按分量求和即得普通下界。

## 少一枚的列

若 \(r=1\)，则 \(U\ne\varnothing\)。若 \(U=\{u\}\)，则 \(S\cup\{u\}\) 是最小支配集。由分类定理，它来自一面旗。其中每个顶点至少有一个自身以外、仅被它支配的邻点。以旗上选了点为例，该点有旗上的线作证。其余选点有不过旗上点的线作证，选线有不在旗上线上的点作证。另一方向对偶。因此删去 \(u\) 至少遗漏两点，矛盾。

若遗漏集两侧均有顶点，仅取其中一点一线，便有
\(L/C\ge 2+1/P+1/Q>2+2/k\)。若恰遗漏同侧两顶点，二者不能有公共邻居 \(v\)。否则 \(S\cup\{v\}\) 是最小支配集，而 \(v\notin U\) 且 \(v\notin S\)，这与最小支配集独立矛盾。所以此时 \(L/C\ge 2+4/Q\)。若同侧遗漏至少三个顶点，计这三个顶点，它们的开邻域两两交至多为一，故 \(L/C\ge 3+6/Q-3/P>2+2/k\)。这处理了 \(r=1\)。

## 三个局部估计

以下均有 \(2\le r<k\)。第一个估计来自[长三路的中间边计数](generalized-quadrangle-incidence.md#一条长三的路至多支付一条边)。令
\[
 E=C(p+1)-Qa-Pb-ab .
\]
由该计数及直接覆盖，
\[
 \begin{aligned}
    W&\ge E+e(U),\qquad x\ge P(p+1-b)-a,\qquad y\ge Q(p+1-a)-b,\\
    W&\ge 2C(p+1)-Cm-Qa-Pb,                                        \tag{2}
 \end{aligned}
\]
其中 \(e(U)\) 为 \(U\) 内的边数。在 \(U\) 与外界之间的 \(W-2e(U)\) 条边中，外端点都在 \(N_F[S]\setminus S\)。故每个外端点至少有一个邻居在 \(S\)，至多把其度数的 \(t/(t+1)\) 用在 \(U\) 上。于是 \(W-2e(U)\le t(L-2W)/Q\)，给出
\[
                tL\ge(t-1)W+2Q E\ge(3t+1)E .                       \tag{3}
\]

第二个估计沿用[未含选点的线的分摊](generalized-quadrangle-domination.md#未含选点的线)，这次只要求覆盖 \(B\) 之外的点。若 \(Pt+1-a>0\)，则
\[
              X\ge P(p+1)-a-sb-\frac{b}{Pt+1-a}.                    \tag{4}
\]
事实上，取所有不含选点的线，包括未选的。这些线中未选的均在 \(U\) 内，故不经过 \(B\) 外的点。因此对 \(B\) 之外的点，按原分摊法计权，每条不含选点的已选线仍然至多贡献 \(s+1/(Pt+1-a)\) 个点。含选点的已选线至多贡献 \(s\) 个未选点，故得 (4)。交换点线给出 \(Y\) 的相应估计。

第三个估计控制若干线覆盖的不同点数。取任意 \(y\) 条线，记它们共覆盖 \(h\) 个点，各点的重数为 \(c_i\)，则
\[
         h^2+P(s-1)h\ge sP^2 y,\qquad
         h\ge Py-\binom y2,\qquad h\ge\frac{P^2y}{s+y}.              \tag{5}
\]
第一个不等式在 \(y=0\) 时显然，非空时使用
\[
                 s\sum_i c_i(c_i-1)\le y(h-P).
\]
左侧取有序的两条相交线，再从第一条线上选一个异于交点的点。该点与第二条线唯一确定第一条线。由 \(\sum c_i=Py\) 和 Cauchy–Schwarz 不等式得到 (5) 的首式。后两式分别来自两线至多共一点及 \(\sum c_i^2\le Py+y(y-1)\)。

记 \(Z=(L-W)/C=X/P+Y/Q\)，则 (5) 应用于遗漏的线以及对偶地用于遗漏的点，给出
\[
 \begin{aligned}
    x+y&\le (X/P)\left(1+\frac{X/P-1}{s}\right)
          +(Y/Q)\left(1+\frac{Y/Q-1}{t}\right)\\
       &\le Z\left(1+\frac{Z-1}{s}\right) .                         \tag{6}
 \end{aligned}
\]
最后一步在 \(Y/Q\ge1\) 时由 \(s\le t\) 直接成立。若 \(Y/Q<1\)，则 \(x=0\)，只用 \(y\) 的上界与右侧关于 \(Z\) 的单调性。

## 参数范围

由[最小支配集分类中点图的重数](generalized-quadrangle-minimum-sets.md#第二种情形与点图重数矛盾)得
\[
                       s+t\mid st(s+1)(t+1),\qquad t\le s^2.         \tag{7}
\]
第二式是 Higman 界，在这里也可直接验证。令 \(M\) 为点图的邻接矩阵。以对角元 \(1\)、邻接元 \(-1/s\)、其余元 \(1/s^2\) 构成矩阵 \(K\)。在常向量及 \(M\) 的 \(s-1\) 特征空间上它为零，在 \(-t-1\) 特征空间上为正，故 \(K\) 半正定。逐项平方仍半正定，因为 Gram 向量可换成其张量平方。在 \(-t-1\) 特征空间上逐项平方矩阵的特征值为 \((s^2-1)(s^2-t)/s^4\)。该空间非零，因为点图的迹为零，故 \(t\le s^2\)。

若 \(r\ge4t\)，由 (2)、(3)，
\[
         L\ge4C(p+1)-(1-1/t)Cm-(3+1/t)(Qa+Pb)-2(1+1/t)ab .
\]
右边减去 (1) 的目标，使用 \(Qa+Pb\le Qm,\ ab\le m^2/4\)，差至少为
\[
       (1+1/t)m\bigl(C-3Q+2-m/2\bigr)
       =(1+1/t)m\bigl(s-2t+(r-1)/2\bigr)>0 .
\]

## 大参数的统一估计

设 \(s\ge30\)。写 \(i=p+1-a,\ j=p+1-b\)，则 \(i+j=r+1\)，且
\[
 E=(p+1)(r-1)+Qi+Pj-ij
 \ge (p+1)(r-1)+\frac{P+Q}{2}(r+1)
                    -\frac{(r+1)^2+(t-s)^2}{4}.                    \tag{8}
\]

若 \(s\le r\le 4t\)，(8) 的下界关于 \(r\) 为凹函数。在 \(r=s\) 处，\((t-s)^2\le t^2\le pr\)，且 \((P+Q)(r+1)/2\ge(r+1)^2/4\)，下界至少为 \(pr(3/4-1/s)\)。在 \(r=4t\) 处，\((t-s)^2/(4pr)\le 1/(16s)\)，而 \((r+1)^2/(4pr)\le 1/s+3/(4s^2)\)。故该处也至少为 \(pr(3/4-1/s)\)。于是在整段内，由 (3) 得
\[
             L/(Cr)\ge3\left(\frac{s}{s+1}\right)^2(3/4-1/s)
                       >2+2/k ,
\]
末式用 \(s\ge30,\ k\ge1801\)。

若 \(2\le r\le s\)，假设 (1) 失败。则 \(Z\le 2.01r\)，由 (6)
\[
                   W\le Q(x+y)\le 2.01\cdot3.01 Qr<pr/4 .
\]
若 \(i\ge0\)，则 \(Qi+Pj-ij\ge P(r+1)-(r+1)^2/4\ge0\)，与 \(W\ge E\) 矛盾。故有 \(i=-l<0\)。由 (8) 的等式与 \(W\ge E\) 得
\[
               l(t-s-r-1-l)>pr/4 .
\]
特别地 \(l>sr/4,\ t-l>s+r+1\)。由 (4) 及 \(b=p-r-l\)，
\[
       X\ge s(r+1)+(s-1)l-\frac b{t-l}
        \ge sr+(s-2)l > 2.01Pr .
\]
这里 \(b/(t-l)\le st/(t-l)\le s+l\)。这又与 \(X/P\le Z\) 矛盾。

## 剩余整数范围

对 \(2\le s<30,\ s<t\le s^2\) 使用[整数检查脚本](check_generalized_quadrangle.py)。下面给出它检验的全部必要条件。令
\[
         A=\left\lfloor\frac{4C(p+1)r}{k}\right\rfloor.
\]
若 (1) 失败，则 \(L\le A\)。对满足 (7) 的参数，遍历 \(2\le r<\min(4t,k)\)，置 \(m=k-r\)。由 \(a+b=m\) 有
\[
   E\ge C(p+1)-Pm-\left\lfloor(m+t-s)^2/4\right\rfloor.
\]
先用这个下界检验 (3) 的末式。对通过的 \(r\)，遍历 \(0\le a\le m\)，置 \(b=m-a\)。以 (2) 中的点线下界与零各取最大值，得到 \(x_0,y_0\)，并令 \(W_0=\max(E,Qx_0+Py_0)\)。以 (4) 和其对偶的向上取整值分别再与 \(x_0,y_0\) 取最大值，得到 \(X_0,Y_0\)。若相应分母非正，则跳过该侧的 (4)。必要条件为
\[
 \begin{gathered}
   (t-1)W_0+2QE\le tA,\qquad 2W_0\le A,\qquad W_0+QX_0+PY_0\le A,\\
   r\le x+y\le
   \left\lfloor\frac{(A-W_0)((s-1)C+A-W_0)}{sC^2}\right\rfloor .
 \end{gathered}
\]
最后一式下界来自 \(S\cup U\) 支配 \(F\)，上界来自 (6)。

最后遍历满足上述和的范围及 \(x\ge x_0,\ y\ge y_0,\ W_0\le Qx+Py\le A/2\) 的整数对。记 (5) 和其对偶给出的开邻域大小的整数下界为 \(h_P,h_L\)，均取三个下界之最大值。由 (2) 有 \(e(U)\le e_*=\min(xy,W-E)\)。因同时在遗漏集和对侧遗漏顶点的开邻域内的顶点至多有 \(e_*\) 个，
\[
      X\ge\max(X_0,x,h_P,x+h_P-e_*),\qquad
      Y\ge\max(Y_0,y,h_L,y+h_L-e_*).
\]
将这两式代回 \(W+QX+PY\le A\) 即是最后一步。所有取整均用整数除法或整数平方根。

[Kanako 复算记录](verification/generalized-quadrangle-kanako.log)使用命令 `python3 -B check_generalized_quadrangle.py`。通过 (7) 的候选阶数对有 586 个。先按 \(r\) 筛余 3689 个三元组，再按 \(a,b\) 筛余 19 个五元组，检验 \(x,y\) 后无一保留。因此 (1) 在剩余范围也严格成立。∎
