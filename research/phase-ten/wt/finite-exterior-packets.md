# Finitely many narrow exterior packets cannot shorten a sharp WT repair

Let \(L=a\to\infty\), and let real even windows \(V\) satisfy \(V*V\ge0\) and \(\|V-b_a\|_2=O(a^{-3/2}e^{-\rho a})\). Suppose the positive exterior \([a,R_a]\) is the union of a background and at most a fixed number \(m\) of intervals of length \(o(a)\), in the sense that
\[
   \int_{[a,R_a]\setminus\bigcup_{j=1}^m I_{j,a}}e^{\rho t}|V(t)|\,dt
                                 \le e^{o(a)}.                          \tag{1}
\]
Then \(\liminf R_a/a\ge2\). The indicated packets may have either sign, arbitrarily shaped and \(a\)-dependent profiles, moving centers, spectral zeros, and exponentially large tilted integrals. The [two-peak construction](optimal-cutoff-repair.md) attains ratio two with an entire tilted exterior \(O(a^{-1})\).

More generally consider mass-one real even windows of radius \(L\) with nonnegative square. If their whole support outside at most a fixed number of intervals of lengths \(o(L)\) has tilted absolute integral \(\int e^{\rho t}|V(t)|\,dt\le e^{o(L)}\), then the optimal exponential rates for the autocorrelation error, admissible exterior moment, and complete normalized cost are precisely \(\rho/2\) in this class. The moment conclusion assumes the interior error tends to zero as in the original theorem. The class allows exponential total and signed Laplace growth. It includes the attaining two-peak windows.

## The positive absolute measure of a smoothed window

Suppose there is a forbidden sequence in one of the regimes of the [spectral-gap theorem](tilted-spectral-gap.md), and write \(L=a\) for the sharp cutoff repairs. The theorem gives a subsequential locally uniform limit \(k(s)=\lim L^{-1}\log m_V(s)\), strictly convex on a neighborhood of \(\rho\), with \(k(\rho)>0\). The support radii divided by \(L\) are bounded by a constant \(b\). For a fixed nonnegative smooth probability density \(\phi\) supported in \([-D,D]\), put \(F=V*\phi\). The weighted Plancherel estimate in that theorem gives
\[
        \lim L^{-1}\log\int e^{st}|F(t)|\,dt=k(s)
\]
locally uniformly along the same subsequence. The use of the actual smoothed absolute density removes all sign cancellation within or between the exceptional intervals.

Enlarge each exceptional interval by \(D\) at both ends, then make them disjoint by assigning overlaps to one of the sets. Each resulting set is still contained in an interval of width \(o(L)\). Take a subsequence where their centers divided by \(L\) tend to \(u_j\). At points outside their union \(F\) is obtained by convolving only the background part of \(V\) with \(\phi\). Hence the integral of \(e^{\rho t}|F(t)|\) on this complement is \(e^{o(L)}\). In the sharp repair regime (1) suffices: the core has bounded tilt by the canonical tail and the weighted \(L^2\) estimate for the \(O(\delta_a)\) perturbation on \([0,a]\); the negative half-line obeys \(\|V\|_1=O(1)\) by its \(O(a)\) support and its \(L^2\) distance to \(b_a\). For \(|s-\rho|\le d\), the background's upper rate is consequently at most \(bd\).

After further extraction, the nonnegative tilted masses on the exceptional sets have rates \(\beta_j\in[-\infty,k(\rho)]\) at \(s=\rho\). On the \(j\)-th set replacing this tilt by \(s\) multiplies its integral by \(\exp[((s-\rho)u_j+o(1))L]\). Take an interval around \(\rho\) so small that \(k(s)\ge3k(\rho)/4\) and the background upper rate is at most \(k(\rho)/4\). The full positive integral there must have rate
\[
                   k(s)=\max_{1\le j\le m}(\beta_j+(s-\rho)u_j).
\]
At least one line is finite. A finite maximum of affine functions is affine on some open subinterval. This contradicts the strict convexity of \(k\). No lower bound on the signed mass of any raw packet, or on any chosen Fourier coefficient of it, is needed.

A subsequence of sharp repairs with ratio bounded strictly below two would be a forbidden sequence of the first kind. A fixed rate strictly above \(\rho/2\) in any of the other three criteria is forbidden by the other regimes of the same theorem. The previously realized double-radius constructions attain the matching rates and support ratio in the stated restricted class.
