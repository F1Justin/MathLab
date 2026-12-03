# Small Gamma shapes contract the logarithmic spread at every cutoff above two

Fix a threshold \(j\ge2\). Write \(X(t)=\sum_{k=1}^{j-1}t^k/k!\), \(U_j(t)=j!\sum_{k\ge0}t^k/(j+k)!\), and set \(\kappa=X(\eta)\). For each fixed positive shape in the [all-order interval](small-shape-all-fixed-cutoffs.md), let \(T_\eta\) denote the positive limiting magnitude of a zero of the Gamma row, in the marking scaled by \(\eta^j/(j!\kappa)\) times the physical marking. At shape zero take the circular-rod limit. In all these laws \(\mathbb E\log T_\eta=0\). Put \(M_\eta(p)=\mathbb E T_\eta^{-p}\).

For every \(j\ge3\) there is \(\eta_j>0\) such that, simultaneously for all real \(-1/j<p<1\), \(p\ne0\), the moment \(M_\eta(p)\) is strictly decreasing on \([0,\eta_j]\). The logarithmic variance has initial derivative \(-j(j-1)/(j+1)\), with respect to either \(\eta\) or the physical shape \(\kappa\). Thus the strict increase at [threshold two](quadratic-log-spread.md) reverses at **every** higher fixed cutoff. In particular distinct nearby shapes have crossing limiting distribution functions. These are statements about scale-normalized limiting zero laws; they do not locate finite-row folds.

## The limiting Stieltjes transform

After substituting \(w=\eta v\) in the physical denominator \(1-(X(w)+x(e^w-1-X(w)))/\kappa\) and using the scaled marking \(s=\eta^j x/(j!\kappa)\), it becomes
\[
        1-S_\eta(v)-s v^j U_j(\eta v),\qquad
        S_\eta(v)=X(\eta v)/X(\eta),\quad S_0(v)=v .
\]
For \(s\ge0\) the unique positive root \(v(s)\) is the unique minimum-modulus root. The triangle inequality gives this assertion, with equality requiring each nonzero monomial to have argument zero, in particular the linear monomial. At \(s=0\), \(v(0)=1\). The real-root interval and the [fixed-cutoff measure](fixed-cutoff-zero-measure.md) give a probability law on the negative ray, and a gap about zero by persistence of the unique simple minimum root there. Locally at \(s>0\), extraction at the isolated simple minimum root gives \(n^{-1}\log(P_n(s)/P_n(0))\to-\log v(s)\), locally analytically after taking the real logarithm on the ray. This follows by factoring out that root, convolving with the analytic nonvanishing factor, and differentiating on a smaller complex disk. As \(\deg P_n=\lfloor n/j\rfloor\), the logarithmic derivative gives
\[
   \mathbb E (s+T_\eta)^{-1}=-j v'(s)/v(s),\qquad
   \mathbb E\log(1+s/T_\eta)=-j\log v(s).
\]
The same argument for the rod denominator applies to its logarithmic generating function: its single-root term is \(v(s)^{-n}/n\) and the analytic remainder is exponentially smaller. Alternatively the zero-shape law is determined by the beta product below.

As \(s\to\infty\), \(v(s)=s^{-1/j}(1+O(s^{-1/j}))\) with a convergent expansion in \(s^{-1/j}\) from the implicit function theorem. Consequently \(\mathbb E[T_\eta/(s+T_\eta)]=O(s^{-1/j})\) and \(\Pr(T_\eta\ge s)=O(s^{-1/j})\). Taking \(s\to\infty\) in the integrated transform gives the unit geometric mean. The bounds at the two ends also give holomorphy of the Mellin transform on \(\Re p>-1/j\).

## Mellin variation

Define the polynomial \(B_\eta(v)=(1-S_\eta(v))/(1-v)\) including its continuous value at 1, and \(H_\eta(v)=U_j(\eta v)/B_\eta(v)\). Both are positive on \([0,1]\), and \(H_\eta(0)=H_0(v)=1\). For \(0<\Re p<1\), integrate \(s^{-p}\mathbb E(s+T_\eta)^{-1}\) and change variables from \(s\) to \(v\). This gives
\[
 M_\eta(p)=\frac{j\sin\pi p}{\pi}
       \int_0^1 v^{jp-1}(1-v)^{-p}H_\eta(v)^p\,dv.                  \tag{1}
\]
The difference between two such integrals converges on \(-1/j<\Re p<1\) because \(H_\eta(v)=1+O(v)\) at zero. Its continuation equals the difference of the two Mellin transforms. At the rod endpoint the beta integral gives
\[
  M_0(p)=\frac{\Gamma(1+jp)}{\Gamma(1+p)\Gamma(1+(j-1)p)}.
\]
This identity extends to the whole Mellin half-plane, and gives \(\operatorname{Var}\log T_0=(j-1)\pi^2/3\). In fact \(1/T_0\) has the distribution of \(j^j/(j-1)^{j-1}\) times the product of \(j-1\) independent beta variables with parameter pairs \((i/j,i/(j-1)-i/j)\), \(1\le i\le j-1\). The multiplication formula for the gamma function gives the Mellin transform, with its constant fixed at \(p=0\). Equality of the transforms on a neighborhood of zero identifies the laws.

For \(j\ge3\), \(S_\eta(v)=v+\eta(v^2-v)/2+O(\eta^2)\). At \(j=2\), \(S_\eta(v)=v\) exactly. Therefore
\[
     \partial_\eta\log H_\eta(v)\big|_0=c_j v,\qquad
     c_2=1/3,\qquad c_j=1/(j+1)-1/2\quad(j\ge3).
\]
The quotient \(v^{-1}\partial_\eta\log H_\eta(v)\) extends jointly continuously to \(v=0\), uniformly for \(v\in[0,1]\) and small \(\eta\), since all the functions are analytic there and \(H_\eta(0)=1\). Thus \(H_\eta(v)\) strictly decreases with \(\eta\) throughout one common interval at every \(v>0\) for \(j\ge3\). In the difference of (1), the derivative has the sign of \(p\sin(\pi p)\partial_\eta\log H_\eta(v)\); this proves the claimed simultaneous moment ordering, including negative \(p\). Opposite powers are strictly ordered in the same direction, which rules out either stochastic ordering. At zero shape, beta integration gives the explicit first variation on the open strip
\[
  \partial_\eta M_\eta(p)\big|_0
         =\frac{j c_j p^2}{1+(j-1)p}M_0(p).
\]
Finally expansion of the convergent difference of (1) at \(p=0\) yields the exact variance
\[
 \operatorname{Var}(\log T_\eta)
   =\frac{(j-1)\pi^2}{3}
      +2j\int_0^1 \log H_\eta(v)\frac{dv}{v}.
\]
The initial slope is \(2j c_j\); \(X'(0)=1\) transfers it to the physical shape. The Stieltjes and variance formulas also apply at any fixed positive shape whose limiting zero law is supported on the negative ray. That support has been proved on the interval used above.
