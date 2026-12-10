# Legendre bounds for central Jacobi prefixes

Every present mixed group of the board \(1^p,2^q,H,K\) has its strict outward sign at every positive Jacobi node \(0<r\le1/2\) for every \(n\ge1501\) and all admissible \(1\le H\le K<n\). The assertion allows all \(p,q\) and independent finite nonnegative column weights. The Legendre estimates below prove the whole-height conclusion from \(n=4500\) directly, and the final directed height comparison proves the sharper rank floor.

## The free prefix

**Proposition.** Let \(A_j=P_j^{(1,1)}/(j+1)\), \(u=\sqrt{1-r^2}\), and let \(U_j\) be the Chebyshev polynomial of the second kind. For \(D\ge1\) and \(0\le r\le1/2\), put
\[
 S_D^*=\sum_{j=1}^D A_j(r)U_{j-1}(r)/r .
\]
Use polynomial continuation at \(r=0\). Then
\[
 0<u^2 S_D^*<2,\qquad
 0<2-u^2 S_D^*\le\frac{5.4}{\sqrt{D+1}} .
 \tag{1}
\]
For \(D\ge7\) the last upper bound holds with \(4.52\) in place of \(5.4\).

Write \(r=\cos\theta\), \(z=e^{i\theta}\), \(p_j=z^j A_j(r)\), and \(L=D+1\). The semicircle representation of \(A_j\) gives \(p_j=\mathbb E w^j\), with \(w=1-T+Tz^2\) and \(T\sim\mathrm{Beta}(3/2,3/2)\). In particular \(\mathbb E(1/T)=4\). Summing the geometric series and using \(1-z^2=-2iuz\) gives
\[
 u^2 S_D^*=2-\frac{\Re(z^{-1}q_L)}{2r},
 \qquad q_L=\mathbb E(w^L/T).
 \tag{2}
\]
Here the \(j=0\) term in the geometric sum is real. With \(x=2T-1\) the density in \(q_L/(4z^L)\) is \((1-x)/(\pi\sqrt{1-x^2})\). Let \(P_L\) denote the ordinary Legendre polynomial. Its integral representation gives
\[
\begin{split}
 q_L/(4z^L)
 &=P_L(r)-\frac{P_{L+1}(r)-rP_L(r)}{iu}\\
 &=P_L(r)-\frac{iuP'_L(r)}{L+1}.
\end{split}
\]
The second equality uses \((L+1)(P_{L+1}-rP_L)=-(1-r^2)P'_L\). Thus the deficit in (2) is \(2I/r\), where
\[
 I=P_L(r)\cos((L-1)\theta)+
       \frac{uP'_L(r)}{L+1}\sin((L-1)\theta).
 \tag{3}
\]
The semicircle representation and the earlier beta prefix formula appear in the [free and finite central estimates](../../../phase-ten/schubert/finite-central-cutoff.md#L5-L14).

Put \(t=\arcsin r\in[0,\pi/6]\), \(N=L+1/2\), and \(v(t)=\sqrt{\cos t}\,P_L(\sin t)\). The Legendre equation becomes
\[
 v''+\left(N^2+\frac1{4\cos^2t}\right)v=0.
\]
Let \(a_L\) be the norm of the initial state \((v,v'/N)\) at zero. For \(L=2m\), \(a_L=4^{-m}\binom{2m}{m}\). For \(L=2m+1\), the same binomial factor is multiplied by \(L/N\), since \(P'_L(0)=L P_{L-1}(0)\). The consecutive binomial ratio \((2m+1)/(2m+2)\) gives \(4^{-m}\binom{2m}{m}\le(3m+1)^{-1/2}\) by induction. In particular
\[
 a_L\le\sqrt{2/(3L-1)}\le L^{-1/2}.
 \tag{4}
\]
Variation of constants against the free rotation at frequency \(N\) bounds the state norm by \(a_L e^{t/(3N)}\) and the distance to the free state by \(a_L(e^{t/(3N)}-1)\), since \(1/(4\cos^2t)\le1/3\).

In \(\sqrt u\,I\), use this state in the terms \(v\cos((L-1)\theta)+v'\sin((L-1)\theta)/(L+1)\). The coefficient vector acting on \((v,v'/N)\) has norm at most one. The free value of these terms divided by \(a_L\) is
\[
\sin(3t/2)+
\begin{cases}
-\sin(Nt)\cos((L-1)t)/(2(L+1)),&L\text{ even},\\
\phantom{-}\cos(Nt)\sin((L-1)t)/(2(L+1)),&L\text{ odd}.
\end{cases}
\]
The term after the sine has modulus at most \(t/2\) in both parities. The state error is less than \(0.144a_L t\), by \(e^x-1\le x/(1-x)\) and \(N\ge5/2\). The remaining term in \(\sqrt u\,I\) uses \(u^{1/2}uP'_L(r)=v'+(\tan t/2)v\). Its modulus is at most \(a_L t(2/\sqrt3)e^{t/(3N)}/[2(L+1)]<0.21a_L t\). Since \(\sin(3t/2)\ge(3\sqrt2/\pi)t>1.35t\) for \(t>0\), this gives \(0.49a_L t<\sqrt u\, I<2.36a_L t\). The limit of \(I/r\) at zero has the same strictly positive lower bound from this estimate. Using \(t/\sin t\le\pi/3\) and \(u\ge\sqrt3/2\) in (3) proves
\[
 0<2-u^2 S_D^*\le5.4 a_L.
\]
The bounds \(5.4/\sqrt L\) and, for \(L\ge8\), \(4.52/\sqrt L\) follow from (4). In particular \(u^2 S_D^*>0\) for \(D\ge7\). For \(1\le D\le6\), the least Bernstein coefficients of the polynomials \(u^2S_D^*\) in \(x=r^2\) on \([0,1/4]\) are, in order,
\[
 3/4,\qquad 1/2,\qquad 27/32,\qquad 3/4,\qquad
 1257/1280,\qquad 29/32.
\]
These values follow from \((j+3)A_{j+1}=(2j+3)rA_j-jA_{j-1}\), \(A_0=1,\ A_1=r\), and \(U_{j+1}=2rU_j-U_{j-1}\), \(U_0=1,\ U_1=2r\). For a coefficient list \((a_j)_{j=0}^D\) in powers of \(x\), the Bernstein coefficient at \(\ell\) is \(\sum_{j=0}^{\ell}a_j4^{-j}\binom{\ell}{j}/\binom{D}{j}\). This proves all of (1).

## Reverse states at genuine nodes

Now assume \(n\ge1501\) and let \(0<r\le1/2\) be a zero of \(A_n\). Set \(V_d=A_{n-d}/A_{n-1}\), \(V_0=0\), and write \(V_d=\gamma_d(U_{d-1}+E_d)\). Use the orthonormal normalization \(\gamma_d=D_{n-1}/D_{n-d}\), with \(D_k=\sqrt{(k+1)(k+2)(2k+3)}\). The reverse state at index \(d\) advances by rotation by \(\theta\) composed with a perturbation of norm at most \(b_k+e_kr/u\), \(k=n-d\). In the notation of the original recurrence,
\[
 q_k=\frac3{(2k+1)(2k+3)},\qquad
 e_k=2(1-q_k)^{-1/2}-2,\qquad
 b_k=\sqrt{(1-q_{k+1})/(1-q_k)}-1 .
\]
The amplitude is increasing, and
\[
 \gamma_d\le\left(\frac n{n-d+1}\right)^{3/2},\qquad
 \gamma'_d\le\frac{3n^{3/2}}{2(n-d+1)^{5/2}}
 \tag{5}
\]
when extended continuously in \(d\). These estimates follow by differentiating the product in \(D_{n-d}\). The state normalization and its initial value are those of the [orthonormal recurrence, lines 7–25](../../../phase-nine/schubert/central-all-ranks.md#L7-L25).

At a positive Jacobi node, \(1/r\le n+3/2\), by the comparison of the distance of the first node from the center with the constant-coefficient angular equation. Keep the factor \(r\) in the perturbation \(e_kr/u\). For \(d\le2n/3+2\), the coefficient bounds \(e_k<7.1/n^2,\ b_k<22/n^3\) give a perturbation of norm at most \(30.5r/n^2\). Through \(d\le n/2+14\), one has \(2k+1\ge n-27\), hence \(e_k<3.2/n^2,\ b_k<7/n^3\) from the displayed expressions. This gives the sharper state perturbation \(10.8r/n^2\). In either range, telescope the product of perturbed rotations and divide the second coordinate by \(u\). The bound is \(d s\exp(ds)/u\) for a step bound \(s\), since the starting state is the free one of norm one. Consequently
\[
 \frac{|E_d|}{r}\le
 \begin{cases}
 36d/n^2,&d\le2n/3+2,\\
 13d/n^2,&d\le n/2+14.
 \end{cases}
 \tag{6}
\]
The corresponding amplitude bounds from (5) are \(\gamma_d<5.4\) and \(\gamma_d<2.91\), with \(\gamma_d<2.83\) through \(d\le n/2\). The node distance, longer recurrence range and forward estimates \(\sum_{j\ge1}|A_j|<3.8\), \(|A_j|<2.16j^{-3/2}\) are recorded in the [finite central convolution argument, lines 10–53](../../../phase-ten/schubert/finite-central-convolution.md#L10-L53).

Write \(S_{D,n}=\sum_{j=1}^D A_j V_j/r\) and \(d_j=2-u^2 S_j^*\). For \(1\le D\le n/2\), summation by parts gives
\[
 u^2 S_{D,n}
  =2-\gamma_D d_D+\sum_{j=1}^{D-1}(\gamma_{j+1}-\gamma_j)d_j+\varepsilon_D,
 \qquad |\varepsilon_D|<160\sqrt D/n^2 .
 \tag{7}
\]
Indeed \(\gamma_1=1\) and \(\sum_{j\le D}j|A_j|\le4.32\sqrt D\), so (6) bounds the residual by \(2.83\cdot13\cdot4.32\sqrt D/n^2\). For \(D\le6\) the Bernstein list gives \(d_D\le1.5\), and \(\gamma_D<1.0051\). For \(7\le D\le n/2\), the function
\[
 \frac{4.52}{\sqrt{D+1}}
           \left(\frac{n}{n-D+1}\right)^{3/2}
\]
is log-convex in \(D\). It is less than \(1.60781\) at \(D=7\) and less than \(0.467\) at \(D=n/2\), using \(n\ge1501\). Thus \(\gamma_Dd_D<1.60781\) throughout this range. Since \(|\varepsilon_D|<0.001946\) and each summand with \(d_j\) in (7) is nonnegative, it follows that \(u^2S_{D,n}>0.39\) on the first half.

For the analogous upper bound, (1) and (5) give
\[
 \sum_{j<D}(\gamma_{j+1}-\gamma_j)d_j
 \le \frac{5.4}{\sqrt n}\int_0^{1/2}\frac{3}{2}(1-t)^{-5/2}t^{-1/2}\,dt
 =\frac{21.6}{\sqrt n}.
\]
Indeed on \([j,j+1]\), \(d_j\le5.4/\sqrt{j+1}\le5.4/\sqrt{d}\) in the continuous degree \(d\) of (5). The substitution \(t=s^2/(1+s^2)\) in the integral gives \(3\int_0^1(1+s^2)\,ds=4\). Dropping the negative term in (7) now bounds \(u^2 S_{D,n}\) above by \(2+21.6/\sqrt n+0.001946\), also valid for \(D=0\).

For \(D>n/2\) use exact reflection,
\[
 u^2S_{D,n}=\frac{4n(n+1)}{(n+3)(n+4)}-u^2S_{n-1-D,n}.
\]
To obtain the full sum, write \(A(z)=1+rzA(z)-u^2z^2 A(z)^2/4\), so \([z^n]A(z)^2=-4(A_{n+2}-rA_{n+1})/u^2\). The two forward recurrences at \(A_n=0\) give \(A_{n+1}=-nA_{n-1}/(n+3)\) and \(A_{n+2}-rA_{n+1}=(n+1)r A_{n+1}/(n+4)\). Reflection follows because the summands \(A_j A_{n-j}\) are symmetric and the endpoints vanish. The full value exceeds \(4-24/n\), so the reflected lower bound exceeds \(1.42\). In particular
\[
                  u^2 S_{D,n}>0.39 \qquad(1\le D<n).
 \tag{8}
\]
This includes \(D=n-1\) by reflection of the empty prefix.

## Two-cut convolution bounds

Use the four raw masks \(S=\varnothing,\{1\},\{2\},\{1,2\}\), \(s=\max S\) or zero for the empty mask, and \(F_{j,S}=\sum_{v=0}^s t_v A_{j-v}\) on \(j>s\). Put \(b=1-5u^2/4,\ y=-u^2/4,\ \alpha=(2n+1)/(n-1)\). The polynomials \(\sum_v t_v z^v\) in raw order are \(1,\ 1-rz,\ 1-bz^2,\ 1-rz-yz^2\). The four corresponding drifts are \(c_S=0,\ 1,\ \alpha b,\ 1+\alpha y\). The negative of the mixed coefficient divided by \(r A_{n-1}\) is the sum of
\[
 c_S+(F_{j,S}V_j+F_{k,S}V_k-F_{j,S}A_{k-j}V_k)/r
 \qquad(s<j\le H,\ j<k\le K).
 \tag{9}
\]
The four physical groups are the empty mask, the first mask, the sum of the two singleton masks and the two-mark mask. In the combined group at \(j=2\) only the first singleton is used. This is the [mixed prefix identity and physical grouping, lines 7–29](../../../phase-nine/schubert/two-flag-theorem.md#L7-L29).

For any consecutive interval of positive indices, (1) shows
\[
 \left|\sum_{j\text{ in interval}}\frac{\Im p_j}{ru}\right|
 \le 2/u^2\le8/3.
\]
For any lattice set \(\Omega\) of pairs \((a,b')\) whose axial sections are intervals, use
\(\Im(p_a p_{b'})=\Im p_a\Re p_{b'}+\Re p_a\Im p_{b'}\).
Sum the imaginary coordinate first in each term and use the absolute mass \(P=3.8\) in the other coordinate. Then
\[
 \left|\sum_{\Omega}\frac{\Im(p_a p_{b'})}{ru}\right|
 \le \frac{304}{15},\qquad
 \left|\sum_{\Omega}p_a p_{b'}\right|\le P^2 .
 \tag{10}
\]
If the complex summand is multiplied by \(t_v z^v\), its normalized imaginary contribution costs at most \(|t_v|\,304/15+P^2 |t_v\sin(v\theta)|/(ru)\). Over the shifts of any decorated physical group, counting shifts in both masks of the combined group, the two coefficients sum to at most \(11/4\) and \(3/2\), respectively. The bounds use \(|b|,|y|\le1/4\), \(\sin\theta=u\) and \(\sin(2\theta)=2ru\). Thus the free contribution on an interval-section region is bounded by \(304/15\) for the empty group and by \(77.4\) for any decorated group.

In the three-piece term of (9), expand the short shift \(v\) before locating a long piece. For each \(v\), the lengths \(j-v,k-j,n-k\) are positive with sum \(n-v\). Choose the first length at least \(\lceil(n-v)/3\rceil\). Normalize that factor by \(A_{n-1}\), leaving forward lengths \(a,b'\) and a reverse index \(d=a+b'+v\le2n/3+2\). The three regions obtained by choosing the long factor are defined by linear inequalities in the remaining lengths. Additional restrictions \(d\ge h\) also preserve the interval sections. Expand \(\gamma_d\) as \(1+\sum_{h=2}^d(\gamma_h-\gamma_{h-1})\), so (10) for the free part costs at most \(5.4\) times its bound on each region. This is the [longest-piece partition, lines 29–44](../../../phase-ten/schubert/finite-central-convolution.md#L29-L44).

By (6), \(\gamma_d |E_d|/r<195d/n^2\) in this partition. The summed error per unit shift coefficient on one region is at most \(195(33\sqrt n+29)/n^2\), since \(\sum_{a,b'\le n}(a+b'+2)|A_a A_{b'}|<33\sqrt n+29\). There are three regions and the decorated shifts have total absolute coefficient at most \(11/4\). At \(n\ge1501\) these estimates give the absolute three-piece bounds
\[
                      329\quad\text{and}\quad1255
 \tag{11}
\]
for the empty and decorated groups, respectively.

When \(3\le H\le14\), a separate estimate gives a bound \(99H\) for every decorated three-piece term. Fix the first row \(j\). For \(k\le n/2\) put \(\ell=k-j\), and for \(k>n/2\) put \(\ell=n-k\) and reflect the \(k-j\) factor. Both ranges become interval sums of \(F_j A_\ell V_{\ell+j}/r\), with \(\ell+j\le n/2+14\). Here \(F_j\) is the physical grouped polynomial and uses the stated convention at \(j=2\). For the free term on each interval the bound is
\[
 |F_j|\,\frac83+P\frac{|\Im(F_j z^j)|}{ru}.
 \tag{12}
\]
For \(j=2,3\), the two coefficients are bounded by \(3/8\) and \(1.16\). The admissible \(j=2\) factor is \(-u^2/4\). At \(j=3\) the factors in physical decorated order are \(-r u^2/2,\ -r u^2,\ -ru^2/4\). For \(j\ge4\), use the central estimates \(|F_j|\le7j^{-3/2}\), \(|F'_j|\le9j^{-1/2}\). Odd \(j\) gives \(F_j(0)=0\) and the imaginary coefficient is at most \(9/(\sqrt j\,u)\le4.65\) for \(j\ge5\). Even \(j\) gives the bound \(j|F_j|\,\arcsin r/(ru)\le 1.21 j|F_j|<4.65\). Thus the coefficients in (12) are bounded by \(1\) and \(4.65\) for \(j\ge4\). [Grouped mask bounds, lines 50–56](../../../phase-nine/schubert/central-all-ranks.md#L50-L56)

Apply the monotone amplitude expansion to each of the two intervals, using \(\gamma_{\ell+j}<2.91\), then add the residual from (6). For each half the residual costs at most \(2.91\cdot13(n/2+14)P|F_j|/n^2\). The resulting sum over both halves is less than \(32\) at \(j=2,3\) and less than \(120\) at each \(j\ge4\). The bound \(64+120(H-3)<99H\) follows for \(3\le H\le14\).

## Recombining the physical groups

Assume \(H<K\) and \(H\ge3\). The diagonal \(H=K\) uses the same mixed sum as \(H=K-1\) since \(j<k\le K\). For \(H=1\), the only available first row is \(j=1\), so the empty mixed group is the single-long-column first short group. For \(H=2\), the first row in the empty mixed group can be \(j=1\) or \(2\), giving the combined single-short group of that theorem. Any other present mixed group at \(H=2\) requires the old mark \(1\) and the first row \(j=2\), giving the two-short group with one long column. The single-long-column theorem supplies these signs. [Height endpoints](../../../phase-ten/schubert/finite-central-cutoff.md#L36-L40)

For the empty group the single terms in (9) total \((K-H-1)S_{H,n}+H S_{K,n}\). Their coefficients are nonnegative and sum to \(K-1\). By (8) and (11) the quotient exceeds \(0.39(K-1)/u^2-329>0\) at \(K\ge845\), provided \(n\ge1501\).

For a decorated group \(G\), define \(C_{G,D,n}\) by summing \(F_{j,S}V_j/r\) up to \(D\) in its raw masks. Write \(B_{G,D,n}\) for this correction plus the corresponding single-column drift \(\sum_{S\in G}(D-s)c_S\) for \(D\ge3\). A star denotes the free value, with \(V_j\) replaced by \(U_{j-1}\) and \(\alpha\) by \(2\). The earlier central single-cut estimates give \(C_{G,D,n}\ge-55\) at \(n\ge257\), \(-7\le C^*_{G,D}\le10\) for every cutoff, and \(B_{G,H}^*>H/8\) for \(H\ge3\). [Finite correction and its free partial sums, lines 28–34](../../../phase-ten/schubert/finite-central-cutoff.md#L28-L34) · [Free single-cut margin, lines 42–54](../../../phase-ten/schubert/free-frequency-cutoff.md#L42-L54)

For \(H\le n/2\), Abel summation bounds the amplitude change by \(17(\gamma_H-1)\) using the interval \([-7,10]\). By (6) and the grouped bound on \(F_j\), the residual costs at most \(2.83\cdot13\cdot7\sum_{j\le H}j^{-1/2}/n^2<516\sqrt H/n^2\). The change of drift costs at most \(H/n\), from \(\alpha-2=3/(n-1)\) and \(|b|,|y|\le1/4\). Thus
\[
 B_{G,H,n}>H/8-17(\gamma_H-1)-516\sqrt H/n^2-H/n .
 \tag{13}
\]
From (5), \(\gamma_H-1\le cH/n\) with \(c=1.53\) if \(H\le14\), \(c=2.16\) if \(H\le n/4\), and \(c=3.657\) if \(H\le n/2\). These follow by bounding the secant of \((1-t)^{-3/2}\) from zero through the respective maximum of \(H/n\). For \(H\ge3\), \(516/(n\sqrt H)<0.2\) at \(n\ge1501\). If \(H>n/2\), the drift is at least \(0.49(H-2)\) and the correction is at least \(-55\). In the three ranges \(H\le14\), \(15\le H\le n/4\), and \(H>n/4\) the resulting bounds are \(B_{G,H,n}>b_G H\) with \(b_G=0.106,\ 0.099,\ 0.082\), respectively.

Counting the available second rows and first rows in (9) combines the single terms and part of the drift into \((K-H-1)B_{G,H,n}\). For each raw mask the remaining drift is \(c_S(H-s)(H+1-s)/2\), and the remaining second single term is \((H-s)C_{S,K,n}\). The drift summed over a group is at least \((H-2)(H-1)/5\). In particular the combined group keeps \(1+\alpha b\ge0.49\) on the common triangle and an extra nonnegative first-mask drift. The second term is bounded below by \(-55H\). For the combined group it uses \((H-2)(C_{\{1\},K,n}+C_{\{2\},K,n})+C_{\{1\},K,n}\), to which the grouped and first-mask lower bounds both apply. [Counting identity and drifts, lines 34–40](../../../phase-ten/schubert/finite-central-cutoff.md#L34-L40)

Using \((H-2)(H-1)/5\ge b_G H^2-0.6H\), the full decorated quotient is strictly larger than
\[
               H[b_G(K-1)-55.6]-|T_G|,
\]
where \(T_G\) is the three-piece term. For \(H\le14\), use \(|T_G|<99H\), giving \(0.106\cdot1499-55.6-99>0\) after division by \(H\). For \(15\le H\le n/4\), use \(|T_G|<1255\), giving \(0.099\cdot1499-55.6-1255/15>0\). For \(H>n/4\), \(H\ge376\) and \(0.082\cdot1499-55.6-1255/376>0\). This proves the true central signs for all admissible heights in the stated range, including \(K\) arbitrarily close to \(n\).

## All heights at central nodes

First consider the empty group with \(n\ge1501\). The [bounded-height theorem](../../short-height-interlacing/schubert/double-through-86.md) supplies \(K\le86\), and the preceding proof covers \(K\ge845\). For the intervening heights, retain \(n-k\) as the reversed piece in the entire three-piece sum. Then \(d=k\le844\le 2n/3+2\), so (6) and (10) bound the three-piece term by
\[
  \frac{304}{15}\gamma_K+\frac{195(33\sqrt n+29)}{n^2}.
\]
The error term is less than \(0.114\). The amplitude is below \(1.17\) for \(K\le149\), below \(2.83\) for \(K\le n/2\), and below \(5.4\) throughout. In the ranges \(87\le K\le149\), \(150\le K\le n/2\), and \(n/2<K\le844\), respectively, the single terms are greater than \(0.39\) times \(86,\ 149,\ 750\) by (8). Each lower bound exceeds the respective three-piece bound. This proves the empty sign for all heights.

For the decorated groups take \(n\ge4500\) and \(87\le K<1500\). We may keep \(n-k\) as the reversed piece, since \(K<n/2\). Write \(Q^*\) for the free mixed quotient, with \(V_j=U_{j-1}\) and \(\alpha=2\), and \(Q_n\) for the actual quotient. Fix \(c\) with \(\gamma_D-1\le cD/n\) for \(D\le K\). A valid \(c\) is any upper bound on the secant slope of \((1-x)^{-3/2}\) between \(0\) and \(K/n\), by (5). The single correction changes by at most
\[
17(\gamma_D-1)+516\sqrt D/n^2<(17c+0.082)D/n
\]
when \(D\ge2\). The change in the triple term costs at most \(77.4(\gamma_K-1)\) for the amplitude, plus \(2.83\cdot13(11/4)(33\sqrt K+29)/n^2\) for the error. The latter is less than \(1.4K/n\), since \(33\sqrt K+29\le62K\). The drift changes by less than \(HK/n\). Counting singles as above, including both terms of the combined group, therefore gives
\[
 |Q_n-Q^*|<
 \big((34c+1.164)H+77.4c+1.4\big)K/n .
 \tag{14}
\]

At the free value, the first-cut contribution is greater than \((K-H-1)H/8\) whenever \(K-H-1>0\). The remaining drift is at least \((H-2)(H-1)/4\), since \(\alpha=2\). The second correction is bounded below by \(-7H\), and the free three-piece term is bounded by \(77.4\) from (10) without a longest-piece partition. The strict free lower bound is thus
\[
 Q^*>R+180.6,\qquad R=\frac{H^2+(K-63)H}{8}-257.5 .
 \tag{15}
\]
Use \(H\ge3\) and \(H<K\), with the diagonal and small heights as above. If \(R\ge0\), use \(c=2.52\), valid through \(K/n\le1/3\). The right side of (14) is smaller than \((87H+197)K/4500\), which is at most
\[
\frac{696R+87(3052.25)+197(1499)}{4500}<R+180.6.
\]
Here \(HK=8R+2060+63H-H^2\) and \(63H-H^2\le992.25\).

If \(R<0\), then \(K\le749\), since \(H\ge3\). The [free central certificate](../../../phase-ten/schubert/finite-central-cutoff.md#L57-L71) gives \(Q^*>K/4\) throughout this range. For \(H\le11\) use \(c=1.89\), valid through \(K/n\le1/6\). Equation (14) is bounded by \((66H+148)K/4500<K/4\). For \(12\le H\le17\), \(R<0\) implies \(K<223\). Use \(c=1.61\) through \(K/n\le1/20\) to obtain \((56H+127)K/4500<K/4\). For \(H=18\) we have \(K<160\). Use \(c=1.58\) through \(K/n\le1/25\) to obtain \((55H+124)K/4500<K/4\).

If \(R<0\) and \(H\ge19\), the same \(K<160\) and \(c=1.58\) apply. Compare \((55H+124)K/4500\) with (15). Their difference in the order lower bound minus error bound is positive at \(H=19,\ K=87\). It is increasing in both variables on \(H\ge19,\ K\ge87\), as seen from its derivatives. Thus it stays positive throughout the remaining range.

## Directed height comparison from rank 1501

Put \(N=1501\) and retain \(87\le K\le1499\). The proofs above supply the empty group, \(K\ge1500\), \(K\le86\), and the endpoint cases in \(H\). The remaining \(3\le H<K\) require just a finite comparison uniform over all \(n\ge N\).

For the three decorated free first-cut terms use a common lower bound \(b_H\). For \(3\le H\le16\) take the minimum Bernstein coefficient of their three even polynomials on \(0\le r^2\le1/4\). The smallest two relevant for the transfer are \(b_3=5/8\) and \(b_4=1\), and \(b_8=49/16\). For \(H\ge17\) take \(b_H=(H-10)/2\). In fact the first single-mark drift is \(H-1\), the two-mark drift is at least \((H-2)/2\), and their free corrections are at least \(-4\). In the combined group the free value is
\[
(H-2)(1+2b)+C_1^*+Q_0^*-bD^*,
\qquad C_1^*\ge-4,\quad Q_0^*\ge0,\quad 0\le D^*\le 20/3 .
\]
Here \(b=1-5u^2/4\), as before. For \(b\le0\) use \(1+2b\ge1/2\). For \(b>0\) use \(2(H-2)\ge20/3\). The same free correction estimates show \(C_G^*\ge-11/2\) in each group. Indeed the combined correction is \(C_1^*+Q_0^*-1-bD^*\), and \(b\le1/16\). [Free single-column formulas and partial sums](../../../phase-nine/schubert/central-all-ranks.md#L27-L48)

At a proposed rank floor \(M\ge N\), define
\[
g_D(M)=\left(\frac M{M-D+1}\right)^{3/2},\qquad
L_D(M)=
\begin{cases}
13,&2D\le M+28,\\
36,&2D>M+28 .
\end{cases}
\]
For \(3D\le2M+6\), (5) and (6) bound all ranks \(n\ge M\), because \(g_D(n)\) decreases in \(n\) and the short recurrence range only expands. Define the single and triple change bounds
\[
\begin{split}
 e_D(M)&=17(g_D(M)-1)+14L_D(M)g_D(M)\sqrt D/M^2,\\
 t_D(M)&=77.4(g_D(M)-1)+\tfrac{11}{4}L_D(M)g_D(M)(33\sqrt D+29)/M^2.
\end{split}
\]
The first follows from Abel summation against the range \([-7,10]\) and the bound \(7j^{-3/2}\) for \(F_j\). The second keeps the last piece as the reversed factor and uses (10) and the sum of first moments through \(D\).

For the actual decorated first cut at \(H\), use \(M=\max(N,2H)\). The bound for \(n\ge M\) is \(b_H-e_H(M)-H/M\). If \(N<2H\), also take the minimum with \(0.49(H-2)-55\), which covers \(N\le n<2H\). Call the resulting lower bound \(b_{H,n}^{\rm low}\). Each true second correction is at least \(-55\), improved to \(-11/2-e_K(N)\) when \(3K\le2N+6\). Let \(S_K\) be the smaller upper bound on its absolute negative part. Let \(T_{H,K}\) be the smallest applicable three-piece bound among \(1255\), \(64+120(H-3)\) for \(H\le14\), and \(77.4+t_K(N)\) for \(3K\le2N+6\). The direct lower estimate is
\[
(K-H-1)b_{H,n}^{\rm low}+\frac{(H-2)(H-1)}5-HS_K-T_{H,K}.
\]

For \(3K\le2N+6\) one can also transfer a lower bound for \(Q^*\). Use
\[
(K-H-1)b_H+\frac{(H-2)(H-1)}4-\frac{11}2H-77.4
\]
or \(K/4\) when \(R<0\), whichever is larger. Subtract
\[
(K-H-1)e_H(N)+(H-1)e_K(N)+HK/N+t_K(N).
\]
This accounts for the two single corrections, the drift and the triple difference separately. The possible extra first-mask correction in the combined group is included in the coefficient \(H-1\).

The checker takes the larger of the direct and available transfer bounds. It uses integer square roots to round \(g_D(M)\), \(\sqrt D\) and the upper envelope values upward to multiples of \(10^{-12}\). Free Bernstein lower bounds are rounded downward. The minimum through all \(1{,}116{,}270\) height pairs is \(5425055431731/10^{12}\), at \(H=4,K=87\). This closes every remaining central height for \(n\ge1501\). The same proof leaves the noncentral nodes and the lower ranks outside the inherited certificates as separate obligations. [Directed checker](check_central_transfer_by_height.py) · [Kanako receipt](../verification/central-transfer-by-height-kanako.log)
