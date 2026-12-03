# Both height increments can be negative at actual Jacobi nodes

Write $Q_{H,K}$ for the empty-mask mixed quotient of the double column, and $q_{j,k}$ for its contribution from the chosen pair $j<k$. The first and second height increments each change sign at genuine Jacobi nodes. Near the outer edge the failure of the second increment has an explicit boundary layer. In the bulk the first increment can be negative and of order $K$. These are obstructions to proving mixed-prefix positivity by increasing one height at a time.

## The last cut near the opposite endpoint

For fixed positive integers $j,h$ and all sufficiently large ranks put $k=n-h$. Reflection in the [two-cut identity](../../phase-nine/schubert/two-flag-theorem.md) gives, exactly at every positive node $r$,
\[
 q_{j,n-h}=\frac{A_j V_j+A_h V_h-A_j A_h V_{j+h}}r,\qquad
                     V_l=A_{n-l}/A_{n-1}.                          \tag{1}
\]
In particular $q_{1,n-1}=2-(2+3/(n-1))r^2$. This is negative exactly when $1-r^2<3/(2n+1)$.

For general fixed $j,h$ let $z=1-r^2$ and $b=1/n$. The right side of (1), with $V$ defined by its backward polynomial recurrence, is real analytic near $(z,b)=(0,0)$, and
\[
 \frac{q_{j,n-h}}{jh}=\frac{5(j+h)+6}{8}z-3b+O_{j,h}(z^2+b^2).
                                                                    \tag{2}
\]
Indeed $A_l(\sqrt{1-z})=1-l(l+3)z/8+O_l(z^2)$ by its Jacobi derivative at 1. At $b=0$ we have $V_l=U_{l-1}$, with $U_{l-1}(\sqrt{1-z})=l-l(l^2-1)z/6+O_l(z^2)$. The increments of $V_l(1)$ obey $V_{l+1}-V_l=(1+3/(n-l))(V_l-V_{l-1})$, starting with increment one, giving $V_l(1)=l+3l(l-1)b/2+O_l(b^2)$. The cubic term in the free sine contributes $jh(j+h)/2$ to the $z$ coefficient of (1) and the two forward factors contribute $jh(j+h+6)/8$. The $b$ coefficient is $-3jh$. Division by $r$ leaves both linear coefficients unchanged.

For fixed $H,h$ the second height increment has the expansion
\[
 \frac{Q_{H,n-h}-Q_{H,n-h-1}}{h\,H(H+1)/2}
 =C_{H,h}z-3b+O_{H,h}(z^2+b^2),\qquad
 C_{H,h}=\frac{5((2H+1)/3+h)+6}{8}.                              \tag{3}
\]
Indeed when $n-h>H$ its new row contains exactly $j=1,\ldots,H$. Here $\sum j^2/\sum j=(2H+1)/3$. For sufficiently large $n$, in a fixed small band $0\le z<z_0(H,h)$ this increment is negative precisely for $z<3/(C_{H,h}n)+O_{H,h}(n^{-2})$, where the upper endpoint is the unique analytic zero supplied by the implicit function theorem. Its $z$ derivative is positive on that band by continuity. An identical conclusion holds for the individual pair (2), with $C=[5(j+h)+6]/8$.

The number of negative actual nodes in that band is
\[
                   \frac1\pi\sqrt{3n/C_{H,h}}+o(\sqrt n).        \tag{4}
\]
In particular the second height increment is negative at the largest node for all sufficiently large $n$. To see the count, write $r=\cos\theta$, $M=n+3/2$; $w=(\sin\theta)^{3/2}A_n(\cos\theta)$ solves $w''+[M^2-3/(4\sin^2\theta)]w=0$. Up to angle $a/\sqrt n$ successive zero gaps are at least $\pi/M$ by Sturm comparison. For a lower count restrict to $n^{-3/4}\le\theta\le a/\sqrt n$, where the frequency squared is at least $M^2-O(n^{3/2})$. Sturm comparison counts at least the interval length times $\sqrt{M^2-O(n^{3/2})}/\pi-O(1)$ zeros. The bounds give $a\sqrt n/\pi+o(\sqrt n)$ for every fixed $a>0$, and squeezing deals with a moving endpoint $\sqrt n\theta\to a$. An actual node on the sign boundary can affect the count by at most one. For $j=h=1$ the exact condition above gives $\sqrt{3n/2}/\pi+o(\sqrt n)$ negative positive nodes, all in this edge band.

## The first height in the bulk

Take $K=\lfloor n/2\rfloor$ and $H=3$. At any sequence of actual positive nodes $r_n\to r_0\in(0,1)$,
\[
 \frac{Q_{3,K}-Q_{2,K}}{K-3}\longrightarrow
      \frac{A_3(r_0)U_2(r_0)}{r_0}
      =\frac{(7r_0^2-3)(4r_0^2-1)}4 .                            \tag{5}
\]
Indeed the added first row has
\[
 Q_{3,K}-Q_{2,K}=(K-3)A_3V_3/r+
                 \sum_{k=4}^K(A_k-A_3A_{k-3})V_k/r .             \tag{6}
\]
The second term is uniformly bounded on each compact subinterval of $(0,1)$. The [reverse rotation bound](angular-two-cut.md) gives $|V_k|\le8/\sqrt{1-r^2}$ through $n/2$. In the semicircle representation $A_l=\mathbb E(r+\mathrm i\sqrt{1-r^2}X)^l$, the absolute integrand is at most $\exp[-cl(1-X^2)]$ times a constant multiple of the density $\sqrt{1-X^2}$. Integrating near both endpoints shows $|A_l|\le C(l+1)^{-3/2}$ uniformly on the compact interval. Since $V_3\to U_2$ uniformly there, (6) proves (5).

Every compact subinterval of $1/4<r^2<3/7$ therefore has a first-height increment bounded above by a negative constant times $K$ for all sufficiently large ranks. Sturm comparison in a fixed interior angle interval gives a positive proportion of the rank's positive nodes there. For example nodes converging to $r_0^2=1/3$ give limiting increment $-1/18$ per added pair. The underlying mixed coefficients still include all earlier allowed first and second rows; these negative increments concern their differences.
