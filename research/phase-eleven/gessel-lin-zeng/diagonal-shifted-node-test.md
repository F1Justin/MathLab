# 在实节点附近取一次复值

采用[统一节点区域](diagonal-common-node-domain.md)的假定与记号。给定 \(n=2l+1,\ z>0\) 及 \(H'(q)=0,\ q\ne0\)，令
\[
 \begin{gathered}
 A=zf/g,\qquad Y=G_{n+1}/F_{n+1},\qquad
 M=1+zJ(q)/H(q),\\
 a=\frac{E(q)}{qE'(q)},\quad \kappa=\frac q{q-1},\quad
 b=\kappa a,\quad B=1+b,\quad c=l+2,\quad K=c+\kappa^2.
 \end{gathered}
\]
这里 \(A,Y\) 作为有理函数使用，\(Y(\xi)=1+A(\xi)/\xi\) 直接来自递推。

**定理。** 置
\[
 R=\frac5K,\qquad \sigma=\frac{2a-BR}{2(1+B)},\qquad
 \eta=\sqrt{R-\sigma^2},\qquad \xi=q(1+\sigma+\mathrm i\eta).
\tag{1}
\]
则 \(\eta>0\)，且
\[
       \boxed{\qquad
       M\ \ge\
       \frac{\Im\big[(\xi+B|\xi|^2/q)Y(\xi)\big]}{\Im \xi}.
             \qquad}
\tag{2}
\]
取值点的相对距离 \(|\xi/q-1|\le\sqrt{10/(n+3)}\)。此外，原[虚轴判据](diagonal-imaginary-node-test.md)可改为
\[
       M\ \ge\ 1-B\frac{\Re A(\mathrm i\sqrt2\,q)}q
                          +\frac{\sqrt2}{3}\frac{\Im A(\mathrm i\sqrt2\,q)}q .
\tag{3}
\]
式 (2) 右侧的严格正性、式 (3) 中两个非恒定项的和非负，任一都足以得出该节点所需的严格正号。全参数的符号问题尚未解决。

## 一个公共展开

暂设 \(E(q)\ne0\)。写 \(A=z-\sum_r c_r/(q-r)\)，其中各 \(c_r>0\)，\(r\) 遍历 \(g\) 的非零根。对每个极点置
\[
                  t=(q-r)/q,\qquad w=a/t .
\]
在[节点平方和](diagonal-common-node-domain.md#节点约束)中保留根 \(r\)、根一和全部 \(c\) 个原点，得
\[
                       w^2+Ka^2\le 1+a+b .
\tag{4}
\]
式中 \(K a^2=c a^2+b^2\)。

先允许任意实数 \(\sigma\) 和任意 \(\eta>0\)，置 \(R=\sigma^2+\eta^2,\ \xi=q(1+\sigma+\mathrm i\eta)\)。对任意实 \(\Gamma\)，把
\[
                   1-B\frac{\Re A(\xi)}q
                        +\Gamma\frac{\Im A(\xi)}{q\eta}
\tag{5}
\]
从 \(M\) 中减去。由[节点展开式 (8)](diagonal-common-node-domain.md#极点逐项估计)，差等于
\[
 \sum_r \frac{c_r}{(q-r)^2\big((t+\sigma)^2+\eta^2\big)}\,
                                 \mathcal N(t,w),
\]
其中
\[
\begin{aligned}
 \mathcal N
  &= (1-2w+B+Bt)\big((t+\sigma)^2+\eta^2\big)
                                  -t^2\big(B(t+\sigma)+\Gamma\big)\\
  &= (1+B+B\sigma-\Gamma)t^2
          +\big(2\sigma(1+B)+RB-2a\big)t
          +R(1+B-2w)-4\sigma a .
\end{aligned}                                                       \tag{6}
\]

## 消去一、二次项

先验证 (1) 有意义。由 (4)，\(b^2-b\le1+1/(4c)\)，故 \(B>1/4\)。另有
\[
 K a^2\le1+(1+\kappa)a\le1+\sqrt{1+1/c}\,\sqrt K\,|a| .
\]
因为 \(c\ge2\)，这给出 \(\sqrt K\,|a|<2\)。故 \(|a|<\sqrt R\) 且 \(R\le5/2<4\)。式 (1) 中的 \(\sigma\) 是 \(a,-R/2\) 的凸组合，两者都在 \((-\sqrt R,\sqrt R)\) 中，故 \(\eta>0\)。

在 (6) 中取 (1) 及 \(\Gamma=1+B+B\sigma\)，只剩常数项。由 (4)，
\[
\begin{aligned}
 \mathcal N
  &\ge R(B-w^2)-4\sigma a\\
  &\ge R(Ka^2-a)-4\sigma a\\
  &=\frac{a^2}{1+B}\left(R\big((1+B)K+\kappa\big)-4\right)\ge0 .
\end{aligned}
\]
最后一步用了 \(|\kappa|/K\le1/(2\sqrt c)\) 及
\(5(1+1/4-1/(2\sqrt2))>4\)。而 (5) 在此选择下正是 (2) 右侧，这是因为
\[
          (\xi+B|\xi|^2/q)Y(\xi)
          =\xi+B|\xi|^2/q+(1+B\overline\xi/q)A(\xi).
\]
相对距离估计由 \(K\ge c=(n+3)/2\) 即得。

## 任意取值点及虚轴加强

对任意 \(\sigma,\eta\) 如上，在 (5) 中可取
\[
 \Gamma=1+B+B\sigma
        -\frac{(R+4\sigma)^2}{4R}
        -\frac{(2-(R+2\sigma)\kappa)^2}{4RK}.
\tag{7}
\]
事实上，由 (4) 得
\(1+B-2w\ge(1-w)^2+Ka^2-a\)。代入 (6)，利用 \(a=tw,\ b=\kappa a\) 配方得
\[
 \mathcal N\ge
 R\left(1-w+\frac{R+4\sigma}{2R}\,t\right)^2
   +RK\left(a-\frac{2-(R+2\sigma)\kappa}{2RK}\,t\right)^2.
\]
这就证明了 (5) 为 \(M\) 的下界。

特别地，取 \(\sigma=-1,\ \eta=\sqrt2,\ R=3\)，则
\[
 \Gamma=\frac{11}{12}-\frac{(2-\kappa)^2}{12K}
         \ge\frac{11}{12}-\frac{1+4/c}{12}\ge\frac23 .
\]
因 \(\Im A(\xi)/(q\eta)>0\)，式 (3) 随即得到。若取 \(\sigma=0\)，(7) 给出的系数在
\(\eta^2=2/\sqrt{c+2\kappa^2}\) 达到其最大值
\[
                     1+B-\frac1{\sqrt{c+2\kappa^2}+\kappa}.
\]

当 \(E(q)=0\) 时，使用[前文的单根扰动](diagonal-common-node-domain.md#极点逐项估计)即得。此时 \(a=b=0\)，(1) 仍给出严格正的 \(\eta\)，所有非实取值均连续。∎
