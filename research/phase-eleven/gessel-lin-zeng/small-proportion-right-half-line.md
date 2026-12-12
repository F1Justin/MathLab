# 小删除比例在任意给定右半轴上的全段交错

**定理。** 对任意固定 \(T>0\)，存在 \(\varepsilon_T>0\)，使充分大的 \(k\) 下，对全部 \(0\le i\le\varepsilon_T k\) 一致成立以下结论。等权 Jacobi–Stirling 下降多项式 \(A_{k,i}\) 在 \([-T,0)\) 的根全简单。从原点起编号为 \(g_{i,1}>g_{i,2}>\cdots\)。对范围内相邻两列，只要 \(g_{i,j},g_{i,j+1}\in[-T,0)\)，便有
\[
                       g_{i,j}>g_{i+1,j}>g_{i,j+1}.
\tag{1}
\]

写 \(N=2k-i\)，对 \(x=-s<0\) 取 \(V=-\log s\)，置
\[
 h=\sqrt{1+s},\qquad
 B_0=V-2h+2\log(1+h)+\mathrm i\pi .
\]
对任意 \(i=o(k)\)，右半轴 \([-T,0)\) 内的根数为
\[
                  N\,\frac{\arg B_0|_{s=T}}{\pi}+O_T(i+1),
\tag{2}
\]
且当 \(g_{i,j}=-s\) 在任意固定负实紧区间内时，一致有
\[
        g_{i,j}-g_{i+1,j}
          =\frac{s\,|B_0|^2\arg(V+\mathrm i\pi)}
                   {N\pi h}\,(1+o(1)).
\tag{3}
\]
两个辐角均在 \((0,\pi)\)。当 \(T\to\infty\)，式 (2) 的比例趋于一。因此对所有次线性删除数序列，从原点起除末尾 \(o(k)\) 个位置外，根均简单且相邻列逐隙交错。等价地，给定 \(0<\delta<1\)，可取 \(\varepsilon>0\)，使全部 \(0\le i\le\varepsilon k\) 的前 \(\lfloor(1-\delta)N\rfloor\) 个根简单且相邻列在这些间隙严格交错。

关键是对趋于零的标记鞍作整圆归一化。每一列保留精确因子 \(e^{-i}i^i/i!\)，原点到固定比例之间无需设置新的删除数分界。

## 时间转移与小标记鞍

