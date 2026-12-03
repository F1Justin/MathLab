# Fourth-node integer prefixes at ranks 27–133

The [streaming checker](../schubert/check_fourth_low_ranks.py) uses the dyadic node brackets, Jacobi centers and product-error budget of the [bounded-height convolution certificate](../schubert/check_bounded_convolution.py). For each rank it exhausts the \(n/2\) positive-node brackets (integer part), whose disjoint ordering and opposite endpoint signs are proved with Jacobi recurrence errors below \(4n\) units. The known degree and parity account for the remaining roots, so the fourth bracket is the actual fourth positive root counted from the right. No angular extrapolation enters.

Use the shared scale \(S=2^{100}\), integer centers \(A_j=S A_j(r)+\mathrm{error}\), four mask arrays \(m_g(j)\), four drift centers \(c_g\) and the anchor orientation \(\sigma=\operatorname{sgn}(rA_{n-1}(r))\). For each last row \(K\), the increment in the unnormalized integer sum from a new first row \(j<K\) is
\[
 c_g S^2+S[m_g(j) A_{n-j}+m_g(K) A_{n-K}]
                    -m_g(j)A_{K-j}A_{n-K}.
\]
It is included starting at rows \(1,2,3,3\) in the four raw masks. Its prefix through \(H\) is added to the stored value at the same \(H\) from the preceding \(K\). This is exact counting by the last selected row. The diagonal \(H=K\) duplicates \(H=K-1\) since \(j<K\).

The four physical tests use raw masks \(0,1,1+2,3\). Every present oriented sum is debited \(100\,eS^2[HK-H(H+1)/2]\), in denominator \(S^3\), with the same rigorous all-products budget \(e\) as the predecessor. The debit counts all pairs even when a group starts later. Each absent group must be exactly zero. This checks \(1\le H\le K<n\), including the shortest rows and all angular bands, using \(O(n)\) stored integers and \(O(n^2)\) streamed row pairs per single rank. The bounded-height theorem handles all smaller ranks. Kanako checked 380,706 distinct row pairs and 1,522,503 present physical-group signs over the 107 ranks, with peak 18,595,840 bytes. All four minimum lower numerators over \(2^{300}\) are strictly positive. [Worker receipt](fourth-low-ranks.log)
