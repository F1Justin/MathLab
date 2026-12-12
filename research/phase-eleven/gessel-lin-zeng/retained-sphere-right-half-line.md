# 小保留比例在任意给定右半轴上的全段交错

令 \(P_{k,m}=A_{k,k-m}\)，即保留 \(m\) 个带横线字母。记 \(g_{m,1}>g_{m,2}>\cdots\) 为 \(P_{k,m}\) 从原点起的负根。

**定理。** 任意固定 \(T>0\)，存在 \(\varepsilon_T>0\)，使充分大 \(k\) 的所有 \(0\le m\le\varepsilon_T k\) 等权列在 \([-T,0)\) 的根全部简单。对于范围内的相邻列 \(m,m-1\)，只要 \(g_{m,j},g_{m,j+1}\) 在该区间，就有
\[
                      g_{m,j}>g_{m-1,j}>g_{m,j+1}.
\tag{1}
\]
令 \(N=k+m,\ x=-s<0,\ V=-\log s\)，并写
\[
        Z_0=V+x-1+\mathrm i\pi,\qquad
        \theta=\arg Z_0,\qquad \psi=\arg(Z_0-(1-x)^2/2).
\]
两个辐角都取在 \((0,\pi)\)。对 \(m=o(k)\)，\([-T,0)\) 内的根数为 \(N\theta|_{s=T}/\pi+O_T(m+1)\)。在任意固定负实紧区间内的根 \(g_{m,j}=-s\) 上，若 \(m\ge1\)，一致有
\[
       g_{m,j}-g_{m-1,j}
           =\frac{s|Z_0|^2(2\theta-\psi)}
                    {N\pi(1+s)}(1+o(1)).
\tag{2}
\]
特别地，全部次线性保留数都已覆盖从原点起除末尾 \(o(k)\) 外的所有位置。

## 球面积分