用 \(\mathrm i\) 表示虚数单位，\(i\) 表示删除数。令
\[
  \eta=\operatorname{arsinh}(w/2),\quad r=e^{2\eta},\quad R=1+r,
  \quad D=\sqrt{1+4rs/R^2},\quad \lambda=i/N .
\]
取 [全负实轴时间转移](interior-deletion-global-time-waves.md) 的 \(\kappa,B_\pm=V-\kappa\pm\mathrm i\pi\)，写
\[
 g_\pm(w,V)=\eta-\log B_\pm,\qquad
 A_\pm(w,V)=\frac{\sqrt r}{\sqrt2\,\pi\sqrt{RD}} B_\pm^{-1/2}.
\tag{4}
\]
以 \(w=0\) 的实参数辐角确定分支，此时 \(B_+=B_0\)。取 \(V_{\min}=-\log T-1\)，固定一个充分大的 \(V_1>\max(1,V_{\min}+1)\)。考虑
\[
 V_{\min}\le V\le V_{\max}=\sqrt{\frac{D_1N}{\log k}},\qquad
                           D_1=11\pi^2/10,\qquad P=1+\max(V,0).
\tag{5}
\]
在固定小圆盘 \(|w|\le w_1\) 及每个实基点的 \(|\Delta V|\le cP/N\) 内，
\[
 K_N=\beta_N\sum_{\pm}A_\pm e^{Ng_\pm}(1+E_{N,\pm}),
 \qquad |E_{N,\pm}|\le C(P/N+k^{-3/2}).
\tag{6}
\]
误差在这些圆盘上全纯，实参数下两支按共轭配对。在 \(V\le V_1+1\) 用全负实轴转移及有限覆盖。对 \(V\ge V_1\) 用[移动时间转移](interior-deletion-right-half-interval.md#两主时间极点的一致分离)，其密度和误差证明只需 \(r\) 在正实紧集的窄复邻域，此处以 \(r=1\) 为中心。相对最小主项仍为 \(O(k^{-3/2})\) 的指数余项可均分给两支。由[正负波系数恒等式](interior-deletion-saddle.md#两个精确波)和解析延拓，
\[
        \frac{xA_{k,i}(x)}{N!(1-x)^{3k-i+1}}=2[w^i]K_N .
\tag{7}
\]

先取正支，以下省略下标 \(+\)。在 \(w=0\) 直接算得
\[
 \kappa(0,V)=2h-2\log(1+h),\quad
 \partial_\eta\kappa(0,V)=\kappa(0,V),\qquad
                 g_w(0,V)=\frac{V+\mathrm i\pi}{2B_0}.
\tag{8}
\]
因此 \(g_w(0,V)\) 的模有统一正下界。在 \(V\ge V_1\) 时，令 \(z=(V+\mathrm i\pi)^{-1}\)，可写
\[
    g=-\log(V+\mathrm i\pi)+G,\qquad
    G=\eta-\log(1-z\kappa),\qquad
    A=(V+\mathrm i\pi)^{-1/2}\widetilde A .
\tag{9}
\]
其中 \(G,\widetilde A\) 在 \((w,z,s)=(0,0,0)\) 的固定邻域全纯，实参数取实值，\(\widetilde A\) 在基点为正。由 (8)、(9) 和隐函数定理，固定充分小的 \(\lambda_*>0\) 后，方程
\[
               u\,g_w(\lambda u,V)=1,\qquad
 u(0,V)=2B_0/(V+\mathrm i\pi)
\tag{10}
\]
在 \(|\lambda|\le\lambda_*\) 有唯一近邻解析支，\(|u|\asymp1\)，\(w_*=\lambda u\) 在 \(|w|<w_1/2\)。对大 \(V\)，\(u\) 还对独立复变量 \(z,s\) 全纯。当 \(z=0\) 时，\(u=2/\sqrt{1-\lambda^2}\)。选定 \(\log u(0,V)=\log 2+\log B_0-\log(V+\mathrm i\pi)\) 后连续延拓。

## 整圆提取的统一误差

对 \(i\ge1\)，取 \(w=w_* e^{\mathrm i\theta}\) 作正支自己的系数圆，写 \(v=e^{\mathrm i\theta}\)。定义
\[
 \tau_i=\frac{e^{-i}i^i}{i!},\qquad
 F_i=\frac{1}{2\pi\tau_i}\int_{-\pi}^{\pi}
       \frac{A(w_*v,V)}{A(w_*,V)}
       \exp\left(i\left[\frac{g(w_*v,V)-g(w_*,V)}{\lambda}
                            -\mathrm i\theta\right]\right)d\theta .
\tag{11}
\]
这里最外层指数的乘数是整数删除数。暂时让 \(\lambda\) 独立于 \(i\)，括号中商在 \(\lambda=0\) 可去。驻点方程 (10) 和 Taylor 公式给出
\[
   \frac{g(w_*v)-g(w_*)}{\lambda}=v-1+O(|\lambda|\,|v-1|^2),
   \qquad
   \frac{A(w_*v)}{A(w_*)}=1+O(|\lambda|\,|v-1|).
\tag{12}
\]
这两个界在复参数邻域上一致，大 \(V\) 时对独立的 \(z,s\) 同样成立。因 \(\Re(v-1)=-|v-1|^2/2\)，可缩小 \(\lambda_*\) 使 (11) 中的指数模至多 \(e^{-i|v-1|^2/4}\)。在 \(\lambda=0\)，(11) 的积分除以 \(2\pi\) 恰为 \(\tau_i\)，由展开 \(\exp(i\cdot v)\) 的第 \(i\) 次项即得。因此
\[
                 F_i=1+O(|\lambda|),\qquad
                 \tau_i\asymp(i+1)^{-1/2}.
\tag{13}
\]
第二式为 Stirling 估计。第一式可直接比较积分，指数差乘高斯界至多为 \(C i |\lambda|\,|v-1|^2 e^{-i|v-1|^2/4}\)，其积分为 \(O(|\lambda|\tau_i)\)。特别地，\(F_i\) 远离零，且对于大 \(V\) 在 (9) 的独立实参数 \(z,s,\lambda\) 上为实数，因为 \(\theta\) 与 \(-\theta\) 两点的被积式共轭。由 Cauchy 公式及 \(\Im z=O(V^{-2})\)，在原实参数处有
\[
                     \arg F_i=O(\lambda/V^2)\qquad(V\ge V_1).
\tag{14}
\]
式 (13)、(14) 对 \(i=0\) 也成立，此时直接令 \(\tau_0=F_0=1\)，在 \(w=0\) 取值。

令 \(\lambda=i/N\)，定义
\[
    S=g(w_*,V)-\lambda\log u,\qquad U_i=A(w_*,V)F_i,\qquad
    \Phi_i=N\Im S+\arg U_i .
\tag{15}
\]
取 \(\lambda^{-i}=1\) 当 \(i=0\)。由 (11) 和高斯界，(6) 的单支主项提取正好为 \(\beta_N\tau_i\lambda^{-i}e^{NS}U_i\)，含 \(E_{N,+}\) 的项相对此主项为 \(O(P/N+k^{-3/2})\)。负支独立取自己的系数圆。将两支代入 (7) 给出
\[
  \frac{xA_{k,i}(x)}{N!(1-x)^{3k-i+1}}
   =4\beta_N\tau_i\lambda^{-i} e^{N\Re S}|U_i|
                  (\cos\Phi_i+\epsilon_i),\qquad
   |\epsilon_i|\le C(P/N+k^{-3/2})=o(1/P).
\tag{16}
\]
还有 \(|\epsilon_i'|\le C\)，导数按 \(V\) 取。实际上 (10)–(13) 在 (6) 的复圆盘保持，正负两支的平均指数和乘积振幅平方根给出外因子的非零解析延拓。由 (9)、(10) 或紧区间界，\(\partial_V S=O(1/P)\)，故两支和共同外因子之比在此圆盘有界。于是 (16) 的归一误差经 Cauchy 公式给出导数估计。这里不把 \(O(\lambda)\) 作为余弦的误差，整圆积分 \(F_i\) 的相位已保留在 (15) 内。

## 相位递增与相邻列

在 \(V_{\min}\le V\le V_1\)，(8) 和 (15) 给出
\[
 \Phi_i'=N\left(\frac{\pi h}{|B_0|^2}+O_T(\lambda)\right)+O_T(1).
\tag{17}
\]
确切地，驻点消去 \(u_V\) 后 \(S_V=g_V(w_*,V)\)，在 \(\lambda=0\) 用 \(\partial_V B_0=h\)。振幅对数导数由 (13) 的复邻域界控制。比较相邻两列，沿实 \(i\) 变动并令 \(N=2k-i,\lambda=i/N\)。由 (10)，
\[
       \frac{d}{di}(NS)=-g(w_*,V)-\log u+(1+\lambda).
\tag{18}
\]
其虚部在 \(\lambda=0\) 为 \(\arg(V+\mathrm i\pi)\)，由 (8)、(10) 的分支直接得出。\(A(w_*)\) 的相邻辐角变化为 \(O_T(1/k)\)，而两个 \(F_i\) 的辐角按 (13) 分别估计。因此
\[
           \Phi_{i+1}-\Phi_i
              =\arg(V+\mathrm i\pi)+O_T(\lambda+1/k).
\tag{19}
\]
在此紧区间可取足够小的固定 \(\lambda_*\)，保证 (17) 为正的线性量级，(19) 的相位差严格落在 \((0,\pi)\) 内，距两个端点均有固定正余量。

在 \(V\ge V_1\)，由 (9)、(10)、(13)、(14)，
\[
 \Phi_i'=N\left(\frac{\pi}{V^2}+O(V^{-3})\right)+O(1/V),
 \qquad
 \Phi_{i+1}-\Phi_i=\arg(V+\mathrm i\pi)+O(V^{-2}).
\tag{20}
\]
为见第一式，\(S+\log(V+\mathrm i\pi)\) 是 \(z,s,\lambda\) 的实系数解析函数，故沿实 \(V\) 的导数虚部为 \(O(V^{-3})\)，因为 \(z'=-z^2\)、\(s'=-s\)。振幅用同样估计及显式因子 \((V+\mathrm i\pi)^{-1/2}\)。第二式对 (18) 用实系数函数的虚部为 \(O(V^{-2})\)，相邻振幅的共同显式因子抵消。先在 \(z,s\) 的小固定邻域选取统一界并取大 \(V_1\)，再为紧区间缩小 \(\lambda_*\)，两种估计可同时成立。

在 (5) 整段，\(\Phi_i'\gtrsim N/P^2\gtrsim\log k\)，相邻相位差到 \(0,\pi\) 的距离至少为 \(c/P\)。由 (16)，根只能在半整数 \(\pi\) 节点的 \(o(1/P)\) 相位邻域内。在每个完整的固定小相位邻域，导数误差有界，主余弦的导数绝对值至少是 \(c' N/P^2\)。因此恰有一个简单根，下一列在基列每个相邻根间恰跨过一个节点，且两个端点处的相位余量支配误差。

## 从原点起的绝对编号

取 \(\pi^2<D_0<D_1\)，令 \(J_i=\lfloor\sqrt{N\log k/D_0}\rfloor\)。写 \(\alpha=i/k\) 及
\[
 b_\alpha=1-\int_0^1\log(1+(1-\alpha)t)\,dt.
\]
在 (9) 中令 \(z=0\) 时，\(\eta(w_*)=\operatorname{arctanh}\lambda\)，故 \(r=1/(1-\alpha)\)，相应的 \(\kappa(r,0)\)（即 \(s=0\) 的值）是 \(b_\alpha\)。由于驻点条件，\(S+\log(V+\mathrm i\pi)\) 对 \(z\) 的一阶系数为这个 \(\kappa\) 加 \(O(s)\)。常数项为实数，而 \(z^2\) 及以上的实系数余项虚部为 \(O(V^{-3})\)。因此
\[
       \Im S=-\frac{\pi}{V-b_\alpha}+O(V^{-3}),\qquad
                               \arg U_i=O(1/V).
\tag{21}
\]

[全列 theta 带](all-columns-theta-interlacing.md#实际尺度与-theta-局部式)在 \(j=J_i,J_i+1\) 给出
\[
 V(g_{i,j})=N\log(1+1/j)+b_\alpha+O(1/j+j/k+k^{-\nu})
\]
对某个 \(\nu>0\) 一致成立。由此 \(V=(1+o(1))\sqrt{D_0 N/\log k}\)，落在两列 (5) 的内部。又 \(V-b_\alpha=N/j-N/(2j^2)+o(1/\log k)\)，故 \(N/(V-b_\alpha)=j+1/2+o(1)\)，而 \(N/V^3=o(1)\)。代入 (21)，得到
\[
                  \Phi_i(V(g_{i,j}))=-\pi(j+1/2)+o(1).
\tag{22}
\]
这样固定了 (16) 中的半整数节点与实际根序号的对应。由 (17)–(20) 和各完整半整数节点附近的唯一性，逐个间隙可一直延伸至 \(V=-\log T\)。theta 带已知 (1)，在重叠区以外的每个 (5) 中的基列间隙，下一列跨过的是同一序号的节点，故 (1) 在全段成立。取 \(\varepsilon_T\) 使 \(i\le\varepsilon_T k\) 蕴含 \(\lambda\le\lambda_*\) 即可。

最后，(22) 和节点唯一性给根数 \(-N\Im S(-\log T)/\pi+O(1)\)。由 (10)、(15) 在 \(\lambda=0\) 的光滑性得到 (2)，其误差界在所选小比例带一致。对固定紧区间内的基列根，可稍扩大区间，将 (17)、(19) 和 (16) 用于同序根。由相位差及导数下界，两个 \(V\) 值相距 \(O(1/N)\)。在 \(i=o(k)\) 时，再用 (17) 的首项及 \(dx/dV=s\) 得 (3)。令 \(T\) 足够大，再按 (2) 取足够小的比例上限，即得定理的末项。∎
