# Every adjacent row extension of two full-height Schubert columns

**Theorem.** Start with a rank-\(n\) Schubert board consisting of two columns of height \(n-1\). Give each nonempty selected column set an arbitrary finite nonnegative weight, shared across its feasible placements. Append a row allowing zero, one, or both columns to enter that row, with the same weights. For every \(n\), the two \(Z\)-polynomials have simple negative roots and strictly interlace. The row difference \([Z_{n+1}(t)-(1+t)Z_n(t)]/t\) strictly interlaces \(Z_n\).

In partition notation, this answers the row-extension question when \(\lambda_2=\cdots=\lambda_n=3\), with \(\lambda_1\) arbitrary subject to the partition condition. The proof allows arbitrary fractional availability of the new one-rook and two-rook placements as specified below. It uses integer coefficient comparisons and a bounded interval certificate.

## Full-column summation and the last row

Let \(A_m^{(a)}=P_m^{(a,a)}(x)/P_m^{(a,a)}(1)\), and let \(A_m=A_m^{(1)}\). We use the [Motzkin normalization](../../../priority-frontier/schubert/rook_jacobi.md#common-interlacing-for-three-board-rows), with \(x=(1+t)/(1-t)\) and a paired step weight \(y=(x^2-1)/4\). The excursion series \(M(z)=\sum_{m\ge0} A_m z^m\) obeys \(M=1+xzM+yz^2M^2\). Lagrange inversion for \(zM\) gives, for integer \(a\ge1\),
\[
 [z^m]M^a = \frac{a}{m+a}[v^m](1+xv+yv^2)^{m+a}
          = \binom{m+a-1}{a-1}A_m^{(a)} .
\]
For the last equality, expand in powers of \(y\) and use the normalized Jacobi moment coefficients \(m!a!/((m-2j)!\,j!\,(j+a)!)\) at \(x^{m-2j}y^j\). These coefficients also follow directly from the even moments of the Gegenbauer probability kernel.

Let \(C_{m,0}=A_m\), and let \(C_{m,1},C_{m,2}\) be the path sums over all one- and two-element masks among the full set of interior times. Each mask corresponds to one feasible placement of a specified column set. Inclusion–exclusion over returns at these times gives
\[
 \begin{aligned}
 C_{m,1} &= (m+1)A_m-[z^m]M^2,\\
 C_{m,2} &= \tfrac{m(m+1)}{2}A_m-(m+1)[z^m]M^2+[z^m]M^3 .
 \end{aligned}
\]
For example, the two-cut sum has constant term \(\binom{m-1}{2}A_m\), subtracts \((m-2)[z^m](M-1)^2\), and adds \([z^m](M-1)^3\).

Write \(s=w_1+w_2\) for the sum of singleton weights and \(r\) for the independently assigned pair weight. Then \(F_n=C_{n,0}+s C_{n,1}+r C_{n,2}\). In the larger full board let \(E_0\) denote the contribution of the last new time \(n\) as a single mark, and \(E_1\) the sum over masks consisting of that time and one earlier time. Deleting an appended horizontal step at zero gives
\[
 E_0=C_{n+1,0}-xC_{n,0},\qquad
 E_1=C_{n+1,1}-xC_{n,1}-E_0 .
\]
A single allowed new cell permits all the two-element masks containing \(n\), since the other rook occupies an earlier row in the other column. It permits the last singleton in only its own column. Thus the three extensions have the general form
\[
 F_+=C_{n+1,0}+s C_{n+1,1}+r C_{n+1,2}-\eta s E_0-\epsilon r E_1 .
\]
Here \((\eta,\epsilon)=(0,0)\) adds two cells, \((1,1)\) adds none, and a single new cell has \(\epsilon=0\) and \(\eta s\) equal to the unextended column weight. Our comparisons hold on the entire square \(0\le\eta,\epsilon\le1\).

## A common Jacobi basis on the main angular interval

Take \(x=\cos\theta\in(0,1)\), \(z=1-x^2\), \(u=\sqrt z\), \(A=A_n^{(3)}\), and \(B=u (A_n^{(3)})'/n\). These last two values cannot vanish simultaneously. Put
\[
 a_m=1+(m+1)s+\frac{m(m+1)}2r,\qquad
 b_m=5+3(m+1)s+\frac{(m+1)(m-4)}2r .
\]
In \(x^{-m}F_m\), each coefficient in the gamma variable is obtained from \(x^{-m}A_m^{(3)}\) by multiplication by \((a_m j^2+b_m j+6)/6\) at coefficient \(j\). This follows by substituting the preceding identities and the normalized Jacobi coefficient ratios \(2/(j+2)\) and \(6/((j+2)(j+3))\).

Conjugating \(y\partial_y\) in the gamma variable \(y=(x^2-1)/(4x^2)\) by the factor \(x^m\) gives \((z/2)(m-x\partial_x)\). Applying its square and using
\[
                  z(A_m^{(3)})''-8x(A_m^{(3)})'+m(m+7)A_m^{(3)}=0
\]
then gives the full row in the common coordinates. With \(a'_m=2a_m,b'_m=2b_m\), define
\[
 P_m=48+m z[2b'_m-(m+5)a'_m+(2m+5)a'_m z],\qquad
 R_m=m[-2b'_m+6a'_m-(2m+5)a'_m z].
\]
The full rank-\(m\) row times 48 is \(P_m A_m^{(3)}+xu R_m(A_{m-1}^{(3)}-xA_m^{(3)})/u\). The same formula with the corresponding constant, \(s\), or \(r\) coefficients gives the three individual column groups. The normalized Jacobi recurrence and derivative identity transport the rank-\((n+1)\) coordinates to \((A,B)\) by \((A,B)\mapsto(xA-cuB,uA+cxB)\), where \(c=n/(n+7)\).

In these common coordinates take minus the determinant of the two row vectors times \((n+7)/u\). For a pair with unmodified coefficients \((P,R)\) at rank \(n\) and \((Q,S)\) at rank \(n+1\), the determinant expression is
\[
 n P Q+(1-z)((n+7)R Q-n P S)+(n+7)(1-z)z R S .
\]
For the term \(x\) times an old group \((Q,S)\), the corresponding expression is \((n+7)(1-z)(R Q-P S)\). These identities also incorporate both last-row subtractions.

The integer checker expands this determinant expression at the four corners of \((\eta,\epsilon)\in[0,1]^2\) in the monomials \(1,s,r,s^2,sr,r^2\). Substituting
\[
                 n=3+m,\qquad
                 z=\frac{24+(n^2+24)v}{(n^2+24)(1+v)}
\]
and clearing the positive denominator gives nonnegative integer coefficients in \(m,v\) for the six polynomials. The coefficient of 1 in the weights has positive constant term in \(m,v\) at all four corners. Thus the determinant has the strict sign for every \(n\ge3\) and \(24/(n^2+24)\le z<1\). The dependence on \((\eta,\epsilon)\) is affine, so the sign holds throughout the square. No two rows share a root there. At \(x=0\) the even row is nonzero, since all surviving Motzkin paths have the same number of paired steps and the empty mask contributes. [Integer checker](check_full_height_pair.py)

## The bounded endpoint comparison

For \(0<z\le24/(n^2+24)\), let \(b=n^2(1-x^2)/(4x^2)\in(0,6]\) and \(d=1/n\). Write \(G_a=x^{-n}A_n^{(a)}\) and \(G_{+,a}=x^{-n-1}A_{n+1}^{(a)}\), and use \(g_a=(G_a-1)/b\), \(q_a=(G_{+,a}-G_a)/(db)\). Their exact series are
\[
 \begin{aligned}
 g_a&=\sum_{k\ge1}
  \frac{(-1)^k b^{k-1}a!}{k!(a+k)!}\prod_{\ell=0}^{2k-1}(1-\ell d),\\
 q_a&=\sum_{k\ge1}
  \frac{(-1)^k b^{k-1}a!}{k!(a+k)!}\,2k\prod_{\ell=0}^{2k-2}(1-\ell d).
 \end{aligned}
\]
The second identity uses the finite difference of a falling factorial, so the division by \(d\) introduces no small denominator.

Put \(H_1=g_2-g_1\) and \(H_2=H_1-(1+2d)(g_3-g_2)\). In \(x^{-n}F_n\) the two column contributions are \(-b\alpha H_1,-b\beta H_2\), where \(\alpha=(n+1)s,\ \beta=n(n+1)r/2\). Define
\[
 \begin{aligned}
 Q_1&=q_2-q_1,\\
 Q_2&=Q_1-(1+2d/(1+d))(q_3-q_2)+2d(g_3-g_2)/(1+d),\\
 K_1&=(1+2d)Q_1/(1+d)+H_1/(1+d),\\
 K_2&=(1+2d)Q_2+2H_2,\\
 k_{1,\eta}&=K_1+\eta d q_1/(1+d),\\
 k_{2,\epsilon}&=K_2-2\epsilon d(K_1+d q_1/(1+d)).
 \end{aligned}
\]
The rank factors for the full new column contributions are \((n+2)/(n+1)\) and \((n+2)/n\), and \(Q_1,Q_2\) are the divided differences before these factors. The subtractions by \(E_0,E_1\) give the two displayed corrections. Thus
\[
 \frac{F_+}{x^{n+1}}=G_1+dbq_1-b\alpha(H_1+d k_{1,\eta})-b\beta(H_2+d k_{2,\epsilon}) .
\]

The interval certificate gives \(H_1,H_2>0\). Where \(G_1<0\) the old row is strictly negative. At each other point the certificate gives
\[
    G_1 k_{1,\eta}-b H_1 q_1>0,\qquad
    G_1 k_{2,\epsilon}-b H_2 q_1>0 .
\]
For nonzero weights any old root therefore has \(G_1>0\). Substitution of \(G_1=b(\alpha H_1+\beta H_2)\) into the new row makes it strictly negative. Zero weights give the original Jacobi pair.

The certificate checks \(3\le n\le23\) by the exact finite series. For \(n\ge24\), the truncation stops at \(k=12\). Each omitted term, for either series and \(a\ge1\), is bounded by \(2k6^{k-1}/(k!(k+1)!)\), since the active falling-factorial products lie between zero and one. The sum is below \(10^{-9}\). Outward-rounded intervals prove the claims on \(0\le d\le1/24,\ 0\le b\le6\) using this tail bound, at both endpoints of each of \(\eta,\epsilon\). [Checker](check_full_height_pair.py) · [Guarded replay](../verification/schubert-independent-pair.log)

## Root order

By parity the two comparison regions exclude shared roots on \((-1,1)\). At zero column weights the rows are consecutive simple Jacobi rows. Scale the weights continuously from zero to their prescribed values. At both endpoints \(x=\pm1\) the value is fixed, and the leading coefficients are positive by the nonnegative path weights in the original mark. At first contact the two rows would still weakly alternate and would share a root. The foregoing signs exclude such a contact.

Rank one has \(F_1=x\), and rank two has paired nonzero roots. At rank two the smaller gamma polynomial is \(1+(1+s)y\), with \(y=t/(1+t)^2\). In rank three the one-pair coefficient is at least \(3+2s\), as is seen by keeping the two height-one columns and allowing an empty appended row. Any new cells only add nonnegative one-pair contributions. The larger coefficient puts the extreme pair strictly outside the old pair, and rank three has the central root \(x=0\). These are all cases below the certified rank floor. The increasing change of variables \(t=(x-1)/(x+1)\) takes strict interlacing to the negative real axis. At an old root, the usual row difference evaluates to \(Z_{n+1}(t)/t\) and has degree at most \(n-1\), giving its strict interlacing.
