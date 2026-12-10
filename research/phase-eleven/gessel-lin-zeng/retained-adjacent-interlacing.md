# 固定保留列的最终严格相邻交错

写 $P_{k,m}=A_{k,k-m}$。对任意固定整数 $M\ge1$，当 $k$ 充分大时，

$$
E_k=P_{k,0}\prec P_{k,1}\prec\cdots\prec P_{k,M}.
$$

因此 Gessel–Lin–Zeng 的等权下降多项式，对每个固定的保留数，除至多有限多个规模外都有全部简单负根。起始规模可随 $M$ 变化。取各个 $M$ 的起始规模的递增上包络，还得到某个趋于无穷的 $M(k)$，使同一行保留数 $0,\ldots,M(k)$ 构成严格交错链。证明未给出 $M(k)$ 的增长率。[单一 Eulerian 比较多项式从七个保留字母起的障碍](retained-comparator-obstruction.md)

## 右端各自的根序号和位移

固定 $m\ge2$。令 $b_n=p_{k,m-1}(n)/\binom{k}{m-1}$，$c_n=p_{k,m}(n)/\binom{k}{m}$，以及 $u_n=C_n n^{k+m-1}$。两级数 $\sum b_n x^{n-1}$、$\sum c_n x^{n-1}$ 分别对应 $P_{k,m-1}$、$P_{k,m}$。对 $n=O(\sqrt{k\log k})$，[同一组几何重数的一阶估计](retained-theta-transition.md)对保留数 $m-1$ 和 $m$ 均适用。做比后得到

$$
\frac{c_n}{b_n}
=n-\frac{n(n-1)}{2k}
+O_m(k^{-1/2}(1+\log k)^{3/2}).
\tag{1}
$$

这里 $c_n/(nu_n)$ 的一阶扣除项为 $m(n-1)/(2k)$，而 $b_n/u_n$ 的一阶扣除项为 $(m-1)(n-1)/(2k)$。两者的归一化二阶误差均为 $O_m(n^2/k^2)$，乘回 $n$ 后就是 (1) 的误差。截断的几何尾在这个范围指数小。

取固定 $D>\pi^2$，$J=\lfloor\sqrt{k\log k/D}\rfloor$。两列各自的前 $J+1$ 个根已经由[对数带的环域计数](retained-theta-log-constant.md)标记。两个第 $j$ 项尺度各为

$$
w_j^b=\left(\frac{j}{j+1}\right)^{k+m-1+j},\qquad
w_j^c=\frac{j}{j+1}w_j^b.
$$

在 $j$ 从任意固定小正倍数的 $\sqrt{k}$ 增至 $J$ 的范围，令 $e_j=-w_j^b z_e$ 为 $P_{k,m-1}$ 自身的第 $j$ 个右根。把 $c$ 级数减去 $f(j)=j-j(j-1)/(2k)$ 倍的 $b$ 级数，后者在 $e_j$ 处为零。在 theta 转移的截断区 $|\ell|\le K\log k$，式 (1) 给出

$$
\frac{c_{j+\ell}}{b_{j+\ell}}-f(j)=\ell-\frac{(2j-1)\ell+\ell^2}{2k}+O_m(k^{-1/2}(1+\log k)^{3/2}).
$$

除 $\ell$ 以外的项一致为 $O_m(k^{-1/2}(1+\log k)^{3/2})$。沿用高斯和与截断区外的尾界，得到

$$
\frac{\sum_n c_ne_j^{n-1}}{b_j e_j^{j-1}}
=z_e\Theta_\eta'(z_e)+O_m(k^{-1/2}(1+\log k)^6)
=\Theta_\eta'(1)(1+o(1)).
\tag{2}
$$

其中 $\eta=j/\sqrt{k}$。为比较误差尺度，固定 $\pi^2<D_*<D$，则 $|\Theta_\eta'(1)|\ge k^{-\pi^2/(2D_*)}$，指数严格小于 $1/2$。扣除零值后的绝对误差因此是导数的 $o(1)$ 倍。在以 $c_j$ 归一化时，(2) 还要乘 $b_j/c_j=(1+o(1))/j$。这给出大小为导数的 $(1+o(1))/j$ 倍的位移证据，即使在 $j\asymp\sqrt{k\log k}$ 时也是如此。[Jacobi 三重积的相对导数估计](retained-theta-log-constant.md)

