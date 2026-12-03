# Terminal cardinality layers without a sum over all marked sets

Use reverse terminal indices \(1,\ldots,d\), effective ranks \(r_i\), \(r_0=0\), and the real and normalized imaginary layer sums \(R_e,G_e\) of the [cardinality test](terminal-cardinality-certificate.md). Put \(a=r+iu,\ u^2=1-r^2,\ y=-u^2/4\). The following transfer computes the exact layer polynomials of an **arbitrary** rank profile in time polynomial in its length.

Let \(B_{i,t,e}\) count admissible binary suffixes in positions \(i+1,\ldots,d\) that start with \(t\le r_i\) selected rows and end with \(e\) selected rows. It is zero at illegal states. Its terminal value is \(\mathbf1_{t=e}\) at a legal state and its backward recurrence adds \(B_{i+1,t,e}+B_{i+1,t+1,e}\). In particular \(a_e=B_{0,0,e}\).

Independently propagate Motzkin meanders of length \(i\), height \(b\ge0\), and \(t\le r_i\) selected rows. The initial state is \((0,0,0)\) of weight one. An up step has weight \(1\), a level step has weight \(ra\), and a down step has weight \(ya^2\). A step ending at positive height permits either keeping \(t\) or selecting the row and increasing \(t\) by one. At height zero only the first choice is available. Delete all states exceeding their rank ceiling. Let \(V_{i,b,t}\) be the resulting complex polynomial. Each completed excursion of length \(i\) has gained the factor \(a^i\), since its up and down counts are equal. Then exactly
\[
 R_e+i r u\,G_e=\sum_{\ell=1}^d\sum_{t=0}^{r_\ell}V_{\ell,0,t}
     \big[B_{\ell,t,e}
        -\mathbf1_{t<r_\ell} B_{\ell,t+1,e+1}\big].                    \tag{1}
\]
An excursion ending at \(\ell\) has that row absent and contributes the constrained first-cut polynomial for its marked prefix. The first suffix count completes this prefix to an admissible set. The second counts exactly the same continuations for which adding \(\ell\) also keeps the set admissible. Their difference is the nonnegative integer number of pivotal continuations, with all subsequent prefix constraints accounted for. This proves (1) at the two removable angular endpoints as a polynomial identity as well.

Both recurrences require \(O(d^3)\) rational operations per rational angular argument and a polynomial number of states. The whole right hand side for all \(e\) costs \(O(d^3)\) additional operations, and \(d+1\) evaluations determine the layer polynomials. These bounds count rational operations, allowing their bit lengths to grow. They apply to each individual profile, including those with many nontrivial deadlines.

## One cardinality ceiling

For the family \(|D|\le k<d\), put \(p_\ell=a^\ell A_\ell(r)\), \(P(z)=\sum_{\ell\ge0}p_\ell z^\ell\). The angular correction \(W_{d,k}\) in the [pivotal formula](terminal-pivotal-prefix.md) has the exact reduction
\[
 W_{d,k}=\sum_{q=1}^{k+1}(-1)^{q-1}
       \frac{\binom{k}{q-1}}{\binom{d-1}{q-1}}
                   \sum_{\ell=1}^d [z^\ell](P(z)-1)^q.                \tag{2}
\]
For fixed pivotal position \(\ell\), its \(k\) other chosen rows form a uniform subset of the other \(d-1\) positions. Inclusion-exclusion at the internal zeros of the excursion forces \(q-1\) distinct zeros. A prescribed set of such rows is selected with probability \(\binom{k}{q-1}/\binom{d-1}{q-1}\). Splitting at these zeros gives the \(q\)-fold product of positive-length unrestricted excursion series. Sum over the pivotal position to obtain (2).

Every power in (2) reduces to one shifted Jacobi family for each term of its binomial expansion:
\[
 [z^\ell]P(z)^q=\binom{\ell+q-1}{q-1}a^\ell
      \frac{P_\ell^{(q,q)}(r)}{P_\ell^{(q,q)}(1)}
       \qquad(q\ge1).                                                   \tag{3}
\]
Indeed \(U=zP=z(1+raU+ya^2U^2)\). The Lagrange coefficient is \(q/(\ell+q)\) times \([t^\ell](1+rat+ya^2t^2)^{\ell+q}\). Dividing by the displayed binomial factor and \(a^\ell\) gives
\[
       \sum_{s\le\ell/2}
             \frac{\ell!\,q!}{(\ell-2s)!\,s!\,(q+s)!}\,r^{\ell-2s}y^s .
\]
This is the ultraspherical moment \(\mathbb E(r+iuV_q)^\ell\), where the density of \(V_q\in[-1,1]\) is proportional to \((1-v^2)^{q-1/2}\). Its even beta moments give the formula term by term, and its usual normalized Gegenbauer polynomial is precisely the Jacobi quotient in (3). In particular all ceilings with a fixed number \(k\) of admitted terminal rows use only the first \(k+1\) symmetric Jacobi families, however long the terminal segment is.

