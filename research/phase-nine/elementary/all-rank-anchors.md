# The sampled Turán inequality at every rank in sufficiently large rows

Fix \(j\ge4\) and \(r=j-1\). For ordinary unordered set partitions write \(A=P_{n,j}, B=P_{n-r,j}, C=P_{n-2r,j}\). There are constants \(c_j>0\) and \(N_j\) such that for every \(n\ge N_j\) and every
\[
                 0<d\le c_j n^{j-2},
\]
all \(\deg C+1\) roots of \(F_d=B-d(1-t)C\) are real, simple and negative. At **every** one of them,
\[
                 A(t)C(t)<0 .
\]
In particular the genuinely sampled \(10B^2-AC>0\) holds at every rank of the \(j=4,\ p=7\) strip for all sufficiently large \(n\). The power \(j-2\) is optimal for the stronger sign \(AC<0\), even if only strictly negative real roots are tested. The constants and starting row in this proof are existential.

The proof uses Fang's fixed-threshold saddle estimates for the ordinary rows. Its new inputs are the two backward coefficient insertions in the same contour at a zero of \(A\), the uniform scale of their quotient, and continuation of the real pencil in \(d\). The argument is asymptotic and uses complex analysis. The [phase-six strip reduction](../../phase-six/partitions/elementary.md) states the corresponding elementary induction problem.

## A uniform bound at ordinary-row roots

There is a fixed \(D_j\) such that every real root of \(F_d\) with \(t\le-D_j n\) satisfies \(AC<0\) simultaneously for all \(d>0\) and all large \(n\). Indeed, the [positive-density proof](positive-density-anchors.md) controls every solution in \(0<u\le\epsilon M/2\), with room for one more entire branch at the upper end. In its coordinates \(-t=j!M/((j+1)u/M)^j\), \(M=n/j+O_j(1)\). A sufficiently large fixed \(D_j\) places this whole tail of the negative axis in that interval.

For the complementary interval we claim there is a constant \(K_j\) such that at every zero \(-x\) of \(A\) with \(0<x\le D_j n\),
\[
             (1+x)\left|\frac{C(-x)}{B(-x)}\right|
                      \le K_j n^{1-r}.                                \tag{1}
\]
The ordinary directed interlacing ensures that \(B\) is nonzero there. We prove the quantitative assertion. Use \(S(z)=\sum_{i=1}^r z^i/i!,\ T(z)=e^z-1-S(z)\), and the common integral
\[
 I_l=\frac1{2\pi i}\oint
 e^{S(z)-xT(z)}z^{-n}(R/z)^l\,\frac{dz}{z}
     =R^l\,\frac{P_{n+l,j}(-x)}{(n+l)!}.
\]
In particular \(I_0=0\) at the point in question. It is enough to show, for the chosen radius \(R\),
\[
           |I_{-2r}/I_{-r}|\le K'_j,\qquad (1+x)R^r\le K''_j n,        \tag{2}
\]
since \(C/B=R^r I_{-2r}/((n-r)_r I_{-r})\), where \((n-r)_r\) is a falling factorial.

### The range with two separated saddle contributions

We use the two-peak estimates and their fold continuation in [Fang’s ordinary-row proof, “A fixed threshold” and “Uniform passage between the three saddle regimes”](../../../papers/editions/large-blocks/large-blocks.tex). In the compact-radius part \(R\) is chosen from the limiting saddle for \(x/n\), with upper saddle angle \(q\). In the moving-radius part \(R\) is the modulus of the exact upper saddle. There is one common phase \(G\) and a positive peak normalization \(J_n\). For any prescribed \(e>0\), taking the inner Airy cutoff rank sufficiently large and fixed, then \(n\) large, gives \(|I_0/J_n-\cos G|<e\). Throughout this range \(0<q<\pi/j\).