进一步记 $P_{k,m}$ 自身的第 $j$ 根为 $a_j=-w_j^c z_a$。两个局部根坐标 $z_e,z_a$ 均为 $1+O(k^{-\alpha})$，其中 $\alpha>0$ 可固定。在共同的坐标 $x=-w_j^b z$ 中，$c$ 级数除以 $c_jx^{j-1}$ 后，在 $z_e$ 与 $(w_j^c/w_j^b)z_a$ 之间的导数一致为 $\Theta_\eta'(1)(1+o(1))$。这由 $c$ 自己的局部级数在其坐标中的带导数误差及三重积相对估计得到，坐标换算因子为 $w_j^b/w_j^c=1+o(1)$。均值定理和 (2) 于是给出

$$
a_j-e_j=(1+o(1))\frac{w_j^b}{j}
\tag{3}
$$

一致成立。相邻根的尺度分离远大于 $w_j^b/j$，所以 $e_j>a_{j+1}$。更小的 $j$ 用[两主项定号](retained-boundary-interlacing.md)，其系数误差界中的 $m$ 换成 $2m-1$ 即可，因为此时比较 $c_n$ 与 $nb_n$，两者的几何矩亏损相加。取相应的小常数带，再与 theta 结果接合，得到整个右端带的相邻列严格交错。

## 移动区间与固定区间

两列的 Lambert W 相位分别为

$$
\Phi_m=(k+2m+1/2)\theta-m\psi,\qquad
\Phi_{m-1}=(k+2m-3/2)\theta-(m-1)\psi.
$$

所以相邻差恒为

$$
\Phi_m-\Phi_{m-1}=2\theta-\psi=\theta-(\psi-\theta).
\tag{4}
$$

在任意固定负实紧区间，(4) 严格位于 $(0,\pi)$。此处只需[固定区间相位界](retained-bulk-interlacing.md)中 $m=1$ 的不等式。两列使用各自的双奇点系数和一次导数转移，因而相邻比较的逐隙定号、相位节点的根数证明均适用。

对[向原点迁移的右侧区间](retained-moving-right.md)，(4) 为 $\pi/v+O(v^{-2})$，而两列各自的相位误差都是 $o(1/v)$。对[向负无穷迁移的左侧区间](retained-moving-left.md)，(4) 为 $\pi-2\pi/v+O(v^{-2})$。在 $v\le\varepsilon k$，取共同的 $\varepsilon>0$ 足够小，两列各自的相位误差均小于上述距 $\pi$ 的余量。两侧使用各自的 $k+1$ 系数给根处导数定号，证明在相邻比较根对应的相位节点间恰有一个简单根。右侧移动区间与 (3) 的对数带重叠，方式与先前的 Eulerian 比较相同。

左端固定序号由[最左根展开](retained-left-root-gap.md)给出。若 $a_{k,m,j}^{\mathrm{left}}$ 表示从负无穷一端起的第 $j$ 根，则

$$
a_{k,m,j}^{\mathrm{left}}
-a_{k,m-1,j}^{\mathrm{left}}\longrightarrow -2/j .
$$

不同固定序号的距离是 $k$ 量级，因此左端的固定间隙同样严格交错。取固定的足够大序号 $j_0>2/\varepsilon$，它在左侧移动区的范围内，由此接上最左端。

## 全根计数

$E_k=P_{k,0}\prec P_{k,1}$ 已由 Ma–Wang 证明。归纳设 $P_{k,m-1}$ 对充分大的 $k$ 全部为简单负根。以上各区间重叠，覆盖该多项式的全部相邻间隙。接合处由相位振荡或给定根序号保证存在比较根。每个相邻比较间隙有一个简单负根，右端带和固定左端序号又各给出一个外侧根。这些根恰好用完 $P_{k,m}$ 的次数，完成严格交错和实根性的归纳。[Ma–Wang，推论 2](https://arxiv.org/html/2610.03111v1#S4) ∎
