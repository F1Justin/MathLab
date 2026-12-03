# The sampled Turán inequality on genuine far-left anchors

Fix \(j\ge4\), put \(r=j-1\), and take ordinary unordered-partition rows \(A=P_{n,j}, B=P_{n-r,j}, C=P_{n-2r,j}\). For any fixed \(d>0\), let \(F=B-d(1-t)C\). For each fixed \(K\), all sufficiently large \(n\) have at least \(K\) simple negative roots of \(F\), and at **each of its \(K\) leftmost real roots** one has \(A(z)C(z)<0\). In particular \(10B(z)^2-A(z)C(z)>0\) on this entire fixed-rank edge of the actual threshold-four, \(p=7\) strip (\(d=1\)). No all-row interlacing premise is required. The same comparison works simultaneously for the finitely many cancellations \(2r<p<3r\) for fixed \(j\). It remains an edge theorem even for thresholds at which ordinary rows can have a nonreal pair.

One residue class contributes an additional anchor on a different scale. Write \(n-r=jM+b\), \(0\le b<j\). For \(b=j-1\), the extreme anchor satisfies
\[
  z_{\rm esc}\sim-\frac{(j/(j+1))^{j-1}}{d(j-1)!}\,M^{2j-2}.
\]
Its neighboring anchors on the ordinary scale have magnitude of order \(M^{j+1}\). For the other residues there is no extra anchor at the far left. The growing scale \(M^{j-3}\) in the cancellation strength is the reason a fixed \(d\) has a perturbative effect in the ordinary edge window.

## The joint scaling of three reachable rows

Write \(S(z)=\sum_{a=1}^{j-1}z^a/a!\) and \(T(z)=\sum_{a\ge0}j!z^a/(j+a)!\). For a row index \(N=jm+s\) chosen from \(n,n-r,n-2r\), the known unordered EGF gives
\[
[t^k]P_{N,j}=\frac{N!}{(j!)^k k!}[z^{N-jk}]e^{S(z)}T(z)^k.
\]
Use a **common** \(w=(j+1)u/M\), \(t=-j!M/w^j\) and write \(P_{N,j}=D_N G_{N,M}(u)\), where \(D_N=N!(-M)^m/(m!w^N)\). The scaled functions are polynomials:
\[
G_{N,M}(u)=\sum_{l=0}^m(-1)^l\frac{(m)_l}{M^l}
 w^{s+jl}[z^{s+jl}]e^{S(z)}T(z)^{m-l}.
\]
Here \((m)_l\) is falling. As \(M\to\infty\) with \(s\) fixed these converge locally uniformly to
\[
G_s(u)=\sum_{l\ge0}\frac{(-1)^l u^{s+jl}}{(s+jl)!}.
\]
Indeed \(T((j+1)y/M)^{m-l}\to e^y\) uniformly on each fixed compact disk for fixed \(l\), since \(m=M+O(1)\). For \(|u|\le U\), Cauchy's bound on the positive series at \(z=2(j+1)U/M\) bounds each summand by \(C_U2^{-s-jl}\), since \((m)_l/M^l\le(1+1/M)^{M+1}\). This proves uniform convergence, including after removing the known factor \(u^s\).

The positive zeros of these exponential sections are simple and cyclically ordered: \(u_{0,k}<\cdots<u_{j-1,k}<u_{0,k+1}\). This is precisely Schubr's Lemma 2.4, a property of the limiting functions shared by both models. One proof uses the negative real zeros of the corresponding hyper-Bessel functions and the derivative cycle \(G_s'=G_{s-1}\), \(G'_0=-G_{j-1}\). [Schubr, public edition 1, §2.5](https://research.luminaryoddities.org/all-research?edition=1&paper=interlacing-windows-ordered-set-partitions-large-blocks)

## Which side of each moving anchor carries A and C

Let \(a=(b-1)\bmod j\), \(c=(b+1)\bmod j\). These are the residues of \(A,C\). We use the index of a polynomial as a subscript on \(D\). Directly from its factorials,
\[
 \frac{D_{n-2r}}{D_{n-r}}=e_M u^r,\qquad
 e_M\sim (-1)^{\lfloor(n-2r)/j\rfloor-M}
          ((j+1)/j)^r M^{-2r}.
\]
Writing \(G_B=G_{n-r,M}\) and \(G_C=G_{n-2r,M}\), the exactly normalized anchor is
\[
 \frac F{D_{n-r}}=G_B-d e_M\big(u^r+L M^{j+1}u^{-1}\big)G_C,
 \qquad L=j!/(j+1)^j .
\]
On compact annuli this tends to \(G_b\), with the perturbation from the second term of order \(M^{3-j}\). Each small conjugation-invariant disk around a positive \(u_{b,k}\) therefore contains exactly one zero, simple and real. The complementary compact intervals contain none by the nonzero minimum there.

At \(u_{b,k}\) the signs of \(G_a,G_c\) are determined by the cyclic ordering and positivity near zero. If \(1\le b\le j-2\) they are opposite, and if \(b=0,j-1\) they agree. Meanwhile \(D_nD_{n-2r}\) is positive for the interior residues and negative for both endpoint residues. Uniform convergence and the nonvanishing of both neighbors keep this sign for \(A C\) at each perturbed anchor. This supplies the stronger inequality \(AC<0\).

It remains to count roots approaching \(u=0\), because the map from positive \(u\) to negative \(t\) starts at minus infinity. For \(b<j-1\), \(e_M<0\); on a short interval \(0<u\le u_0\) both scaled rows are positive, uniformly after removal of their respective powers of \(u\). There are no roots there. For \(b=j-1\), \(e_M>0, c=0\). On the same short interval \(G_C\) and \(G_B/u^{j-1}\) are bounded above and bounded away from zero. The anchor equation implies \(u^j\asymp M^{3-j}\). Set \(u=M^{-(j-3)/j}v\) and multiply \(uF/D_{n-r}\) by \(M^{j-3}\). The resulting polynomials converge locally uniformly to
\[
  v^j/(j-1)!-dL((j+1)/j)^{j-1}.
\]
This has one simple positive zero. The preceding two-sided bounds keep every candidate positive \(v\) in a fixed compact subinterval of \((0,\infty)\); Rouché on a small disk and uniform convergence off that disk give exactly one. Substitution in the common \(t\) gives the displayed extreme-root asymptotic. Near this root the scaled \(A,C\) are positive after removal of their known powers, and \(D_nD_{n-2r}<0\). This covers the escaping anchor as well. Taking a compact interval containing any fixed number of the ordinary edge zeros completes the proof.

## What the estimate leaves open

The argument uses the joint three-row coefficient formula and their cyclic limit. It controls every fixed number of extreme anchors as the row grows. For indices growing with the row, uniform comparison of adjacent exponential-section values at the displaced anchors is still needed. At \(d\) on the scale \(M^{j-3}\) the normalized limiting anchor involves both \(G_b(u)\) and \(G_c(u)/u\). Extending an inequality certified at the edge across changing root ranks would address the remaining elementary induction. The threshold-nine failure and the phase-six low-moment and abstract-interlacing counterexamples remain applicable to arguments based only on those weaker data.