The extra insertions in this proof are, for \(\ell=r,2r\),
\[
          U_\ell(z)=\frac{(z/R)^\ell-\cos(\ell q)}{\sin(rq)} .
\]
Both use the **same** strictly positive denominator. At the upper saddle \(z=Re^{iq}\) their values are \(i \sin(\ell q)/\sin(rq)\), of absolute value at most two. Reflection gives the conjugate lower-saddle value. Therefore, uniformly over this range,
\[
 \left|\frac{I_{-\ell}-\cos(\ell q)I_0}{J_n\sin(rq)}
       +\frac{\sin(\ell q)}{\sin(rq)}\sin G\right|<e .                 \tag{3}
\]
Here are the multiplier estimates needed to apply the cited Gaussian proof to both negative shifts. On a compact interval of radii away from zero, \(\sin(rq)\) has a positive minimum. The two multipliers and their first derivatives are uniformly bounded. The cutoff \(x/n\le D_j\) permits a fixed lower compact radius, since \(x/n\to\infty\) as the limiting saddle radius tends to zero. On a moving saddle \(z=b+iy\), \(\sin(rq)\asymp_j y/R\) for large \(b\). Along the original circular arc or the deformed contours of the fold proof, \(|z'|/R\) is bounded. Thus \(|U_\ell|\ll_j R/y\) globally and \(|dU_\ell/dz'|\ll_j 1/y\) near the saddle. When \(y\) stays bounded below these are exactly a polynomial global bound and a bounded local derivative. At a near-fold saddle a displacement \(w\) changes \(U_\ell\) by \(O_j(|w|/y)\). Its Gaussian mean is \(O_j((Ly^3)^{-1/2})\), where \(L\) is the fold scale of the cited proof. The remote arcs have the same exponential loss as the scalar integral and absorb \(R/y\). These are precisely the estimates in that proof for a centered insertion: the error is \(o(1)\) off the fold and \(O_j((Ly^3)^{-1/2})+o(1)\) up to the cutoff. Increasing its fixed rank makes the last error smaller than \(e\). The upper saddle value yields the minus sine after taking the real part of \(i e^{iG}\). This proves (3) also at angles where \(\sin(2rq)=0\).

At a zero of \(A\) put \(e<1/8\). Then \(|\sin G|>\sqrt{1-e^2}\). In (3) the first multiplier has coefficient one and the second has coefficient \(2\cos(rq)\). Thus \(|I_{-r}|/(J_n\sin(rq))>3/4\) and \(|I_{-2r}|/(J_n\sin(rq))<3\). Their ratio is bounded by four.

For the radius bound in (2), write \(h=zS'(z)\) and define \(s_n>0\) by \(h(s_n)=n\). Then \(s_n^r\asymp_j n\). On a fixed compact radius interval \(R=O_j(1)\) and \(x\le D_j n\). On the growing circular-saddle segment the source writes \(z=b+iy,\ y=\pi+O(1)\), \(b\le s_n-M_0\) for a fixed large \(M_0\), and proves \(xe^b\asymp_j (n-h(b))/b\). Consequently \(R^r=O_j(n)\) and \(xR^r\ll_j n b^{r-1}e^{-b}=O_j(n)\). On the bounded-offset fold segment \(z=s_n+O_j(1)+iy\) with bounded \(y\), and \(x=O_j(L e^{-s_n})\), \(L=h'(s_n)/s_n\asymp_j s_n^{r-2}\). This gives the same bounds to the inner cutoff.

### The remaining fixed Airy ranks

