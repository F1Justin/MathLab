# Independent analytic audit of the raised covariance residues

Fix a nonintegral \(\lambda>0\), \(l=\lfloor\lambda\rfloor\), \(0\le m\le\lfloor k/2\rfloor\), and \(x_t=t(k-t)\). With \(x=x_j\), continue
\[
 B_m(x)=\frac{1}{p_j(m)}-\sum_{q<m}\frac{p_j(q)}{p_j(m)} .
\]
The following argument gives a positive pole series for its \((l+1)\)-st derivative and every subsequent derivative. It checks the analytic step of the [raised-kernel classification](../schubert/raised-covariance-classification.md).

The normalized Gegenbauer coefficient on its physical support is, up to a positive \(q,k,\lambda\)-dependent constant,
\[
 \frac{\Gamma(j+1)\Gamma(k-j+1)}
      {\Gamma(j+2\lambda)\Gamma(k-j+2\lambda)}
 \frac{\Gamma(j-q+\lambda)\Gamma(k-j-q+\lambda)}
      {\Gamma(j-q+1)\Gamma(k-j-q+1)} .
\]
Consequently \(1/p_j(m)\) equals a positive constant \(C_m\) times
\[
 \frac{\Gamma(j+2\lambda)\Gamma(k-j+2\lambda)}
 {\Gamma(j-m+\lambda)\Gamma(k-j-m+\lambda)
                  \prod_{i=0}^{m-1}(x-x_i)} .                         \tag{1}
\]
This is invariant under \(j\mapsto k-j\) and thus descends to a single-valued meromorphic function of \(x\). At the branch value \(x=k^2/4\) the gamma factors are regular, both denominator arguments are positive and the expansion in \(j-k/2\) is even. The quotients with \(q<m\) are degree-zero rational functions of \(x\) with possible poles only on \(x_q,\ldots,x_{m-1}\), by the adjacent-column formula.

At any integer \(i<m\), (1) has a simple pole: all gamma factors in it are finite nonzero because \(\lambda\) is nonintegral, \(k-i-m\ge0\), and the factors \(x_i\) are distinct. Equivalently \(p_j(m)\) has a simple zero there. For \(q\le i\) the continued \(p_i(q)\) equals its physical probability. For \(i<q<m\) its reciprocal gamma of argument \(i-q+1\) vanishes while the other factors stay finite. Thus \(\sum_{q<m}p_i(q)=1\), also at \(i=0\), and the apparent pole of \(B_m\) cancels. For \(m=0\) there are no such poles.

The remaining poles \(w_t=x_{-2\lambda-t}\) for \(t=0,1,\ldots\) are distinct, simple, negative and strictly decreasing. At \(j=-2\lambda-t\), the numerator pole has sign \((-1)^t\) in the \(j\)-coordinate. The reciprocal of \(\Gamma(-\lambda-m-t)\) has sign \((-1)^{l+m+t+1}\), and the finite denominator product contributes \((-1)^m\). The other gamma quotient is strictly positive, and \(dx/dj=k+4\lambda+2t>0\). In particular \(R_t=\operatorname{Res}_{x=w_t}B_m\) has sign exactly \((-1)^{l+1}\), even when \(2\lambda\) is integral. Reflection gives its absolute size as
\[
 |R_t|=
 \frac{C_m|\sin(\pi\lambda)|}{\pi}
 \frac{k+4\lambda+2t}{\prod_{i<m}(x_i-w_t)}
 \frac{\Gamma(1+\lambda+m+t)}{\Gamma(1+t)}
 \frac{\Gamma(k+4\lambda+t)}{\Gamma(k+3\lambda-m+t)} .
\]
Thus \(|R_t|\asymp_{k,m,\lambda}(1+t)^{2\lambda+1}\).

On \(|j-k/2|=r_N=N+k/2+2\lambda+1/2\), the corresponding \(x\)-circle is \(|x-k^2/4|=r_N^2\), between \(w_N,w_{N+1}\). By symmetry take \(\Re(j-k/2)\ge0\). The positive-direction gamma ratio in (1) is \(O(r_N^{m+\lambda})\) by uniform Stirling in a sector. Reflect the negative-direction pair; the reflected gamma ratio has the same bound and the remaining sine quotient is
\[
       \frac{\sin\pi(k-j-m+\lambda)}{\sin\pi(k-j+2\lambda)}.
\]
If \(|\Im j|\ge1\), the denominator's hyperbolic sine bounds the quotient by \(\coth\pi\). If \(|\Im j|\le1\), the real part of \(j-k/2\) differs from \(r_N\) by \(O(1/r_N)\). The real part of \(k-j+2\lambda\) therefore differs from \(-N-1/2\) by \(O(1/r_N)\), keeping the denominator bounded away from zero. All finite polynomial factors in (1) together have magnitude comparable to \(r_N^{2m}\). The rational correction terms are bounded on these large circles. This proves \(\sup|B_m|=O(r_N^{2\lambda})\) there, with no gamma asymptotics used on its unreflected negative ray.

For every integer \(d\ge l+1\) and \(x>w_0\), apply the residue theorem to \(B_m(z)/(z-x)^{d+1}\) on these circles. Its contour integral is \(O(r_N^{2(\lambda-d)})\to0\). The result, with the sign from \(w_t-x\) included, is
\[
 \frac{(-1)^{d-l-1}}{d!}B_m^{(d)}(x)
             =\sum_{t=0}^\infty\frac{|R_t|}{(x-w_t)^{d+1}}>0 .
\]
The magnitude formula bounds the summands by \(O(t^{2\lambda-2d-1})\) uniformly on compact subintervals of \(x>w_0\). This proves strict complete monotonicity of \(B_m^{(l+1)}\) on the whole interval to the right of the first pole, including every physical \(x\ge0\). The pole and contour proof is independent of a determinant computation.
