# The optimized WT cost of a compact window law depends only on its autocorrelation

Let a finite law consist of bounded real windows \(w_i\) of mass one in \([-r,r]\), of probabilities \(p_i>0\) summing to one. Set
\[
 B=\sum_i p_i w_i*\widetilde w_i\ge0,\qquad
            \beta=B(0)=\sum_i p_i\|w_i\|_2^2 .
\]
The branches may be asymmetric, and individual autocorrelations may change sign. Tables are allowed to depend on the window branch. Let \(\alpha_{\rm tab}\) be the least actual table surplus in the sense of infimum over all complete finite WT tables for the fixed law. For a covered interval of length \(L\) the surplus is \(\sum_i p_i\|t_i\|_2^2-L\). Randomizing a table conditional on its branch may be replaced by its conditional mean. The two WT edges, interior plateau and prescribed support use the [centered window-law definitions](../../../papers/editions/wt-width/wt-width.tex).

For a compact interval \(I\) write
\[
 \operatorname{Cap}_B(I)=
   \left(\min_{\nu\ {\rm probability\ on}\ I}
                        \iint B(x-y)\,d\nu(x)d\nu(y)\right)^{-1}.
\]
There is a constant depending on the fixed law such that, as \(L\to\infty\),
\[
           \boxed{\operatorname{Cap}_B([0,L])=L+\alpha_{\rm tab}
                                  +O_{w,p}(L^{-1}).}                    \tag{1}
\]
In particular any two compact window laws with the same \(B\) have exactly the same optimal full table product \(\beta\alpha_{\rm tab}\). They can have different numbers of branches or Fourier zeros in individual windows. If \(B\) has a compact even factor, optimizing a single even window with its table gives the same product as optimizing all branch-dependent tables for the given law. The result concerns the optimized surplus with unrestricted declared width. The cost of a specified input table is additional data.

## The free interval and its equilibrium measure

For \(S>0\), put \(e_S=\operatorname{Cap}_B([0,S])\). The energy minimum is attained by compactness and continuity of \(B\). Its positive value follows from
\[
    \iint B(x-y)d\nu(x)d\nu(y)=\sum_i p_i\|\widetilde w_i*\nu\|_2^2,
\]
since each convolution has mass one. It is strictly convex on probabilities because \(\widehat B\) is positive near zero and the Fourier transform of a compact signed difference is entire. Perturbation toward a unit atom at each \(x\in[0,S]\) shows that the potential of the minimizing probability is at least its energy everywhere there and equal to its energy on the support.

Scale the minimizing probability to a measure \(\sigma_S\) of mass \(e_S\). Thus \(B*\sigma_S\ge1\) on \([0,S]\), with equality \(\sigma_S\)-almost everywhere. Put \(t_i=\widetilde w_i*\sigma_S\). These profiles are bounded, supported on \([-r,S+r]\), and \(Tt=\sum_i p_i w_i*t_i=B*\sigma_S\) is their aggregate cover. Their total energy equals \(e_S\). Conversely any vector of \(L^2\) tables covering \([0,S]\), with no imposed plateau, has total energy at least \(e_S\) by testing its cover against \(\sigma_S\) and using Cauchy–Schwarz. Thus \(e_S\) is the exact free-interval least energy.

The free tables obey the identity
\[
       \sum_i p_i\int_{-r}^{S+r}|t_i(x)-1|^2dx=S+2r-e_S\le2r .         \tag{2}
\]
Indeed \(\int t_i=e_S\) for every branch and the total squared energy is \(e_S\). Also \(e_S=\int B*\sigma_S\ge S\) since \(B\ge0\) on the whole line and the potential is at least one on \([0,S]\). This uniform estimate controls the cost of restoring the WT plateau.

## Copying two finite shoulders into a prescribed interval

