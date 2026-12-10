# Sharp five-row bound for independent Schubert mask weights

**Theorem.** Let \(n\ge2\) and \(H=\min(5,n-2)\). On the two Schubert path rows \(m=n-1,n\), use the same arbitrary nonnegative weights \(w_J\) on masks \(J\subseteq[H]\), with \(w_\varnothing=1\). Each weighted row has simple real zeros in the normalized interval \((-1,1)\), and the two rows strictly interlace. This holds for every Ferrers board confined to its first five rows when a unit part is appended. The associated difference \([Z_n(t)-(1+t)Z_{n-1}(t)]/t\) strictly interlaces \(Z_{n-1}(t)\).

**Sharpness in the mask model.** At \(n=8\), masks in \([6]\) can give a common zero to the two rows. One may use just the empty mask and the masks \(\{1\},\{1,6\}\), with respective weights
\[
                  1,\qquad \frac{78683446339}{30015685333680},
                    \qquad \frac{100304304568003}{15007842666840}.
\]
Their common zero is \(x=8/9\), corresponding to \(t=-1/17\). The independent mask example uses weights outside the cone of Ferrers column-subset contributions.

## Determinant and control near the endpoints

Set \(x=(1+t)/(1-t)\), \(z=1-x^2\), and \(A_j=P_j^{(1,1)}(x)/(j+1)\). Let \(F_{m,J}\) be the normalized Motzkin path sum restricted to positive height at each time in \(J\), and \(F_m=\sum_J w_J F_{m,J}\). By the [cut formula](../../../priority-frontier/schubert/rook_jacobi.md), for \(I=\{i_1<\cdots<i_k\}\subseteq J\) with \(i_0=0,\ i_{k+1}=m\),
\[
                  F_{m,J}=\sum_{I\subseteq J}(-1)^k
                         \prod_{a=0}^k A_{i_{a+1}-i_a}.
\]
It follows that each \(F_{m,J}\) is a linear combination of \(A_m,\ldots,A_{m-H}\). Use the backward normalized Jacobi recurrence to express both \(F_n,F_{n-1}\) in the basis \((A_n,A_{n-1})\). The determinant \(D\) of their two row vectors has the form
\[
          D=1+\sum_{J\ne\varnothing} l_J(n,z) w_J
                  +z\sum_{J,K\ne\varnothing} q_{JK}(n,z) w_J w_K,
           \qquad q_{JK}=q_{KJ},
\]
where the last sum is over ordered pairs. The expansions are rational in \(n\) and polynomial in \(z\), using the common cleared denominator \(\Delta(n)^2\), with \(\Delta(n)=\prod_{j=1}^H(n-j)\). Each quadratic numerator is divisible by \(z\).

For \(H=5\), \(n\ge160\) and \(0\le z\le1/70\), the exact coefficient inequalities, with \(s_J=\min J\), are
\[
                      l_J\ge-\frac{13s_J}{4n},
                      \qquad q_{JK}\ge\frac78s_Js_K .
\]
For \(1/70\le z\le1\) all \(l_J,q_{JK}\) are nonnegative. To verify these, the [checker](row_cone.py) forms the numerator polynomials by backward recurrence, multiplies the \(l_J\) inequality by \(n\Delta^2\) and the \(q_{JK}\) inequality by \(\Delta^2\). It writes each resulting polynomial in the nonnegative powers of \(n-160\). Each coefficient polynomial has nonnegative Bernstein coefficients on the verified rational subdivision of the corresponding \(z\)-range. All coefficients in these checks are rational. This covers all 31 linear terms and 496 symmetric quadratic entries. [Large-rank receipt](../verification/schubert-cones.log)

Scale the weights along the ray from the empty Jacobi pair to the desired weights. The leading coefficient of each polynomial is positive, since every Motzkin term contributes a nonnegative coefficient at the top degree and the all-horizontal path contributes one. Endpoint values are \(F_m(1)=1\) and \(F_m(-1)=(-1)^m\). At a first loss of strict interlacing, compactness and continuity give real roots in \((-1,1)\) and weak alternating order. A collision inside either row forces a shared root because the other row has an intervening root. Thus it suffices to rule out common roots at a first loss.

