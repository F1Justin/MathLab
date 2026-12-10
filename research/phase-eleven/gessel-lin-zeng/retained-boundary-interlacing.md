# 固定保留数的右端交错

固定保留数 $m\ge1$，令 $P_k=A_{k,k-m}$，以及 $E_t=A_{t,t}$（第二阶 Eulerian 多项式）。对所有充分大的 $k$，取

$$
J=\left\lfloor\frac{\sqrt{k}}{100\sqrt{m+1}}\right\rfloor,\qquad t=k+m-1.
$$

$P_k$ 按模从小到大的前 $J+1$ 个根均为简单负根。依次记为 $a_1>a_2>\cdots>a_{J+1}$，并令 $e_1>e_2>\cdots$ 为 $E_t$ 的负根，则

$$
a_j>e_j>a_{j+1}\qquad(1\le j\le J).
$$

特别地，这对仍开放的保留三字母列给出 $\lfloor\sqrt{k}/200\rfloor$ 个严格交错的右端间隙。Schubr 的公开摘要研究固定**删除数**的等权多项式，并给出四删比较的若干端部区间。此处固定的是**保留数**，对应另一侧的参数族。[Schubr，Extreme zeros and boundary interlacing](https://research.luminaryoddities.org/all-research?edition=1&paper=extreme-zeros-boundary-interlacing-jacobi-stirling-descent-polynomials)

## 系数的统一估计

令 $h_d(n)=S(n+d,n)$，$p_{k,m}(n)=[z^{k-m}]\operatorname{JS}(n+k,n;z)$，并定义

$$
b_n=h_t(n),\qquad c_n=\frac{p_{k,m}(n)}{\binom{k}{m}},\qquad
C_n=\frac{n^{n-1}}{(n-1)!},\qquad u_n=C_n n^t.
$$

两级数 $\sum_{n\ge1}b_n x^{n-1}$ 和 $\sum_{n\ge1}c_n x^{n-1}$ 的分子分别是 $E_t(x)$ 和 $P_k(x)/\binom{k}{m}$，分母均为 $(1-x)$ 的幂。[Gessel–Lin–Zeng，式 (2.6)](https://arxiv.org/pdf/1201.0622#page=5)

对 $n\ge1$，取独立随机变量 $B_\ell$，其中 $1\le\ell<n$ 且 $\Pr(B_\ell=b)=(1-\ell/n)(\ell/n)^b$，写 $S_n=\sum_{\ell<n}B_\ell$。在完全齐次对称函数 $h_t(n)$ 中，先指定各个小于 $n$ 的字母重数，剩下的位置全取 $n$。因此

$$
b_n=u_n\Pr(S_n\le t).
$$

同理在 $p_{k,m}(n)$ 中，给 $k$ 个按字母排序的位置挑出 $m$ 个，使这 $m$ 个位置上的字母额外乘一次。给定小字母重数后，额外因子的归一化平均值是从相应 $k$ 个位置抽取 $m$ 个互异位置时，所取字母除以 $n$ 后的乘积的期望。对 $0\le v_i\le1$，损失满足 $1-\prod v_i\le\sum (1-v_i)$。因此当 $S_n\le k$ 时，该平均值与 $1$ 的差至多为 $\frac{m}{k}\sum_{\ell<n}(1-\ell/n)B_\ell$。取期望后，上式中求和的均值为 $(n-1)/2$，从而

$$
0\le 1-\frac{c_n}{n u_n}
\le \Pr(S_n>k)+\frac{m(n-1)}{2k}.
$$

令 $H_{n-1}=\sum_{r=1}^{n-1}1/r$。对 $n\ge2$，由 $e^{1/(2n)}-1\le 2/(3n)$，有

$$
\log\mathbb E e^{S_n/(2n)}
=\sum_{\ell<n}-\log\left(1-\frac{\ell}{n-\ell}(e^{1/(2n)}-1)\right)
\le 2H_{n-1}.
$$

其中每项括号里的减量不超过 $2/[3(n-\ell)]$，用 $-\log(1-v)\le 3v$。$n=1$ 时 $S_n=0$。故记 $T_d(n)=\exp(-d/(2n)+2H_{n-1})$，就有

$$
0\le1-\frac{b_n}{u_n}\le T_t(n),
\qquad
\left|c_n-nb_n\right|
\le n u_n\left[T_k(n)+T_t(n)+\frac{m(n-1)}{2k}\right].
\tag{1}
$$

## 从原点定位两组根

为同时处理两级数，取 $L=t$ 或 $t+1$，用 $v_n=C_n n^L$ 作系数上界。各自的实际系数记作 $d_n$，即 $b_n$ 或 $c_n$。对 $1\le n\le2J+6$，其比值 $d_n/v_n$ 一致趋于 $1$。设

$$
w_j=\frac{v_j}{v_{j+1}}=\left(\frac{j}{j+1}\right)^{L+j}.
$$

$w_j$ 递增，因为对实数 $s>0$，

$$
\frac{d}{ds}\log\left(\frac{s}{s+1}\right)^{L+s}
=-\log(1+1/s)+\frac{L+s}{s(s+1)}
\ge\frac{L-1}{s(s+1)}.
$$

对 $j\le J+1$，有 $w_j/w_{j+1}\le q=10^{-6}$，而 $w_{J+2}\to0$。前一不等式由上式积分得到，因 $L-1\ge k/2$ 且 $J+4\le2\sqrt{k}/(100\sqrt{m+1})$，故指数至少为 $1250(m+1)$。由于 $C_n\le e^n$，在本文使用的这些小圆盘里级数绝对收敛。

令 $R_j=d_j/d_{j+1}$，取 $x=-R_jz$。在 $|z-1|\le1/8$ 上有 $w_j/2\le |x|\le2w_j$，因为 $R_j/w_j\to1$ 一致成立。除以 $d_j x^{j-1}$ 后，$n=j,j+1$ 两项之和为 $1-z$。其余各项用 $U_n=v_n|x|^{n-1}$ 控制。$n<j$ 和 $n>j+1$ 的尾部逐项衰减，公比至多 $2q$，且 $U_{j+1}\le2U_j$。尾部归一化后绝对值至多 $10q$。由 Rouché 定理，$|z-1|<1/8$ 内恰好一个零点。由实系数的共轭对称性，它是简单实根，且原坐标 $x<0$。

在分界圆 $|x|=\sqrt{w_j w_{j+1}}$ 上，同样的逐项比较使 $d_{j+1}x^j$ 严格支配其余所有项，因为两侧尾项比至多 $\sqrt q$，而 $d_{j+1}/v_{j+1}$ 趋于 $1$。故圆内恰有 $j$ 个零点，计重数。上述每个小圆盘的根分别落在对应的模长区间 $[w_j/2,2w_j]$，从而确实依次给出从原点起的前 $J+1$ 个根。

## 在比较多项式的根上定号

固定 $1\le j\le J$ 并取 $x=e_j$。本段用 $L=t$ 的 $w_j$ 和 $U_n=u_n|x|^{n-1}$。在 $n\le2J+6$ 的部分，(1) 中乘在 $u_n$ 前的系数至多

$$
\frac{m(2J+6)^2}{2k}+o(1)
\le\frac{8m}{10000(m+1)}+o(1).
$$

这里 $nT_k(n)$ 与 $nT_t(n)$ 在该范围一致趋零。又 $\sum_n U_n<4U_j$。在 $n>2J+6$ 的部分，使用 $|c_n-nb_n|\le n u_n$，而 $U_n/U_j\le 2(2q)^{n-j-1}$，故总贡献为 $o(U_j)$。因此

$$
\left|\sum_{n\ge1}(c_n-nb_n)x^{n-1}\right|<\frac1{50}U_j
$$

对所有充分大的 $k$ 和 $1\le j\le J$ 同时成立。

由于 $\sum_{n\ge1}b_n x^{n-1}=0$，可以从 $\sum nb_n x^{n-1}$ 减去该零值的 $j$ 倍。以 $n=j+1$ 为主项，得到

$$
\sum_{n\ge1} n b_n x^{n-1}= b_{j+1}x^j+\sum_{n\ne j,j+1}(n-j)b_n x^{n-1}.
$$

主项绝对值至少 $3U_j/8$，因为 $b_{j+1}\ge3u_{j+1}/4$ 且 $|x|\ge w_j/2$。其余项以 $|n-j|$ 乘几何衰减项估计，绝对值之和至多 $20q U_j$。从而 $\sum c_n e_j^{n-1}$ 的符号为 $(-1)^j$。

两个系数尺度的关系为 $w_j^{(L=t+1)}/w_j^{(L=t)}=j/(j+1)$。结合相邻尺度至少 $q^{-1}$ 的间隔，$e_j$ 的模严格介于 $a_{j-1}$ 和 $a_{j+1}$ 的模之间，第一处令 $a_0=0$。这一段上 $P_k$ 只可能在 $a_j$ 再变一次符号。由于 $P_k(0)>0$ 且 $P_k(e_j)$ 符号为 $(-1)^j$，必有 $a_j>e_j>a_{j+1}$。∎
