# A one-interval renewal isometry and the real-space WT cost

Let \(U=\mathbf1_{[0,1)}\,dt\) and \(K=\sum_{n\ge0}U^{*n}\). For every real \(h\in L^2[0,1]\) of integral zero, extended by zero,
\[
                            \boxed{\|K*h\|_{L^2(\mathbb R)}=\|h\|_2.}    \tag{1}
\]
Thus the renewal transform on the codimension-one subspace of individual source intervals preserves all inner products by polarization. Akwei's original ramp-duality argument already establishes constancy of the associated autocorrelation weight on the first window. The telescoping calculation below gives a direct norm proof and identifies the resulting physical-space WT cost. [Akwei's description of the first-window weight](https://github.com/johnakwei/Science)

Set \(f=K*h\), \(F(x)=\int_{-\infty}^x f\), and \(b(x)=F(x)-F(x-1)=U*f(x)\). They vanish on the negative half-line. By mass cancellation in the constant renewal-density term, \(f\) is exponentially decreasing for \(x>1\) and is \(L^2\) on \([0,1]\). In particular \(F\) tends to a finite limit \(a\) at infinity. The renewal equation gives \(h=f-b\), and \(f(x)=b(x)\) for \(x>1\). Using \(f(x+1)=F(x+1)-F(x)\) for positive \(x\),
\[
\begin{split}
  2\int f(x)F(x-1)\,dx
    &=\int_0^\infty
         \big[F(x+1)^2-F(x)^2-f(x+1)^2\big]\,dx\\
    &=a^2-\int_0^1 F(x)^2dx-\int_1^\infty f(x)^2dx .
\end{split}
\]
The second equality follows by first telescoping on a bounded interval. Also \(2\int fF=a^2\). Subtracting gives
\[
            2\int fb=\int_0^1F^2+\int_1^\infty f^2=\int b^2,
\]
because \(b=F\) before one and \(b=f\) after one. Hence \(\|f-b\|_2^2=\|f\|_2^2\), proving (1).

## Exact cost in terms of the compact causal factor

For a [smooth interior target](exact-interior-cost.md), let \(u_B=w_* * f_+\) be the [compact factor supported in \([0,1]\)](smooth-capacity-boundary-mass.md). Its integral is one and its energy is \(4/3\). If \(h=u_B-w_*\), the identity \(K*w_*/2=\mathbf1_{[0,\infty)}\) gives \(K*h/2=I(f_+-\delta_0)\). The causal-factor formula for the spectral entropy and (1) therefore yield
\[
 \boxed{\displaystyle
      \mathcal S(B)=\tfrac23\|u_B-w_*\|_2^2
             =\tfrac83\left(\int_0^1t\,u_B(t)\,dt-\tfrac13\right).}     \tag{2}
\]
For the last equality, use \(w_*(t)=2(1-t)\) on the whole support and \(0=\|u_B\|_2^2-\|w_*\|_2^2=2\int w_*h+\|h\|_2^2\). In particular the signed first moment of the compact minimum-phase factor is at least \(1/3\), with equality exactly at the ramp.

If \(v_*=\tau_*-\mu\) is the optimal measure correction and \(W_B\) the mass-one even spectral root, the [projection theorem](positive-measure-projection-cost.md) becomes
\[
       \mathcal C(B)=\tfrac23\big(\|u_B-w_*\|_2^2-\|W_B*v_*\|_2^2\big).
\]
Whenever \(\mu\ge0\), including every sufficiently small fixed smooth direction, the cost is exactly the first squared distance times \(2/3\). The minimizing correction has the mass identity
\[
          v_*(\mathbb R)=-\tfrac12\|W_B*v_*\|_2^2 .
\]
Indeed it is a finite measure by [regularity of the optimal surplus](compact-optimal-surplus.md). Since \(B*\mu=2\) on its support \([0,\infty)\),
\(\int (B*v_*)\,d\mu=2v_*(\mathbb R)\). Fubini holds because \(B\) is bounded with compact support, \(\mu\) an atom plus a bounded density, and \(v_*\) finite. The contact identity for the projection identifies the same integral with \(-\|W_B*v_*\|_2^2\).
