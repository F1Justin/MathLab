# Finitely many narrow exterior packets cannot shorten a sharp WT repair

Let \(L=a\to\infty\), and let real even windows \(V\) satisfy \(V*V\ge0\) and \(\|V-b_a\|_2=O(a^{-3/2}e^{-\rho a})\). Suppose the positive exterior \([a,R_a]\) is the union of a background and at most a fixed number \(m\) of intervals of length \(o(a)\), in the sense that
\[
   \int_{[a,R_a]\setminus\bigcup_{j=1}^m I_{j,a}}e^{\rho t}|V(t)|\,dt
                                 \le e^{o(a)}.                          \tag{1}
\]
Then \(\liminf R_a/a\ge2\). The indicated packets may have either sign, arbitrarily shaped and \(a\)-dependent profiles, moving centers, spectral zeros, and exponentially large tilted integrals. The [two-peak construction](optimal-cutoff-repair.md) attains ratio two with an entire tilted exterior \(O(a^{-1})\).

More generally consider mass-one real even windows of radius \(L\) with nonnegative square and \(\|V\|_1\le e^{O(L)}\). If their whole support outside at most a fixed number of intervals of lengths \(o(L)\) has tilted absolute integral \(\int e^{\rho t}|V(t)|\,dt\le e^{o(L)}\), then the optimal exponential rates for the autocorrelation error, admissible exterior moment, and complete normalized cost are precisely \(\rho/2\) in this class. The moment conclusion assumes the interior error tends to zero as in the original theorem. Normalized complete windows automatically meet the unweighted bound by their fixed energy and support. The class allows exponential total and signed Laplace growth. It includes the attaining two-peak windows.

## A short signed packet has constant local exponential type

Suppose \(P_L\) is any real signed integrable function supported inside an interval \(uL+[-o(L),o(L)]\) with \(\|P_L\|_1\le e^{CL+o(L)}\). Form the entire function
\[
                 H_L(z)=\int e^{z(t-uL)}P_L(t)\,dt .
\]
On every fixed bounded disk the normalized upper bound \(L^{-1}\log\sup|H_L|\le C+o(1)\) holds, with the same \(C\) regardless of the radius. Pass to a subsequence giving a limit \(\beta\in[-\infty,C]\) on the unit disk centered at zero. Then on every fixed complex disk of positive radius the limit of \(L^{-1}\log\sup|H_L|\) is exactly \(\beta\).

Indeed on concentric radii \(1<r<D\), three-circle interpolation gives upper limit at \(r\) at most \(\theta\beta+(1-\theta)C\) with \(\theta=\log(D/r)/\log D\). Sending \(D\to\infty\) gives the upper bound \(\beta\), including \(\beta=-\infty\). Inclusion supplies the same upper bound on arbitrary disks. If the lower limit on one fixed disk centered at \(z_0\) were below finite \(\beta\), pass to that subsequence. Interpolate concentrically there from this disk to one containing the original unit disk, with a third outer radius tending to infinity. Its coefficient on the smaller-disk bound tends to one, contradicting the original limit \(\beta\). This proof also allows packets vanishing identically on a subsequence. It requires no lower bound on the signed mass or on a chosen Fourier coefficient.

## The finite maximum of affine rates

Suppose a forbidden sequence exists in one of the regimes of the [spectral-gap theorem](tilted-spectral-gap.md). Write \(L=a\) for the sharp cutoff repairs. On this sequence the true signed Laplace value \(m_V(\rho)\ge e^{cL}\), and \(K_L=\log m_V\) is uniformly \(bL\)-Lipschitz for a fixed support multiple \(b\). [Single-Laplace lower bound](single-laplace-exponent.md)

Take a subsequence with \(K_L/L\) converging on compacts and all packet centers divided by \(L\) converging. Make the packets disjoint by assigning overlaps to just one of them. Merge all packets with the same limiting center \(u_j\): their union still lies in an interval about \(u_jL\) of length \(o(L)\). Treat the restriction to that union as one signed packet, keeping all cancellations between its parts. The remaining \(u_j\) are distinct. Their \(L^1\) norms obey the hypotheses of the short-packet lemma. In the cutoff setting \(\|V\|_1=O(1)\) follows by Cauchy–Schwarz and the bounded support ratio. Extract limits \(\beta_j\) for their centered entire functions. Let
\[
                      H(s)=\max_{j:\,\beta_j>-\infty}(\beta_j+u_j s).
\]
The background has tilted absolute integral \(e^{o(L)}\) at \(\rho\), and for \(|s-\rho|<\delta\) it is bounded by \(e^{b\delta L+o(L)}\), also for the complex transform with real Laplace part \(s\). In the cutoff setting this assertion includes the core: on \([0,a]\) the canonical tilted mass is bounded, and the \(L^2\) perturbation contributes \(O(a^{-3/2})\) there by Cauchy–Schwarz. The negative half-line obeys an unweighted \(L^1\) bound. Thus (1) suffices.

Choose a fixed interval \(J_0\) about \(\rho\), inside the strict-convexity interval, on which \(K_L(s)/L\ge3c/4\) eventually and the background upper rate is at most \(c/4\). The upper half of the packet lemma gives \(k(s):=\lim K_L(s)/L\le\max(c/4,H(s))\) there, so \(H(s)\ge3c/4\). In particular there is a nonempty open subinterval where exactly one line, say \(j\), achieves that finite maximum. On every closed sufficiently small disk centered at any real \(s_0\) of this subinterval its line is above the other lines and the background exponent by a uniform margin at every real part on the disk. The centered packet lemma gives points on that disk where \(L^{-1}\log|H_{j,L}|\ge\beta_j-o(1)\); the competing packets obey their uniform upper bounds on the disk. Hence at those points the full complex Laplace transform has modulus at least \(\exp((H(s_0)-b r-o(1))L)\), where \(r\) is the disk radius, reducing \(r\) at the outset to preserve the strict margin. The positive-square bound \(|\int e^{(s+it)x}V(x)\,dx|\le m_V(s)\) and Lipschitz continuity then give \(k(s_0)\ge H(s_0)-2b r\). Letting \(r\downarrow0\) proves equality with that affine line on the subinterval. This contradicts strict convexity of \(k\).

Any subsequence with cutoff ratio bounded strictly below two satisfies the first forbidden regime. A purported error exponent greater than \(\rho/2\) has a subsequence with a fixed such rate, giving the second regime. The previously realized double-radius rate gives the matching bounds in the stated class.