Take \(S\ge L\gg r\). For \(u\in[L/16,L/8]\), copy the original profiles on \(x\le u\) without translation and copy \(t_i(x+S-L)\) for \(x\ge L-u\). Fill the interval between the copies with one. The part removed in the source is \(J=[u,S-u]\). For any measurable \(E\subset[-r,S+r]\), put
\[
 X(E)=\sum_i p_i\int_E|t_i-1|^2 .
\]
Let \(E_u\) be the union of the two strips of radius \(2r\) around the endpoints of \(J\). The surplus of a complete table obtained from this splice satisfies
\[
           \alpha(u)\le e_S-S-X(J)+C_{w,p}\sqrt{X(E_u)}.              \tag{3}
\]

For the removed energy integrate the original cover on \(J\). Replacing each \(\widetilde w_i*\mathbf1_J\) by \(\mathbf1_J\) in its pairing with \(t_i-1\) changes the average by \(O_{w,p}(\sqrt{X(E_u)})\). Their difference is supported within \(r\) of the two endpoints, its magnitude is at most \(1+\|w_i\|_1\), and all these neighborhoods lie in the padded interval. Since \(\int_J(Tt-1)\ge0\),
\[
         \sum_i p_i\int_J t_i^2
              \ge |J|+X(J)-C_{w,p}\sqrt{X(E_u)} .
\]
This gives (3) for the energy of the temporary profile relative to \(L\).

Only the two destination strips of radius \(r\) about \(u,L-u\) can have a cover below one. On a strip, compare with the corresponding original cover on the copied side, or with the constant cover on the flat side. The discrepancy is at most \(\sqrt{\beta X(E_u)}\) by localized Cauchy–Schwarz. To each branch add
\[
       \sqrt{\beta X(E_u)}\,\widetilde w_i*
              \big(\mathbf1_{[u-3r,u+3r]}
                         +\mathbf1_{[L-u-3r,L-u+3r]}\big).
\]
The aggregate extra cover is nonnegative everywhere, and is at least the full discrepancy on the two strips, since \(B\) has mass one and support in \([-2r,2r]\). The squared energy increase, including its cross term with the spliced table, is \(O_{w,p}(\sqrt{X(E_u)}+X(E_u))=O_{w,p}(\sqrt{X(E_u)})\) by (2). In this estimate the correction is supported on a union of fixed-length intervals. On it the weighted \(L^2\) norm of the spliced profiles is bounded by the square root of that total length plus the bound from (2). This proves (3). The final profiles are bounded, vanish outside \([-r,L+r]\) for large \(L\), and are identically one on \([u+4r,L-u-4r]\). The common declared radius \(H=u+4r\) has \(4H\le L\) for large \(L\). Hence these are ordinary WT tables for the original windows, with both covers.

Choose decreasing \(u_j\) from \(L/8\) toward \(L/16\) with increment \(4r\), and let \(J_j=[u_j,S-u_j]\), \(X_j=X(J_j)\). For the cut \(u=(u_j+u_{j+1})/2\), \(J\supset J_j\) and \(E_u\subset J_{j+1}\setminus J_j\) up to null endpoints. If the least of these candidate surpluses exceeds \(e_S-S\) by a positive \(\delta\), (3) gives
\[
          X_{j+1}-X_j\ge(\delta+X_j)^2/C_{w,p}^2 .
\]
Here \(X_j\le2r\), and also \(\delta\le C_{w,p}\sqrt{2r}\). With \(Y_j=\delta+X_j\) the difference \(1/Y_j-1/Y_{j+1}\) is at least \(1/(C_{w,p}^2+Y_j)\), uniformly positive. There are \(\asymp_r L\) increments, so \(\delta=O_{w,p}(1/L)\). Some complete table of covered length \(L\) therefore has surplus at most \(e_S-S+C_{w,p}/L\), also when the least surplus was already at most \(e_S-S\).

Any fixed admissible original table can transplant its two shoulders to the endpoints of all sufficiently long covered intervals, retaining its surplus and both covers. Hence \(\limsup_{S\to\infty}(e_S-S)\le\alpha_{\rm tab}\). Taking \(S=L\) in the splice proves \(\alpha_{\rm tab}\le e_L-L+C_{w,p}/L\). Taking \(S\to\infty\) in the same splice, with \(L\) fixed sufficiently large, gives \(e_L-L\le\alpha_{\rm tab}+C_{w,p}/L\) by the free-interval least energy. Together these bounds prove (1).
