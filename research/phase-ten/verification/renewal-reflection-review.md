# Independent review of the WT reflection estimate

I verified the [renewal reflection inequality](../wt/renewal-reflection-stability.md) and the asserted gap \(1/80000\) for each single nonnegative even window, including random or signed admissible tables.

For \(k(s)=H(-s)\) the equation at \(-s\) integrates \(k\) from \(s\) to \(1+s\), whereas that at \(s\) integrates \(h\) from 0 to \(s\) and \(k\) from 0 to \(1-s\). Subtraction gives the displayed equation for \(k\). The image of \(I_0(I-J)\) consists of reflection-symmetric functions, so its square vanishes and \(I-I_0(I-J)\) is the exact inverse. Two integrations give the three terms of \(m_s(y)\), all of whose sum is nonnegative. The column integral is exactly \(1/2\), and the row integral is \(1-s\).

On \(t\le-1\), positivity of \(B\) and support of \(A\) give \(H(t)\ge0\). Tonelli and evenness identify its negative tail integral with the \(D\) in the exact two-shoulder slack identity, including the renewal atom of mass one. Thus \(\|T\|_1\le D\), \(\int_1^\infty B\le D\). Extending \(P-\Omega\) by zero to the negative half-line costs no \(L^2\) norm. The translated window is supported in \([0,v]\), so its cross-correlation uses precisely this extension on \(s\ge0\). Young gives the factor one for a nonnegative window and pointwise Cauchy–Schwarz gives \(2/\sqrt3\) on a unit interval for a signed one. The two-sided \(\|E\|_1\) then costs \(6C_0\|M\|_2+12f+3D\), with \(2f+D\le3\Delta/4-2d^2\).

In the Picone identity the endpoint term is \(\lambda\cot\lambda\,z(1)^2\) with the stated sign. Since \(\lambda=3\pi/4>1\), this is at least \(-\lambda^2 z(1)^2\). The concave quadratic in \(d\) is increasing up to \(\sqrt{3\Delta/8}\) over the whole prescribed \(\Delta\)-range. The constants square to \(27/2+24/\pi^2\) and \(18+32/\pi^2\), respectively. Inserting the strict Fourier separation yields (1); the final integer comparison reduces to \(711^2=505521>500000\).

## A strengthened operator estimate

The same argument gives an explicit **\(1/65000\)** gap for a nonnegative even window. Write \(\Pi f=\int_0^1f\) for the constant projection, and split \(\mathcal M f=(1-s)\Pi f+Bf\). Then \(B1=B^*1=0\) and
\[
 \|\mathcal M\|_{\rm HS}^2=11/24,\qquad \|B\|_{\rm HS}^2=1/8 .
\]
Indeed over \(s+y\le1,\ y\le s\) the kernel is \(s+y\) and its squared integral is \(1/8\). On the other half of that triangle it is \(2y\), with integral of its square \(7/24\). Over \(s+y>1\) it is \((y-s)_+\), whose squared integral is \(1/24\). These integrals follow by the variables \(s+y,y-s\). Subtracting the row mean removes \(1/3\) from the squared norm.

For \(f=b\,1+w,\ \int w=0\), the constant part of \((I-\mathcal M)f\) is \(b/2\). The norm of the orthogonal part is at most \(|b|/\sqrt{12}+(1+1/\sqrt8)\|w\|_2\). Hence \(\|I-\mathcal M\|_{2\to2}<139/100\). Explicitly take \(k=139/100,\ v=65/48>1+1/\sqrt8\). The squared majorizing matrix has entries \(1/3,v/\sqrt{12},v^2\). The leading minor of its difference from \(k^2 I\), with the latter first, is positive, and the determinant is
\[
           k^2(k^2-1/3)-(k^2-1/4)v^2>0
\]
by direct rational multiplication. For the Volterra factor choose \(\lambda=7\pi/8\). Its boundary coefficient is \(-\lambda(1+\sqrt2)\ge-\lambda^2\) because \(1+\sqrt2<5/2<7\pi/8\). Thus \(\|I-I_0\|_{2\to2}\le\sqrt{1+64/(49\pi^2)}=:C\).

In the residual term use unit interval \(L^1\le L^2\) followed by the two sharpened bounds, with the original \(L^1\) estimate retained for \(F,T\). The two-sided upper bound becomes \(4kC\,d+12f+3D\) in the nonnegative case. Since \(24\sqrt{3/80}<4k\), the same quadratic optimization yields
\[
          \|B-A\|_1^2\le 6k^2(1+64/(49\pi^2))\,\Delta .
\]
The Fourier separator and \(\pi>157/50\) give
\[
  \Delta>
   \frac{(711/50000)^2}
        {6(139/100)^2(1+64/(49\pi^2))}
       >\frac{1}{65000}.
\]
The last inequality is equivalently the rational comparison \(6(139/100)^2(1+64/(49(157/50)^2))<65000(711/50000)^2\). As in the original proof, larger \(\Delta\) are covered directly. All improvements concern the interval operators and reuse the same Fourier witness.
