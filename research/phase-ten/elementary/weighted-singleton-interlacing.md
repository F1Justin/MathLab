# Independent singleton marks and strict deletion interlacing

Let $S$ be any finite label set. Assign every block of size at least two the weight $t$. For label $i$ give its singleton the weight $w_i(t)=1-b_i+b_i t$, independently for each $0\le b_i\le1$. Let $P_S$ be the sum of the products of these weights over all partitions. Then all zeros of $P_S$ are real. Every negative zero is simple. If at least one $b_i=1$, there is exactly one simple zero at the origin. This includes every actual eligible set at threshold two and every coordinatewise interpolation between such sets.

Set $H_S=P_S/t^{\epsilon_S}$, where $\epsilon_S=1$ when some $b_j=1$, and zero otherwise. When adding one label $i$:
* If $\epsilon_{S+i}=\epsilon_S$, then $H_{S+i}$ strictly interlaces $H_S$, with its rightmost root to the right of the rightmost $H_S$-root. Its degree is either the same or one greater.
* If $i$ is the first label with $b_i=1$, the two reduced polynomials have equal degree, and each root of $H_{S+i}$ lies strictly to the left of its corresponding $H_S$-root.

Constants use the empty list of roots. In particular the direction reversal is completely localized to the first compulsory singleton mark. All allowed weights may differ from label to label.

Distinguish the new label. If it forms a singleton the factor is $w_i$. In an old nonsingleton block insertion is counted once by $tP'_S$. For an old singleton $j$ the derivative counts $b_jt$, while inserting $i$ produces $t$. After deleting this old singleton the remaining partition contributes $P_{S-j}$. Thus
\[
 P_{S+i}=w_iP_S+tP'_S+t\sum_{j\in S}(1-b_j)P_{S-j}.               \tag{1}
\]
The constant coefficient is the product of the unmarked singleton weights. If it vanishes, one block containing all of $S$ supplies a strictly positive linear term (and the one-label case is $t$). Hence $H_S(0)>0$ in all cases. Removing a label from a term of maximal degree can lose at most one mark. Adding a singleton preserves or increases the maximal degree; it increases it by one whenever $b_i>0$. Thus the degree claims follow, including the subtraction of the compulsory zero.

Prove strict interlacing simultaneously for every deletion by induction on $|S|$. At a negative zero $z$ of $H_S$, each $j$ appearing with positive weight in the sum has $b_j<1$, whence $\epsilon_{S-j}=\epsilon_S$. The previous directed interlacing gives
\[
 P_{S-j}(z)/P_S'(z)=H_{S-j}(z)/H'_S(z)>0.
\]
For equal degrees this sign follows since the earlier rightmost root lies on the left, and the signs alternate at each earlier gap. For degree difference one it follows from the usual leading signs. In the ratio of (1) to $P'_S(z)$ the bracket multiplying $z$ is therefore strictly positive, also when the sum is empty. Dividing out the compulsory factors gives
\[
 \frac{H_{S+i}(z)}{H_S'(z)}
   =z^{\,1+\epsilon_S-\epsilon_{S+i}}\!
      \left(1+\sum_{j:b_j<1}(1-b_j)\frac{H_{S-j}(z)}{H_S'(z)}\right).
\]
In the first case it is negative at every old root. The positive value at zero gives the last new root to the right, and, when the degree increases, the positive leading coefficient supplies the additional root at the left. In the second case the ratio is positive, with equal degrees. The new root is in the left outside interval and in each internal gap. The number of disjoint sign changes exhausts each degree and proves simplicity. Constant stages follow from the same positive endpoint and leading coefficient since the new degree is at most one.

This mechanism relies on the nonnegative deletion coefficient $1-b_j$ in (1). At threshold four the deletion involves several earlier sizes. The [actual activation curvature](label-activity.md) gives the corresponding precise sign obligation there.
