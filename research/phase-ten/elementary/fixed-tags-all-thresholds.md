# Uniform tag-strength intervals at every fixed threshold

Fix \(j\ge4\), \(r=j-1\), and \(e\ge r\). Among \(n\) labels specify \(e\) as eligible. A block of size at least \(j\) has weight \(t\), an all-eligible \(r\)-block has weight \(1+\eta(t-1)\), and every other block has weight one. Let \(U_{n,e,\eta}\) be the sum of products of block weights over ordinary set partitions.

**Theorem.** There exist \(c_{j,e}>0\) and \(n_{j,e}\) such that for every \(n\ge n_{j,e}\) and every \(0<\eta\le c_{j,e}n^{j-3}\), the lower row \(U_{n-r,e-r,\eta}\) strictly interlaces \(U_{n,e,\eta}\). All roots are simple and negative. Each root of the upper row is strictly increasing in \(\eta\) throughout the indicated interval. At \(\eta=1\) this proves the eventual tag-by-tag comparison for **every fixed number of eligible labels at every fixed threshold \(j\ge4\)**. The two constants here are existential and may depend on \(e\).

Write \(P_n=P_{n,j}\), \(n=jN+s\) with \(0\le s<j\), \(m=\lfloor e/r\rfloor\), \(h=\lfloor(s+m)/j\rfloor\), and
\[
 a_k=\frac{e!}{(r!)^k k!(e-rk)!},\quad J_e(z)=\sum_{k=0}^m a_k z^k,
 \quad c=\frac{j!}{j^r}.
\]
The choice of disjoint eligible blocks gives the exact formula and derivative
\[
 U_{n,e,\eta}=\sum_{k=0}^m a_k\eta^k(t-1)^kP_{n-rk},\qquad
 \partial_\eta U_{n,e,\eta}=\binom er(t-1)U_{n-r,e-r,\eta}.            \tag{1}
\]
It suffices to prove the interlacing on every sequence \(n\to\infty\) with \(\eta>0\) and \(\eta/n^{j-3}\to0\). Otherwise for every integer \(i\ge1\) one can choose \(n_i\ge i\) and \(0<\eta_i\le n_i^{j-3}/i\) failing strict negative interlacing. We work on any such sequence, setting \(B_N=N^{j-3}/\eta\to\infty\). A subsequence of fixed residue \(s\) covers all possible limiting failures.

## Exact scaled polynomials for the outer roots

Let \(S=\sum_{a=1}^r z^a/a!\) and \(H=j!(e^z-1-S)/z^j=1+z/(j+1)+\cdots\). For an ordinary row \(v=jb+d\), its leading coefficient is \(v![z^d]e^S H^b/((j!)^b b!)\), with \([z^d]e^SH^b\sim b^d/((j+1)^d d!)\). At \(z=1/b\), positivity and boundedness of \(e^{S(1/b)}H(1/b)^b\) give the uniform coefficient ratio
\[
      [t^{b-l}]P_v/[t^b]P_v\ \le C_j (j!b^{j+1})^l,\qquad 0\le l\le b.
\]
Thus the relative discrepancy from the leading monomial is \(O_j(N^{j+1}/|t|)\) above a sufficiently large fixed multiple of \(N^{j+1}\).

Normalize (1) by \(T_Nt^N N^s,\ T_N=n!/((j!)^N N!)\). In the \(k\)th summand put \(\delta=\lfloor(s+k)/j\rfloor,\ u=s+k-j\delta\). Its leading monomial after normalization is
\[
 \frac{a_k c^k}{(j+1)^u u!}\,B_N^{-k}
      \left(\frac{t}{j!N^{j+1}}\right)^\delta(1+o(1)).                 \tag{2}
\]
Indeed its ordinary quotient is \(N-k+\delta\), the factorial ratio from replacing \(n\) by \(n-rk\) is \((jN)^{-rk}(1+o(1))\), and the residual coefficient of order \(u\) contributes \(N^u/((j+1)^u u!)\). The relative \(o(1)\) in (2) is uniform in \(\eta\), which was extracted exactly. The degree of the full polynomial is \(N+h\) by positivity of its leading summands. On \(|t|=K N^{j+1}\), for fixed sufficiently large \(K\), the \(k\ge1\) summands are \(O_{K,j,e}(1/B_N)\) relative to the ordinary leading term and the ordinary remainder is less than \(1/4\). Rouché gives exactly \(N\) roots inside.