写 \(h_r(n)=S(n+r,n)\) 为普通第二类 Stirling 对角，\(H(u)=(e^u-1)/u\)。令
\[
 \Lambda(y,\sigma)=\frac{U}{1-U},\qquad
         Ue^{-U}=ye^{-y+\sigma},\qquad U(y,0)=y .
\]
由[零保留指数生成式](retained-bulk-interlacing.md#指数生成函数)，\([\sigma^j]\Lambda(y,\sigma)=\sum_{n\ge1} h_j(n)y^n/j!\)，右侧按有理函数理解。另有 \(h_r(n)=r!\binom{n+r}{r}[u^r]H(u)^n\)，由集合划分的标准指数生成式直接得到。定义
\[
 T_N(\tau,x)=\sum_{r=0}^N\frac{(-\tau)^r}{N!}
                    \sum_{n\ge1}h_r(n)h_{N-r}(n)x^n .
\]
由[普通 Stirling 乘积公式](stirling-product-transform.md)，令 \(i=k-m=N-2m>0\)，则
\[
   \frac{xP_{k,m}(x)}{N!(1-x)^{2k+m+1}}
             =[\tau^m]\,(1+\tau)(1-\tau)^{-i-1}T_N(\tau,x).
\tag{3}
\]
确实 \([\tau^{m-r}]\,(1+\tau)(1-\tau)^{-i-1}
=\binom{k-r}{m-r}+\binom{k-r-1}{m-r-1}\)，第二项在 \(r=m\) 时为零。

置
\[
 Y=\frac{x H(u)}{1+\tau\sigma z},\qquad
 F(u,z,\tau,\sigma)=\frac{\Lambda(Y,\sigma)}{1+\tau\sigma z}.
\]
取实常数 \(a,R>0\)，满足 \(|u|\le R\) 时 \(xH(u)\) 远离一。用 \(dA\) 记复平面面积元，置
\[
 I_N(\tau)=\frac{(N+1)a}{\pi}\int_{|u|\le R}
     \frac{[\sigma^N]F(u,a\bar u,\tau,\sigma)}{(1+a|u|^2)^{N+2}}dA(u),
 \quad t_*=\frac{aR^2}{1+aR^2}.
\]
在 \(H\) 的相应小圆盘内展开并对角度积分，得到精确的球面积分截断式
\[
 \begin{aligned}
 T_N-I_N&=(N+1)\sum_{r=0}^N(-\tau)^r C_{N,r}
                       \int_{t_*}^1 t^r(1-t)^{N-r}dt,\\
 C_{N,r}&=[u^r v^r\sigma^{N-r}]
           \frac{1}{1-v}\Lambda\left(\frac{xH(u)}{1-v},\sigma\right).
 \end{aligned}
\tag{4}
\]
解释是，角积分将 \(u^r\) 与 \(z^r\) 配对，径向代换 \(t=a|u|^2/(1+a|u|^2)\) 后的完整矩为 \((N+1)\mathrm B(r+1,N-r+1)=r!(N-r)!/N!\)。这正是两个 Stirling 因子的阶乘权。只需在内圆盘积分，外部用 (4) 的有限和。

## 时间系数的一致转移

下面固定一个紧 \(V\) 区间，或者取
\[
           V_1\le V\le\sqrt{D_1 N/\log k},
            \qquad D_1=11\pi^2/10
\tag{5}
\]
其中 \(V_1\) 足够大。两段的常数可分别选择。紧区间取 \(P=1\)，(5) 取 \(P=V\)。以下估计也保留在实基点的 \(|\Delta V|\le cP/N\) 内，缩放参数 \(P\) 按实基点固定。

令 \(J(y)=y-1-\log(-y)\)，在负轴取实值。对 \(|u|,|\tau Pz|\) 足够小，定义
\[
     f(\sigma)=\sigma-J(Y),\qquad
     f(\zeta_\pm)=\pm\mathrm i\pi,\qquad
     A_\pm=\frac{1}{(1+\tau\zeta_\pm z)\sqrt{2\zeta_\pm f'(\zeta_\pm)}} .
\tag{6}
\]
在 \(u=\tau=0\) 正支的 \(\zeta_+\) 是 \(Z_0\)，负支与之共轭。平方根从 \(\arg Z_0=\theta\) 的支延拓。由隐函数定理，\(\zeta_\pm\) 解析，模与 \(P\) 可比。在 (5) 中也可对 \(\sigma/P\) 使用同一定理，此时 \(f'=1+O(|\tau Pz|/P)\)。写 \(c_N=4^{-N}\binom{2N}{N}\)，有
\[
          [\sigma^N]F=c_N\sum_\pm A_\pm\zeta_\pm^{-N}
                      (1+E_\pm),\qquad |E_\pm|\le C P/N.
\tag{7}
\]
每支误差局部解析，在实参数处共轭。

在紧区间内，\(u=\tau=0\) 时，用[Lambert 逆函数的双奇点延拓](retained-bulk-interlacing.md#双奇点与根的相位)。从两奇点沿径向开缝，外圆严格夹在两主奇点及次近奇点之间。在小复扰动下，\(f\) 仍在略大圆盘内与平移的恒等映射一致接近，包括一阶导数。因此两主临界原像变为 (6)，原支可在移动的开缝圆盘内延拓，根号系数由连续性确定。在每一主点，以 \(d=1-\sigma/\zeta_\pm\) 作坐标，有
\[
                    F=A_\pm d^{-1/2}+\text{解析项}+O(|d|^{1/2}).
\]
减去两主项，沿径向缝的跳量积分为 \(O(N^{-3/2}|\zeta_\pm|^{-N})\)。在各径向缝取一小段 \(\sigma=(1+y)\zeta_\pm\) 的固定实参数区间，给出各支的解析积分。先固定该段长度再缩小参数邻域，余下部分及外圆相对两支都指数小，均分给两支即可。

在 (5) 中，写 \(f(\sigma)=\sigma-J(x)+\delta(\sigma)\)。在 \(|\sigma|\le 2V\) 上可令 \(|\delta|+V|\delta'|\le c_0\)，其中 \(c_0>0\) 任意小，只需先取小的参数邻域。此时 \(U=-W_0(e^{f-1})\)，主支的割缝对应 \(f=(2h+1)\mathrm i\pi+y\)、\(y\ge0\)。令 \(R_1=\max |\zeta_\pm|\)，选外圆
\[
                         R_o^2=R_1^2+6\pi^2 .
\tag{8}
\]
其内只有两条主缝。具体地，若临界原像在 \(|\sigma|\le 2V\) 中，与同侧主原像之差为 \(2j\mathrm i\pi(1+O(c_0/V))\)，其中 \(j=h\) 对上侧、\(j=h+1\) 对下侧。故 \(R_1^2-\min|\zeta_\pm|^2=O(c_0)\)，次近原像的模平方至少为 \(R_1^2+8\pi^2-O(c_0)\)。这里实基点的 \(V\) 复扰动可并入 \(\delta\)，随 \(k\) 增大任意小。沿缝的原像对 \(y\) 的导数为 \(1+O(c_0/V)\)，故在略大于外圆的区域内，模平方沿缝以 \(2V+O(1)\) 的速率递增。因而两主缝在圆内长 \(\asymp 1/V\)，其余缝不会进入。

沿主缝减去 \(A_\pm(1-\sigma/\zeta_\pm)^{-1/2}\)，将该根号也按这条缝延拓。由 \(1-U=\sqrt{2(\pm\mathrm i\pi-f)}+O(|\pm\mathrm i\pi-f|)\) 的收敛展开，余下跳量为 \(O(\sqrt y)\)。又 \(|\sigma|^{-N-1}\le C |\zeta_\pm|^{-N-1}e^{-cNy/V}\)，因此余下积分至多为 \(C|\zeta_\pm|^{-N-1}(V/N)^{3/2}\)，相对主项为 \(O(V/N)\)。可只在固定 \(0\le y\le c_1/V\) 上定义每支的解析余项，更长部分的跳量仍按上述积分估计。为使余下部分相对于两支都小，可取 \(c_1>0\) 固定且小于两缝长度乘 \(V\) 的共同下界，再取 \(c_0\) 足够小，令这一截点模严格大于 \(R_1\)。截点之后仍用 \(O(\sqrt y)\) 及从截点起的指数衰减界，故两支可均分该余项。

外圆上的 \(F\) 及减项为 \(O(\sqrt V)\)，由到临界原像的距离 \(\gtrsim V^{-1}\) 及主支在有界辐值内的界得到，此处 \(\Re f\) 有固定上界。由 (8)，大 \(V_1\) 时
\[
 N\log(R_o/R_1)\ge (5/2)\log k .
\]
所以外圆误差即使相对较小的主项也至多 \(C\sqrt N\,V k^{-5/2}\)。所有均分的余项均可用原解析系数减去已定义的两支解析积分来表示，因而 (7) 的解析性成立。

## 球面积分的驻点与尾部

取 \(a=\mu/P\)。先选固定大 \(\mu\)，再选 \(R=C_*/\mu\)，其中 \(C_*\) 为预先取定的充分大常数。令 \(z=a v\)，实积分面为 \(v=\bar u\)。以下只写正支，定义
\[
       K(u,z)=\log((1+uz)\zeta_+),\qquad
       G(\tau)=-K(u_*,z_*),\qquad
       K_u(u_*,z_*)=K_z(u_*,z_*)=0 .
\tag{9}
\]
在 \(\tau=0\)，驻点为 \(u_*=0,\ z_*=(1-x)/(2Z_0)\)。\(K_{uz}=1,K_{zz}=0\) 在此点成立，故驻点非退化。在 (5) 中，可用 \(P(K-\log Z_0)\) 和坐标 \((u,Pz)\) 统一应用隐函数定理。事实上写 \(Z=V+\mathrm i\pi\)、\(\omega=Zz\)、\(S=\zeta_+/Z\)，有
\[
 \begin{aligned}
 Y&=xH(u)/(1+\tau S\omega),\qquad
 S=1+Z^{-1}(Y-1-\log H(u)+\log(1+\tau S\omega)),\\
 K&=\log Z+Z^{-1}\mathcal K(u,\omega,\tau,Z^{-1},x),
 \end{aligned}
\tag{10}
\]
其中 \(\mathcal K\) 为实系数解析函数，在 \(Z^{-1}=x=0\) 取值
\[
                     u\omega-1-\log H(u)+\log(1+\tau\omega).
\tag{11}
\]
因此在两段中，取 \(|\tau|\) 足够小后，驻点唯一靠近原解，\(|u_*|+|z_*|/a\le R/10\)。

现说明 (9) 给出全内圆盘的两维高斯转移。以实参数 \(u=s_1+\mathrm i s_2, v=s_1-\mathrm i s_2\) 绘出圆盘，分别把 \(u,v\) 平移 \(u_*,z_*/a\)。原积分元是全纯二形式 \(du\wedge dv/(-2\mathrm i)\) 的限制。沿直线同伦移动，边界侧面因下述实部损失而指数小。在 \(|u|,|v|\le 2R\) 中，
\[
 \frac{P}{\mu}(K(u,av)-\log Z_0)
   =uv+O(a|uv|^2)+O(|u|/\mu+|\tau||v|).
\tag{12}
\]
最后一项的二阶导数为 \(O(1/\mu+|\tau|+\mu|\tau|^2)\)，由 (6) 或 (10) 在 \((u,\tau Pz)\) 中的解析界得到。先取 \(C_*\) 足够大，再取 \(\mu\) 大使 \(aR^2\) 小，最后取 \(|\tau|\) 小。在圆周同伦上 \(\Re(uv)\ge R^2/2\)，上述扰动和驻点相对原点的值差总计小于 \(R^2/4\)。故有 \(c/P\) 的边界损失。平移面上的二次型实部一致正定，因为 (12) 的 \(uv\) 给 \(s_1^2+s_2^2\)，其余二阶导数可一致取小。

高斯大参数为 \(N\mu/P\)。在驻点附近按此尺度作二次积分，三次项和一次振幅的奇项均消失，四次余项及三次项平方给出相对误差 \(O(P/N)\)。这可将两增量乘 \(\sqrt{N\mu/P}\)，在长度 \((N/P)^{1/12}\) 内逐项估计，其余部分用高斯界。式 (7) 的误差也由同一高斯界控制。记 \(K''\) 为 \((u,z)\) 的 Hessian，定义
\[
           D(\tau)=\frac{A_+(u_*,z_*)}
                    {(1+u_*z_*)^2\sqrt{-\det K''(u_*,z_*)}} .
\tag{13}
\]
平方根从 \(\tau=0\) 的一继续。实积分参数的 Hessian 行列式为 \(-4a^2\det K''\)，故
\[
       I_N(\tau)=c_N(1+1/N)\sum_\pm
                  D_\pm(\tau)e^{N G_\pm(\tau)}(1+O(P/N)).
\tag{14}
\]
每支的相对误差在固定小 \(\tau\) 盘内解析。由 (10)，在 (5) 上 \(D=Z^{-1/2}\widetilde D\)，其中 \(\widetilde D\) 在 \((\tau,Z^{-1},x)=(0,0,0)\) 附近为实系数解析函数，基点取正值。确实 \(\det K''=\det\mathcal K''_{u,\omega}\)，坐标放大与指数缩小正好抵消。紧区间内同样有 \(D(0)=1/\sqrt{2Z_0}\)，且 \(D\) 无零。

还须控制 (4) 的球面外部。因只提取 \(\tau^m\)，取 \(r\le m\) 的截断，以下以 \(m/N\) 及 \(|\tau|\) 充分小为条件。在两段中，截断的 \(T_N-I_N\) 在此小圆盘上满足
\[
                      O\left(|Z_0|^{-N}e^{-cN/P}\right).
\tag{15}
\]
紧区间内 \(t_*\) 有正下界。在 \(C_{N,r}\) 的 Cauchy 积分取 \(|\sigma|=|Z_0|(1-t_*/10)\)，\(u,v\) 取足够小的固定半径。参数扰动后的 Lambert 函数在这些圆盘上有界，因时间圆严格在未扰动收敛圆内。于是 \(|C_{N,r}|\le C |Z_0|^{-N}e^{Nt_*/4} C_1^r\)。由 \((1-t)^{N-r}\le e^{-(N-m)t}\) 即得 (15)。

在 (5) 内，\(t_*\ge c_*/V\) 对某个固定 \(c_*>0\) 成立。此处取
\[
 |u|=Vt/16,\qquad |v|=v_0,\qquad |\sigma|=V-1-Vt/4 ,
                    \qquad t_*\le t\le1.
\]
取 \(v_0>0\) 充分小，且 \(V_1\) 足够大。令 \(y=xH(u)/(1-v)\)。由 \(|H(u)|\le e^{|u|}\)，有 \(|ye^{-y+\sigma}|\le e^{-1-c_*/10}\)，故主支的 \(\Lambda\) 一致有界，这里即使 \(H(u)=0\) 也直接用原点级数。又
\[
       \log\frac{|Z_0|}{V-1-Vt/4}\le t/2
\]
因为 \(|Z_0|=V-1+O(1/V)\)，\(t\gtrsim1/V\)。两式在 \(cP/N\) 的复扰动下保留，可稍减严格余量。Cauchy 估计中 \(t^r\) 消去 \(|u|^{-r}\) 的 \(t\) 幂，剩下 \((|\sigma|t/(|u|v_0))^r\le(16/v_0)^r\)。因此 (4) 的每项至多带来
\[
             C(N+1)|Z_0|^{-N}(16|\tau|/v_0)^r e^{-Nt/4}
\]
其中取 \(m/N\le1/4\)。求和得 (15)。上述大 \(V\) 的选择可以先独立完成，再用紧区间部分填至 \(V_1+1\)。

## 标记取系数

令 \(\lambda=m/N\)，定义
\[
    g=G-(1-2\lambda)\log(1-\tau),\qquad
    A=D(1+\tau)/(1-\tau).
\]
因驻点消去 \(u_*,z_*\) 的导数，直接对 (6)、(9) 求导得
\[
           g_\tau(0)=1-2\lambda-\frac{(1-x)^2}{2Z_0}.
\tag{16}
\]
在 \(\lambda=0\) 模一致远离零。在 \(V\) 大时 (10) 给
\[
      g=-\log Z-(1-2\lambda)\log(1-\tau)
                        +Z^{-1}\mathcal G(\tau,Z^{-1},x)
\tag{17}
\]
且 \(\mathcal G\) 为实系数解析函数。故取小固定 \(\lambda_*\)，可令
\[
   b\,g_\tau(\lambda b)=1,\quad
   b(0)=Z_0/(Z_0-(1-x)^2/2),\qquad \tau_*=\lambda b .
\]
这里 \(b\) 为近邻解析支，\(\log b(0)\) 取虚部 \(\theta-\psi\)。在 (5) 中 \(b\) 还对独立变量 \(Z^{-1},x\) 实系数解析，在 \(Z^{-1}=0\) 取 \(b=1/(1-\lambda)\)。

现在应用[小鞍整圆归一化](small-proportion-right-half-line.md#整圆提取的统一误差)。为明确依赖，令 \(\tau=\tau_*e^{\mathrm i t}\) 和 \(d_m=e^{-m}m^m/m!\)，取 \(d_0=1\)。沿整圆有
\[
 \frac{g(\tau)-g(\tau_*)}{\lambda}
        = e^{\mathrm i t}-1+O(\lambda|e^{\mathrm i t}-1|^2),\qquad
 A(\tau)/A(\tau_*)=1+O(\lambda|e^{\mathrm i t}-1|).
\]
因此精确主积分等于 \(d_m\lambda^{-m} e^{NS}U_m\)，其中
\[
    S=g(\tau_*)-\lambda\log b,\qquad
    U_m=A(\tau_*)F_m,\qquad F_m=1+O(\lambda).
\tag{18}
\]
在 \(m=0\) 取 \(F_0=1,\lambda^{-m}=1\)。具体地，\(F_m\) 是上述振幅比乘 \(\exp(m[(g(\tau)-g(\tau_*))/\lambda-\mathrm i t])\) 在整圆的均值，再除以 \(d_m\)。由 \(e^{-cm|e^{\mathrm i t}-1|^2}\) 的积分界，(14) 的相对解析误差经提取后仍为 \(O(P/N)\)，而 (18) 的 \(F_m\) 保留在相位内。\(V\) 大时 \(F_m\) 在独立实参数 \(Z^{-1},x,\lambda\) 上为实，故 \(\arg F_m=O(\lambda/V^2)\)。

(15) 乘 \((1+\tau)(1-\tau)^{-i-1}\) 后仍可忽略。紧区间内其 Cauchy 上界相对鞍点的额外代价至多 \(e^{O(N\lambda)}\) 乘固定多项式。大 \(V\) 时用 (17)，在 \(|\tau|=|\tau_*|\) 上的额外代价至多为 \(e^{O(N\lambda/V)}\) 乘固定多项式。确实 \(G(\tau_*)-G(0)=O(\lambda/V)\)，且 \(\arg b=O(1/V)\)，所以 \(\log|1-\tau_*|-\log(1-|\tau_*|)=O(\lambda/V^2)\)。取小 \(\lambda_*\) 让 (15) 的指数损失支配这些代价。\(m=0\) 直接取值即可。

## 相位与根数

记 \(\Phi_m=N\Im S+\arg U_m\)。将两支代入 (3)，得到
\[
 \frac{xP_{k,m}(x)}
      {N!(1-x)^{2k+m+1}}
 = 2c_N(1+1/N)d_m\lambda^{-m}e^{N\Re S}|U_m|
             (\cos\Phi_m+\epsilon_m),
 \qquad |\epsilon_m|=O(P/N)=o(1/P),\quad
 |\epsilon_m'|=O(1).
\tag{19}
\]
撇号表示 \(\partial_V\)。导数界使用前述 \(cP/N\) 的复圆盘。两支相位指数对 \(V\) 的导数为 \(O(1/P)\)，以平均指数和两支振幅乘积平方根作共同解析归一，Cauchy 公式给出导数界。

在固定紧区间内，由 (16)、(18) 的解析性及 \(\partial_V Z_0=1+s\)，
\[
 \Phi_m'=N\left(\frac{\pi(1+s)}{|Z_0|^2}+O(\lambda)\right)+O(1),
 \qquad \Phi_m-\Phi_{m-1}=\psi-2\theta+O(\lambda+1/k).
\tag{20}
\]
后一式使用沿 \(N=k+m\) 的连续导数
\[
      \frac{d}{dm}(NS)=G(\tau_*)+\log(1-\tau_*)-\log b+1-\lambda .
\]
驻点条件消去了 \(b'\) 的影响。振幅中 \(F_m\) 的两个辐角分别为 \(O(\lambda)\)，其余振幅差为 \(O(1/k)\)。由[保留端固定区间相位界](retained-bulk-interlacing.md#相位差的符号)有 \(0<2\theta-\psi<\pi\)。在紧区间缩小 \(\lambda_*\) 即可保留严格余量。

在 (5) 内，由 (17) 和实系数解析性，
\[
 \Phi_m'=N(\pi/V^2+O(V^{-3}))+O(1/V),\qquad
 \Phi_m-\Phi_{m-1}=-\arg(V+\mathrm i\pi)+O(V^{-2}).
\tag{21}
\]
确切地，\(S+\log Z\) 和上式的连续导数加 \(\log Z\) 都是 \(Z^{-1},x,\lambda\) 的实系数解析函数，前者的 \(V\) 导数虚部为 \(O(V^{-3})\)，后者的虚部为 \(O(V^{-2})\)。振幅显式因子 \(Z^{-1/2}\) 在相邻比较中抵消。于是整段 \(\Phi_m'\gtrsim N/P^2\gtrsim\log k\)，相邻差在 \((-\pi,0)\) 内，到端点的余量至少为 \(c/P\)。由 (19) 的值及导数估计，每个完整半整数 \(\pi\) 节点邻域恰有一个简单根，根的相位误差 \(o(1/P)\)，相邻两列逐隙严格交错。

还需要确定从原点起的绝对编号。在 (11) 的驻点上，\(\omega=H'(u)/H(u)\)，\(u=-\tau/(1+\tau\omega)\)，故 \(u=-\log(1+\tau)\)。代回 (11) 得其负值为
\[
                  2-\frac{1+\tau}{\tau}\log(1+\tau).
\]
在 \(Z^{-1}=0\)，标记鞍为 \(\tau_*=\lambda/(1-\lambda)=m/k\)。由两层驻点条件，\(S+\log Z\) 的 \(Z^{-1}\) 一次系数在 \(x=0\) 即为刚才的负值，亦即
\[
        b_\alpha=1-\int_0^1\log(1+(1-\alpha)t)dt,\qquad
                                    \alpha=1-m/k.
\]
在 \(\tau=0\) 取连续值一。于是
\[
       \Im S=-\frac{\pi}{V-b_\alpha}+O(V^{-3}),\qquad
                                   \arg U_m=O(1/V)
\]
因为二次起的实系数余项在 \(Z^{-1}\) 上的虚部为 \(O(V^{-3})\)，\(x\) 的误差指数小。取 \(\pi^2<D_0<D_1\)，令 \(J=\lfloor\sqrt{N\log k/D_0}\rfloor\)。[全列 theta 带](all-columns-theta-interlacing.md#实际尺度与-theta-局部式)在 \(j=J,J+1\) 给出
\[
     V(g_{m,j})=N\log(1+1/j)+b_\alpha+O(1/j+j/k+k^{-\nu})
\]
其中 \(\nu>0\)。两根在 (5) 内部，且 \(N/(V-b_\alpha)=j+1/2+o(1),\ N/V^3=o(1)\)。所以 \(\Phi_m(V(g_{m,j}))=-\pi(j+1/2)+o(1)\)。这固定了节点与根的对应关系。由 (19)–(21) 逐个间隙向 \(V=-\log T\) 推进，和 theta 带接合便得 (1)。应用时略扩左端到 \(V=-\log T-1\)，避免边界截去节点邻域。

由绝对编号，区间根数为 \(-N\Im S(-\log T)/\pi+O(1)\)。在 \(\lambda=0\) 展开得到定理中的根数式。对 \(m=o(k)\)，(19)–(20) 在固定负实紧区间给出同序根的 \(V\) 差为 \((2\theta-\psi)|Z_0|^2/(N\pi(1+s))(1+o(1))\)，结合 \(dx/dV=s\) 即得 (2)。令 \(T\to\infty\) 时 \(\theta|_{s=T}\to\pi\)，得到次线性保留数的结论。∎
