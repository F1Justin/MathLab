# 固定负实区间的相位界恰到六个保留字母

沿用[双 Lambert W 奇点的转移](retained-bulk-interlacing.md)。设 $a=-x>0$、$v=-a-1-\log a$、$r=(1+a)^2/2$。记 $\theta=\arg(v+i\pi)$、$\psi=\arg(v-r+i\pi)$，两者皆取 $(0,\pi)$ 中的角度。则
$$
 6(\psi-\theta)<\theta \qquad(a>0).
$$
因此固定保留数 $1\le m\le6$ 时，任意固定紧区间 $I\subset(-\infty,0)$ 内的 $E_{k+m-1}$ 相邻根间，对充分大的 $k$ 恰有 $A_{k,k-m}$ 的一个简单负根。对 $m\ge7$，同一全局比较方式最终失败。后者由比较根处的反向符号见证。[七个以上的比较障碍](retained-comparator-obstruction.md)

## 两端与有限区间

记 $\vartheta(s)=\arg(s+i\pi)$。当 $s>0$ 时，
$$
 \left|\frac{d}{ds}\log\vartheta(s)\right|
 =\frac{\sin^2\vartheta(s)}{\pi\vartheta(s)}
 \le\frac{\sin\vartheta(s)}{\pi}\le\frac1s.
$$
若 $a\le1/128$，由 $\log 2>2/3$ 有 $v>7r$。在 $[v-r,v]$ 中积分，得 $\psi/\theta\le v/(v-r)<7/6$。若 $a\ge6$，则 $-v=a+1+\log a>7$，从而 $\theta>6\pi/7$。又 $\psi<\pi$，所以 $\psi-\theta<\theta/6$。

其余范围取 $1/512$ 网格。$v$ 与 $v-r$ 都随 $a$ 递减，故 $\theta,\psi$ 都递增。在每一格 $[\ell,h]$ 上，下界 $7\theta(\ell)-6\psi(h)$ 足够。把 $\arg(v+i\pi)$ 写为 $\pi/2-\arctan(v/\pi)$。[有理证书](verify_six_phase.py) 采用 Machin 恒等式给 $\pi$ 上下界，并采用反正切的交错级数给折算至绝对值至多 $1/2$ 的参数上下界。对数先将正参数乘除二的幂拉到 $[1,2]$，再用 $2\sum_{j\ge0}((a-1)/(a+1))^{2j+1}/(2j+1)$，用几何级数控制余项。中间界全部向外舍入到分母 $2^{40}$。3068 格的最小下界为 $9356236421/2^{40}>1/125$。[Kanako 精确回执](verification/glz-six-phase.log)

因 $\psi-\theta>0$，$m\le6$ 时相位差 $\Delta=\theta-m(\psi-\theta)$ 落在 $(0,\pi)$。双奇点系数与导数转移在固定 $I$ 上适用，因而将同一根序证明从三个保留字母推进到六个。第七个保留字母不能沿用该比较多项式的全局严格交错。本结论给出固定负实区间上的阈值，随阶数迁移的根间隙另需控制。