## At most one selected row in an arbitrarily long terminal interval

For each fixed \(\delta>0\) there is \(d_0(\delta)\) such that for every fixed \(d\ge d_0(\delta)\), all sufficiently large ranks and all selected lists with terminal family \(|D|\le1\) have the four actual strict signs at every positive Jacobi node whenever the selected fraction \(m/(n-1)\ge\delta\). The rank threshold may depend on \(d,\delta\). One realization has one selected full-height column and all remaining selected columns of height \(n-1-d\). The [dilute bound](dilute-mixed-terminal-heights.md) separately allows a neighborhood of zero density for every fixed \(d\).

Here the correction is \(1+\gamma W\), with
\[
 \gamma=\frac{(d-1)\tau^2}{1+(d-1)\tau},\qquad
 W=Z_d-1-\frac{1}{d-1}
                 \sum_{\substack{i,j\ge1\\i+j\le d}}p_ip_j,\qquad
 Z_d=\sum_{\ell=0}^d p_\ell .
\]
Write \(I=\Im W/(ru)\), \(T=(r\tau+iu(1+\tau)/2)^2M\) for a full group multiplier, and \(J=\Im T/(ru)>0\). The exact limiting numerator divided by \(J\) is \(1+\gamma\Re W+\gamma(\Re T/J)I\).

On every strip \(u\ge u_0>0\), the displayed triangular sum and its normalized imaginary coordinate are bounded independently of \(d\). On \(r\ge1/2\) this follows from \(\sum|A_i|\le5.2/u\). On \(r\le1/2\) use the uniform derivative bound for the summed two-fold convolution and parity at zero. The same strip bounds hold for the real and normalized imaginary parts of \(Z_d\) by its geometric beta formula and the Fejér estimate. Since \(\gamma-\tau=O(1/d)\), the correction differs in both coordinates by \(O_{u_0}(1/d)\) from the common-deficit \(1+\tau(Z_d-1)\). The full-group ratios \(|\Re T/J|\) are bounded for \(\tau\ge\delta\). The uniform positive margin for the common-deficit numerator divided by \(J\) in the [Fejér transfer](growing-terminal-deficit.md) therefore gives strictness on each such strip. [Convolution bounds](free-frequency-cutoff.md)

Suppose instead \(d\to\infty\), \(u\to0\), and set \(L=\min(d,1/u)\) with \(L=d\) at zero. The Jacobi envelope just used gives \(|W|\le C(L+L^2/d)\le2CL\). By the free-prefix identity, \(I=Q^*_{\varnothing,d,d}/(d-1)\) and
\[
                           I\ge c L^2
\]
along this double limit. To check the uniform lower bound take subsequences of \(du\). At \(du\to0\), the free pair \(i<j\) contributes at least \((5/8-o(1))i\), giving order \(d^3\) before division. At \(du\to X\in(0,\infty)\), \(u^3Q^*\to E(X,X)>0\). At \(du\to\infty\), \(u^2Q^*/d\to2\). These three limits exclude a sequence with \(I/L^2\to0\). [Uniform double-column starting margin](iterated-separated-flags.md)

At \(u=0\) the real part of \(T\) is \(\tau^2M(1)>0\): the four endpoint multipliers are \(1,\tau,\tau,\tau(3-2\tau)\) up to their group ordering. Compactness gives \(\Re T/J\ge c_\delta>0\) near this endpoint. Since \(\gamma\) is bounded away from zero along the sequences in question, the positive term of order \(L^2\) dominates the real correction of order \(L\). The strip and endpoint arguments exclude failures along any sequence \(d\to\infty,\ \tau\ge\delta\). At each remaining fixed \(d\) in the claimed range, compactness and the fixed-terminal transfer then give the actual-node rank threshold, including density tending to one.
