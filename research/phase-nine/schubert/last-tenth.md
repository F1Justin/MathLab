# All ranks for the last tenth of the height range

**Theorem.** Every board \(1^p,2^q,H\) with \(n-1-H\le n/10\) has \(n\) simple negative \(Z\)-zeros, for all admissible ranks and independent nonnegative column weights. This controls a moving interval of heights proportional to the rank.

Use the notation of the [large-rank proof](large-rank-theorem.md). Rank \(n\le256\) has its independent exact node certificate, so assume \(n\ge257\). Put \(D=n-1-H\), \(\Lambda=n(n+3)\), \(u^2=1-r^2\), \(d=\Lambda u^2\), \(B=1-5u^2/4,\ y=-u^2/4,\ \alpha=(2n+1)/(n-1)<2.012\). For \(G=1,2,12\) the corresponding full-prefix quotients are, with \(E=(n+3)(n+4)\),
\[
 Q_1^f=n-1-\frac{12n}{Eu^2},\quad
 Q_2^f=5+(n-2)(1+\alpha B)-\frac{36n+48}{Eu^2},\quad
 Q_{12}^f=n-1+(n-2)\alpha y-\frac{12n}{Eu^2}.
\]
These are the full-height table in the inherited Schubert proof. In passing to \(H\), each \(j=n-l,\ 1\le l\le D\), subtracts a constant \(1,\ 1+\alpha B,\ 1+\alpha y\), respectively, together with
\[
 \frac{A_l}{r}\{M_l,\ M_l+V_l-BV_{l+2},\ M_l-y V_{l+2}\},
 \qquad M_l=V_l-rV_{l+1}.
\]
This is the reflected identity at an actual node. The empty group has its all-height prefix theorem. We bound only an upper cost per deletion.

For \(l\le n/10+2\), the reverse state \(w_l=(rV_l-V_{l-1},uV_l)\) satisfies \(\|w_l\|\le[n/(n-l+1)]^3<7/5\). Subproducts obey the same scalar stretch bound. For \(l\le D+1\),
\[
 M_l=u(w_l)_2-r(1+3/(n-l))(w_l)_1,\qquad |M_l|<3/2 .
\]
The coefficient norm in this expression is at most \(1+3/(n-l)\). Consequently
\[
 |V_l-BV_{l+2}|\le (3/2)(1+r)+(7/20)u,\qquad
 |M_l-yV_{l+2}|\le3/2+(7/20)u.                                        \tag{7}
\]

**The extreme node.** The spectral moment lemma in [the two-flag proof](two-flag-theorem.md) gives either \(13.5<d<15\) or \(d>30\), since \(\sqrt{184}>13.5\). In the first case \(\theta=\arccos r<4/n\) from \(u<\sqrt{15}/n\) and \(\arcsin u<1.02u\) here. Each reverse step stretches the first coordinate and then rotates through \(\theta\). Starting from angle \(\theta\) and norm one, this leaves \(0\le\arg w_l\le l\theta<1/2\) and \(\|w_l\|\ge1\) throughout \(l\le D+2\). In particular \((w_l)_1>\cos(1/2)>7/8\). Since \(r>0.99,\ u<4/257\), \(M_l<-0.8\). Using \(V_l-BV_{l+2}=M_l+rM_{l+1}-yV_{l+2}\), all three reflected parentheses are negative. On this interval \(A_l>0\): the argument in \(\mathbb E(r+iuv)^l\) has magnitude at most \(l\theta\) before taking its real part. Only the positive constant drift can decrease a full quotient.

Here \(Q_{12}^f\ge n/9-1-45/(4n)>n/10,\ Q_1^f\ge Q_{12}^f\), by \(12n/(Eu^2)=12n^2/[(n+4)d]\). Likewise \(Q_2^f\ge n/3-1-57/n>0.32n\), using \((36n+48)/(Eu^2)\le(8/3)n\) and \(1+\alpha B\ge3-57/\Lambda\). The costs per deleted row are at most \(1,3.012,1\), respectively. The stated \(D\) leaves strict positivity.

