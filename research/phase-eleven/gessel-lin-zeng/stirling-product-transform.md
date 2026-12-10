# 保留字母数的普通 Stirling 乘积公式

写 $h_j(n)=S(n+j,n)$，即变量 $1,\ldots,n$ 的完全齐次对称函数。为保留恰好 $m$ 个带横线字母的等权下降多项式，定义其 Jacobi–Stirling 对角系数

$$
p_{k,m}(n)=[z^{k-m}]\operatorname{JS}(n+k,n;z).
$$

对所有 $0\le m\le k$ 和 $n\ge0$，有

$$
p_{k,m}(n)=
\sum_{j=0}^{m}(-1)^j c_{k,m,j}\,h_j(n)h_{k+m-j}(n),
$$

其中 $c_{k,m,m}=1$，在 $0\le j<m$ 时

$$
c_{k,m,j}=\binom{k-j}{m-j}+\binom{k-j-1}{m-j-1}.
$$

特别地，仍开放的保留三字母列对应四项等式

$$
p_{k,3}
=\frac{(k+3)(k-1)(k-2)}{6}h_{k+3}
-\frac{(k+1)(k-2)}{2}h_1h_{k+2}
+(k-1)h_2h_{k+1}-h_3h_k .
$$

保留一字母时是 $p_{k,1}=(k+1)h_{k+1}-h_1 h_k$。这里下标 $m$ 计保留数，原猜想的 $i=k-m$ 计删除数。

## 证明

固定 $n$，令 $G_n(t)=\prod_{\ell=1}^n(1-\ell t)^{-1}=\sum_{j\ge0}h_j(n)t^j$。取形式变量 $\alpha,\beta$ 满足 $\alpha+\beta=t$、$\alpha\beta=-ut$，则

$$
G_n(\alpha)G_n(\beta)
=\prod_{\ell=1}^n(1-\ell t-u\ell^2t)^{-1}.
$$

右侧的 $[t^ku^m]$ 等于 $p_{k,m}(n)$。这是因为把 Jacobi–Stirling 的标准乘积
$\prod_{\ell=1}^n(1-v\ell(\ell+z))^{-1}$ 代入 $v=ut$、$z=1/u$，就得到右侧。[Gessel–Lin–Zeng，Jacobi–Stirling 对角生成函数](https://arxiv.org/pdf/1201.0622)

左侧只需取 $\alpha,\beta$ 的总次数 $k+m$ 部分，因为 $t$ 与 $u$ 在通常对称次数下均为一次。对 $j<(k+m)/2$，交换 $\alpha,\beta$ 的两项合并为

$$
h_j(n)h_{k+m-j}(n)(-ut)^j
\bigl(\alpha^{k+m-2j}+\beta^{k+m-2j}\bigr).
$$

记 $s_D=\alpha^D+\beta^D$，则 $s_0=2$、$s_1=t$，并且 $s_D=t s_{D-1}+ut s_{D-2}$。因此对 $D\ge1$，

$$
[u^a t^{D-a}]s_D
=\binom{D-a}{a}+\binom{D-a-1}{a-1}
\qquad(0\le a\le D/2),
$$

当 $a=0$ 时第二项取零。取 $D=k+m-2j$、$a=m-j$ 就得到所列系数。若 $k=m$、$j=m$，中间项 $h_m(n)^2(\alpha\beta)^m$ 只出现一次，仍给出 $c_{k,m,m}=1$。∎

## 对下降多项式的作用

令 $H_j(x)=\sum_{n\ge0}h_j(n)x^n$，符号 $\odot$ 表示逐项乘系数。对 $k\ge1$，上述恒等式给出

$$
\frac{xA_{k,k-m}(x)}{(1-x)^{2k+m+1}}
=\sum_{j=0}^m(-1)^j c_{k,m,j}\,(H_j\odot H_{k+m-j})(x).
$$

当 $m$ 固定时，右侧的项数与 $k$ 无关，且每项只使用第二类普通 Stirling 对角。对 $0\le n\le6$、$0\le m\le k\le10$ 的 462 个系数，以原乘积的动态规划逐项核对了公式。保留三字母的全参数实根性仍需控制这四项交替和的符号。[Gessel–Lin–Zeng，式 (2.6)](https://arxiv.org/pdf/1201.0622#page=5)