The degree count in the cited proof puts all remaining zeros of \(A\) at its finitely many fixed Airy ranks. Use the real fold \(a=s_n+1+O_j(1/s_n)\), \(R=a\), the Airy length \(\delta=(2/L_3)^{1/3}\), and the positive coefficient normalization \(J_A\) of the source. In the rescaling \(z=a+\delta w,\ x=x_*+\xi\Delta\),
\[
 \frac{(z/a)^\ell-1}{\ell\delta/a}\longrightarrow w,\qquad
 \frac{I_{-\ell}-I_0}{(\ell\delta/a)J_A}
             \longrightarrow -\frac{d}{d\xi}\operatorname{Ai}(-\xi)
 \quad(\ell=r,2r).
\]
The minus sign follows by differentiating the limiting exponent \(-w^3/3-\xi w\). On the bounded-height vertical segment the divided insertion is bounded by \(C_j(1+|\Im z|/\delta)\) from the binomial formula. Elsewhere it is \(O_j(a/\delta)\), absorbed by the exponential tail bound in [Fang, “The Airy end with a common coefficient parameter”](../../../papers/editions/large-blocks/large-blocks.tex). The convergence is locally uniform in \(\xi\). At the actual \(A\)-zero converging to each fixed Airy level the derivative has a nonzero limit. It follows that \(I_{-2r}/I_{-r}\to2\) at each such level. There \(x=O_j(L e^{-s_n})\) and \(a^r=O_j(n)\). This proves (2) and (1) at every required ordinary-row root.

## Continuation through the genuine pencil

