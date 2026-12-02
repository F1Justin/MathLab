# Inverting the WT renewal equation on the interval of ramp support

For a **nonnegative** even single WT window and any admissible table, including randomized or signed tables, one has the explicit cost separation
\[
 \alpha\beta-\frac89>
      \frac{(711/50000)^2}{27/2+24/\pi^2}
      >\frac{(711/50000)^2}{16}>\frac1{80000}.                         \tag{1}
\]
The same rational Fourier test that gave \(701/(2\cdot10^9)\) suffices. The gain comes from a sharper stability inequality on the original interval; no new optimization or grid computation is needed.

Normalize the real even window to mass one and actual energy \(4/3\) by the WT translation and dilation. Put \(B=V*V\ge0,\ E=B-A\), with \(A\) the even ramp autocorrelation supported on \([-1,1]\). For every complete normalized table with cost excess \(0\le\Delta\le1/10\),
\[
     \|E\|_1\le
     \begin{cases}
       \sqrt{27/2+24/\pi^2}\sqrt\Delta,&V\ge0,\\
       \sqrt{18+32/\pi^2}\sqrt\Delta,&V\text{ real even}.
     \end{cases}                                                       \tag{2}
\]
The signed case still assumes the WT requirement \(B\ge0\). We prove an exact linear inversion before estimating its norm.

## The negative half-line is determined by reflection

Use the one-sided renewal measure \(K=\sum_{m\ge0}U^{*m}\), \(U=\mathbf1_{[0,1)}\), and set \(H=K*E\). The atom of \(K\) is \(\delta_0\) and its positive density \(q\) is bounded between 1 and \(e\). The renewal identity gives
\[
              E(t)=H(t)-\int_{t-1}^{t}H(y)\,dy .
\]
All convolutions on finite intervals are defined since \(E\) is bounded and compactly supported. For \(s\in[0,1]\), let \(h(s)=H(s)\), \(k(s)=H(-s)\) (the latter also defined for all \(s\ge1\)), \(T(s)=\int_1^{1+s}k(v)\,dv\). By \(E(t)=B(t)\ge0\) when \(t\le-1\),
\[
    0\le T(s)\le D,\qquad
    D=\int_1^\infty k(v)\,dv
       =\int_1^\infty B(t)K([0,t-1])\,dt,\qquad \int_1^\infty B\le D .
                                                                         \tag{3}
\]
Write \(I_0 f(s)=\int_0^s f\), \(Jf(s)=f(1-s)\). Comparing \(E(s)\) and \(E(-s)\) gives
\[
    k+I_0(k-Jk)=h-I_0h+T .
\]
The integral \(I_0(k-Jk)\) is symmetric about \(1/2\). Thus for \(b=h-I_0h+T\) the exact solution is \(k=b-I_0(b-Jb)\). Substitute in \(E(s)=h(s)-I_0h(s)-\int_0^{1-s}k(v)dv\). This yields
\[
     E=(I-\mathcal M)(I-I_0)h-\mathcal M T,\qquad
     (\mathcal M f)(s)=\int_0^1 m_s(y) f(y)\,dy ,
\]
\[
     m_s(y)=\mathbf1_{y\le1-s}-(1-s-y)_++(y-s)_+\ge0,\qquad
     \int_0^1m_s(y)\,ds=\tfrac12 .                                    \tag{4}
\]
For the last integral, the three contributions are \(1-y,-(1-y)^2/2,y^2/2\), respectively. Boundaries of intervals here have no effect on these integral operators. Hence \(\|\mathcal M\|_{1\to1}=1/2\) and \(\|I-\mathcal M\|_{1\to1}\le3/2\).

## The cover and energy enter separately

By taking the mean table and averaging its reflection, it suffices to consider a deterministic symmetric table of no greater excess, as in the [two-shoulder stability proof](uniform-cost-stability.md). In the usual half-line coordinates let \(\psi\) be its translated window, \(P\) its shoulder, \(\Omega=K*\psi/2\), \(d=\|P-\Omega\|_{L^2(0,\infty)}\) and \(F(s)\ge0\) its cover surplus. Put \(f=\int F\,dK\). The [exact slack identity](../../phase-nine/wt/feasible-windows.md) and the ideal ramp cover give
\[
    2d^2+2f+D\le 3\Delta/4,\qquad
    h(s)=2(F(s)-M(s)),\quad
    M(s)=\int\psi(y)(P-\Omega)(s+y)\,dy\quad(0\le s\le1).
\]
We have \(\|F\|_{L^1[0,1]}\le f\). For nonnegative \(\psi\), \(\|\psi\|_1=1\), and Young's inequality after zero-extension of the residual gives \(\|M\|_{L^2[0,1]}\le d\). For signed \(\psi\) pointwise Cauchy–Schwarz gives the bound \(\|M\|_{L^2[0,1]}\le 2d/\sqrt3\) since the interval has length one.

On \([0,1]\) let \(C_0=\sqrt{1+16/(9\pi^2)}\). Then
\[
       \|(I-I_0)M\|_1\le\|(I-I_0)M\|_2\le C_0\|M\|_2 .
\]
Indeed with \(z=I_0M\), \(\|M-z\|_2^2=\|M\|_2^2-z(1)^2+\|z\|_2^2\). For \(\lambda=3\pi/4\), expansion and integration of \((z'-\lambda\cot(\lambda s)z)^2\ge0\) give
\[
 \int_0^1 |z'|^2-\lambda^2\int_0^1|z|^2
          \ge \lambda\cot\lambda\,z(1)^2=-\lambda z(1)^2
          \ge-\lambda^2 z(1)^2 .
\]
The boundary term at zero vanishes by \(z(s)^2/s\le\int_0^s|z'|^2\to0\); equivalently first prove the inequality for smooth \(z(0)=0\) and pass to \(H^1\). This proves the operator bound. For \(F\) it suffices that \(\|(I-I_0)F\|_1\le2f\).

Evenness, (3), (4) and the last estimates give
\[
       \|E\|_1\le6C_0\|M\|_2+12 f+3D.
\]
Let \(c=6C_0\) or \(c=12C_0/\sqrt3\) in the nonnegative and signed cases, respectively. The right side is at most
\[
              c d+6(3\Delta/4-2d^2),\qquad 0\le d\le\sqrt{3\Delta/8}.
\]
For \(\Delta\le1/10\) this quadratic is increasing on that interval, since \(24\sqrt{3/80}<6\le c\). Its maximum there is \(c\sqrt{3\Delta/8}\), giving (2). For a nonnegative window the [seven-integer Fourier separator](tilted-fourier-separator.md) forces \(\|E\|_1>711/50000\). Inserting it into (2) gives (1), and larger costs satisfy (1) directly. Finally \(\pi>31/10\) yields \(27/2+24/\pi^2<16\), and \(80000\cdot711^2>16\cdot50000^2\) is the concluding integer comparison.