**Other nodes with \(r\ge1/2\).** Here \(30/\Lambda\le u^2\le3/4\). \(Q_{12}^f\) and \(Q_2^f\) are concave in \(u^2\). Checking the two endpoints gives \(Q_1^f\ge Q_{12}^f>0.58n,\ Q_2^f>1.12n\). At the lower endpoint usable bounds are \(0.6n-1-22.5/n\) and \(1.8n-1-113/n\); at the upper one they are \(n-1-(2.012)(3/16)(n-2)-16/n\) and \(5+(9/8)(n-2)-48/n\). The combined deletion costs for \(1,12\) are at most \(4.7\), using (7) and \(|A_l|\le1\). For the grouped second mask use \(B\le r^2\): its cost is at most \(2.5+2.012r^2+3.35/r\). This convex function is below \(9.71\) at both endpoints of \([1/2,1]\). Again each full margin exceeds the cumulative loss.

**Center \(0<r\le1/2\).** All three full quotients exceed \(0.48n\). For example \(u^2\ge3/4,\ B,y\ge-1/4\) give
\[
 Q_{12}^f\ge n-1-(2.012)(n-2)/4-16/n,\quad
 Q_2^f\ge5+(n-2)(1-2.012/4)-48/n .
\]
The constant cost per cut is at most \(1.13\) because \(B\le1/16\). Each reflected term is at most 3. For \(1\le l\le63\), `check_tail_terms.py` proves this on the *entire* central interval for every integer \(n\ge\max(257,10l)\), with 6,426 exact forward-difference polynomial signs. It uses the Newton procedure described below for \(3-A_l(\cdots)/r\), with denominator \(4^{l+2}\prod_{i=1}^{l+1}(n-i)\) and the substitution \(r^2=s/4\). Its rank degree is at most \(l+1\) by the backward recurrence. No individual-node approximation enters this calculation.

For \(l\ge64\), the central Jacobi energy \(E_l\le8/l\) from the [effective proof](effective-onset.md) implies \(|A_l|\le4l^{-3/2},\ |A'_l|\le5l^{-1/2}\). Indeed the potential in the equation for \(Y=u^{3/2}A_l\) is at least \(l^2\); use \(u\ge\sqrt3/2\) to divide the bounds for \(Y,Y'\). When \(l\) is odd, \(|A_l/r|\le5/\sqrt l\), and all parentheses in (7), including the additional \(M_l\) for the grouped term, have modulus at most \(4.1\). Their normalized products are below 3. When \(l\) is even each parenthesis is odd. With the same product derivative estimate as in the effective proof,
\[
 |V_i|\le1.62,\qquad |V_i'|\le(7/5)(i/u^2+r/u^3)<1.89i+1.1 .
\]
The derivative of each parenthesis is bounded by \(5.2l+9\). For the grouped term this follows by differentiating \(2V_l-rV_{l+1}-BV_{l+2}\), using \(|B|\le1/4,\ |B'|\le1.25\); either of the other two bounds is smaller. Division by \(r\) costs at most this derivative bound, so \(|A_l(\cdots)/r|\le4(5.2+9/64)/\sqrt l<3\). Thus the total central loss is at most \(4.13D<0.48n\). This finishes the theorem.

## Filling the first 111 new heights at every rank

The precise obstruction at height 18 is also passed at *every* rank, along with all heights up to 128. For every \(18\le H\le128\), let \(P_G(n,s)=4^H\prod_{j=1}^{H-1}(n-j)\,Q_G(n,s)\); it has degree at most \(H-1\) in \(n\) by the backward recurrence. On the ranks \(n=257+m,\ m\ge0\) integer,
\[
 P_G(257+m,s)=\sum_{k=0}^{H-1}\binom mk\,\Delta^k P_G(257,s).
\]
The coefficients here are generated by exact forward differences from \(H\) consecutive rank samples. The nonnegative binomial coefficients certify the entire integer half-line. The code `check_height_range.py` verifies strict positivity of every difference on \(0\le s\le1\) for the three decorated groups. For clarity, for a degree-\(h\) integer polynomial \(p\), the coefficients of the reverse of \(p_{\rm rev}(1+x)\) have the signs of the Bernstein coefficients on \([0,1]\). If these do not yet prove the sign, the checker replaces \(p\) by \(2^hp(x/2)\) and \(2^hp((1+x)/2)\) to cover the two halves. The 24,309 difference polynomials required 155,716 positive leaves, with subdivision depth at most 5. The [all-node check](finite-certificate.md) supplies the lower ranks including the actual anchors at \(n=21,H=18\). These finite-height results supplement the uniform large-rank and proportional-height arguments.
