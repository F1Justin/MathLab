# Exact bisection and the full second-order dual for several active plateaus

Keep the cell means fixed in the [minimum-overlap problem](../../../papers/editions/overlap-refinement/overlap-refinement.tex). Let \(I\) be the free cells of the given profile, \(S\) its maximizing integer lags, and \(E=\{k:k,k+1\in S\}\) its maximizing unit plateaus. As in the paper, for a mean-zero perturbation \(h\) in those cells, let \(H(s)\) be its vector of within-cell primitives, and put \(R_h(t)=\int h(x)h(x-t)\,dx\). Write the exact overlap change as
\[
 C_{f+h}(k+s)-C_f(k+s)=U_k H(s)+V_k H(1-s)-R_h(k+s),
 \qquad D=U+V,\quad W=U-V.                                         \tag{1}
\]

## Exact bisection for any active set

**Theorem.** A strict mean-preserving bisection exists if and only if there is a real vector \(a\) supported on \(I\) such that
\[
      \sum_i a_i a_{i-k}>0\quad(k\in S),\qquad D_k a<0\quad(k\in E).
                                                                    \tag{2}
\]
When it exists, there are such bisections at arbitrarily small amplitudes. The criterion covers arbitrary numbers of adjacent or separated plateaus.

Write \(h_i=(a_i,-a_i)\) on the two half-cells. At an integer lag its autocorrelation is \(R_h(k)=\sum_i a_i a_{i-k}\). At the half-lag \(k+1/2\), each overlap joins opposite halves and so
\[
               R_h(k+1/2)=-\tfrac12[R_h(k)+R_h(k+1)].
\]
The first variation vanishes at integers and equals \(D_ka/2\) at the midpoint. Strict decrease at the active integers requires the first inequality in (2). By (1), the strict midpoint inequality then forces \(D_ka<0\). Conversely replace a vector satisfying (2) by \(\delta a\) for a sufficiently small positive \(\delta\). The integer decreases are strictly quadratic, the active midpoint decreases strictly linear to leading order, and the finitely many other knots have their original strict slack. Free cells have room for the change. The refined overlap is affine between the half-integer knots, completing the criterion.

## An exact criterion for every prescribed quadratic path

Fix an equal subdivision factor \(m\ge2\), and fix any mean-zero step direction \(h\) in the free cells. Let \(L_h(k,s)=U_k H(s)+V_k H(1-s)\). There exists a second direction \(w\) on the same grid for which the path \(f+\delta h+\delta^2w\) has **strict decrease to first or second order at every active fine knot** if and only if all of the following hold.

1. \(R_h(k)>0\) for all active integers \(k\in S\), and \(L_h(k,s)\le0\) for all \(k\in E\) and interior fine offsets \(s=j/m\).
2. For each unordered pair \(s,1-s\) of distinct offsets, restrict the first block to the indices \(A=\{k\in E:L_h(k,s)=0\}\) and the second block to \(B=\{k\in E:L_h(k,1-s)=0\}\). For every pair of nonnegative vectors \(\lambda,\mu\) on \(E\), supported on \(A,B\) respectively, and jointly nonzero, require
\[
 \lambda R_h(E+s)+\mu R_h(E+1-s)>0
 \quad\text{whenever}\quad
 (\lambda+\mu)D=0,\quad (\lambda-\mu)W=0 .                         \tag{3}
\]
The vectors of autocorrelations are indexed by \(k\in E\).
3. If \(1/2\) is a fine offset, let \(A=\{k\in E:L_h(k,1/2)=0\}\). Require \(\lambda R_h(E+1/2)>0\) for every nonzero \(\lambda\ge0\) supported on \(A\) with \(\lambda D=0\).

Each successful path is a strict refinement for all sufficiently small positive \(\delta\), for every translation of the refined profile. Condition (3) retains all the dependencies among \(W\) rows. The full-row-rank hypothesis from the earlier sufficient result is unnecessary in this formulation. When all first variations vanish and \(W\) has full row rank, (3) reduces to the paired stress test in the paper.

**Proof.** In (1) substitute \(\delta h+\delta^2 w\). At an active fine knot the linear coefficient is \(L_h\), and the quadratic coefficient is the linear variation of \(w\) minus \(R_h\). At active integers only the quadratic term is available to this order. At a pair of distinct offsets the two primitive values of \(w\) may be freely prescribed as \(c+e,c-e\). On the zero-first-variation subsets the required inequalities are precisely
\[
         (Dc+We)_A<R_h(A+s),\qquad (Dc-We)_B<R_h(B+1-s).
\]
Stack the two inequalities. A strict system \(Mx<r\) is feasible exactly when \(\nu r>0\) for every nonzero \(\nu\ge0\) with \(\nu M=0\). This follows by separating the affine space \(r-\operatorname{im}M\) from the open positive orthant. Applying it to the stacked matrix gives (3). At the midpoint there is only the primitive value \(c\), so the same alternative gives condition 3. Empty subsets impose no constraint. Interpolate the chosen primitive values linearly on each fine grid with endpoint values zero to obtain a valid mean-zero step direction \(w\). There are finitely many knots, and hence a sufficiently small common \(\delta\) preserves feasibility and every strict slack. Interpolation in the translation variable yields the full improvement.

This characterizes precisely the paths whose active-knot decreases are strict at order at most two for the prescribed \(h\). For a path with zero coefficients at both orders, higher terms can affect strictness. Existence of some improving subdivision for every profile with \(S\subset I-I\) and several plateaus is still open.
