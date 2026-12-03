# The exact two-weight region for the ordinary Jacobi node test

Fix the weights \(a,b>0\) of the columns of heights \(3\le H\le K<n\). Across all ranks, both heights and every choice of the short columns, the region where every polynomial has the strict outward sign at every positive ordinary Jacobi zero is the epigraph of a finite convex, piecewise linear-fractional function of \(1/a\), with a specified rule on the boundary. Two independent sharp intercepts determine the closed convex hull of the failing reciprocal-weight pairs. The intercepts are real algebraic numbers. This characterizes the ordinary node test. Actual double roots have a separate criterion in the [short-column collision reduction](short-column-collisions.md).

Put \(P=\sum p_i,\ Q=\sum q_i,\ R=\sum_{i<j}q_iq_j\), where the \(p_i\) have height one and the \(q_i\) height two. At a positive zero of \(A_n\), divide the board value by \(-rA_{n-1}(r)\). The result is
\[
             L_0+P L_1+Q L_2+(PQ+R)L_3,\qquad
             L_g=c_g+a h_g+b k_g+ab m_g .                         \tag{1}
\]
The groups count respectively no short choice, a height-one choice, a height-two choice (its two possible rows), and two short choices occupying rows one and two. Their assignments are forced in column order once the two columns have been selected. The coefficients \(h_g,k_g\) are nonnegative and strictly positive wherever the mixed group is present, by the single-column theorem. The short-only \(c_g\) are nonnegative, with \(c_0=0\). The mixed \(m_g\) is the original two-cut signed sum, including the addition of the two raw masks of the same height-two column. [Single-column theorem](../../phase-nine/schubert/all-heights.md) · [Mixed groups](../../phase-nine/schubert/two-flag-theorem.md)

For a fixed node, (1) is strictly positive for every finite short-board choice if and only if
\[
                     L_0>0,\qquad L_1,L_2,L_3\ge0.                  \tag{2}
\]
The empty short board tests the first condition. A single short of arbitrarily large weight isolates either \(L_1\) or \(L_2\). Two height-two shorts of a common growing weight isolate \(L_3\) at quadratic order. Every negative coefficient thereby has a finite physical witness. The reverse implication follows directly from (1).

Only finitely many tuples \(i=(n,H,K,r,g)\) can have \(m_g<0\). The all-rank bounded theorem covers \(K\le33\). The growth and proportion theorems cover \(K\ge2\cdot10^{19}\), \(n\ge256K\), every \(K\ge3072\) with \(n\ge64K\), and all ranks \(n\ge128\cdot10^{19}\). Each supplies strict signs on the present mixed groups. Let \(I\) be the finite set of genuinely negative tuples in the remaining range. When \(m_g\ge0\), the empty group is strictly positive by either single and every other group has nonnegative value. [Bounded heights](bounded-height-convolutions.md) · [All tall heights](normalized-edge-slack.md) · [Arbitrary small height proportions](short-proportion-256.md) · [One sixty-fourth from 3072](intermediate-frequency-proportion.md) · [Absolute rank cutoff](outer-true-proportion.md)

Write \(u=1/a,\ v=1/b,\ s_i=-m_g\) on \(I\). Dividing the group in (1) by \(ab\) reduces its sign condition to
\[
    v\ge f_i(u),\qquad
    f_i(u)=\frac{(s_i-k_i u)_+}{h_i+c_i u}.
\]
In the open positive quadrant equality is forbidden exactly when at least one maximizing tuple with \(g=0\) reaches that point. Thus the lower boundary is \(f=\max_{i\in I} f_i\), with \(f=0\) for an empty list. On the positive piece the first derivative is \(-(h_i k_i+c_i s_i)/(h_i+c_i u)^2\) and the second is \(2c_i(h_i k_i+c_i s_i)/(h_i+c_i u)^3\). Pasting to zero preserves convexity. Two different positive pieces have at most two intersections unless identical. All coefficients are rational evaluations at algebraic Jacobi nodes and hence algebraic.

If \(I\ne\varnothing\), put
\[
      d_a=\max_{i\in I}s_i/k_i,\qquad d_b=\max_{i\in I}s_i/h_i .
\]
The closed convex hull of reciprocal-weight pairs at which a finite short board fails the strict node test is the triangle with vertices \((0,0),(d_a,0),(0,d_b)\). Indeed by convexity each branch lies below the line through its two intercepts, so every failing pair lies in that triangle. Approaching either intercept from the interior below a branch attaining the corresponding maximum gives strict violations at finite \(a,b\). The same holds on approaching the origin. Consequently for any \(\alpha,\beta>0\) the smallest nonnegative \(D\) such that \(\alpha/a+\beta/b>D\) guarantees all the outward signs is
\[
                  D=\max(\alpha d_a,\beta d_b).
\]
For \(I=\varnothing\) the entire quadrant passes and the sharp nonnegative threshold is zero. Whole-board real-rootedness follows throughout the passing region by the alternating ordinary-node count. Determining whether either intercept is positive, and whether any failing node test could produce nonreal zeros, remain open.
