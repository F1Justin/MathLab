# 七个以上保留字母的比较障碍

固定保留数 $m\ge7$。对所有充分大的 $k$，有

$$
E_{k+m-1}\not\prec A_{k,k-m}.
$$

也就是说，保留三字母两端与固定负实区间有效的同一个 Eulerian 比较多项式，在七个或更多保留字母时终将失效。障碍发生在一个固定负实区间。

沿用[双奇点转移](retained-bulk-interlacing.md)的记号。对任意固定 $m$，$E_{k+m-1}$ 的余弦相位为 $q\theta$，而 $P=A_{k,k-m}$ 的相位为 $q\theta+\Delta$，其中 $\Delta=\theta-m(\psi-\theta)$。令 $\delta=\psi-\theta$。当 $x\to0^-$，$\theta$ 约为 $\pi/(-\log(-x))$，$\delta$ 的阶为 $(-\log(-x))^{-2}$，所以 $\Delta>0$。

在 $x=-1/2$，令 $d=3/2-\log2$、$r=9/8$。由 $\log2>2/3$ 可知 $d<5/6$。以 $3<\pi<22/7$ 估计，有

$$
\theta=\pi/2+\arctan(d/\pi)<233/126,
\qquad
\tan\delta=\frac{\pi r}{\pi^2+d(d+r)}>\frac{29}{100}.
$$

因此 $7\delta>7(29/100-(29/100)^3/3)>233/126$，给出 $\Delta<0$。由连续性，存在一个闭区间 $I\subset(-1/2,0)$，使 $\Delta$ 在其上严格位于 $(-\pi,0)$，两个端点均有余量。

对充分大的 $k$，$E_{k+m-1}$ 在 $I$ 有实根。因为其相位严格单调，相邻整数倍 $\pi$ 必有多处落在该区间，余弦近似给出交替符号。取其中任一根 $x_0$。此时 $\cos(q\theta)=O(k^{-1/2})$，且 $\sin(q\theta)$ 的绝对值趋于 $1$。两多项式的归一化系数均为负，因此

$$
\operatorname{sgn}P(x_0)
=-\operatorname{sgn}\sin(q\theta)
=\operatorname{sgn}E_{k+m-1}'(x_0).
$$

第一个等号来自 $\sin\Delta<0$，第二个来自 $\theta'(x_0)<0$ 和导数转移。若 $E_{k+m-1}\prec P$，由于两者首项系数为正，且 $P$ 比 $E_{k+m-1}$ 高一次，在每个 $E_{k+m-1}$ 根处，$P$ 与 $E_{k+m-1}'$ 的符号应相反，矛盾。∎