On the outer scale \(t=j!c^{-j}N^{j+1}B_N^j x\), divide the last normalization by an additional factor \(c^{-s}B_N^s\), meaning that the full denominator is \(T_Nt^NN^s c^{-s}B_N^s\). The terms of (2) have order \(B_N^{-u}\) and converge on compact annuli to the polynomial
\[
                 \sum_{\delta:\ 0\le j\delta-s\le m} a_{j\delta-s}x^\delta.
\]
For \(s>0,h\ge1\) there is one more outer root. Set \(t=j!c^{-(j-s)}N^{j+1}B_N^{j-s}y\) and retain only the original denominator \(T_Nt^NN^s\). The surviving terms are \(1/((j+1)^s s!)+a_{j-s}y\): for \(\delta\ge1\), the exponent of \(B_N\) is \(s(1-\delta)-u\). For \(s=0\) the outer polynomial already supplies all \(h\) roots. At \(\eta=1\) these two scales have powers \((j-1)^2\) and \((j-1)^2-(j-3)s\) of \(N\), respectively.

## A coefficientwise Rolle argument for every residue

Every nonzero section \(f(x)=\sum_{h\ge0}a_{q+jh}x^h\), \(0\le q<j\), has only simple negative zeros. For a direct proof set \(E=e-rq\ge0\), \(D=\lfloor E/(rj)\rfloor\). Its normalized \(h\)th coefficient is
\[
 \frac{a_{q+jh}}{a_q}
    =\frac{1}{(r!)^{jh}}\frac{(E)_{\underline{rjh}}}{(q+1)_{\overline{jh}}}.
\]
Group the falling factors into \(rj\) progressions and the rising factors into \(j\) progressions. Up to a fixed positive exponential dilation in \(h\), the numerator parameters are \(\alpha_v=(E-v)/(rj)\), \(0\le v<rj\), and the denominator parameters are \(\gamma_w=(q+w)/j,\ 1\le w\le j\). Among these are one \(\alpha_v=D\) and one \(\gamma_w=1\), yielding \(\binom Dh\). Every other \(\alpha_v>D-1\), and every \(\gamma_w>0\).

On degree-\(D\) positive-coefficient polynomials with all roots negative, multiplication of coefficient \(h\) by \((\alpha)_{\underline h}\), \(\alpha>D-1\), preserves negative real roots and makes them simple when \(D>0\). Write the input as a positive constant times \(\prod_{i=1}^D(1+b_i x)\) with \(b_i>0\). Apply \(\prod_i(1-b_i\partial_y)\) to \(y^\alpha\), \(y>0\). At step \(k\) write the result as \(y^{\alpha-k}H_k(y)\), \(H_0=1\). The next polynomial is
\[
 H_{k+1}=(y-b_{k+1}(\alpha-k))H_k-b_{k+1}yH_k'.
\]
At a positive simple root of \(H_k\) its sign is the negative of the derivative sign. The sign at zero is opposite to that of \(H_k(0)\) since \(\alpha-k>0\); the leading term is monic of degree \(k+1\). This gives one simple positive root on each outside and in every intervening gap, starting at \(H_1=y-b_1\alpha\). Now \(H_D/y^D=\sum_h(-1/y)^h(\alpha)_{\underline h}[x^h]\prod(1+b_i x)\), proving the assertion. Multiplication instead by \(1/(\gamma)_{\overline h}\), \(\gamma>0\), follows by reversing, using this same operator with \(\alpha=\gamma+D-1\), and reversing back, because \((\gamma+D-1)_{\underline{D-h}}=(\gamma)_{\overline D}/(\gamma)_{\overline h}\). Starting from \((1+x)^D\) and applying the finitely many operators proves the claim for every section. The case \(D=0\) has no roots.