For fixed \(j\) and large \(n\), the ordinary-row theorem gives \(C\prec B\prec A\) with its directed convention. In
\[
                        H(t)=\frac{B(t)}{(1-t)C(t)}
\]
all poles are simple. At a zero \(v<0\) of \(C\) its residue \(B(v)/((1-v)C'(v))\) is negative by the directed signs. The residue \(-B(1)/C(1)\) at \(1\) is also negative. The polynomial part is the constant \(0\) if \(\deg B=\deg C\), or the negative leading-coefficient ratio if \(\deg B=\deg C+1\). It follows by partial fractions that \(H'>0\) away from the poles. Each interval between consecutive poles and also the interval to their left contributes one simple solution to \(H=d\) for every \(d>0\). The interval to the right of \(1\) contributes none. These exhaust the degree of \(F_d\).

The solutions vary continuously and strictly increasingly with \(d\). At \(d\downarrow0\) they start at the simple zeros of \(B\), except for the extra leftmost branch when \(\deg B=\deg C\), which starts at \(-\infty\). At each zero of \(B\), directed interlacing gives \(A/B'<0\), and \(H'>0\) gives \(B'C>0\). Thus \(AC<0\) initially on these branches. The escaping branch has that same strict sign for small \(d\) by the far-left result.

To keep all roots negative, write \(b_m=P_{m,j}(0)\). In a partition with blocks of size at most \(r\), the block containing a distinguished label may have size exactly \(r\), so \(b_m/b_{m-r}\ge\binom{m-1}{r-1}\). In particular \(H(0)=B(0)/C(0)\gg_j n^{r-1}\). Choose \(c_j\) strictly smaller than this lower-bound constant and also smaller than \(1/K_j\) in (1). All branches lie to the left of zero for \(0<d\le c_j n^{r-1}\), by monotonicity of \(H\) on its last pole interval. A branch cannot cross a root of \(C\). A crossing of \(A\) with \(-t\ge D_j n\) is excluded by the far-left theorem. At a putative crossing with \(0<-t\le D_j n\), (1) gives
\[
        d(1-t)|C(t)/B(t)|\le c_j K_j<1 ,
\]
contrary to the root equation. The initial strict sign therefore persists on every branch up to the stated bound. Since \(r-1=j-2\), this proves the theorem.

## Sharpness of the strength scale

At \(d_0=B(0)/C(0)\) the rightmost branch reaches \(t=0\), where \(AC>0\). This occurs at order \(n^{r-1}\). For the upper bound, the distinguished-block formula gives
\[
 b_m=\sum_{h=1}^r\binom{m-1}{h-1}b_{m-h}.
\]
Appending a label to a bounded-block partition has at most \(m\) possible placements at each of the steps through row \(m\), including its own singleton. Hence \(b_{m-h}/b_{m-r}\le m^{r-h}\), giving \(b_m/b_{m-r}=O_j(m^{r-1})\). The matching lower bound was proved above. By continuity and strict monotonicity, some \(d\in(d_0/2,d_0)\) arbitrarily near \(d_0\) gives a strictly negative rightmost anchor with \(AC>0\). This determines the exponent for uniform preservation of the stronger sign. Whether \(10B^2-AC\) changes sign at larger strengths is a separate question. Obtaining an effective onset or an elementary all-row argument at \(j=4,\ p=7\) remains open.

## The exact asymptotic first collision strength

Let \(d_*(n,j)\) be the smallest positive \(d\) for which \(F_d\) and \(A\) share a strictly negative zero. For all large \(n\) it exists, and
\[
                 d_*(n,j)\sim \frac{n^{j-2}}{2(j-2)!}.                 \tag{4}
\]
In particular \(d_*(n,4)\sim n^2/4\). At each \(n\) in this range \(AC<0\) holds at every root for \(0<d<d_*(n,j)\). At the first collision the simple moving root crosses a simple zero of \(A\) transversely, since \(dt/dd=1/H'(t)>0\). The stronger sign therefore fails immediately past this strength.

For the proof maximize \(n^{r-1}(1+x) C(-x)/B(-x)\) over the zeros \(-x\) of \(A\). A positive value gives an exact collision strength by reciprocation. There are no positive values for \(x\ge D_j n\) by the far-left theorem. The rightmost \(A\)-zero has \(x=o(1),\ R=a\sim((r-1)!n)^{1/r}\), and \(I_{-2r}/I_{-r}\to2\) by the Airy limit. It already gives a scaled value tending to \(2(r-1)!\).

For the reverse bound take any subsequence of maximizing roots. At fixed right-end ranks the same Airy limit applies. For ranks going to infinity, (3) may be used with arbitrarily small \(e\): the corresponding fixed Airy cutoff is eventually passed. It gives \(I_{-2r}/I_{-r}=2\cos(rq)+o(1)\). For growing \(R\), the preceding radius bounds sharpen to \(R^r/n\le(r-1)!+o(1)\) since \(R\le s_n+O_j(1)\), and \(xR^r/n=o(1)\) by the bounds \(O_j(b^{r-1}e^{-b})\) or \(x=O_j(L e^{-s_n})\). This gives the asserted upper bound on all such subsequences.

On the remaining compact radii pass to a convergent subsequence. At the limiting saddle \(z=Re^{iq}\), \(H_T=zT'(z)<0\) is real, \(x/n\to\tau=-1/H_T\), and the scaled value tends to \(2\tau R^r\cos(rq)\). If \(\cos(rq)>0\), put \(y=\Im z\). The compact saddle varies continuously from small \(R\); \(q+y<\pi\) initially and cannot reach \(\pi\), since \(\Im H_T=0\), \(\Im(ze^z)=0\) there, and \(\Im h(z)>0\) for \(0<q<\pi/j\). Thus \(0<y<\pi\), and
\[
 H_T=\frac{z^{r+1}}{(r-1)!}\int_0^1(1-v)^{r-1}e^{vz}\,dv .
\]
The integral has argument strictly between \(0\) and \(y\), by the open sector of angle \(y<\pi\). Since \(H_T<0\), its argument added to \((r+1)q\) equals \(\pi\). In particular \(q+y>\pi-rq>\pi/2\). Therefore \(\Re(ze^z)<0\), whereas all terms of \(h(z)=\sum_{k=1}^r z^k/(k-1)!\) have positive real part. It follows that
\[
                -H_T=\Re(h(z)-ze^z)>
                             R^r\cos(rq)/(r-1)! .
\]
Hence \(2\tau R^r\cos(rq)<2(r-1)!\). Limits with \(\cos(rq)\le0\) are already below the claimed maximum. This proves the convergence of the maximum and (4).

The last moving root starts at the last \(B\)-zero, strictly left of the last \(A\)-zero, and reaches zero only at \(d_0=H(0)\). Hence \(d_*<d_0\); all roots stay negative through the first collision. Until that time the continuation argument applies at every rank.
