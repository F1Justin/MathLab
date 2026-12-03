# All real tilts of the beta remainder at cutoff six have variance below one sixteenth

If \(j\ge6\) and \(T\) has density proportional to \(e^{xt}(1-t)^{j-1}\) on \(0<t<1\), then \(\operatorname{Var}(T)<1/16\) for every real \(x\). Thus throughout \(0\le y\le\pi\),
\[
 \frac{|F_j(x+iy)|}{F_j(x)}
        \ge 1-\frac{y^2}{2}\operatorname{Var}(T)
        \ge 1-\frac{\pi^2}{32}>\frac{69}{100}.
\]

Take independent tilted copies \(T,T'\) and condition on \(s=T+T'\). The conditional difference \(d=T-T'\) has density proportional to \(((2-s)^2-d^2)^{j-1}\) on \((-b,b)\), \(b=\min(s,2-s)\). The square \(d^2\) decreases stochastically when \(j\) increases. The tilt cancels on this slice. We show \(\mathbb E[d^2\mid s]\le1/8\) already at \(j=6\).

If \(s\ge1\), the full scaled beta integral gives \(\mathbb E[d^2\mid s]=(2-s)^2/13\). If \(s<1\), set \(q=s/(2-s)\) and \(z=q/(1-q)\), so \(s=2z/(1+2z)\). On writing \(d=su\), the slice weight is \((1-q^2u^2)^5\). Expanding
\[
   (1-q^2u^2)^5=\sum_{\ell=0}^5\binom5\ell
                   (1-q^2)^{5-\ell}q^{2\ell}(1-u^2)^\ell
\]
and using \(\int_0^1u^2(1-u^2)^\ell du/\int_0^1(1-u^2)^\ell du=1/(2\ell+3)\) reduces the desired inequality, after clearing positive denominators, to \(A(z)>0\), where
\[
 A(z)=\sum_{\ell=0}^5 c_\ell z^{2\ell}(1+2z)^{5-\ell}
             \left((1+2z)^2-\frac{32z^2}{2\ell+3}\right),
 \quad (c_0,\ldots,c_5)=
 \left(1,\frac{10}{3},\frac{16}{3},\frac{32}{7},\frac{128}{63},
                  \frac{256}{693}\right).
\]
All thirteen ordinary power coefficients are positive. For direct rational checks the coefficient at degree \(k\) is
\[
 2^k\sum_{\ell=0}^5\frac{c_\ell}{4^\ell}
  \left[\binom{7-\ell}{k-2\ell}
                -\frac8{2\ell+3}\binom{5-\ell}{k-2\ell-2}\right]
\]
with out-of-range binomials zero. At degrees zero through four each summand is nonnegative and the term at \(\ell=0\) is positive. At degrees five through nine the respective coefficients exceed \(100,50,40,70,50\). At degrees ten through twelve all nonzero summands are positive. This proves the slice bound. Since \(\mathbb E d^2=2\operatorname{Var}T\) and the slice inequality is strict, the uniform variance result follows.

## The bound \(1/14\) holds at every cutoff from four

At \(j=4\) the same proof gives \(\mathbb E[d^2\mid s]<1/7\), hence \(\operatorname{Var}T<1/14\), uniformly over all real tilts. Slice stochastic ordering extends this to every \(j\ge4\). On \(s\ge1\) the scaled second moment is \((2-s)^2/9\). On \(s<1\) use the same polynomial with upper sum limit three, Bernstein weights \(c_\ell=(1,2,8/5,16/35)\), exponent \(3-\ell\) and numerator \(28\) in place of \(32\). Its ordinary coefficients from degree zero to eight are
\[
   1,\quad 10,\quad 98/3,\quad 40,\quad 32/5,\quad
         -208/15,\quad 16/35,\quad 64/35,\quad 128/315 .
\]
The degree-three and degree-seven terms have sum at least \(2\sqrt{40\cdot64/35}\,z^5>16z^5\); this dominates the absolute negative coefficient. This proves strict positivity on the nonnegative half-line and the asserted variance estimate.
