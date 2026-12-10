# 右端对数增益的更宽范围

固定保留数 $m\ge1$ 和任意常数 $D>\pi^2$。对充分大的 $k$，取
$$
J=\left\lfloor\sqrt{\frac{k\log k}{D}}\right\rfloor .
$$
等权多项式 $A_{k,k-m}$ 从原点起的前 $J+1$ 个根均为简单负根，$E_{k+m-1}$ 的前 $J$ 个根逐隙严格夹在其中。这里的证明给出一族充分常数。最小可行的 $D$ 仍待确定。

沿用[右端对数增益的定量转移](retained-theta-log-band.md)。取 $\pi^2<D_*<D$，并在其证明中改取 $J_*=\lceil\sqrt{k\log k/D_*}\rceil$。归一化级数的高斯近似、几何矩估计及绝对误差 $O(k^{-1/2}(1+\log k)^6)$ 仍成立。相关常数允许依赖 $D_*$。对于从小常数平方根带起点至 $J+1$ 的所有 $j$，$a=k/j^2\ge D_*/\log k$。

写 $\beta=\pi^2/(2D_*)<1/2$，选定 $0<\alpha<1/2-\beta$。在近似环域内，三重积给出的下界为
$$
 |\Theta_\eta(z)|\ge |1-z|(1-e^{-a/4})^2e^{-\pi^2/(2a)}.
$$
因此在 $|z-1|\ge k^{-\alpha}$ 的部分，主项下界为 $\gg k^{-\alpha-\beta}(1+\log k)^{-2}$，严格支配误差。几何分界圆仍距 $1$ 至少 $\gg 1/\log k$。由 Rouché 定理，两个归一化多项式在每个环域各有唯一简单负根，对应 $z_j=1+O(k^{-\alpha})$。用早先的平方根带接续根序号。

为在比较根 $e_j$ 处定号，仍从 $c$ 级数扣除 $f(j)$ 倍的零值 $b$ 级数。原证明得到
$$
 \frac{\sum_n(c_n-f(j)b_n)e_j^{n-1}}{b_j e_j^{j-1}}
 = z_j\Theta_\eta'(z_j)+O(k^{-1/2}(1+\log k)^6).
$$
这里使用三重积导数的相对估计。令
$$
 P(z)= (q;q)_\infty(qz;q)_\infty(q/z;q)_\infty,\qquad
 \Theta_\eta(z)=(1-z)P(z),\qquad q=e^{-a}.
$$
在 $|z-1|\le k^{-\alpha}$，有 $|z-1|\le(1-q)/4$。每个因子 $1-q^n z$ 或 $1-q^n/z$ 的模长都至少为 $(1-q^n)/2$。逐项对数求导给出
$$
 \left|\frac{P'(z)}{P(z)}\right|
 \le 10\sum_{n\ge1}\frac{q^n}{1-q^n}
 \le \frac{10q}{(1-q)^2}=O\bigl((1+\log k)^2\bigr).
$$
因此 $P(z_j)/P(1)=1+o(1)$，并且
$$
 \Theta_\eta'(z_j)=-P(1)(1+o(1)),\qquad
 P(1)=(q;q)_\infty^3\ge e^{-\pi^2/(2a)}\ge k^{-\beta}.
$$
该相对下界支配绝对近似误差，故 $A_{k,k-m}(e_j)$ 的符号为 $(-1)^j$。两多项式的代理尺度比为 $j/(j+1)$，且相邻尺度相差 $\Omega(1/\log k)$。结合小圆内根的唯一性和顺序，得到所述严格夹根。
