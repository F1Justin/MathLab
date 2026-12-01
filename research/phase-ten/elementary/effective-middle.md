# An effective middle two-thirds for the actual threshold-four pencil

Put \(A=P_{n,4}, B=P_{n-3,4}, C=P_{n-6,4}\). For \(m=n-3\ge2000\) and \(0<d\le m/25\), every root \(t\) of \(F_d=B-d(1-t)C\) on the middle saddle interval of row \(m\), \(250/m\le R\le13\), satisfies \(A(t)C(t)<0\). This interval contains at least \(\lceil 2\lfloor m/4\rfloor/3\rceil\) distinct negative roots of the actual pencil. All are simple by ordinary directed interlacing. Thus the \(p=7,d=1\) inequality has an explicit onset for this many simultaneous root ranks in every row, including \(n=2003\).

There is also a no-crossing test at each ordinary \(A\)-root on the middle interval of its own row \(n\ge2000\):
\[
                (1-t)\left|C(t)/B(t)\right|<12/n.                      \tag{1}
\]
The two intervals refer to their stated base rows. These claims reuse the existing uniform [Gaussian flux bounds](../../priority-frontier/partitions/effective_bulk.md) and the [lag-three centered multiplier bounds](../../priority-frontier/partitions/interlacing_four.md). They do not treat the inner fold or the leftmost saddle radii below the stated cutoff.

## The same error bound for both backward tests

Write \(S=z+z^2/2+z^3/6,\ T=e^z-1-S,\ h=zS',\ H=zT'\). For an ordinary base index \(N\ge2000\), put \(t=-x\). At its exact upper saddle \(z=Re^{iq}\), \(h(z)-xH(z)=N,\ 0<q<\pi/4,\ q+\Im z<\pi\). Let \(I_l=R^lP_{N+l,4}(-x)/(N+l)!\); on the circle its multiplier is \(e^{-ilv}\). Denote the common positive peak normalization by \(J\), the curvature-corrected phase by \(G\), and \(s=\sin(3q)>0,\ c=\cos(3q)\). On \(250/N\le R\le13\) the preceding sources prove
\[
 |I_0/J-\cos G|<1/2,\quad
 I_3/J=cX+sY_+,\quad I_{-3}/J=cX-sY_-,
 \quad X=I_0/J,\quad |Y_\pm-\sin G|<4/5.                              \tag{2}
\]
For the negative shift the centered circle multiplier has the conjugate saddle value, with the same bounds \(3/s\) on its angular derivative and \(2/s\) on its global modulus. These are exactly the insertion parameters used in the flux bound. For \(I_{-6}\) take \((e^{6iv}-\cos(6q))/(2s)\): the derivative is also bounded by \(3/s\), global modulus by \(1/s\), and the saddle value is \(ic\) with \(|c|\le1\). All of the scalar-times-saddle, local variation and remote-arc bounds in the same flux estimate therefore apply, giving
\[
 \left|\frac{I_{-6}-\cos(6q)I_0}{2Js}+c\sin G\right|<4/5.             \tag{3}
\]
This argument avoids division by \(\sin(6q)\).

The first-saddle angular containment supplies an elementary radius bound. Write \(y=\Im z\), so \(0<y<\pi\), \(\Re z>0\), and
\[
                  H(z)=\frac{z^4}{2}\int_0^1(1-v)^2e^{vz}\,dv .
\]
Rotate the integral by \(e^{-iy/2}\). Its entire real integrand is nonnegative, and on \(1/4\le v\le1/2\) the factors are at least \(1/4,\ 1,\ 1/\sqrt2\), respectively. Hence \(|H(z)|\ge R^4/(32\sqrt2)>R^4/48\). Using \(|h(z)|\le R+R^2+R^3/2\) gives throughout the indicated middle interval
\[
 (1+x)R^3<13^3+48(N^2/250+1+13+13^2/2)<N^2/5.
\]
For \(N\ge2000\) the last inequality follows at the left endpoint and improves thereafter.

## The actual pencil and the root count

Use \(N=m\) as base. The normalized pencil is \(I_0-\lambda I_{-3}\) with \(\lambda=d(1+x)R^3/(m)_3\). The radius bound and \(d\le m/25\) give \(0<\lambda<1/100\). At any pencil root,
\[
 X=-\frac{\lambda sY_-}{1-\lambda c},\quad
 \frac{I_{-3}}J=-\frac{sY_-}{1-\lambda c},\quad
 \frac{I_3}{Js}=Y_+-\frac{\lambda c}{1-\lambda c}Y_- .
\]
Since \(|Y_-|<1.8\), \(|X|<0.019\), so by (2) \(|\cos G|<0.519\), \(|\sin G|>0.85\). Both \(Y_\pm\) have that sign and magnitude greater than \(0.05\). The subtracted term in the last expression has magnitude less than \(0.019\). Thus \(I_{-3}\) and \(I_3\) have opposite signs, proving the assertion at every pencil root there.

At each integer action \(\Psi\in\pi\mathbb Z\), the corrected phase differs by less than \(\pi/4\). Consequently \(I_0/J\) has the alternating sign and absolute value at least \(1/\sqrt2-1/2\). The perturbation is at most \(\lambda(|X|+1.8)<0.033\). Each complete action cell in the certified subinterval \(1/4\le R\le13\) therefore contains a root of the pencil. The inherited phase-span bounds at those endpoints give more than \(0.672m/4-2\) complete cells, hence at least \(\lceil2\lfloor m/4\rfloor/3\rceil\) for \(m\ge2000\). A common positive angular normalization is used at each endpoint. The real partial-fraction description of \(B/[(1-t)C]\) ensures simplicity.

For (1) take \(N=n\), with base row \(A\). At \(I_0=0\), \(|\sin G|>\sqrt3/2\), \(|I_{-3}|/(Js)>\sqrt3/2-4/5\) and (3) gives \(|I_{-6}|/(Js)<3.6\). Their quotient is below 55. Since \((1+x)|C/B|=(1+x)R^3|I_{-6}/I_{-3}|/(n-3)_3\), the radius bound gives \(11n^2/[(n-3)(n-4)(n-5)]<12/n\) for \(n\ge2000\). This proves the no-crossing estimate.
