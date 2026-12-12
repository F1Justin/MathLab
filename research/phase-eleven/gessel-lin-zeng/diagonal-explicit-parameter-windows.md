# 全时间的显式正参数区间

采用[双步归约](diagonal-two-step-reduction.md)的递推
\[
 D=q(q-1),\quad F_0=G_0=q,\quad
 F_{j+1}=qD G_j',\qquad G_{j+1}=F_{j+1}+zD F_j'.
\]
撇号表示对 \(q\) 求导。记 \(h_d=\sum_{i=1}^d i^{-1}\)，\(h_d^{(2)}=\sum_{i=1}^d i^{-2}\)，并令
\[
 \begin{gathered}
 T_d=(d+1)^2 h_d^{(2)}-(d+1),\qquad
 R_d=(d+1)^2\sum_{1\le i<j\le d+1}\frac1{ij},\\
 \varphi=\frac{1+\sqrt5}2,\qquad
 \lambda=2\big(\sqrt{1+\varphi^{-2}}-1\big).
 \end{gathered}
\]

**定理。** 给定任意整数 \(d\ge1\)，若
\[
 \boxed{\quad
  0<z\le\frac{\lambda}{16T_d}
  \qquad\text{或}\qquad
  z\ge\max\bigl\{\varphi^2 R_d,\ 2(2+\sqrt6)(d+1)h_d\bigr\},
       \quad}
\tag{1}
\]
则每个 \(1\le j\le 2d+1\) 的 \(F_j(q,z)\) 对 \(q\) 全实根，非零根简单。更强地，每个这样的奇数 \(j=2l+1\) 都满足双步归约的条件 (4)，即 \(F_j',G_j'\) 的非零根都实且简单，原点重数分别为 \(l+1,l\)，并且
\[
 \frac{G_j'}{F_j'}=1+\sum_{F_j'(r)=0}\frac{b_r}{q-r},
       \qquad b_r>0
\]
对每个不同的根都有一项。

这把[两个正参数端点](diagonal-endpoint-sharp-threshold.md#两个极限与正参数端点)的存在性邻域明确到所有时间。式 (1) 的小端上界为 \(\Theta(d^{-2})\)，大端下界为 \(\Theta(d^2\log^2 d)\)。中间的正参数区间仍须另证，才能用双步归约得到整个猜想。

## 两侧极点距原点的下界

先固定 \(n=2d-1,\ N=n+1=2d\)，记 \(f=F_n',\ g=G_n'\)。本节只用 \(z>0\)，不假设双步归约中的交错。由[固定时间恒等式](diagonal-endpoint-sharp-threshold.md#两个极限与正参数端点)及 \(F_N=qDg\)，有
\[
 g(q,z)=q^{2N-2}\sum_{m=0}^{d}(z/q)^m
           A_{N-m,N-2m}(1-1/q).
\]
对 \(B,S\subseteq[N-1]\)，写
\[
 W(B,S)=\prod_{j=1}^N
       \bigl(j+|B\cap[j-1]|-|S\cap[j-1]|\bigr).
\]
下文 \(S\) 始终无相邻元素。由[二元路径公式](diagonal-binary-paths.md)，在 \(q\ne0\) 时，\(g\) 的零点等价于
\[
          \sum_B(-q)^{|B|}\sum_S (z/q)^{|S|}W(B,S)=0.
\tag{2}
\]
我们证明对 \(g\) 的每个非零实根 \(r\) 有
\[
                      r>0\implies r\ge1/T_d,\qquad
                      r<0\implies |r|\ge z/R_d.
\tag{3}
\]

令 \(S_*=\{1,3,\ldots,2d-1\}\)，这是唯一有 \(d\) 个元素的独立集。每个前缀上它的计数都最大。固定 \(S\)，记 \(C_j=\sum_{|B|=j}W(B,S)\)。对 \(p\notin B\)，有
\[
 \frac{W(B\cup\{p\},S)}{W(B,S)}
       \le\frac{W(\{p\},S_*)}{W(\varnothing,S_*)}.
\]
因为每个受影响的因子的倍数都是 \(1+1/a\)，而原因子 \(a\) 在 \(B=\varnothing,S=S_*\) 时最小。此时第 \(j\) 个因子是 \(\lceil j/2\rceil\)，故右侧在 \(p=2i-1\) 时为 \((d+1)^2/(i(i+1))\)，在 \(p=2i\) 时为 \((d+1)^2/(i+1)^2\)。对 \(1\le p<N\) 求和正好是 \(T_d\)。于是 \((j+1)C_{j+1}\le T_d C_j\)。当 \(0<q<1/T_d\) 时，\(\sum_j C_j(-q)^j\) 为首项正且项的绝对值严格递减的交错和。在 (2) 中先对 \(B\) 求和便得正根下界。

再固定 \(B\)，置 \(P_B(y)=\sum_S W(B,S)y^{|S|}\)。由[二元路径定理](diagonal-binary-paths.md#逐步变参数的交错)，它有 \(d\) 个简单负根。前缀比较还给出
\[
       \frac{W(B,S)}{W(B,S_*)}
                   \le\frac{W(\varnothing,S)}{W(\varnothing,S_*)}
\tag{4}
\]
对每个 \(S\) 成立，因为左侧每个因子之比形如 \((a+h)/(b+h)\)，其中 \(a\ge b>0,\ h\ge0\)。

可以把 \(S\) 看成长度 \(N\) 的铺砖，其中每个 \(s\in S\) 是一块双格砖的起点，剩下的位置各用单格砖填满。\(W(\varnothing,S)\) 的第 \(j\) 个因子是覆盖该格的砖的序号。若有 \(d-i\) 块双格砖，便有 \(2i\) 块单格砖，共 \(d+i\) 块砖。遍历单格砖在砖序中的位置即得
\[
       [y^{d-i}]P_{\varnothing}(y)
             =(d+i)!^2\,e_{2i}(1,1/2,\ldots,1/(d+i)),
\tag{5}
\]
其中 \(e_j\) 为初等对称函数。由 (4)、(5)，\(P_B\) 的全部负根的绝对值之和为
\[
        \frac{[y^{d-1}]P_B}{[y^d]P_B}\le R_d .
\]
故若 \(q<0\) 且 \(|q|<z/R_d\)，所有 \(P_B(z/q)\) 都具有严格符号 \((-1)^d\)。在 (2) 中先对 \(S\) 求和便得负根下界。

## 归约所需的节点

从现在起假设当前奇数步 \(n\) 满足双步归约的条件 (4)。沿用[统一节点区域](diagonal-common-node-domain.md)的
\[
 E=qDg,\quad H=D E',\quad J=(qD(D f)')',\quad A=zf/g .
\]
令 \(q\ne0\) 为 \(H'\) 的实根，置 \(a=E(q)/(qE'(q)),\ b=qa/(q-1),\ B=1+b\)。由该文的 (4)、(5) 及极点展开式，有
\[
  2a^2+b^2\le1+a+b,\qquad
  |a|<5/4,\qquad
  0<B\le
      \begin{cases}2,&q<0,\\\varphi^2,&q>0,\end{cases}
 \qquad
             A=z-\sum_{r\ne0:\, g(r)=0}\frac{c_r}{q-r},\quad c_r>0 .
\tag{6}
\]
所有正节点均小于一。由[同号极点估计](diagonal-imaginary-node-test.md#同号极点)，在
\(M=1+zJ(q)/H(q)\) 中，同号极点的贡献非负。因此
\[
            M\ge 1+\sum_{qr<0}
                    \frac{c_r}{(q-r)^2}
                    \left(1-\frac{2a}{1+s}-\frac B s\right),
                \qquad s=\frac{|r|}{|q|}.
\tag{7}
\]
即使 \(q\) 同时是 \(E\) 的根，右侧也只含异号极点，用该文的单根扰动后取极限即得。

若 \(q>0\) 且 \(s\ge\varphi^2\)，则括号非负。确实，\(a\le0\) 时直接用 (6)。若 \(a>0\)，则 \(b<0\)，(6) 给 \(a\le1\) 且 \(B<1\)，用 \(2/(1+s)+1/s\le1\) 即可，因为 \(\varphi^2>1+\sqrt2\)。若 \(q<0\) 且 \(s\ge4\)，用 \(|a|<5/4,\ B\le2\) 也得到括号非负。由 (3)，下列节点均有 \(M\ge1\)：
\[
                   0<q\le\frac z{\varphi^2R_d},
             \qquad -\frac1{4T_d}\le q<0 .
\tag{8}
\]

再考察负节点的远端。由 \(F_n\) 与 \(g\) 在原点的最低阶项，
\[
 \begin{aligned}
      F_n(q,z)&=-z^{d-1}(d!)^2 h_d\,q^{d+1}+O(q^{d+2}),\\
      g(q,z)&=-z^d(d!)^2 q^{d-1}+O(q^d).
 \end{aligned}
\]
第一行使用长度 \(2d-1\) 的铺砖，\(d-1\) 块双格砖与一块单格砖给出的总权为 \((d!)^2 h_d\)。第二行用 (5) 的 \(i=0\)。于是
\[
                          \sum_r c_r/r^2=A'(0)=(d+1)h_d .
\tag{9}
\]
当 \(q<0\) 时，(7) 中每一项至少为 \(-2c_r/(|q|r)\)，因为
\[
                 \frac{(2a/(1+s)-1)s+B}{(1+s)^2}
                        \le\frac{3s/2+2}{(1+s)^2}\le2 .
\]
又 \(g\) 的正根都小于一。这可由 \(G_n'\) 在 \(q-1\) 的幂基底下系数非负及 \(g(1)>0\) 直接看出。故
\[
                M\ge1-\frac2{|q|}\sum_{r>0}\frac{c_r}r
                    >1-\frac{2(d+1)h_d}{|q|}.
\tag{10}
\]

最后给正节点距原点的下界。若全实根多项式 \(P\) 在零点有 \(c\) 重根、正根均不小于 \(u>0\)，且总次数为 \(p\)，则 \(P'\) 的每个正根均不小于 \(cu/p\)。在 \(0<x<cu/p\) 上，
\[
                     P'(x)/P(x)\ge c/x-(p-c)/(u-x)>0 .
\]
对 \(E\) 和 \(H\) 依次使用这个事实。两者在原点的重数均为 \(d+1\)，次数分别为 \(4d+1,4d+2\)，且从 \(E'\) 到 \(H\) 新增的正根是一。由 (3) 得
\[
        q>0,\ H'(q)=0\quad\Longrightarrow\quad
        q\ge\frac{(d+1)^2}{(4d+1)(4d+2)T_d}>\frac1{16T_d}.
\tag{11}
\]

## 从节点到全部较早时间

[统一节点定理](diagonal-common-node-domain.md)已给出
\[
          q>0,\quad z/q\le\lambda
          \qquad\text{或}\qquad
          q<0,\quad z/|q|\le2+\sqrt6
            \quad\Longrightarrow\quad M>0.
\tag{12}
\]
若 \(z\le \lambda/(16T_d)\)，正节点由 (11)、(12) 处理。负节点在 (8) 范围之外时 \(z/|q|<4T_d z\le\lambda/4\)，仍可用 (12)。

若 \(z\) 满足 (1) 的大端条件，则因正节点均小于一，(8) 覆盖所有正节点。对负节点，\(|q|\ge2(d+1)h_d\) 时使用 (10)，其余节点使用 (12)。

所以当前奇数步的所有非零节点都满足 \(H(H+zJ)>0\)。[双步归约](diagonal-two-step-reduction.md#奇数步的有理函数)给出下一奇数步的同一严格交错及中间偶数步的实根性。具体地，\(F_{n+1}=qDg\) 与 \(G_{n+1}=D(qg+zf)\) 的非零根简单，后一式用 \(q+zf/g\) 的严格递增性。因而 \(F_{n+2}=qD G_{n+1}'\) 的非零根也简单，点一的简单性由 \(G_{n+1}'(1)>0\) 保证。起步 \(n=1\) 对全部 \(z>0\) 都满足假设。由于 \(T_d,R_d,(d+1)h_d\) 随 \(d\) 增加，对给定 \(d\) 满足 (1) 的同一个 \(z\) 可以逐步从一推到 \(2d+1\)。∎
