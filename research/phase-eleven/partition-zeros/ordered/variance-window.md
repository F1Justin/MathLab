# A quantitative window uniform in all positive shapes

For \(0<\kappa\le\infty\) put
\[
       \mathcal V_\kappa(n)=n(1+W(n))+\frac{n^2}{1+\kappa}.
\]
Use the [Gamma rows](unit-theorem.md) with the ordinary endpoint
at infinity, and denote their root moduli in \(t-1\) by \(x_{v,i}\)
in increasing order. All comparisons fix the cutoff and the shape.

**Theorem.** Given any finite \(B>0\), there are \(J_B\ge2\)
and \(c_B>0\) such that if
\[
       j\ge J_B,\qquad N\ge0,\qquad \mathcal V_\kappa(N)\le B^2 j^2 ,
\]
the whole prefix through \(N+j\) has only simple negative roots,
in the full numbers \(\lfloor v/j\rfloor\). For
\(0\le v<v+e\le N+j,\ 1\le e\le j\),
\[
 \begin{aligned}
 \log\frac{x_{v,i}}{x_{v+e,i}}&\ge c_B\frac ej,\\
 \log\frac{x_{v+e,i+1}}{x_{v,i}}&\ge
                  c_B\left(\frac{j-e}{j}+\frac1i\right).
 \end{aligned}                                                     \tag{1}
\]
Each bound applies whenever both ranks exist. Both hold also in
the original variable \(t\). In particular every bounded degree
range \(N\le D j\) is covered simultaneously for all shapes.
The constants are existential.

**Proof.** We prove the same-rank lower bound \(c_B/j\) at one
step and the crossing lower bound \(c_B/i\) at a full step from
any starting row \(v\le N+j\). The comparison may use rows
through \(N+2j\). It suffices to consider \(v\ge j\), since
earlier rows are constants. The row \(j\) is linear with positive
coefficients. As \(j\to\infty\),
\(\mathcal V_\kappa(N+2j)=O_B(j^2)\) uniformly. For \(N\ge j\)
this follows from \(N+2j\le3N\) and \(W(3N)\le3W(N)\).
For \(N<j\) use \(N+2j\le3j\).

If a required assertion fails along a sequence, allowing the
scaled positive gaps to tend to zero, pass to a subsequence.
If the shapes stay bounded then \(N/j\) stays bounded.
The [bounded-shape theorem](variance-compact.md) proves both
bounds directly. Otherwise take \(\kappa\to\infty\). In the
[variance notation](variance-tail.md) one has
\[
 V(s)=s(1+r(s))+s^2/\kappa\le2\mathcal V_\kappa(s)
                      \qquad(\kappa\ge1).
\]
Indeed \(r(s)\le W(s)\). Conversely
\(\log s=r(s)+\log(r(s)+s/\kappa)-\log(1+1/\kappa)\)
for \(s>0\), so \(1+W(s)\le 2(1+r(s)+s/\kappa)\)
by splitting at \(s=e\). Thus for shapes at least one the
variance condition is equivalent up to constants to a bound on
the complete saddle variance.

Now \(S_0(v)^2=V(v)=O_B(j^2)\). The [all-rank comparison](variance-tail.md)
gives simplicity, and with \(m=v-ij\), the one-step log gap
is asymptotic to
\[
         \int_{m+1}^{m+1+j}\frac{ds}{V(s)}
                    \ge \frac{j}{V(v+j)}\gtrsim_B\frac1j.
\]
For the full shift take a subsequence with \(S_i(v)/j\) converging.
When the limit is zero or \(i\to\infty\), (2a) there gives a gap
at least \((1-o(1))\log(1+1/i)\), by positivity of the coefficients
of \(U/H\). In bounded degree this can also be seen directly
from the two dominant terms in each row and the coefficient
ratio in (7). If the limit is positive and \(i\) is fixed,
the degree diverges, since \(V(Cj)=o(j^2)\) for each fixed \(C\)
along \(\kappa\to\infty\). The fixed-rank limit in the
[positive-variance theorem](variance-drift.md) gives a full-shift
ratio strictly above one. This exhausts the subsequences and
proves both lower bounds with a common positive constant.

Sum the adjacent gaps through \(e\) steps at rank \(i\). For the
crossing comparison add to the full gap the \(j-e\) adjacent
gaps at rank \(i+1\) from \(v+e\) to \(v+j\). The ranks exist
throughout those sums. This proves (1). All translated moduli
exceed one by positivity of the rows on \(t\ge0\). Subtracting
one increases each larger-to-smaller ratio. Finally,
\(\mathcal V_\kappa(Dj)/j^2\le D^2+o_D(1)\) uniformly in shape.
\(\square\)

For example, fix \(a,b>0\). Whenever
\(j\ge a\sqrt{N(1+W(N))}\) and \(\kappa\ge b(N/j)^2\),
the theorem applies for large \(N\) with \(B^2=a^{-2}+b^{-1}\).
This permits simultaneous changes of all three parameters. In
contrast, the [limiting shape diagrams](phase-mass.md) first let
the row grow at fixed cutoff and shape.