At a common root \(x>0\) of a first-loss pair use parity and the logarithmic derivative of \(F_n(1)\). The pair of roots \(x,-x\) gives
\[
              \frac{2}{1-x^2}\le F'_n(1)
                   =\frac{n(n+3)}4+
                     \frac12\sum_{J\ne\varnothing}s_J(n-\max J)w_J
                   \le \frac{n(n+3)}4+\frac n2 S,
                   \qquad S=\sum_J s_J w_J .
\]
The derivative formula counts paths with exactly one up/down pair in addition to the all-horizontal path. There are \(s_J(n-\max J)\) eligible up/down placements for nonempty \(J\). If \(z\le1/70\), put \(Y=S/n\) and \(a=1+3/n\). The endpoint bound and the coefficient estimates give
\[
 D\ \ge\ 1-\frac{13Y}{4}+\frac{7Y^2}{a+2Y}
       =\frac{\tfrac12Y^2+(2-13a/4)Y+a}{a+2Y}>0.
\]
For the strict inequality, the numerator discriminant is \(169a^2/16-15a+4\), increasing on \(1\le a\le67/64\) and negative at \(67/64\). The outer coefficient region gives \(D\ge1\), including \(x=0\). Parity treats negative \(x\). But \(D>0\) disallows a common root because \(A_n,A_{n-1}\) have none. This proves the large-rank result.

## Finite-rank separation

For each fixed \(n\), the ordered pair of values at a common \(x\) is the linear combination of the vectors \((F_{n,J}(x),F_{n-1,J}(x))\) with weights \(w_J\). It suffices to find, at every \(x\), a linear functional strictly positive on these vectors. For \(0<x<1\) each component is first divided by \(x^{m\bmod 2}\) and multiplied by \(4^{\lfloor m/2\rfloor}\). The checker then divides both components of every nonempty mask by \(1-x^2\). These operations preserve the existence of the functional, and leave integer polynomials in \(x^2\).

Represent the components by exact integer-scaled Bernstein coefficients on a dyadic interval for \(x^2\). A trial functional uses the directions of the midpoint vectors. It is accepted only if its dot product with every Bernstein coefficient vector is strictly positive in integer arithmetic. Otherwise the checker subdivides the interval at its midpoint by de Casteljau's algorithm. Thus floating-point angles only propose witnesses. The \(x=0\) case is separate: the even row is nonzero because the Dyck paths all have the same sign and there is a strictly positive excursion satisfying any admissible mask. Endpoint values were already fixed.

The replay certifies all ranks \(7\le n\le159\) for \(H=5\), using at most 19 nested bisections. Rank six uses \(H=4\), rank five uses \(H=3\), and the lower ranks use the [two-row and one-row theorems](../../../priority-frontier/schubert/two_row_extension.md). These are all admissible ranks since a mask must lie strictly before the end of the smaller row. The determinant and the finite certificate together prove strict interlacing. [Five-row finite receipt](../verification/schubert-finite5.log) · [Rank-six receipt](../verification/schubert-columns-pilot.log)

The map back to \(t\) is increasing and sends \((-1,1)\) onto the negative real axis. On consecutive roots of \(Z_{n-1}\), the row difference takes the values \(Z_n(t)/t\) with alternating signs. Its degree is at most \(n-2\) due to cancellation of the leading terms and constant terms of the two summands before division by \(t\). This gives strict interlacing for the row difference.

The sharpness values can be checked by the same integer cut expansion. At \(x=8/9\) the two masked vectors have nonzero determinant. The displayed weights solve the two-by-two rational system cancelling the empty vector, and both weights are positive. A selected Ferrers column subset allowing row mask \(\{1,6\}\) also allows \(\{1,2\}\), so the sparse assignment does not occur from a nonnegative mixture of column-subset contributions.