The lower row is encoded by \(b(z)=zJ_{e-r}(z)=zJ'_e(z)/\binom er\). Its section of residue \(q\) is exactly
\[
              b^{[q]}(x)=\frac{q f(x)+j x f'(x)}{\binom er}.            \tag{3}
\]
At each simple negative root \(\xi\) of \(f\) the residue of \(b^{[q]}/f\) is \(j\xi/\binom er<0\). The sections have the same degree when this degree is positive. Their roots interlace strictly, with the \(b^{[q]}\) roots on the right, by these residue signs, the positive leading terms and the nonnegative constant term. For \(q=0\), the last root of \(b^{[0]}\) is exactly zero. For \(q>0\) all its roots are strictly negative. Thus each simple nonzero limiting root in (2) produces a distinct real negative root by a sign change, and the degree count makes it simple. Equation (3) orders the two rows' roots even when their asymptotic scales agree.

For \(s<j-1\) the lower row has its base quotient \(N-1\), residue \(s+1\), and the same total number \(h\) of outer roots. Put \(q=(-s)\bmod j\). When \(s=0\), \(b^{[0]}=x J_{e-r}^{[j-1]}\); the zero root in this section is replaced by the lower row's intermediate-scale root when \(h>0\). When \(1\le s<j-1\), the upper and lower intermediate roots, if present, have respective sizes proportional to \(N^{j+1}B_N^{j-s}\) and \(N^{j+1}B_N^{j-s-1}\). In both cases the full outer ordering alternates, starting with an upper root and ending with a lower one when \(h>0\). For \(s=j-1\) the lower row has quotient \(N\), residue zero, and \(h-1\) outer roots. Its high roots interlace those of the upper \(q=1\) section by (3), followed by the upper intermediate root. Changing the quotient by one modifies both scales by \(1+o(1)\) with the same value of \(\eta\).

## Ordinary-scale roots and motion in the strength

The [finite-insertion proof at threshold four](arbitrary-fixed-tags.md) extends explicitly as follows. Fix a finite list of shifts \(l\), including \(\pm r\). At every ordinary zero \(P_v(-x)=0\) take the common coefficient contour and \(I_l=R^lP_{v+l}(-x)/(v+l)!\). Uniformly there,
\[
 |I_l|\le C_{j,e}\min(|I_r|,|I_{-r}|),\qquad
            (1+x)R^r/v^r=O_{j,e}(v^{3-j}).                            \tag{4}
\]
On the rescaled extreme \(w=(j+1)u/M,\ x=j!M/w^j,\ R=w\), the row residue shifts by \(\pm r\) are the two adjacent sections, nonzero at a zero of the central section. The fixed-\(u\) and common-phase formulae hold with any finite number of fixed amplitude indices. At an ordinary zero \(c/M\le w\le C\), giving \((1+x)w^r=O(M^2)\). For \(x\le Dv\), use the centered insertion \(((R/z)^l-\cos(lq))/\sin(rq)\). For \(0<q<\pi/j\) the sine quotient \(\sin(lq)/\sin(rq)\) is bounded and has absolute value one for \(l=\pm r\). The annulus bounds \(O_{j,e}(R/y)\) for the amplitude, \(O_{j,e}(1/y)\) for its local derivative, and the finite Airy-rank limit proportional to \(l\) times the same nonzero derivative apply as in the threshold-four proof. The radius bound here is the stronger \((1+x)R^r=O_j(v)\). All cited ordinary results hold for fixed \(j\ge4\). [Extreme sections](../../phase-nine/elementary/reachable-edge.md) · [Common phase with fixed amplitude indices](../../phase-nine/elementary/positive-density-anchors.md) · [All-rank contour and Airy bounds](../../phase-nine/elementary/all-rank-anchors.md)

Write \(A=P_n,\ L=P_{n-r},\ C=P_{n-2r},\ U=U_{n,e,\eta},\ F=U_{n-r,e-r,\eta}\). At each \(A\)-root \(-x\), expansion (1) and (4) give \(F/L=1+O_{j,e}(1/B_N)\) and \(U/L=-(1+x)\eta(\binom er+O_{j,e}(1/B_N))\). Each additional shift uses \(r\) fixed falling-factorial factors of order \(n\) and the insertion ratio from (4). At an \(L\)-root one obtains \(U/A=1+O_{j,e}(1/B_N^2)\), since the term of order \(\eta\) vanishes. If \(e\ge2r\), \(F/C=-(1+x)\eta(\binom{e-r}{r}+O_{j,e}(1/B_N))\) there, and for \(r\le e<2r\), \(F=L\) exactly. Finally \(U(0)>0\) along the sequence even if \(\eta>1\). Indeed \(P_v(0)/P_{v-r}(0)\ge\binom{v-1}{r-1}\) by choosing the size-\(r\) block of a distinguished label, so the relative correction to \(P_n(0)\) is \(O_{j,e}(\eta/n^{r-1})=o(1)\).

Ordinary strict directed interlacing therefore puts an upper zero after every \(A\)-zero and before the next \(L\)-zero (or zero endpoint), and a lower one after each \(L\)-zero and before the next \(A\)-zero when \(F\ne L\). For \(F=L\) use the ordinary lower roots themselves. The leading-coefficient circle already accounts for exactly these ordinary-scale degrees, so these roots are simple. They begin with an upper root for \(s<j-1\) and a lower one for \(s=j-1\), joining the outer roots in the alternating order asserted. This proves eventual uniform interlacing. At a root \(t_i\) of \(U\), strict interlacing gives \(F(t_i)/U'(t_i)>0\). Differentiating (1) yields
\[
   \frac{dt_i}{d\eta}=\binom er(1-t_i)F(t_i)/U'(t_i)>0,
\]
which proves the claimed motion throughout the uniform interval.
